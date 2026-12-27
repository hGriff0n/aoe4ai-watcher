# Known bugs

Bugs and gaps in this repo's shipped code that research turned up and nobody has fixed. Each entry links its evidence; delete an entry in the change that fixes it.

Bugs in the command probe's own `code/` are in [journeys.md](../research/command-probe/drafts/journeys.md#known-charge-and-refund-bugs).

## Recorder

- **`held_item` stays 0 on a monk carrying a relic.** It reads `Squad_GetSlotItemCount`, which doesn't count one.
    - Meanwhile: the relic's `position` moves with the monk
    - Evidence: [live session 6](../research/command-probe/data/run_report.md#live-session-6-2026-12-26-english-against-an-intermediate-ai), "Also found"
- **Holy-site captures aren't recorded.** In `game_0085` a capture showed neither as a change on the site nor as an event, so an agent can't tell who holds a site.
    - Evidence: [live session 1](../research/command-probe/data/run_report.md#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent), the `RallyToEntity` rows, and [the journey](../research/command-probe/drafts/journeys.md#capture-a-holy-site-convert-or-heal)
- **A rally a script sets onto a resource, building or unit is recorded without its target.** It shows as a position only, and one in `game_0085` (tick 4900) not at all. Agents' own rallies are script ones.
    - Cause of the missing one (inferred from `_Rally` in `recorder.scar`): the last command event wins and script orders fire none, so a rally the player ordered earlier by hand keeps being reported over a later script one
    - Meanwhile: the sender remembers what it set
    - Evidence: [live session 1](../research/command-probe/data/run_report.md#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent), "Also found"
- **`garrison` is absent for a squad inside a ram.** Seen in `game_0086` with a field-built French ram, though [recorder.md](../codemap/gamemod/aoe4ai2/recorder.md#entity-fields) says the field covers rams.
    - Meanwhile: the squad's `position` is the ram's
    - Evidence: [live session 2](../research/command-probe/data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent), the `GarrisonSquad` row, and [the journey](../research/command-probe/drafts/journeys.md#garrison-units-inside-a-ram)

## Simulator

Until the charges and refunds are fixed, a mod test that places a building sees a charge and refund the game may never make.

- **`LocalCommand_PlayerSquadConstructBuilding` charges at placement.** The game never charges for it.
    - Evidence: [player functions](../research/command-probe/drafts/localcommand.md#player-functions); [live session 2](../research/command-probe/data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent), "Also found"; [live session 5](../research/command-probe/data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent)
- **`LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` charges at placement.** The game charges only when a builder gets near the site, with `payOnApply` `true`, and never with `false`.
    - Evidence: [player functions](../research/command-probe/drafts/localcommand.md#player-functions); [live session 4](../research/command-probe/data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai); [live session 5](../research/command-probe/data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent)
- **A cancel refunds the whole cost.** The game refunds only what it charged.
    - Evidence: `CMD_CancelConstruction` in [command types](../research/command-probe/drafts/localcommand.md#command-types); [live session 5](../research/command-probe/data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent)
- **`LocalCommand_PlayerUpgrade` does nothing for an upgrade no building produces**, such as an Ottoman vizier point. The game completes it on the command's tick.
    - Evidence: [player functions](../research/command-probe/drafts/localcommand.md#player-functions); [live session 4](../research/command-probe/data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai), the `ChooseCivUpgrade` row
- **A mod can't finish a foundation placed without builders.** `SCMD_BuildStructure`, which sends builders to a foundation in the game, makes no entry in the Simulator.
    - Meanwhile: the test sets the builder itself, as [sim.md](../codemap/modtest-framework/sim.md#construction) describes
    - Evidence: `SCMD_BuildStructure` in [command types](../research/command-probe/drafts/localcommand.md#command-types); [live session 4](../research/command-probe/data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai), the `JoinBuild` rows
- **`queued` is ignored, so a second build order replaces the first.** In the game one villager built a barracks and then a house.
    - Evidence: [live session 2](../research/command-probe/data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent), the "`Build` twice" row
- **A site destroyed before completion emits no `GE_ConstructionCancelled`.** The game fires it with `GE_EntityKilled`.
    - Evidence: [live session 6](../research/command-probe/data/run_report.md#live-session-6-2026-12-26-english-against-an-intermediate-ai), "Building"
- **Placement is stricter about trees and keeps the exact position.** Every declared tree blocks a site, and the site stays where it was ordered. In the game straggler trees don't block one, and the site is moved onto the game's grid.
    - Evidence: "Also found" in [live session 1](../research/command-probe/data/run_report.md#live-session-1-2026-12-24-hre-age-i-to-ii-no-opponent) and [live session 2](../research/command-probe/data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent)
