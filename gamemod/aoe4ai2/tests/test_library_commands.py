"""The library's commands in the recorder mod: what each one's script sends, and what it refuses."""

import json
from pathlib import Path
from typing import Any, Iterator, List, Optional

import pytest

from aoe4ai.gameshim.command_scripts import CommandScriptWriter, _script
from aoe4ai.gameshim.commands import (
    AgeUp, Aoe4Command, Attack, AttackMove, Build, Cancel, Delete, DropOff, Garrison, Gather, HoldPosition,
    Move, Patrol, PlayerAbility, Rally, Repair, Research, ReturnToWork, SetUnitOrders, Stop, Surrender, Train, Ungarrison,
    UseAbility,
)
from modtest import Runner, World
from modtest.sim.simulator import Simulator
from modtest.world import QueueItem

MOD_ROOT = Path(__file__).resolve().parents[1] / "assets" / "scar"
GAME = "aoe4ai/game_0001/"
VILLAGER, VILLAGER_2, SCOUT, MONK, RAM, SHEEP, ENEMY = 50001, 50002, 50003, 50004, 50005, 50006, 50007
TOWN_CENTER, FARM, TREE, RELIC, HOLY_SITE, ENEMY_HOUSE, POST = range(1000005001, 1000005008)
GONE = 50099


@pytest.fixture
def world() -> World:
    world = World(width=300, length=400)
    world.add_player(id=1, name="Me", race="english", team=1, local=True, start=(10, 0, 10))
    world.add_player(id=2, name="Bot", race="french", team=2)
    for id, owner, bp in [
        (VILLAGER, 1, "unit_villager_1_eng"), (VILLAGER_2, 1, "unit_villager_1_eng"), (SCOUT, 1, "unit_scout_1_eng"),
        (MONK, 1, "unit_monk_3_eng"), (RAM, 1, "unit_ram_3_eng"), (SHEEP, 1, "gaia_herdable_sheep"),
        (ENEMY, 2, "unit_spearman_1_fre"),
    ]:
        world.add_squad(id=id, owner=owner, bp=bp, pos=(12, 0, 12), health=50)
    for id, owner, bp in [
        (TOWN_CENTER, 1, "building_town_center_eng"), (FARM, 1, "building_resource_farm_eng"),
        (TREE, None, "tree_oak"), (RELIC, None, "relic"), (HOLY_SITE, None, "holy_site"),
        (ENEMY_HOUSE, 2, "building_house_fre"), (POST, None, "building_trade_post_east"),
    ]:
        world.add_entity(id=id, owner=owner, bp=bp, pos=(30, 0, 40), health=100)
    world.players[1].resources.update(food=1000, wood=1000, gold=1000, stone=0)
    return world


@pytest.fixture
def runner(world: World) -> Iterator[Runner]:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    yield runner


@pytest.fixture
def boar(world: World) -> int:
    """A wild animal, by the ID the ticks give it: its entity's."""
    return world.add_squad(id=50010, owner=None, bp="gaia_huntable_boar", pos=(20, 0, 20), health=100).entities[0]


def send(runner: Runner, tmp_path: Path, *commands: Aoe4Command, tick: int = 1) -> List[str]:
    """Runs the batch's script on `tick`, the first or a later one, and returns the errors it reports."""
    runner.step(tick - 1)
    with CommandScriptWriter(tmp_path, "1").new_batch() as batch:
        for command in commands:
            batch.add(command)
    runner.scratch[f"{GAME}cmd_0_1.scar"] = (tmp_path / "cmd_0_1.scar").read_text(encoding="utf-8")
    runner.step()
    assert json.loads(runner.scratch[f"{GAME}tick_{tick:03}.json"])['executed_script'] == ["cmd_0_1"]
    return json.loads(runner.scratch.get(f"{GAME}errors_{tick:06}.json", "[]"))


def sent(runner: Runner) -> List[tuple]:
    """The calls sent, without the LocalCommand_ prefix and the player, groups as their members."""
    def readable(call: Any, arg: Any) -> Any:
        if isinstance(arg, tuple) and arg[0] in ("sgroup", "egroup"):
            return list(call.members[arg[1]])
        return arg[1] if isinstance(arg, tuple) and arg[0] == "blueprint" else arg

    assert all(c.args[0] == ('player', 1) for c in runner.commands)
    return [(c.name.removeprefix("LocalCommand_"), *(readable(c, arg) for arg in c.args[1:])) for c in runner.commands]


def members(runner: Runner, group: Any) -> List[int]:
    """The unit IDs in a group handed to a stand-in for one of the game's calls."""
    game = runner.env.lua.globals()
    count = game.SGroup_CountSpawned(group)
    return [game.Squad_GetID(game.SGroup_GetSpawnedSquadAt(group, i + 1)) for i in range(count)]


V, POS = [VILLAGER], (40.0, 0.0, 50.0)
SPEARMAN, UPGRADE = "unit_spearman_2_eng", "upgrade_unit_spearman_2"  # 60 food, 20 wood; 15 food, 35 gold


@pytest.mark.parametrize('command, call', [
    (Move(V, 40, 50), ("SquadMovePos", V, POS, False, False, False, 0)),
    (Move(V, target=(40, 50), queued=True), ("SquadMovePos", V, POS, True, False, False, 0)),
    (Move(V, target=RAM), ("SquadSquad", V, "SCMD_Move", [RAM], False)),
    (Move(V, target=HOLY_SITE), ("SquadMovePos", V, (30, 0, 40), False, False, False, 0)),
    (Attack(V, ENEMY, queued=True), ("SquadSquad", V, "SCMD_Attack", [ENEMY], True)),
    (Attack(V, ENEMY_HOUSE), ("SquadEntity", V, "SCMD_Attack", [ENEMY_HOUSE], False)),
    (Attack([RAM], (40, 50)), ("SquadPos", [RAM], "SCMD_Attack", POS, False)),
    (Attack([TOWN_CENTER], ENEMY), ("EntitySquad", [TOWN_CENTER], "CMD_AttackForced", [ENEMY])),
    (Attack([TOWN_CENTER], ENEMY_HOUSE), ("EntityEntity", [TOWN_CENTER], "CMD_AttackForced", [ENEMY_HOUSE])),
    (AttackMove(V, 40, 50, queued=True), ("SquadPos", V, "SCMD_AttackMove", POS, True)),
    (Patrol(V, 40, 50), ("SquadPos", V, "SCMD_AddPatrolPoint", POS, False)),
    (Stop(V), ("Squad", V, "SCMD_Stop", False)),
    (HoldPosition(V, queued=True), ("SquadExt", V, "SCMD_HoldPosition", 1, True)),
    (Gather([VILLAGER, VILLAGER_2], TREE, queued=True),
     ("SquadEntity", [VILLAGER, VILLAGER_2], "SCMD_Gather", [TREE], True)),
    (Gather(V, FARM), ("SquadEntity", V, "SCMD_Gather", [FARM], False)),
    (Gather(V, SHEEP), ("SquadSquad", V, "SCMD_Gather", [SHEEP], False)),
    (Gather([MONK], RELIC), ("SquadEntityAbility", [MONK], [RELIC], "pickup_relic", False, False)),
    (DropOff(V, TOWN_CENTER), ("SquadEntity", V, "SCMD_Gather", [TOWN_CENTER], False)),
    (DropOff(V, queued=True), ("SquadSquadAbility", V, V, "force_dropoff", False, True)),
    (DropOff([SCOUT], TOWN_CENTER),
     ("SquadEntityAbility", [SCOUT], [TOWN_CENTER], "scout_drop_off_herd_at_entity", False, False)),
    (Repair(V, TOWN_CENTER), ("SquadEntityAbility", V, [TOWN_CENTER], "villager_repair", False, False)),
    (Repair(V, RAM), ("SquadSquadAbility", V, [RAM], "villager_repair", False, False)),
    (Garrison(V, TOWN_CENTER, queued=True), ("SquadEntity", V, "SCMD_Load", [TOWN_CENTER], True)),
    (Garrison(V, RAM), ("SquadSquad", V, "SCMD_Load", [RAM], False)),
    (Garrison(V), ("SquadSquadAbility", V, V, "villager_town_bell", False, False)),
    (Delete(V), ("Squad", V, "SCMD_Destroy", False)),
    (Delete([TOWN_CENTER]), ("Entity", [TOWN_CENTER], "CMD_Destroy")),
    (Train(TOWN_CENTER, SPEARMAN), ("EntityBuildSquad", [TOWN_CENTER], SPEARMAN)),
    (Research(TOWN_CENTER, UPGRADE), ("EntityUpgrade", [TOWN_CENTER], UPGRADE, False, False)),
    (Rally(TOWN_CENTER, (40, 50)), ("EntityPos", [TOWN_CENTER], "CMD_RallyPoint", POS)),
    (Rally(TOWN_CENTER, TREE), ("EntityEntity", [TOWN_CENTER], "CMD_RallyPoint", [TREE])),
    (Rally(TOWN_CENTER, SHEEP), ("EntitySquad", [TOWN_CENTER], "CMD_RallyPoint", [SHEEP])),
    (UseAbility(V, "core_formation_line", queued=True), ("SquadAbility", V, "core_formation_line", False, True)),
    (UseAbility([TOWN_CENTER], "core_market_buy_wood"),
     ("EntityAbility", [TOWN_CENTER], "core_market_buy_wood", False, False)),
    (UseAbility([TOWN_CENTER], "core_market_buy_wood", queued=True),
     ("EntityAbility", [TOWN_CENTER], "core_market_buy_wood", False, False)),
    (UseAbility([SCOUT], "deploy_palings", (40, 50)),
     ("SquadPosAbility", [SCOUT], POS, "deploy_palings", False, False)),
    (UseAbility([MONK], "monk_conversion"),
     ("SquadSquadAbility", [MONK], [MONK], "monk_conversion", False, False)),
    (UseAbility([MONK], "monk_capture_holy_site", HOLY_SITE),
     ("SquadEntityAbility", [MONK], [HOLY_SITE], "monk_capture_holy_site", False, False)),
    (UseAbility(V, "villager_repair", RAM), ("SquadSquadAbility", V, [RAM], "villager_repair", False, False)),
    (UseAbility([MONK], "monk_statetree_drop_relic", (40, 50)),
     ("SquadPosAbility", [MONK], POS, "monk_statetree_drop_relic", False, False)),
    (UseAbility([TOWN_CENTER], "not_in_the_table", ENEMY),
     ("EntityTargetSquadAbility", [TOWN_CENTER], ('squad', ENEMY), "not_in_the_table", False, False)),
    (UseAbility([TOWN_CENTER], "not_in_the_table", TREE),
     ("EntityTargetEntityAbility", [TOWN_CENTER], ('entity', TREE), "not_in_the_table", False, False)),
    (UseAbility([TOWN_CENTER], "not_in_the_table", (40, 50)),
     ("EntityPosAbility", [TOWN_CENTER], POS, "not_in_the_table", False, False)),
    (PlayerAbility("upgrade_timariots_ott"), ("PlayerUpgrade", "upgrade_timariots_ott", False, False)),
], ids=str)
def test_a_command_sends_its_call(runner: Runner, tmp_path: Path, command: Aoe4Command, call: tuple) -> None:
    assert send(runner, tmp_path, command) == []
    assert sent(runner) == [call]


