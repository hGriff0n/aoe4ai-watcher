# Agent interface

The public contract between this repo and an agent script that lives in another repo: how the Watcher launches the script, what it passes and sends, and the `aoe4ai` library the script reads the game and sends commands through. How the Watcher and the library work inside is in [codemap/aoe4ai/](codemap/aoe4ai/readme.md).

## Agent script contract

### Launch

The Watcher (`python -m aoe4ai --agent-script <path>`) launches one process per agent seat when a game started with the `aoe4ai2` mod logs `GAME -- Starting mission`. An agent seat is a player the lobby's Agent Seats options turn on; seat `n` is the log's `Player n`. Each process runs:

```
uv run --frozen --project <script's folder> <script> --started-at <iso> --ipc <host:port> --game-dir <path> <Facts...> --seat <n> --agent-id agent_<n> --trace-dir <path> [--config-file <path>]
```

- **Environment.** uv looks upward from the script's folder for a `pyproject.toml` and runs the script in that project's venv; a standalone script gets the dependencies in its inline (PEP 723) metadata. `--frozen` never updates the project's `uv.lock` but syncs the venv to it, so run `uv lock` there after changing the project's dependencies. The Watcher's own `VIRTUAL_ENV` is removed and `PYTHONUNBUFFERED=1` set.
- **Window and output.** The process has no console window and no stdin. Its stdout and stderr both go to `<trace-dir>/agent.log`, which is the only place a crash or `print` shows.
- **Game folder.** Every agent of a game gets the same `--game-dir`, which the Watcher creates before launch.
- **Stopping.** The script exits on its own once its game is over (it got `game_over`, or sent one). One still running 30 s after that is killed with its children. A script that exits before its game is over counts as that player disconnecting.
- **Watcher shutdown.** Ctrl+C in the Watcher sends `game_over` `shutdown` to every agent still playing, waits up to 30 s, then kills the rest. On Windows the agents also run in the Watcher's kill-on-close job object, so they die with a Watcher that is killed or crashes.

### Arguments

`aoe4ai.client.add_watcher_args(parser)` adds all of them; `add_fact_arguments(parser)` adds only the Facts.

