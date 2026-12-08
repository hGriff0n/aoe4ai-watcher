"""Turns the SCAR log of a command-probe session into a checklist or a results table.

usage: python probe_log.py checklist <log> [--out checklist.md]
       python probe_log.py parse <log> [--out ../data/results.csv]

`checklist` reads the CmdProbe_List() output in the log and writes one row per command x kind
its `what` or `where` slot accepts, with the console line to type and what to set up first.
`parse` reads every `[CMDPROBE] id=` line and writes command x kind x function x result.
"""
import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Dict, List

TAG = "[CMDPROBE] "
DATA = Path(__file__).resolve().parents[1] / "data"

# A key that resolves to each kind, and what the game needs before the row can work
EXAMPLES = {
    'unit_bp': ("spearman", "barracks built, 60 food 20 wood"),
    'building_bp': ("house", "an idle villager, 50 wood"),
    'tech': ("wheelbarrow", "town center idle, 50 food 50 wood"),
    'ability': ("villager_repair", "a damaged own building"),
    'resource': ("gold", "a market built, 100 of each resource"),
    'squads': ("spearman", "own and enemy spearmen in sight"),
    'entities': ("town_center", "the enemy town center in sight"),
    'position': ("mouse", "mouse over open ground"),
}
VARIED_SLOTS = ("what", "where")

LIST_RE = re.compile(r"command=(\S+) slots=(.*) check=(\S+)")
SLOT_RE = re.compile(r"(\w+)\(([^)]*)\)")
FIELD_RE = re.compile(r'(\w+)=("[^"]*"|\S+)')
REF_RE = re.compile(r"^(.*):(\w+)\((.*)\)$")


def probe_lines(log: Path) -> List[str]:
    """The text after the tag on each probe line, whatever prefix the log puts before it."""
    text = log.read_text(encoding="utf-8", errors="replace")
    return [line.split(TAG, 1)[1] for line in text.splitlines() if TAG in line]


def parse_commands(lines: List[str]) -> Dict[str, List[tuple]]:
    """CmdProbe_List() output to {command: [(slot, [kinds]), ...]} in slot order."""
    commands = {}
    for line in lines:
        match = LIST_RE.match(line)
        if match is None:
            continue
        slots = [(name, kinds.split(",")[0].split("|")) for name, kinds in SLOT_RE.findall(match.group(2))]
        commands[match.group(1)] = slots
    return commands


def console_line(command: str, slots: List[tuple], varied: int, kind: str) -> str:
    keys = [EXAMPLES[slot_kinds[0]][0] for _, slot_kinds in slots[:varied]] + [EXAMPLES[kind][0]]
    return "CmdProbe_Exec(" + ", ".join(f'"{k}"' for k in [command] + keys) + ")"


def checklist(args: argparse.Namespace) -> None:
    rows = ["| Command | Kind | Console line | Setup |", "|---|---|---|---|"]
    for command, slots in sorted(parse_commands(probe_lines(args.log)).items()):
        for i, (slot, kinds) in enumerate(slots):
            if slot not in VARIED_SLOTS:
                continue
            for kind in kinds:
                line = console_line(command, slots, i, kind)
                rows.append(f"| {command} | {slot}={kind} | `{line}` | {EXAMPLES[kind][1]} |")
    write(args.out, "\n".join(rows) + "\n")


def ref_kind(ref: str) -> str:
    match = REF_RE.match(ref)
    return match.group(2) if match else ref


def parse(args: argparse.Namespace) -> None:
    out = args.out or DATA / "results.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    columns = ["id", "cmd", "what", "where", "who", "fn", "result", "detail", "args", "res", "age"]
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns + ["what_kind", "where_kind", "who_kind"])
        for line in probe_lines(args.log):
            if not line.startswith("id="):
                continue
            fields = {k: v.strip('"') for k, v in FIELD_RE.findall(line)}
            kinds = [ref_kind(fields.get(slot, "-")) for slot in ("what", "where", "who")]
            writer.writerow([fields.get(c, "") for c in columns] + kinds)
    print(f"wrote {out}")


def write(out: Path, text: str) -> None:
    if out is None:
        sys.stdout.write(text)
        return
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    for name, func in (("checklist", checklist), ("parse", parse)):
        cmd = sub.add_parser(name)
        cmd.add_argument("log", type=Path, help="the SCAR log (warnings.log) of the probe session")
        cmd.add_argument("--out", type=Path, default=None)
        cmd.set_defaults(func=func)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
