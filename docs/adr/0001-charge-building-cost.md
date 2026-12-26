# Our scripts charge a building's cost themselves

Decided by the user on 2026-12-26.

## Context

A player's click is charged on the tick the building is placed, and sends the builders. No script call we found does both:

- `LocalCommand_PlayerSquadConstructBuilding`, which `Cmd_Construct` also calls, sends the builders but never charges.
- `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` with `payOnApply` `true` takes no builders, and charges only when one gets near the site.
- `PCMD_PlaceAndConstructEntities`, the player's own command type, did nothing in every generic form tried.

The evidence is in the [run report][l5], the [failed translations][failed] and the calls tried to [place a building][place].

## Decision

`Build` does this in one script:

1. checks the resources against `Player_GetEntityBPCost`, and the site with `Player_CanPlaceStructureOnPosition`. If either fails, nothing is sent
2. sends `LocalCommand_PlayerSquadConstructBuilding`
3. takes the cost with a negative `Player_GiftResource`

The checks have to come first: the construct call turns down a blocked site without an error, and places a building the player can't afford.

## Consequences

- The charge changes the player's resources directly instead of being a player's order. It might desync a multiplayer game (untested).
- The game refunds nothing it didn't charge, so our cancel gives the cost back: `CancelFoundation` with `refund=True`.
- `GE_ConstructionCancelled` must not trigger a refund, because it also fires when a foundation is destroyed ([live session 6][l6]). A destroyed foundation refunds nothing, as for a player (the user's statement).
- Only food, wood, gold and stone are charged, not civ currencies.
- Walls and gates are to be merged into `Build`, with the same checks and charge.

Known limits, not fixed:

- The refund doesn't check that the building is still unfinished, so cancelling one that has just finished would still pay the cost back.
- `Build` doesn't check `Player_CanConstruct`. If the game turns the building down for another reason, such as the wrong age, the player still pays.

## Alternatives rejected

- **The late charge of the `Planned` call:** until a builder is near, the resources can be spent on something else.
- **Placing for free:** a player always pays, so it isn't usable in a real game.

[l5]: ../research/command-probe/data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent
[l6]: ../research/command-probe/data/run_report.md#live-session-6-2026-12-26-english-against-an-intermediate-ai
[failed]: ../research/command-probe/data/failed_translations.md
[place]: ../research/command-probe/drafts/journeys.md#place-a-building
