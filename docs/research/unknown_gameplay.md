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

- **Do building and player orders work for a player other than the local one?** The command executor runs each player's script with `P` set to that player ([commands.md](../codemap/gamemod/aoe4ai2/commands.md)). In a local single-player game, unit orders sent this way work for an AI slot: a move and two attacks did ([live session 4](command-probe/data/run_report.md#live-session-4-2026-12-25-ottoman-age-i-to-ii-against-an-easy-ai)). Training, research and placing buildings (`LocalCommand_Entity*`, `LocalCommand_Player*`) weren't tried.
  - Why: the lobby's Agent Seats can give an Agent an AI slot, or two Agents each other, on one machine, and each Agent's commands go out for its seat's player.
  - If false: an Agent can only play the local player's seat, and the lobby should allow only that one.

- **How do the harness and mod work in multiplayer, or with several Agents in one game?** Each machine in a multiplayer game may run the mod's SCAR, but a command script exists only in the game folder of the machine whose harness wrote it, and the Watcher launches an Agent for every agent seat in the lobby, so each machine running the harness would launch one for every seat.
  - Why: Agent-vs-Agent games, on one machine or several, and online games against humans need it.
  - What to find out: whether a script read on one machine can desync the others, which machine's `LocalCommand_*` calls take effect, and which machine's Watcher should run each seat's Agent. The answers decide whether commands stay mod-issued in multiplayer or move to human-style input.
