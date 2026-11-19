"""BP_* fakes over the World's blueprint catalogue."""

from __future__ import annotations

from typing import Any, Callable, Dict

from modtest.fakes.context import Context


def fakes(ctx: Context) -> Dict[str, Callable]:
    catalogue = ctx.world.blueprints

    def BP_GetName(bp: Any) -> str:
        return ctx.blueprint("BP_GetName", bp).name

    def getter(fn: str, kind: str) -> Callable:
        def get(name: Any) -> Any:
            # a name the catalogue doesn't know gets a synthetic blueprint, see BlueprintCatalogue
            return ctx.blueprint_handle(catalogue.get(kind, ctx.string(fn, name)))

        return get

    def Cardinal_ConvertTypeToSquadBlueprint(types: Any, p: Any, as_table: Any = None) -> Any:
        """The first of unit_<type>_<1..4>_<race suffix> the catalogue knows, or nil. A library
        function that searches unit types (BP_GetSquadBlueprintsWithType) the World doesn't have,
        so the fake goes by name instead."""
        fn = "Cardinal_ConvertTypeToSquadBlueprint"
        player = ctx.player(fn, p, 2)
        names = list(types.values()) if ctx.env.globals.type(types) == "table" else [types]
        unit = ctx.string(fn, names[0])
        for age in range(1, 5):
            name = f"unit_{unit}_{age}_{_race_suffix(player.race)}"
            if ('squad', name) in catalogue.by_name:
                return ctx.blueprint_handle(catalogue.get('squad', name))
        return None

    return {
        'Cardinal_ConvertTypeToSquadBlueprint': Cardinal_ConvertTypeToSquadBlueprint,
        'BP_GetName': BP_GetName,
        'BP_GetSquadBlueprint': getter("BP_GetSquadBlueprint", 'squad'),
        'BP_GetEntityBlueprint': getter("BP_GetEntityBlueprint", 'entity'),
        'BP_GetUpgradeBlueprint': getter("BP_GetUpgradeBlueprint", 'upgrade'),
        'BP_GetAbilityBlueprint': getter("BP_GetAbilityBlueprint", 'ability'),
    }


# Blueprint suffixes that aren't the race name's first three letters
_SUFFIX_EXCEPTIONS = {"japanese": "jpn"}


def _race_suffix(race: str) -> str:
    """english -> eng, french_ha_01 -> fre_ha_01: a variant civ keeps its _ha_ tail."""
    base, sep, variant = race.partition("_ha_")
    return _SUFFIX_EXCEPTIONS.get(base, base[:3]) + (sep + variant if sep else "")
