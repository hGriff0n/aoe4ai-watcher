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

`commands.py` holds the interface and `command_scripts.py` the implementation over the mod's command scripts ([commands.md](../gamemod/aoe4ai2/commands.md)); a Simulator Backend can replace it behind the same interface. `CommandSender.new_batch` handles batching, `disable_command_send` and the trace; an implementation only provides `_send(commands)`, returning the name the batch went out under or `None` when it wasn't sent. Batches and commands as the agent uses them are in [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands). The commands still to come are in [core-commands.md](../../plans/specs/core-commands.md).

### `CommandScriptWriter`

`FileBasedGameShim` opens one for its seat. Each batch becomes one script, `cmd_<seq>_<seat>.scar` in the game folder, `seq` counting from 0; the mod runs it with `P` set to the seat's player ([commands.md](../gamemod/aoe4ai2/commands.md#scripts)).

- **Translation.** `_TRANSLATORS` maps each command class to a function returning a `_Lua`: `call`, its SCAR; `actors`, the IDs that get the order; and `targets`, the IDs it is aimed at. A command with no translator is logged and left out; a batch with none that translate writes nothing.
- **Actors and targets.** The script's `run` leaves out the actors that are gone or, by `is_own`, not the player's, and reports them; a gone target skips the command. `call` gets the actors left as `ids`. Use `ids` in a translator, never the command's own list, or a gone or foreign unit is back in the order. An ID left out of both lists has no handle.
- **Units inside.** `unreachable`, called by `run`, is the only place that leaves out a unit for being inside something, or for a queued order behind a `Garrison` of the same script. The game drops orders queued for both. `run` gets the command's `queued`, `nil` for a command without the field. The script's `entering` table holds the units on their way in: a translator that sends units inside fills it, as `Garrison` does.
- **Adding a command.** Add the dataclass to `commands.py`, a translator and its `_TRANSLATORS` entry, and its row in [interface.md](../../interface.md#commandsender-aoe4aigameshimcommands). Raise `ValueError` in `__post_init__` only for what the arguments alone show; the SCAR checks the rest with `error(<why>, 0)`, before its first `LocalCommand_*`, so that a refused command sends nothing. `_PRELUDE` has the helpers:
    - `units`, `villagers` and `actors` (units and buildings) check who is ordered and give their groups, `target` resolves an ID or position, and `order` and `use` pick the `LocalCommand_*` form for the target's kind, for a command type and an ability.
    - `building` takes one ID and checks that it is one of the player's own buildings; `producer` also checks that it is finished and has a production queue. The game says an unfinished building has one too. Mongol buildings, `_mon` in the name, aren't judged unfinished: the game's own scripts don't go by their progress. `blueprint` looks up an exact name and refuses an unknown one, where the game's getter raises.
    - `is_building` goes by the blueprint name too, so that a wall's piece counts, finished or not.
    - `shortage` names the resources the player has too little of for a number of pieces, and `pay` gives a cost, or takes it with sign -1.
    - `produce` refuses an item for a full queue (`QUEUE_CAPACITY`), counting in `queue_sizes` what the script has queued, since the game drops one without an error. It then sends the item and reports a lack of resources, the one error raised after sending. Don't refuse for that: the cost getters give the usual cost, and some buildings may charge less.
    - `order` also reports the order to the recorder. After `use` or a direct call, call `note`, or `pending_orders` misses the order ([commands.md](../gamemod/aoe4ai2/commands.md#reporting-orders)). On a mod build without `AoE4AI_NoteOrder` the order is still given, but each such command reports an error. The type passed to `note` has to be one of `$defs/pendingOrder` in `schemas/tick.schema.json`, which has none for a patrol, so `Patrol` reports a `move`.
    - `for_each_holder` calls a function for each building or carrier with the IDs `inside` it, and reports the empty ones.
    - Groups are reused by name: a second `units` call empties the first one's group, so send one group's order before making the next.
- **Abilities.** `UseAbility` picks its call from `ABILITY_TARGETS` in `commands.py`. An ability that needs a target, the units themselves included, fires and does nothing without it, so add each one found. From a building, an ability with a target takes the target's handle, not a group, and `queued` is always `false`: the game ignores a building's queued ability. `Train` of a variant the building doesn't offer also vanishes without an error, and no cheap check for it is known.
- **Building.** The game charges nothing for what a script places, so `Build` takes the cost and `Cancel` gives it back ([ADR 0002](../../adr/0002-charge-building-cost.md)).
    - `place` compares `owned`, the player's buildings and for siege also its units, before and after the call, and charges each piece that appeared by its own blueprint. This relies on the game carrying out a script's order before the call returns. With `payOnApply` `true` in the calls that need no builders, the game would charge a second time.
    - A wall is checked against `wall_cost`, but charged by what appeared. `Entity_GetFenceEntityCount` counts the segments only, so `wall_cost` adds an end piece at each end, whose cost it reads from its own blueprint, `..._wall_bastion_...` or `..._palisade_bastion_...`.
    - A gate over a finished piece goes through `gate_site`, which takes the wall's direction from the nearest other piece and faces the gate straight across it.
    - Siege put up in the field has no building progress, so `Build` with `target=` takes health below full as unfinished.
    - An unfinished gate is refunded only when `is_over_wall` finds the finished piece under it. One made by the ability has none, and the game itself charged part of it.
    - `check_cancel` refuses what can't be refunded, and `cancel_building` cancels and pays back. `is_unfinished` needs health above 0 too: a cancelled building stays until the next tick, with none left. The script's `cancelled` table keeps a second `Cancel` or `Delete` in the batch from paying again. `Delete` checks every building before it sends anything.
- **Ageing up.** `AgeUp.forwarded()` gives the `Build` or `Research` that does it, and its translator uses theirs. `_AGE_UPGRADE` in `commands.py` lists the upgrade names it accepts: add a civ's new way of ageing up there.
- **Letting units out.** `Ungarrison` and `ReturnToWork` call `AoE4AI_NoteUngarrison` ([commands.md](../gamemod/aoe4ai2/commands.md#reporting-orders)) before they send anything, and the mod then gives the units the building's rally target and orders once they are out. Orders the script itself queues for them are lost.
- **Surrender** calls `Surrender_Notify(P)`, what the game's own surrender makes every machine run ([how it runs](../../research/command-probe/drafts/other-channels.md#how-a-surrender-runs)).
- **Orders for new units.** `SetUnitOrders` passes the mod each target's handle, never a group: the mod keeps the target, and the script's target group is filled again for the next one.
- **Cancel** uses `Entity_CancelProductionQueueItem`, which changes the game's state directly instead of giving a player's order.
- **What an ID names** is looked up by the script when it runs, with `Squad_IsValid`, `Entity_IsValid` and `Entity_GetSquad`. Don't look it up in the library's tick state: that is at least a tick old and narrowed to the seat's view, so a unit that died or an animal that became a carcass would be sent the wrong call. A wild animal's ID in the ticks is its entity's, and the script uses its squad. No ID is both a squad's and an entity's: the game counts squads from 50000 and entities from 1000005000.
- **Kinds told by blueprint name.** The script tells a villager by `villager` in the name, a scout by `^unit_scout_`, a relic by `^relic`, a building by `^building_`, and one that villagers gather from by `^building_resource_` or `farm`. These patterns are a [guess](../../research/scratch.md) that every civ's names fit: a unit or building they miss is refused or sent the wrong call. A monk carrying a relic is told by its state key `is_carrying_entity` instead.
- **Script layout.** The script first looks up a handle for every ID its commands use, then runs each command in its own `pcall`. It returns a message for each command skipped or failed ([their form](../../interface.md#commandsender-aoe4aigameshimcommands)), which the mod writes to the tick's errors file ([commands.md](../gamemod/aoe4ai2/commands.md#errors)). `tests/fixtures/cmd_0_1.scar` is a script the writer's test expects verbatim and the mod's test (`gamemod/aoe4ai2/tests/test_command_scripts.py`) runs, so both sides test the same text: a layout change updates the fixture.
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
