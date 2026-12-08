"""Civ coverage audit: what the recorder does per civ, against official sources and recorded games.

Sources: the civ plugin files (gamemod/aoe4ai2/assets/scar/civs/), loaded through lupa; the aoe4
MCP index (scripts/fetch-aoe4-db.sh) for base data, official HUD bindings and official SCAR reads;
and the game logs (gamestate.jsonl) under the runs dir. Writes data/civ_audit.txt and prints it.

    uv run --project modtest-framework python -I scripts/civ_audit.py [runs dir]
"""
import collections
import json
import os
import re
import sqlite3
import sys

import lupa.lua53 as lua53

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(REPO, "gamemod", "aoe4ai2", "assets", "scar")
RUNS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "data", "runs")
DB = os.path.expanduser("~/.aoe4-mcp/index.sanitized.sqlite3")
# base-data civ code -> Player_GetRaceName; codes left out are campaign or other modes' civs
CODES = {"ab": "abbasid", "ay": "abbasid_ha_01", "by": "byzantine", "macedonian": "byzantine_ha_mac",
         "ch": "chinese", "zx": "chinese_ha_01", "en": "english", "fr": "french", "je": "french_ha_01",
         "hr": "hre", "od": "hre_ha_01", "ja": "japanese", "daimyo": "japanese_ha_sen", "jin": "jin_dynasty",
         "hl": "lancaster", "ma": "malian", "mo": "mongol", "horde": "mongol_ha_gol", "ot": "ottoman",
         "ru": "rus", "de": "sultanate", "tughlaq": "sultanate_ha_tug", "kt": "templar"}
# the recorder's veterancy shape (recorder.scar check_known), and the technologies of that shape
# that are veterancy: base data files most under upgrades, a few under technologies
VETERANCY = re.compile(r"^upgrade_unit_.+_[2-5](_|$)")
VETERANCY_TECH = re.compile(r"Upgrade to|Shinobi|Contract")
CIV_SUFFIX = r"_(chi|ott|rus|abb|byz|fre|eng|lan|mon|sul|jin|jpn|mal|hre|tem)(_ha_\w+)?$"
# resources the recorder sends for every civ; anything else seen in a game is a civ resource or key
BASE_FIELDS = {"food", "wood", "gold", "stone"}

out = []
emit = out.append


def load_plugins():
    """name -> plugin as plain Python: races (None for every race), player_keys, currencies, traits
    [(pattern, keys)], veterancy, on_built, on_upgrade, none_needed. Runs civs/civ.scar as the mod
    does, with import reading from the mod folder and Civ_Register capturing each plugin."""
    lua = lua53.LuaRuntime()
    loaded = set()

    def load(path):
        if path not in loaded:
            loaded.add(path)
            with open(os.path.join(MOD, path), encoding="utf-8") as f:
                lua.execute(f.read())

    lua.globals()["import"] = load
    load("civs/civ.scar")
    plugins = {}
    lua.globals()["Civ_Register"] = lambda name, plugin: plugins.__setitem__(name, plugin)
    lua.globals()["Civ_RegisterAll"]()

    def table(t):
        return dict(t.items()) if t is not None else {}

    def items(t):
        return list(t.values()) if t is not None else []

    return {name: {
        "races": items(p["races"]) if p["races"] is not None else None,
        "player_keys": table(p["player_keys"]),
        "currencies": set(table(p["currencies"])),
        "traits": [(rule[1], set(table(rule[2]["keys"]))) for rule in items(p["traits"])],
        "veterancy": set(items(p["veterancy"])),
        "on_built": set(table(p["on_built"])),
        "on_upgrade": set(table(p["on_upgrade"])),
        "none_needed": table(p["none_needed"]),
    } for name, p in plugins.items()}


def for_race(plugins, race):
    """The plugins that apply to race, its own and those for every race."""
    return [p for p in plugins.values() if p["races"] is None or race in p["races"]]