@pytest.mark.parametrize('command, error', [
    (Move([GONE, 50098], 40, 50), f"skipped #1 Move: no squad or entity {GONE}, 50098"),
    (Move([ENEMY], 40, 50), f"skipped #1 Move: not the player's: {ENEMY}"),
    (Attack([TREE], ENEMY), f"skipped #1 Attack: not the player's: {TREE}"),
    (Attack([ENEMY_HOUSE], ENEMY), f"skipped #1 Attack: not the player's: {ENEMY_HOUSE}"),
    (Attack(V, GONE), f"skipped #1 Attack: no squad or entity {GONE}"),
    (Stop([]), "#1 Stop: no ids given"),
    (Move([VILLAGER, TOWN_CENTER], 40, 50), f"#1 Move: {TOWN_CENTER} is not a unit"),
    (Attack([TOWN_CENTER, VILLAGER], (40, 50)), "#1 Attack: a building can't attack the ground"),
    (Attack([VILLAGER, TOWN_CENTER], ENEMY, queued=True),
     f"#1 Attack: building {TOWN_CENTER} can't take this order queued"),
    (Gather(V, TOWN_CENTER), f"#1 Gather: {TOWN_CENTER} is a building with nothing to gather"),
    (DropOff(V, FARM), f"#1 DropOff: {FARM} is not a building to drop off at"),
    (DropOff(V, RAM), f"#1 DropOff: {RAM} is not a building to drop off at"),
    (DropOff(V, (40, 50)), f"#1 DropOff: {VILLAGER} carries no relic to put on the ground"),
    (DropOff([VILLAGER, MONK], TOWN_CENTER), f"#1 DropOff: {MONK} has nothing to drop off"),
    (DropOff([VILLAGER, SCOUT]), f"#1 DropOff: {SCOUT} is not a villager"),
    (Repair([VILLAGER, SCOUT], RAM), f"#1 Repair: {SCOUT} is not a villager"),
    (Repair(V, TREE), f"#1 Repair: {TREE} is not a building or unit"),
    (Garrison([VILLAGER, SCOUT]), f"#1 Garrison: {SCOUT} is not a villager"),
    (Garrison(V, TREE), f"#1 Garrison: {TREE} is not a building or unit"),
    (Ungarrison([TOWN_CENTER]), f"#1 Ungarrison: no unit inside {TOWN_CENTER}"),
    (Ungarrison([RAM], 40, 50), f"#1 Ungarrison: no unit inside {RAM}"),
    (Ungarrison([TOWN_CENTER], 40, 50), f"#1 Ungarrison: building {TOWN_CENTER} takes no position: use Rally"),
    (ReturnToWork([TOWN_CENTER]), f"#1 ReturnToWork: no villager inside {TOWN_CENTER}"),
    (Build(V, target=ENEMY), f"#1 Build: {ENEMY} is not the player's"),
    (Train(GONE, SPEARMAN), f"skipped #1 Train: no squad or entity {GONE}"),
    (Train(VILLAGER, SPEARMAN), f"#1 Train: {VILLAGER} is not a building"),
    (Research(TREE, UPGRADE), f"skipped #1 Research: not the player's: {TREE}"),
    (Rally(ENEMY_HOUSE, (40, 50)), f"skipped #1 Rally: not the player's: {ENEMY_HOUSE}"),
    (Rally(TOWN_CENTER, GONE), f"skipped #1 Rally: no squad or entity {GONE}"),
    (Cancel(TOWN_CENTER, 0), f"#1 Cancel: building {TOWN_CENTER} has 0 in its queue, none at 0"),
    (Cancel(ENEMY_HOUSE, 0), f"skipped #1 Cancel: not the player's: {ENEMY_HOUSE}"),
    (SetUnitOrders(ENEMY_HOUSE, []), f"skipped #1 SetUnitOrders: not the player's: {ENEMY_HOUSE}"),
    (SetUnitOrders(TOWN_CENTER, [Gather([], TOWN_CENTER)]),
     f"#1 SetUnitOrders: {TOWN_CENTER} is a building with nothing to gather"),
    (SetUnitOrders(TOWN_CENTER, [Garrison([], TREE)]), f"#1 SetUnitOrders: {TREE} is not a building or unit"),
    (UseAbility([TREE], "core_formation_line"), f"skipped #1 UseAbility: not the player's: {TREE}"),
    (UseAbility([MONK, TOWN_CENTER], "monk_conversion"), f"#1 UseAbility: {TOWN_CENTER} is not a unit"),
    (UseAbility([MONK], "pickup_relic", ENEMY), "#1 UseAbility: pickup_relic can't be used on this kind of target"),
    (Delete([VILLAGER, TOWN_CENTER], queued=True), f"#1 Delete: building {TOWN_CENTER} can't take this order queued"),
], ids=str)
def test_a_refused_command_sends_nothing(runner: Runner, tmp_path: Path, command: Aoe4Command, error: str) -> None:
    assert send(runner, tmp_path, command, Stop([RAM], queued=True)) == [f"cmd_0_1: {error}"]
    assert sent(runner) == [("Squad", [RAM], "SCMD_Stop", True)]  # the batch's next command still goes out


LEFT = [f"no squad or entity {GONE}", f"not the player's: {ENEMY}, {ENEMY_HOUSE}, {TREE}"]


@pytest.mark.parametrize('command, call', [
    (lambda ids: Move(ids, 40, 50), ("SquadMovePos", V, POS, False, False, False, 0)),
    (lambda ids: Attack(ids, ENEMY), ("SquadSquad", V, "SCMD_Attack", [ENEMY], False)),
    (lambda ids: AttackMove(ids, 40, 50), ("SquadPos", V, "SCMD_AttackMove", POS, False)),
    (lambda ids: Patrol(ids, 40, 50), ("SquadPos", V, "SCMD_AddPatrolPoint", POS, False)),
    (lambda ids: Stop(ids), ("Squad", V, "SCMD_Stop", False)),
    (lambda ids: HoldPosition(ids), ("SquadExt", V, "SCMD_HoldPosition", 1, False)),
    (lambda ids: Gather(ids, TREE), ("SquadEntity", V, "SCMD_Gather", [TREE], False)),
    (lambda ids: DropOff(ids), ("SquadSquadAbility", V, V, "force_dropoff", False, False)),
    (lambda ids: DropOff(ids, TOWN_CENTER), ("SquadEntity", V, "SCMD_Gather", [TOWN_CENTER], False)),
    (lambda ids: Repair(ids, RAM), ("SquadSquadAbility", V, [RAM], "villager_repair", False, False)),
    (lambda ids: Garrison(ids, RAM), ("SquadSquad", V, "SCMD_Load", [RAM], False)),
    (lambda ids: Garrison(ids), ("SquadSquadAbility", V, V, "villager_town_bell", False, False)),
    (lambda ids: Delete(ids), ("Squad", V, "SCMD_Destroy", False)),
    (lambda ids: UseAbility(ids, "core_formation_line"), ("SquadAbility", V, "core_formation_line", False, False)),
    (lambda ids: UseAbility(ids, "villager_repair", RAM),
     ("SquadSquadAbility", V, [RAM], "villager_repair", False, False)),
])
def test_the_gone_and_the_foreign_are_left_out_of_a_group(runner: Runner, tmp_path: Path, command: Any,
                                                          call: tuple) -> None:
    order = command([GONE, ENEMY, VILLAGER, ENEMY_HOUSE, TREE])
    assert send(runner, tmp_path, order) == [f"cmd_0_1: #1 {type(order).__name__}: {why}" for why in LEFT]
    assert sent(runner) == [call]


def test_a_mixed_list_goes_out_as_one_order_for_units_and_one_for_buildings(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, Attack([TOWN_CENTER, VILLAGER, SCOUT], ENEMY)) == []
    assert sent(runner) == [("SquadSquad", [VILLAGER, SCOUT], "SCMD_Attack", [ENEMY], False),
                            ("EntitySquad", [TOWN_CENTER], "CMD_AttackForced", [ENEMY])]


@pytest.mark.parametrize('command, scmd', [
    (lambda id: Attack(V, id), "SCMD_Attack"), (lambda id: Gather(V, id), "SCMD_Gather"),
])
def test_a_wild_animal_is_aimed_at_by_its_squad(runner: Runner, tmp_path: Path, boar: int, command: Any,
                                                scmd: str) -> None:
    assert send(runner, tmp_path, command(boar)) == []
    assert sent(runner) == [("SquadSquad", V, scmd, [50010], False)]


def test_each_unit_drops_off_what_it_has(runner: Runner, tmp_path: Path) -> None:
    runner.sim.set_entity_state_model(runner.world.squads[MONK].entities[0], "is_carrying_entity", 1)
    assert send(runner, tmp_path, DropOff([VILLAGER, SCOUT, MONK, VILLAGER_2], TOWN_CENTER)) == []
    # the actors' group is filled again for each call, so only the calls and the last one's units show
    assert [(c[0], c[-3] if "Ability" in c[0] else c[2]) for c in sent(runner)] == [
        ("SquadEntityAbility", "monk_statetree_deposit_relic"),
        ("SquadEntityAbility", "scout_drop_off_herd_at_entity"),
        ("SquadEntity", "SCMD_Gather"),
    ]
    assert sent(runner)[-1][1] == [VILLAGER, VILLAGER_2]


def test_a_relic_is_put_on_the_ground(runner: Runner, tmp_path: Path) -> None:
    runner.sim.set_entity_state_model(runner.world.squads[MONK].entities[0], "is_carrying_entity", 1)
    assert send(runner, tmp_path, DropOff([MONK], (40, 50))) == []
    assert sent(runner) == [("SquadPosAbility", [MONK], POS, "monk_statetree_drop_relic", False, False)]


@pytest.mark.parametrize('command, order', [
    (Move(V, target=RAM, queued=True), {'type': "move", 'target': str(RAM)}),
    (Move(V, target=HOLY_SITE, queued=True), {'type': "move", 'position': {'x': 30, 'z': 40}}),
    (Attack(V, ENEMY, queued=True), {'type': "attack", 'target': str(ENEMY)}),
    (Gather(V, TREE, queued=True), {'type': "gather", 'target': str(TREE)}),
    (DropOff(V, TOWN_CENTER, queued=True), {'type': "drop_off", 'target': str(TOWN_CENTER)}),
    (Repair(V, TOWN_CENTER, queued=True), {'type': "ability", 'target': str(TOWN_CENTER)}),
    (Garrison(V, TOWN_CENTER, queued=True), {'type': "garrison", 'target': str(TOWN_CENTER)}),
], ids=str)
def test_a_queued_order_is_recorded(runner: Runner, tmp_path: Path, command: Aoe4Command, order: dict) -> None:
    assert send(runner, tmp_path, command) == []
    entity = json.loads(runner.scratch[f"{GAME}tick_001.json"])['entities'][str(VILLAGER)]
    assert entity['pending_orders'] == [order]


def put_inside(runner: Runner, holder: int, *units: int) -> None:
    kind = 'hold_squad' if holder in runner.world.squads else 'hold_entity'
    for unit in units:
        setattr(runner.world.squads[unit], kind, holder)


def let_out(runner: Runner, *units: int) -> None:
    for unit in units:
        runner.world.squads[unit].release()


def wont(script: str, command: str, *units: int) -> str:
    """The warning about an order queued behind going inside."""
    return (f"{script}: warning: {command}: done only by units that don't get in, as it is queued behind going inside: "
            f"{', '.join(map(str, units))}")


def skipped(start: str, *units: int) -> str:
    """The warning about a garrison between other orders. `start` ends before the "is" of one from an earlier batch."""
    return f"{start} probably skipped, as it is between other orders: {', '.join(map(str, units))}"


EARLIER = "cmd_{}_1: warning: #1 Move: the garrison before it is"


