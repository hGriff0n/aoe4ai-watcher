# Unknown gameplay

Game interactions we don't know the answer to yet, including guesses shipped code makes until someone checks them. Each entry says what is unknown, why it would be worth finding out, and what we'd change if the hypothesis holds.

- **How is Jiangnan Tower army progress tracked?** We need to find what state-model key is used for the building's progress bar.
    - Why: We couldn't find it in our initial searching. The recorder is already setup to track and report on these keys.
    - If not, we can theoretically reverse engineer the formula and then compute it ourselves (either in mod or in shim). However, this is not ideal as the formula can easily change between patches

- Meditation Gardens booster `count`: `zhu_xi.scar` has 12, but game_0076 showed 10 boosts (every 240 ticks from tick 2303 to 4462); check base data or a second game before changing it

- **Is a Twin Minaret Medrese's 120 s regrowth cycle global or per bush?** Its orchards regrow to full every 120 s, gathered out or only partly gathered. The cycle may be one timer per Medrese that refills every bush at once, or a separate timer per bush.
  - Why: the recorder reads a Medrese orchard below its max once a second until it is full again, like a farm. That costs up to 120 reads per bush per cycle.
  - If global: drop the orchards from the once-a-second reads. Read the Medrese's orchards once per cycle instead, a tick or two after the cycle fires, with the phase found by logging the orchards' amounts each tick around a regrowth.

- **Does a Meditation Gardens boost nodes another player's landmark spawns?** In a team game, a Zhu Xi player could build the gardens next to an ally's Twin Minaret Medrese so its +5% pulses grow the orchards. It could be a deliberate team strategy.
  - Why: the recorder lists a gardens' nodes once, at completion. An orchard that spawns in range afterwards would gain food without being re-read until something gathers it or it drops below its max.
  - If true: at each pulse, add the spawned nodes within the gardens' radius to its node list, or re-list the radius at each pulse.

- **Do the Meditation Gardens' pulse times hold?** One game (game_0062) showed the first boost within 0.5 s of `GE_ConstructionComplete` and the later ones within 30.375 s, 60.375 s, and so on. Each added 6% of a gold, stone or berry node's amount at completion (trees 2.5%), where the tooltip says 5%.
  - Why: the recorder reads the gardens' nodes on the first tick at or after those times. If a boost lands later in another game, the read before it shows the previous amount for 30 s. If the 6% holds, the +60% cap comes after 10 boosts, and the last 2 of the recorder's 12 reads find nothing new.
  - If they differ: log each node's amount for the 8 ticks from completion and from each 30 s mark, which is how game_0062 was measured, then move `PULSE_FIRST` and `PULSE_OFFSET` to the new times; the Medrese and High Trade House searches use them too. If the cap is reached in 10 boosts, set `GARDEN_PULSES` to 10.

- **When does a High Trade House spawn its deer?** Its tooltip says a deer every 60 s. The recorder searches for them on the Meditation Gardens' pulse timings with a 60 s cadence (0.5 s after completion, then 60.375 s, 120.375 s, ...), which assumes the game times its deer the same way.
  - Why: if the game's timer runs from elsewhere, each deer is found up to 60 s late, or missed if it wanders out of the 30-unit search radius first.
  - If it times them differently: log the deer within the radius for the ticks around each expected spawn, then move the searches to just after the spawns, or search more often.

- **How do the harness and mod work in multiplayer, or with several Agents in one game?** Each machine in a multiplayer game may run the mod's SCAR, but a command script exists only in the game folder of the machine whose harness wrote it, and the Watcher launches an Agent for every agent seat in the lobby, so each machine running the harness would launch one for every seat.
  - Why: Agent-vs-Agent games, on one machine or several, and online games against humans need it.
  - What to find out: whether a script read on one machine can desync the others, which machine's `LocalCommand_*` calls take effect, and which machine's Watcher should run each seat's Agent. The answers decide whether commands stay mod-issued in multiplayer or move to human-style input.

- **Is a rally point always within 5 units of its target?** For a rally onto a building, resource or unit, the recorder expects `Entity_GetRallyPointPositions` to give a point within 5 units of the target's position, at the order or now. Check a large building, and a unit that walks off.
  - Why: a rally whose point is farther away is never confirmed, so its `target` is dropped and it is recorded as a bare position.
  - If not: raise `_RALLY_SLACK`, or measure from the building's edge in `_Confirms`.