def base_data(db):
    """race -> civ-specific blueprints (landmarks, wonders, and units, buildings and technologies
    base data marks unique) as bp -> category, race -> veterancy upgrades, and race -> every
    blueprint base data gives it, as bp -> category."""
    specific, veterancy = collections.defaultdict(dict), collections.defaultdict(set)
    known = collections.defaultdict(dict)
    for cat, attr, dj in db.execute("select category, attrib_name, details_json from base_data_entries"):
        if not attr:
            continue
        d = json.loads(dj)
        races = {CODES[c] for c in d.get("civs", []) if c in CODES}
        for race in races:
            known[race][attr] = cat
        if VETERANCY.search(attr) and (cat == "upgrades" or (cat == "technologies" and VETERANCY_TECH.search(d.get("name") or ""))):
            for race in races:
                veterancy[race].add(attr)
        elif cat != "abilities" and (d.get("unique") or "landmark" in attr or "wonder" in attr):
            for race in races:
                specific[race][attr] = cat
    return specific, veterancy, known


def official_keys(db):
    hud = collections.defaultdict(set)
    for (sn,) in db.execute("select snippet from code_records where source_set='official_ui' and snippet like '%StateModel.%'"):
        for owner, kind, key in re.findall(r"(\w+)\.StateModel\.(\w+)\[(\w+)\]", sn):
            hud[key].add(f"{owner}.{kind}")
    scar = {}
    for fp, ln, sn in db.execute("select file_path, line_no, snippet from code_records where source_set='official_scar' and snippet like '%Player_GetStateModel%'"):
        for fn, key in re.findall(r"Player_GetStateModel(\w+)\s*\([^,]+,\s*\"(\w+)\"", sn):
            if re.search(CIV_SUFFIX, key):
                scar.setdefault(key, f"{fn} {fp.split('/', 1)[1]}:{ln}")
    return hud, scar


def read_log(path):
    """One game log: (races by player ID, local player ID, the local player's resources and
    progress-bar keys, the state-model keys on items it owns, the "unknown ..." errors)."""
    races, player, items, unknown = {}, set(), set(), set()
    owners = {}  # item ID -> owner; a merge patch sends owner only at first sight
    me = None
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f):
            try:
                snap = json.loads(line)
            except ValueError:
                continue
            if n == 0:
                me = snap.get("local_player")
                continue
            for pid, fields in (snap.get("players") or {}).items():
                if fields and fields.get("race"):
                    races[pid] = fields["race"]
            res = dict(((snap.get("players") or {}).get(me) or {}).get("resources") or {})
            player.update(res.pop("progress_bars", None) or {})
            player.update(res)
            for item_id, fields in (snap.get("entities") or {}).items():
                if not fields:
                    continue
                if "owner" in fields:
                    owners[item_id] = fields["owner"]
                if owners.get(item_id) == me:
                    items.update(fields.get("state_model") or {})
            unknown.update(e for e in snap.get("errors") or [] if isinstance(e, str) and e.startswith("unknown "))
    return races, me, player, items, unknown


def game_logs():
    """game -> read_log, newest first; a game is its trace folder's date/time."""
    logs = []
    for root, _, files in os.walk(RUNS):
        if "gamestate.jsonl" in files:
            logs.append(os.path.join(root, "gamestate.jsonl"))
    games = {}
    for path in sorted(logs, reverse=True):
        game = "/".join(os.path.relpath(path, RUNS).replace(os.sep, "/").split("/")[:2])
        games.setdefault(game, read_log(path))
    return games


def status(bp, plugins):
    for p in plugins:
        for slot in ("on_built", "on_upgrade", "veterancy"):
            if bp in p[slot]:
                return slot
        if bp in p["none_needed"]:
            return f"none-needed: {p['none_needed'][bp]}"
    for p in plugins:
        if p["races"] is None:
            continue  # every civ's keys, such as those of any building, say nothing of this civ
        for pattern, keys in p["traits"]:
            if keys and re.search(pattern, bp):
                return "traits (item keys)"
    return "unknown"


