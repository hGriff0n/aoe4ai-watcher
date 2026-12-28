"""inject.py against a fake mod that follows commands.scar: per seat it runs only the exact next seq, one
script a tick, deletes it and names it in that tick. Run with
`uv run pytest docs/research/command-probe/code`."""
import json
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

import pytest

import commands as cmdlib
import inject
from aoe4ai.gameshim.commands import Aoe4Command
from aoe4ai.watcher.watcher import started_at_from
from tests.recorder import tick
from tests.test_session import HEAD, LOAD, LOSS

ME, AI = "1006", "1001"  # seats 2 and 1 in the log's player lines
LOBBY = {'local_player': ME, 'seats': {"1": AI, "2": ME}}
TICK_SECONDS = 0.01


def item(blueprint: str, x: float, owner: Optional[str] = None, **fields: Any) -> Dict[str, Any]:
    return {'blueprint': blueprint, 'position': {'x': x, 'z': 0}, 'visible': {ME: owner != AI}, 'hp': {'current': 50, 'max': 50},
            'selected': {ME: False}} | ({'owner': owner} if owner else {}) | fields


FIRST = tick(1, players={AI: {'name': "2 A.I. Intermediate"}, ME: {'name': "hGriff0n"}}, entities={
    '1000000001': item("building_town_center_capital_eng", 100, ME),
    '1000000002': item("resource_gold_deposit", 90, resource={'current': 7000, 'max': 8000}),
    '1000000003': item("resource_gold_deposit_small", 10, resource={'current': 4000, 'max': 4000}),
    '1000000004': {'blueprint': "larch_med_wild", 'position': {'x': 5, 'z': 0}, 'visible': {ME: True}, 'resource': {'current': 150, 'max': 150}},
    '50001': item("unit_villager_1_eng", 0, ME, members={'1000000010': True}, gather_target="1000000002"),
    '50002': item("unit_villager_1_eng", 1, ME, members={'1000000011': True}),
    '50003': item("unit_scout_1_jpn", 2, AI, members={'1000000012': True}),
})


class FakeMod(threading.Thread):
    """The mod and the Watcher's null agent in one: runs scripts and records each tick."""

    def __init__(self, root: Path, next_seq: int = 0):
        super().__init__(daemon=True)
        self.folder = root / "docs" / "Scratch" / "aoe4ai" / "game_0007"
        self.next_seq = next_seq
        self.ran: List[str] = []  # each script's text
        self.errors: List[str] = []  # what the next script returns
        self.paused = False
        self.on_tick = lambda: None
        self._stopping = threading.Event()
        self._tick = 1
        logs = root / "docs" / "LogFiles" / "AoE4_a"
        logs.mkdir(parents=True)
        self.log = logs / "warnings.txt"
        self.log.write_text(HEAD + LOAD, encoding="utf-8")
        self.folder.mkdir(parents=True)
        (self.folder.parent / "last_game.txt").write_text("7", encoding="utf-8")
        self.recording = root / "data" / "runs" / f"{started_at_from('07:28:18.265'):%Y-%m-%d/%H-%M-%S}" / "agent_null" / "gamestate.jsonl"
        self.recording.parent.mkdir(parents=True)
        self.write({'$component': {'name': "gameshim"}}, LOBBY, FIRST)

    def write(self, *lines: Dict[str, Any]) -> None:
        with open(self.recording, "a", encoding="utf-8") as out:
            out.writelines(json.dumps(line) + "\n" for line in lines)

    def run(self) -> None:
        while not self._stopping.wait(TICK_SECONDS):
            if not self.paused:
                self.step()

    def step(self) -> None:
        self._tick += 1
        fields = {}
        name = f"cmd_{self.next_seq}_2"
        try:
            text = (self.folder / f"{name}.scar").read_text(encoding="utf-8")
            (self.folder / f"{name}.scar").unlink()
        except OSError:
            pass
        else:
            self.ran.append(text)
            self.next_seq += 1
            fields = {'executed_script': [name]}
            if self.errors:
                fields['errors'] = ["unknown landmark x"] + [f"{name}: {e}" for e in self.errors]
        self.write(tick(self._tick, **fields))
        self.on_tick()

    def stop(self) -> None:
        self._stopping.set()
        self.join()


