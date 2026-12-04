# Game shim

`harness/harness/gameshim/` is the harness's boundary with the running game ([shim.md](../../plans/harness/shim.md) has the design). This page covers the input side; `commands.py`, the Command channel, is empty.

| Module | Contents |
|---|---|
| `session.py` | `Session` (log lines to launches and messages) and `read_datacrc` |
| `watcher.py` | `Watcher`: tailing, the recorder's settings, the Agent processes and their table |
| `datastore.py` | Reads and writes the recorder's text datastore (`luadata`) |
| `facts.py` | The Fact arguments and their parsers, shared by `aoe4_agent.py` and `facts` messages |
| `ipc.py` | The wire format and the message `Registry`, shared by both sides |
| `ipc_server.py` | `AgentServer` and `AgentHandle`, the Watcher side |
| `ipc_client.py` | `AgentClient`, the Agent side |
| `channel.py` | The `StateChannel` interface and its Records |
| `file_channel.py` | `FileStateChannel`, the State channel over the recorder's files |
| `snapshot.py` | `Snapshot`, the fold of Records with late-tick reconciliation |

## Watcher

`Session` turns the game's log lines into launches and IPC messages and does no I/O, so tests feed it sample text. `Watcher` tails the log, reads `DataCRCNNN.txt` and owns the Agent processes.

### Tailing

Each time the client starts, the game makes a `LogFiles/AoE4_<session>/` folder and writes that session's log to `warnings.*.txt` in it, alongside its `DataCRCNNN.txt` files; it also rewrites `<documents root>/warnings.log` with the same lines. The Watcher tails the session folder's `warnings.*.txt`, polling every 0.25 s and opening it on each poll.

- **First poll.** The Watcher follows the newest session folder, by creation time, and passes the log's existing complete lines to `Session.prime`. `prime` feeds them through the usual parsing with launches and messages switched off, so the Steam name and the last game's Facts are read and nothing from past games is sent. If the last game launched its Agents (its `GAME -- Starting mission` line is in the log, with agent seats) and has no `GAME OVER` or `GameObj::ShutdownGameObj` yet, it then launches that game's Agents again, for the same seats, with every Fact read so far and `--fast-forward`. A game still loading launches when its `Starting mission` line arrives, as usual, without it. The log is tailed from there.
- **New session folder.** The client restarted. `Session.restart()` sends `game_over` `shutdown` to a running game and forgets the Steam name, and the Watcher switches to the new folder's log, read from its start. A Watcher started before the client therefore reads the whole session.

Lines are read in both formats the game writes, so either file works as test input:

| File | Line prefix |
|---|---|
| `LogFiles/AoE4_<session>/warnings.*.txt` (tailed) | `hh:mm:ss.mmm   `, or blanks for some lines |
| `<documents root>/warnings.log` | `(I) [hh:mm:ss.mmm] [thread]: ` |

### Recorder settings