def test_a_garrison_between_other_orders_is_warned_about_once(runner: Runner, tmp_path: Path) -> None:
    walk, garrison = Move(BOTH, 40, 50, queued=True), Garrison(BOTH, TOWN_CENTER, queued=True)
    # VILLAGER_2 is idle, so the garrison is its first order
    assert send(runner, tmp_path, Move(V, 40, 50), garrison, walk, walk) == [
        wont("cmd_0_1", "#3 Move", VILLAGER_2), skipped("cmd_0_1: warning: #2 Garrison:", VILLAGER),
        wont("cmd_0_1", "#4 Move", VILLAGER_2)]
    assert len(sent(runner)) == 4


@pytest.mark.parametrize('ticks', [True, False])
def test_a_later_batch_that_puts_a_garrison_between_orders_warns_too(world: World, ticks: bool) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.datastores["aoe4ai_recorder"] = {'enable_tick_export': ticks}
    runner.start()
    runner.step()
    next_script(runner, 0, Move(V, 40, 50), Garrison(V, TOWN_CENTER, queued=True))
    runner.sim.set_targets(VILLAGER, {}, POS)
    runner.step(2)
    if ticks:
        assert pending(runner, 3) == [{'type': "garrison", 'target': str(TOWN_CENTER)}]
    for seq in 1, 2:
        next_script(runner, seq, Move(V, 60, 70, queued=True))
    assert errors(runner) == ([skipped(EARLIER.format(1), VILLAGER)] if ticks else [])
    assert len(sent(runner)) == 4
    runner.sim.set_targets(VILLAGER, {}, (60, 0, 70))  # the game skipped it
    runner.step(2)
    if ticks:
        assert pending(runner, 7) == [{'type': "move", 'position': {'x': 60, 'z': 70}}]


def test_orders_for_units_inside_are_warned_about_by_what_is_before_them(runner: Runner, tmp_path: Path) -> None:
    """What that is shows only once they are out, unless an order of the batch replaces it."""
    put_inside(runner, TOWN_CENTER, VILLAGER, SCOUT)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, (60, 70)), Move([SCOUT], 40, 50),
                Garrison([VILLAGER, SCOUT], RAM, queued=True), Move([VILLAGER, SCOUT], 40, 50, queued=True)) == [
        skipped("cmd_0_1: warning: #3 Garrison:", SCOUT)]
    let_out(runner, VILLAGER, SCOUT)
    assert len(calls_after(runner, 5)) == 6
    assert errors(runner)[1:] == [skipped("cmd_0_1: warning: #4 Move: the garrison before it is", VILLAGER)]


def test_an_order_queued_behind_a_garrison_is_held_with_a_warning(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER, queued=True), Move([*V, SCOUT], 40, 50, queued=True),
                Move(V, 40, 50), Move(V, 40, 50, queued=True)) == [wont("cmd_0_1", "#2 Move", VILLAGER)]
    assert sent(runner)[1:] == [moved([SCOUT], True), moved(V), moved(V, True)]


@pytest.mark.parametrize('by_hand', [False, True])
def test_so_is_one_from_a_later_batch_until_an_order_replaces_the_garrison(runner: Runner, tmp_path: Path,
                                                                           by_hand: bool) -> None:
    assert send(runner, tmp_path, Stop([SCOUT]) if by_hand else Garrison(V, TOWN_CENTER), tick=2) == []
    runner.sim.set_targets(VILLAGER, {}, (30, 0, 40))  # the town center's middle
    runner.step(8)
    next_script(runner, 1, Move(V, 40, 50, queued=True))
    next_script(runner, 2, Move(V, 40, 50), Move(V, 60, 70, queued=True))
    next_script(runner, 3, Move(V, 40, 50, queued=True))
    assert errors(runner) == [wont("cmd_1_1", "#1 Move", VILLAGER)]
    assert len(sent(runner)) == 4  # all but the first, which the second drops


@pytest.mark.parametrize('replaces, command', [
    (True, Stop(V)), (True, HoldPosition(V)), (True, DropOff(V)), (False, Stop(V, queued=True)),
    (False, UseAbility(V, "core_formation_line")), (False, Garrison(V, RAM)), (False, Garrison(V)),
], ids=str)
@pytest.mark.parametrize('walking', [False, True])
def test_an_order_that_isnt_recorded_replaces_the_garrison_too(runner: Runner, tmp_path: Path, replaces: bool,
                                                               command: Aoe4Command, walking: bool) -> None:
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER), tick=2) == []
    if walking:
        runner.sim.set_targets(VILLAGER, {}, (30, 0, 40))  # the town center's middle
        runner.step(2)
    next_script(runner, 1, command)
    before = len(errors(runner))  # a queued stop has a warning itself
    next_script(runner, 2, Move(V, 40, 50, queued=True))
    assert errors(runner)[before:] == ([] if replaces else [wont("cmd_2_1", "#1 Move", VILLAGER)])


def test_what_waits_behind_going_inside_is_no_longer_pending_once_inside(runner: Runner, tmp_path: Path) -> None:
    send(runner, tmp_path, Garrison(V, TOWN_CENTER), Move(V, 40, 50, queued=True), tick=2)
    put_inside(runner, TOWN_CENTER, VILLAGER)
    runner.step(8)
    assert [pending(runner, n) for n in range(2, 11) if pending(runner, n) is not None] == [
        [{'type': "garrison", 'target': str(TOWN_CENTER)}, {'type': "move", 'position': {'x': 40, 'z': 50}, 'may_drop': True}], []]


def pending(runner: Runner, tick: int, unit: int = VILLAGER) -> Any:
    state = json.loads(runner.scratch[f"{GAME}tick_{tick:03}.json"])
    return state.get('entities', {}).get(str(unit), {}).get('pending_orders')


def calls_after(runner: Runner, ticks: int) -> List[tuple]:
    before = len(runner.commands)
    for _ in range(ticks):
        runner.step()
    return sent(runner)[before:]


def test_those_let_out_do_the_rally_then_the_unit_orders(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER, SCOUT)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, TREE), SetUnitOrders(TOWN_CENTER, [Move([], 40, 50)]),
                Ungarrison([TOWN_CENTER]), tick=2) == []
    assert sent(runner)[1:] == [("EntityPos", [TOWN_CENTER], "CMD_UnloadSquads", (30, 0, 40))]
    assert calls_after(runner, 5) == []  # still inside, where it would be dropped
    let_out(runner, VILLAGER, SCOUT)
    assert calls_after(runner, 1) == []  # on the first tick outside they would be lost
    calls = calls_after(runner, 1)
    assert [c for c in calls if c[1] == V] == [("SquadEntity", V, "SCMD_Gather", [TREE], False), moved(V, True)]
    assert [c for c in calls if c[1] == [SCOUT]] == [
        ("SquadMovePos", [SCOUT], (30, 0, 40), False, False, False, 0), moved([SCOUT], True)]
    assert pending(runner, 9) == [{'type': "gather", 'target': str(TREE)},
                                        {'type': "move", 'position': {'x': 40, 'z': 50}}]
    assert calls_after(runner, 5) == []


@pytest.fixture
def carcass(world: World) -> int:
    return world.add_squad(id=50011, owner=None, bp="gaia_huntable_deer_corpse", pos=(20, 0, 20), health=0).entities[0]


@pytest.mark.parametrize('unit, target, call', [
    (VILLAGER, RAM, ("SquadSquad", "SCMD_Move", [RAM])),
    (VILLAGER, SHEEP, ("SquadSquad", "SCMD_Gather", [SHEEP])),
    (VILLAGER, FARM, ("SquadEntity", "SCMD_Gather", [FARM])),
    (VILLAGER, RELIC, ("SquadMovePos", (30, 0, 40))),
    (MONK, RELIC, ("SquadEntityAbility", [RELIC], "pickup_relic")),
    (MONK, HOLY_SITE, ("SquadMovePos", (30, 0, 40))),  # which captures it
    (SCOUT, ENEMY, ("SquadMovePos", (12, 0, 12))),  # as units made there do (game_0096)
    (VILLAGER, POST, ("SquadMovePos", (30, 0, 40))),
    (VILLAGER, ENEMY_HOUSE, ("SquadEntity", "SCMD_Attack", [ENEMY_HOUSE])),
    (SCOUT, "boar", ("SquadSquad", "SCMD_Attack", [50010])),
    (VILLAGER, "boar", ("SquadSquad", "SCMD_Gather", [50010])),
    (SCOUT, "carcass", ("SquadSquadAbility", [50011], "pickup_carcass")),
    (MONK, "carcass", ("SquadMovePos", (20, 0, 20))),
])
def test_those_let_out_do_what_a_unit_made_with_that_rally_does(boar: int, carcass: int, runner: Runner, tmp_path: Path,
                                                                unit: int, target: Any, call: tuple) -> None:
    target = {'boar': boar, 'carcass': carcass}.get(target, target)
    put_inside(runner, TOWN_CENTER, unit)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, target), Ungarrison([TOWN_CENTER]), tick=2) == []
    if target == ENEMY:
        runner.world.squads[ENEMY].pos = (60, 0, 70)  # the rally stays where it was placed
    let_out(runner, unit)
    calls = calls_after(runner, 5)
    assert calls, errors(runner)
    [(name, units, *args)] = calls
    assert (name, *args[:len(call) - 1]) == call and units == [unit]
    assert args[len(call) - 1:] in ([False], [False, False], [False, False, False, 0])


def test_new_units_get_every_kind_of_unit_order(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, MONK)
    assert send(runner, tmp_path, SetUnitOrders(TOWN_CENTER, [
        Attack([], ENEMY), Gather([], RELIC), Gather([], SHEEP), Garrison([], RAM)]), Ungarrison([TOWN_CENTER]), tick=2) == []
    assert json.loads(runner.scratch[f"{GAME}tick_002.json"])['entities'][str(TOWN_CENTER)]['unit_orders'] == [
        {'type': "attack", 'target': str(ENEMY)}, {'type': "ability", 'target': str(RELIC)},
        {'type': "gather", 'target': str(SHEEP)}, {'type': "garrison", 'target': str(RAM)}]
    let_out(runner, MONK)
    assert calls_after(runner, 2) == [
        attack([MONK]), ("SquadEntityAbility", [MONK], [RELIC], "pickup_relic", False, True),
        ("SquadSquad", [MONK], "SCMD_Gather", [SHEEP], True), ("SquadSquad", [MONK], "SCMD_Load", [RAM], True)]


def test_without_a_rally_they_come_out_beside_the_building(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Ungarrison([TOWN_CENTER])) == []
    assert sent(runner) == [("EntityPos", [TOWN_CENTER], "CMD_UnloadSquads", (30, 0, 40))]
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == []


@pytest.mark.parametrize('command, calls', [
    (Ungarrison([RAM]), [("SquadPos", [RAM], "SCMD_UnloadSquads", (12, 0, 12), False)]),
    (Ungarrison([RAM], 40, 50), [("SquadMovePos", [RAM], POS, False, False, False, 0),
                                 ("SquadPos", [RAM], "SCMD_UnloadSquads", POS, True)]),
], ids=str)
def test_a_ram_unloads_where_it_stands_or_at_the_position(runner: Runner, tmp_path: Path, command: Ungarrison,
                                                          calls: List[tuple]) -> None:
    put_inside(runner, RAM, SCOUT)
    assert send(runner, tmp_path, command) == []
    assert sent(runner) == calls


def test_only_the_villagers_inside_return_to_work(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER, VILLAGER_2, SCOUT)
    both = [VILLAGER, VILLAGER_2]
    assert send(runner, tmp_path, Rally(TOWN_CENTER, (40, 50)), ReturnToWork([TOWN_CENTER])) == []
    assert sent(runner)[1:] == [("SquadSquadAbility", both, both, "villager_return_to_work", False, False)]