| Argument | Meaning |
|---|---|
| `--ipc host:port` | The Watcher's IPC address. Parsed to a `(host, port)` tuple |
| `--started-at <iso>` | ISO time of the game's first `MapGen` log line. It is the game's id in IPC; pass it to `FileBasedGameShim` so a reused game folder's old files are skipped |
| `--agent-id agent_<seat>` | This agent's id within its game, sent in `hello` |
| `--seat <n>` | The player this agent plays, numbered as the log's `Player N` |
| `--trace-dir <path>` | This agent's own trace folder, `<runs dir>/<date>/<time>/agent_<seat>/`. Holds `agent.log`; pass it to `FileBasedGameShim` for the [trace files](#trace-files) |
| `--config-file <path>` | The Watcher's config file (its `--config`), as an absolute path; absent when the Watcher has none. Its `agent` section holds the agent script's own options, which the Watcher doesn't read: `aoe4ai.client.get_agent_config(args.config_file)` returns it as a dict (`{}` without a file or section). Every value the Watcher uses itself still arrives as an argument above, whether it came from the file or a flag |
| `--game-dir <path>` | The game's folder under the recorder's `Scratch/aoe4ai/`, where the mod writes ticks and reads command scripts and ready files |
| `--player '{"id", "name", "civ", "team"}'` | Fact, repeated once per player. `id` is the log's player number, `team` the log's team (the tick's `team` plus one). Parsed to `aoe4ai.watcher.facts.Player`. Join to a tick's `players` by `name` |
| `--local-player <id>` | Fact: the `--player` id of the human at this machine. Absent when the Steam name matched no player |
| `--map-layout`, `--map-biome`, `--map-size` | Facts: the map generator's layout (`dry_arabia`), biome and size (`map_size_416`) |
| `--game-speed <n>` | Fact: the lobby's game speed (Simrate) |
| `--win-conditions <a,b>` | Fact: the enabled win conditions (`conquest`, `regicide`, `religious`, `wonder`), parsed to a list |
| `--fog-of-war <n>` | Fact: the lobby's fog-of-war option |
| `--disable-command-send [true\|false]` | Fact: the agent traces its command batches without sending them, as `disable_command_send` on its `CommandSender`. Bare, it is `true`. The Watcher passes it to every agent when started with `--disable-command-send`; a `facts` message can change it mid-game, and the agent applies the new value to its sender |

A Fact the logs didn't give is left out, so every Fact argument is optional.

**This table is the whole launch contract.** The Watcher passes exactly the arguments above and no others, and this repo's tests fail when its launch and this table disagree. An agent script's parser must accept every one of them (unknown arguments are an error in argparse), so an agent repo checks its parser against this table: each row's argument, with the value shape the row gives.

### IPC messages

Messages are JSON objects with a `type`. `WatcherIpcClient` speaks this protocol; a script only needs it to talk to the Watcher without the library.

| Message | Direction | Fields |
|---|---|---|
| `hello` | Agent → Watcher | `game`: `--started-at` as given; `agent`: `--agent-id`. Sent on every connect. The Watcher closes a connection whose `hello` names an agent it didn't launch |
| `facts` | Watcher → Agent | New Facts keyed by dest name (`map_layout`), `player` as a list of objects. The Watcher passes every Fact as an argument, so it sends none today |
| `paused`, `resumed` | Watcher → Agent | `at`: log time of day. The mod's own start-of-game wait sends neither |
| `player_killed` | Watcher → Agent | `at`; `player`: a `--player` id; `game_tick`; `reason` (`loss`, `network abort` for a quit, ...) |
| `game_over` | both | `at`; `reason`. From the Watcher: `match_end` (with `winners` and `losers`, lists of `--player` ids), `shutdown` (the game or the Watcher closed) or `superseded` (a newer game started). From the agent: any reason, `silence` from the silence timeout |

While an agent is disconnected the Watcher queues its messages and sends them in order after its next `hello`, so messages sent before the agent connects still arrive.

## Library

The `aoe4ai` package (this repo, added to the agent's project as a path dependency on a checkout of it, such as a git submodule) holds the library. Every class logs with a `[ClassName]` tag to stdout, so to `agent.log`.

### `WatcherIpcClient` (`aoe4ai.client`)

The script's link to the Watcher. `WatcherIpcClient.from_args(args)` builds one from arguments parsed with `add_watcher_args`; `WatcherIpcClient(address, game, agent_id, facts=None, silence_timeout=SILENCE_TIMEOUT)` is the same without argparse.

| Member | Meaning |
|---|---|
| `facts` | The game's Facts by dest name (`player`, `local_player`, `map_layout`, ...), from the arguments and merged with each `facts` message |
| `on_facts(cb)` | `cb(found)` with the Facts a `facts` message brought, after they're merged into `facts` |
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
| `on_new_tick(cb)` | `cb(snapshot)` for the lobby and each tick |
| `on_caught_up(cb)` | `cb()` once, after every snapshot already written when the provider started is delivered (at once when there were none) |
| `start()` | Begins delivery |
| `stop()` | Stops delivery; no callback starts after it returns |

A `TickSnapshot` is one lobby or tick:

| Field | Meaning |
|---|---|
| `data` | The parsed lobby or tick object, as the recorder's `schemas/tick.schema.json` describes it. A tick's `errors` holds the mod's errors for that tick, including failed commands |
| `tick` | `data['tick']`; `None` for the lobby |
| `late` | The tick's number is below one already delivered: it arrived out of order |
| `fast_forwarding` | It was written before the provider started, by a game that ran before the agent launched: history to catch up on, not a moment to decide in |

`TickFileReader(game_dir, game_log=None, started_at=None)` (`aoe4ai.gameshim.tick_file_reader`) is the provider over the recorder's files in `--game-dir`. Files last written before `started_at` are skipped; given `game_log`, it appends each delivered snapshot to it as a JSON line. Ticks the recorder's ring overwrote before they were read are lost, logged as `[TickFileReader] Gap ticks=a..b`.

### `CommandSender` (`aoe4ai.gameshim.commands`)

Sends commands to the game in batches:

```python
with shim.new_batch() as cmds:
    cmds.add(Move([squad_id], x, z))
```

The batch is sent when the block closes. An empty block, or one that raises, sends nothing.

| Member | Meaning |
|---|---|
| `new_batch()` | Context manager yielding a `CommandBatch` with `add(command)` |
| `disable_command_send` | Constructor argument and settable property. While set, a closed batch is traced but never reaches the game: for a seat a human plays while the agent records what it would do |
| `stop()` | Flushes the command trace |

Every command is a dataclass subclassing `Aoe4Command`, whose `to_dict()` gives its class name as `type`, then its fields. `Move(squads, x, z, y=0.0)` walks the squads to the position; it is the only command until the command set is settled.

`CommandScriptWriter(game_dir, seat: str, trace=None, tick=..., disable_command_send=False)` (`aoe4ai.gameshim.command_scripts`) is the sender for the recorder mod: each batch becomes one SCAR script in the game folder that the mod runs on its next tick. A command whose squad or entity is gone by then is skipped and reported in that tick's `errors`. `FileBasedGameShim` builds and confirms one; a script uses it directly only without the shim.

### `Gameshim` (`aoe4ai.gameshim.shim`)

One object for an agent's seat that is both a `TickProvider` and a `CommandSender`, plus `ready()`. `ready()` tells the game this agent decides from the next tick; the mod holds the game at its start, paused behind a "Waiting for the agent" message, until every agent seat is ready. Call it once caught up.

- `CombinationGameShim(ticks, commands, ready=None)` joins any provider and sender, and calls `ready` once on the first `ready()`. `stop()` stops the provider, then flushes the command trace.
- `FileBasedGameShim(game_dir, seat, agent_id=None, trace_dir=None, started_at=None, disable_command_send=False)` is the recorder mod's: a `TickFileReader` and a `CommandScriptWriter` on `game_dir` for `seat`. It confirms each tick's executed scripts before the tick reaches the agent's callbacks. `ready()` writes `agent_<seat>.json` to the game folder, retrying on the next call when the write fails. `agent_id` defaults to `agent_<seat>`, `trace_dir` to `<game_dir>/agent_<seat>/`. A `game_dir` of `None` (no `--game-dir`) raises `ValueError`.

#### Trace files

`FileBasedGameShim` writes two files in `trace_dir`, off the caller's thread. A line the disk can't take is logged and skipped; the agent never waits on it.

| File | Contents |
|---|---|
| `gamestate.jsonl` | Every delivered snapshot's `data`, one per line in delivery order: the lobby, then the ticks, with each tick's `errors` attached. Replays the game without the recorder's ring files |
| `commands.jsonl` | One line per closed batch, as in the table below |

| Field | Meaning |
|---|---|
| `tick` | The highest tick delivered when the batch closed: the state the agent decided from |
| `file` | The command script's name, `null` while `send_disabled` |
| `send_disabled` | `disable_command_send` was set: the batch never reached the game |
| `commands` | Each command's `to_dict()` |

A batch that failed to write its script is left out.

## Minimal agent script

```python
import argparse

from aoe4ai.client import WatcherIpcClient, add_watcher_args
from aoe4ai.gameshim.commands import Move
from aoe4ai.gameshim.shim import FileBasedGameShim


def main() -> None:
    parser = argparse.ArgumentParser()
    add_watcher_args(parser)
    args = parser.parse_args()

    client = WatcherIpcClient.from_args(args)
    shim = FileBasedGameShim(args.game_dir, args.seat, args.agent_id, args.trace_dir, args.started_at)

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
    client.stop()


if __name__ == "__main__":
    main()
```

## Is it the library's bug?

The Watcher, the library and the recorder mod live in this repo. These symptoms point here rather than at the agent:

- **The mod reports errors.** An `errors_NNNNNN.json` or `errors_lobby.json` in the game folder, or `errors` on a tick in `gamestate.jsonl`.
- **The game state is wrong.** `gamestate.jsonl` disagrees with what the game showed: a unit, building, resource or event that is missing, in the wrong place or with the wrong values.
- **Ticks are missing or late.** `[TickFileReader] Gap ticks=a..b` in `agent.log`, snapshots with `late` set, or the silence timeout ending a game that was still running.
- **The game stays held at its start.** The mod's "Waiting for the agent" message stays after Continue although `agent.log` shows `[Gameshim] Wrote ready file`, or the agent never gets past caught-up.
- **A command does nothing.** A batch in `commands.jsonl` with a `file` that no tick's `executed_script` names, a `cmd_*` file left in the game folder, or a `skipped ...` or command error in the tick's errors.
- **The Watcher misbehaves.** No agent launched for a game with agent seats, a missing or wrong Fact, an IPC message that never arrived, or an agent killed or sent `game_over` with the wrong reason.
- **A library call breaks this page.** A class or function here that takes, returns or calls back with something other than what this page says.

Open an investigation session in this repo with:

- the run's trace folder: `agent.log`, `gamestate.jsonl` and `commands.jsonl`;
- the game folder (`--game-dir`) with its `lobby.json`, tick files, `errors_*.json` and any `cmd_*` files left;
- the Watcher's console output and the client session's `LogFiles/AoE4_<session>/warnings.*.txt`, for launch and IPC problems;
- the `aoe4ai` commit the agent's project pins;
- what the game showed against what the files say, with tick numbers.
