# Simulator events

The `GE_*` events the Simulator's mechanics emit ([sim.md](../sim.md#mechanics)). Each reaches the mod's listeners ([rules.md](rules.md)) on the tick it is emitted, after every mechanic of that tick has run. In `sim.events` a payload value is a tagged tuple (`('entity', id)`, `('blueprint', kind, name)`); the mod gets the matching handle ([sim.md](../sim.md#events)). The types below are what the mod gets.

Shape says whether the payload's field names and types were seen in a recording, as the source named, or assumed; an assumed shape is listed in [assumed-behaviors.md](../assumed-behaviors.md#simulator-mechanics). The game sends more events than these; a test fires any other with `runner.fire_event` and chooses its fields ([driver.md](../driver.md#events)).

| Event | Emitted by, when | Payload | Shape |
|---|---|---|---|
| `GE_ConstructionStart` | `construction`, on the tick a `build` is applied and the site placed | `entity` (entity, the site), `pbg` (entity blueprint), `player` (player, the owner) | Observed, `game_0048` |
| `GE_ConstructionWorkerStart` | `construction`, on the first tick a builder in reach raises the site's progress | As `GE_ConstructionStart` | Assumed |
| `GE_ConstructionComplete` | `construction`, on the tick progress reaches 1. `age_up` reads its `entity` on the next tick | As `GE_ConstructionStart` | Observed, `game_0048` |
| `GE_ConstructionCancelled` | `construction`, on the tick a `cancel_construction` is applied, before the site is destroyed, so its handle still works in the listener | As `GE_ConstructionStart` | Observed, `game_0048` |
| `GE_BuildItemStart` | `production`, on a squad's first countdown tick | `pbg` (squad blueprint), `player` (player, the building's owner). The building isn't named | Observed, `game_0091` |
| `GE_BuildItemCancelled` | `production`'s `cancel` of a queued squad | As `GE_BuildItemStart` | Observed, `game_0091` |
| `GE_BuildItemComplete` | `production`, on the tick a trained squad spawns, which has already left the building's queue | `pbg` (squad blueprint), `player` (player, the building's owner), `spawnedSquad` (squad) | Observed, `game_0045` to `game_0048` |
| `GE_UpgradeStart` | `research`, on the tick an upgrade is queued, also behind another item | `executer` (entity, the building), `upgrade` (upgrade blueprint) | Observed, `game_0045` to `game_0048` |
| `GE_UpgradeComplete` | `research`, on the tick an upgrade completes; `age_up`, on the tick after a landmark's `GE_ConstructionComplete` that grants an age | `executer` (entity: the building, or the landmark), `upgrade` (upgrade blueprint: the one researched, or `feudal_age`, `castle_age`, `imperial_age`) | Observed, `game_0045` to `game_0048` |
| `GE_UpgradeCancelled` | `research`, right after `GE_UpgradeComplete` on a completion tick; `research`/`production`'s `cancel` of a queued upgrade | `executer` (player), `upgrade` (upgrade blueprint) | Observed, `game_0045` to `game_0048` |
| `GE_EntityKilled` | `gathering`, on the tick a node's amount of one resource reaches 0, once per resource; the node stays on the map | `victim` (entity, the node) | Assumed |