def test_an_ability_at_a_position_leaves_the_pending_orders_once_it_fires(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, UseAbility([SCOUT], "deploy_palings", (40, 50)), Move([SCOUT], 60, 70, queued=True)) == []
    move = {'type': "move", 'position': {'x': 60, 'z': 70}}

    def pending(tick: int) -> Any:
        state = json.loads(runner.scratch[f"{GAME}tick_{tick:03}.json"])
        return state.get('entities', {}).get(str(SCOUT), {}).get('pending_orders')

    assert pending(1) == [{'type': "ability", 'position': {'x': 40, 'z': 50}}, move]
    runner.world.squads[SCOUT].attack_moving = True  # busy with nothing its orders name
    runner.fire_event("GE_AbilityExecuted", {
        'ability': ('blueprint', 'ability', "deploy_palings"),
        'executer': ('entity', runner.world.squads[SCOUT].entities[0]), 'target': {'x': 40, 'y': 0, 'z': 50}})
    runner.step(9)
    assert [move] in [pending(tick) for tick in range(2, 11)]


def know_no(runner: Runner, get: str) -> None:
    """Makes a blueprint getter raise, as the game's does for an unknown name; the fake makes one up."""
    def unknown(name: str) -> None:
        raise ValueError(name)

    runner.env.install(get, unknown)


@pytest.mark.parametrize('get, command, error', [
    ("BP_GetSquadBlueprint", Train(TOWN_CENTER, "spearman"), "#1 Train: no unit is named spearman"),
    ("BP_GetUpgradeBlueprint", Research(TOWN_CENTER, "x"), "#1 Research: no upgrade is named x"),
    ("BP_GetAbilityBlueprint", UseAbility(V, 'a"\\'), '#1 UseAbility: no ability is named a"\\'),
])
def test_an_unknown_name_is_refused(runner: Runner, tmp_path: Path, get: str, command: Aoe4Command,
                                    error: str) -> None:
    know_no(runner, get)
    assert send(runner, tmp_path, command) == [f"cmd_0_1: {error}"]
    assert sent(runner) == []


def test_a_player_ability_that_is_no_upgrade_goes_out_as_an_ability(runner: Runner, tmp_path: Path) -> None:
    know_no(runner, "BP_GetUpgradeBlueprint")
    assert send(runner, tmp_path, PlayerAbility("some_ability")) == []
    assert sent(runner) == [("PlayerAbility", ('player', 1), "some_ability", False)]


def test_a_building_without_a_queue_makes_nothing(runner: Runner, tmp_path: Path) -> None:
    runner.env.install("Entity_HasProductionQueue", lambda e: False)
    assert send(runner, tmp_path, Train(TOWN_CENTER, SPEARMAN)) == [
        f"cmd_0_1: #1 Train: building {TOWN_CENTER} makes nothing"]
    assert sent(runner) == []


@pytest.mark.parametrize('command, lacking', [
    (Train(TOWN_CENTER, SPEARMAN), "food, wood"), (Research(TOWN_CENTER, UPGRADE), "food, gold"),
])
def test_an_item_without_the_resources_is_sent_and_reported(runner: Runner, tmp_path: Path, command: Aoe4Command,
                                                            lacking: str) -> None:
    runner.world.players[1].resources.update(food=10, wood=10, gold=10)
    assert send(runner, tmp_path, command) == [
        f"cmd_0_1: #1 {type(command).__name__}: sent, but the game may ignore it: it costs more {lacking} than there is"]
    assert len(sent(runner)) == 1


def test_a_building_that_isnt_finished_makes_nothing(runner: Runner, tmp_path: Path) -> None:
    site = foundation(runner)
    assert send(runner, tmp_path, Train(site, SPEARMAN), Research(site, UPGRADE)) == [
        f"cmd_0_1: #1 Train: building {site} is not finished", f"cmd_0_1: #2 Research: building {site} is not finished"]
    assert sent(runner) == []


def test_an_item_for_a_full_queue_is_refused(runner: Runner, tmp_path: Path) -> None:
    for _ in range(13):
        runner.world.entities[TOWN_CENTER].queue.append(QueueItem('squad', SPEARMAN, remaining=99))
    full = f"not queued: building {TOWN_CENTER} already has 15 in its queue"
    assert send(runner, tmp_path, *[Train(TOWN_CENTER, SPEARMAN)] * 3, Research(TOWN_CENTER, UPGRADE),
                Cancel(TOWN_CENTER, 0), Train(TOWN_CENTER, SPEARMAN)) == [
        f"cmd_0_1: #3 Train: {SPEARMAN} {full}", f"cmd_0_1: #4 Research: {UPGRADE} {full}"]
    assert len([c for c in runner.commands if c.name == "LocalCommand_EntityBuildSquad"]) == 3


def test_a_queued_item_is_cancelled_by_its_place(runner: Runner, tmp_path: Path) -> None:
    for unit in (SPEARMAN, "unit_archer_2_eng"):
        runner.world.entities[TOWN_CENTER].queue.append(QueueItem('squad', unit, remaining=99))
    assert send(runner, tmp_path, Cancel(TOWN_CENTER, 1)) == []
    assert [(c.name, *c.args) for c in runner.commands] == [
        ("Entity_CancelProductionQueueItem", ('entity', TOWN_CENTER), 1)]


HOUSE = "building_house_control_eng"  # 50 wood
WALL, BASTION = "building_defense_palisade_eng", "building_defense_palisade_bastion_eng"  # 7 wood a piece
LANDMARK = "building_landmark_age1_westminster_hall_eng"  # 400 food, 200 gold
FIELD_RAM = "unit_ram_3_fre"


@pytest.fixture
def builds(world: World) -> Iterator[Runner]:
    """The mod in a game that builds."""
    world.blueprints.override('squad', "unit_villager_1_eng", base_id="villager")
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["construction"]))
    runner.start()
    yield runner


def wealth(runner: Runner) -> tuple:
    resources = runner.world.players[1].resources
    return tuple(resources[r] for r in ("food", "wood", "gold", "stone"))


def foundation(runner: Runner, bp: str = HOUSE, owner: int = 1, **fields: Any) -> int:
    return runner.world.add_entity(owner=owner, bp=bp, pos=(100, 0, 100), health=75, **{'complete': False, **fields}).id


@pytest.mark.parametrize('command, call', [
    (Build([VILLAGER, VILLAGER_2], HOUSE, 60, 70, queued=True),
     ("PlayerSquadConstructBuilding", [VILLAGER, VILLAGER_2], HOUSE, (60, 0, 70), (108, 0, 128), True)),
    (Build([], HOUSE, 60, 70),
     ("PlayerPlaceAndConstructEntitiesPlanned", HOUSE, (60, 0, 70), (60, 0, 71), False, False)),
])
def test_a_building_is_paid_for_once_when_placed(builds: Runner, tmp_path: Path, command: Build, call: tuple) -> None:
    assert send(builds, tmp_path, command) == []
    assert sent(builds) == [call]
    assert wealth(builds) == (1000, 950, 1000, 0)


def test_a_landmark_ages_up_as_a_building(builds: Runner, tmp_path: Path) -> None:
    assert send(builds, tmp_path, AgeUp(LANDMARK, V, 60, 70)) == []
    assert [c[0] for c in sent(builds)] == ["PlayerSquadConstructBuilding"]
    assert wealth(builds) == (600, 1000, 800, 0)


def test_an_age_up_upgrade_is_researched_at_its_building(runner: Runner, tmp_path: Path) -> None:
    runner.world.blueprints.override('upgrade', "upgrade_age_dark_com_1_tem", costs={'food': 400})
    assert send(runner, tmp_path, AgeUp("upgrade_age_dark_com_1_tem", building=TOWN_CENTER)) == []
    assert sent(runner) == [("EntityUpgrade", [TOWN_CENTER], "upgrade_age_dark_com_1_tem", False, False)]


def test_two_buildings_in_a_batch_need_the_resources_for_both(builds: Runner, tmp_path: Path) -> None:
    builds.world.players[1].resources['wood'] = 60
    assert send(builds, tmp_path, Build(V, HOUSE, 60, 70), Build(V, HOUSE, 80, 70, queued=True)) == [
        "cmd_0_1: #2 Build: not enough wood"]
    assert wealth(builds) == (1000, 10, 1000, 0)


def test_the_builders_left_place_the_building(builds: Runner, tmp_path: Path) -> None:
    assert send(builds, tmp_path, Build([GONE, VILLAGER], HOUSE, 40, 50)) == [
        f"cmd_0_1: #1 Build: no squad or entity {GONE}"]
    assert [call[:2] for call in sent(builds)] == [("PlayerSquadConstructBuilding", V)]


def test_nothing_is_placed_when_every_builder_is_gone(builds: Runner, tmp_path: Path) -> None:
    before = wealth(builds)
    assert send(builds, tmp_path, Build([GONE], HOUSE, 40, 50)) == [
        f"cmd_0_1: skipped #1 Build: no squad or entity {GONE}"]
    assert sent(builds) == [] and wealth(builds) == before


def test_a_blocked_site_costs_nothing(builds: Runner, tmp_path: Path) -> None:
    assert send(builds, tmp_path, Build(V, HOUSE, 30, 40), Build([], HOUSE, 30, 40)) == [
        "cmd_0_1: #1 Build: the site is blocked",
        "cmd_0_1: #2 Build: the game placed nothing: the site is blocked, or the player can't build it now"]
    assert wealth(builds) == (1000, 1000, 1000, 0)


def fences(runner: Runner, pieces: List[str]) -> None:
    """Stands in for the game's two wall calls, which the Simulator doesn't have: they place the pieces."""
    runner.world.blueprints.override('entity', BASTION, costs={'wood': 0})
    runner.env.install("Entity_GetFenceEntityCount", lambda bp, start, end: len(pieces))
    for name in ("LocalCommand_PlayerSquadConstructFence", "LocalCommand_PlayerPlaceAndConstructFencePlanned"):
        def call(*args: Any, by_squads: bool = "Squad" in name) -> None:
            assert not by_squads or members(runner, args[1]) == V
            for i, bp in enumerate(pieces):
                runner.world.add_entity(owner=1, bp=bp, pos=(60 + 4 * i, 0, 70), health=100, complete=False)
        runner.env.install(name, call)


@pytest.mark.parametrize('builders', [V, []])
def test_a_wall_is_paid_for_by_the_piece(runner: Runner, tmp_path: Path, builders: List[int]) -> None:
    fences(runner, [BASTION, WALL, WALL, WALL, BASTION])
    runner.env.install("Entity_GetFenceEntityCount", lambda bp, start, end: 3)  # the end pieces aren't counted
    assert send(runner, tmp_path, Build(builders, WALL, 60, 70, to=(76, 70))) == []
    assert wealth(runner) == (1000, 979, 1000, 0)


def test_a_wall_the_player_cant_pay_for_isnt_placed(runner: Runner, tmp_path: Path) -> None:
    fences(runner, [WALL, WALL, WALL])
    runner.world.players[1].resources['wood'] = 20
    count = len(runner.world.entities)
    assert send(runner, tmp_path, Build(V, WALL, 60, 70, to=(68, 70))) == ["cmd_0_1: #1 Build: not enough wood"]
    assert (len(runner.world.entities), wealth(runner)[1]) == (count, 20)


