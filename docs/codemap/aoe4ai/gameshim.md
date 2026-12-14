# Gameshim

`src/aoe4ai/gameshim/` is the library an agent script reads the game from and sends its commands through; `src/aoe4ai/client.py`'s `WatcherIpcClient` is covered with IPC in [watcher.md](watcher.md#ipc). This file covers internals; the public API is [interface.md](../../interface.md).

| Module | Contents |
|---|---|
| `provider.py` | The `TickProvider` interface and `TickSnapshot` |
| `tick_file_reader.py` | `TickFileReader`, the `TickProvider` over the recorder's files |
| `commands.py` | `Aoe4Command`, the commands, `CommandBatch` and the `CommandSender` interface |
| `command_scripts.py` | `CommandScriptWriter`, the `CommandSender` over the mod's command scripts |
| `shim.py` | `Gameshim`, `CombinationGameShim` and `FileBasedGameShim` |
| `visibility.py` | `VisibilityFilter`, which narrows each tick delta to one seat's view ([Visibility filter](#visibility-filter)) |
| `trace.py` | `TraceWriter`, which appends an Agent's trace lines to a JSONL file off the caller's thread |

## TickProvider

`provider.py` holds the interface and `tick_file_reader.py` the file implementation; a shared-memory or API provider can replace the files behind the same interface ([interface.md](../../interface.md#tickprovider-and-ticksnapshot-aoe4aigameshimprovider)). The base class keeps the `on_new_tick` and `on_caught_up` callbacks; an implementation calls `_deliver(snapshot)` and `_caught_up()` from its own thread.

### `TickFileReader`

The reader reads only the game folder it is given (`--game-dir`, which the Watcher names and creates: [Agent processes](watcher.md#agent-processes)). Files last written before `--started-at` are skipped, so a reused folder's leftover files are never delivered.

- **Watching.** `start` starts a thread (`state-poll`) that snapshots the game folder, not its subfolders, with `watchdog`'s `DirectorySnapshot` every `POLL_SECONDS` (0.05 s) and handles each poll's created, modified and moved-in files together. The first poll compares with an empty folder, so files written before the start arrive too, as `fast_forwarding` snapshots; later polls' snapshots are not `fast_forwarding`. `stop` stops the thread and waits for it.
- **Lobby.** `lobby.json` is delivered once it parses with `local_player` or `map`; the recorder's `{}` placeholder waits. When the recorder failed to build the lobby, `errors_lobby.json` is delivered as the lobby instead, as `{"errors": [...]}`. Ticks that arrive before it wait and follow it in number order.
- **Ticks.** A poll queues its tick files' numbers; no file is opened yet. The reader then takes queued files in write order, which the numbers give: the lowest number above the highest delivered tick's file, or, when none is above it, the lowest number, where a ring wrapped ([recorder.md](../gamemod/aoe4ai2/recorder.md#tick_nnnjson)). A file is opened only when it is next. A poll's files are all queued before any is opened, so a tick never overtakes the one before it. Following the file numbers works with any ring size and with no ring, so the reader doesn't know the ring size. Ticks queued before the lobby wait for it. The opened file's `tick` field is the tick's identity, never the file name, so the recorder may reuse files. A number already delivered is dropped. The tick's errors file, `errors_NNNNNN.json` under the tick's number (not the tick file's ring slot), which the recorder writes first, is read with it and attached as the tick's `errors`.
- **Gaps.** A tick more than one above the highest delivered logs `[TickFileReader] Gap ticks=a..b` for the numbers skipped. Either the recorder lapped those ring files before they were read, and they are lost, or they arrive later as late ticks.
- **Partial writes.** A file that fails to parse leaves the queue; the poll that sees its next change to mtime or size queues it again.
- **Shape checks.** A file whose top level isn't an object, or a tick without an integer `tick`, is logged and skipped. Full `schemas/tick.schema.json` validation runs only in tests.

### Game log

Given a path (`gamestate.jsonl` in the Agent's `--trace-dir`), `TickFileReader` appends every snapshot it delivers to it as one JSON line, in delivery order: the lobby first, then the ticks, a late tick where it was delivered. Each line is the snapshot's file text re-serialized, with the tick's `errors` attached when it has any, so a game log replays the game without the tick files, which a ring overwrites.

A `TraceWriter` writes it ([Traces](#traces)), logging as `[TickFileReader] Game log`.

### Visibility filter

For every seat but `NULL_SEAT` (0), `FileBasedGameShim` passes `visibility.py`'s `VisibilityFilter(seat).filter` to `TickFileReader` as its `transform`. Every snapshot goes through it on the reader's thread before the [game log](#game-log) and any callback, so a seated Agent's `gamestate.jsonl` and its callbacks both get the seat's view ([recorder.md](../gamemod/aoe4ai2/recorder.md#visibility)). The reader serializes the filtered snapshot for the log there, so a callback that changes it can't race the writer. A snapshot the filter raises on is logged (`[TickFileReader] Dropped snapshot the transform failed on`) and dropped rather than delivered unfiltered. Seat 0 is reserved for the null agent, which runs without the filter, so its `gamestate.jsonl` is the whole game ([Agent modes](#agent-modes)).

Across ticks the filter keeps who the seat is, every item's full state and which items the seat sees.

- **Seat's player.** Seat `n` is the `n`th lowest player ID in the first tick with `players`, assumed to match `World_GetPlayerAt` order; its team is the players sharing its `team` there. With no such player (seat 0 included) it logs `[VisibilityFilter] No player for seat=<n>`, drops every item and tries again on the next tick with `players`.
- **Players.** The seat's team's changes in full; the others' `name`, `race`, `team`, `alive` and `age`.
- **Full state.** Every tick's item patches are folded into each item's full state, as a merge patch, whether the seat sees the item or not, and a `null` deletes it.
- **Sight.** The IDs of the items the seat sees, from the `visible` keys alone: an item goes in when the seat's key turns `true`, and out when it turns `false` or the item is `null`. The recorder sends nothing for an item that didn't change, so an item missing from a delta keeps its place.
- **Items.** While the seat sees an item, its patch is kept, with or without a `visible` key, with `visible`, `selected` and `on_screen` cut to the seat's key; a removal (`null`) is kept too. When it leaves sight only `{"visible": {"<seat's player>": false}}` is sent. Nothing is sent for an item the seat doesn't see: one first reported unseen, a patch whose `visible` lacks the seat's key, or a removal out of sight.
- **Rest.** The lobby passes through. `view` only when the seat's player is the lobby's `local_player`; `executed_script` only the seat's scripts; `events` and `errors` unfiltered.

**An item coming into sight is sent whole.** Whenever the seat's `visible` key turns `true`, at its first sighting or at any later one, the filtered tick holds the item's whole current state, not the recorder's patch for that tick. The recorder sends an item in full only at its first poll, so an Agent reading the unfiltered stream gets a reappearing item as a patch; the filtered stream resends every field instead. It is still a merge patch onto what the Agent holds, so folding works the same, but an item that flickers in and out of sight costs its whole state each time it reappears. Every seated Agent folds the whole game's items itself. Planned improvements to both are in [optimizations.md](../../plans/optimizations.md).

## CommandSender

`commands.py` holds the interface and `command_scripts.py` the implementation over the mod's command scripts ([commands.md](../gamemod/aoe4ai2/commands.md)); a Simulator Backend can replace it behind the same interface. `CommandSender.new_batch` handles batching, `disable_command_send` and the trace; an implementation only provides `_send(commands)`, returning the name the batch went out under or `None` when it wasn't sent. Batches and commands as the agent uses them are in [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands). `Move` is a placeholder for testing the sender until the command probe (`docs/plans/command-probe.md` in aoe4-ai) settles the command set.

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

### Agent modes

`AgentMode` (`shim.py`) and what each mode runs are in [interface.md](../../interface.md#gameshim-aoe4aigameshimshim). `CombinationGameShim` wraps each non-`observer` `on_new_tick` and every `on_caught_up` callback in a check of `mode` at delivery, and its `new_batch` yields a batch that goes nowhere in `shim_only` mode, so a null Agent's batches are neither sent nor traced; in `send_disabled` it passes `hold` to the sender's `new_batch`, which traces the batch as `disable_command_send` would. `mode` is fixed for the game: the setter takes a mode only while it is `unspecified`, and logs (`[Gameshim] Mode is fixed for the game`) and ignores any other change; `WatcherIpcClient` likewise drops a `session_state` message that would change an `agent_mode` other than `unspecified`. `disable_command_send` is the sender's own switch for when the mod won't run command scripts, unrelated to the mode. A `shim_only` Agent never runs its `on_caught_up` callbacks, so it never writes a ready file. `FileBasedGameShim` runs `NULL_SEAT` (0) in `shim_only` mode whatever it is passed, since seat 0 is no player ([Agent processes](watcher.md#agent-processes)).

## Traces

`TraceWriter` appends one line per item from a daemon thread, so the caller pays only for a queue put and disk speed never delays the Agent. A line that fails to encode or write is logged (`<label> write failed`) and skipped. A file that can't be opened logs `<label> disabled` and turns that trace off; the Agent is unaffected. `stop` waits up to 1 s, so lines still queued behind a slow disk are lost, and the last line can be cut short.
