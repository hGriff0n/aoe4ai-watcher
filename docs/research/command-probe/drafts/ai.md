# AI functions

The engine's functions for steering its own AI players: what exists, which [journeys](journeys.md) they might serve, and what has to be known before using them.

**Nobody has called any of them.** Names come from the dump and descriptions from `Essence_ScarFunctions.api`. Everything about how they would behave in a game is inferred from those two.

| Prefix | Functions | What it steers |
|---|---|---|
| `AI_*` | 116 | an AI player as a whole: on or off, locks, encounters, prefabs, economy wishes |
| `AIPlayer_*` | 96 | one AI player's strategy: gathering, production, scouting, ability priorities. Many only read |
| `AIEncounter_*` | 117 | one encounter: a task given to a group of the AI's units |
| `AISquad_*` | 49 | one squad as the AI sees it. They read state or set state-model values; none gives an order |

These set goals, and the AI chooses the orders. `LocalCommand_*` gives the orders themselves. So the AI functions suit "keep producing" or "defend here" better than "this villager to that tree".

## What to establish first

1. **Does any of it act on a human's player slot?** The functions take an AI player. `AI_Enable(player, true)` and `Game_AIControlLocalPlayer` (not in the `.api`, arguments unknown) are the two that might give a human slot an AI. If neither does, these functions only serve seats that are AI players.
2. **Does the AI then take over everything?** If it runs the whole economy, our orders and its orders fight. `AI_LockSquad(player, squad)`, `AI_LockSquads(player, sgroup)` and `AI_LockEntity(player, entity)` take units and buildings away from it, and the `AI_Unlock*` ones give them back.
3. **Does it play by the rules?** Whether orders made this way respect cost, fog and prerequisites is unknown.
4. **Can we see what it did?** AI players [fire no command events](../../replay-files/recorder-issues.md#events-show-what-the-state-cant), so only the state shows the result.
5. **Does it work where the mod runs?** `AI_IsLocalAIPlayer` implies an AI runs on one machine, which matters in multiplayer.

The first test needs no human slot: in a skirmish with an AI opponent, lock one of its squads and check that it stops taking orders, then give it an encounter with a target position.

## Encounters

An encounter gives a group of squads a target and a way to behave. The likely order of calls:

1. `AI_CreateEncounter(player, encounterType)`, where the type is probably one of the `TASK_*Encounter` enums below.
2. `AIEncounter_ResourceGuidance_SquadGroup(encounter, sgroup)`: which squads take part.
3. `AIEncounter_TargetGuidance_SetTargetPosition(encounter, pos)`, `…_SetTargetEntity(encounter, entity)` or `…_SetTargetSquad(encounter, squad)`, with `…_SetTargetArea` and `…_SetTargetLeash` for the radii.
4. `AIEncounter_Trigger(encounter)`. Its description in the `.api` is a copy of another function's, so what it does comes from its name only.
5. `AIEncounter_Pause(encounter, pause)` or `AIEncounter_Cancel(encounter)`.

| Enum | Journeys it might serve |
|---|---|
| `TASK_AttackEncounter` | [attack a chosen target](journeys.md#attack-a-chosen-unit-or-building), with `AIEncounter_CombatGuidance_AddForcedCombatTarget{Squad,Entity,SGroup,EGroup}` naming the targets |
| `TASK_FormationAttackMoveEncounter` | [attack-move](journeys.md#attack-move) |
| `TASK_MoveEncounter`, `TASK_FormationMoveEncounter` | [reposition or retreat](journeys.md#reposition-or-retreat-units) |
| `TASK_DefendEncounter`, `TASK_FormationDefendAreaEncounter` | holding an area, which `SCMD_HoldPosition` does for one unit. `AIEncounter_TargetGuidance_SetPatrolWander` and `…_SetPatrolPathByName` add [patrols](journeys.md#patrol) |
| `TASK_ScoutEncounter` | [scouting](journeys.md#move-a-scout-into-fog-of-war) |
| `TASK_GatherEncounter` | [gathering](journeys.md#reassign-villagers-to-a-resource) |
| `TASK_AbilityEncounter` | [abilities](journeys.md#use-a-unit-or-building-ability) |
| `TASK_TownLifeEncounter`, `TASK_FormationPhaseEncounter` | none known. `AIEncounter_EngagementGuidance_EnableConstruction` belongs to Town Life |

Two switches cover garrisoning: `AIEncounter_CombatGuidance_EnableCombatGarrison(encounter, enable)` and `AIEncounter_DefenseGuidance_EnableIdleGarrison(encounter, enable)`.

Prefabs are the older-looking way to the same thing: `AI_AddPrefab(…)`, then `AI_SetPrefabSelection_SGroup` and `AI_SetPrefabTarget_{Position,SGroup,EGroup,Waypoints}`.

## Economy and production

| Function | Journeys it might serve |
|---|---|
| `AIPlayer_SetGathererDistributionOverride(player, distribution)`, then `AIPlayer_UpdateGathering(player)` | [reassign villagers](journeys.md#reassign-villagers-to-a-resource) as a share per resource. The `.api` types the distribution as a number, though a share per resource needs a table |
| `AI_SetResourceIncomeDesire(player, resourceType, income)` | the same, as a wanted income. It also affects the AI's building and production |
| `AIPlayer_UpdateSkirmishProduction(player)` | [keep producing](journeys.md#keep-buildings-producing-without-a-break) |
| `AIPlayer_PushUnitTypeScoreMultiplier(player, unitType, multiplier, multiplierId)` | not production: the `.api` says it weighs unit types as targets |
| `AIPlayer_UpdateSkirmishScoutingTasks(player)` | [scouting](journeys.md#move-a-scout-into-fog-of-war) |
| `AIPlayer_UpdateSkirmishAttackAndCaptureTasks(player)` | attacks and [holy sites](journeys.md#capture-a-holy-site-convert-or-heal) |
| `AIPlayer_SetAbilityPriorityOverride(player, ability, priority)` | [abilities](journeys.md#use-a-unit-or-building-ability). `-1` turns one off |
| `AI_SetPBGRepairPriority(player, name, priority)` | [repair](journeys.md#repair-a-building) |
| `AI_EnableEconomyOverride(player, name, enable)` | unknown: the override names aren't in the dump |
| `AI_DoString(playerId, code)` | runs Lua in the AI's own environment, where the AI's scripts might be reachable |

No AI function found covers cancelling production, tribute, trade routes, rally points, walls, relics or surrender.

## Helpers that don't give orders

These could help the `LocalCommand_*` steps even if the AI itself is no use, provided they answer for a human player.

| Function | Use |
|---|---|
| `AI_FindConstructionLocation(player, building, pos)` | a legal building site near a point; returns `INVALID_POS` when there is none |
| `AI_FindClosestOpenPositionForStructure(player, building, pos)` | the same, nearest first |
| `AI_FindClosestOpenPositionForAbility(caster, ability, pos)` | a legal point for an aimed ability |
| `AIPlayer_GetKnownResourceDeposits(player, resourceType, includeDepleted)` | the deposits that player has seen |
| `AIPlayer_FindClosestSiegeTarget(player, egroup, minSections, unbreached, pos)` | the nearest wall that fits |
| `AIPlayer_IsPointThreatened(player, pos, filterBuildings, threshold)` | whether a point is dangerous |

Test these first: each needs one call and no change to the game.