def test_a_walls_end_pieces_count_toward_what_it_costs(runner: Runner, tmp_path: Path) -> None:
    fences(runner, [WALL])
    runner.world.blueprints.override('entity', BASTION, costs={'wood': 25})
    runner.world.players[1].resources['wood'] = 56  # 7 + 2 * 25 are needed
    assert send(runner, tmp_path, Build(V, WALL, 60, 70, to=(68, 70))) == ["cmd_0_1: #1 Build: not enough wood"]


def test_field_siege_is_paid_for_as_the_unit_that_appears(runner: Runner, tmp_path: Path) -> None:
    runner.world.blueprints.override('entity', FIELD_RAM, costs={'wood': 300})

    def call(player: Any, squads: Any, *args: Any) -> None:
        assert members(runner, squads) == V
        runner.world.add_squad(owner=1, bp=FIELD_RAM, pos=(60, 0, 70), health=10)

    runner.env.install("LocalCommand_PlayerSquadConstructBuilding", call)
    assert send(runner, tmp_path, Build(V, FIELD_RAM, 60, 70)) == []
    assert wealth(runner) == (1000, 700, 1000, 0)


def test_field_siege_without_a_known_cost_isnt_built(runner: Runner, tmp_path: Path) -> None:
    runner.world.blueprints.override('entity', FIELD_RAM, costs={})
    assert send(runner, tmp_path, Build(V, FIELD_RAM, 60, 70)) == ["cmd_0_1: #1 Build: the game gives no cost for it"]
    assert sent(runner) == []


def test_helping_with_a_foundation_is_free(runner: Runner, tmp_path: Path) -> None:
    site = foundation(runner)
    assert send(runner, tmp_path, Build(V, target=site)) == []
    assert sent(runner) == [("SquadEntity", V, "SCMD_BuildStructure", [site], False)]
    assert wealth(runner) == (1000, 1000, 1000, 0)


@pytest.mark.parametrize('commands', [
    lambda id: [Cancel(id), Cancel(id)], lambda id: [Delete([id]), Cancel(id)], lambda id: [Delete([id])],
])
@pytest.mark.parametrize('at_once', [True, False])
def test_a_foundation_is_refunded_once(builds: Runner, runner: Runner, tmp_path: Path, commands: Any,
                                       at_once: bool) -> None:
    runner = builds if at_once else runner  # without construction, the building stays after the cancel
    batch = commands(foundation(runner))
    assert len(send(runner, tmp_path, *batch)) == len(batch) - 1
    assert [c.args[2] for c in runner.commands] == ["CMD_CancelConstruction"]
    assert wealth(runner) == (1000, 1050, 1000, 0)


@pytest.mark.parametrize('fields, error', [
    ({'complete': True}, "is finished, cancelled or destroyed"),
    ({'bp': "building_defense_palisade_gate_eng"}, "cost isn't known, so it can't be refunded"),
])
def test_what_cant_be_refunded_isnt_cancelled(runner: Runner, tmp_path: Path, fields: dict, error: str) -> None:
    [message] = send(runner, tmp_path, Cancel(foundation(runner, **fields)))
    assert message.endswith(error)
    assert (sent(runner), wealth(runner)) == ([], (1000, 1000, 1000, 0))


def test_delete_destroys_the_finished_and_cancels_the_rest(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, Delete([TOWN_CENTER, VILLAGER, foundation(runner)])) == []
    assert [(c[0], c[2]) for c in sent(runner)] == [
        ("Squad", "SCMD_Destroy"), ("Entity", "CMD_Destroy"), ("Entity", "CMD_CancelConstruction")]


PALISADE_GATE = "building_defense_palisade_gate_eng"  # 25 wood


def wall(runner: Runner, toward: tuple, **fields: Any) -> int:
    """A piece of a wall at (100, 100) with its end piece `toward` from there; the first one's ID."""
    runner.world.add_entity(owner=1, bp=BASTION, pos=(100 + toward[0], 0, 100 + toward[1]), health=100)
    return foundation(runner, bp=WALL, **{'complete': True, **fields})


def replacer(runner: Runner) -> List[tuple]:
    """Stands in for the game's call that puts a gate over a wall, which the Simulator doesn't have. The piece
    stays while the gate is built, and nothing is charged (game_0095). Returns the calls' builders, facing and queued."""
    calls: List[tuple] = []

    def call(player: Any, squads: Any, bp: Any, pos: Any, facing: Any, queued: bool) -> None:
        foundation(runner, bp=PALISADE_GATE)
        calls.append((members(runner, squads), round(facing.x, 3), round(facing.z, 3), queued))

    runner.env.install("LocalCommand_PlayerSquadConstructSlottedSplineReplacer", call)
    return calls


@pytest.mark.parametrize('toward, facing', [((3, 0), (100, 103)), ((0, 4), (96, 100)), ((4, 3), (97, 104))])
def test_a_gate_goes_over_a_finished_piece_facing_across_the_wall(runner: Runner, tmp_path: Path, toward: tuple,
                                                                  facing: tuple) -> None:
    calls = replacer(runner)
    assert send(runner, tmp_path, Build(V, PALISADE_GATE, target=wall(runner, toward), queued=True)) == []
    assert calls == [(V, *facing, True)]
    assert wealth(runner) == (1000, 975, 1000, 0)


def test_a_gate_over_a_wall_is_refunded(runner: Runner, tmp_path: Path) -> None:
    wall(runner, (3, 0))
    assert send(runner, tmp_path, Cancel(foundation(runner, bp=PALISADE_GATE))) == []
    assert wealth(runner) == (1000, 1025, 1000, 0)


def test_a_gate_goes_only_over_a_finished_piece(runner: Runner, tmp_path: Path) -> None:
    calls, piece, house = replacer(runner), wall(runner, (3, 0), complete=False), foundation(runner, complete=True)
    assert send(runner, tmp_path, Build(V, PALISADE_GATE, target=piece),
                Build(V, PALISADE_GATE, target=house, queued=True)) == [
        f"cmd_0_1: #1 Build: piece {piece} is not finished: use the ability core_convert_to_palisade_gate or "
        "core_convert_to_gate",
        f"cmd_0_1: #2 Build: {house} is not a piece of a wall that a gate can go over"]
    assert calls == [] and wealth(runner) == (1000, 1000, 1000, 0)


def test_the_gate_ability_is_refused_on_a_finished_piece(runner: Runner, tmp_path: Path) -> None:
    piece = wall(runner, (3, 0))
    assert send(runner, tmp_path, UseAbility([piece], "core_convert_to_palisade_gate")) == [
        f"cmd_0_1: #1 UseAbility: piece {piece} is finished: use Build with the gate and target={piece}"]
    assert sent(runner) == []


def test_builders_help_with_siege_put_up_in_the_field(runner: Runner, tmp_path: Path) -> None:
    ram = runner.world.squads[RAM].entities[0]
    runner.world.entities[ram].max_health = 410
    assert send(runner, tmp_path, Build(V, target=RAM), Build(V, target=SCOUT, queued=True)) == [
        f"cmd_0_1: #2 Build: {SCOUT} is finished"]
    assert sent(runner) == [("SquadSquad", V, "SCMD_BuildStructure", [RAM], False)]


def test_a_wall_piece_becomes_a_gate_whatever_the_game_calls_it(runner: Runner, tmp_path: Path) -> None:
    piece = foundation(runner, bp=WALL)
    runner.env.install("Entity_IsBuilding", lambda e: False)
    assert send(runner, tmp_path, UseAbility([piece], "core_convert_to_palisade_gate")) == []
    assert sent(runner) == [("EntityAbility", [piece], "core_convert_to_palisade_gate", False, False)]


UNIT_ORDERS = [Move([], 40, 50), Move([], target=(60, 70)), Gather([], TREE), Garrison([], TOWN_CENTER)]
RECORDED = [{'type': "move", 'position': {'x': 40, 'z': 50}}, {'type': "move", 'position': {'x': 60, 'z': 70}},
            {'type': "gather", 'target': str(TREE)}, {'type': "garrison", 'target': str(TOWN_CENTER)}]


@pytest.mark.parametrize('commands, recorded', [
    ([SetUnitOrders(TOWN_CENTER, UNIT_ORDERS)], RECORDED),
    ([Rally(TOWN_CENTER, (40, 50)), SetUnitOrders(TOWN_CENTER, UNIT_ORDERS)], RECORDED),
    ([SetUnitOrders(TOWN_CENTER, UNIT_ORDERS), Rally(TOWN_CENTER, TREE)], None),  # a rally clears them
    ([SetUnitOrders(TOWN_CENTER, UNIT_ORDERS), SetUnitOrders(TOWN_CENTER, [])], None),
])
def test_a_buildings_orders_for_its_new_units(runner: Runner, tmp_path: Path, commands: List[Aoe4Command],
                                              recorded: Any) -> None:
    assert send(runner, tmp_path, *commands) == []
    entity = json.loads(runner.scratch[f"{GAME}tick_001.json"])['entities'][str(TOWN_CENTER)]
    assert entity.get('unit_orders') == recorded


@pytest.mark.parametrize('local', [True, False])
def test_any_player_can_surrender(tmp_path: Path, local: bool) -> None:
    world = World(width=300, length=400)
    world.add_player(id=1, name="Me", race="english", team=1, local=local)
    world.add_player(id=2, name="Bot", race="french", team=2, local=not local)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    calls: List[int] = []  # the game's function isn't in the test's Lua host
    runner.env.install("Surrender_Notify", lambda player: calls.append(runner.env.lua.globals().Player_GetID(player)))
    assert send(runner, tmp_path, Surrender()) == []
    assert calls == [1]


BOTH = [VILLAGER, VILLAGER_2]


def moved(ids: List[int], queued: bool = False) -> tuple:
    return ("SquadMovePos", ids, POS, queued, False, False, 0)


def stopped(ids: List[int], queued: bool = False) -> tuple:
    return ("Squad", ids, "SCMD_Stop", queued)


@pytest.mark.parametrize('commands, warnings, calls', [
    # an order to a unit alone wins over a group's, before or after it
    ([Move(BOTH, 40, 50), Stop(V)], ["#1 Move: left out, for #2 Stop: 50001"], [moved([VILLAGER_2]), stopped(V)]),
    ([Stop(V), Move(BOTH, 40, 50)], ["#2 Move: left out, for #1 Stop: 50001"], [stopped(V), moved([VILLAGER_2])]),
    # of two groups' the later wins
    ([Move([*BOTH, SCOUT], 40, 50), Stop([VILLAGER_2, SCOUT, MONK])], ["#1 Move: left out, for #2 Stop: 50002, 50003"],
     [moved(V), stopped([VILLAGER_2, SCOUT, MONK])]),
    # and of two to one unit; nobody is left for the first
    ([Move(V, 40, 50), Stop(V)], ["skipped #1 Move: left out, for #2 Stop: 50001"], [stopped(V)]),
    # nobody left, by two orders
    ([Move(BOTH, 40, 50), Stop(V), Stop([VILLAGER_2])],
     ["skipped #1 Move: left out, for #2 Stop: 50001", "skipped #1 Move: left out, for #3 Stop: 50002"],
     [stopped(V), stopped([VILLAGER_2])]),
    # a queued order is no conflict, and goes behind the order the unit has kept
    ([Move(BOTH, 40, 50), Stop(V), Move(BOTH, 40, 50, queued=True)], ["#1 Move: left out, for #2 Stop: 50001"],
     [moved([VILLAGER_2]), stopped(V), moved(BOTH, True)]),
    # another ability without a target interrupts, as an order does
    ([UseAbility([SCOUT], "deploy_campfire_eng"), Stop([SCOUT])],
     ["skipped #1 UseAbility: left out, for #2 Stop: 50003"], [stopped([SCOUT])]),
    # a formation doesn't, nor do buildings' orders conflict
    ([UseAbility(BOTH, "core_formation_line"), Stop(BOTH)], [],
     [("SquadAbility", BOTH, "core_formation_line", False, False), stopped(BOTH)]),
    ([Attack([TOWN_CENTER], ENEMY), Attack([TOWN_CENTER], ENEMY_HOUSE)], [],
     [("EntitySquad", [TOWN_CENTER], "CMD_AttackForced", [ENEMY]),
      ("EntityEntity", [TOWN_CENTER], "CMD_AttackForced", [ENEMY_HOUSE])]),
    ([Train(TOWN_CENTER, SPEARMAN)] * 2, [], [("EntityBuildSquad", [TOWN_CENTER], SPEARMAN)] * 2),
])
def test_overlapping_orders(runner: Runner, tmp_path: Path, commands: List[Aoe4Command], warnings: List[str],
                            calls: List[tuple]) -> None:
    assert send(runner, tmp_path, *commands) == [f"cmd_0_1: warning: {w}" for w in warnings]
    assert sent(runner) == calls


