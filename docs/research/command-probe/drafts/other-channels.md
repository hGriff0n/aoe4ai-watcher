# Other ways to send commands

Everything that isn't [`LocalCommand_*`](localcommand.md) or the [AI functions](ai.md). These have been tried: [`Surrender_OnSurrenderMatchRequested` and `Surrender_Notify`](#network-events-and-game-scripts), [`World_KillPlayer`](journeys.md#surrender-for-another-player), [`Cmd_Construct`](#cmd_), and among the [direct state functions](#direct-state-functions) `Player_GiftResource`, `Entity_CancelProductionQueueItem` and `EGroup_SetRallyPoint`. Where a behavior is stated without a link, it is inferred from a name or from the `.api`.

Two questions sort them:

- **Is it a player's order?** A real order pays costs, checks prerequisites and is subject to fog. A state change skips all of that, so it isn't something an Agent should use to play. The one exception, decided by the user, is [charging for a building](journeys.md#place-a-building) that a script places.
- **Does it need the screen?** Those that do act on what the human sees and selects.

| Channel | A player's order? | Needs the screen? | Use for a journey |
|---|---|---|---|
| [`SynchronizedCommand_*`](#synchronizedcommand_) | probably | no | player-owned abilities only |
| [`Cmd_*`](#cmd_) | unclear | no | none so far: `Cmd_Construct` is only a wrapper for a `LocalCommand_*` |
| [Direct state functions](#direct-state-functions) | no | no | charging for a building, cancelling production by place in the queue; test setup |
| [Network events and game scripts](#network-events-and-game-scripts) | some | no | surrender |
| [Selection and UI](#selection-and-ui) | no | yes | showing the human what the Agent does |
| [OS input](#os-input) | yes | yes | anything the UI can do |
| [RPC](#rpc) | unknown | unknown | unknown |

## `SynchronizedCommand_*`

Three functions, with the same arguments as their `LocalCommand_` versions:

- `SynchronizedCommand_PlayerAbility(player, dest, abilityPBG, skipCostAndPrereq)`
- `SynchronizedCommand_PlayerPosAbility(player, dest, pos, abilityPBG, skipCostAndPrereq)`
- `SynchronizedCommand_PlayerPosDirAbility(player, dest, pos, dir, abilityPBG, skipCostAndPrereq)`

Untested. The name suggests that every machine in a multiplayer game runs the call, where `LocalCommand_*` runs on one and is sent to the others. If so, it only matters for a [mod running on several machines](../../unknown_gameplay.md), and only for abilities the player owns.

The dump has one `Command_*` function, `Command_PlayerBroadcastMessage(player, dest, messageType, message)`. It sends a message, not an order.

## `Cmd_*`

43 script functions, none in the `.api`. They look like the wrappers mission scripts use to order units about. Their arguments can be read from their bytecode, with `string.dump` in a command script; `debug` doesn't exist in the game.

`Cmd_Construct(sgroupid, ebp, targetid, facing, queued)` is the only one read and sent. For a new site it calls `LocalCommand_PlayerSquadConstructBuilding`, so it doesn't charge either; when an unfinished building of that kind is within 5 m, it sends `SCMD_BuildStructure` ([live 5](../data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent)).

| Function | Journeys it might serve |
|---|---|
| `Cmd_Move`, `Cmd_FormationMove`, `Cmd_Retreat` | [reposition or retreat](journeys.md#reposition-or-retreat-units) |
| `Cmd_Attack`, `Cmd_AttackMove`, `Cmd_FormationAttackMove` | [attack](journeys.md#attack-a-chosen-unit-or-building), [attack-move](journeys.md#attack-move) |
| `Cmd_Stop`, `Cmd_HoldPosition`, `Cmd_FormationStop` | [hold or stop](journeys.md#hold-or-stop) |
| `Cmd_SquadPath`, `Cmd_SquadPatrolMarker` | [patrol](journeys.md#patrol) |
| `Cmd_Garrison`, `Cmd_UngarrisonSquad`, `Cmd_EjectOccupants` | [garrison](journeys.md#garrison-villagers-in-the-nearest-building), [ungarrison](journeys.md#ungarrison-and-return-to-previous-work), [rams](journeys.md#garrison-units-inside-a-ram) |
| `Cmd_Construct` | [place a building](journeys.md#place-a-building) |
| `Cmd_Ability`, `Cmd_Upgrade` | [abilities](journeys.md#use-a-unit-or-building-ability), [research](journeys.md#research-a-technology) |
| `Cmd_Surrender` | [surrender](journeys.md#surrender) |

The rest are for team weapons, demolitions, reinforcement and camouflage, which AoE4 doesn't have, or despawn the unit (`Cmd_MoveToAndDeSpawn`).

Before trying another, find out which function it calls underneath, from its bytecode or the game's own scripts. If it is a `LocalCommand_*`, its call shows a working argument list, which is the useful part.

## Direct state functions

The `Entity_*`, `Squad_*`, `EGroup_*`, `SGroup_*` and `Player_*` families change the simulation at once. They don't go through the player, so they can do things no player can, such as finish a building for free. In multiplayer, calling one on a single machine would probably desync the game.

| Function | Journey it touches | Note |
|---|---|---|
| `Entity_CancelProductionQueueItem(entity, index)` | [cancel production](journeys.md#cancel-a-queued-unit-or-research) | Works: `index` is the place in the queue, 0 for the item in production, and the whole cost comes back on the same tick, for a waiting unit and for the one in production ([live 7](../data/run_report.md#live-session-7-2026-12-28-english-no-opponent)), and for a waiting upgrade ([live 8](../data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai)) |
| `Entity_QueueProductionItemByPBG(entity, itemType, pbg)` | [queue units](journeys.md#queue-military-units-and-rally-them-to-a-point), [research](journeys.md#research-a-technology) | `itemType` is a `PITEM_*` enum. Whether it charges the cost is unknown |
| `Entity_UnloadAllFromHold(entity)` | [ungarrison](journeys.md#ungarrison-and-return-to-previous-work), [rams](journeys.md#ungarrison-units-from-a-ram) | |
| `EGroup_SetRallyPoint(egroup, pos)` | [rally](journeys.md#change-a-rally-or-rally-onto-a-friendly-unit) | Works: it moves the building's one rally point. It takes a position only ([orders.md](../../../codemap/gamemod/aoe4ai2/orders.md#rally-points)), and a third argument, `true`, doesn't queue ([live 7](../data/run_report.md#live-session-7-2026-12-28-english-no-opponent)) |
| `Squad_StopAbility(squad, ability, early)`, `Entity_StopAbility`, `Player_StopAbility` | [switch an ability off](journeys.md#use-a-unit-or-building-ability) | |
| `Squad_SetIdleFormationOverride`, `Squad_SetMovingFormationOverride` | [formation](journeys.md#change-formation) | Not in the `.api` |
| `Player_GiftResource(player, type, amount)` | [place a building](journeys.md#place-a-building), [cancel a foundation](journeys.md#cancel-a-foundation) | Works: a negative amount takes a building's cost, a positive one gives it back, both on the same tick ([live 5](../data/run_report.md#live-session-5-2026-12-26-english-age-i-no-opponent)). It moves nothing between players |
| `Squad_Kill(squad)`, `Entity_Kill(entity)` | [delete](journeys.md#delete-my-own-unit-or-building) | |
| `Player_CompleteUpgrade(player, upgrade)`, `Entity_ForceSelfConstruct(entity)` | research, building | Skip time and cost. Test setup only |
| `Squad_WarpToPos` | move | Teleports. Not in the `.api`. Test setup only |

The reading half of these families is what [confirms results](journeys.md#confirm-the-result).

## Network events and game scripts

The game's own Lua UI sends some orders as network events: a script calls `Network_CallEvent` and a handler registered with `Network_RegisterEvent` runs on every machine. `Network_CallEvent` sends `Command_PlayerBroadcastMessage` as the local player.

| Function | Journey | Note |
|---|---|---|
| `Diplomacy_SendTribute`, `Diplomacy_SendTributeNtw` | none: tribute is only for team games | `Diplomacy_AddTribute`, `Diplomacy_IncreaseTribute` and `Diplomacy_ClearTribute` look like the window's buttons that set the amount first. `Diplomacy_GetTaxRate` reads the tax. The win condition has to load the diplomacy script: `Diplomacy_TributeEnabled` may tell |
| `Surrender_OnSurrenderMatchRequested()` | [surrender](journeys.md#surrender) | Called with no arguments, it ended the game as a loss 2 ticks later ([live 2](../data/run_report.md#live-session-2-2026-12-24-french-age-i-to-iii-no-opponent)). `PlayerExt/PCMD_Surrender` had already marked the player as surrendered; the scripts don't need that, but it wasn't tried alone. The game had no opponent. Bound to the local player |
| `Surrender_Notify` | [surrender](journeys.md#surrender) | The network event's handler, `Surrender_Notify(playerID)`: [how it runs](#how-a-surrender-runs). Takes any player. Called for an AI's seat, it defeated that player and the game went on ([live 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais)). This is the library's `Surrender` |

None is in the `.api`. Read the game's `diplomacy` script for the arguments before calling one of its functions. Whether a mod can call a handler for another player is part of the [multiplayer question](../../unknown_gameplay.md).

### How a surrender runs

Read from the game's scripts, `winconditions/surrender.scar`, `core.scar` and `network.scar`, as snippets in the aoe4-mcp index. Steps 2 to 4 were seen in a game, started by calling `Surrender_Notify` for an AI's seat ([live 11](../data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais)).

1. `Surrender_OnSurrenderMatchRequested()` calls `Network_CallEvent("Surrender_Notify")`, which sends `Command_PlayerBroadcastMessage(Game_GetLocalPlayer(), Game_GetLocalPlayer(), network_events["Surrender_Notify"], "")`. Only this step is bound to the local player.
2. Every machine runs `Surrender_Notify(playerID)`. It shows "<name> surrendered" and calls `Core_SetPlayerDefeated(player.id, Surrender_LoserPresentation, WR_SURRENDER)`.
3. `Core_SetPlayerDefeated` calls `World_SetPlayerLose`, stops the player's units and disables its villagers, logs `Core_SetPlayerDefeated() - Player <n> defeated. Reason = 12`, and tells the modules.
4. `Surrender_OnPlayerDefeated`, for the reason `WR_SURRENDER` only, kills the player's landmarks, calls `World_KillPlayer(id, KPR_Lost)`, then `Surrender_CheckVictory`:
    - A surviving player has no active enemy left: that player and its allies get `Core_SetPlayerVictorious`, and the game ends.
    - Otherwise, with no human left: `Core_WinnerlessGameOver`.
    - Otherwise the game goes on. One member's surrender doesn't defeat its team.

The player's other units and buildings are gone too, which the scripts don't say.

The logs fit this:

- `game_0095`, `Surrender_Notify` for an AI's seat with others still playing: `defeated. Reason = 12`, then `killed ... due to [loss]`, and the game goes on.
- `game_0086`, a surrender with no opponent: `defeated. Reason = 12`, `Player [..] killed ... due to [loss]`, `Core_WinnerlessGameOver`, `GAME OVER`.
- AI opponents beaten in ordinary games, such as `LogFiles/AoE4_12_22_09h-48m-45s`: `defeated. Reason = 1`, then `Core_SetPlayerVictorious`, `GAME OVER`.

So for a surrender the Watcher [would report](../../../codemap/aoe4ai/watcher.md) `player_killed` with the reason `loss`, and at the end `game_over` `match_end`, with its losers from the `defeated` lines and its winners from the `Victorious` lines.

## Selection and UI

| Functions | Does |
|---|---|
| `Misc_SelectSquad(squad, selected)`, `Misc_SelectEntity(entity)`, `Misc_ClearSelection()` | changes the human's selection |
| `Misc_SetSquadControlGroup`, `Misc_SetEntityControlGroup`, `Misc_ClearControlGroup` | sets control groups |
| `UI_FlashAbilityButton`, `UI_FlashConstructionButton`, `UI_FlashProductionButton`, `UI_FlashSquadCommandButton`, `UI_FlashEntityCommandButton` | highlights a button. It doesn't press it |
| `UI_AddCommandBinding(groupName, bindingName, callbackName)`, `UI_CreateCommand` | calls our Lua when the human uses a binding |

No function that presses a command button was found, so script can't use the UI to give an order. Selecting for the human would also pull their selection away while they play. The functions fit a co-pilot that shows what it is about to do, and [OS input](#os-input), which needs the right selection first.

The probe reads the selection and control groups ([run 1](../data/run_report.md#run-1-2026-11-23-hre-age-ii-no-opponent)). It never sets them.

**Decided by the user:** the Agent gets at most 10 groups, as a human player does, and a unit may be in several. They are kept on our side instead of in the game's control groups, so the `Misc_*ControlGroup` functions weren't tested. This is input for the overseer's design.

## OS input

Mouse clicks and key presses sent to the game window. Every journey a player can do is possible in principle, including [cancelling production](journeys.md#cancel-a-queued-unit-or-research) and buttons we find no function for, and it works the same in multiplayer.

The costs: it takes the mouse and keyboard from a human at the same machine, needs the game in front, is slow, and depends on resolution, hotkeys and what is on screen. It also needs a map position turned into a screen position.

Use it as the fallback for a journey that stays Failed. It is an open item in the [backlog](../../../plans/readme.md).

## RPC

The game ships with an RPC channel its editor uses. Its client has about 200 typed calls, among them orders such as `SquadGatherCommand` and `EntityQueueBuildItem`. No connection to it has worked, and it needs dev flags that only work offline. The [AoE2Control report](../../aoe2-control/drafts/report.md#an-official-rpc-channel-exists) has the details and the next steps.

If it opens, compare its method list with the [Failed and Untested journeys](journeys.md#index) first.