def main():
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    plugins = load_plugins()
    specific, veterancy, known = base_data(db)
    races = sorted(set(CODES.values()))
    all_keys = {k for p in plugins.values() for k in p["player_keys"]} | {k for p in plugins.values() for _, keys in p["traits"] for k in keys}

    emit("## Official state-model keys no plugin reads")
    emit("(HUD: hudresources.xaml and other official XAML; SCAR: official scripts reading a civ-suffixed key)")
    hud, scar = official_keys(db)
    unread = sorted((set(hud) | set(scar)) - all_keys)
    for key in unread:
        emit(f"  {key:45} {', '.join(sorted(hud.get(key, ()))) or scar[key]}")
    if not unread:
        emit("  -")

    emit("\n## Plugin keys per race against the newest game log played as that race")
    emit("(a key a game lacks may only mean the game predates it; items: state-model keys seen on the local player's items)")
    games = game_logs()
    local, seen_in = {}, {}
    for game, (by_player, me, player, items, _) in games.items():
        for pid, race in by_player.items():
            seen_in.setdefault(race, game)
            if pid == me:
                local.setdefault(race, (game, player, items))
    for race in races:
        mine = for_race(plugins, race)
        expected = {k for p in mine for k in p["player_keys"]} | {k for p in plugins.values() for k in p["currencies"]}
        if race not in local:
            note = f"opponent only, {seen_in[race]}" if race in seen_in else "no game"
            emit(f"  {race:18} {note}")
            continue
        game, player, items = local[race]
        missing = ", ".join(sorted(expected - player)) or "-"
        extra = ", ".join(sorted(player - expected - BASE_FIELDS)) or "-"
        emit(f"  {race:18} {game:20} missing: {missing}; extra: {extra}; items: {', '.join(sorted(items)) or '-'}")

    emit("\n## Coverage ledger: civ-specific blueprints per race")
    emit("(handled: the plugin slot; none-needed: the plugin's note; unknown: not audited yet, or new in a patch)")
    for race in races:
        mine = for_race(plugins, race)
        listed = {u for p in mine for u in p["veterancy"]}
        counts = collections.Counter()
        lines = []
        # the blueprints the race's own plugin names, which base data may not mark unique (mills,
        # wings); one base data doesn't give the race is a typo, a blueprint a patch removed, or
        # another race's
        own = [p for p in mine if p["races"] is not None]
        named = {bp for p in own for slot in ("on_built", "on_upgrade", "none_needed") for bp in p[slot]}
        ledger = dict(specific.get(race, {}))
        for bp in named:
            ledger[bp] = known.get(race, {}).get(bp, "NOT IN BASE DATA FOR THIS RACE")
        for bp, cat in sorted(ledger.items()):
            st = status(bp, mine)
            counts[st.split(":")[0]] += 1
            lines.append(f"    {st:30} {cat:13} {bp}")
        emit(f"  {race}: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
        lines += [f"    veterancy missing from the plugin  {u}" for u in sorted(veterancy.get(race, set()) - listed)]
        lines += [f"    veterancy not in base data        {u}" for u in sorted(listed - veterancy.get(race, set()))]
        out.extend(lines)

    emit("\n## Unknown blueprints and currencies the recorder reported in game logs")
    reported = collections.defaultdict(list)
    for game, (*_, unknown) in games.items():
        for e in unknown:
            reported[e].append(game)
    for e in sorted(reported):
        emit(f"  {e:60} {reported[e][0]} ({len(reported[e])} games)")
    if not reported:
        emit("  -")

    emit("\n## Civ abilities a player can issue (manual/toggle), per race")
    per, seen = collections.defaultdict(collections.Counter), set()
    for (dj,) in db.execute("select details_json from base_data_entries where category='abilities'"):
        d = json.loads(dj)
        if d["attribName"] in seen or d.get("active") not in ("manual", "toggle"):
            continue
        seen.add(d["attribName"])
        for civ in d.get("civs", []):
            if civ in CODES:
                per[CODES[civ]][d["active"]] += 1
    for race in sorted(per):
        emit(f"  {race:18} manual={per[race]['manual']:3} toggle={per[race]['toggle']:3}")

    report = "\n".join(out) + "\n"
    os.makedirs(os.path.join(REPO, "data"), exist_ok=True)
    with open(os.path.join(REPO, "data", "civ_audit.txt"), "w", encoding="utf-8") as f:
        f.write(report)
    print(report)


if __name__ == "__main__":
    main()