def test_a_unit_whose_kept_order_fails_gets_none(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, Move(BOTH, 40, 50), Attack(V, GONE)) == [
        "cmd_0_1: warning: #1 Move: left out, for #2 Attack: 50001",
        f"cmd_0_1: skipped #2 Attack: no squad or entity {GONE}"]
    assert sent(runner) == [moved([VILLAGER_2])]


def test_a_build_that_loses_its_builders_isnt_placed_without_them(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, Build(V, "building_house_eng", 60, 70), Stop(V)) == [
        "cmd_0_1: warning: skipped #1 Build: left out, for #2 Stop: 50001"]
    assert sent(runner) == [stopped(V)]


def test_a_formation_doesnt_hide_that_a_unit_is_going_inside(runner: Runner, tmp_path: Path) -> None:
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER), UseAbility(V, "core_formation_line"),
                Move(V, 40, 50, queued=True)) == [
        wont("cmd_0_1", "#3 Move", VILLAGER)]


###
# Orders to units inside something
###

def errors(runner: Runner) -> List[str]:
    """The errors of every tick so far, in turn."""
    return [e for path in sorted(runner.scratch) if path.startswith(f"{GAME}errors_0")
            for e in json.loads(runner.scratch[path])]


def attack(ids: List[int], queued: bool = False) -> tuple:
    return ("SquadSquad", ids, "SCMD_Attack", [ENEMY], queued)


def next_script(runner: Runner, seq: int, *commands: Aoe4Command) -> None:
    """Runs a later batch's script on the next tick."""
    runner.scratch[f"{GAME}cmd_{seq}_1.scar"] = _script(f"cmd_{seq}_1", list(commands))
    runner.step()


@pytest.mark.parametrize('holder, out', [
    (TOWN_CENTER, [Ungarrison([TOWN_CENTER])]), (RAM, [Ungarrison([RAM])]), (RAM, [Ungarrison([RAM], 60, 70)]),
    (TOWN_CENTER, []),  # whatever brings them out
], ids=str)
def test_units_inside_get_their_orders_on_the_second_tick_outside(runner: Runner, tmp_path: Path, holder: int,
                                                                  out: List[Aoe4Command]) -> None:
    put_inside(runner, holder, *BOTH)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, TREE), *out, Move(BOTH, 40, 50), Attack(BOTH, ENEMY, queued=True),
                tick=2) == []
    assert calls_after(runner, 200) == []  # however long it takes
    let_out(runner, *BOTH)
    assert calls_after(runner, 1) == []  # the walk out would replace them (game_0096)
    assert calls_after(runner, 1) == [moved(BOTH), attack(BOTH, True)]
    assert pending(runner, 204) == [{'type': "move", 'position': {'x': 40, 'z': 50}},
                                    {'type': "attack", 'target': str(ENEMY)}]
    put_inside(runner, holder, *BOTH)
    runner.step()
    let_out(runner, *BOTH)
    assert calls_after(runner, 5) == [] and errors(runner) == []  # the holder kept nothing


GATHERED = ("SquadEntity", V, "SCMD_Gather", [TREE], False)
WALKED = ("SquadMovePos", V, (60, 0, 70), False, False, False, 0)


@pytest.mark.parametrize('commands, calls', [
    # a queued order goes behind the rally, before or after the unload
    ([Ungarrison([TOWN_CENTER]), Move(V, 40, 50, queued=True)], [GATHERED, moved(V, True)]),
    ([Move(V, 40, 50, queued=True), Ungarrison([TOWN_CENTER])], [GATHERED, moved(V, True)]),
    ([Move(V, 40, 50), Ungarrison([TOWN_CENTER])], [moved(V)]),
    ([Move(V, 40, 50, queued=True), Stop(V)], [stopped(V)]),
    # a formation leaves the rest as it is
    ([Ungarrison([TOWN_CENTER]), UseAbility(V, "core_formation_line"), Move(V, 40, 50, queued=True)],
     [GATHERED, ("SquadAbility", V, "core_formation_line", False, False), moved(V, True)]),
    ([UseAbility(V, "toggle_something")], [("SquadAbility", V, "toggle_something", False, False)]),
], ids=str)
def test_what_the_orders_of_units_inside_replace(runner: Runner, tmp_path: Path, commands: List[Aoe4Command],
                                                 calls: List[tuple]) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, TREE), *commands, tick=2) == []
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == calls


def test_the_first_order_isnt_queued_when_nothing_is_before_it(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, RAM, SCOUT)
    assert send(runner, tmp_path, Ungarrison([RAM]), Move([SCOUT], 40, 50, queued=True), Stop([SCOUT], queued=True)) == []
    let_out(runner, SCOUT)
    assert calls_after(runner, 5) == [moved([SCOUT]), stopped([SCOUT], True)]