On `run()` the Watcher writes its ring size (`harness.py --ring-size`) as `ring` into the recorder's datastore, `<documents root>/Users/<profile>/datastore/aoe4ai_recorder.rlt`, for every profile folder, since the game reads the signed-in profile's. A file whose `ring` already matches is left alone; otherwise the field is set and the file's other keys are kept, logging `[Watcher] Set recorder ring_size=<n> datastore=<path>`. With no profile folder it logs `[Watcher] No profile for the recorder's datastore users=<path>` and writes nothing. The recorder reads the file at each game's start ([recorder.md](../gamemod/aoe4ai2/recorder.md#ring-size)), so a game already running keeps its ring. `datastore.py` writes the file in the game's layout, `LuaDataStore = {aoe4ai_recorder = {...}}`.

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
- **Launch.** At `GAME -- Starting mission` the Watcher reads the session folder's newest `DataCRC*.txt`, ignoring one last written before `started_at`. The game writes one `DataCRCNNN.txt` per game at the end of loading, after the `MapGen` block. From it come `game_speed`, `win_conditions` and `fog_of_war`, the lobby slots' teams (`playersetuparray` `team` values) for the kill lookup below, and the agent seats: every `option_agent_seat_<n>` set to 1 ([lobby options](../gamemod/readme.md#lobby-options)) whose `n` is at most the player count. The Watcher then launches one Agent per seat with every Fact read so far. With no file, or no seat, it logs why and the game is skipped like a non-`aoe4ai2` one. With no file the seats are unknown, so a game whose lobby turned some on stays paused at its start ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md#sequence)).

The Agents launch at `Starting mission` rather than at the `MapGen` block because the seats are lobby options, which only `DataCRCNNN.txt` gives the Watcher.

The launch needs the `MapGen` block. Every game in the logs on hand that logged a `GAME -- Win Condition Name` also logged a `MapGen` block, except two `rogue_mode` games on scenario maps (`GAME -- Scenario: data:scenarios\rogue\...`), which logged none. An `aoe4ai2` game with no `MapGen` block launches no Agent.

### Facts

Facts are what the native logs say about a game that the Agent uses. Each is an `aoe4_agent.py` argument with an argparse `type=` parser, and can also arrive in a `facts` message keyed by the argument's dest name (`map_layout`, `local_player`), where the same parser checks it: `parse_facts_message` passes a message value to the argument's parser as its argument text, a list as a comma-separated string and a player object as JSON. An unknown key is logged and skipped. `to_args` and `to_message` are the Watcher's inverses. A Fact is added to `add_fact_arguments` when the Agent first uses it.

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

The Watcher launches each Agent as `python -u aoe4_agent.py ...`, detached and without a console window (`CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP` on Windows, `start_new_session` elsewhere; not `DETACHED_PROCESS`, because a venv's `python.exe` is a launcher whose child Python opens a console of its own when its parent has none), with its stdout and stderr written to its own file, `<runs dir>/<date>/<time>/<agent id>.log`: one folder per game, `YYYY-MM-DD/HH-MM-SS` from its `started_at` (the game's id), and one file per Agent. Beside it the Agent writes its [game log](#game-log), `<agent id>.jsonl`, passed as `--game-log`. The agent id is `agent_<seat>`, so a game's run logs and its ready files share their numbers. The Agent gets it as `--agent-id` and sends it in `hello`, and the Watcher's and Agent's log lines carry it as `agent=<id>`, so a line ties back to its file. The runs dir is `harness.py --runs-dir`, by default the main checkout's `data/runs`, also when the Watcher runs from a git worktree ([readme.md](readme.md#two-programs)).

Once per game, before launching, the Watcher names the game's folder and creates it (`_claim_game_dir(started_at)`), zero-padded to four digits, where `n` is `last_game.txt`'s number, 0 when the file is missing or unreadable, as the recorder reads it:

- `<recorder root>/game_<n>` when `last_game.txt` was last written at or after the game's `started_at`: the recorder's `OnInit` has already taken this game's number.
- `<recorder root>/game_<n+1>` otherwise: the recorder takes the next number in its `OnInit` ([recorder.md](../gamemod/aoe4ai2/recorder.md#output-location)), at about the time of the `Starting mission` line that launches the Agents, so either order works. A counter written since `started_at` by anything but this game's `OnInit` breaks it.

Every Agent of the game gets the folder as `--game-dir` and its seat as `--seat`, and writes its ready file there for the mod's start-of-game wait ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md)).

The Watcher keeps a table of every Agent whose process is still running, keyed by game id, the game's `started_at` (`AgentServer.games`). A game holds one Agent per agent seat, each with its own connection and queue. Only one game runs at a time: the newest game is current, and `Session` messages go to its Agents.

- **New game.** Before launching, the Watcher sends `game_over` `superseded` to every Agent in the table whose game isn't over (`_close_agents`). A disconnected one gets it when it reconnects.
- **Exit.** Each poll drops the Agents whose process has exited. One that exited before its game was over is that player disconnecting, logged as `game_over reason=agent_exit`. Ending the match in AoE4 belongs to the Command channel.

## IPC

The Watcher is the single producer and each Agent a consumer of its own messages: it listens with one `multiprocessing.connection.Listener` on localhost, on a port the OS picks, passed to every Agent as `--ipc`, and `AgentServer.send(game, msg)` sends to each Agent of one game. Messages are JSON objects `{'type': ..., ...}` sent with `send_bytes`/`recv_bytes` and dispatched by `type` through a `Registry`; an unknown type is logged and ignored. On the Watcher side the handler also gets the sender's `AgentHandle`. A new message type is one `registry.on(type, handler)` call on the receiving side.

| Message | Direction | Fields |
|---|---|---|
| `hello` | Agent → Watcher | `game`: the Agent's `--started-at`; `agent`: its `--agent-id`. Sent on every connect. The Watcher refuses a `hello` whose game and agent id aren't in its table |
| `facts` | Watcher → Agent | New Facts, keyed by dest name. Every Fact is read before the launch and passed as arguments, so the Watcher sends none today |
| `paused`, `resumed` | Watcher → Agent | `at`: log time of day |
| `player_killed` | Watcher → Agent | `at`, `player` (a `--player` id), `game_tick`, `reason` (`loss`, `network abort`, ...) |
| `game_over` | both | `at`, `reason`: `match_end`, `shutdown` or `superseded` from the Watcher, `silence` from the Agent; for `match_end`, `winners` and `losers` (`--player` ids). The Watcher marks that Agent over on either direction |

`AgentClient` reconnects every second (`RECONNECT_DELAY`) while the Watcher is unreachable or the connection drops. While an Agent is disconnected, `AgentServer` queues its messages and sends them in order after its next `hello`, so messages sent before an Agent connects wait for it. The Agent's own sends are not queued.

## State channel

`channel.py` holds the interface and `file_channel.py` the file implementation; a shared-memory or API channel can replace the files behind the same interface. `start(sink)` begins delivering Records to `sink` from any thread; after `stop()` returns no sink call starts. Every implementation delivers the lobby first, then each tick once, as it arrives; a tick whose number is below one already delivered has `late=True`. Each `Record` holds the file's parsed object as `data`; its `number` is the tick's `tick`, or `None` for the lobby. `fast_forwarding=True` marks a Record whose file was already in the game folder when a fast-forwarding channel (`FileStateChannel(..., fast_forward=True)`, the Agent's `--fast-forward`) started, the game having started before the Watcher: history to fold, not a moment to decide in. Without `fast_forward` no Record is `fast_forwarding`, including ticks written before a slow-starting Agent's first poll. It is read and delivered the same way as any other Record; the flag is the only difference.

### `FileStateChannel`

The channel reads only the game folder it is given (`--game-dir`, which the Watcher names and creates: [Agent processes](#agent-processes)). Files last written before `--started-at` are skipped, so a reused folder's leftover files are never delivered.

- **Watching.** `start` starts a thread (`state-poll`) that snapshots the game folder, not its subfolders, with `watchdog`'s `DirectorySnapshot` every `POLL_SECONDS` (0.05 s) and handles each poll's created, modified and moved-in files together. The first poll compares with an empty folder, so files written before the start arrive too; with `fast_forward` they are `fast_forwarding` Records, and later polls' Records are not. `stop` stops the thread and waits for it.
- **Lobby.** `lobby.json` is delivered once it parses with `local_player` or `map`; the recorder's `{}` placeholder waits. When the recorder failed to build the lobby, `errors_lobby.json` is delivered as the lobby instead, as `{"errors": [...]}`. Ticks that arrive before it wait and follow it in number order.
- **Ticks.** A poll queues its tick files' numbers; no file is opened yet. The channel then takes queued files in write order, which the numbers give: the lowest number above the highest delivered tick's file, or, when none is above it, the lowest number, where a ring wrapped ([recorder.md](../gamemod/aoe4ai2/recorder.md#tick_nnnjson)). A file is opened only when it is next. A poll's files are all queued before any is opened, so a tick never overtakes the one before it. Following the file numbers works with any ring size and with no ring, so the channel doesn't know the ring size. Ticks queued before the lobby wait for it. The opened file's `tick` field is the tick's identity, never the file name, so the recorder may reuse files. A number already delivered is dropped. The tick's errors file, `errors_NNNNNN.json` under the tick's number (not the tick file's ring slot), which the recorder writes first, is read with it and attached as the tick's `errors`.
- **Gaps.** A tick more than one above the highest delivered logs `[StateChannel] Gap ticks=a..b` for the numbers skipped. Either the recorder lapped those ring files before they were read, and they are lost, or they arrive later as late ticks.
- **Partial writes.** A file that fails to parse leaves the queue; the poll that sees its next change to mtime or size queues it again.
- **Shape checks.** A file whose top level isn't an object, or a tick without an integer `tick`, is logged and skipped. Full `docs/schemas/tick.schema.json` validation runs only in tests.

### Game log

Given a path (`aoe4_agent.py --game-log`), `FileStateChannel` appends every Record it delivers to it, `fast_forwarding` ones included, as one JSON line, in delivery order: the lobby first, then the ticks, a late tick where it was delivered. Each line is the Record's file text re-serialized, with the tick's `errors` attached when it has any, so a game log replays the game without the tick files, which a ring overwrites.

Delivery only puts the line on a `queue.SimpleQueue`; a daemon thread (`game-log`) writes and flushes it, so disk speed never delays the Agent. A failed write is logged (`[StateChannel] Game log write failed`) and skipped. A log that can't be opened logs `[StateChannel] Game log disabled` and turns the log off; delivery is unaffected. `stop` waits up to 1 s for the writer, so lines still queued behind a slow disk are lost, and the last line can be cut short.

## Snapshot fold

`Snapshot.fold(record)` stores `lobby.json` as `lobby`, and merge-patches ([RFC 7396](https://www.rfc-editor.org/rfc/rfc7396)) each tick's `players`, `entities` and `view` (`PATCHED`) into `state` at any depth, where a `null` deletes the key. `state` is built from ticks alone, since tick 1 holds every visible item and every player. A patch that isn't an object patches nothing. `tick` follows the newest non-late tick. For a tick, `fold` returns what the tick passes on: `tick`, `late` and any of `events` and `errors` (`PASSED_ON`).

The fold records, per leaf path, the tick that last set it. A late tick sets only the paths that no later tick has set, an ancestor (a delete) or descendant included, so a tick whose file landed after later ticks can't undo their changes.

## Open questions

- **Maps without a `MapGen` block.** Whether every hand-made map (scenario or custom) skips the `MapGen` block is untested beyond the two `rogue_mode` games. If an `aoe4ai2` game can run on one, the launch needs another trigger.
- **Slot numbering.** Reading `World_KillPlayer`'s number as the lobby slot rests on games with the human in slot 1. A game with the human in slot 2 confirms it. Team games need a join key other than team.
- **DataCRC before `Starting mission`.** The Watcher reads `DataCRCNNN.txt` on the `Starting mission` line. If the game can log that line before writing the file, the Watcher finds none and launches no Agents.
