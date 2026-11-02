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

    return {
        'BP_GetName': BP_GetName,
        'BP_GetSquadBlueprint': getter("BP_GetSquadBlueprint", 'squad'),
        'BP_GetEntityBlueprint': getter("BP_GetEntityBlueprint", 'entity'),
        'BP_GetUpgradeBlueprint': getter("BP_GetUpgradeBlueprint", 'upgrade'),
        'BP_GetAbilityBlueprint': getter("BP_GetAbilityBlueprint", 'ability'),
    }
