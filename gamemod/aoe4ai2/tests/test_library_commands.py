"""The library's commands in the recorder mod: what each one's script sends, and what it refuses."""

import json
from pathlib import Path
from typing import Any, Iterator, List

import pytest

from aoe4ai.gameshim.command_scripts import CommandScriptWriter
from aoe4ai.gameshim.commands import (
    AgeUp, Aoe4Command, Attack, AttackMove, Build, Cancel, Delete, DropOff, Garrison, Gather, HoldPosition,
    Move, Patrol, PlayerAbility, Rally, Repair, Research, SetUnitOrders, Stop, Surrender, Train, Ungarrison, UseAbility,
)
from modtest import Runner, World
from modtest.sim.simulator import Simulator
from modtest.world import QueueItem

MOD_ROOT = Path(__file__).resolve().parents[1] / "assets" / "scar"
GAME = "aoe4ai/game_0001/"
VILLAGER, VILLAGER_2, SCOUT, MONK, RAM, SHEEP, ENEMY = 50001, 50002, 50003, 50004, 50005, 50006, 50007
TOWN_CENTER, FARM, TREE, RELIC, HOLY_SITE, ENEMY_HOUSE = range(1000005001, 1000005007)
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
        (ENEMY_HOUSE, 2, "building_house_fre"),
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


def send(runner: Runner, tmp_path: Path, *commands: Aoe4Command) -> List[str]:
    """Runs the batch's script on the next tick and returns the errors it reports."""
    with CommandScriptWriter(tmp_path, "1").new_batch() as batch:
        for command in commands:
            batch.add(command)
    runner.scratch[f"{GAME}cmd_0_1.scar"] = (tmp_path / "cmd_0_1.scar").read_text(encoding="utf-8")
    runner.step()
    assert json.loads(runner.scratch[f"{GAME}tick_001.json"])['executed_script'] == ["cmd_0_1"]
    return json.loads(runner.scratch.get(f"{GAME}errors_000001.json", "[]"))


def sent(runner: Runner) -> List[tuple]:
    """The calls sent, without the LocalCommand_ prefix and the player, groups as their members."""
    def readable(arg: Any) -> Any:
        if isinstance(arg, tuple) and arg[0] in ("sgroup", "egroup"):
            return list(runner.world.groups[arg[1]].members)
        return arg[1] if isinstance(arg, tuple) and arg[0] == "blueprint" else arg

    assert all(c.args[0] == ('player', 1) for c in runner.commands)
    return [(c.name.removeprefix("LocalCommand_"), *map(readable, c.args[1:])) for c in runner.commands]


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
    (Ungarrison([TOWN_CENTER], 40, 50), ("EntityPos", [TOWN_CENTER], "CMD_UnloadSquads", POS)),
    (Ungarrison([RAM], 40, 50, queued=True), ("SquadPos", [RAM], "SCMD_UnloadSquads", POS, True)),
    (Ungarrison(V), ("SquadSquadAbility", V, V, "villager_return_to_work", False, False)),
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
    (Ungarrison([RAM, VILLAGER], 40, 50),
     f"#1 Ungarrison: villager {VILLAGER} holds nobody: give no position to send it to work"),
    (Ungarrison([TOWN_CENTER]), f"#1 Ungarrison: {TOWN_CENTER} is not a villager"),
    (Ungarrison([RAM, TOWN_CENTER], 40, 50, queued=True),
     f"#1 Ungarrison: building {TOWN_CENTER} can't take this order queued"),
    (Train(GONE, SPEARMAN), f"skipped #1 Train: no squad or entity {GONE}"),
    (Train(VILLAGER, SPEARMAN), f"#1 Train: {VILLAGER} is not a building"),
    (Research(TREE, UPGRADE), f"skipped #1 Research: not the player's: {TREE}"),
    (Rally(ENEMY_HOUSE, (40, 50)), f"skipped #1 Rally: not the player's: {ENEMY_HOUSE}"),
    (Rally(TOWN_CENTER, GONE), f"skipped #1 Rally: no squad or entity {GONE}"),
    (Cancel(TOWN_CENTER, 0), f"#1 Cancel: building {TOWN_CENTER} has 0 in its queue, none at 0"),
    (Cancel(ENEMY_HOUSE, 0), f"skipped #1 Cancel: not the player's: {ENEMY_HOUSE}"),
    (SetUnitOrders(ENEMY_HOUSE, []), f"skipped #1 SetUnitOrders: not the player's: {ENEMY_HOUSE}"),
    (SetUnitOrders(TOWN_CENTER, [Gather([], RELIC)]),
     f"#1 SetUnitOrders: a new unit can't be sent to pick up relic {RELIC}"),
    (SetUnitOrders(TOWN_CENTER, [Gather([], SHEEP)]),
     f"#1 SetUnitOrders: a new unit can't be sent onto unit or animal {SHEEP}"),
    (SetUnitOrders(TOWN_CENTER, [Gather([], TOWN_CENTER)]),
     f"#1 SetUnitOrders: {TOWN_CENTER} is a building with nothing to gather"),
    (SetUnitOrders(TOWN_CENTER, [Garrison([], TREE)]), f"#1 SetUnitOrders: {TREE} is not a building or unit"),
    (UseAbility([TREE], "core_formation_line"), f"skipped #1 UseAbility: not the player's: {TREE}"),
    (UseAbility([MONK, TOWN_CENTER], "monk_conversion"), f"#1 UseAbility: {TOWN_CENTER} is not a unit"),
    (UseAbility([MONK], "pickup_relic", ENEMY), "#1 UseAbility: pickup_relic can't be used on this kind of target"),
    (Delete([VILLAGER, TOWN_CENTER], queued=True), f"#1 Delete: building {TOWN_CENTER} can't take this order queued"),
], ids=str)
def test_a_refused_command_sends_nothing(runner: Runner, tmp_path: Path, command: Aoe4Command, error: str) -> None:
    assert send(runner, tmp_path, command, Stop([RAM])) == [f"cmd_0_1: {error}"]
    assert sent(runner) == [("Squad", [RAM], "SCMD_Stop", False)]  # the batch's next command still goes out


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
    (lambda ids: Ungarrison(ids), ("SquadSquadAbility", V, V, "villager_return_to_work", False, False)),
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
        def call(*args: Any) -> None:
            for i, bp in enumerate(pieces):
                runner.world.add_entity(owner=1, bp=bp, pos=(60 + 4 * i, 0, 70), health=100, complete=False)
        runner.env.install(name, call)


