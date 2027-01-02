# Gameshim

`src/aoe4ai/gameshim/` is the library an agent script reads the game from and sends its commands through; `src/aoe4ai/client.py`'s `WatcherIpcClient` is covered with IPC in [watcher.md](watcher.md#ipc). This file covers internals; the public API is [interface.md](../../interface.md).

| Module | Contents |
|---|---|
| `provider.py` | The `TickProvider` interface and `TickSnapshot` |
| `tick_file_reader.py` | `TickFileReader`, the `TickProvider` over the recorder's files |
| `commands.py` | `Aoe4Command`, the commands, `CommandBatch` and the `CommandSender` interface |
| `command_scripts.py` | `CommandScriptWriter`, the `CommandSender` over the mod's command scripts |
| `terrain.py` | `Terrain`, the map's ground and heights, and `add_explored`, which folds the ticks' explored rows ([Terrain](#terrain)) |
| `shim.py` | `Gameshim`, `CombinationGameShim` and `FileBasedGameShim` |
| `visibility.py` | `VisibilityFilter`, which narrows each tick delta to one seat's view ([Visibility filter](#visibility-filter)) |

## TickProvider

`provider.py` holds the interface and `tick_file_reader.py` the file implementation; a shared-memory or API provider can replace the files behind the same interface ([interface.md](../../interface.md#tickprovider-and-ticksnapshot-aoe4aigameshimprovider)). The base class keeps the `on_new_tick` and `on_caught_up` callbacks; an implementation calls `_deliver(snapshot)` and `_caught_up()` from its own thread.

### `TickFileReader`

The reader reads only the game folder it is given (`--game-dir`, which the Watcher names and creates: [Agent processes](watcher.md#agent-processes)). Files last written before `--started-at` are skipped, so a reused folder's leftover files are never delivered.

- **Watching.** `start` starts a thread (`state-poll`) that snapshots the game folder, not its subfolders, with `watchdog`'s `DirectorySnapshot` every `POLL_SECONDS` (0.05 s) and handles each poll's created, modified and moved-in files together. The first poll compares with an empty folder, so files written before the start arrive too, as `fast_forwarding` snapshots; later polls' snapshots are not `fast_forwarding`. `stop` stops the thread and waits for it.
- **Lobby.** `lobby.json` is delivered once it parses with any of `local_player`, `map` or `errors`; the recorder's `{}` placeholder waits. When the recorder failed to build the lobby, `errors_lobby.json` is delivered as the lobby instead, as `{"errors": [...]}`. Ticks that arrive before it wait and follow it in number order.
- **Ticks.** A poll queues its tick files' numbers; no file is opened yet. The reader then takes queued files in write order, which the numbers give: the lowest number above the highest delivered tick's file, or, when none is above it, the lowest number, where a ring wrapped ([recorder.md](../gamemod/aoe4ai2/recorder.md#tick_nnnjson)). A file is opened only when it is next. A poll's files are all queued before any is opened, so a tick never overtakes the one before it. Following the file numbers works with any ring size and with no ring, so the reader doesn't know the ring size. Ticks queued before the lobby wait for it. The opened file's `tick` field is the tick's identity, never the file name, so the recorder may reuse files. A number already delivered is dropped. The tick's errors file, `errors_NNNNNN.json` under the tick's number (not the tick file's ring slot), which the recorder writes first, is read with it and attached as the tick's `errors`.
- **Gaps.** A tick more than one above the highest delivered logs `[TickFileReader] Gap ticks=a..b` for the numbers skipped. Either the recorder lapped those ring files before they were read, and they are lost, or they arrive later as late ticks.
- **Partial writes.** A file that fails to parse leaves the queue; the poll that sees its next change to mtime or size queues it again.
- **Shape checks.** A file whose top level isn't an object, or a tick without an integer `tick`, is logged and skipped. Full `schemas/tick.schema.json` validation runs only in tests.

### Game log

Given a `TraceWriter` (`gamestate.jsonl` in the Agent's `--trace-dir`), `TickFileReader` appends every snapshot it delivers to it as one JSON line, in delivery order: the lobby first, then the ticks, a late tick where it was delivered. Each line is the snapshot's file text re-serialized, with the tick's `errors` attached when it has any, so a game log replays the game without the tick files, which a ring overwrites.

The writer ([Traces](observability.md#traces)) encodes with `game_log_line`; its manager opens and stops it, not the reader.

### Visibility filter

For every seat but `NULL_SEAT` (0), `FileBasedGameShim` passes `visibility.py`'s `VisibilityFilter(seat).filter` to `TickFileReader` as its `transform`. Every snapshot goes through it on the reader's thread before the [game log](#game-log) and any callback, so a seated Agent's `gamestate.jsonl` and its callbacks both get the seat's view ([recorder.md](../gamemod/aoe4ai2/recorder.md#visibility)). The reader serializes the filtered snapshot for the log there, so a callback that changes it can't race the writer. A snapshot the filter raises on is logged (`[TickFileReader] Dropped snapshot the transform failed on`) and dropped rather than delivered unfiltered. Seat 0 is reserved for the null agent, which runs without the filter, so its `gamestate.jsonl` is the whole game ([Agent modes](#agent-modes)).

What the seat sees is part of the contract, in [interface.md](../../interface.md#visibility-filter). Across ticks the filter keeps the seat's player from the lobby, which the reader delivers before every tick, each player's last reported `team`, every item's full state (every tick's item patches folded in as a merge patch, whether the seat sees the item or not; a `null` deletes it), the IDs of the items the seat sees, every item's last owner, also once the item is gone (which is how it tells whose an event is) and, for each item that left sight, what the Agent holds of it: a copy of its state, narrowed as the Agent's is, from just before the patch that took it out of sight. The copy outlives the item's removal, since the Agent isn't told of it and the ID may be reused; it is dropped when the item comes back. An item coming into sight is sent whole from its full state, with a `null` for each field only the copy has, so an item that flickers in and out of sight costs its whole state each time it reappears, and every seated Agent folds the whole game's items itself.

`TEAM_EVENTS` and `SIGHT_EVENTS` map each event the filter narrows to the payload key that names whose it is. An event the recorder starts to record reaches every seat whole until it is added to one of them. `TEAM_EVENTS` drops an opponent's finished research by choice, though the game may show some of it on a building in sight ([open question](../../research/unknown_gameplay.md)). An item counts as in sight for a tick's events when the seat saw it before or after that tick, so its first and last events come.

Planned improvements to the folding and the resending are in [optimizations.md](../../plans/optimizations.md).

## CommandSender

`commands.py` holds the interface and `command_scripts.py` the implementation over the mod's command scripts ([commands.md](../gamemod/aoe4ai2/commands.md)); a Simulator Backend can replace it behind the same interface. `CommandSender.new_batch` handles batching, `disable_command_send` and the trace; an implementation only provides `_send(commands)`, returning the name the batch went out under or `None` when it wasn't sent. Batches and commands as the agent uses them are in [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands).

### `CommandScriptWriter`

`FileBasedGameShim` opens one for its seat. Each batch becomes one script, `cmd_<seq>_<seat>.scar` in the game folder, `seq` counting from 0; the mod runs it with `P` set to the seat's player ([commands.md](../gamemod/aoe4ai2/commands.md#scripts)).

- **Translation.** `_TRANSLATORS` maps each command class to a function returning a `_Lua`: `spec`, what the script's setup checks and makes groups of (the table `AoE4AIScript_Prepare` takes), and `call`, the SCAR that sends it. It is deterministic: the same batch under the same name gives the same text, so a translator reads only the command, never the tick state. A command with no translator is logged and left out; a batch with none that translate writes nothing.
- **Overlapping orders.** `_settle` leaves each unit in one of the batch's orders that would replace each other, by [these rules](../../interface.md#overlapping-orders), before anything is translated. `_ORDERED` names the field with the units for each command that counts: add a new command there when its order replaces what units are doing. `_KEEPS_ORDER` matches the abilities that don't, the formations; add one there when a game shows that it [leaves a unit's order in place](../../research/unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game).
- **Script layout.** A script checks the [helpers' version](../gamemod/aoe4ai2/script_helpers.md#version), then holds the warnings, one `AoE4AIScript_Prepare` per command and one `AoE4AIScript_Run` per command ([the phases](../gamemod/aoe4ai2/script_helpers.md#phases)). The shared Lua is in the mod, so a script has only what is particular to its batch. `tests/fixtures/cmd_0_1.scar` is a script the writer's test expects verbatim and the mod's test (`gamemod/aoe4ai2/tests/test_command_scripts.py`) runs, so both sides test the same text: a layout change updates the fixture.
- **Adding a command.** Add the dataclass to `commands.py`, a translator and its `_TRANSLATORS` entry, and its row in [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands).
    - Build `call` from the [script helpers](../gamemod/aoe4ai2/script_helpers.md). A new or changed one raises their version.
    - `call` gets the prepared command as `c`, with the groups its `spec` asks for, such as `c.units` and `c.target`. Order those, never the command's own IDs, or a gone or foreign unit is back in the order. An ID left out of `spec` isn't checked. `call` makes no groups. Send with `c.queued`, never the command's own `queued`: for [units inside something](../gamemod/aoe4ai2/script_helpers.md#orders-for-units-inside) it is known only once they are out.
    - Raise `ValueError` in `__post_init__` only for what the arguments alone show. The setup checks what doesn't depend on the batch's other commands, and `call` the rest with `error(<why>, 0)` before its first `LocalCommand_*`, so that a refused command sends nothing. `Ungarrison` and `ReturnToWork` report the holders with nobody inside in the setup, and let the others' units out.
- **Queued.** A building has no order queue. Its calls `LocalCommand_EntityPos`, `LocalCommand_EntityEntity` and `LocalCommand_EntitySquad` raise with a fifth argument, and `LocalCommand_Entity`, `LocalCommand_EntityBuildSquad` and `LocalCommand_PlayerAbility` [have no `queued` parameter](../../research/command-probe/drafts/localcommand.md#functions). `SetUnitOrders` stands in for the rally points a player shift-queues.
- **Abilities.** `UseAbility` picks its call from `ABILITY_TARGETS` in `commands.py`. An ability that needs a target, the units themselves included, fires and does nothing without it, so add each one found. From a building, an ability with a target takes the target's handle, not a group, and `queued` is always `false`: the game ignores a building's queued ability. `Train` of a variant the building doesn't offer also vanishes without an error, and no cheap check for it is known.
- **Moving and garrisoning.** `Move` keeps `x` and `z` as its second and third arguments, so that calls from before it took a target still work. Its `onto` has the mod [send a unit what a click on the building does](../gamemod/aoe4ai2/script_helpers.md#checks-and-errors). `Garrison` without a target takes villagers only, since it uses Seek Shelter, a villager ability. `DropOff` at a chosen building doesn't send villagers back to work: that is known to work only [at the nearest drop-off](../../research/command-probe/drafts/journeys.md#force-villagers-to-drop-off).
- **Building.** `payOnApply` stays `false` in the calls that need no builders: `AoE4AIScript_Place` [takes the cost](../gamemod/aoe4ai2/script_helpers.md#building), and with `true` the game would charge a second time. `Cancel` refunds every foundation because `Build` charged every one, so the commands assume a seat only the agent plays ([an idea for shared seats](../../plans/ideas.md#watcher--library)).
- **Ageing up.** `AgeUp.forwarded()` gives the `Build` or `Research` that does it, and its translator uses theirs. `_AGE_UPGRADE` in `commands.py` lists the upgrade names it accepts: add a civ's new way of ageing up there.
- **Letting units out.** `Ungarrison` and `ReturnToWork` call `AoE4AI_NoteUngarrison` ([commands.md](../gamemod/aoe4ai2/commands.md#reporting-orders)) before they send anything, and the mod gives the units their orders one step after they are out, or what is queued behind a `ReturnToWork` once they are on their way. A translator needs nothing for orders to units inside but `c.queued`, `at_once` in the `spec` when it places something, and [`noted` or `places`](../gamemod/aoe4ai2/script_helpers.md#orders-for-units-inside) for units on their way into something.
- **Surrender** calls `Surrender_Notify(P)`, what the game's own surrender makes every machine run ([how it runs](../../research/command-probe/drafts/other-channels.md#how-a-surrender-runs)).
- **Orders for new units.** `SetUnitOrders` passes the mod each target's handle, never a group: the mod keeps the target, and the script's groups are destroyed when it ends.
- **Writing.** A script is written to `.tmp` and renamed into place, so the mod never reads half a script. `seq` goes up only after a successful write, since the mod looks only for the next `seq` and would never run one past a gap. A failed write logs `[CommandScriptWriter] Write failed` and drops the batch.
- **Confirmation.** `FileBasedGameShim` passes each tick's `executed_script` to `confirm`, which deletes this player's scripts up to the highest `seq` named. The mod deletes each script it runs; this removes one it left behind.

### Command trace

Given a `TraceWriter` (`commands.jsonl` in the Agent's `--trace-dir`), each closed batch that was sent, or held back by `disable_command_send`, is appended as one line; its fields are in [interface.md](../../interface.md#trace-files). A batch whose send failed isn't traced. The writer's manager opens and stops it, not the sender.

## Gameshim

`CombinationGameShim` forwards the `TickProvider` calls to its provider and the `CommandSender` calls to its sender, so it never runs either base class's own state. `FileBasedGameShim` registers its confirm callback on the `TickFileReader` before passing it on, so `confirm` and the command trace's tick (the highest tick delivered) are updated before any agent callback sees the tick. Its ready file holds `{"agent": <agent id>}`; the mod only checks the file is non-empty ([agent_wait.md](../gamemod/aoe4ai2/agent_wait.md#ready-files)).

### Terrain

`FileBasedGameShim.terrain()` reads the recorder's `terrain.json` ([terrain.md](../gamemod/aoe4ai2/terrain.md)) through `load_terrain`, which gives `None` for a missing, partly written or `{}` file. It keeps the map once a tick has been delivered; before that it reads the file on every call, as a reused folder may still hold the last game's. For a seated Agent it returns `Terrain.only` of that map: the cells its team has explored, the rest `Ground.UNKNOWN`. The explored cells come from the `explored` rows of every filtered snapshot, folded with `add_explored` before the Agent's callbacks run. This relies on the filter dropping other teams' `explored`: the field must stay out of `PUBLIC_PLAYER_FIELDS`. `add_explored` only ever adds cells, so a late tick takes nothing back. The null agent gets the whole map.

The file itself holds the whole map and bypasses the `TickFileReader`, so it isn't filtered, logged to `gamestate.jsonl` or checked against `--started-at`.

For `NULL_SEAT` the shim also copies the file into the trace folder once, through `ObservabilityManager.save_copy`, so a saved run holds its map. It tries after each delivered tick until the file loads whole and the copy succeeds; a failed copy logs `[Gameshim] Terrain not saved` and can leave a partial file, which the next try replaces. Waiting for a tick keeps a reused folder's last map out. A seated Agent must not save it: the whole map in its folder would show it unexplored ground.

The API is in [interface.md](../../interface.md#terrain-aoe4aigameshimterrain).

### Agent modes

`AgentMode` (`shim.py`) and what each mode runs are in [interface.md](../../interface.md#gameshim-aoe4aigameshimshim). `CombinationGameShim` wraps each non-`observer` `on_new_tick` and every `on_caught_up` callback in a check of `mode` at delivery, and its `new_batch` yields a batch that goes nowhere in `shim_only` mode, so a null Agent's batches are neither sent nor traced; in `send_disabled` it passes `hold` to the sender's `new_batch`, which traces the batch as `disable_command_send` would. `mode` is fixed for the game: the setter takes a mode only while it is `unspecified`, and logs (`[Gameshim] Mode is fixed for the game`) and ignores any other change; `WatcherIpcClient` likewise drops a `session_state` message that would change an `agent_mode` other than `unspecified`. `disable_command_send` is the sender's own switch for when the mod won't run command scripts, unrelated to the mode. A `shim_only` Agent never runs its `on_caught_up` callbacks, so it never writes a ready file. `FileBasedGameShim` runs `NULL_SEAT` (0) in `shim_only` mode whatever it is passed, since seat 0 is no player ([Agent processes](watcher.md#agent-processes)).

## Trace component

`FileBasedGameShim` is component `gameshim` and gets both writers from the `ObservabilityManager` it is passed, which its caller stops. Its `config()` reads the live shim, so the details for the writers are built from the constructor's arguments, before the reader and sender exist. The `mode` and `disable_command_send` setters call `record_config` with the highest tick delivered. The manager, the header and `$config` lines, `TraceWriter` and the version lock are in [observability.md](observability.md).