- **Does the game show an opponent what a ram or ship holds?** It shows a [town center's count and units](command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai) to an opponent who has it in sight. The user says rams and ships do the same; no game has shown it.
  - Why: the visibility filter gives an agent the `contents` of any holder in sight, and the squads inside.
  - If they don't: have the filter hide `contents` and the passengers for rams or ships.

- **Does an opponent's choice of landmark show in any other event?** An age-up is announced to every player, but what they aged up with takes sight of the building. The visibility filter strips it from `GE_UpgradeComplete` and drops the construction events out of sight.
  - Why: an event the filter passes on that names the landmark would tell an agent more than a human knows.
  - What to try: record a game where an opponent ages up out of sight, with a seated agent, and search its `gamestate.jsonl` for the landmark.
  - If one does: narrow that event in `visibility.py` too.

- **Which finished research does a building show to a player who has it in sight?** The user says civs that age up by research generally get a UI element on the researching building, so whoever sees the building knows which upgrade was picked, and that a few other places give the same kind of hint. No game has been checked for it. [`game_0092`](command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai) showed only that a player can't see what a building is researching now.
  - Why: the visibility filter drops an opponent's `GE_UpgradeComplete` for such an upgrade, also with the building in sight, and no recorded field holds the choice. So the agent never learns what a human could see.
  - What to try: with each civ that ages up by research, look at the opponent's building after the age-up, and list the other places that show a finished choice.
  - If it holds: record the choice on the building, so that it follows sight as the building's other fields do. Take it up together with civ-specific hooks, since what is shown differs by civ.

- **Does a new unit's walk to the rally point replace orders queued before it?** The walk [shows one tick after the unit appears](command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai). Orders queued later, during the walk, follow it. With the mod's wait of 2 ticks, new units [walk to the rally point first](command-probe/data/run_report.md#live-session-10-2026-12-30-english-against-an-idle-ai).
  - Why: the mod waits those 2 ticks before it gives a new unit its building's `unit_orders`, as a guess that it does.
  - If it doesn't: drop the wait, `_WALK` in `orders.scar`.

## Uses of the library's commands not tried in a game

The `aoe4ai` library [sends these](../codemap/aoe4ai/gameshim.md#commandscriptwriter) because a similar order works. What the command probe left untried is under "What's missing" in [journeys.md](command-probe/drafts/journeys.md#index) and isn't repeated here. Where one doesn't work, have the script refuse it or send another call. The [command game run sheet](command-probe/drafts/command-game.md) tries most of them in one game.

- **Orders to a mixed group.** When some of the units or buildings are gone or not the player's, do the rest carry out the order?
- **`Move` to a building or object.** The script sends the units to its position, which for a building is inside it. Do they walk up to it?
- **Queued orders other than `Move`, `Garrison` and `Gather`.** Do `Attack`, `AttackMove`, `Patrol`, `Stop`, `HoldPosition`, `Repair`, `DropOff`, `UseAbility` (from a building too) and the abilities behind `Garrison` and `Ungarrison` without a target wait their turn? A [queued relic deposit](command-probe/drafts/journeys.md#queued-orders) visibly didn't happen.
- **A building's `Attack` on a building.** It is sent as `LocalCommand_EntityEntity` with `CMD_AttackForced`; only the form onto a unit has been seen to work.
- **Several buildings or carriers in one `Attack`, `Ungarrison` or `Delete`.** Does each of them act?
- **`DropOff` of a relic at a position away from the monk.** Does it walk there first, or drop the relic where it stands?
- **A patrolling unit's `order`.** Does it read as `move`? `Patrol` is reported as a `move`, so if the unit's `order` is anything else, `pending_orders` keeps the patrol listed or becomes unknown.
- **`UseAbility` from a building with a target.** Do `LocalCommand_EntityTargetSquadAbility`, `LocalCommand_EntityTargetEntityAbility` and `LocalCommand_EntityPosAbility` work?
- **`PlayerAbility` with an ability's name.** Only an upgrade's has been seen to work. `LocalCommand_PlayerAbility` was sent only with abilities the market owns.
- **A `Gather` in `SetUnitOrders`.** Do new units gather once they reach the rally point?
- **A `Rally` onto a unit that dies.** Do new units still walk to where it was, as they do for a [resource that is gone](../codemap/gamemod/aoe4ai2/orders.md#rally-points)?
- **`Entity_HasProductionQueue` for an unfinished building.** Is it true? If so, the script sends a `Train` there, which the game ignores without an error.
- **`Train` and `Research` without the resources.** Do `Player_GetSquadBPCost` and `Player_GetUpgradeBPCost` give what the building charges, and does the game really ignore the item?
- **Resources after a `Cancel` in the same script.** Does `Player_GetResource` include the refund at once? If not, a `Train` that the refund pays for is reported as lacking resources.
- **A full queue.** Does a building's queue have a limit, and what is it?
- **A wall with `Build`.** Does `Entity_GetFenceEntityCount` count the bastions? The script checks the resources against it times a segment's cost, so a wrong count refuses a wall the player can pay for, or places one that takes the resources below 0. Does `LocalCommand_PlayerSquadConstructFence` place a stone wall?
- **Placing without builders.** Does `LocalCommand_PlayerPlaceAndConstructFencePlanned` work with `payOnApply` `false`, and place without charging, as the call for buildings does? Does that one take landmarks, farms and siege?
- **Siege with `Build`.** Does `Player_CanPlaceStructureOnPosition` allow the site? Does `Player_GetEntityBPCost` give the cost of `unit_ram_3_<civ>`? If it gives none, the script refuses. Does a finished ram come out?
- **Helping with siege in the field.** Is there an order that sends more units to build it? It is a unit from the start, so `Build` with `target=` refuses it.
- **Ageing up.** Does a landmark work with the charge? Do the wings of the House of Wisdom, the Golden Tent's upgrades and a Templar commandery finish and give the age? If the Golden Tent takes only its abilities, `age_up_feudal_mon_ha_gol` and its siblings, `AgeUp` has to send those.
- **What a gate costs.** Does `core_convert_to_palisade_gate` charge the player? Once that is known, `Cancel` can refund a gate instead of refusing it.
- **`Delete` of an unfinished building.** The script sends the cancel and gives the cost back. Does the building go, with one refund?
