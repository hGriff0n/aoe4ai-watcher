# Watcher

`src/aoe4ai/watcher/` is the Watcher and both sides of IPC: it follows AoE4's logs, launches the agent script for each Agent seat of each recorder game and relays game signals to the Agents. Its entry point and options are in [readme.md](readme.md). The agent script's side of the contract is [interface.md](../../interface.md).

| Module | Contents |
|---|---|
| `session.py` | `Session` (log lines to launches and messages) and `read_datacrc` |
| `watcher.py` | `Watcher`: tailing, the Agent processes and their table |
| `backend.py` | `GameBackend` and `RecorderModBackend`: what the Watcher needs from the game's mod |
| `datastore.py` | Reads and writes the recorder's text datastore (`luadata`) |
| `session_state.py` | The SessionState arguments and their parsers, shared by the agent script's arguments and `session_state` messages |
| `ipc.py` | The wire format and the message `Registry`, shared by both sides |
| `ipc_server.py` | `AgentServer` and `AgentHandle`, the Watcher side |
| `ipc_client.py` | `AgentClient`, the Agent side's connection |

## Watcher

`Session` turns the game's log lines into launches and IPC messages and does no I/O, so tests feed it sample text. `Watcher` tails the log, reads `DataCRCNNN.txt` and owns the Agent processes.

### Tailing

Each time the client starts, the game makes a `LogFiles/AoE4_<session>/` folder and writes that session's log to `warnings.*.txt` in it, alongside its `DataCRCNNN.txt` files; it also rewrites `<documents root>/warnings.log` with the same lines. The Watcher tails the session folder's `warnings.*.txt`: it opens the log once and holds it open (the game appends to it and never rotates it), and each 0.25 s poll reads what was appended since the last read. `LogFiles/` is rescanned for new session folders only when its mtime changes.

- **First poll.** The Watcher follows the newest session folder, by creation time, and passes the log's existing complete lines to `Session.prime`. `prime` feeds them through the usual parsing with launches and messages switched off, so the Steam name and the last game's SessionState are read and nothing from past games is sent. If the last game launched its Agents (its `GAME -- Starting mission` line is in the log, with agent seats) and has no `GAME OVER` or `GameObj::ShutdownGameObj` yet, it then launches that game's Agents again, for the same seats, with all the SessionState read so far. A game still loading launches when its `Starting mission` line arrives, as usual. The log is tailed from there.
- **New session folder.** The client restarted. `Session.restart()` sends `game_over` `shutdown` to a running game and forgets the Steam name, and the Watcher switches to the new folder's log, read from its start. A Watcher started before the client therefore reads the whole session.

Lines are read in both formats the game writes, so either file works as test input:

| File | Line prefix |
|---|---|
| `LogFiles/AoE4_<session>/warnings.*.txt` (tailed) | `hh:mm:ss.mmm   `, or blanks for some lines |
| `<documents root>/warnings.log` | `(I) [hh:mm:ss.mmm] [thread]: ` |

### Game output the Watcher doesn't use

No code reads what this section lists.

Besides the lines the Watcher parses, `warnings.*.txt` has each AI player's type and each age-up's start and finish. Its timestamps are wall-clock time only. The recorder's `[AOE4AI] recording to <dir>` line ([recorder.md](../gamemod/aoe4ai2/recorder.md#output-location)) is logged at the recorder's start, in both `warnings.*.txt` and `scarlog.*.txt`, with the same timestamp, so it ties the wall clock to the game's time until the game clock's first gap, such as a pause.

The session folder `LogFiles/AoE4_<session>/` also holds:

