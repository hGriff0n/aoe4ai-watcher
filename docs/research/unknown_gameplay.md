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

The `aoe4ai` library [sends these](../codemap/aoe4ai/gameshim.md#commandscriptwriter) because a similar order works. What the command probe left untried is under "What's missing" in [journeys.md](command-probe/drafts/journeys.md#index) and isn't repeated here. Where one doesn't work, have the script refuse it or send another call. The [command game run sheet](command-probe/drafts/command-game.md) has the steps for those a game can still show.

- **Destroying a group right after the order that used it,** in the same script. Do the units still carry the order out? [`game_0095`](command-probe/data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais) shows only that clearing and refilling a group is safe. If they don't, `AoE4AIScript_Finish` has to wait for a later tick.
- **Orders for units let out.** The mod sends them on the first tick a unit is outside, the first one unqueued. Does that one replace the walk to the rally? Does a unit read as outside before an order to it takes effect? If so, `AoE4AIOrders_LetOut` has to wait a tick or more.
- **Orders queued behind a `Garrison`.** Does the game keep them once the units are inside? In the `Garrison`'s own batch the library refuses them; from a later batch, sent while the units still walk in, it sends them, and the game probably drops them. The two are to be handled the same way; which is decided after the command game. Orders sent once the units are inside are a separate case: the mod keeps those.
- **Letting units out of a building without a rally.** Do they go on with the orders they had before going in, as the user believes? Does the library's `Ungarrison`, whose unload has the building's position as target, do the same as the player's button, which has none? The mod sends no order then, but starts `pending_orders` anew as empty, which is wrong if they go on. And the first order kept for them inside is sent unqueued, which would cancel the earlier ones.
- **A carrier's unload queued behind its move.** `Ungarrison` of a ram to a position sends `SCMD_UnloadSquads` with `queued` `true` behind the move. Does the ram let everyone out at the end?
- **A direct order to a unit inside.** Does an unqueued order such as a move bring that one unit out? The mod keeps the order until the unit is out ([what is known](command-probe/drafts/journeys.md#direct-orders-to-a-unit-inside)). If it does, one unit of several could be ordered out, which the library refuses.
- **Units let out toward a rally.** The mod orders them onto the rally's target as [this table](../codemap/gamemod/aoe4ai2/orders.md#units-let-out) says, with the building's `unit_orders` behind. Do they end up doing what a produced unit does?
- **A rally onto an own building.** Do the units a building makes go inside, or stand beside it? The mod sends units let out inside, as a guess that produced ones go in. If they don't, drop the `garrison` from `_AtRally` in `orders.scar`. Does `Entity_CanLoadSquad(building, squad, false, false)` say whether the building can hold the unit, and `false` when it is full? If the read fails, they only walk there.
- **Units inside a destroyed holder.** Are they lost with it, as the user believes, or thrown out, and where? If they come out, on which tick? The mod forgets the orders kept for them once the holder's ID is gone, so they get them only if they come out before that. If they are thrown out, `AoE4AIOrders_LetOut` could hand the orders over.
- **Rallies of produced units.** What does a unit do whose building is rallied by a script onto an enemy unit or building, a monk's onto a relic, a scout's onto a deer? If it differs from the table, change `_AtRally` in `orders.scar`.
- **A scout that kills a deer it was ordered to attack.** Does it pick up the carcass, with Professional Scouts, or stand there? If it stands, a rally onto a deer needs a pickup behind the attack.
- **Soldiers' attack on a deer.** Do they hunt it? Only villagers, onto a boar, have been seen to attack an animal on a script's order.
- **Queued orders never sent.** Do `pickup_carcass`, an `SCMD_Load` into a ram and an `SCMD_Attack` onto a building work queued? `SetUnitOrders` and rallies of units let out can send them so.
- **Which abilities interrupt a unit's order?** The library takes only formations not to. To be investigated ability by ability, and perhaps kept as data per ability; `_KEEPS_ORDER` in `command_scripts.py` holds the exceptions until then.
- **How much of choosing the right units is the agent's own responsibility?** The library splits an order between the units inside and outside for now, and refuses one for some of a blueprint inside. To be investigated in games an agent plays.
- **`Build` with `target=` on siege in the field, queued.** Unqueued it works. Does the queued one wait its turn?
- **`Garrison` without a target for other units.** It uses Seek Shelter, a villager ability, and is refused for others. What does it do for them?
- **Walls by Delhi's troops.** Do they build one with `Build`?
- **`UseAbility` from a building with a target.** Do `LocalCommand_EntityTargetSquadAbility`, `LocalCommand_EntityTargetEntityAbility` and `LocalCommand_EntityPosAbility` work?
- **`PlayerAbility` with an ability's name.** Only an upgrade's has been seen to work. `LocalCommand_PlayerAbility` was sent only with abilities the market owns.
- **A landmark placed without builders.** Does `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` take one? It takes houses, farms and rams.
- **Ageing up without a landmark.** Do the wings of the House of Wisdom, the Golden Tent's upgrades and a Templar commandery finish and give the age? If the Golden Tent takes only its abilities, `age_up_feudal_mon_ha_gol` and its siblings, `AgeUp` has to send those.
- **What the game gives back for a gate made by the ability.** The game charges the gate's cost less the piece's. If a cancel gives all of that back, `Cancel` can refund the rest instead of refusing the gate.
