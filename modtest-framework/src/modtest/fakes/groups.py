"""SGroup_* and EGroup_* fakes. Both families share one implementation over `Group`."""

from __future__ import annotations

from typing import Any, Callable, Dict, List

from modtest.fakes.context import Context, ScarError
from modtest.world import Group


def fakes(ctx: Context) -> Dict[str, Callable]:
    out: Dict[str, Callable] = {}
    out.update(_family(ctx, "SGroup", 'sgroup', 'squad'))
    out.update(_family(ctx, "EGroup", 'egroup', 'entity'))
    return out


def _family(ctx: Context, prefix: str, kind: str, member_kind: str) -> Dict[str, Callable]:
    world = ctx.world
    # the member handle converters for this family
    member_record = ctx.squad if member_kind == 'squad' else ctx.entity
    member_handle = ctx.h.squad if member_kind == 'squad' else ctx.h.entity

    def group(fn: str, g: Any) -> Group:
        return ctx.group(f"{prefix}_{fn}", g, kind)

    def spawned(grp: Group) -> List[int]:
        records = world.squads if member_kind == 'squad' else world.entities
        return [m for m in grp.members if records[m].spawned]

    def at(fn: str, members: List[int], index: Any) -> Any:
        i = ctx.integer(f"{prefix}_{fn}", index, 2)
        if not 1 <= i <= len(members):
            raise ScarError(f"{prefix}_{fn}: index {i} out of range 1..{len(members)}")
        return member_handle(members[i - 1])

    def Create(name: Any) -> Any:
        name = ctx.string(f"{prefix}_Create", name)
        grp = world.group_named(kind, name) or world.add_group(kind, name)
        return ctx.group_handle(grp)

    def CreateIfNotFound(name: Any) -> Any:
        return Create(name)

    def FromName(name: Any) -> Any:
        grp = world.group_named(kind, ctx.string(f"{prefix}_FromName", name))
        if grp is None:
            raise ScarError(f"{prefix}_FromName: no {kind} named {name!r}")
        return ctx.group_handle(grp)

    def Exists(name: Any) -> bool:
        return world.group_named(kind, ctx.string(f"{prefix}_Exists", name)) is not None

    def Destroy(g: Any) -> None:
        del world.groups[group("Destroy", g).id]

    def GetName(g: Any) -> str:
        return group("GetName", g).name

    def Count(g: Any) -> int:
        return len(group("Count", g).members)

    def CountSpawned(g: Any) -> int:
        return len(spawned(group("CountSpawned", g)))

    def CountDeSpawned(g: Any) -> int:
        grp = group("CountDeSpawned", g)
        return len(grp.members) - len(spawned(grp))

    def Add(g: Any, member: Any) -> None:
        grp = group("Add", g)
        record = member_record(f"{prefix}_Add", member, 2)
        if record.id not in grp.members:
            grp.members.append(record.id)

    def Remove(g: Any, member: Any) -> None:
        grp = group("Remove", g)
        record = member_record(f"{prefix}_Remove", member, 2)
        if record.id in grp.members:
            grp.members.remove(record.id)

    def Clear(g: Any) -> None:
        group("Clear", g).members.clear()

    def Contains(g: Any, member: Any) -> bool:
        return member_record(f"{prefix}_Contains", member, 2).id in group("Contains", g).members

    def ForEach(g: Any, fn: Any) -> bool:
        grp = group("ForEach", g)
        for i, member in enumerate(list(grp.members), start=1):
            if fn(ctx.group_handle(grp), i, member_handle(member)):
                return True
        return False

    named = {
        'Create': Create, 'CreateIfNotFound': CreateIfNotFound, 'FromName': FromName, 'Exists': Exists,
        'Destroy': Destroy, 'GetName': GetName, 'Count': Count, 'CountSpawned': CountSpawned,
        'CountDeSpawned': CountDeSpawned, 'Add': Add, 'Remove': Remove, 'Clear': Clear,
        'ForEach': ForEach,
        # the member-specific names: SGroup_ContainsSquad, EGroup_ContainsEntity
        f"Contains{member_kind.capitalize()}": Contains,
    }
    if member_kind == 'squad':
        named['GetSquadAt'] = lambda g, i: at("GetSquadAt", group("GetSquadAt", g).members, i)
        named['GetSpawnedSquadAt'] = lambda g, i: at("GetSpawnedSquadAt", spawned(group("GetSpawnedSquadAt", g)), i)
    else:
        named['Filter'] = lambda g, bps, ft, split=None: _filter(ctx, "EGroup_Filter", group("Filter", g), bps, ft, split,
                                                                   lambda e: _matches(ctx, e.bp, bps))
        # library function: official keeps an entity whose Entity_GetBuildingProgress is 1 on FILTER_REMOVE
        named['FilterUnderConstruction'] = lambda g, ft: _filter(ctx, "EGroup_FilterUnderConstruction",
                                                                 group("FilterUnderConstruction", g), None, ft, None,
                                                                 lambda e: not e.complete)
        named['GetEntityAt'] = lambda g, i: at("GetEntityAt", group("GetEntityAt", g).members, i)
        named['GetSpawnedEntityAt'] = lambda g, i: at("GetSpawnedEntityAt", spawned(group("GetSpawnedEntityAt", g)), i)
    return {f"{prefix}_{name}": fn for name, fn in named.items()}


def _names(ctx: Context, value: Any) -> List[str]:
    """Blueprint names or type strings from a blueprint, a string, or a Lua table of either."""
    if ctx.env.globals.type(value) == "table" and ctx.h.kind(value) is None:
        return [n for v in value.values() for n in _names(ctx, v)]
    if isinstance(value, str):
        return [value]
    return [ctx.blueprint("EGroup_Filter", value, 2).name]


def _matches(ctx: Context, bp: str, value: Any) -> bool:
    """A blueprint matches by name; a type string matches a run of whole `_` words in the name,
    so "town_center" matches building_town_center_eng (the World has no unit types)."""
    words = f"_{bp}_"
    return any(name == bp or f"_{name}_" in words for name in _names(ctx, value))


def _filter(ctx: Context, fn: str, grp: Group, _value: Any, filter_type: Any, split: Any, hit: Callable) -> None:
    """FILTER_KEEP keeps the members `hit` accepts, FILTER_REMOVE removes them; removed members
    go to `split` when given."""
    keep = getattr(filter_type, 'name', None)
    if keep not in ("FILTER_KEEP", "FILTER_REMOVE"):
        raise ScarError(f"{fn}: argument 3 expected FILTER_KEEP or FILTER_REMOVE")
    stays = [m for m in grp.members if hit(ctx.world.entities[m]) == (keep == "FILTER_KEEP")]
    if split is not None:
        out = ctx.group(fn, split, 'egroup', 4)
        out.members += [m for m in grp.members if m not in stays and m not in out.members]
    grp.members = stays
