"""`CommandScriptWriter`: the `CommandSender` over the mod's command scripts.

Each batch becomes one SCAR script, `cmd_<seq>_<seat>.scar` in the game folder, which the mod
(`gamemod/aoe4ai2/assets/scar/commands.scar`) runs on its next tick with `P` set to the seat's player.
Each command translates to fixed SCAR through `_TRANSLATORS`, the same calls a mod would hardcode.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from aoe4ai.gameshim.commands import Aoe4Command, CommandSender, Move
from aoe4ai.observability.writers.trace import TraceWriter

_EXECUTED = re.compile(r"cmd_(\d+)_(\d+)")

# The script's start, after its handle lists. A squad or entity id that is gone, most often a unit
# killed since the last tick, skips each command that uses it, reported as "skipped".
_PRELUDE = """
local function sgroup(ids)
	local sg = SGroup_CreateIfNotFound("aoe4ai_cmd")
	SGroup_Clear(sg)
	for _, id in ipairs(ids) do SGroup_Add(sg, squads[id]) end
	return sg
end

local function run(desc, squad_ids, entity_ids, f)
	for _, id in ipairs(squad_ids) do
		if not squads[id] then
			errors[#errors + 1] = "skipped " .. desc .. ": no squad " .. id
			return
		end
	end
	for _, id in ipairs(entity_ids) do
		if not entities[id] then
			errors[#errors + 1] = "skipped " .. desc .. ": no entity " .. id
			return
		end
	end
	local ok, err = pcall(f)
	if not ok then errors[#errors + 1] = desc .. ": " .. tostring(err) end
end
"""


###
# Translation
###

@dataclass
class _Lua:
    """One command as SCAR: the call, and the ids it needs handles for."""
    call: str
    squads: List[int] = field(default_factory=list)
    entities: List[int] = field(default_factory=list)


def _ids(ids: List[int]) -> str:
    return "{" + ", ".join(str(int(i)) for i in ids) + "}"


def _num(v: float) -> str:
    return repr(float(v))


def _move(cmd: Move) -> _Lua:
    pos = f"World_Pos({_num(cmd.x)}, {_num(cmd.y)}, {_num(cmd.z)})"
    queued = str(cmd.queued).lower()
    # queued, then reverseMove, split, acceptableProximity: the command probe's values.
    # AoE4AI_NoteOrder tells the recorder, which can't read a script's order
    return _Lua(f"""local walkers, pos = sgroup({_ids(cmd.squads)}), {pos}
	LocalCommand_SquadMovePos(P, walkers, pos, {queued}, false, false, 0)
	AoE4AI_NoteOrder(walkers, "move", pos, {queued})""", squads=cmd.squads)


_TRANSLATORS: Dict[type, Callable[[Any], _Lua]] = {
    Move: _move,
}


def _script(name: str, commands: List[Aoe4Command]) -> Optional[str]:
    """The batch's script, or None when no command in it translates. A command with no translator
    is logged and left out."""
    parts = []
    for i, cmd in enumerate(commands, 1):
        translate = _TRANSLATORS.get(type(cmd))
        if translate is None:
            print(f"[CommandScriptWriter] Skipped command without a translator file={name} type={type(cmd).__name__}")
            continue
        parts.append((f"#{i} {type(cmd).__name__}", translate(cmd)))
    if not parts:
        return None
    squads = sorted({i for _, lua in parts for i in lua.squads})
    entities = sorted({i for _, lua in parts for i in lua.entities})
    lines = [
        f"-- {name}, written by the harness's CommandScriptWriter",
        "local errors = {}",
        "local squads, entities = {}, {}",
        f"for _, id in ipairs({_ids(squads)}) do",
        "\tif Squad_IsValid(id) then squads[id] = Squad_FromID(id) end",
        "end",
        f"for _, id in ipairs({_ids(entities)}) do",
        "\tif Entity_IsValid(id) then entities[id] = Entity_FromID(id) end",
        "end",
        _PRELUDE,
    ]
    for desc, lua in parts:
        lines.append(f'run("{desc}", {_ids(lua.squads)}, {_ids(lua.entities)}, function()')
        lines.append(f"\t{lua.call}")
        lines.append("end)")
    lines.append("return errors")
    return "\n".join(lines) + "\n"


###
# Writer
###

class CommandScriptWriter(CommandSender):
    """Writes each batch as the seat's next script. `seq` counts from 0 and goes up only after a
    script is written, so the mod, which looks only for the next seq, never waits on a gap."""

    def __init__(self, game_dir: Path, seat: str, trace: Optional[TraceWriter] = None,
                 tick: Callable[[], Optional[int]] = lambda: None, disable_command_send: bool = False):
        super().__init__(trace, tick, disable_command_send)
        self._game_dir = game_dir
        self._seat = seat
        self._seq = 0
        self._confirmed = 0  # seqs below this have run

    def _name(self, seq: int) -> str:
        return f"cmd_{seq}_{self._seat}"

    def _send(self, commands: List[Aoe4Command]) -> Optional[str]:
        name = self._name(self._seq)
        script = _script(name, commands)
        if script is None:
            return None
        path = self._game_dir / f"{name}.scar"
        tmp = path.with_suffix(".tmp")
        try:
            tmp.write_text(script, encoding="utf-8")
            # The mod reads the next script every tick; a rename lands it whole
            os.replace(tmp, path)
        except OSError as exc:
            print(f"[CommandScriptWriter] Write failed file={name} error={exc}")
            return None
        self._seq += 1
        return name

    def confirm(self, executed: List[str]) -> None:
        """Takes a tick's `executed_script` and deletes this seat's scripts up to the highest
        seq in it. The mod runs scripts in seq order, so every lower one has run too. The mod
        deletes each script it runs; this catches one it left behind."""
        seqs = [int(m[1]) for m in map(_EXECUTED.fullmatch, executed) if m and m[2] == self._seat]
        if not seqs:
            return
        for seq in range(self._confirmed, max(seqs) + 1):
            try:
                (self._game_dir / f"{self._name(seq)}.scar").unlink(missing_ok=True)
            except OSError as exc:
                print(f"[CommandScriptWriter] Delete failed file={self._name(seq)} error={exc}")
        self._confirmed = max(self._confirmed, max(seqs) + 1)