@pytest.fixture
def mod(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[FakeMod]:
    monkeypatch.setattr(inject, 'STALL_SECONDS', 0.4)
    monkeypatch.setattr(inject, 'POLL_SECONDS', 0.002)
    monkeypatch.setattr(inject, 'SEND_SECONDS', 5.0)
    mod = FakeMod(tmp_path)
    mod.start()
    yield mod
    mod.stop()
    assert list(mod.folder.glob("cmd_*")) == []  # nothing is ever left waiting


def run(mod: FakeMod, *args: str) -> int:
    root = mod.folder.parents[3]
    return inject.main([*args, "--data-dir", str(root / "data"), "--documents-root", str(root / "docs")])


def test_state_is_rebuilt_from_the_deltas_with_the_selection(mod: FakeMod, capsys) -> None:
    mod.paused = True
    time.sleep(5 * TICK_SECONDS)
    mod.write(tick(mod._tick + 1, entities={'50001': {'selected': {ME: True}, 'position': {'x': 3}}, '50002': None}))
    mod._tick += 1
    mod.paused = False
    assert run(mod, "status") == 0
    out = capsys.readouterr().out
    assert "seat 2 hGriff0n" in out
    assert ", advancing" in out
    assert "warning" not in out
    assert "selection: 1\n  50001  squad  unit_villager_1_eng  mine  (3, 0)  gathering 1000000002 resource_gold_deposit" in out
    assert run(mod, "find", "villagers") == 0
    assert "50002" not in capsys.readouterr().out


def test_meta_lines_stay_out_of_the_state(tmp_path: Path) -> None:
    path = tmp_path / "gamestate.jsonl"
    lines = [{'$component': {'name': "gameshim"}, '$library': None}, {'$config': {}, 'component': "gameshim", 'tick': None},
             LOBBY, tick(1), {'$config': {}, 'component': "gameshim", 'tick': 9}]
    path.write_text("".join(json.dumps(line) + "\n" for line in lines), encoding="utf-8")
    recording = inject.Recording(path)
    assert recording.state == {**LOBBY, **tick(1)}
    assert (recording.tick, recording.missing) == (1, 0)


def test_the_seats_player_comes_from_the_lobby(tmp_path: Path) -> None:
    path = tmp_path / "gamestate.jsonl"
    lobby = LOBBY | {'seats': {"1": ME, "2": AI}}  # not in ID order
    path.write_text(json.dumps(lobby) + "\n" + json.dumps(FIRST) + "\n", encoding="utf-8")
    assert inject._player_id(inject.Recording(path), 2) == AI


@pytest.mark.parametrize('command', [["status"], ["find", "gold"], ["send", "ForceDropOff([50001])"]])
def test_a_seat_without_a_player_stops_every_command(mod: FakeMod, capsys, command: List[str]) -> None:
    assert run(mod, *command, "--seat", "3") == 1
    assert capsys.readouterr().out == "No player on seat 3; the seats are 1, 2\n"
    mod.write({'seats': None})  # as from a mod build that doesn't write them
    assert run(mod, *command) == 1
    out = capsys.readouterr().out
    assert "no `seats`" in out and "old build" in out and "errors_lobby.json" in out
    assert mod.ran == []


def test_status_warns_of_another_seat_an_agent_and_missing_ticks(mod: FakeMod, capsys) -> None:
    mod._tick += 10
    (mod.folder / "agent_1.json").write_text("{}", encoding="utf-8")
    assert run(mod, "status", "--seat", "1") == 0
    out = capsys.readouterr().out
    assert "isn't the local player's (2), so its selection isn't recorded" in out
    assert "an agent is connected to seat 1" in out
    assert "10 ticks missing" in out


def test_no_seat_warning_when_the_log_names_no_local_player(mod: FakeMod, capsys) -> None:
    mod.log.write_text(LOAD, encoding="utf-8")  # HEAD has the Steam name
    assert run(mod, "status") == 1
    assert "pass --seat" in capsys.readouterr().out
    assert run(mod, "status", "--seat", "2") == 0
    assert "warning:" not in capsys.readouterr().out


def test_find_orders_by_distance_and_knows_the_common_words(mod: FakeMod, capsys) -> None:
    def ids(text: str) -> List[str]:
        assert run(mod, "find", text) == 0
        return [line.split()[0] for line in capsys.readouterr().out.splitlines() if line.startswith("  ")]

    assert ids("gold") == ["1000000002", "1000000003"]  # no selection: from the town center
    mod.write({'entities': {'50001': {'selected': {ME: True}}}})
    assert ids("gold") == ["1000000003", "1000000002"]
    assert ids("wood") == ["1000000004"]
    assert ids("town center") == ["1000000001"]
    assert run(mod, "find", "scout") == 0
    assert "2 A.I. Intermediate  (2, 0)  NOT VISIBLE" in capsys.readouterr().out


def test_a_send_reports_the_tick_and_the_call(mod: FakeMod, capsys, monkeypatch) -> None:
    monkeypatch.setattr(cmdlib, 'CONFIRMED', {cmdlib.Move})
    assert run(mod, "send", "ForceDropOff([50001, 50002])", "Move([50001], 1, 2)") == 0
    out = capsys.readouterr().out
    assert "Ran cmd_0_2 on tick" in out
    assert "- ForceDropOff(villagers=[50001, 50002]) [UNCONFIRMED]\n    LocalCommand_SquadSquadAbility(P, " in out
    assert "- Move(squads=[50001], x=1, z=2, y=0.0, queued=False) [confirmed]" in out
    assert run(mod, "send", "ForceDropOff([50001])") == 0
    assert "Ran cmd_1_2" in capsys.readouterr().out
    assert len(mod.ran) == 2


def test_errors_are_shown_under_their_command(mod: FakeMod, capsys) -> None:
    mod.errors = ["#2 ForceDropOff: no ability blueprint for force_dropoff", "skipped #1 Move: no squad 9"]
    assert run(mod, "send", "Move([9], 1, 2)", "ForceDropOff([50001])") == 1
    out = capsys.readouterr().out
    move, drop_off = out.split("- ForceDropOff")
    assert "Ran cmd_0_2" in move
    assert "ERROR skipped #1 Move" in move
    assert "ERROR #2 ForceDropOff: no ability" in drop_off
    assert "unknown landmark" not in out


def test_a_dry_run_shows_the_call_and_sends_nothing(mod: FakeMod, capsys) -> None:
    assert run(mod, "send", "ForceDropOff([50001])", "--dry-run") == 0
    out = capsys.readouterr().out
    assert "LocalCommand_SquadSquadAbility" in out
    assert "Ran" not in out
    time.sleep(5 * TICK_SECONDS)
    assert mod.ran == []


def test_two_groups_in_one_call_have_their_own_names(mod: FakeMod) -> None:
    assert run(mod, "send", "MoveToSquad([50001], 50002)") == 0
    assert 'sgroup("squads", {50001}), SCMD_Move, sgroup("target", {50002})' in mod.ran[0]


def test_an_unknown_next_seq_is_found_and_the_command_runs_once(mod: FakeMod, capsys) -> None:
    mod.next_seq = 3
    assert run(mod, "send", "ForceDropOff([50001])") == 0
    assert "Ran cmd_3_2" in capsys.readouterr().out
    assert len(mod.ran) == 1


def test_a_script_that_ran_as_it_was_deleted_is_not_sent_again(mod: FakeMod, monkeypatch, capsys) -> None:
    """The mod reads and runs a script before deleting it, so inject's delete can come in between."""
    mod.next_seq = 99  # the fake never takes the file itself
    delete = inject._delete

    def raced(path: Path) -> bool:
        deleted = delete(path)
        mod.write({'tick': mod._tick, 'executed_script': [path.stem]})
        return deleted

    monkeypatch.setattr(inject, '_delete', raced)
    assert run(mod, "send", "ForceDropOff([50001])") == 0
    assert "Ran cmd_0_2" in capsys.readouterr().out


def test_a_paused_game_gets_nothing(mod: FakeMod, capsys) -> None:
    mod.paused = True
    assert run(mod, "send", "ForceDropOff([50001])") == 1
    assert "Not sent: no new tick" in capsys.readouterr().out


def test_a_pause_while_waiting_deletes_the_script(mod: FakeMod, capsys) -> None:
    mod.next_seq = 99

    def pause_once_written() -> None:
        mod.paused = mod.paused or any(mod.folder.glob("cmd_*.scar"))

    mod.on_tick = pause_once_written
    assert run(mod, "send", "ForceDropOff([50001])") == 1
    assert "stopped advancing" in capsys.readouterr().out
    mod.on_tick = lambda: None
    mod.paused = False
    time.sleep(5 * TICK_SECONDS)
    assert mod.ran == []


def test_ctrl_c_deletes_the_script(mod: FakeMod, monkeypatch, capsys) -> None:
    mod.next_seq = 99

    def interrupt(*args: Any) -> None:
        assert any(mod.folder.glob("cmd_0_2.scar"))
        raise KeyboardInterrupt

    monkeypatch.setattr(inject, '_wait_unread', interrupt)
    assert run(mod, "send", "ForceDropOff([50001])") == 1
    assert "Not sent: interrupted" in capsys.readouterr().out


def test_a_script_left_waiting_by_another_sender_stops_the_send(mod: FakeMod, capsys) -> None:
    left = mod.folder / "cmd_5_2.scar"
    left.write_text("x", encoding="utf-8")
    assert run(mod, "send", "ForceDropOff([50001])") == 1
    assert "another sender" in capsys.readouterr().out
    left.unlink()


def test_no_live_game(mod: FakeMod, capsys) -> None:
    mod.log.write_text(HEAD + LOAD + LOSS, encoding="utf-8")
    assert run(mod, "send", "ForceDropOff([50001])") == 1
    assert "No live game" in capsys.readouterr().out


def test_a_game_without_a_recording_says_the_watcher_must_run_first(mod: FakeMod, capsys, tmp_path: Path) -> None:
    assert inject.main(["status", "--data-dir", str(tmp_path / "other"), "--documents-root", str(tmp_path / "docs")]) == 1
    out = capsys.readouterr().out
    assert "The Watcher must be running from before the game starts" in out
    assert str(tmp_path / "other") in out


def test_a_player_level_command_needs_no_ids(mod: FakeMod, monkeypatch, capsys) -> None:
    @dataclass
    class Surrender(Aoe4Command):
        pass

    monkeypatch.setattr(cmdlib, 'Surrender', Surrender, raising=False)
    monkeypatch.setitem(inject._TRANSLATORS, Surrender, lambda c: cmdlib.Lua("LocalCommand_Player(P, P, PCMD_Surrender)"))
    assert run(mod, "send", "Surrender()") == 0
    assert "Ran cmd_0_2" in capsys.readouterr().out
    assert "LocalCommand_Player(P, P, PCMD_Surrender)" in mod.ran[0]


@pytest.mark.parametrize('expression, why', [
    ("ForceDropOff([1]", "bad expression"),
    ("__import__('os')", "bad expression"),
    ("Dance([1])", "Dance"),
    ("5", "not a command"),
    ("ForceDropOff(50001)", "doesn't translate"),
    ("ForceDropOff([])", "empty villagers"),
    ("Untranslated()", "no translation"),
])
def test_a_bad_command_fails_before_anything_is_sent(mod: FakeMod, monkeypatch, capsys, expression: str, why: str) -> None:
    @dataclass
    class Untranslated(Aoe4Command):
        pass

    monkeypatch.setattr(cmdlib, 'Untranslated', Untranslated, raising=False)
    assert run(mod, "send", "ForceDropOff([50001])", expression) == 1
    out = capsys.readouterr().out
    assert "Not sent" in out and why in out
    assert mod.ran == []
