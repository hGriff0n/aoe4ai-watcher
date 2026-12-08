"""The command probe (gamemod/aoe4ai2 cmdprobe.scar): keys resolve to the kind each slot prefers,
each kind picks its LocalCommand_* function, and a function that changes nothing falls through
to the next. Called the way the console calls it, through the mod's globals."""

import re
from pathlib import Path

import pytest

from modtest import Runner, ScarError, World
from modtest.sim import Simulator

MOD_ROOT = Path(__file__).resolve().parents[2] / "gamemod" / "aoe4ai2" / "assets" / "scar"
GETTERS = {"BP_GetSquadBlueprint": 'squad', "BP_GetEntityBlueprint": 'entity',
           "BP_GetUpgradeBlueprint": 'upgrade', "BP_GetAbilityBlueprint": 'ability'}


@pytest.fixture
def world() -> World:
    world = World()
    world.add_player(id=1, name="Me", race="english", team=1, local=True, start=(10, 0, 10), age=2,
                     resources={'food': 1000, 'wood': 1000, 'gold': 1000, 'stone': 1000, 'popcap': 200})
    world.add_player(id=2, name="Bot", race="french", team=2, start=(200, 0, 200))
    world.add_entity(id=100, owner=1, bp="building_town_center_eng", pos=(10, 0, 10), health=2500)
    world.add_entity(id=101, owner=1, bp="building_unit_infantry_control_eng", pos=(30, 0, 10), health=1500)
    world.add_entity(id=200, owner=2, bp="building_town_center_fre", pos=(200, 0, 200), health=2500)
    world.add_squad(id=5, owner=1, bp="unit_villager_1_eng", pos=(12, 0, 12), health=50)
    world.add_squad(id=6, owner=1, bp="unit_villager_1_eng", pos=(40, 0, 40), health=50)
    world.add_squad(id=10, owner=1, bp="unit_spearman_2_eng", pos=(20, 0, 20), health=100)
    world.add_squad(id=20, owner=2, bp="unit_spearman_2_fre", pos=(60, 0, 60), health=100)
    world.add_squad(id=21, owner=2, bp="unit_spearman_2_fre", pos=(150, 0, 150), health=100)
    return world


def strict_blueprints(runner: Runner, world: World) -> None:
    """The game's BP_Get*Blueprint fail on an unknown name; the fakes make one up instead,
    which would let every key resolve on the chain's first step."""
    for name, kind in GETTERS.items():
        fake = runner.env.globals[name]

        def strict(bp_name, fake=fake, kind=kind, name=name):
            if (kind, str(bp_name)) not in world.blueprints.by_name:
                raise ScarError(f"{name}: no blueprint {bp_name}")
            return fake(bp_name)

        runner.env.install(name, strict)


def start(world: World, simulator=None) -> Runner:
    runner = Runner(MOD_ROOT, "winconditions/aoe4ai2.scar", world,
                    simulator=simulator)
    runner.start()
    strict_blueprints(runner, world)
    return runner


def probe(runner: Runner, *keys: str) -> None:
    runner.env.globals.CmdProbe_Exec(*keys)


def lines(runner: Runner) -> list:
    """The probe's log lines as dicts of their key=value fields."""
    return [dict(re.findall(r'(\w+)=("[^"]*"|\S+)', p)) for p in runner.prints if p.startswith("[CMDPROBE] id=")]


def sent(runner: Runner) -> list:
    return [c.name.removeprefix("LocalCommand_") for c in runner.commands]


###
# Resolver: one key, a different kind per slot
###


def test_a_unit_key_is_a_blueprint_to_queue(world: World) -> None:
    runner = start(world)
    probe(runner, "queue", "spearman", "own:building_unit_infantry_control")
    assert sent(runner) == ["EntityBuildSquad"]
    assert runner.commands[0].args[2] == ('blueprint', "unit_spearman_2_eng")
    assert lines(runner) == []  # waiting out the check window


def test_a_unit_key_is_an_enemy_target_in_attack_and_own_actors_in_who(world: World) -> None:
    runner = start(world)
    probe(runner, "attack", "spearman", "spearman")
    assert sent(runner) == ["SquadSquadAttack"]
    runner.step(24)
    first = lines(runner)[0]
    assert first["where"] == "spearman:squads(enemy,n=1,id=20)"  # the nearer of the two
    assert first["who"] == "spearman:squads(own,n=1,id=10)"


def test_an_owner_prefix_overrides_the_slot_owner(world: World) -> None:
    runner = start(world)
    probe(runner, "attack", "own:villager", "spearman")
    assert sent(runner) == ["SquadSquadAttack"]
    runner.step(24)
    assert lines(runner)[0]["where"].startswith("own:villager:squads(own,")


def test_a_count_suffix_takes_the_n_nearest_actors(world: World) -> None:
    runner = start(world)
    probe(runner, "move", "home", "villager:1")
    runner.step(48)  # both move functions run out their window
    assert lines(runner)[0]["who"] == "villager:1:squads(own,n=1,id=5)"
    probe(runner, "stop", "villager")
    runner.step(24)
    assert lines(runner)[-1]["who"] == "villager:squads(own,n=2,id=5)"


