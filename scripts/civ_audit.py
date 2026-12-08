"""Civ coverage audit: what the recorder does per civ, against official sources and recorded games.

Every blueprint base data gives a race is accounted for by a claim with the code that handles it:
a plugin slot, a mechanic, or a core rule of the recorder. One with none is UNACCOUNTED.

Sources: the civ plugin files (gamemod/aoe4ai2/assets/scar/civs/), loaded through lupa; the aoe4
MCP index (scripts/fetch-aoe4-db.sh) for base data;
and the game logs (gamestate.jsonl) under the runs dir. Writes data/civ_audit.txt and prints it,
and writes one page per plugin to docs/codemap/gamemod/aoe4ai2/civs/: each race's
ledger, from the plugin and base data alone, so a page changes only when one of those does.

    uv run --project modtest-framework python -I scripts/civ_audit.py [runs dir]
"""
import collections
import functools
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
# resources the recorder sends for every civ; anything else seen in a game is a civ resource or key
BASE_FIELDS = {"food", "wood", "gold", "stone"}

out = []
emit = out.append
lua = lua53.LuaRuntime()


def load_plugins():
    """name -> plugin as plain Python: races (None for every race), player_keys, currencies, traits
    [(pattern, keys)], veterancy, on_built, on_upgrade, none_needed, mechanics. Runs civs/civ.scar as the
    mod does, with import reading from the mod folder and Civ_Register capturing each plugin."""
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
    # tag every hook a maker returns with the maker and its argument, so the ledger groups hooks by
    # the code they run; a hook no maker made is custom
    made = lua.execute("""
        local made = {}
        for _, name in ipairs({"Civ_Spawner", "Civ_Booster", "Civ_RecheckTrait"}) do
            local maker = _G[name]
            _G[name] = function(k) local f = maker(k); made[f] = {name, k}; return f end
        end
        made[Civ_BerryMill] = {"Civ_BerryMill"}
        return made
    """)

    def kind_of(f):
        m = made[f]
        if m is None:
            return ("custom", "", [])
        arg = m[2]
        if lua53.lua_type(arg) == "table":
            covers = list(arg["covers"].values()) if arg["covers"] is not None else []
            return (m[1], ", ".join(f"{k}={v}" for k, v in sorted(arg.items()) if k != "covers"), covers)
        return (m[1], "" if arg is None else str(arg), [])
    lua.globals()["Civ_RegisterAll"]()

    def table(t):
        return dict(t.items()) if t is not None else {}

    def items(t):
        return list(t.values()) if t is not None else []

    return {name: {
        "name": name,
        "races": items(p["races"]) if p["races"] is not None else None,
        "player_keys": table(p["player_keys"]),
        "currencies": set(table(p["currencies"])),
        "traits": [(rule[1], set(table(rule[2]["keys"]))) for rule in items(p["traits"])],
        "veterancy": set(items(p["veterancy"])),
        "on_built": {bp: kind_of(f) for bp, f in table(p["on_built"]).items()},
        "on_upgrade": {bp: kind_of(f) for bp, f in table(p["on_upgrade"]).items()},
        "none_needed": table(p["none_needed"]),
        "mechanics": [{"name": m["name"], "how": m["how"], "blueprints": items(m["blueprints"]), "by": items(m["by"]),
                       "keys": items(m["keys"])}
                      for m in items(p["mechanics"])],
    } for name, p in plugins.items()}


def for_race(plugins, race):
    """The plugins that apply to race, its own and those for every race."""
    return [p for p in plugins.values() if p["races"] is None or race in p["races"]]


# the ledger key of blueprints shared by at least half the races: the common plugin's
SHARED = "*"


