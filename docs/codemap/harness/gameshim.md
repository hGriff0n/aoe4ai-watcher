# Game shim

`src/aoe4ai/gameshim/` (TickProvider, CommandSender, Gameshim, Traces), `src/aoe4ai/client.py` (`WatcherIpcClient`) and `src/aoe4ai/watcher/` (Watcher, Game backend, Session, Facts, datastore, IPC) are the boundary with the running game. The Watcher's entry point is `src/aoe4ai/__main__.py` (`python -m aoe4ai`). This file covers their internals; the contract an agent script relies on is [interface.md](../../interface.md).

| Module | Contents |
|---|---|
| `session.py` | `Session` (log lines to launches and messages) and `read_datacrc` |
| `watcher.py` | `Watcher`: tailing, the Agent processes and their table |
| `backend.py` | `GameBackend` and `RecorderModBackend`: what the Watcher needs from the game's mod |
| `datastore.py` | Reads and writes the recorder's text datastore (`luadata`) |
| `facts.py` | The Fact arguments and their parsers, shared by the agent script's arguments and `facts` messages |
| `ipc.py` | The wire format and the message `Registry`, shared by both sides |
| `ipc_server.py` | `AgentServer` and `AgentHandle`, the Watcher side |
| `ipc_client.py` | `AgentClient`, the Agent side's connection |
| `client.py` | `WatcherIpcClient`, `add_arguments` and the silence timeout, over `AgentClient` |
| `provider.py` | The `TickProvider` interface and `TickSnapshot` |
| `tick_file_reader.py` | `TickFileReader`, the `TickProvider` over the recorder's files |
| `commands.py` | `Aoe4Command`, the commands, `CommandBatch` and the `CommandSender` interface |
| `command_scripts.py` | `CommandScriptWriter`, the `CommandSender` over the mod's command scripts |
| `shim.py` | `Gameshim`, `CombinationGameShim` and `FileBasedGameShim` |
| `trace.py` | `TraceWriter`, which appends an Agent's trace lines to a JSONL file off the caller's thread |

## Watcher

`Session` turns the game's log lines into launches and IPC messages and does no I/O, so tests feed it sample text. `Watcher` tails the log, reads `DataCRCNNN.txt` and owns the Agent processes.

### Tailing

Each time the client starts, the game makes a `LogFiles/AoE4_<session>/` folder and writes that session's log to `warnings.*.txt` in it, alongside its `DataCRCNNN.txt` files; it also rewrites `<documents root>/warnings.log` with the same lines. The Watcher tails the session folder's `warnings.*.txt`, polling every 0.25 s and opening it on each poll.

- **First poll.** The Watcher follows the newest session folder, by creation time, and passes the log's existing complete lines to `Session.prime`. `prime` feeds them through the usual parsing with launches and messages switched off, so the Steam name and the last game's Facts are read and nothing from past games is sent. If the last game launched its Agents (its `GAME -- Starting mission` line is in the log, with agent seats) and has no `GAME OVER` or `GameObj::ShutdownGameObj` yet, it then launches that game's Agents again, for the same seats, with every Fact read so far. A game still loading launches when its `Starting mission` line arrives, as usual. The log is tailed from there.
- **New session folder.** The client restarted. `Session.restart()` sends `game_over` `shutdown` to a running game and forgets the Steam name, and the Watcher switches to the new folder's log, read from its start. A Watcher started before the client therefore reads the whole session.

Lines are read in both formats the game writes, so either file works as test input:

| File | Line prefix |
|---|---|
| `LogFiles/AoE4_<session>/warnings.*.txt` (tailed) | `hh:mm:ss.mmm   `, or blanks for some lines |
| `<documents root>/warnings.log` | `(I) [hh:mm:ss.mmm] [thread]: ` |

### Recorder settings

