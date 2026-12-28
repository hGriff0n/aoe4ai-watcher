"""`Terrain`: the map's ground and heights, from the recorder's `terrain.json`."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import List, Optional, Tuple


class Ground(StrEnum):
    """What a cell of the map is. Trees and buildings stand on `LAND`; the ticks have them."""
    LAND = "."
    IMPASSABLE = "#"  # a cliff or the map's edge
    SHALLOW_WATER = "~"  # units can cross it
    DEEP_WATER = "="


@dataclass(frozen=True)
class Terrain:
    """Square cells of `cell` world units, centred on 0,0. `ground` (a `Ground` per letter) and
    `height` hold a row per z, lowest first, and in it a cell per x, lowest first."""
    cell: float
    ground: List[str]
    height: List[List[int]]

    def at(self, x: float, z: float) -> Optional[Tuple[Ground, int]]:
        """The ground and height at a position, or None off the map."""
        col = math.floor(x / self.cell + len(self.ground[0]) / 2)
        row = math.floor(z / self.cell + len(self.ground) / 2)
        if not (0 <= row < len(self.ground) and 0 <= col < len(self.ground[0])):
            return None
        return Ground(self.ground[row][col]), self.height[row][col]


def load_terrain(path: Path) -> Optional[Terrain]:
    """The terrain in a `terrain.json`, or None while it's missing, partly written or the recorder's
    `{}` placeholder."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return Terrain(data['cell'], data['ground'], data['height']) if data else None