def base_data(db):
    """race -> its blueprints, as bp -> (category, effects, name), race -> veterancy upgrades, and
    race -> every blueprint base data gives it, as bp -> category. A blueprint at least half the races
    share, such as the town bell, is shared content, under SHARED. Base data can list a blueprint in
    several entries, so its races are those of all of them. Race counts split cleanly: a civ and its
    variants share at most 5 races, shared content 13 or more; a civ suffix would miss the civ's
    blueprints that have none (golden_age_tier_1) and keep shared ones that do."""
    specific, veterancy = collections.defaultdict(dict), collections.defaultdict(set)
    known, names = collections.defaultdict(dict), {}
    found = {}  # bp -> (category, races, effect properties, name)
    for cat, attr, dj in db.execute("select category, attrib_name, details_json from base_data_entries"):
        if not attr:
            continue
        d = json.loads(dj)
        races = {CODES[c] for c in d.get("civs", []) if c in CODES}
        known[SHARED][attr] = cat  # the common plugin may name any blueprint
        names.setdefault(attr, d.get("name") or "")
        for race in races:
            known[race][attr] = cat
        if VETERANCY.search(attr) and (cat == "upgrades" or (cat == "technologies" and VETERANCY_TECH.search(d.get("name") or ""))):
            for race in races:
                veterancy[race].add(attr)
        elif races:
            old = found.get(attr, (cat, set(), set(), d.get("name") or ""))
            found[attr] = (old[0], old[1] | races, old[2] | {str(e.get("property")) for e in d.get("effects") or []}, old[3])
    for attr, (cat, races, effects, name) in found.items():
        for race in races if len(races) < len(set(CODES.values())) / 2 else [SHARED]:
            specific[race][attr] = (cat, effects, name)
    return specific, veterancy, known, names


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


###
# Claims: what handles each blueprint, and where
###

SCAR = "gamemod/aoe4ai2/assets/scar/"
# base-data effect properties of what the recorder reads every tick; the rest of STATS it doesn't record
READ_EVERY_TICK = {"hitpoints": "hp", "goldGeneration": "resources"}
STATS = set(READ_EVERY_TICK) | {
    "areaOfEffect", "attackSpeed", "berryGatherRate", "buildTime", "burst", "carryCapacity", "farmGatherRate",
    "fireArmor", "fireAttack", "foodCost", "foodGatherRate", "goldCost", "goldGatherRate", "healingRate",
    "huntCarryCapacity", "huntGatherRate", "lineOfSight", "maxRange", "meleeArmor", "meleeAttack", "moveSpeed",
    "productionSpeed", "rangedArmor", "rangedAttack", "repairRate", "researchSpeed", "siegeAttack",
    "stoneGatherRate", "woodCost", "woodGatherRate"}
LANDMARK = re.compile(r"landmark|wonder")


def core(cat, bp, effects):
    """The recorder's own rule for a blueprint, as (section, details), or None (SECTIONS says what each
    does). A landmark or wonder gets none, since it can change the world around it (the recorder
    reports one with no hook, check_known); nor does an ability with an effect base data can't name,
    or a technology with no effects base data names: what it does is only in its text."""
    if cat == "units":
        return "core: units", ""
    if cat == "buildings" and not LANDMARK.search(bp):
        return "core: buildings", ""
    if cat == "abilities" and not effects - STATS:
        return "core: abilities", ""
    if cat == "technologies" and effects and not effects - STATS:
        return "core: stats", ", ".join(sorted(effects))
    return None