@pytest.mark.parametrize('commands, calls', [
    # what was kept before it is dropped, as the rally is
    ([Move(V, 40, 50, queued=True), ReturnToWork([TOWN_CENTER])], []),
    ([Move(V, 40, 50), ReturnToWork([TOWN_CENTER])], []),
    ([Ungarrison([TOWN_CENTER]), ReturnToWork([TOWN_CENTER])], []),
    ([ReturnToWork([TOWN_CENTER]), Ungarrison([TOWN_CENTER])], []),
    # what comes after it is an order as any other
    ([ReturnToWork([TOWN_CENTER]), Move(V, 40, 50)], [moved(V)]),
    ([ReturnToWork([TOWN_CENTER]), Move(V, 40, 50, queued=True)], [moved(V, True)]),
    ([Stop(V, queued=True), ReturnToWork([TOWN_CENTER]), Move(V, 40, 50, queued=True)], [moved(V, True)]),
], ids=str)
@pytest.mark.parametrize('batches', [1, 2])
def test_returning_to_work_skips_what_was_kept_before(runner: Runner, tmp_path: Path, commands: List[Aoe4Command],
                                                      calls: List[tuple], batches: int) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, TREE), *commands[:len(commands) // batches], tick=2) == []
    if batches == 2:
        next_script(runner, 1, *commands[len(commands) // 2:])
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == calls and errors(runner) == []


def back_to_work(runner: Runner, *units: int) -> None:
    """They are out, and have yet to start on the way back (game_0097)."""
    let_out(runner, *units)
    for unit in units:
        runner.sim.set_targets(unit, {'COMMITTED_ABILITY': runner.world.squads[units[0]].entities[0]})


@pytest.mark.parametrize('ticks', [True, False])
@pytest.mark.parametrize('later', [False, True])
def test_an_order_behind_a_return_to_work_waits_for_the_way_back(world: World, ticks: bool, later: bool) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.datastores["aoe4ai_recorder"] = {'enable_tick_export': ticks}
    runner.start()
    put_inside(runner, TOWN_CENTER, *BOTH)
    order = Move(BOTH, 40, 50, queued=True)
    next_script(runner, 0, ReturnToWork([TOWN_CENTER]), *[] if later else [order])
    back_to_work(runner, *BOTH)
    runner.step(3)
    if later:
        next_script(runner, 1, order)
    assert calls_after(runner, 3) == []
    runner.sim.set_targets(VILLAGER, {}, (60, 0, 70))  # each starts on its own tick
    assert calls_after(runner, 3) == [moved(V, True)]
    assert calls_after(runner, 60) == []  # however long it takes
    runner.sim.set_targets(VILLAGER_2, {})  # one with nowhere to go back to isn't held
    assert calls_after(runner, 3) == [moved([VILLAGER_2], True)]
    assert errors(runner) == []


def test_an_order_that_isnt_queued_replaces_the_way_back_at_once(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, ReturnToWork([TOWN_CENTER]), Stop(V, queued=True)) == []
    back_to_work(runner, VILLAGER)
    runner.step(3)
    before = len(sent(runner))
    next_script(runner, 1, Move(V, 40, 50), Move(V, 60, 70, queued=True))
    assert sent(runner)[before:] == [moved(V), ("SquadMovePos", V, (60, 0, 70), True, False, False, 0)]
    assert calls_after(runner, 30) == [] and errors(runner) == []


@pytest.mark.parametrize('holder, target', [(TOWN_CENTER, TOWN_CENTER), (RAM, RAM), (TOWN_CENTER, None), (RAM, None)])
@pytest.mark.parametrize('queued', [False, True])
def test_garrison_again_changes_nothing_for_those_inside(runner: Runner, tmp_path: Path, holder: int,
                                                         target: Optional[int], queued: bool) -> None:
    put_inside(runner, holder, *BOTH)
    # one of two is enough: there is nothing to keep
    assert send(runner, tmp_path, Move(BOTH, 40, 50), tick=2) == []
    next_script(runner, 1, Garrison(V, target, queued=queued))
    next_script(runner, 2, Garrison([VILLAGER, MONK], target) if target else Garrison(BOTH))
    assert errors(runner) == [] and [c[1] for c in sent(runner)] == ([[MONK]] if target else [])
    let_out(runner, *BOTH)
    assert calls_after(runner, 5) == [moved(BOTH)]


def test_garrison_in_another_holder_is_kept(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Garrison(V, RAM), Ungarrison([TOWN_CENTER])) == []
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == [("SquadSquad", V, "SCMD_Load", [RAM], False)]


@pytest.mark.parametrize('room, progress, call', [
    (True, 1, ("SquadEntity", [SCOUT], "SCMD_Load", [100], False)),
    (False, 1, ("SquadMovePos", [SCOUT], (60, 0, 70), False, False, False, 0)),
    (True, 0.5, ("SquadMovePos", [SCOUT], (60, 0, 70), False, False, False, 0)),
    (True, 0.5, ("SquadEntity", [VILLAGER], "SCMD_BuildStructure", [100], False)),
])
def test_a_rally_onto_an_own_building_sends_them_in_or_to_build(world: World, runner: Runner, tmp_path: Path, room: bool,
                                                              progress: float, call: tuple) -> None:
    outpost = world.add_entity(id=100, owner=1, bp="building_defense_outpost_eng", pos=(60, 0, 70), health=100)
    outpost.complete, outpost.progress = progress == 1, progress
    runner.env.install("Entity_CanLoadSquad", lambda *args: room)
    put_inside(runner, TOWN_CENTER, *call[1])
    assert send(runner, tmp_path, Rally(TOWN_CENTER, 100), Ungarrison([TOWN_CENTER]), tick=10) == []
    let_out(runner, *call[1])
    assert calls_after(runner, 5) == [call]


@pytest.mark.parametrize('commands, calls', [
    ([Ungarrison([RAM], 60, 70), Move(V, 40, 50, queued=True)], [WALKED, moved(V, True)]),
    ([Move(V, 40, 50), Ungarrison([RAM], 60, 70)], [moved(V)]),
    ([Ungarrison([RAM], 60, 70), Ungarrison([RAM])], []),
    ([ReturnToWork([RAM]), Ungarrison([RAM], 60, 70)], []),  # which nothing replaces
], ids=str)
def test_the_spot_a_carrier_unloads_at_is_in_the_rallys_place(runner: Runner, tmp_path: Path, commands: List[Aoe4Command],
                                                              calls: List[tuple]) -> None:
    put_inside(runner, RAM, VILLAGER)
    assert send(runner, tmp_path, *commands) == []
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == calls


def test_each_blueprint_has_its_own_orders(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER, SCOUT)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, TREE), Ungarrison([TOWN_CENTER]), Attack([SCOUT], ENEMY), tick=2) == []
    let_out(runner, VILLAGER, SCOUT)
    assert sorted(calls_after(runner, 5), key=lambda c: c[1]) == [GATHERED, attack([SCOUT])]


def test_an_order_for_some_of_a_blueprint_is_refused(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, *BOTH, SCOUT)
    why = (f"{VILLAGER} is inside {TOWN_CENTER}, where an order is for every unit_villager_1_eng: add {VILLAGER_2}")
    assert send(runner, tmp_path, Attack([VILLAGER, SCOUT, MONK], ENEMY), Move(V, 40, 50)) == [
        f"cmd_0_1: warning: #1 Attack: left out, for #2 Move: {VILLAGER}", f"cmd_0_1: skipped #2 Move: {why}"]
    next_script(runner, 1, Attack([VILLAGER, SCOUT, MONK], ENEMY))
    assert errors(runner)[2:] == [f"cmd_1_1: #1 Attack: {why}"]
    let_out(runner, *BOTH, SCOUT)
    assert calls_after(runner, 5) == [attack([SCOUT])]


def test_a_unit_that_joins_or_changes_gets_its_blueprints_orders(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Move(V, 40, 50)) == []
    put_inside(runner, TOWN_CENTER, VILLAGER_2)
    runner.step()
    for id in BOTH:
        runner.world.squads[id].bp = "unit_villager_2_eng"
    runner.step()
    let_out(runner, VILLAGER)
    assert calls_after(runner, 2) == [moved(V)]
    let_out(runner, VILLAGER_2)  # those who come out later get them too
    assert calls_after(runner, 5) == [moved([VILLAGER_2])]


def test_those_outside_go_at_once_and_the_others_when_they_are_out(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, RAM, VILLAGER, SCOUT)
    assert send(runner, tmp_path, Ungarrison([RAM]), Attack([VILLAGER, VILLAGER_2, SCOUT], ENEMY)) == []
    assert sent(runner)[1:] == [attack([VILLAGER_2])]
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == [attack(V)]
    let_out(runner, SCOUT)
    assert calls_after(runner, 5) == [attack([SCOUT])]


@pytest.mark.parametrize('lost', [VILLAGER, VILLAGER_2])
def test_a_lost_unit_doesnt_cost_the_others_their_order(runner: Runner, tmp_path: Path, lost: int) -> None:
    """One outside that an earlier command destroys, or one of those inside."""
    put_inside(runner, RAM, *([SCOUT] if lost == VILLAGER_2 else [VILLAGER, SCOUT]))
    if lost == VILLAGER_2:
        runner.env.install("LocalCommand_Squad", lambda *args: runner.world.destroy_squad(lost))
        assert send(runner, tmp_path, Delete([lost]), Attack([SCOUT, lost], ENEMY)) == [
            f"cmd_0_1: skipped #2 Attack: no squad or entity {lost}"]
    else:
        assert send(runner, tmp_path, Attack([lost, SCOUT], ENEMY)) == []
        runner.world.destroy_squad(lost)
    let_out(runner, SCOUT)
    assert calls_after(runner, 5) == [attack([SCOUT])]


@pytest.mark.parametrize('holder, commands, calls', [
    (RAM, [Move(V, 40, 50)], [moved(V)]),
    (TOWN_CENTER, [Move(V, 40, 50)], [moved(V)]),
    # the rally as it was
    (TOWN_CENTER, [Move(V, 40, 50, queued=True)], [GATHERED, moved(V, True)]),
])
def test_units_out_of_a_destroyed_holder_get_their_orders(runner: Runner, tmp_path: Path, holder: int,
                                                          commands: List[Aoe4Command], calls: List[tuple]) -> None:
    put_inside(runner, holder, VILLAGER)
    assert send(runner, tmp_path, Rally(TOWN_CENTER, TREE), *commands, tick=2) == []
    (runner.world.destroy_squad if holder == RAM else runner.world.destroy_entity)(holder)
    assert calls_after(runner, 1) == []
    assert calls_after(runner, 5) == calls and errors(runner) == []


def test_what_is_known_to_be_wrong_is_refused_at_once(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER, SCOUT)
    assert send(runner, tmp_path, Repair([SCOUT], RAM), Attack([SCOUT], GONE, queued=True),
                Garrison(V, RAM), Move(V, 40, 50, queued=True), Build(V, "building_house_eng", 60, 70, queued=True)) == [
        f"cmd_0_1: #1 Repair: {SCOUT} is not a villager",
        f"cmd_0_1: skipped #2 Attack: no squad or entity {GONE}",
        wont("cmd_0_1", "#4 Move", VILLAGER),
        f"cmd_0_1: skipped #5 Build: {VILLAGER} is still inside {TOWN_CENTER}, and this can't wait for it: "
        "send it in a batch once it is out"]
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == [("SquadSquad", V, "SCMD_Load", [RAM], False)]
    assert calls_after(runner, 10) == [moved(V)]  # it never starts on its way into the ram
    assert len(errors(runner)) == 4  # warned about once


@pytest.mark.parametrize('command', [Move([SCOUT], target=VILLAGER), Gather([SCOUT], VILLAGER), Attack([SCOUT], VILLAGER),
                                     Rally(TOWN_CENTER, VILLAGER)], ids=str)
def test_a_unit_inside_is_no_target(runner: Runner, tmp_path: Path, command: Aoe4Command) -> None:
    put_inside(runner, RAM, VILLAGER)
    assert send(runner, tmp_path, command) == [
        f"cmd_0_1: skipped #1 {type(command).__name__}: target {VILLAGER} is inside {RAM}"]
    assert sent(runner) == []


def test_a_target_gone_by_the_time_they_are_out_is_reported_and_the_rest_sent(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER, SCOUT)
    assert send(runner, tmp_path, Attack([VILLAGER, SCOUT], ENEMY), Move(V, 40, 50, queued=True)) == []
    runner.world.destroy_squad(ENEMY)
    let_out(runner, VILLAGER, SCOUT)
    assert calls_after(runner, 5) == [moved(V)]  # the first that goes out, so not queued
    assert errors(runner) == [f"cmd_0_1: skipped #1 Attack: no squad or entity {ENEMY}"]


@pytest.mark.parametrize('command, calls', [
    (Stop(V), [stopped(V), moved([VILLAGER_2])]),  # for one of those who came out, whose list is its own by now
    (Stop(V, queued=True), [moved(V), stopped(V, True), moved([VILLAGER_2])]),
    (Garrison(V, TOWN_CENTER), [("SquadEntity", V, "SCMD_Load", [TOWN_CENTER], False), moved([VILLAGER_2])]),
])
def test_an_order_on_the_first_tick_outside_joins_the_kept_ones(runner: Runner, tmp_path: Path, command: Aoe4Command,
                                                                calls: List[tuple]) -> None:
    put_inside(runner, TOWN_CENTER, *BOTH)
    assert send(runner, tmp_path, Move(BOTH, 40, 50)) == []
    let_out(runner, *BOTH)
    next_script(runner, 1, command)
    assert sent(runner) == []
    assert sorted(calls_after(runner, 5), key=lambda c: c[1]) == calls and errors(runner) == []


@pytest.mark.parametrize('how', ["click", "destroyed", "deleted in the batch", "other blueprint"])
def test_so_does_one_when_nothing_was_kept(runner: Runner, tmp_path: Path, how: str) -> None:
    """VILLAGER_2, which gets no order, is left to the game's walk."""
    put_inside(runner, RAM, *BOTH, SCOUT)
    first = [Move([SCOUT], 40, 50)] if how == "other blueprint" else [Stop([MONK])]
    assert send(runner, tmp_path, *first, tick=2) == []
    before = len(sent(runner))
    if how == "deleted in the batch":
        runner.env.install("LocalCommand_Squad", lambda *args: runner.world.destroy_squad(RAM))
        next_script(runner, 1, Delete([RAM]), Move(BOTH, 40, 50))
        runner.env.install("LocalCommand_Squad", lambda *args: None)
        assert calls_after(runner, 5) == [moved(BOTH)] and errors(runner) == []
        return
    runner.world.destroy_squad(RAM) if how == "destroyed" else let_out(runner, *BOTH)
    next_script(runner, 1, Move(V, 40, 50))
    assert len(sent(runner)) == before
    assert calls_after(runner, 5) == [moved(V)] and errors(runner) == []


@pytest.mark.parametrize('script', [[], [Move(V, 40, 50)]], ids=["nothing", "move"])
def test_the_game_lets_them_walk_or_carries_out_the_first_order(world: World, tmp_path: Path,
                                                                script: List[Aoe4Command]) -> None:
    """Let out by the game, with nothing kept: the rally goes on unless an order comes, which isn't lost."""
    world.entities[TOWN_CENTER].rally = (60, 0, 70)
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 80})
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["garrison"]))
    runner.start()
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER), tick=2) == []
    runner.step(8)
    assert world.held_by(TOWN_CENTER) == V
    runner.sim.command(1, "ungarrison", holder=TOWN_CENTER)
    next_script(runner, 1, *script)
    runner.step(20)
    assert world.squads[VILLAGER].pos == (POS if script else (60, 0, 70))


def test_a_players_order_on_the_first_tick_outside_replaces_the_kept_ones(runner: Runner, tmp_path: Path) -> None:
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Move(V, 40, 50)) == []
    let_out(runner, VILLAGER)
    runner.step()
    runner.fire_event("GE_SquadCommandIssued", {'squad': ('squad', VILLAGER)})
    assert calls_after(runner, 5) == []


@pytest.mark.parametrize('holder', [TOWN_CENTER, RAM])
def test_the_game_carries_out_what_was_kept(world: World, tmp_path: Path, holder: int) -> None:
    """In a game where units walk, which loses an order given too early."""
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 80})
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["garrison"]))
    runner.start()
    assert send(runner, tmp_path, Garrison(V, holder), tick=2) == []
    runner.step(8)
    assert world.held_by(holder) == V
    next_script(runner, 1, Ungarrison([holder]), Move(V, 40, 50))
    runner.step(20)
    assert world.squads[VILLAGER].pos == POS


@pytest.mark.parametrize('later', [None, 5, 12])
def test_the_game_lets_them_go_back_before_what_is_queued(world: World, tmp_path: Path, later: Optional[int]) -> None:
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 24})
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["garrison"]))
    runner.start()
    start = world.squads[VILLAGER].pos
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER)) == []
    runner.step(30)
    assert world.held_by(TOWN_CENTER) == V
    order = Move(V, 40, 50, queued=True)
    next_script(runner, 1, ReturnToWork([TOWN_CENTER]), *[order] if later is None else [])
    if later is not None:
        runner.step(later)
        next_script(runner, 2, order)
    passed = []
    for _ in range(60):
        runner.step()
        passed.append(world.squads[VILLAGER].pos)
    assert start in passed and passed[-1] == POS and errors(runner) == []