def test_a_short_tech_name_resolves_through_the_upgrade_prefixes(world: World) -> None:
    runner = start(world)
    probe(runner, "queue", "spearman_3", "town_center")
    assert sent(runner) == ["EntityUpgrade"]
    assert runner.commands[0].args[2] == ('blueprint', "upgrade_unit_spearman_3_eng")


def test_a_building_name_resolves_with_the_civ_suffix(world: World) -> None:
    runner = start(world)
    probe(runner, "build", "building_house_control", "50,50", "villager:1")
    assert sent(runner) == ["PlayerSquadConstructBuilding"]
    assert runner.commands[0].args[2] == ('blueprint', "building_house_control_eng")
    assert runner.commands[0].args[3] == (50, 0, 50)


###
# Dispatch and fallback
###


def test_a_function_with_no_effect_falls_through_to_the_next(world: World) -> None:
    runner = start(world)  # no mechanics: nothing moves
    probe(runner, "move", "50,50", "spearman")
    assert sent(runner) == ["SquadMovePos"]
    runner.step(24)
    assert sent(runner) == ["SquadMovePos", "SquadPos"]
    assert runner.commands[1].args[2] == "SCMD_Move"
    runner.step(24)
    assert [(l["fn"], l["result"]) for l in lines(runner)] == [
        ("SquadMovePos", "no_effect"), ("SquadPos/SCMD_Move", "no_effect")]


def test_a_command_that_takes_effect_stops_there(world: World) -> None:
    world.blueprints.override('squad', "unit_spearman_2_eng", movement={'speed': 8})
    runner = start(world, Simulator(world, ["movement"]))
    probe(runner, "move", "50,50", "spearman")
    runner.step(24)
    assert sent(runner) == ["SquadMovePos"]
    assert [(l["fn"], l["result"]) for l in lines(runner)] == [("SquadMovePos", "ok")]


def test_queue_without_actors_tries_each_producer(world: World) -> None:
    runner = start(world)
    probe(runner, "queue", "spearman")
    runner.step(32)  # both producers run out their window
    assert sent(runner) == ["EntityBuildSquad"] * 2
    assert [l["who"] for l in lines(runner)] == ["producer:entities(own,n=1,id=100)",
                                                 "producer:entities(own,n=1,id=101)"]


def test_the_where_kind_picks_the_function(world: World) -> None:
    runner = start(world)
    probe(runner, "attack", "town_center", "spearman")
    assert sent(runner) == ["SquadEntityAttack"]
    runner.step(48)
    probe(runner, "attack", "80,80", "spearman")
    assert sent(runner)[-1] == "SquadPositionAttack"


###
# Bad keys
###


def test_a_key_that_resolves_to_nothing_sends_nothing(world: World) -> None:
    runner = start(world)
    probe(runner, "attack", "no_such_thing", "spearman")
    assert sent(runner) == []
    bad = lines(runner)[0]
    assert bad["result"] == "bad_arg"
    assert bad["detail"] == '"where=no_such_thing tried squads,entities,position"'


def test_an_unknown_command_is_a_bad_arg(world: World) -> None:
    runner = start(world)
    probe(runner, "dance")
    assert sent(runner) == []
    assert lines(runner)[0]["result"] == "bad_arg"


def test_list_prints_every_command(world: World) -> None:
    runner = start(world)
    runner.env.globals.CmdProbe_List()
    commands = [p.split()[1] for p in runner.prints if p.startswith("[CMDPROBE] command=")]
    assert "command=queue" in commands and "command=attack" in commands


###
# The monitor
###


def test_the_monitor_prints_command_events_until_stopped(world: World) -> None:
    runner = start(world)
    runner.env.globals.CmdProbe_Monitor()
    runner.fire_event("GE_SquadCommandIssued", {'squad': ('squad', 10), 'param': 2, 'target': {'EntityID': 200}})
    runner.step()
    events = [p for p in runner.prints if p.startswith("[CMDPROBE] event=")]
    assert events == ["[CMDPROBE] event=GE_SquadCommandIssued gt=0.000 "
                      "{param=2 squad=squad:10(unit_spearman_2_eng) target={EntityID=200}}"]
    runner.env.globals.CmdProbe_Monitor(False)
    runner.fire_event("GE_SquadCommandIssued", {'squad': ('squad', 10)})
    runner.step()
    assert len([p for p in runner.prints if p.startswith("[CMDPROBE] event=")]) == 1


###
# Control groups and the sequence
###


def control_groups(runner: Runner, groups: dict) -> None:
    """Fakes Misc_GetControlGroupContents: control group index -> squad IDs."""
    g = runner.env.globals

    def contents(index, sg, eg):
        for sid in groups.get(int(index), []):
            g.SGroup_Add(sg, g.Squad_FromID(sid))

    runner.env.install("Misc_GetControlGroupContents", contents)