# section -> (title, what its code does, the code). Hook makers take theirs from the comment above
# them in civ.scar (section_text)
SECTIONS = {
    "UNACCOUNTED": ("Unaccounted", "Nothing in the mod claims these: a plugin slot, a mechanic or a core rule must. Details are base data's effects.", []),
    "BROKEN": ("Broken claims", "A claim whose code doesn't resolve, a plugin naming a blueprint base data doesn't give this race, or a mechanic claiming nothing.", []),
    "Civ_RecheckTrait": ("Hooks: re-read nodes by trait", None, ["civs/civ.scar:Civ_RecheckTrait"]),
    "Civ_BerryMill": ("Hooks: berry mills", None, ["civs/civ.scar:Civ_BerryMill"]),
    "Civ_Spawner": ("Hooks: spawners", None, ["civs/civ.scar:Civ_Spawner"]),
    "Civ_Booster": ("Hooks: boosters", None, ["civs/civ.scar:Civ_Booster"]),
    "custom": ("Hooks: custom", "Each runs its own function, at the entry.", []),
    "veterancy": ("Veterancy", "Every `veterancy` entry becomes an `on_upgrade` hook (`load_plugins`) that re-reads every blueprint of the upgrade's owner for a few ticks.",
                  ["recorder.scar:reread_owner_hook", "recorder.scar:load_plugins"]),
    "none_needed": ("Nothing to record", "Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`check_known`).", ["recorder.scar:check_known"]),
    "core: units": ("Core: units", "Every player's squads are read in full every tick.", ["recorder.scar:poll_all"]),
    "core: buildings": ("Core: buildings", "Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to hooks.",
                        ["recorder.scar:poll_all", "recorder.scar:construction_complete"]),
    "core: abilities": ("Core: abilities", "Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name are left to plugins.", ["recorder.scar:ability_executed"]),
    "core: stats": ("Core: stat technologies", "Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded. Details are the effects.",
                    ["recorder.scar:common_fields", "recorder.scar:read_resources"]),
}
ORDER = list(SECTIONS)


@functools.cache
def section_text(maker):
    """The comment above a hook maker in civ.scar, the ponytail note left out."""
    path = SCAR + "civs/civ.scar"
    with open(os.path.join(REPO, path), encoding="utf-8") as f:
        lines = f.read().splitlines()
    n = line_of(path, maker, definition=True) - 1
    text = []
    while n > 0 and lines[n - 1].startswith("--"):
        n -= 1
        text.insert(0, lines[n][2:].strip())
    return " ".join(text).split(" ponytail:")[0]


