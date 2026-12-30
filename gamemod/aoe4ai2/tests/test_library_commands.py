"""The library's commands in the recorder mod: what each one's script sends, and what it refuses."""

import json
from pathlib import Path
from typing import Any, Iterator, List

import pytest

from aoe4ai.gameshim.command_scripts import CommandScriptWriter
from aoe4ai.gameshim.commands import (
    Aoe4Command, Attack, AttackMove, Delete, DropOff, Garrison, Gather, HoldPosition, Move, Patrol, Repair, Stop,
    Surrender, Ungarrison,
)
from modtest import Runner, World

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
    (DropOff(V, resume=True, queued=True), ("SquadSquadAbility", V, V, "force_dropoff", False, True)),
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
], ids=str)
def test_a_command_sends_its_call(runner: Runner, tmp_path: Path, command: Aoe4Command, call: tuple) -> None:
    assert send(runner, tmp_path, command) == []
    assert sent(runner) == [call]


@pytest.mark.parametrize('command, error', [
    (Move([VILLAGER, GONE], 40, 50), f"skipped #1 Move: no squad or entity {GONE}"),
    (Attack(V, GONE), f"skipped #1 Attack: no squad or entity {GONE}"),
    (Stop([]), "#1 Stop: no ids given"),
    (Move([VILLAGER, TOWN_CENTER], 40, 50), f"#1 Move: {TOWN_CENTER} is not a unit"),
    (Attack([TOWN_CENTER, VILLAGER], (40, 50)), "#1 Attack: a building can't attack the ground"),
    (Attack([VILLAGER, TOWN_CENTER], ENEMY, queued=True),
     f"#1 Attack: building {TOWN_CENTER} can't take this order queued"),
    (Attack([TREE], ENEMY), f"#1 Attack: {TREE} is not a unit or building"),
    (Gather(V, TOWN_CENTER), f"#1 Gather: {TOWN_CENTER} is a building with nothing to gather"),
    (DropOff(V, FARM), f"#1 DropOff: {FARM} is not a building to drop off at"),
    (DropOff(V, RAM), f"#1 DropOff: {RAM} is not a building to drop off at"),
    (DropOff(V, (40, 50)), f"#1 DropOff: {VILLAGER} carries no relic to put on the ground"),
    (DropOff([VILLAGER, MONK], TOWN_CENTER), f"#1 DropOff: {MONK} has nothing to drop off"),
    (DropOff([VILLAGER, SCOUT], resume=True), f"#1 DropOff: {SCOUT} is not a villager"),
    (Repair([VILLAGER, SCOUT], RAM), f"#1 Repair: {SCOUT} is not a villager"),
    (Repair(V, TREE), f"#1 Repair: {TREE} is not a building or unit"),
    (Garrison([VILLAGER, SCOUT]), f"#1 Garrison: {SCOUT} is not a villager"),
    (Garrison(V, TREE), f"#1 Garrison: {TREE} is not a building or unit"),
    (Ungarrison([RAM, VILLAGER], 40, 50),
     f"#1 Ungarrison: villager {VILLAGER} holds nobody: give no position to send it to work"),
    (Ungarrison([TOWN_CENTER]), f"#1 Ungarrison: {TOWN_CENTER} is not a villager"),
    (Ungarrison([RAM, TOWN_CENTER], 40, 50, queued=True),
     f"#1 Ungarrison: building {TOWN_CENTER} can't take this order queued"),
    (Delete([VILLAGER, TOWN_CENTER], queued=True), f"#1 Delete: building {TOWN_CENTER} can't take this order queued"),
], ids=str)
def test_a_refused_command_sends_nothing(runner: Runner, tmp_path: Path, command: Aoe4Command, error: str) -> None:
    assert send(runner, tmp_path, command, Stop([RAM])) == [f"cmd_0_1: {error}"]
    assert sent(runner) == [("Squad", [RAM], "SCMD_Stop", False)]  # the batch's next command still goes out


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
