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

The Watcher (`python -m aoe4ai --agent-script <path>`) launches one process per agent seat, plus one null agent, when a game started with the `aoe4ai2` mod logs `GAME -- Starting mission`. An agent seat is a lobby slot that the Agent Seats options turn on and that has a player; seat 1 is the lobby's top row. It isn't the log's `Player n`, which follows the random player IDs. Each process runs:

```
uv run --frozen --project <script's folder> <script> --started-at <iso> --ipc <host:port> --game-dir <path> <SessionState...> --seat <n> --agent-id agent_<n> --trace-dir <path> [--config-file <path>]
```

- **Null agent.** Every `aoe4ai2` game, with agent seats or none, also gets one process of the same script with `--seat 0 --agent-id agent_null --agent-mode shim_only`. **Seat 0 is reserved for it:** it is no player, so `FileBasedGameShim` runs seat 0 in `shim_only` mode and doesn't filter its game state, whatever else it is passed. It only writes the whole game to its `gamestate.jsonl` and saves the map's [`terrain.json`](#trace-files) beside it, and the script gets the IPC messages. The mod doesn't wait for it.
- **Unknown lobby slots.** The Watcher reads the players' slots from the game's `DataCRC*.txt`. When that file is missing or doesn't tell every player's slot, it prints a `[Session]` line with `so no agent seats` and launches only the null agent, whose player numbers (`--player` `id`, `--local-player`, `player_killed`, `winners` and `losers`) are then the log's. If the lobby turned seats on, the mod still waits for their agents, so the game stays paused behind its message.
- **Built-in AI.** The mod switches off a built-in AI player on an agent seat at game start, so the agent is meant to be the only one giving orders there. The AI may have given a few orders by then.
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
| `--seat <n>` | The player this agent plays, by lobby slot from 1 at the top. `0` is reserved for the null agent: `FileBasedGameShim` filters every other seat's game state to its view and runs seat 0 unfiltered in `shim_only` mode |
| `--trace-dir <path>` | This agent's own trace folder, `<runs dir>/<date>/<time>/<agent id>/`. Holds `agent.log` and the [trace files](#trace-files): `ObservabilityManager.from_args` takes it, and `FileBasedGameShim` gets it through that manager |
| `--config-file <path>` | The Watcher's config file (its `--config`), as an absolute path; absent when the Watcher has none. Its `agent` section holds the agent script's own options: `aoe4ai.client.get_agent_config(args.config_file, AgentState.assemble(args))` returns it, templates filled. Format in [Config file](#config-file) |
| `--game-dir <path>` | The game's folder under the recorder's `Scratch/aoe4ai/`, where the mod writes ticks and reads command scripts and ready files |
| `--player '{"id", "name", "civ", "team"}'` | SessionState, repeated once per player. `id` is the player's lobby slot, the same number as `--seat` ([except when it is unknown](#launch)); `team` is the log's team (the tick's `team` plus one). Parsed to `aoe4ai.watcher.session_state.Player`. Join to a tick's `players` by `id`, through the `seats` of `lobby.json` ([Game folder](#game-folder)) |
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
| `lobby.json` | Mod, at load | The lobby, as [`schemas/tick.schema.json`](../schemas/tick.schema.json) describes it. `seats` gives every player's ID, the key of a tick's `players`, by seat number, agent seat or not, and none for an empty slot: `{"1": "1003", "2": "1005"}`. The numbers are lobby slots only when `seat_numbering` is `"lobby_slot"`. Without that field an older mod build wrote the file, and they are the log's `Player N` |
| `terrain.json` | Mod, once, some ticks into the game | The whole map's ground and heights, explored or not, as `$defs/terrain` of [`schemas/tick.schema.json`](../schemas/tick.schema.json) describes them. `{}` until then. The library reads it with [`terrain()`](#terrain-aoe4aigameshimterrain), which gives an agent only what its team has explored; a script without the library has to narrow it itself, by the `explored` rows of its player in the ticks ([Explored ground](codemap/gamemod/aoe4ai2/terrain.md#explored-ground)) |
| `tick_NNN.json` | Mod, every 0.125 s of game time | One tick: a JSON merge patch (RFC 7396) onto the state built from every earlier tick, applied in `tick` order. Tick `n` goes to `tick_<n % ring>.json` (zero-padded to three digits), so a file is overwritten once the ring laps it; with ring 0, `tick_<n>.json`. Identify a tick by its `tick` field, never the file name. `events` and `executed_script` are delivered once, not merged |
| `errors_NNNNNN.json` | Mod | A string array: tick `NNNNNN`'s errors (its number padded to six digits, not its ring slot), written before its tick file and only when there are any. `TickFileReader` attaches it as that tick's `errors`. `errors_lobby.json` holds the error when building `lobby.json` failed |
| `agent_<seat>.json` | Agent | The ready file: `{"agent": <agent id>}`. The mod only checks it is non-empty; with every agent seat's there, the game runs on |
| `cmd_<seq>_<seat>.scar` | Agent | A command script. `seq` counts from 0 per seat, per game; the mod runs only the next `seq`, at most one per seat per tick. It runs as a Lua chunk with `P` the seat's player, then is deleted and its name, `cmd_<seq>_<seat>`, reported in the tick's `executed_script`. What failed or was skipped arrives in that tick's errors as `cmd_<seq>_<seat>: <message>`: what the mod's [script helpers](codemap/gamemod/aoe4ai2/script_helpers.md#checks-and-errors) noted, then the strings of the list the script returns, if it returns one, or the error that ended it. No event tells the mod of a script's orders, so the script reports each one through the functions in [Reporting orders](codemap/gamemod/aoe4ai2/commands.md#reporting-orders). One of them sets a building's `unit_orders` |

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

`TickFileReader(game_dir, game_log=None, started_at=None, transform=None)` (`aoe4ai.gameshim.tick_file_reader`) is the provider over the recorder's files in `--game-dir`. Files last written before `started_at` are skipped; given `game_log`, it appends each delivered snapshot to it as a JSON line. `game_log` is a [`TraceWriter`](#observabilitymanager-aoe4aiobservabilitymanager) from `get_trace_writer(..., encode=tick_file_reader.game_log_line)`, which its manager opens and stops. Given `transform`, each snapshot's `data` goes through it before it is logged and delivered; a snapshot it raises on is logged and dropped. Ticks the recorder's ring overwrote before they were read are lost, logged as `[TickFileReader] Gap ticks=a..b`.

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

Every command is a dataclass subclassing `Aoe4Command`, whose `to_dict()` gives its class name as `type`, then its fields, those left at their default too: a `Move` to `x` and `z` has `"target": null`. The orders to units, `Build`, `AgeUp` with a landmark and `UseAbility` also take `queued=False`, left out below; `Train`, `Research`, `Rally`, `SetUnitOrders`, `Ungarrison`, `ReturnToWork`, `Cancel`, `PlayerAbility` and `Surrender` don't.

| Command | Meaning |
|---|---|
| `Move(squads, x, z, y=0.0)` or `Move(squads, target=...)` | Walk to the position, or to `target`: follow a unit, or go to where an object stands. Onto a building, units [go inside, build or attack](#commandsender-aoe4aigameshimcommands) as a click there has them do |
| `Attack(attackers, target)` | Units and buildings attack a unit, animal or building. Units can fire at the ground at a position too |
| `AttackMove(units, x, z)` | Walk to the position, fighting what they meet |
| `Patrol(units, x, z)` | Patrol between where they are and the position |
| `Stop(units)` | Drop their orders and stand still |
| `HoldPosition(units)` | Stay in place and fight only what they can reach |
| `Gather(units, target)` | Villagers gather a tree, mine, bush, farm, animal or carcass; monks pick up a relic |
| `DropOff(units, target)` | Leave what they carry or lead at a building: villagers their resources, monks a relic, scouts the sheep that follow them. Villagers stand idle there afterwards. A `target` position is only for monks, who put the relic on the ground |
| `DropOff(units)` | Villagers go to the nearest drop-off, then back to what they gathered |
| `Repair(villagers, target)` | Repair a building or a siege engine, which should stand still |
| `Garrison(units, target)` | Go inside a building or a carrier, such as a ram. Units already inside it are left as they are, with the orders kept for them, so repeating it is safe |
| `Garrison(units)` | Villagers go into the nearest buildings that can hold them. Those already inside anything are left as they are |
| `Ungarrison(holders, x=None, z=None)` | Each building or carrier lets everyone out ([below](#letting-units-out)) |
| `ReturnToWork(holders)` | The villagers inside each building or carrier come out, and each goes back to what it gathered before, whatever the rally or the [orders kept for it](#letting-units-out) before. One that wasn't gathering goes back to where it was sent in from. Other units stay inside |
| `Delete(targets)` | Destroy the player's own units and buildings. A building still being built is cancelled instead, with the refund |
| `Build(builders, building, x, z, to=None)` | Place a building and pay for it at once, and send the builders ([below](#building)) |
| `Build(builders, target=id)` | Help with a building still being built, or with the player's own siege put up in the field, for free |
| `Build(builders, gate, target=id)` | Put a gate over a finished piece of a wall, and pay for it at once ([below](#building)) |
| `AgeUp(option, builders, x, z)` | Age up with a landmark, `building_landmark_...`: the same as its `Build` |
| `AgeUp(option, building=id)` | Age up with an upgrade, at the building that offers it: the same as its `Research`. For Templar commanderies, the wings of the House of Wisdom and the Golden Tent's upgrades |
| `Train(building, unit)` | Add one unit to the building's queue, which holds 15 items |
| `Research(building, upgrade)` | Add an upgrade to the building's queue. An age-up upgrade goes out like any other |
| `Rally(building, target)` | Send the building's new units to the target: they gather a resource and follow a unit. Clears the building's `SetUnitOrders` |
| `SetUnitOrders(building, orders)` | Give these orders to every unit the building makes or lets out from now on ([below](#orders-for-new-units)) |
| `Cancel(building)` | Give up a building still being built, and get its cost back ([below](#building)) |
| `Cancel(building, index)` | Drop the item at that place in the building's `queue`, 0 being the one in production. The whole cost comes back. It would probably desync a multiplayer game |
| `UseAbility(actors, ability, target=None)` | Units or buildings use an ability, such as `core_market_buy_wood` ([below](#abilities)) |
| `PlayerAbility(name)` | Use a civ special that no unit or building offers, an upgrade or an ability, such as the Ottoman vizier point `upgrade_timariots_ott` |
| `Surrender()` | Give up: the player is defeated and loses everything, and the others play on. Works for any seat |

- **Targets.** A `target` is an ID from the ticks or a position `(x, z)`; `Gather`, `Repair` and `Garrison` take only an ID. The agent never says what kind of thing an ID is. Units and buildings are given by ID too, as integers.
- **Names.** Units, upgrades and abilities go by the exact blueprint name, as in the ticks: `unit_spearman_2_eng`. A short type such as `spearman` is refused.
- **Queued.** An order replaces what its units are doing; with `queued=True` it follows the orders they have. When a batch gives one unit several orders, [only one replaces](#overlapping-orders). Buildings have no order queue: a queued `Attack` or `Delete` with a building among those ordered is refused, and a building's `UseAbility` goes out at once whatever `queued` says. Orders to units already inside [wait until they are out](#letting-units-out).
- **A `Move` onto a building,** as `target` or by its exact `position` from the ticks, has each unit do what a player's click there does:
    - Go inside an own, finished building that has room for it. This is a `Garrison` in every respect, also in the rules below.
    - Build an own unfinished one, for villagers.
    - Attack an enemy's, for units that can attack a building.
    - Walk there in every other case, such as to a full building, an ally's, or a house.

    `order` and `pending_orders` show what it became. A position counts only with the tick export on, so not with the Watcher's `--disable-tick-export`.
- **A `Garrison` in a queue.** The game takes one only as a unit's first or last order.
    - **Orders behind a first `Garrison`,** also a queued one given to idle units, are held by the mod until the unit is inside, which drops them, or is turned away, such as from a full or destroyed building, which sends them in turn. The game itself drops what is queued once the unit is inside, and skips the `Garrison` when the next order follows within a few ticks. So send the queued orders in the same batch or any later one: the mod keeps them from cancelling the `Garrison`.
    - **Which orders may never be done:** `errors` say `warning: #<i> <Type>: done only by units that don't get in, as it is queued behind going inside: <id>, <id>`, and `pending_orders` has the held orders last, each with `may_drop` set to `true`. An order without the key is an ordinary one, as held ones are once they are sent.
    - **What replaces it.** An unqueued order other than a formation replaces the `Garrison` and drops what is held.
    - **A `Build` that places something** is placed and paid for at once, and only the building of it is held. So the foundation may stay unbuilt. A gate over a wall can't be placed without its builders, so it is sent at once. The game then probably skips the `Garrison`, and the warning is the one below.
    - **A `Garrison` between other orders** is sent and skipped, and those behind it are done: `warning: #<i> Garrison: probably skipped, as it is between other orders: <id>, <id>`, or, when a later batch queues the order behind it, `warning: #<i> <Type>: the garrison before it is probably skipped, as it is between other orders: <id>, <id>`. The second needs the tick export. Probably, as units ordered one at a time [may go in](research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).
    - For units inside something, a warning can come once they are out. A `Garrison` in a building that can't hold the unit doesn't count.
- **Wrong arguments.** These raise `ValueError` when the command is made: `Move` without exactly one of `x` and `z` or `target`, `Ungarrison` with only one of `x` and `z`, `Cancel` with a negative `index`, `UseAbility` with or without a target against [`ABILITY_TARGETS`](#abilities), `SetUnitOrders` with an order it [can't give](#orders-for-new-units), `Build` with [arguments that don't go together](#building), and `AgeUp` with an option that is no landmark or age-up upgrade, a landmark without `x` and `z` or with `building`, or an upgrade with anything but `building`.
- **Refused in the game.** Anything else wrong comes back in the `errors` of the tick that reports the script, after its `cmd_<seq>_<seat>: ` prefix; for an order to [units inside something](#letting-units-out) or held behind a `Garrison`, it can be a later tick's. Nothing of that command is sent, and the batch's other commands still are. Two kinds send what they can and then report: a `Train`, a `Research` or an `AgeUp` by upgrade that costs too much, and an `Ungarrison` or a `ReturnToWork` with [nobody inside some of its holders](#letting-units-out). `<i>` is the command's place in the batch, from 1:
    - `#<i> <Type>: no squad or entity <id>, <id>` and `#<i> <Type>: not the player's: <id>, <id>`: units or buildings given the order that are gone, or are another player's or nobody's. They are left out, and the rest still get the order. When none is left, these errors start with `skipped ` and nothing is sent.
    - `#<i> <Type>: <id> is inside <holder>, where an order is for every <blueprint>: add <id>, <id>`: the order names [only some of the units](#letting-units-out) of that blueprint in there. Those are left out in the same way. An [overlap](#overlapping-orders) in the batch can cause it.
    - `skipped #<i> <Type>: no squad or entity <id>`: the target is gone, so the whole command is skipped. A target can be anyone's or nobody's, such as an enemy building, a sheep or a relic, where the command allows it. One inside something is refused too: `skipped #<i> <Type>: target <id> is inside <holder>`.
    - `#<i> <Type>: <why>`: the command doesn't fit what it names, such as a scout sent to repair, or a building told to attack the ground. One unit of the wrong kind refuses the whole command. A monk not yet carrying a relic can't be given a `DropOff`, so it can't be queued behind the pickup.
    - `#<i> Train: sent, but the game may ignore it: it costs more <resources> than there is`, and the same for `Research` and an `AgeUp` by upgrade: the item was sent all the same, since some buildings may charge less than the usual cost this compares with. What earlier commands of the batch spend isn't counted.
    - `#<i> Train: <unit> not queued: building <id> already has 15 in its queue` and `#<i> Train: building <id> is not finished`, and the same for `Research` and an `AgeUp` by upgrade. The first counts what the batch has queued. The second isn't checked for Mongol buildings.
    - `nothing was sent: the installed aoe4ai2 mod is older than the aoe4ai library, so update the mod`: none of the batch's commands ran. Every batch gives this until the mod is updated.
- **Ignored without an error.** The game ignores a `Train`, `Research` or `AgeUp` by upgrade the building can't take now, such as a unit's variant of another age. The agent sees it only as the item missing from the building's `queue`, which can lag by up to 1 s. A unit over the population cap isn't ignored: it waits in the queue.
- **Several `Cancel`s in a batch.** The items behind a cancelled one move up at once, so the next `Cancel` counts from the shortened queue.
- **In `pending_orders`.** `Patrol` shows as a `move`. `Stop`, `HoldPosition`, `DropOff`, `Garrison` and `UseAbility` without a target don't show, so a queued one is missing from the list. Nor does the unloading of a carrier that `Ungarrison` sends to a position. Orders held behind a `Garrison` come last, with `may_drop`. The list empties once the unit is inside something, and orders for units inside show once they are out.
- **Unproven uses.** Some uses have never been tried in a game: [the list](research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).

`CommandScriptWriter(game_dir, seat: str, trace=None, tick=..., disable_command_send=False)` (`aoe4ai.gameshim.command_scripts`) is the sender for the recorder mod: each batch becomes one SCAR script in the game folder that the mod runs on its next tick. `trace` is a [`TraceWriter`](#observabilitymanager-aoe4aiobservabilitymanager) from `get_trace_writer`, which its manager opens and stops. `FileBasedGameShim` builds and confirms one; a script uses it directly only without the shim.

#### Overlapping orders

In one batch, a unit gets only one of the orders that would replace each other:

- An order to that unit alone wins over a group's, whichever comes first. Otherwise the later one wins.
- The rest of a group still get their order. An order left with nobody is skipped.
- Queued orders all go out, in batch order. One behind an order the unit lost follows the order it kept, when that comes earlier in the batch. A kept order that comes later replaces the queued one too.

```python
with shim.new_batch() as cmds:
    cmds.add(HoldPosition([a]))
    cmds.add(Move([a, b, c], x, z))  # b and c walk, a holds
```

These count, without `queued`: `Move`, `Attack`, `AttackMove`, `Patrol`, `Stop`, `HoldPosition`, `Gather`, `DropOff`, `Repair`, `Garrison`, `Build` and `AgeUp` with builders, `Ungarrison` with a position (for the carrier), and `UseAbility`, with a target or without. Everything else goes out as given: `Delete`, `Ungarrison` without a position, `ReturnToWork`, every order to a building, and the abilities that leave a unit's order in place. Those are the formations (`core_formation_*`, `naval_formation_*`): a unit keeps walking through one. Every other ability [counts as interrupting](research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).

A unit left out is reported in the tick's errors: `cmd_0_1: warning: #1 Move: left out, for #2 Stop: 50001`, or `cmd_0_1: warning: skipped #1 Move: left out, for ...` when nobody was left. `commands.jsonl` holds the batch as the agent gave it.

Overlaps are settled from the IDs and `queued` alone, before the game is asked. So when the order a unit keeps is refused in the game, the unit gets none of them.

#### Building

- **Paying.** `Build` takes the cost of what really appears, at once. When it is refused, nothing is paid: too few resources (`not enough wood`), a blocked site, or `the game placed nothing`, such as for a building of a later age. A later `Build` in the batch sees what is left. Only food, wood, gold and stone are charged, not a civ's own currency.
- **Builders.** With `[]`, the building waits for a later `Build(builders, target=id)`. That one, and a queued `Build`, need builders.
- **Walls.** A wall goes from `x`, `z` to the position `to`, which only walls take, and which they need. Each piece is paid for.
- **Gates.** `Build(builders, "building_defense_palisade_gate_eng", target=piece)` puts a gate over a finished piece, which stands until the gate is done. It needs builders, and another piece of the wall nearby to face across it; it takes no bastion. An unfinished piece takes an ability instead: `UseAbility([piece], "core_convert_to_palisade_gate")`, or `core_convert_to_gate` for stone. Each is refused for the other kind of piece.
- **Siege in the field.** Military units build it the same way, by the unit's name: `Build(units, "unit_ram_3_fre", x, z)`. It is refused when the game gives no cost for it. More units can help with `Build(units, target=id)` while its health is below full. It is a unit from the start, so `Cancel` doesn't take it, and `Delete` gives nothing back for it.
- **Cancelling.** `Cancel(building)` and `Delete` give the whole cost back, once. They refuse a gate made by the ability and still being built, since the game itself charged part of its cost. `Cancel` also refuses a building that is finished, already cancelled or destroyed.

`Build` takes `building` with `x` and `z`, or `target`, or a gate with `target`; anything else raises `ValueError`.

#### Letting units out

- **From a building.** `Ungarrison([building])` sends them where the units it makes go: to its `Rally`, then through its `SetUnitOrders`. With neither set, they come out beside the building. A `Rally` or `SetUnitOrders` earlier in the batch counts. A position with a building is refused: use `Rally`.
- **At a rally with a target,** villagers gather a resource, field or animal. Other units attack a wild animal and follow a sheep, a monk picks up a relic, and a scout picks up a carcass, which needs Professional Scouts. Any unit follows an own or allied unit. At a building units let out do what a `Move` onto it has them do. What is queued behind going in, such as `SetUnitOrders`, is held as behind a first `Garrison`, and no warning says so for `SetUnitOrders`. For units the building makes it isn't held: they may skip going in, or go in and never do it. An unqueued order to the units replaces the rally. Anything else they only walk to, which is how a monk captures a holy site. At an enemy unit that is the spot where it stood when the rally was set. Only a market's traders make use of a rally onto a neutral trade post.
- **From a carrier,** such as a ram. They come out where it stands, or with `x` and `z` it moves there first and lets them out at the end.
- **Orders to units inside** are kept until the units are out, with no time limit and whatever brings them out: an `Ungarrison` before or after the order, in any batch, a `ReturnToWork` before it, a player's click, or the holder's destruction, which the units survive.

    ```python
    with shim.new_batch() as cmds:
        cmds.add(Ungarrison([town_center]))
        cmds.add(Attack([s1, s2], target))
    ```

    - **All of a blueprint.** An order has to name every unit of a blueprint in that holder, which keeps one list of orders per blueprint. A unit that goes in while others of its blueprint are inside gets the list too.
    - **What replaces what.** An unqueued order replaces the blueprint's list, the rally and `SetUnitOrders` included. With `queued=True` it joins the end, behind those. A formation joins the list and replaces nothing.
    - **`Ungarrison` with a position** takes the rally's place, with the queued orders behind. After an unqueued order it changes nothing.
    - **`ReturnToWork`** drops what was kept for the villagers before it, the rally included, also from earlier in the batch. A later `Ungarrison` doesn't bring the rally back. An unqueued order after it replaces going back to work. A queued one waits until the villager is on its way back, and follows that, also when a later batch sends it during the wait. Gathering has no end, so a villager that gathers again doesn't get to it.
    - **Once out,** the units get the list one tick after the first one they are seen outside: the first order replaces their walk out and the rest are queued behind it. An order sent in between joins the list as if they were still inside, but may name only some of them. When nothing was kept, the units go on with their own walk out, and an order sent in between, other than a formation, replaces it one tick later, also with `queued=True`. A player's own order in between drops the list. An order whose target is gone by then is reported in that tick's `errors`, and the rest still go out.
    - Units outside get a group's order at once.
    - A `Build` or `AgeUp` that places something can't wait, and leaves out the units inside or on their first tick outside: `<id> is still inside <holder>, and this can't wait for it: send it in a batch once it is out`, or `<id> is only just out of <holder>, and ...` on that first tick and, for a queued one, while the villager waits to go back to work. Helping with an unfinished building or siege can.
- Units a player lets out get nothing from the mod when no orders are kept for them.
- A holder with nobody to let out is reported, and the others still let theirs out: `no unit inside <id>`, or `no villager inside <id>` for `ReturnToWork`.

#### Orders for new units

`SetUnitOrders` orders are `Move([], x, z)`, `Gather([], id)`, `Attack([], id)` and `Garrison([], id)`: they name no units, and their `queued` changes nothing. A `Gather` of a relic is for monks, and shows as an `ability` in `unit_orders`. Each new unit, and each one `Ungarrison` lets out, gets them queued behind its walk to the rally point.

```python
with shim.new_batch() as cmds:
    cmds.add(Rally(building, (x, z)))
    cmds.add(SetUnitOrders(building, [Gather([], tree)]))
```

- Every call replaces the building's list, `[]` clears it, and so does a new rally. So send the `Rally` first; both can go in one batch.
- A `Move` takes a position only, an `Attack` a unit, animal or building, and a `Garrison` a building or carrier. A `Garrison` has to be last, since the game skips one with orders behind it. Another kind of command, or an order that names units, raises `ValueError`. A target inside something is refused in the game.
- It needs the recorder's tick export: with the Watcher's `--disable-tick-export` it is refused.

#### Abilities

`ABILITY_TARGETS` in `aoe4ai.gameshim.commands` lists the abilities known to need a target and what it can be: `"squads"` a unit or animal, `"entities"` a building or object, `"pos"` a position. Those with an empty entry, such as `monk_conversion`, are used on the units themselves: give them no target, and only units as actors.

An ability not in the table is sent as asked. If it needs a target and gets none, it fires and does nothing, with no error.

A campfire, `deploy_campfire_eng`, always goes at the unit's feet, with or without a position.

The game may drop repeats of one ability in a batch: three identical market trades made one trade. Send a repeat in a new batch.

### `Gameshim` (`aoe4ai.gameshim.shim`)

One object for an agent's seat that is both a `TickProvider` and a `CommandSender`, plus `ready()`. `ready()` tells the game this agent decides from the next tick; the mod holds the game at its start, paused behind a "Waiting for the agent" message, until every agent seat is ready. Call it once caught up.

- `CombinationGameShim(ticks, commands, ready=None, mode=AgentMode.UNSPECIFIED)` joins any provider and sender, and calls `ready` once on the first `ready()`. `stop()` stops the provider.
- `FileBasedGameShim(game_dir, seat, observability, agent_id=None, started_at=None, disable_command_send=False, mode=AgentMode.UNSPECIFIED)` is the recorder mod's: a `TickFileReader` and a `CommandScriptWriter` on `game_dir` for `seat`. It confirms each tick's executed scripts before the tick reaches the agent's callbacks. For every seat but `0`, each snapshot is narrowed to the seat's view before the game log and the callbacks see it ([Visibility filter](#visibility-filter)); seat `0` runs in `shim_only` mode, unfiltered. `ready()` writes `agent_<seat>.json` to the game folder, retrying on the next call when the write fails. `agent_id` defaults to `agent_<seat>`. A `game_dir` of `None` (no `--game-dir`) raises `ValueError`.
- `observability` is the [`ObservabilityManager`](#observabilitymanager-aoe4aiobservabilitymanager) its [trace files](#trace-files) come from, as component `gameshim`. The caller builds it and stops it after `shim.stop()`; the shim never does.
- `FileBasedGameShim.terrain()` returns the [`Terrain`](#terrain-aoe4aigameshimterrain) the seat's team has explored.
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

- **Seat's player.** The one the lobby's `seats` gives for the seat. Another player is on its team when their last reported `team`s match, so only once both have been reported. With a lobby that lacks the seat (a mod build that doesn't write `seats`, or `errors_lobby.json`) it logs `[VisibilityFilter] No player ID in the lobby for seat=<n>; dropping every item`. When the lobby's `seat_numbering` isn't `lobby_slot`, it logs `[VisibilityFilter] The lobby's seats aren't lobby slots: the game runs an older mod build.`, and the mod has to be rebuilt from the same version of this repo as the library. In both cases the seat gets no items, no `view` and only the public fields of every player.
- **Players.** The changes of the seat's player and its team in full; the others' public fields, `name`, `race`, `team`, `alive` and `age`, so never another team's `explored`.
- **Sight.** The seat sees an item while its `visible` is `true` under the seat's key. A squad inside a building, ram or ship is visible to whoever sees its holder, as the game's panel shows an opponent's garrison. The recorder sends nothing for an item that didn't change, so an item missing from a delta keeps its place.
- **Items.** While the seat sees an item, its patch is kept, with or without a `visible` key, with `visible`, `selected` and `on_screen` cut to the seat's key; a removal (`null`) is kept too. Another team's item comes without `queue`, `unit_orders`, `rally`, `order`, `pending_orders` and `carried_resources`, in sight or not. Its `contents` comes whole, and the squads inside are ordinary items in sight, with their `blueprint` and `garrison`. When it leaves sight only `{"visible": {"<seat's player>": false}}` is sent. Nothing is sent for an item the seat doesn't see: one first reported unseen, a patch that leaves it unseen, or a removal out of sight.
- **Rest.** The lobby passes through, and [`terrain()`](#terrain-aoe4aigameshimterrain) gives only what the seat's team has explored. `view` only when the seat's player is the lobby's `local_player`; `executed_script` only the seat's scripts. `errors` starting with `unknown ` are dropped, since an unknown landmark or upgrade may be an opponent's, and those starting with `unit_orders of player <player id>: ` come only to the seat whose own player that is. A command script's, starting with `cmd_<seq>_<seat>: `, come only to that seat.
- **Events.** The seat's team's come whole. Of the others':

    | Event | The seat gets it |
    |---|---|
    | `GE_BuildItemComplete`, `GE_UpgradeStart`, `GE_UpgradeCancelled`, `GE_UpgradeRemoved`, `GE_UpgradeComplete` except an age-up's, `GE_SquadCommandIssued`, `GE_EntityCommandIssued`, `GE_PlayerCommandIssued`, `GE_PlayerAddResource` | Never, also with the building or unit in sight. The filter drops them whatever the game's own screen shows |
    | `GE_ConstructionStart`, `GE_ConstructionComplete`, `GE_ConstructionCancelled`, `GE_AbilityExecuted`, `GE_SquadKilled`, `GE_EntityKilled` | While the site, the unit using the ability or the victim is in sight, the tick it appears or dies included. This goes for the world's items too, such as a deer |
    | `GE_UpgradeComplete` of `feudal_age`, `castle_age` or `imperial_age` | Always, as the player's `age` is. Unless the building the player aged up with is in sight, its `executer` is only `{"player": <id>}`. An upgrade a civ picks its age-up by, under its own name, falls under the first row, so nothing tells the agent which one was picked |
    | Any whose player or item the filter can't tell: `GE_Ping`, `GE_BroadcastMessage`, `GE_TradeRouteCompleted`, or one naming an item the recording never held | Always |

    A kept event comes whole, so its `target` or `killer` can name an item out of sight.

**An item coming into sight replaces what the Agent held for it.** Whenever an item comes into sight, or changes `owner` while in sight, the filtered tick holds the item's whole current state, plus a `null` for each field, nested ones too, that the Agent still holds from when the item last left sight, or from before the new owner, and the item no longer has. A first sighting has no such nulls. The tick is a plain merge patch (RFC 7396): once folded, the Agent's item equals the item's current state, less what the filter removes. This also holds when the item was removed out of sight and its ID reused. While an item is out of sight the Agent keeps what it last saw, with only `visible` turned `false`. An item that flickers in and out of sight costs its whole state each time it reappears.

#### `Terrain` (`aoe4ai.gameshim.terrain`)

`FileBasedGameShim.terrain()` gives the map as far as the seat's team has explored it by the last snapshot, and the rest as `UNKNOWN`; the null agent gets the whole map. It is `None` until the mod has written the file, some ticks into the game. What it returns doesn't change, so call it again to see newly explored ground. Call it only once a snapshot has arrived: a reused game folder holds the last game's file before that.

| Member | Meaning |
|---|---|
| `at(x, z)` | `(Ground, height)` at a position, `(Ground.UNKNOWN, None)` where it is unexplored, or `None` off the map |
| `cell` | Side of a square cell in world units. The map is centred on 0,0 |
| `ground`, `height` | One row per z, lowest first, holding one `Ground` letter or height per x, lowest first. An unexplored cell's height is `None` |
| `explored_cell` | Side in world units of a cell in the ticks' `explored` rows, which are coarser than `ground`'s |
| `only(explored)` | A copy with every cell unknown but the explored ones. `explored` is a dict that `add_explored(explored, rows)`, from the same module, fills from each tick's `players[<id>].explored`. `terrain()` does this already; it is for reading a recording |

`Ground` is `LAND` (`.`), `IMPASSABLE` (`#`, a cliff or the map's edge), `SHALLOW_WATER` (`~`, units can cross it), `DEEP_WATER` (`=`) or `UNKNOWN` (`?`, not explored). Ground under a tree or building is `LAND`: what stands on it is in the ticks.

#### Trace files

`FileBasedGameShim` writes `gamestate.jsonl` and `commands.jsonl` in its manager's folder, off the caller's thread, and for the null agent saves `terrain.json` there. A line the disk can't take is logged and skipped; the agent never waits on it.

**Meta lines.** Every `.jsonl` file an `ObservabilityManager` writes, these two and an agent's own, holds meta lines between its data lines. A reader skips any line with a top-level key starting with `$`; data lines keep the shapes below.

- **Header.** Each process that opens the file first appends `{"$component": <component>, "$library": <aoe4ai's package version, or null>}`, so line 1 is a header. Another one follows mid-file where a later process began, or where another implementation of the component [took over](#swapping-an-implementation); each header applies to the lines after it. `<component>` is `{"name", "implementation", "version", "fingerprint", "config", "children"}`: the component writing the file, which implementation of it (a class name, or a module name for code without a class), its semver `VERSION`, the [fingerprint](component-versions.md#fingerprint) of its code last recorded for that version (`null` when there is none), its config at the time, and its sub-components in the same shape.
- **Config change.** `{"$config": <config>, "component": <name>, "tick": <int or null>}` is appended to every file of the component when its config changes; the lines after it were written under the new config.

Both `.jsonl` files are written by component `gameshim` (`FileBasedGameShim`), whose config is `{"seat", "mode", "disable_command_send"}`. Setting `mode` or `disable_command_send` on the shim appends a `$config` line when the value changes, with `tick` the highest tick delivered so far, `null` before the first.

| File | Contents |
|---|---|
| `gamestate.jsonl` | Every delivered snapshot's `data`, one per line in delivery order: the lobby, then the ticks, with each tick's `errors` attached. Exactly what the agent's callbacks got: a seated agent's is filtered to its seat's view; the null agent's is the whole game and replays it without the recorder's ring files |
| `commands.jsonl` | One line per closed batch, as in the table below |
| `terrain.json` | Null agent only: a copy of the game folder's [`terrain.json`](#game-folder), the whole map, saved once the mod has written it. Missing when the game ended before that. A seated agent's folder never holds it, since it shows unexplored ground |

| Field | Meaning |
|---|---|
| `tick` | The highest tick delivered when the batch closed: the state the agent decided from |
| `file` | The command script's name, `null` while `send_disabled` |
| `send_disabled` | `disable_command_send` was set: the batch never reached the game |
| `commands` | Each command's `to_dict()` |

A batch that failed to write its script is left out.

**What a player had explored, from a saved run.** The null agent's folder is enough. Fold the player's `explored` rows from every line of `gamestate.jsonl`, then narrow the map with them:

```python
import json
from pathlib import Path

from aoe4ai.gameshim.terrain import add_explored, load_terrain

run = Path("<runs dir>/<date>/<time>/agent_null")
explored = {}
with open(run / "gamestate.jsonl", encoding="utf-8") as lines:
    for line in map(json.loads, lines):
        if any(key.startswith("$") for key in line):
            continue
        add_explored(explored, line.get('players', {}).get("<player ID>", {}).get('explored', {}))
terrain = load_terrain(run / "terrain.json").only(explored)
```

### `ObservabilityManager` (`aoe4ai.observability.manager`)

Hands out one agent's trace writers and stamps each trace file with the component that writes it ([Meta lines](#trace-files)). `aoe4ai.observability` exports it, `Component` and `ComponentDetails`. Writers come only from a manager; never build a `TraceWriter` yourself.

| Member | Meaning |
|---|---|
| `ObservabilityManager(trace_dir)` | A manager writing into `trace_dir`, created on the first writer |
| `ObservabilityManager.from_args(args)` | The manager for arguments parsed with `add_watcher_args`: on `--trace-dir`, else `<game-dir>/agent_<seat>/`. Raises `ValueError` without either |
| `get_trace_writer(details, trace, encode=json.dumps)` | The `TraceWriter` for `<trace_dir>/<trace>.jsonl`, `details` being a `ComponentDetails`. A new writer writes the header first. A trace file belongs to one component name: asking again for the same `trace` under that name returns the same writer, so code without a place to keep it can ask on every call; another name raises `ValueError` naming both. `details` that differ from the name's last ones are recorded: only another `config` as `record_config` does, anything else as a [swap](#swapping-an-implementation). `encode` is ignored on a repeat call: the file keeps the encoder it was opened with |
| `record_config(name, config, tick=None)` | Appends a `$config` line to every trace file of component `name` when `config` differs from its last one. A name with no trace files yet is logged and skipped |
| `save_copy(path)` | Copies a file into `trace_dir` under its own name, replacing one already there. It gets no meta lines. Raises `OSError` when it can't, which can leave part of the file |
| `stop()` | Flushes and stops every writer it handed out |

`TraceWriter` (`aoe4ai.observability.writers.trace`) has `record_trace(item)`, which queues one line, `encode(item)`, and returns at once. A file that can't be opened turns the writer off, and a line that fails to encode or write is skipped, both logged; neither raises.

A component is described by:

- **`Component`** (`aoe4ai.observability.component`), the base for a class that writes traces. A component's interface subclasses it and sets `NAME` once; each implementation inherits the name and sets only its own `VERSION` (semver, [bumped once per branch](component-versions.md#bump-a-component) that changes its code), as in the [example](#defining-a-component). The `implementation` in the header is always the class name, not a field to set. A subclass can override `config()`, the settings that change what it produces (model, prompt, seat, ...), and `children()`, its sub-components as `ComponentDetails`. `details()` returns it as `ComponentDetails`, to pass to `get_trace_writer`.
- **`ComponentDetails(name, version, module, config={}, children=[], implementation="")`**, the same as plain data, for code without a `Component` class. `module` is the dotted name of the imported module that defines it, usually `__name__`; its file locates the version lock. `implementation` defaults to `module`; `Component.details()` gives the class name. The bump script records only classes, so code without one has a `null` fingerprint.

The version lock, the script that bumps a component (`aoe4ai.observability.bump`) and the test that catches a stale lock entry are in [component-versions.md](component-versions.md).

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