def line_of(path, text, definition=False):
    """The first line of path (from the repo) naming text, or None: its definition (a function, local
    or table key) when definition is set, else any whole-word mention."""
    pat = re.compile(rf"function {re.escape(text)}\b|\b{re.escape(text)}\s*=" if definition else rf"(?<!\w){re.escape(text)}(?!\w)")
    with open(os.path.join(REPO, path), encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if pat.search(line):
                return n
    return None


def resolve(ref):
    """A mechanic's or core rule's "<file under scar/>:<symbol>" as (path, line), line None when the
    file doesn't define the symbol."""
    file, _, symbol = ref.partition(":")
    path = SCAR + file
    return path, line_of(path, symbol, definition=True) if os.path.exists(os.path.join(REPO, path)) else None


def matches(entry, bp):
    """A mechanic's blueprint entry against bp: a Lua pattern when it starts with ^, as the recorder
    reads it, else the exact name."""
    return lua.globals().string.find(bp, entry) is not None if entry.startswith("^") else entry == bp


def claims(bp, plugins):
    """What claims bp in plugins: a list of (section, details, (path, line) of the entry, [(path, line)]
    of other code the claim names)."""
    out = []
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        why = comments(os.path.join(REPO, src))
        for slot in ("on_built", "on_upgrade"):
            for hooked, (maker, arg, covers) in p[slot].items():
                note = slot + (f" `{arg}`" if arg else "") + (f": {why[hooked]}" if why.get(hooked) else "")
                if hooked == bp:
                    out.append((maker, note, (src, line_of(src, bp)), []))
                elif bp in covers:
                    out.append((maker, f"covered by the {slot} hook of `{hooked}`", (src, line_of(src, hooked)), []))
        if bp in p["veterancy"]:
            out.append(("veterancy", "", (src, line_of(src, bp)), []))
        if bp in p["none_needed"]:
            out.append(("none_needed", p["none_needed"][bp], (src, line_of(src, bp)), []))
        for m in p["mechanics"]:
            if any(matches(e, bp) for e in m["blueprints"]):
                keys = [w for k in m["keys"] for _, w in (readers(k, plugins) or [("", (src, None))])]
                out.append((f"mechanic: {m['name']}", "", (src, line_of(src, m["name"])), [resolve(r) for r in m["by"]] + keys))
    return out


def readers(key, plugins):
    """What reads a state-model key in plugins: a list of (by, (path, line)), a player_keys entry or a
    traits rule's keys."""
    out = []
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        if key in p["player_keys"]:
            out.append(("player_keys", (src, line_of(src, key))))
        out.extend((f"trait `{pat}`", (src, line_of(src, f'"{pat}"'))) for pat, keys in p["traits"] if key in keys)
    return out


def ledger_row(bp, cat, effects, plugins, in_base):
    """(section, details, entry) for one blueprint: the first claim, a plugin's before the recorder's
    own rule; UNACCOUNTED when nothing claims it; BROKEN when a plugin names a blueprint base data
    doesn't give the race, or the claim names code that doesn't resolve."""
    found = claims(bp, plugins)
    rule = core(cat, bp, effects)
    if rule:
        found.append((rule[0], rule[1], None, []))
    if not found:
        return "UNACCOUNTED", ", ".join(sorted(effects)) or "none", None
    section, details, entry, code = found[0]
    if not in_base:
        return "BROKEN", f"{section}: not in base data for this race", entry
    if any(line is None for _, line in code + ([entry] if entry else [])):
        return "BROKEN", f"{section}: a code reference doesn't resolve", entry
    return section, details, entry


PAGES = os.path.join(REPO, "docs", "codemap", "gamemod", "aoe4ai2", "civs")
TITLES = {"hre": "HRE", "jeanne_darc": "Jeanne d'Arc", "order_of_the_dragon": "Order of the Dragon"}


@functools.cache
def comments(path):
    """blueprint -> the comment above its entry in a plugin file; an entry with none takes the one
    above the entries before it in the same table, or above the table, as a comment over a group reads."""
    found, pending, current = {}, [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text.startswith("--"):
                pending.append(text[2:].strip())
            elif m := re.match(r"(\w+)\s*=\s*(.*)", text):
                if m.group(2) == "{":
                    current = " ".join(pending) or None  # a slot opens: its comment covers its entries
                elif pending:
                    current = " ".join(pending)
                if current and m.group(2) != "{":
                    found[m.group(1)] = current
                pending = []
            elif text.startswith("}"):
                current, pending = None, []
    return found


def link(where):
    """A markdown link from a civ page to a (path, line) of the mod."""
    path, line = where
    return f"[{path.rsplit('/', 1)[1]}:{line}](../../../../../{path}#L{line})" if line else f"`{path}` (not found)"


def write_pages(plugins, ledgers):
    """One markdown page per plugin under PAGES: its race's ledger, one subsection per handler."""
    os.makedirs(PAGES, exist_ok=True)
    mechanics = {f"mechanic: {m['name']}": m for p in plugins.values() for m in p["mechanics"]}
    for name, p in sorted(plugins.items()):
        src = f"gamemod/aoe4ai2/assets/scar/civs/{name}.scar"
        races = ", ".join(f"`{r}`" for r in p["races"]) if p["races"] else "every race"
        lines = [f"# {TITLES.get(name, name.replace('_', ' ').title())} ({races})", "",
                 f"Written by the [civ audit](../../../scripts/civ-audit.md) from [`{name}.scar`](../../../../../{src})"
                 " and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).", ""]
        if name in ledgers:
            summary, rows = ledgers[name]
            lines += [("Every blueprint at least half the races share" if p["races"] is None else "Every blueprint base data gives this race and fewer than half the races")
                      + f", under the code that handles it: {summary}.", ""]
            by_section = collections.defaultdict(list)
            for section, bp, cat, n, details, entry in rows:
                by_section[section].append((bp, cat, n, details, entry))
            for section in sorted(by_section, key=lambda k: ORDER.index(k) if k in ORDER else ORDER.index("veterancy")):
                if section in mechanics:
                    m = mechanics[section]
                    title, text, refs = section.replace("mechanic: ", "Mechanic: "), m["how"], m["by"]
                else:
                    title, text, refs = SECTIONS[section]
                    text = text or section_text(section)
                code = ", ".join(link(resolve(r)) for r in refs)
                lines += [f"## {title}", "", text.rstrip(".") + "." + (f" Code: {code}." if code else ""), ""]
                entries = by_section[section]
                cols = [("Blueprint", lambda r: f"`{r[0]}`" if r[0] != "-" else "-"), ("Category", lambda r: r[1]), ("Name", lambda r: r[2])]
                if any(r[3] for r in entries):
                    cols.append(("Details" if section != "UNACCOUNTED" else "Base data effects", lambda r: r[3]))
                if any(r[4] for r in entries):
                    cols.append(("Entry", lambda r: link(r[4]) if r[4] else "-"))
                lines += ["| " + " | ".join(c for c, _ in cols) + " |", "|" + "---|" * len(cols)]
                last = None
                for r in entries:
                    cells = [str(f(r)).replace("|", "\\|").replace("\n", " ") for _, f in cols]
                    if len(cols) > 3 and cols[3][0] == "Details":
                        cells[3], last = ("as above" if r[3] and r[3] == last else cells[3]), r[3]
                    lines.append("| " + " | ".join(cells) + " |")
                lines.append("")
        with open(os.path.join(PAGES, f"{name}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines).rstrip() + "\n")


def main():
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    plugins = load_plugins()
    specific, veterancy, known, names = base_data(db)
    races = sorted(set(CODES.values()))

    emit("## Plugin keys per race against the newest game log played as that race")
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

    emit("\n## Coverage ledger: every blueprint of each race, and what handles it")
    emit("(UNACCOUNTED: nothing claims it; BROKEN: a claim whose code doesn't resolve, a plugin naming a")
    emit(" blueprint base data doesn't give the race, or a mechanic claiming none; ok rows are on the civ pages)")
    ledgers = {}  # plugin name -> (section counts, rows)
    for race in races + [SHARED]:
        mine = for_race(plugins, race)
        own = [p for p in mine if (p["races"] is None) == (race == SHARED)]
        bps = dict(specific.get(race, {}))
        named = {bp for p in own for slot in ("on_built", "on_upgrade", "none_needed") for bp in p[slot]}
        named |= {u for p in own for u in p["veterancy"]} | veterancy.get(race, set())
        named |= {e for p in own for m in p["mechanics"] for e in m["blueprints"] if not e.startswith("^")}
        for bp in named - set(bps):
            bps[bp] = (known.get(race, {}).get(bp, "-"), set(), names.get(bp, ""))
        counts, rows = collections.Counter(), []
        for bp, (cat, effects, name) in sorted(bps.items()):
            section, details, entry = ledger_row(bp, cat, effects, mine, bp in known.get(race, {}))
            rows.append((section, bp, cat, name, details, entry))
        for p in own:
            for m in p["mechanics"]:
                if not any(matches(e, bp) for e in m["blueprints"] for bp in bps):
                    rows.append(("BROKEN", "-", "-", "", f"mechanic: {m['name']} claims no blueprint of this race", None))
        counts.update(r[0] for r in rows)
        summary = ", ".join(f"{SECTIONS[k][0] if k in SECTIONS else k} {v}"
                            for k, v in sorted(counts.items(), key=lambda kv: ORDER.index(kv[0]) if kv[0] in ORDER else ORDER.index("veterancy")))
        emit(f"  {race}: {summary}")
        out.extend(f"    {s:12} {cat:15} {bp}  [{details}]" for s, bp, cat, _, details, _ in rows if s in ("UNACCOUNTED", "BROKEN"))
        for p in own:
            ledgers[p["name"]] = (summary, rows)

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

    write_pages(plugins, ledgers)
    report = "\n".join(out) + "\n"
    os.makedirs(os.path.join(REPO, "data"), exist_ok=True)
    with open(os.path.join(REPO, "data", "civ_audit.txt"), "w", encoding="utf-8") as f:
        f.write(report)
    print(report)


if __name__ == "__main__":
    main()