def test_a_control_group_key_takes_the_whole_group(world: World) -> None:
    runner = start(world)
    control_groups(runner, {5: [5, 6]})
    probe(runner, "stop", "cg5")
    runner.step(24)
    assert lines(runner)[0]["who"] == "cg5:squads(own,n=2,id=5)"


def test_next_runs_the_sequence_one_step_at_a_time(world: World) -> None:
    runner = start(world)
    g = runner.env.globals
    g.CmdProbe_StartSeq()
    seq = [p for p in runner.prints if p.startswith("[CMDPROBE] seq ")]
    assert seq[0] == "[CMDPROBE] seq group cg2 = one villager (builder)"
    assert seq[-1].startswith('[CMDPROBE] seq next step=1/')
    g.CmdProbe_Next()
    assert sent(runner) == ["Entity"]  # cancel: Entity/CMD_CancelProduction
    g.CmdProbe_Next()  # the cancel check is still waiting
    assert runner.prints[-1].startswith("[CMDPROBE] seq busy")
    g.CmdProbe_Retry()
    assert runner.prints[-1].startswith("[CMDPROBE] seq busy id=1 step=1/")
    runner.step(16 * 5)  # every cancel cell runs out its window
    g.CmdProbe_Next()
    assert sent(runner)[-1] == "EntityBuildSquad"  # queue spearman


def test_a_home_offset_points_toward_the_map_centre(world: World) -> None:
    runner = start(world)
    probe(runner, "build", "building_house_control", "home:30,0", "villager:1")  # home is (10, 10)
    x, _, z = runner.commands[0].args[3]
    assert round(x, 1) == round(z, 1) == round(10 - 30 / 2 ** 0.5, 1)


###
# Run 2's commands and the argument log
###


def test_each_result_line_logs_the_arguments_sent(world: World) -> None:
    runner = start(world)
    probe(runner, "move", "50,50", "spearman")
    runner.step(24)
    assert lines(runner)[0]["args"] == '"SquadMovePos(player, squads[10], 50.0,50.0, false, false, false, 0)"'


def test_buy_runs_the_market_ability_on_the_market(world: World) -> None:
    world.add_entity(id=102, owner=1, bp="building_econ_market_control_eng", pos=(50, 0, 10), health=1500)
    world.blueprints.override('ability', "core_market_buy_food")
    runner = start(world)
    probe(runner, "buy", "food")
    assert sent(runner) == ["EntityAbility"]
    runner.step(8)
    assert lines(runner)[0]["args"].startswith('"EntityAbility(player, entities[102], bp:core_market_buy_food')


def test_a_dash_key_leaves_a_slot_empty(world: World) -> None:
    world.blueprints.override('ability', "core_formation_wedge")
    runner = start(world)
    probe(runner, "ability", "core_formation_wedge", "-", "spearman")
    assert sent(runner) == ["SquadAbility"]


def test_cancel_goes_to_the_building_that_is_producing(world: World) -> None:
    runner = start(world)
    g = runner.env.globals
    runner.env.install("Entity_GetProductionQueueSize", lambda e: 1 if g.Entity_GetID(e) == 101 else 0)
    probe(runner, "cancel", "building")  # the town center and the barracks both match
    runner.step(24)
    assert lines(runner)[0]["who"] == "building:entities(own,n=1,id=101)"


def test_the_second_patrol_cell_sends_squad_pos_at_the_mark(world: World) -> None:
    runner = start(world)  # no mechanics: the first cell changes nothing
    probe(runner, "mark", "30,30")
    probe(runner, "patrol", "50,50", "spearman")
    runner.step(24)
    assert sent(runner) == ["SquadPos", "SquadPos", "SquadPos"]
    assert [c.args[3] for c in runner.commands] == [(50, 0, 50), (30, 0, 30), (50, 0, 50)]


def test_cancel_ends_with_the_simulation_call_on_the_producer(world: World) -> None:
    runner = start(world)
    g = runner.env.globals
    runner.env.install("Entity_GetProductionQueueSize", lambda e: 1 if g.Entity_GetID(e) == 101 else 0)
    cancelled = []
    runner.env.install("Entity_CancelProductionQueueItem", lambda e, i: cancelled.append((g.Entity_GetID(e), i)))
    probe(runner, "cancel", "building")
    runner.step(16 * 5)  # four command forms, then the simulation call
    assert cancelled == [(101, 0)]
    assert lines(runner)[-1]["args"] == '"Entity_CancelProductionQueueItem(entity:101(building_unit_infantry_control_eng), 0)"'


def test_queue_searches_producers_even_with_a_selection(world: World) -> None:
    runner = start(world)
    g = runner.env.globals
    runner.env.install("Misc_GetSelectedEntities", lambda eg, _: g.EGroup_Add(eg, g.Entity_FromID(100)))
    probe(runner, "queue", "spearman")
    runner.step(16)
    assert lines(runner)[0]["who"] == "producer:entities(own,n=1,id=100)"