def test_a_full_building_sends_everyone_back_before_what_is_queued(world: World) -> None:
    """20 villagers, who start one tick after another."""
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 24})
    crowd = list(range(50101, 50121))
    for id in crowd:
        world.add_squad(id=id, owner=1, bp="unit_villager_1_eng", pos=(12, 0, 12), health=50)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["garrison"]))
    runner.start()
    next_script(runner, 0, Garrison(crowd, TOWN_CENTER))
    runner.step(30)
    assert sorted(world.held_by(TOWN_CENTER)) == crowd
    next_script(runner, 1, ReturnToWork([TOWN_CENTER]), Move(crowd, 40, 50, queued=True))
    went_back = set()
    for _ in range(100):
        runner.step()
        went_back |= {id for id in crowd if world.squads[id].pos == (12, 0, 12)}
    assert went_back == set(crowd) and {world.squads[id].pos for id in crowd} == {POS}
    assert errors(runner) == []


@pytest.mark.parametrize('holds', [True, False])
@pytest.mark.parametrize('command', [Move(V, 30, 40), Garrison(V, TOWN_CENTER)], ids=str)
def test_only_a_building_that_can_hold_the_unit_counts_as_going_in(runner: Runner, tmp_path: Path, command: Aoe4Command,
                                                                   holds: bool) -> None:
    """As Westminster Hall can't, which villagers were moved onto (game_0097)."""
    runner.env.install("Entity_CanLoadSquad", lambda e, s, empty, visible: holds and empty)
    assert send(runner, tmp_path, command, tick=2) == []
    runner.sim.set_targets(VILLAGER, {}, (30, 0, 40))  # the town center's middle
    runner.step(2)
    order = json.loads(runner.scratch[f"{GAME}tick_003.json"])['entities'][str(VILLAGER)]['order']
    assert order['type'] == ("garrison" if holds else "move")
    next_script(runner, 1, Move(V, 40, 50, queued=True))
    assert errors(runner) == ([wont("cmd_1_1", "#1 Move", VILLAGER)] if holds else [])


LOAD = ("SquadEntity", V, "SCMD_Load", [TOWN_CENTER], False)


def walking(world: World, ticks: bool = True) -> Runner:
    """A game where the villagers walk."""
    world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 24})
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world, simulator=Simulator(world, ["garrison"]))
    runner.datastores["aoe4ai_recorder"] = {'enable_tick_export': ticks}
    runner.start()
    return runner


@pytest.mark.parametrize('ticks', [True, False])
@pytest.mark.parametrize('later', [None, 0, 3])
def test_orders_behind_a_first_garrison_are_done_only_by_those_turned_away(world: World, ticks: bool,
                                                                           later: Optional[int]) -> None:
    world.entities[TOWN_CENTER].room = 1
    runner, order = walking(world, ticks), Move(BOTH, 40, 50, queued=True)
    next_script(runner, 0, Garrison(BOTH, TOWN_CENTER), *[order] if later is None else [])
    if later is not None:
        runner.step(later)
        next_script(runner, 1, order, Move(BOTH, 60, 70, queued=True))
    last = POS if later is None else (60, 0, 70)
    held = calls_after(runner, 80)
    assert world.held_by(TOWN_CENTER) == V and world.squads[VILLAGER_2].pos == last
    assert held[0] == moved([VILLAGER_2]) and len(held) == (1 if later is None else 2)
    if ticks:
        # every change of the lists: flagged while held, gone once inside, and not flagged once sent
        names = sorted(name for name in runner.scratch if "/tick_" in name)
        lists = {id: [p for n in range(1, len(names) + 1) if (p := pending(runner, n, id)) is not None] for id in BOTH}
        assert any(o.get('may_drop') for o in lists[VILLAGER][-2]) and lists[VILLAGER][-1] == []
        flags = [[o.get('may_drop') for o in p if o['type'] == "move"] for p in lists[VILLAGER_2]]
        assert [True] * (1 if later is None else 2) in flags and flags[-1] == []
        assert later is None or [None] in flags
    world.entities[TOWN_CENTER].rally = (50, 0, 20)
    runner.sim.command(1, "ungarrison", holder=TOWN_CENTER)
    runner.step(40)
    assert world.squads[VILLAGER].pos == (50, 0, 20)


@pytest.mark.parametrize('command, calls', [
    (Move(V, 60, 70), 1), (Stop(V), 1), (HoldPosition(V), 1), (Garrison(V, RAM), 1), (None, 0),
], ids=str)
def test_what_is_held_goes_with_the_garrison(world: World, command: Optional[Aoe4Command], calls: int) -> None:
    runner = walking(world)
    next_script(runner, 0, Garrison(V, TOWN_CENTER), Move(V, 40, 50, queued=True))
    runner.step()
    if command:
        next_script(runner, 1, command)
        assert not any(o.get('may_drop') for o in pending(runner, 3) or [])
    else:
        world.destroy_squad(VILLAGER)
    runner.step(60)
    assert len(sent(runner)) == 1 + calls


@pytest.mark.parametrize('then', ["destroyed", "ignored"])
def test_a_garrison_that_never_starts_holds_nothing_for_long(runner: Runner, tmp_path: Path, then: str) -> None:
    send(runner, tmp_path, Garrison(V, TOWN_CENTER), Move(V, 40, 50, queued=True), tick=2)
    if then == "destroyed":
        runner.world.destroy_entity(TOWN_CENTER)
    assert calls_after(runner, 4) == []  # the order may yet show
    assert calls_after(runner, 8) == [moved(V)]


def test_what_places_something_behind_a_garrison_is_placed_at_once(builds: Runner, tmp_path: Path) -> None:
    runner = builds
    runner.world.blueprints.override('squad', "unit_villager_1_eng", movement={'speed': 8})
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER), Build(BOTH, HOUSE, 60, 70, queued=True)) == [
        wont("cmd_0_1", "#2 Build", VILLAGER)]
    assert [c[:2] for c in sent(runner)] == [LOAD[:2], ("PlayerSquadConstructBuilding", [VILLAGER_2])]
    assert pending(runner, 1)[1:] == [{'type': "build", 'position': {'x': 60, 'z': 70}, 'may_drop': True}]
    [site] = [id for id, e in runner.world.entities.items() if e.bp == HOUSE]
    assert calls_after(runner, 12) == [("SquadEntity", V, "SCMD_BuildStructure", [site], False)]


def test_what_only_those_going_in_are_to_build_is_placed_without_them(builds: Runner, tmp_path: Path) -> None:
    send(builds, tmp_path, Garrison(V, TOWN_CENTER), Build(V, HOUSE, 60, 70, queued=True))
    assert [c[0] for c in sent(builds)] == ["SquadEntity", "PlayerPlaceAndConstructEntitiesPlanned"]
    assert wealth(builds) == (1000, 950, 1000, 0)


def test_a_gate_cant_be_held(runner: Runner, tmp_path: Path) -> None:
    calls = replacer(runner)
    gate = Build(V, PALISADE_GATE, target=wall(runner, (3, 0)), queued=True)
    assert send(runner, tmp_path, Garrison(V, TOWN_CENTER), gate) == [
        skipped("cmd_0_1: warning: #2 Build: the garrison before it is", VILLAGER)]
    assert len(calls) == 1


@pytest.mark.parametrize('unit, fields, order', [
    (VILLAGER, {}, ("SquadEntity", "SCMD_Load", "garrison")),
    (VILLAGER, {'complete': False}, ("SquadEntity", "SCMD_BuildStructure", "build")),
    (SCOUT, {'complete': False}, ("SquadMovePos", None, "move")),
    (SCOUT, {'owner': 2}, ("SquadEntity", "SCMD_Attack", "attack")),
    (MONK, {'owner': 2}, ("SquadMovePos", None, "move")),
    (VILLAGER, {'owner': None}, ("SquadMovePos", None, "move")),
    (VILLAGER, {'bp': "building_house_eng"}, ("SquadMovePos", None, "move")),
    (VILLAGER, {'full': True}, ("SquadMovePos", None, "move")),
])
@pytest.mark.parametrize('by_id', [True, False])
def test_a_move_onto_a_building_is_what_a_click_there_does(world: World, runner: Runner, tmp_path: Path, unit: int,
                                                          fields: dict, order: tuple, by_id: bool) -> None:
    full = 'full' in fields
    site = world.add_entity(id=100, pos=(60, 0, 70), health=100, **{
        'owner': 1, 'bp': "building_defense_outpost_eng", **{k: v for k, v in fields.items() if k in ('owner', 'bp')}})
    site.complete = fields.get('complete', True)
    names = runner.env.lua.globals()
    runner.env.install("Entity_CanLoadSquad", lambda e, s, empty, visible: "outpost" in world.entities[
        names.Entity_GetID(e)].bp and (empty or not full))
    runner.env.install("Squad_CanTargetEntity", lambda s, e, fow: names.Squad_GetID(s) != MONK)
    command = Move([unit], target=100) if by_id else Move([unit], 60, 70)
    assert send(runner, tmp_path, command, tick=2) == []
    [call] = sent(runner)
    assert call[0] == order[0] and (order[1] is None or call[2] == order[1])
    assert [o['type'] for o in pending(runner, 2, unit)] == [order[2]]
    if order[1] is None:
        runner.sim.set_targets(unit, {}, call[2])
        runner.step(2)
        assert json.loads(runner.scratch[f"{GAME}tick_003.json"])['entities'][str(unit)]['order']['type'] == "move"


def test_a_move_onto_a_building_goes_by_the_unit(runner: Runner, tmp_path: Path) -> None:
    names = runner.env.lua.globals()
    runner.env.install("Entity_CanLoadSquad", lambda e, s, empty, visible: names.Squad_GetID(s) == VILLAGER)
    assert send(runner, tmp_path, Move([SCOUT, VILLAGER, GONE], target=TOWN_CENTER),
                Move([SCOUT, VILLAGER], 40, 50, queued=True)) == [
        f"cmd_0_1: #1 Move: no squad or entity {GONE}", wont("cmd_0_1", "#2 Move", VILLAGER)]
    assert sent(runner) == [("SquadMovePos", [SCOUT], (30, 0, 40), False, False, False, 0), LOAD, moved([SCOUT], True)]


def test_what_places_something_cant_wait_for_its_builders(runner: Runner, tmp_path: Path) -> None:
    site = foundation(runner)
    put_inside(runner, TOWN_CENTER, VILLAGER)
    assert send(runner, tmp_path, Build(V, "building_house_eng", 60, 70), Build(V, target=site, queued=True)) == [
        f"cmd_0_1: skipped #1 Build: {VILLAGER} is still inside {TOWN_CENTER}, and this can't wait for it: "
        "send it in a batch once it is out"]
    let_out(runner, VILLAGER)
    assert calls_after(runner, 5) == [("SquadEntity", V, "SCMD_BuildStructure", [site], False)]


def test_orders_are_kept_with_the_tick_export_off(world: World, tmp_path: Path) -> None:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.datastores["aoe4ai_recorder"] = {'enable_tick_export': False}
    runner.start()
    put_inside(runner, TOWN_CENTER, VILLAGER, SCOUT)
    next_script(runner, 0, Rally(TOWN_CENTER, TREE), Ungarrison([TOWN_CENTER]), Move([SCOUT], 40, 50))
    let_out(runner, VILLAGER, SCOUT)
    assert sorted(calls_after(runner, 5), key=lambda c: c[1]) == [GATHERED, moved([SCOUT])]
    assert not [line for line in runner.prints if "command error" in line]
