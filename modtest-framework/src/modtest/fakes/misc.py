"""Misc_*, text datastore, scartype and fatal fakes."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context, ScarError


def fakes(ctx: Context) -> Dict[str, Callable]:
    capture = ctx.capture

    def Misc_WriteFile(path: Any, text: Any) -> int:
        # Only scratch: lands; any other path returns 0 and raises nothing (mod_comms.md).
        key = capture.scratch_key(ctx.string("Misc_WriteFile", path))
        if key is None:
            return 0
        text = ctx.string("Misc_WriteFile", text, 2)
        capture.scratch[key] = text
        return len(text.encode("utf-8"))

    def Misc_ReadFile(path: Any) -> str:
        key = capture.scratch_key(ctx.string("Misc_ReadFile", path))
        if key is None:
            return ""
        return capture.scratch.get(key, "")

    def Misc_RemoveFile(path: Any) -> bool:
        # The .api: true when the file was deleted or wasn't there. Assumed false off scratch:,
        # where Misc_WriteFile can't write.
        key = capture.scratch_key(ctx.string("Misc_RemoveFile", path))
        if key is None:
            return False
        capture.scratch.pop(key, None)
        return True

    def Misc_GetSimRate() -> float:
        return capture.sim_rate

    def Misc_SetSimRate(rate: Any) -> None:
        # Only recorded: the Runner still steps at a rate of 0, where the game stops its rules
        capture.sim_rate = ctx.number("Misc_SetSimRate", rate)

    def Game_LoadTextDataStore(id: Any, path: Any) -> None:
        # The game re-reads the file on every load (mod_comms.md), so the fakes read
        # Capture.datastores straight from Game_RetrieveTableData.
        ctx.string("Game_LoadTextDataStore", id)

    def Game_RetrieveTableData(id: Any, *_args: Any) -> Any:
        data = capture.datastores.get(ctx.string("Game_RetrieveTableData", id))
        # ponytail: flat tables only; nest through table_from when a mod stores nested ones
        return None if data is None else ctx.env.lua.table_from(data)

    def scartype(value: Any) -> Any:
        return ctx.enum("ST_" + ctx.scartype_name(value))

    def scartype_tostring(value: Any) -> str:
        return ctx.scartype_name(value)

    def fatal(message: Any = None) -> None:
        raise ScarError(f"fatal: {message}")

    return {'Misc_WriteFile': Misc_WriteFile, 'Misc_ReadFile': Misc_ReadFile, 'Misc_RemoveFile': Misc_RemoveFile,
            'Misc_GetSimRate': Misc_GetSimRate, 'Misc_SetSimRate': Misc_SetSimRate,
            'Game_LoadTextDataStore': Game_LoadTextDataStore, 'Game_RetrieveTableData': Game_RetrieveTableData,
            'scartype': scartype, 'scartype_tostring': scartype_tostring, 'fatal': fatal}
