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

- **Does a scout's `COMMITTED_ABILITY` slot keep naming the carcass it carries after another order?** It was only read while the scout walked to the drop-off on its own. The [check game](command-probe/drafts/probe-game.md#9-a-deer) reads it after a move.
  - Why: the recorder remembers the last carcass while the scout reads as carrying, in case the slot empties. A slot that names another carcass instead would put the wrong one in `contents`.
  - If it keeps it: drop the remembered ID in `_Item`.

- **What does a unit walking to garrison show as?** No garrison order was read in a game. The [check game](command-probe/drafts/probe-game.md#3-a-villager) sends one.
  - Why: `order` has no `garrison` type. The unit may show as a `move` or an `ability` with the building as `target`, or as not known, which would leave a garrison order in `pending_orders` once the unit is inside.
  - If it fills a slot of its own: add a type for it to `_ORDERS` and the schema.

- **Does `GE_SquadCommandIssued` name every squad of a group order?** In `game_0009` a group move [named only one](replay-files/recorder-issues.md#misleading-events). The [check game](command-probe/drafts/probe-game.md#5-queued-moves) counts them for a group of five.
  - Why: a player's order makes `pending_orders` unknown only for the squads the events name, so the others would keep a list that is out of date.
  - If not: also mark the selected squads' lists unknown.

- **Which building did a new unit come from?** `GE_BuildItemComplete` names the squad and the player, not the building.
  - Why: a building's `unit_orders` can't be given to its units until this is known.
  - What to try: the building nearest the unit's first position, or the one whose `queue` lost that blueprint. The [check game](command-probe/drafts/probe-game.md#8-which-building-made-the-unit) tries both with two barracks side by side.
  - Seen in `game_0091`: units first appeared 4.5 to 6.5 m from the middle of the barracks that made them, once 7.9 m, and the neighbouring barracks 12 m away was never closer than 8.7 m. Nearest was right each time, but no two finished on one tick, and the side a unit comes out on varies ([details](command-probe/data/run_report.md#live-session-7-2026-12-28-english-no-opponent)). The distance depends on the building: 8.5 m at a town center.
  - If nothing tells two buildings apart on one tick: match the unit's walk with the buildings' rallies.

- **Does the game show an opponent how many units, or which, a building, ram or ship holds?** The [check game](command-probe/drafts/probe-game.md#12-optional-an-opponent) checks a town center.
  - Why: the visibility filter hides all of it, `contents` and the garrisoned squads themselves, so an agent may know less than a human player.
  - If it does: have the filter pass on what the game shows, such as a count.