| File | Contents |
|---|---|
| `DataCRCNNN.txt` | Besides what the [launch](#game-start) reads (game speed, win conditions, fog of war, every lobby option, each slot's `team` and the player IDs): the map's `layout`/`biome`/`size` (PBG IDs), `mapgen_random_seed`, per slot `human`, `race` (PBG ID), `aidiff`, `startingposition` and colour, and entity counts. Its `*sum` and `crc` values (`fogofwarsightsum` included) are hashes; what they summarize can't be recovered from them |
| `mapgen/map01/log.txt` | The `MapGen` parameters again |
| `scarlog.*.txt` | SCAR `print` output (so every `[AOE4AI]` line, also in `warnings.*.txt`), module registration, victory and defeat |
| `network.*.txt`, `simmessages.*.txt` | Nothing useful |

### Recorder settings

On `run()` the Watcher calls `GameBackend.setup()`; `RecorderModBackend`'s writes the ring size (`--ring-size`) as `ring`, and the switches `enable_tick_export` (off with `--disable-tick-export`) and `process_command_scripts` (off with `--disable-command-scripts`), into the recorder's datastore, `<documents root>/Users/<profile>/datastore/aoe4ai_recorder.rlt`, for every profile folder, since the game reads the signed-in profile's. A missing switch counts as on, as the recorder reads it. A file whose three values already match is left alone; otherwise the differing ones are set and the file's other keys are kept, logging `[Watcher] Set recorder ring_size=<n> enable_tick_export=<True|False> process_command_scripts=<True|False> datastore=<path>`. With no profile folder it logs `[Watcher] No profile for the recorder's datastore users=<path>` and writes nothing. The recorder reads the file at each game's start ([recorder.md](../gamemod/aoe4ai2/recorder.md#settings)), so a game already running keeps its settings. `datastore.py` writes the file in the game's layout, `LuaDataStore = {aoe4ai_recorder = {...}}`.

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

- **Map.** Once the `MapGen` block has given biome, layout, size and player count, the game is generated: its map SessionState is kept, and the next `MapGen` line starts a new game. The first `MapGen` line's time of day is the game's `started_at`, dated to the latest moment at or before the Watcher read it, so a line logged before midnight keeps the previous day (`started_at_from`).
- **Recorder check.** The last `GAME -- Win Condition Name` before the block names the game mode. Only an `aoe4ai2` game (`RECORDER_WIN_CONDITION`) gets Agents. Otherwise, including when no name was read, the Watcher logs `[Session] Skipped game without the recorder win_condition=<name>`, launches nothing and sends nothing for that game. An Agent that gets no ticks anyway runs until the Watcher sends it `game_over` (`superseded`, `shutdown` or `match_end`); silence starts only at the first tick.
- **Players.** Once the Watcher has read as many `Player N (team T): <name>, <civ>` lines as the player count, it keeps `player` and `local_player`. The local player is the one named in `GAME -- Current Steam name is [<name>]`; with no match only `player` is kept.
- **Launch.** At `GAME -- Starting mission` the Watcher reads the session folder's newest `DataCRC*.txt`, ignoring one last written before `started_at`. The game writes one `DataCRCNNN.txt` per game at the end of loading, after the `MapGen` block. From it come `game_speed`, `win_conditions` and `fog_of_war`, the lobby slots' teams (`playersetuparray` `team` values) for the kill lookup below, the [player IDs](#player-ids), and the lobby options, from which `GameBackend.seats` gives the agent seats (`RecorderModBackend`: every `option_agent_seat_<n>` set to 1, [lobby options](../gamemod/readme.md#lobby-options)); seats above the player count are dropped. The Watcher then launches one Agent per seat, and the [null agent](#agent-processes), with all the SessionState read so far. With no file, or no seat, it logs why and launches only the null agent, which still gets the game's messages. With no file the seats are unknown, so a game whose lobby turned some on stays paused at its start ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md#sequence)).

The Agents launch at `Starting mission` rather than at the `MapGen` block because the seats are lobby options, which only `DataCRCNNN.txt` gives the Watcher.

The launch needs the `MapGen` block. Every game in the logs on hand that logged a `GAME -- Win Condition Name` also logged a `MapGen` block, except two `rogue_mode` games on scenario maps (`GAME -- Scenario: data:scenarios\rogue\...`), which logged none. An `aoe4ai2` game with no `MapGen` block launches no Agent.

### Player IDs

At `Starting mission` the Watcher finds each `--player`'s `player_id`, the ID the recorder's ticks use, through the player's lobby slot:

- **Name to slot.** The `GAME -- Human Player: <slot> <name> ...` and `GAME -- AI Player: <slot> <name> ...` lines after `GAME -- Win Condition Name` name each lobby slot, from 0.
- **Slot to ID.** `DataCRCNNN.txt`'s `playermap` pairs `setupindex`, that slot and the index into `playersetuparray`, with `simid`, the player ID. `playermap`'s own `index` is a different number from the slot.

A player gets the ID of the one slot with its name, when that slot's `team` plus one is the player's team. Otherwise, as when two players share a name, its `player_id` is `None` and the Watcher logs `[Session] No player ID for player=<n> name=<name> slots=[...]`; that player's seat then gets [no items](../../interface.md#visibility-filter).

### SessionState

SessionState is what the native logs say about a game that the Agent uses. Each key is an agent script argument with an argparse `type=` parser, and can also arrive in a `session_state` message keyed by the argument's dest name (`map_layout`, `local_player`), where the same parser checks it: `parse_session_state_message` passes a message value to the argument's parser as its argument text, a list as a comma-separated string and a player object as JSON. An unknown key is logged and skipped. `to_args` and `to_message` are the Watcher's inverses. A key is added to `add_session_state_args` when the Agent first uses it.

| Argument | Source |
|---|---|
| `--player '{"id": 2, "name": "hGriff0n", "civ": "english", "team": 1, "player_id": "1003"}'` (repeated; a list of objects in a message) | `Player N (team T): <name>, <civ>` lines. `id` is the log's player number `N`, the one `Core_SetPlayer*` lines use; `team` is the log's `T`; `player_id` is the game's [player ID](#player-ids), `null` when not found. `Player.parse_arg` checks the keys and their types; `player_id` may be absent |
| `--local-player <id>` | The `--player` id whose name matches the Steam name |
| `--map-layout`, `--map-biome`, `--map-size` | `MapGen -- Generating with layout` / `biome` / `size` |
| `--game-speed <n>` | `DataCRCNNN.txt` `option_gamespeed`; the Simrate |
| `--win-conditions <name,...>` | `DataCRCNNN.txt` `option_win_condition_*` options set to 1 (`conquest`, `regicide`, `religious`, `wonder`) |
| `--fog-of-war <n>` | `DataCRCNNN.txt` `option_fow` |
| `--agent-mode <mode>` | The Watcher, not the logs (`_agent_args`): `shim_only` for the null agent; for a seat `full`, or `send_disabled` with the Watcher's `--observer-mode` |
| `--disable-command-send true` | The Watcher, not the logs: given to every agent with the Watcher's own `--disable-command-send` or `--disable-command-scripts` |

To join these players to the recorder's tick `players`, match by `player_id`, the key of `players`: `id` is the player's number in `World_GetPlayerAt` order from 1, and the log's team is the recorder's `team` plus one.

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
| `gamestate.jsonl` | `TickFileReader` | The [game log](gameshim.md#game-log): the seat's view for a seated Agent, the whole game for the null agent ([Visibility filter](gameshim.md#visibility-filter)) |
| `commands.jsonl` | `CommandScriptWriter` | The [command trace](gameshim.md#command-trace) |

The agent id is `agent_<seat>`, so a game's trace folders, its ready files and its command scripts share their numbers.

**Null agent.** After the seats, `_launch` starts one more process of the agent script for every game, seats or none: `--seat 0` (`NULL_SEAT`, no player), agent id and trace folder `agent_null`, and `--agent-mode shim_only`; `FileBasedGameShim` runs seat 0 in `shim_only` mode without the visibility filter. Its `gamestate.jsonl` is the whole, unfiltered game, so every recorder game leaves one full game log however many seats it has. It takes no decisions, sends no commands and writes no ready file ([Agent modes](gameshim.md#agent-modes)); it gets every IPC message, sits in the Agent table and exits like the others. The Agent gets it as `--agent-id` and sends it in `hello`, and the Watcher's and Agent's log lines carry it as `agent=<id>`, so a line ties back to its folder. The runs dir is `<--data-dir>/runs`; the Watcher's arguments are in [interface.md](../../interface.md#watcher-options).

Once per game, before launching, the Watcher adds `GameBackend.agent_args(started_at)` to every Agent's arguments. `RecorderModBackend`'s is `--game-dir`: it names the game's folder and creates it (`claim_game_dir(started_at)`), zero-padded to four digits, where `n` is `last_game.txt`'s number, 0 when the file is missing or unreadable, as the recorder reads it:

- `<recorder root>/game_<n>` when `last_game.txt` was last written at or after the game's `started_at`: the recorder's `OnInit` has already taken this game's number.
- `<recorder root>/game_<n+1>` otherwise: the recorder takes the next number in its `OnInit` ([recorder.md](../gamemod/aoe4ai2/recorder.md#output-location)), at about the time of the `Starting mission` line that launches the Agents, so either order works. A counter written since `started_at` by anything but this game's `OnInit` breaks it.

Every Agent of the game gets the folder as `--game-dir` and its seat as `--seat`, and writes its ready file there for the mod's start-of-game wait ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md)).

The Watcher keeps a table of every Agent whose process is still running, keyed by game id, the game's `started_at` (`AgentServer.games`). A game holds one Agent per agent seat plus the null agent, each with its own connection and queue. Only one game runs at a time: the newest game is current, and `Session` messages go to its Agents.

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

`GameBackend` is what the Watcher needs from the game's mod; tailing, `Session`, SessionState, IPC and the Agent processes work from AoE4's own logs and don't change with it. `Watcher` takes one (`RecorderModBackend` by default) and calls `setup()` on `run()`, passes `seats` to `Session`, and adds `agent_args(started_at)` to each launch. A new mod is one `GameBackend` subclass.

| Method | `RecorderModBackend` |
|---|---|
| `setup()` | Writes the ring size and switches to the datastore ([Recorder settings](#recorder-settings)) |
| `seats(options)` | `option_agent_seat_<n>` options set to 1, from `DataCrc.options` |
| `agent_args(started_at)` | `--game-dir` from `claim_game_dir` ([Agent processes](#agent-processes)) |

## Open questions

- **Maps without a `MapGen` block.** Whether every hand-made map (scenario or custom) skips the `MapGen` block is untested beyond the two `rogue_mode` games. If an `aoe4ai2` game can run on one, the launch needs another trigger.
- **Slot numbering.** Reading `World_KillPlayer`'s number as the lobby slot rests on games with the human in slot 1. A game with the human in slot 2 confirms it. Team games need a join key other than team.