On `run()` the Watcher calls `GameBackend.setup()`; `RecorderModBackend`'s writes the ring size (`--ring-size`) as `ring` into the recorder's datastore, `<documents root>/Users/<profile>/datastore/aoe4ai_recorder.rlt`, for every profile folder, since the game reads the signed-in profile's. A file whose `ring` already matches is left alone; otherwise the field is set and the file's other keys are kept, logging `[Watcher] Set recorder ring_size=<n> datastore=<path>`. With no profile folder it logs `[Watcher] No profile for the recorder's datastore users=<path>` and writes nothing. The recorder reads the file at each game's start ([recorder.md](../gamemod/aoe4ai2/recorder.md#ring-size)), so a game already running keeps its ring. `datastore.py` writes the file in the game's layout, `LuaDataStore = {aoe4ai_recorder = {...}}`.

### Game start

A game's load shows in the log as, in order:

```
GAME -- Win Condition Name: aoe4ai2
...
MapGen -- Generating with biome subtropical_eastern
MapGen -- Generating with layout dry_arabia
MapGen -- Generating with size map_size_416
MapGen -- Generating with player count 2
...
Player 1 (team 2): 2 A.I. Intermediate, japanese_ha_sen
Player 2 (team 1): hGriff0n, english
...
GAME -- Starting mission:
```

