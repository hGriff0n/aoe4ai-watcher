# Terrain

`gamemod/aoe4ai2/assets/scar/terrain.scar` keeps the ground each team has explored, for the ticks ([Explored ground](#explored-ground)), and measures the whole map's ground and heights, explored or not, writing them once to `terrain.json` in the [game folder](recorder.md#output-location). `recorder.scar` imports it, calls `AoE4AITerrain_Clear` at init, which writes the `{}` placeholder so that a reused folder doesn't show the last game's map, and calls `AoE4AITerrain_Step` each tick while `enable_tick_export` is on ([Settings](recorder.md#settings)). The letters and the shape are in `$defs/terrain` of `schemas/tick.schema.json`; the Python side is [gameshim.md](../../aoe4ai/gameshim.md#terrain).

- **Pace.** Cells are 4 m (`_CELL`) and 1000 are measured per tick (`_CELLS_PER_TICK`), so the file appears some ticks into the game. Lower the pace if the start of a large map stalls.
- **Needs a villager.** Whether ground can be walked is asked for a villager's entity (`World_GetSpawnablePosition`), any player's. On ticks with none on the map nothing is measured, so a game that never has one keeps `{}`.
- **Blocked ground.** The getter moves a point off ground that can't be walked. Up to 0.71 units is only the snap to the middle of a 1 m cell, so `_BLOCKED` (1) must stay above that.
- **Cliffs.** Trees, nodes and buildings block ground too. Blocked land is a cliff only when it rises or falls to a neighbour cell by at least `_CLIFF` (0.7) per unit of distance, or lies at the map's edge; the rest is written as land, since the ticks hold what stands on it.

## Explored ground

No getter gives explored ground, only what is in sight now (`Player_CanSeePosition`). So `AoE4AITerrain_Explore`, called each tick per team with the team's `rep` ([Visibility](recorder.md#visibility)), keeps every cell whose middle has been in sight. Allies share sight, so each teammate's [`explored`](recorder.md#player-fields) carries the team's rows. Its cells are 8 m (`_EXPLORED_CELL`), sent as `explored_cell` in `terrain.json`.

- **Pace.** Each cell not explored yet is looked at once per 32 ticks (`_EXPLORED_PASS`, 4 s), a share of the rows per tick. A fully explored row is never looked at again, so the work ends once the map is explored.
- **Missed ground.** Ground that is in sight for less than 4 s can be missed: a thin strip at the edge of a moving scout's sight. A higher `_EXPLORED_PASS` widens it.
- **Explored or revealed maps.** A lobby that starts the map explored without revealing it isn't noticed, so that ground counts as unexplored until it is seen. A revealed map is all in sight, so it counts as explored after the first pass.
- **Resending.** `AoE4AITerrain_Resend` has every row sent again, unchanged, twice per lap of the [ring](recorder.md#tick_nnnjson), so an agent that joins after the first ticks are overwritten still gets all of them. With ring 0 no tick is overwritten and nothing is sent again.
