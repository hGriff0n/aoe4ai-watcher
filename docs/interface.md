# Agent interface

The public contract between this repo and an agent script that lives in another repo: how the Watcher launches the script, what it passes and sends, and the `aoe4ai` library the script reads the game and sends commands through. It also leads to what is known about the game itself, in [Game knowledge](#game-knowledge).

## Watcher

```
uv run python -m aoe4ai [--config <file>] [options]
```

run from a checkout of this repo after `uv sync`, starts the Watcher. It runs until Ctrl+C and launches the agent script for every game it sees, including one already running when it starts.

### Watcher options

Each option is a flag or a key in the [config file](#config-file); a flag wins over the file, the file over the default.

A relative path in any option, flag or config file key alike, is from the directory the Watcher was started in, wherever the config file is. So one config file works from any git worktree: `agent_script: harness/aoe4_agent.py` runs the agent of the worktree the Watcher is started in. Paths become absolute at startup, so agents always get absolute ones (`--config-file`, `--trace-dir`, `--game-dir`).

| Option | Default | Meaning |
|---|---|---|
| `--config <file>` | None | The [config file](#config-file). It reaches every agent as `--config-file` |
| `--agent-script <path>` | Required, as a flag or in the config file | The agent script launched per agent seat, as [Launch](#launch) describes |
| `--documents-root <path>` | `~/Documents/My Games/Age of Empires IV` | The game's Documents folder, holding `LogFiles/` and the recorder's `Scratch/aoe4ai/`. Set it when Documents is redirected |
| `--data-dir <path>` | The main checkout's `data/`, also from a git worktree | Where the Watcher writes its output. Each agent's `--trace-dir` is `<data-dir>/runs/<YYYY-MM-DD>/<HH-MM-SS>/<agent id>/`, from the `--started-at` time, so naming the agent repo's `data/` puts its runs where its own tools read them |
| `--ring-size <n>` | 256 | Tick files in the recorder's ring, from 0 (no ring: every tick keeps its own file). Written to the recorder's settings on startup, so it applies from the next game. Below 0 is refused |
| `--observer-mode` | Off | Launches every seated agent with `--agent-mode send_disabled`: it runs and traces the commands it would send without sending them, for games a human plays |
| `--disable-command-send` | Off | Launches every agent with `--disable-command-send`: it traces its batches instead of sending them to the mod, for when the mod won't run command scripts |
| `--disable-tick-export` | Off | The recorder writes no tick files from the next game. For when the agent reads the game state elsewhere |
| `--disable-command-scripts` | Off | The recorder runs no command scripts from the next game. Implies `--disable-command-send` |

`--ring-size`, `--disable-tick-export` and `--disable-command-scripts` are written to the recorder's settings each time the Watcher starts, so leaving one out turns it back to its default for the next game.

### Config file

A YAML mapping, passed as the Watcher's `--config` and to every agent as `--config-file`:

```yaml
agent-script: ../my-agent/agent.py   # Watcher options, keyed by option name
data-dir: ../my-agent/data
ring-size: 0
disable-command-send: true
agent:                               # the agent script's own section
  model: small
```

- **Watcher keys.** Any [Watcher option](#watcher-options) but `config`, without the `--`, with `-` or `_` (`agent-script` or `agent_script`). A value is parsed as the flag's would be, [relative paths](#watcher-options) included. An unknown key or a bad value stops the Watcher with an error. The switches take `true` or `false`.
- **`agent`.** A mapping the Watcher never reads, for the agent script's own options. `aoe4ai.client.get_agent_config(args.config_file, AgentState.assemble(args))` returns it as a dict, its templates filled: `{}` without a file or section. An `agent` that isn't a mapping stops the Watcher with an error.
- **Templates.** The `agent` section's string values, nested ones included, are templates: each `{KEY}` of `aoe4ai.client.TEMPLATES` becomes that key's value for this agent (its callable runs only when a value uses the key), so one file gives each seat its own value. `{AGENT_ID}` is the seat number, or `null` for the null agent's seat 0: `"agent_{AGENT_ID}"` is `"agent_1"` for seat 1 and `"agent_null"` for seat 0. A value that is one template, `"{AGENT_ID}"`, keeps the template's type (the int `1`); quote it, as YAML reads a bare `{AGENT_ID}` as a mapping. A key with no value (no `AgentState`, its field unset, or not in `TEMPLATES`) is left as written.
- What an agent needs from the Watcher's options reaches it as a [launch argument](#arguments) (`--game-dir`, `--trace-dir`, `--agent-mode`, `--disable-command-send`), whether it came from the file, a flag or a default, so an agent never reads the Watcher's keys.

## Agent script contract

### Launch

The Watcher (`python -m aoe4ai --agent-script <path>`) launches one process per agent seat, plus one null agent, when a game started with the `aoe4ai2` mod logs `GAME -- Starting mission`. An agent seat is a player the lobby's Agent Seats options turn on; seat `n` is the log's `Player n`. Each process runs:

```
uv run --frozen --project <script's folder> <script> --started-at <iso> --ipc <host:port> --game-dir <path> <SessionState...> --seat <n> --agent-id agent_<n> --trace-dir <path> [--config-file <path>]
```

- **Null agent.** Every `aoe4ai2` game, with agent seats or none, also gets one process of the same script with `--seat 0 --agent-id agent_null --agent-mode shim_only`. **Seat 0 is reserved for it:** it is no player, so `FileBasedGameShim` runs seat 0 in `shim_only` mode and doesn't filter its game state, whatever else it is passed. It only writes the whole game to its `gamestate.jsonl`, and the script gets the IPC messages. The mod doesn't wait for it.
- **Environment.** uv looks upward from the script's folder for a `pyproject.toml` and runs the script in that project's venv; a standalone script gets the dependencies in its inline (PEP 723) metadata. `--frozen` never updates the project's `uv.lock` but syncs the venv to it, so run `uv lock` there after changing the project's dependencies. The Watcher's own `VIRTUAL_ENV` is removed and `PYTHONUNBUFFERED=1` set.
- **Window and output.** The process has no console window and no stdin. Its stdout and stderr both go to `<trace-dir>/agent.log`, which is the only place a crash or `print` shows.
- **Game folder.** Every agent of a game gets the same `--game-dir`, which the Watcher creates before launch.
- **Stopping.** The script exits on its own once its game is over (it got `game_over`, or sent one). One still running 30 s after that is killed with its children. A script that exits before its game is over counts as that player disconnecting.
- **Watcher shutdown.** Ctrl+C in the Watcher sends `game_over` `shutdown` to every agent still playing, waits up to 30 s, then kills the rest. On Windows the agents also run in the Watcher's kill-on-close job object, so they die with a Watcher that is killed or crashes.

### Arguments

`aoe4ai.client.add_watcher_args(parser)` adds all of them; `add_session_state_args(parser)` adds only the SessionState ones.

| Argument | Meaning |
|---|---|
| `--ipc host:port` | The Watcher's IPC address. Parsed to a `(host, port)` tuple |
| `--started-at <iso>` | ISO time of the game's first `MapGen` log line. It is the game's id in IPC; pass it to `FileBasedGameShim` so a reused game folder's old files are skipped |
| `--agent-id agent_<seat>` | This agent's id within its game, sent in `hello`; `agent_null` for the null agent |
| `--seat <n>` | The player this agent plays, numbered as the log's `Player N`. `0` is reserved for the null agent: `FileBasedGameShim` filters every other seat's game state to its view and runs seat 0 unfiltered in `shim_only` mode |
| `--trace-dir <path>` | This agent's own trace folder, `<runs dir>/<date>/<time>/<agent id>/`. Holds `agent.log` and the [trace files](#trace-files): `ObservabilityManager.from_args` takes it, and `FileBasedGameShim` gets it through that manager |
| `--config-file <path>` | The Watcher's config file (its `--config`), as an absolute path; absent when the Watcher has none. Its `agent` section holds the agent script's own options: `aoe4ai.client.get_agent_config(args.config_file, AgentState.assemble(args))` returns it, templates filled. Format in [Config file](#config-file) |
| `--game-dir <path>` | The game's folder under the recorder's `Scratch/aoe4ai/`, where the mod writes ticks and reads command scripts and ready files |
| `--player '{"id", "name", "civ", "team"}'` | SessionState, repeated once per player. `id` is the log's player number, `team` the log's team (the tick's `team` plus one). Parsed to `aoe4ai.watcher.session_state.Player`. Join to a tick's `players` by `id`, through the `seats` of `lobby.json` ([Game folder](#game-folder)) |
| `--local-player <id>` | SessionState: the `--player` id of the human at this machine. Absent when the Steam name matched no player |
| `--map-layout`, `--map-biome`, `--map-size` | SessionState: the map generator's layout (`dry_arabia`), biome and size (`map_size_416`) |
| `--game-speed <n>` | SessionState: the lobby's game speed (Simrate) |
| `--win-conditions <a,b>` | SessionState: the enabled win conditions (`conquest`, `regicide`, `religious`, `wonder`), parsed to a list |
| `--fog-of-war <n>` | SessionState: the lobby's fog-of-war option |
| `--agent-mode full\|send_disabled\|shim_only` | SessionState: how much of the agent runs, as `mode` on its `Gameshim` ([`AgentMode`](#gameshim-aoe4aigameshimshim)). The Watcher always passes it: `full` for every seat, `send_disabled` instead when started with `--observer-mode`, `shim_only` for the null agent. Absent, it is `unspecified`. Fixed for the game once given: `WatcherIpcClient` drops a `session_state` message's change to a mode other than `unspecified`, and the shim ignores one. The Watcher gets no reply either way |
| `--disable-command-send [true\|false]` | SessionState: the agent traces its command batches without sending them to the mod, as `disable_command_send` on its `CommandSender`; unrelated to `--agent-mode`. Bare, it is `true`. The Watcher passes it to every agent when started with `--disable-command-send` or `--disable-command-scripts`; a `session_state` message can change it mid-game, and the agent applies the new value to its sender |

A SessionState key the logs didn't give is left out, so every SessionState argument is optional.

**This table is the whole launch contract.** The Watcher passes exactly the arguments above and no others, and this repo's tests fail when its launch and this table disagree. An agent script's parser must accept every one of them (unknown arguments are an error in argparse), so an agent repo checks its parser against this table: each row's argument, with the value shape the row gives.

### IPC messages

Messages are JSON objects with a `type`. `WatcherIpcClient` speaks this protocol; a script only needs it to talk to the Watcher without the library.

| Message | Direction | Fields |
|---|---|---|
| `hello` | Agent → Watcher | `game`: `--started-at` as given; `agent`: `--agent-id`. Sent on every connect. The Watcher closes a connection whose `hello` names an agent it didn't launch |
| `session_state` | Watcher → Agent | New SessionState values keyed by dest name (`map_layout`), `player` as a list of objects. The Watcher passes all its SessionState as arguments, so it sends none today |
| `paused`, `resumed` | Watcher → Agent | `at`: log time of day. The mod's own start-of-game wait sends neither |
| `player_killed` | Watcher → Agent | `at`; `player`: a `--player` id; `game_tick`; `reason` (`loss`, `network abort` for a quit, ...) |
| `game_over` | both | `at`; `reason`. From the Watcher: `match_end` (with `winners` and `losers`, lists of `--player` ids), `shutdown` (the game or the Watcher closed) or `superseded` (a newer game started). From the agent: any reason, `silence` from the silence timeout |

While an agent is disconnected the Watcher queues its messages and sends them in order after its next `hello`, so messages sent before the agent connects still arrive.

### Game folder

`--game-dir` is `Scratch/aoe4ai/game_NNNN/` under the game's Documents folder. `FileBasedGameShim` reads and writes it all; a script without the library needs these:

| File | Writer | Contents |
|---|---|---|
| `lobby.json` | Mod, at load | The lobby, as [`schemas/tick.schema.json`](../schemas/tick.schema.json) describes it. `seats` gives every player's ID, the key of a tick's `players`, by seat number, agent seat or not: `{"1": "1003", "2": "1005"}` |
| `tick_NNN.json` | Mod, every 0.125 s of game time | One tick: a JSON merge patch (RFC 7396) onto the state built from every earlier tick, applied in `tick` order. Tick `n` goes to `tick_<n % ring>.json` (zero-padded to three digits), so a file is overwritten once the ring laps it; with ring 0, `tick_<n>.json`. Identify a tick by its `tick` field, never the file name. `events` and `executed_script` are delivered once, not merged |
| `errors_NNNNNN.json` | Mod | A string array: tick `NNNNNN`'s errors (its number padded to six digits, not its ring slot), written before its tick file and only when there are any. `TickFileReader` attaches it as that tick's `errors`. `errors_lobby.json` holds the error when building `lobby.json` failed |
| `agent_<seat>.json` | Agent | The ready file: `{"agent": <agent id>}`. The mod only checks it is non-empty; with every agent seat's there, the game runs on |
| `cmd_<seq>_<seat>.scar` | Agent | A command script. `seq` counts from 0 per seat, per game; the mod runs only the next `seq`, at most one per seat per tick. It runs as a Lua chunk with `P` the seat's player, then is deleted and its name, `cmd_<seq>_<seat>`, reported in the tick's `executed_script`. It returns a list of strings, the commands that failed or were skipped, which arrive in that tick's errors as `cmd_<seq>_<seat>: <message>` |

## Library

The `aoe4ai` package (this repo, added to the agent's project as a path dependency on a checkout of it, such as a git submodule) holds the library. Every class logs with a `[ClassName]` tag to stdout, so to `agent.log`.

### `WatcherIpcClient` (`aoe4ai.client`)

The script's link to the Watcher. `WatcherIpcClient.from_args(args)` builds one from arguments parsed with `add_watcher_args`; `WatcherIpcClient(address, game, agent_id, session_state=None, silence_timeout=SILENCE_TIMEOUT)` is the same without argparse.

| Member | Meaning |
|---|---|
| `session_state` | The game's SessionState by dest name (`player`, `local_player`, `map_layout`, ...), from the arguments and merged with each `session_state` message |
| `on_session_state(cb)` | `cb(found)` with the keys a `session_state` message brought, after they're merged into `session_state` |
| `on_paused(cb)`, `on_resumed(cb)`, `on_player_killed(cb)` | `cb(msg)` with the message |
| `on_game_over(cb)` | `cb(msg)` once per game, for the Watcher's `game_over` or the silence timeout's `{'type': 'game_over', 'reason': 'silence', ...}` |
| `watch(ticks)` | Feeds the silence timeout from a `TickProvider`'s live ticks. Without it the timeout never runs |
| `start()` | Connects, reconnecting every second while the Watcher is unreachable, and starts the silence timer |
| `wait(timeout=None)` | Blocks until the game is over (or `stop()`); returns whether it is |
| `send_game_over(reason)` | Tells the Watcher this agent stops, retrying for up to 5 s through a reconnect. Returns whether it was sent; unsent, the Watcher reads the exit as a disconnect. Either way it then fires `on_game_over` and releases `wait()`, as a Watcher `game_over` does |
| `stop()` | Releases `wait()` and closes the connection |

Callbacks run on the client's threads, not the caller's.

**Silence timeout.** `SILENCE_TIMEOUT` (60 s) of unpaused wall-clock time without a live tick ends the game: the client sends `game_over` `silence` and fires `on_game_over`. It counts from the first live (not `fast_forwarding`) tick, so loading and catching up never run it out, and it stops between `paused` and `resumed`. It ends a game whose recorder stopped writing ticks without a log line the Watcher reads.

### `TickProvider` and `TickSnapshot` (`aoe4ai.gameshim.provider`)

A `TickProvider` delivers the game's lobby first, then each tick once, as it arrives, to every `on_new_tick` callback in registration order, on the provider's own thread. A callback that takes long delays every later tick.

| Member | Meaning |
|---|---|
| `on_new_tick(cb, observer=False)` | `cb(snapshot)` for the lobby and each tick. An `observer` callback only watches the stream, as `WatcherIpcClient.watch` does, and still runs in `shim_only` mode |
| `on_caught_up(cb)` | `cb()` once, after every snapshot already written when the provider started is delivered (at once when there were none) |
| `start()` | Begins delivery |
| `stop()` | Stops delivery; no callback starts after it returns |

A `TickSnapshot` is one lobby or tick:

| Field | Meaning |
|---|---|
| `data` | The parsed lobby or tick object, as the recorder's [`schemas/tick.schema.json`](../schemas/tick.schema.json) describes it. A tick's `errors` holds the mod's errors for that tick, including failed commands |
| `tick` | `data['tick']`; `None` for the lobby |
| `late` | The tick's number is below one already delivered: it arrived out of order |
| `fast_forwarding` | It was written before the provider started, by a game that ran before the agent launched: history to catch up on, not a moment to decide in |

`TickFileReader(game_dir, game_log=None, started_at=None, transform=None)` (`aoe4ai.gameshim.tick_file_reader`) is the provider over the recorder's files in `--game-dir`. Files last written before `started_at` are skipped; given `game_log`, it appends each delivered snapshot to it as a JSON line. `game_log` is a path, whose writer the reader opens and stops itself, or a [`TraceWriter`](#observabilitymanager-aoe4aiobservabilitymanager) from `get_trace_writer(..., encode=tick_file_reader.game_log_line)`, which its manager stops. Given `transform`, each snapshot's `data` goes through it before it is logged and delivered; a snapshot it raises on is logged and dropped. Ticks the recorder's ring overwrote before they were read are lost, logged as `[TickFileReader] Gap ticks=a..b`.

### `CommandSender` (`aoe4ai.gameshim.commands`)

Sends commands to the game in batches:

```python
with shim.new_batch() as cmds:
    cmds.add(Move([squad_id], x, z))
```

The batch is sent when the block closes. An empty block, or one that raises, sends nothing.

| Member | Meaning |
|---|---|
| `new_batch(hold=False)` | Context manager yielding a `CommandBatch` with `add(command)`. With `hold`, the batch is traced, not sent, as `disable_command_send` would; a `Gameshim` passes it in `send_disabled` mode |
| `disable_command_send` | Constructor argument and settable property. While set, a closed batch is traced but never reaches the game: for when the mod won't run command scripts. Separate from a `Gameshim`'s `mode` |
| `stop()` | Flushes the command trace when it was given as a path |

Every command is a dataclass subclassing `Aoe4Command`, whose `to_dict()` gives its class name as `type`, then its fields. `Move(squads, x, z, y=0.0)` walks the squads to the position; it is the only command until the command set is settled.

`CommandScriptWriter(game_dir, seat: str, trace=None, tick=..., disable_command_send=False)` (`aoe4ai.gameshim.command_scripts`) is the sender for the recorder mod: each batch becomes one SCAR script in the game folder that the mod runs on its next tick. A command whose squad or entity is gone by then is skipped and reported in that tick's `errors`. `trace` is a path, whose writer the sender opens and stops itself, or a [`TraceWriter`](#observabilitymanager-aoe4aiobservabilitymanager), which its manager stops. `FileBasedGameShim` builds and confirms one; a script uses it directly only without the shim.

### `Gameshim` (`aoe4ai.gameshim.shim`)

One object for an agent's seat that is both a `TickProvider` and a `CommandSender`, plus `ready()`. `ready()` tells the game this agent decides from the next tick; the mod holds the game at its start, paused behind a "Waiting for the agent" message, until every agent seat is ready. Call it once caught up.

- `CombinationGameShim(ticks, commands, ready=None, mode=AgentMode.UNSPECIFIED)` joins any provider and sender, and calls `ready` once on the first `ready()`. `stop()` stops the provider, then flushes the command trace.
- `FileBasedGameShim(game_dir, seat, observability, agent_id=None, started_at=None, disable_command_send=False, mode=AgentMode.UNSPECIFIED)` is the recorder mod's: a `TickFileReader` and a `CommandScriptWriter` on `game_dir` for `seat`. It confirms each tick's executed scripts before the tick reaches the agent's callbacks. For every seat but `0`, each snapshot is narrowed to the seat's view before the game log and the callbacks see it ([Visibility filter](#visibility-filter)); seat `0` runs in `shim_only` mode, unfiltered. `ready()` writes `agent_<seat>.json` to the game folder, retrying on the next call when the write fails. `agent_id` defaults to `agent_<seat>`. A `game_dir` of `None` (no `--game-dir`) raises `ValueError`.
- `observability` is the [`ObservabilityManager`](#observabilitymanager-aoe4aiobservabilitymanager) its [trace files](#trace-files) come from, as component `gameshim`. The caller builds it and stops it after `shim.stop()`; the shim never does.
- `FileBasedGameShim.from_args(args, observability)` builds one from arguments parsed with `add_watcher_args`, with the mode and `disable_command_send` they give.

`AgentMode` says how much of the agent runs. `mode` is fixed for the game: it takes a new value only while it is `UNSPECIFIED`, and any other change is logged and ignored.

| `AgentMode` | Agent's callbacks | Commands |
|---|---|---|
| `UNSPECIFIED` (`unspecified`) | As `FULL` | As `FULL` |
| `FULL` (`full`) | Called | Sent |
| `SEND_DISABLED` (`send_disabled`) | Called | Traced, not sent: an agent watching a seat a human plays (the Watcher's `--observer-mode`) |
| `SHIM_ONLY` (`shim_only`) | Only `observer` `on_new_tick` callbacks; no `on_caught_up` callback, so `ready()` is never called | Neither sent nor traced |

`disable_command_send` is separate: it stops sending because the mod won't run command scripts, whatever the mode, and traces the batches instead.

#### Visibility filter

For every seat but 0, each snapshot is narrowed to the seat's view; `gamestate.jsonl` and the callbacks both get the narrowed one. A snapshot the filter fails on is logged as `[TickFileReader] Dropped snapshot the transform failed on` and dropped, never delivered unfiltered.

- **Seat's player.** The one the lobby's `seats` gives for the seat. Another player is on its team when their last reported `team`s match, so only once both have been reported. With a lobby that lacks the seat (a mod build that doesn't write `seats`, or `errors_lobby.json`) it logs `[VisibilityFilter] No player ID in the lobby for seat=<n>; dropping every item` and the seat gets no items, no `view` and only the public fields of every player.
- **Players.** The changes of the seat's player and its team in full; the others' public fields, `name`, `race`, `team`, `alive` and `age`.
- **Sight.** The IDs of the items the seat sees, from the `visible` keys alone: an item goes in when the seat's key turns `true`, and out when it turns `false` or the item is `null`. The recorder sends nothing for an item that didn't change, so an item missing from a delta keeps its place.
- **Items.** While the seat sees an item, its patch is kept, with or without a `visible` key, with `visible`, `selected` and `on_screen` cut to the seat's key; a removal (`null`) is kept too. When it leaves sight only `{"visible": {"<seat's player>": false}}` is sent. Nothing is sent for an item the seat doesn't see: one first reported unseen, a patch whose `visible` lacks the seat's key, or a removal out of sight.
- **Rest.** The lobby passes through. `view` only when the seat's player is the lobby's `local_player`; `executed_script` only the seat's scripts; `events` and `errors` unfiltered.

**An item coming into sight is sent whole.** Whenever the seat's `visible` key turns `true`, at its first sighting or at any later one, the filtered tick holds the item's whole current state, not the recorder's patch for that tick. The recorder sends an item in full only at its first poll, so an Agent reading the unfiltered stream gets a reappearing item as a patch; the filtered stream resends every field instead. It is still a merge patch onto what the Agent holds, so folding works the same, but an item that flickers in and out of sight costs its whole state each time it reappears.

#### Trace files

`FileBasedGameShim` writes these files in its manager's folder, off the caller's thread. A line the disk can't take is logged and skipped; the agent never waits on it.

**Meta lines.** Every trace file an `ObservabilityManager` writes, these two and an agent's own, holds meta lines between its data lines. A reader skips any line with a top-level key starting with `$`; data lines keep the shapes below.

- **Header.** Each process that opens the file first appends `{"$component": <component>, "$library": <aoe4ai's package version, or null>}`, so line 1 is a header. Another one follows mid-file where a later process began, or where another implementation of the component [took over](#swapping-an-implementation); each header applies to the lines after it. `<component>` is `{"name", "implementation", "version", "fingerprint", "config", "children"}`: the component writing the file, which implementation of it (a class name, or a module name for code without a class), its semver `VERSION`, the [fingerprint](#component-versions-aoe4aiobservabilitybump) of its code recorded at that version's bump (`null` when there is none), its config at the time, and its sub-components in the same shape.
- **Config change.** `{"$config": <config>, "component": <name>, "tick": <int or null>}` is appended to every file of the component when its config changes; the lines after it were written under the new config.

Both files are written by component `gameshim` (`FileBasedGameShim`), whose config is `{"seat", "mode", "disable_command_send"}`. Setting `mode` or `disable_command_send` on the shim appends a `$config` line when the value changes, with `tick` the highest tick delivered so far, `null` before the first.

| File | Contents |
|---|---|
| `gamestate.jsonl` | Every delivered snapshot's `data`, one per line in delivery order: the lobby, then the ticks, with each tick's `errors` attached. Exactly what the agent's callbacks got: a seated agent's is filtered to its seat's view; the null agent's is the whole game and replays it without the recorder's ring files |
| `commands.jsonl` | One line per closed batch, as in the table below |

| Field | Meaning |
|---|---|
| `tick` | The highest tick delivered when the batch closed: the state the agent decided from |
| `file` | The command script's name, `null` while `send_disabled` |
| `send_disabled` | `disable_command_send` was set: the batch never reached the game |
| `commands` | Each command's `to_dict()` |

A batch that failed to write its script is left out.

### `ObservabilityManager` (`aoe4ai.observability.manager`)

Hands out one agent's trace writers and stamps each trace file with the component that writes it ([Meta lines](#trace-files)). `aoe4ai.observability` exports it, `Component` and `ComponentDetails`. Writers come only from a manager; never build a `TraceWriter` yourself.

| Member | Meaning |
|---|---|
| `ObservabilityManager(trace_dir)` | A manager writing into `trace_dir`, created on the first writer |
| `ObservabilityManager.from_args(args)` | The manager for arguments parsed with `add_watcher_args`: on `--trace-dir`, else `<game-dir>/agent_<seat>/`. Raises `ValueError` without either |
| `get_trace_writer(details, trace, encode=json.dumps)` | The `TraceWriter` for `<trace_dir>/<trace>.jsonl`, `details` being a `ComponentDetails`. A new writer writes the header first. A trace file belongs to one component name: asking again for the same `trace` under that name returns the same writer, so code without a place to keep it can ask on every call; another name raises `ValueError` naming both. `details` that differ from the name's last ones are recorded: only another `config` as `record_config` does, anything else as a [swap](#swapping-an-implementation). `encode` is ignored on a repeat call: the file keeps the encoder it was opened with |
| `record_config(name, config, tick=None)` | Appends a `$config` line to every trace file of component `name` when `config` differs from its last one. A name with no trace files yet is logged and skipped |
| `stop()` | Flushes and stops every writer it handed out |

`TraceWriter` (`aoe4ai.observability.writers.trace`; `aoe4ai.gameshim.trace` still exports it) has `record_trace(item)`, which queues one line, `encode(item)`, and returns at once. A file that can't be opened turns the writer off, and a line that fails to encode or write is skipped, both logged; neither raises.

A component is described by:

- **`Component`** (`aoe4ai.observability.component`), the base for a class that writes traces. A component's interface subclasses it and sets `NAME` once; each implementation inherits the name and sets only its own `VERSION` (semver, [bumped](#component-versions-aoe4aiobservabilitybump) with every change to its code), as in the [example](#defining-a-component). The `implementation` in the header is always the class name, not a field to set. A subclass can override `config()`, the settings that change what it produces (model, prompt, seat, ...), and `children()`, its sub-components as `ComponentDetails`. `details()` returns it as `ComponentDetails`, to pass to `get_trace_writer`.
- **`ComponentDetails(name, version, module, config={}, children=[], implementation="")`**, the same as plain data, for code without a `Component` class. `module` is the dotted name of the imported module that defines it, usually `__name__`; its file locates the version lock. `implementation` defaults to `module`; `Component.details()` gives the class name. The bump script records only classes, so code without one has a `null` fingerprint.

#### Defining a component

```python
from abc import ABC, abstractmethod

from aoe4ai.observability import Component


class Planner(Component, ABC):  # the interface: a NAME, no VERSION
    NAME = "planner"

    @abstractmethod
    def plan(self, snapshot) -> list: ...


class RulePlanner(Planner):  # recorded as component "planner", implementation "RulePlanner"
    VERSION = "1.0.0"

    def plan(self, snapshot) -> list: ...


class ModelPlanner(Planner):
    VERSION = "0.1.0"

    def plan(self, snapshot) -> list: ...
```

A component with a single implementation can set `NAME` and `VERSION` in one class.

#### Swapping an implementation

One implementation of a component can replace another during a run: call `get_trace_writer` with the new one's details under the same `name`. When the implementation, version or `children` (their config included) differ from the name's last ones, the writers stay and a new header is appended to every file the component owns, also when the call is for a trace the old implementation never opened. The header holds the new config, so no `$config` line comes with it. Edited code under the same class name and version isn't a swap.

- The new implementation's items must suit the `encode` each file was opened with.
- Stop the replaced implementation first; nothing else does. Lines it still writes land under the new header, its `record_config` calls count as the component's, and its next `get_trace_writer` call swaps it back in.

### Component versions (`aoe4ai.observability.bump`)

A project's version lock, `component_versions.json` next to its `pyproject.toml`, is `{name: {implementation: {version: fingerprint}}}`, an implementation being a class name, with only the current version of each. Commit it: trace headers read their fingerprints from it, and with it a test can fail when a component's code changes without a `VERSION` bump. The bump script and `lock_errors`, the check for that test, work in any repo that installs `aoe4ai`:

```
uv run python -m aoe4ai.observability.bump <component name | class name | source .py file> [major|minor|patch] [--dry-run]
```

- **Fingerprint.** The sha256 of the component's module and of every module it imports, transitively, from outside the stdlib and site-packages, with line endings normalized and `VERSION = "x.y.z"` literals in class bodies left out. A change to the component's own code or a local helper changes it; a version bump alone or a third-party package upgrade doesn't.
- **In the header.** The fingerprint is looked up by name, implementation and version in the lock of the project that defines the component, the nearest `pyproject.toml` above its module's file; each child is looked up in its own project. It is the one recorded at the last bump, not a hash of the running code: a run on code edited since then carries the previous fingerprint, which only the lock test catches. Each lock is read once per process.
- **No locked fingerprint.** The header has `null`, and `[ObservabilityManager] No locked fingerprint` is logged once per component version, when the version was never recorded, the lock or the project is missing, or the component has no class. `aoe4ai`'s own components get `null` too unless it is an editable install: a wheel doesn't carry the lock.
- **Bump.** Sets `VERSION` in the source and the component's lock entry together, after the code change is done: any later edit needs another bump. Leave the level out to record a component the lock doesn't have at its current version. Either way, lock entries of implementations that no longer exist are dropped, each printed as a `(-)` line.
- **Level.** `major` when existing readers of the component's traces break; `minor` when its behaviour or trace output changes compatibly; `patch` when neither changes, such as a refactor or a helper change with no effect.
- **Several matches.** A name with several implementations, or a file with several components, is an error listing the classes and their files: give the class name instead. Two implementations of one name need different class names even in different files, or they share a lock entry.
- **Shared code.** A change to a helper makes every component that imports it stale, and each needs its own bump. Bumping a component never makes another stale.
- **Project.** The folder of the nearest `pyproject.toml` above the file, or above the current directory for a component or class name. The lock is in that folder.
- **What it finds.** An implementation is a `Component` subclass at a module's top level with a `NAME` and a `VERSION`. `NAME` can come from any base, in another module or an installed library such as `aoe4ai`. `VERSION` must be a string literal in the class's own body, where the script rewrites it: an implementation that only inherits one from another implementation, or computes it, is reported as needing its own.
- **What it imports.** Every project file that defines a top-level class with a base is imported, so the project's dependencies must be installed and an entry script needs the `if __name__ == "__main__":` guard. A file whose import fails raises a `BumpError` naming it, from `lock_errors` too. Skipped are `__main__.py`, `tests/`, `venv/`, `node_modules/`, folders starting with `.` and nested projects. This holds for every bump, also one given a source file.
- **What it misses.** These pass without an error, unless the lock still has an entry for the class: a class with a `NAME` and no `VERSION` in it or its bases, which counts as an interface even if it's an implementation that forgot its `VERSION`; a class with a `VERSION` and no `NAME`; a class that isn't at a module's top level; a component that exists only as a `ComponentDetails`.
- **Lock test.** `lock_errors(project)` returns one message per implementation that doesn't match the lock and per lock entry whose implementation no longer exists, each with the fix. A repo's own test asserts there are none:

```python
from pathlib import Path

from aoe4ai.observability.bump import lock_errors


def test_every_component_matches_the_lock() -> None:
    errors = lock_errors(Path(__file__).parents[1])  # the folder holding pyproject.toml
    assert not errors, "\n".join(errors)
```

## Minimal agent script

```python
import argparse

from aoe4ai.client import WatcherIpcClient, add_watcher_args
from aoe4ai.gameshim.commands import Move
from aoe4ai.gameshim.shim import FileBasedGameShim
from aoe4ai.observability import ObservabilityManager


def main() -> None:
    parser = argparse.ArgumentParser()
    add_watcher_args(parser)
    args = parser.parse_args()

    client = WatcherIpcClient.from_args(args)
    observability = ObservabilityManager.from_args(args)
    shim = FileBasedGameShim.from_args(args, observability)

    def on_tick(snapshot):
        if snapshot.tick is None or snapshot.fast_forwarding:
            return  # the lobby, or history to catch up on
        squads = []  # pick this player's squads from snapshot.data
        if squads:
            with shim.new_batch() as cmds:
                cmds.add(Move(squads, 100.0, 100.0))

    shim.on_new_tick(on_tick)
    shim.on_caught_up(shim.ready)
    client.watch(shim)
    client.start()
    shim.start()
    client.wait()
    shim.stop()
    observability.stop()
    client.stop()


if __name__ == "__main__":
    main()
```

## Game knowledge

This repo is also the home of what is known about the game itself, gameplay and meta-gameplay alike. Today that is [game-files.md](game-files.md): the files the game writes under its Documents folder and what each holds.