- **Map.** Once the `MapGen` block has given biome, layout, size and player count, the game is generated: its map Facts are kept, and the next `MapGen` line starts a new game. The first `MapGen` line's time of day is the game's `started_at`, dated to the latest moment at or before the Watcher read it, so a line logged before midnight keeps the previous day (`started_at_from`).
- **Recorder check.** The last `GAME -- Win Condition Name` before the block names the game mode. Only an `aoe4ai2` game (`RECORDER_WIN_CONDITION`) gets Agents. Otherwise, including when no name was read, the Watcher logs `[Session] Skipped game without the recorder win_condition=<name>`, launches nothing and sends nothing for that game. An Agent that gets no ticks anyway runs until the Watcher sends it `game_over` (`superseded`, `shutdown` or `match_end`); silence starts only at the first tick.
- **Players.** Once the Watcher has read as many `Player N (team T): <name>, <civ>` lines as the player count, it keeps `player` and `local_player`. The local player is the one named in `GAME -- Current Steam name is [<name>]`; with no match only `player` is kept.
- **Launch.** At `GAME -- Starting mission` the Watcher reads the session folder's newest `DataCRC*.txt`, ignoring one last written before `started_at`. The game writes one `DataCRCNNN.txt` per game at the end of loading, after the `MapGen` block. From it come `game_speed`, `win_conditions` and `fog_of_war`, the lobby slots' teams (`playersetuparray` `team` values) for the kill lookup below, and the lobby options, from which `GameBackend.seats` gives the agent seats (`RecorderModBackend`: every `option_agent_seat_<n>` set to 1, [lobby options](../gamemod/readme.md#lobby-options)); seats above the player count are dropped. The Watcher then launches one Agent per seat with every Fact read so far. With no file, or no seat, it logs why and the game is skipped like a non-`aoe4ai2` one. With no file the seats are unknown, so a game whose lobby turned some on stays paused at its start ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md#sequence)).

The Agents launch at `Starting mission` rather than at the `MapGen` block because the seats are lobby options, which only `DataCRCNNN.txt` gives the Watcher.

The launch needs the `MapGen` block. Every game in the logs on hand that logged a `GAME -- Win Condition Name` also logged a `MapGen` block, except two `rogue_mode` games on scenario maps (`GAME -- Scenario: data:scenarios\rogue\...`), which logged none. An `aoe4ai2` game with no `MapGen` block launches no Agent.

### Facts

Facts are what the native logs say about a game that the Agent uses. Each is an agent script argument with an argparse `type=` parser, and can also arrive in a `facts` message keyed by the argument's dest name (`map_layout`, `local_player`), where the same parser checks it: `parse_facts_message` passes a message value to the argument's parser as its argument text, a list as a comma-separated string and a player object as JSON. An unknown key is logged and skipped. `to_args` and `to_message` are the Watcher's inverses. A Fact is added to `add_fact_arguments` when the Agent first uses it.

| Argument | Source |
|---|---|
| `--player '{"id": 2, "name": "hGriff0n", "civ": "english", "team": 1}'` (repeated; a list of objects in a message) | `Player N (team T): <name>, <civ>` lines. `id` is the log's player number `N`, the one `Core_SetPlayer*` lines use; `team` is the log's `T`. `Player.parse_arg` checks the four keys and their types |
| `--local-player <id>` | The `--player` id whose name matches the Steam name |
| `--map-layout`, `--map-biome`, `--map-size` | `MapGen -- Generating with layout` / `biome` / `size` |
| `--game-speed <n>` | `DataCRCNNN.txt` `option_gamespeed`; the Simrate |
| `--win-conditions <name,...>` | `DataCRCNNN.txt` `option_win_condition_*` options set to 1 (`conquest`, `regicide`, `religious`, `wonder`) |
| `--fog-of-war <n>` | `DataCRCNNN.txt` `option_fow` |

To join these players to the recorder's tick `players`, match by `name`: the log numbers players in `World_GetPlayerAt` order from 1, while `players` is keyed by player ID (`"1003"`), and the log's team is the recorder's `team` plus one.

### Signals

After `GAME -- Starting mission`, the Watcher sends the current game's Agents:

| Line | Message |
|---|---|
| `SimulationController::Pause 1` / `Pause 0` | `paused` / `resumed` |
| `World_KillPlayer - Player [<slot>] killed ...` followed by `Player [<name>] killed on game tick [<n>] due to [<reason>]` | `player_killed`, with the player found by slot |
| `Player [<name>] killed on game tick [<n>] due to [<reason>]` alone | `player_killed`, with the player found by name. A quit logs only this line, with reason `network abort` |
| `GAME OVER` | `game_over` `match_end`, with `winners` and `losers` from the preceding `Core_SetPlayerVictorious() - Player <n> wins` and `Core_SetPlayerDefeated() - Player <n> defeated` lines |
| `GameObj::ShutdownGameObj` | `game_over` `shutdown`, unless this game already got a `game_over`. In the logs on hand it follows every game, whether it reached a result or the player quit, except one (10/17) whose log ends without it |

Kills before `Starting mission` are the tick-0 `unused player` slots and send nothing. The log names a player three ways:

- **Player number**, in `Player N (team T)` and `Core_SetPlayer*` lines: the `--player` id.
- **Slot**, in `World_KillPlayer` lines: the order of `playersetuparray` in `DataCRCNNN.txt`, from 1. `_player_in_slot` maps a slot to the one player whose team is the slot's `team` plus one, so it finds the player only in a 1v1; otherwise the kill falls back to the name.
- **Name**, in `Player [<name>] killed` lines.

### Agent processes

The Watcher launches each Agent as `uv run --frozen --project <script's folder> <--agent-script> ...` ([building.md](../../building.md#aoe4ai-package)), with `PYTHONUNBUFFERED=1` and without the Watcher's own `VIRTUAL_ENV`, detached and without a console window (`CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP` on Windows, `start_new_session` elsewhere; not `DETACHED_PROCESS`, because a venv's `python.exe` is a launcher whose child Python opens a console of its own when its parent has none), with a trace folder of its own, `<runs dir>/<date>/<time>/<agent id>/`: one folder per game, `YYYY-MM-DD/HH-MM-SS` from its `started_at` (the game's id), and one subfolder per Agent, passed as `--trace-dir`. It holds:

| File | Written by | Contents |
|---|---|---|
| `agent.log` | The Watcher | The Agent's stdout and stderr |
| `gamestate.jsonl` | `TickFileReader` | The [game log](#game-log) |
| `commands.jsonl` | `CommandScriptWriter` | The [command trace](#command-trace) |

The agent id is `agent_<seat>`, so a game's trace folders, its ready files and its command scripts share their numbers. The Agent gets it as `--agent-id` and sends it in `hello`, and the Watcher's and Agent's log lines carry it as `agent=<id>`, so a line ties back to its folder. The runs dir is `--runs-dir`, by default the main checkout's `data/runs`, also when the Watcher runs from a git worktree.

Once per game, before launching, the Watcher adds `GameBackend.agent_args(started_at)` to every Agent's arguments. `RecorderModBackend`'s is `--game-dir`: it names the game's folder and creates it (`claim_game_dir(started_at)`), zero-padded to four digits, where `n` is `last_game.txt`'s number, 0 when the file is missing or unreadable, as the recorder reads it:

- `<recorder root>/game_<n>` when `last_game.txt` was last written at or after the game's `started_at`: the recorder's `OnInit` has already taken this game's number.
- `<recorder root>/game_<n+1>` otherwise: the recorder takes the next number in its `OnInit` ([recorder.md](../gamemod/aoe4ai2/recorder.md#output-location)), at about the time of the `Starting mission` line that launches the Agents, so either order works. A counter written since `started_at` by anything but this game's `OnInit` breaks it.

Every Agent of the game gets the folder as `--game-dir` and its seat as `--seat`, and writes its ready file there for the mod's start-of-game wait ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md)).

The Watcher keeps a table of every Agent whose process is still running, keyed by game id, the game's `started_at` (`AgentServer.games`). A game holds one Agent per agent seat, each with its own connection and queue. Only one game runs at a time: the newest game is current, and `Session` messages go to its Agents.

- **New game.** Before launching, the Watcher sends `game_over` `superseded` to every Agent in the table whose game isn't over (`_close_agents`). A disconnected one gets it when it reconnects.
- **Exit.** Each poll drops the Agents whose process has exited. One that exited before its game was over is that player disconnecting, logged as `game_over reason=agent_exit`. Ending the match in AoE4 belongs to the Command channel.
- **Overdue exit.** An Agent still running `AGENT_EXIT_GRACE` (30 s) after its game was over (it was sent `game_over` or sent its own) is killed with its children (`taskkill /T` on Windows, its process group elsewhere), logged as `Killed agent still running after game_over`. Killing `uv` alone would leave the agent's Python running.
- **Watcher stop.** Ctrl+C sends `game_over` `shutdown` to every Agent still playing, waits up to `AGENT_EXIT_GRACE` for them to exit, then kills the rest. On Windows the Watcher also puts itself in a job that kills every process in it when the Watcher exits, so Agents (launched into the job) die with a Watcher that is killed, crashes or has its console closed. If the job can't be set up, it logs `Agents can outlive the Watcher` and runs on.

## IPC

The Watcher is the single producer and each Agent a consumer of its own messages: it listens with one `multiprocessing.connection.Listener` on localhost, on a port the OS picks, passed to every Agent as `--ipc`, and `AgentServer.send(game, msg)` sends to each Agent of one game. Messages are JSON objects `{'type': ..., ...}` sent with `send_bytes`/`recv_bytes` and dispatched by `type` through a `Registry`; an unknown type is logged and ignored. On the Watcher side the handler also gets the sender's `AgentHandle`. A new message type is one `registry.on(type, handler)` call on the receiving side.

The messages and their fields are in [interface.md](../../interface.md#ipc-messages). The Watcher refuses a `hello` whose game and agent id aren't in its table, and marks an Agent over on a `game_over` in either direction.

`WatcherIpcClient` wraps `AgentClient` and its `Registry` for the agent script ([interface.md](../../interface.md#watcheripcclient-aoe4aiclient)). `AgentClient` reconnects every second (`RECONNECT_DELAY`) while the Watcher is unreachable or the connection drops. While an Agent is disconnected, `AgentServer` queues its messages and sends them in order after its next `hello`, so messages sent before an Agent connects wait for it. The Agent's own sends are not queued; `send_game_over` retries for `SEND_WAIT` (5 s), longer than `RECONNECT_DELAY` so one reconnect fits.

The silence timeout's clock (`_Silence`) starts at the first live tick `watch` sees and is checked every `POLL_SECONDS` (0.5 s) on the `silence` thread. A `game_over` from the Watcher and the timeout both go through `_end`, so `on_game_over` fires once.

## Game backend

`GameBackend` is what the Watcher needs from the game's mod; tailing, `Session`, Facts, IPC and the Agent processes work from AoE4's own logs and don't change with it. `Watcher` takes one (`RecorderModBackend` by default) and calls `setup()` on `run()`, passes `seats` to `Session`, and adds `agent_args(started_at)` to each launch. A new mod is one `GameBackend` subclass.

| Method | `RecorderModBackend` |
|---|---|
| `setup()` | Writes the ring size to the datastore ([Recorder settings](#recorder-settings)) |
| `seats(options)` | `option_agent_seat_<n>` options set to 1, from `DataCrc.options` |
| `agent_args(started_at)` | `--game-dir` from `claim_game_dir` ([Agent processes](#agent-processes)) |

## TickProvider

`provider.py` holds the interface and `tick_file_reader.py` the file implementation; a shared-memory or API provider can replace the files behind the same interface ([interface.md](../../interface.md#tickprovider-and-ticksnapshot-aoe4aigameshimprovider)). The base class keeps the `on_new_tick` and `on_caught_up` callbacks; an implementation calls `_deliver(snapshot)` and `_caught_up()` from its own thread.

### `TickFileReader`

The reader reads only the game folder it is given (`--game-dir`, which the Watcher names and creates: [Agent processes](#agent-processes)). Files last written before `--started-at` are skipped, so a reused folder's leftover files are never delivered.

- **Watching.** `start` starts a thread (`state-poll`) that snapshots the game folder, not its subfolders, with `watchdog`'s `DirectorySnapshot` every `POLL_SECONDS` (0.05 s) and handles each poll's created, modified and moved-in files together. The first poll compares with an empty folder, so files written before the start arrive too, as `fast_forwarding` snapshots; later polls' snapshots are not `fast_forwarding`. `stop` stops the thread and waits for it.
- **Lobby.** `lobby.json` is delivered once it parses with `local_player` or `map`; the recorder's `{}` placeholder waits. When the recorder failed to build the lobby, `errors_lobby.json` is delivered as the lobby instead, as `{"errors": [...]}`. Ticks that arrive before it wait and follow it in number order.
- **Ticks.** A poll queues its tick files' numbers; no file is opened yet. The reader then takes queued files in write order, which the numbers give: the lowest number above the highest delivered tick's file, or, when none is above it, the lowest number, where a ring wrapped ([recorder.md](../gamemod/aoe4ai2/recorder.md#tick_nnnjson)). A file is opened only when it is next. A poll's files are all queued before any is opened, so a tick never overtakes the one before it. Following the file numbers works with any ring size and with no ring, so the reader doesn't know the ring size. Ticks queued before the lobby wait for it. The opened file's `tick` field is the tick's identity, never the file name, so the recorder may reuse files. A number already delivered is dropped. The tick's errors file, `errors_NNNNNN.json` under the tick's number (not the tick file's ring slot), which the recorder writes first, is read with it and attached as the tick's `errors`.
- **Gaps.** A tick more than one above the highest delivered logs `[TickFileReader] Gap ticks=a..b` for the numbers skipped. Either the recorder lapped those ring files before they were read, and they are lost, or they arrive later as late ticks.
- **Partial writes.** A file that fails to parse leaves the queue; the poll that sees its next change to mtime or size queues it again.
- **Shape checks.** A file whose top level isn't an object, or a tick without an integer `tick`, is logged and skipped. Full `schemas/tick.schema.json` validation runs only in tests.

### Game log

Given a path (`gamestate.jsonl` in the Agent's `--trace-dir`), `TickFileReader` appends every snapshot it delivers to it as one JSON line, in delivery order: the lobby first, then the ticks, a late tick where it was delivered. Each line is the snapshot's file text re-serialized, with the tick's `errors` attached when it has any, so a game log replays the game without the tick files, which a ring overwrites.

A `TraceWriter` writes it ([Traces](#traces)), logging as `[TickFileReader] Game log`.

## CommandSender

`commands.py` holds the interface and `command_scripts.py` the implementation over the mod's command scripts ([commands.md](../gamemod/aoe4ai2/commands.md)); a Simulator Backend can replace it behind the same interface. `CommandSender.new_batch` handles batching, `disable_command_send` and the trace; an implementation only provides `_send(commands)`, returning the name the batch went out under or `None` when it wasn't sent. Batches and commands as the agent uses them are in [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands). `Move` is a placeholder for testing the sender until the command probe ([command-probe.md](../../plans/command-probe.md)) settles the command set.

### `CommandScriptWriter`

`FileBasedGameShim` opens one for its seat. Each batch becomes one script, `cmd_<seq>_<seat>.scar` in the game folder, `seq` counting from 0; the mod runs it with `P` set to the seat's player ([commands.md](../gamemod/aoe4ai2/commands.md#scripts)).

- **Translation.** `_TRANSLATORS` maps each command class to a function returning its SCAR call and the squad and entity ids it needs handles for. A command with no translator is logged and left out; a batch with none that translate writes nothing. A new command is a dataclass plus one `_TRANSLATORS` entry.
- **Script layout.** The script first looks up a handle for every id its commands use, then runs each command in its own `pcall`. A command whose squad or entity is gone, most often killed since the last tick, is skipped and reported as `skipped #<i> <Type>: no squad <id>` (or `no entity`), `<i>` being its place in the batch from 1. The script returns these messages and each failed command's error, which the mod writes to the tick's errors file ([commands.md](../gamemod/aoe4ai2/commands.md#errors)). `tests/fixtures/cmd_0_1.scar` is a script the writer's test expects verbatim and the mod's test (`modtest-framework/tests/test_command_scripts.py`) runs, so both sides test the same text: a layout change updates the fixture.
- **Writing.** A script is written to `.tmp` and renamed into place, so the mod never reads half a script. `seq` goes up only after a successful write, since the mod looks only for the next `seq` and would never run one past a gap. A failed write logs `[CommandScriptWriter] Write failed` and drops the batch.
- **Confirmation.** `FileBasedGameShim` passes each tick's `executed_script` to `confirm`, which deletes this player's scripts up to the highest `seq` named. The mod deletes each script it runs; this removes one it left behind.

### Command trace

Given a path (`commands.jsonl` in the Agent's `--trace-dir`), each closed batch that was sent, or held back by `disable_command_send`, is appended as one line; its fields are in [interface.md](../../interface.md#trace-files). A batch whose send failed isn't traced. A `TraceWriter` writes it, logging as `[CommandSender] Command trace`.

## Gameshim

`CombinationGameShim` forwards the `TickProvider` calls to its provider and the `CommandSender` calls to its sender, so it never runs either base class's own state. `FileBasedGameShim` registers its confirm callback on the `TickFileReader` before passing it on, so `confirm` and the command trace's tick (the highest tick delivered) are updated before any agent callback sees the tick. Its ready file holds `{"agent": <agent id>}`; the mod only checks the file is non-empty ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md#ready-files)).

## Traces

`TraceWriter` appends one line per item from a daemon thread, so the caller pays only for a queue put and disk speed never delays the Agent. A line that fails to encode or write is logged (`<label> write failed`) and skipped. A file that can't be opened logs `<label> disabled` and turns that trace off; the Agent is unaffected. `stop` waits up to 1 s, so lines still queued behind a slow disk are lost, and the last line can be cut short.

## Open questions

- **Maps without a `MapGen` block.** Whether every hand-made map (scenario or custom) skips the `MapGen` block is untested beyond the two `rogue_mode` games. If an `aoe4ai2` game can run on one, the launch needs another trigger.
- **Slot numbering.** Reading `World_KillPlayer`'s number as the lobby slot rests on games with the human in slot 1. A game with the human in slot 2 confirms it. Team games need a join key other than team.
