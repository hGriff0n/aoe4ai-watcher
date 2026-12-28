"""`Terrain`: the map's ground and heights, from the recorder's `terrain.json`."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, replace
from enum import StrEnum
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class Ground(StrEnum):
    """What a cell of the map is. Trees and buildings stand on `LAND`; the ticks have them."""
    LAND = "."
    IMPASSABLE = "#"  # a cliff or the map's edge
    SHALLOW_WATER = "~"  # units can cross it
    DEEP_WATER = "="
    UNKNOWN = "?"  # not explored


@dataclass(frozen=True)
class Terrain:
    """Square cells of `cell` world units, centred on 0,0. `ground` (a `Ground` per letter) and
    `height` hold a row per z, lowest first, and in it a cell per x, lowest first. An unexplored
    cell is `Ground.UNKNOWN`, its height None. `explored_cell` is the side of a cell in the ticks'
    `explored` rows."""
    cell: float
    explored_cell: float
    ground: List[str]
    height: List[List[Optional[int]]]

    def at(self, x: float, z: float) -> Optional[Tuple[Ground, Optional[int]]]:
        """The ground and height at a position, or None off the map."""
        col = math.floor(x / self.cell + len(self.ground[0]) / 2)
        row = math.floor(z / self.cell + len(self.ground) / 2)
        if not (0 <= row < len(self.ground) and 0 <= col < len(self.ground[0])):
            return None
        return Ground(self.ground[row][col]), self.height[row][col]

    def only(self, explored: Dict[int, int]) -> Terrain:
        """This terrain with every cell unknown but the explored ones, given as `add_explored` keeps them."""
        rows, cols = len(self.ground), len(self.ground[0])

        def to_explored(cells: int) -> List[int]:
            """Each cell's explored row or column: both grids are centred on 0,0."""
            coarse = math.ceil(cells * self.cell / self.explored_cell)
            return [math.floor((i + 0.5 - cells / 2) * self.cell / self.explored_cell + coarse / 2) for i in range(cells)]

        columns = to_explored(cols)
        known = [[explored.get(row, 0) >> col & 1 for col in columns] for row in to_explored(rows)]
        return replace(self,
                       ground=["".join(g if k else Ground.UNKNOWN for g, k in zip(*row)) for row in zip(self.ground, known)],
                       height=[[h if k else None for h, k in zip(*row)] for row in zip(self.height, known)])


def add_explored(explored: Dict[int, int], rows: Dict[str, str]) -> None:
    """Adds a tick's `explored` rows to `explored`: row -> its explored columns as bits. Ground is
    never unexplored, so a tick that arrives late takes nothing back."""
    for row, cells in rows.items():
        explored[int(row)] = explored.get(int(row), 0) | int(cells[::-1], 2)


def load_terrain(path: Path) -> Optional[Terrain]:
    """The terrain in a `terrain.json`, or None while it's missing, partly written or the recorder's
    `{}` placeholder."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return Terrain(data['cell'], data['explored_cell'], data['ground'], data['height']) if data else None