@pytest.mark.parametrize('builders', [V, []])
def test_a_wall_is_paid_for_by_the_piece(runner: Runner, tmp_path: Path, builders: List[int]) -> None:
    fences(runner, [BASTION, WALL, WALL, WALL, BASTION])
    assert send(runner, tmp_path, Build(builders, WALL, 60, 70, to=(76, 70))) == []
    assert wealth(runner) == (1000, 979, 1000, 0)


def test_a_wall_the_player_cant_pay_for_isnt_placed(runner: Runner, tmp_path: Path) -> None:
    fences(runner, [WALL, WALL, WALL])
    runner.world.players[1].resources['wood'] = 20
    count = len(runner.world.entities)
    assert send(runner, tmp_path, Build(V, WALL, 60, 70, to=(68, 70))) == ["cmd_0_1: #1 Build: not enough wood"]
    assert (len(runner.world.entities), wealth(runner)[1]) == (count, 20)


def test_field_siege_is_paid_for_as_the_unit_that_appears(runner: Runner, tmp_path: Path) -> None:
    runner.world.blueprints.override('entity', FIELD_RAM, costs={'wood': 300})
    runner.env.install("LocalCommand_PlayerSquadConstructBuilding", lambda *args: runner.world.add_squad(
        owner=1, bp=FIELD_RAM, pos=(60, 0, 70), health=10) and None)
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


def surrenders(runner: Runner) -> List[int]:
    """Stands in for the game's own function, which isn't in the test's Lua host; one entry per call."""
    calls: List[int] = []
    runner.env.install("Surrender_OnSurrenderMatchRequested", lambda: calls.append(1))
    return calls


def test_surrender_calls_the_games_own_function(runner: Runner, tmp_path: Path) -> None:
    calls = surrenders(runner)
    assert send(runner, tmp_path, Surrender()) == []
    assert calls == [1]


def test_only_the_local_player_can_surrender(tmp_path: Path) -> None:
    world = World(width=300, length=400)
    world.add_player(id=1, name="Bot", race="english", team=1)
    world.add_player(id=2, name="Me", race="french", team=2, local=True)
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world)
    runner.start()
    calls = surrenders(runner)
    assert send(runner, tmp_path, Surrender()) == ["cmd_0_1: #1 Surrender: only the player of this machine can surrender"]
    assert calls == []
