# Terrain

`gamemod/aoe4ai2/assets/scar/terrain.scar` measures the map's ground and heights and writes them once to `terrain.json` in the [game folder](recorder.md#output-location). `recorder.scar` imports it, writes the `{}` placeholder at init, so a reused folder doesn't show the last game's map, and calls `AoE4AITerrain_Step` each tick while `enable_tick_export` is on ([Settings](recorder.md#settings)). The letters and the shape are in `$defs/terrain` of `schemas/tick.schema.json`; the Python side is [gameshim.md](../../aoe4ai/gameshim.md#terrain).

- **Pace.** Cells are 4 m (`_CELL`) and 1000 are measured per tick (`_CELLS_PER_TICK`), so the file appears some ticks into the game. Lower the pace if the start of a large map stalls.
- **Needs a villager.** Whether ground can be walked is asked for a villager's entity (`World_GetSpawnablePosition`), any player's. On ticks with none on the map nothing is measured, so a game that never has one keeps `{}`.
- **Blocked ground.** The getter moves a point off ground that can't be walked. Up to 0.71 units is only the snap to the middle of a 1 m cell, so `_BLOCKED` (1) must stay above that.
- **Cliffs.** Trees, nodes and buildings block ground too. Blocked land is a cliff only when it rises or falls to a neighbour cell by at least `_CLIFF` (0.7) per unit of distance, or lies at the map's edge; the rest is written as land, since the ticks hold what stands on it.
