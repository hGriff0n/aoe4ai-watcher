"""Civ coverage audit: what the recorder does per civ, against official sources and recorded games.

Every blueprint base data gives a race is accounted for by a claim with the code that handles it:
a plugin slot, a mechanic, or a core rule of the recorder. One with none is UNACCOUNTED.

Sources: the civ plugin files (gamemod/aoe4ai2/assets/scar/civs/), loaded through lupa; the aoe4
MCP index (scripts/fetch-aoe4-db.sh) for base data, official HUD bindings and official SCAR reads;
and the game logs (gamestate.jsonl) under the runs dir. Writes data/civ_audit.txt and prints it,
and writes one page per plugin to docs/codemap/gamemod/aoe4ai2/civs/: what the plugin does and its
ledger, from the plugin and base data alone, so a page changes only when one of those does.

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
    # tag every hook the makers return with its kind, so the ledger can check it fits the blueprint
    kind_of = lua.execute("""
        local kinds = {}
        local spawner, booster, recheck = Civ_Spawner, Civ_Booster, Civ_RecheckTrait
        Civ_Spawner = function(k) local f = spawner(k); kinds[f] = "spawner"; return f end
        Civ_Booster = function(k) local f = booster(k); kinds[f] = "booster"; return f end
        Civ_RecheckTrait = function(t) local f = recheck(t); kinds[f] = "recheck " .. t; return f end
        kinds[Civ_BerryMill] = "recheck berry"
        return function(f) return kinds[f] or "custom" end
    """)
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
        "trait_flags": [(rule[1], sorted(k for k in table(rule[2]) if k != "keys")) for rule in items(p["traits"])],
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
    known = collections.defaultdict(dict)
    found = {}  # bp -> (category, races, effect properties, name)
    for cat, attr, dj in db.execute("select category, attrib_name, details_json from base_data_entries"):
        if not attr:
            continue
        d = json.loads(dj)
        races = {CODES[c] for c in d.get("civs", []) if c in CODES}
        known[SHARED][attr] = cat  # the common plugin may name any blueprint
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
    """The recorder's own rule for a blueprint, as (how, [refs]), or None. Units and buildings are
    polled whatever their blueprint; a landmark or wonder is not covered, since it can change the world
    around it (the recorder reports one with no hook, check_known). Every ability re-reads its
    executer, unless base data gives it an effect it can't name. A technology is covered when base
    data names every effect and each is a stat: none is recorded but hp and resources, read every
    tick. One with no effects base data names is not: what it does is only in its text."""
    if cat == "units":
        return "polled as its owner's squad", ["recorder.scar:poll_all"]
    if cat == "buildings" and not LANDMARK.search(bp):
        return "polled as its owner's building; its construction re-reads the owner", ["recorder.scar:poll_all", "recorder.scar:construction_complete"]
    if cat == "abilities" and not effects - STATS:
        return "re-reads its executer", ["recorder.scar:ability_executed"]
    if cat == "technologies" and effects and not effects - STATS:
        read = sorted(READ_EVERY_TICK[e] for e in effects & set(READ_EVERY_TICK))
        how = "stats only" + (f"; {', '.join(read)} read every tick" if read else ", none recorded")
        return how, ["recorder.scar:common_fields"] if "hp" in read else ["recorder.scar:read_resources"] if read else []
    return None


def line_of(path, text, definition=False):
    """The first line of path (from the repo) naming text, or None: its definition (a function, local
    or table key) when definition is set, else any whole-word mention."""
    pat = re.compile(rf"function {re.escape(text)}\b|\b{re.escape(text)}\s*=" if definition else rf"\b{re.escape(text)}\b")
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
    """What claims bp in plugins: a list of (by, how, [(path, line)])."""
    out = []
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        for slot in ("on_built", "on_upgrade"):
            if bp in p[slot]:
                out.append((slot, f"hook: {p[slot][bp]}", [(src, line_of(src, bp))]))
        if bp in p["veterancy"]:
            out.append(("veterancy", "re-reads its owner's blueprints", [(src, line_of(src, bp))]))
        if bp in p["none_needed"]:
            out.append(("none_needed", p["none_needed"][bp], [(src, line_of(src, bp))]))
        for m in p["mechanics"]:
            if any(matches(e, bp) for e in m["blueprints"]):
                keys = [w for k in m["keys"] for w in (readers(k, plugins) or [("key " + k, (src, None))])]
                out.append((f"mechanic: {m['name']}", m["how"], [(src, line_of(src, m["name"]))]
                            + [resolve(r) for r in m["by"]] + [w for _, w in keys]))
    return out


# a state-model key's civ suffix -> the races that have it; a key whose suffix carries _ha_ is the
# variants' alone
KEY_RACES = {"abb": ["abbasid", "abbasid_ha_01"], "byz": ["byzantine", "byzantine_ha_mac"],
             "chi": ["chinese", "chinese_ha_01"], "eng": ["english"], "fre": ["french", "french_ha_01"],
             "hre": ["hre", "hre_ha_01"], "jpn": ["japanese", "japanese_ha_sen"], "jin": ["jin_dynasty"],
             "lan": ["lancaster"], "mal": ["malian"], "mon": ["mongol", "mongol_ha_gol"], "ott": ["ottoman"],
             "rus": ["rus"], "sul": ["sultanate", "sultanate_ha_tug"], "tem": ["templar"]}


def key_races(key):
    """The races a state-model key's civ suffix names, or None when it has none."""
    m = re.search(CIV_SUFFIX, key)
    if not m:
        return None
    return [r for r in KEY_RACES[m.group(1)] if "_ha" in r] if m.group(2) else KEY_RACES[m.group(1)]


def readers(key, plugins):
    """What reads a state-model key in plugins: a list of (by, (path, line)), a player_keys entry or a
    traits rule's keys."""
    out = []
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        if key in p["player_keys"]:
            out.append(("player_keys", (src, line_of(src, key))))
        out.extend((f"trait `{pat}`", (src, line_of(src, key))) for pat, keys in p["traits"] if key in keys)
    return out


def key_ledger(race, own, mine, plugins, official):
    """Rows (verdict, key, bound by, read by, where) for the state-model keys of race: those whose
    civ suffix names it, and those its own plugins read. Shared (SHARED) also takes every official
    key with no suffix that no plugin reads, so no key is left off every page. official: key -> where
    the official HUD or SCAR binds it."""
    keys = {k for k in official if race in (key_races(k) or ())}
    keys |= {k for p in own for k in p["player_keys"]} | {k for p in own for _, ks in p["traits"] for k in ks}
    if race == SHARED:
        keys |= {k for k in official if key_races(k) is None and not readers(k, plugins.values())}
    rows = []
    for k in sorted(keys):
        found = readers(k, mine)
        bound = official.get(k, "plugin only")
        if not found:
            rows.append(("UNACCOUNTED", k, bound, "-", []))
        else:
            rows.append(("ok" if all(line for _, (_, line) in found) else "BROKEN", k, bound,
                         ", ".join(by for by, _ in found), [w for _, w in found]))
    rows.sort(key=lambda r: (r[0] == "ok", r[1]))
    return rows


def ledger_row(bp, cat, effects, plugins, in_base):
    """(verdict, by, how, where) for one blueprint. UNACCOUNTED: nothing claims it; BROKEN: a claim
    whose code reference doesn't resolve, or a plugin naming a blueprint base data doesn't give the race;
    else the first claim, a plugin's before the recorder's own rule."""
    found = claims(bp, plugins)
    rule = core(cat, bp, effects)
    if rule:
        found.append(("core", rule[0], [resolve(r) for r in rule[1]]))
    if not found:
        return "UNACCOUNTED", "-", "base data effects: " + (", ".join(sorted(effects)) or "none"), []
    by, how, where = found[0]
    if not in_base:
        return "BROKEN", by, "not in base data for this race", where
    if any(line is None for _, line in where):
        return "BROKEN", by, how + " (a code reference doesn't resolve)", where
    return "ok", by, how, where


PAGES = os.path.join(REPO, "docs", "codemap", "gamemod", "aoe4ai2", "civs")
TITLES = {"hre": "HRE", "jeanne_darc": "Jeanne d'Arc", "order_of_the_dragon": "Order of the Dragon"}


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
    """One markdown page per plugin under PAGES."""
    os.makedirs(PAGES, exist_ok=True)
    for name, p in sorted(plugins.items()):
        src = f"gamemod/aoe4ai2/assets/scar/civs/{name}.scar"
        why = comments(os.path.join(REPO, src))
        races = ", ".join(f"`{r}`" for r in p["races"]) if p["races"] else "every race"
        lines = [f"# {TITLES.get(name, name.replace('_', ' ').title())} ({races})", "",
                 f"Written by the [civ audit](../../../scripts/civ-audit.md) from [`{name}.scar`](../../../../../{src})"
                 " and base data; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).", ""]

        def table(title, head, rows):
            if rows:
                lines.extend([f"## {title}", "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)])
                lines.extend("| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows)
                lines.append("")

        table("Player keys", ["Key", "Kind"], [(f"`{k}`", v) for k, v in sorted(p["player_keys"].items())])
        table("Currencies", ["Key"], [(f"`{k}`",) for k in sorted(p["currencies"])])
        table("Traits", ["Blueprint pattern", "Traits", "Item keys"],
              [(f"`{pat}`", ", ".join(flags) or "-", ", ".join(f"`{k}`" for k in sorted(keys)) or "-")
               for (pat, keys), (_, flags) in zip(p["traits"], p["trait_flags"])])
        hooks, last = [], None
        for slot in ("on_built", "on_upgrade"):
            for bp, kind in sorted(p[slot].items()):
                note = why.get(bp, "")
                hooks.append((slot, f"`{bp}`", kind, "as above" if note and note == last else note))
                last = note
        table("Hooks", ["Event", "Blueprint", "Hook", "Why"], hooks)
        table("Mechanics", ["Mechanic", "How", "Blueprints", "Code"],
              [(m["name"], m["how"], ", ".join(f"`{e}`" for e in m["blueprints"]), ", ".join(m["by"]) or "-") for m in p["mechanics"]])
        table("Nothing to record (`none_needed`)", ["Blueprint", "Why"], [(f"`{bp}`", n) for bp, n in sorted(p["none_needed"].items())])
        if p["veterancy"]:
            lines += ["## Veterancy", "", f"{len(p['veterancy'])} upgrades re-read their owner's blueprints: "
                      + ", ".join(f"`{u}`" for u in sorted(p["veterancy"])) + ".", ""]
        if name in ledgers:
            summary, rows, vet, keys = ledgers[name]
            lines += ["## Ledger", "", ("Every blueprint at least half the races share" if p["races"] is None else "Every blueprint base data gives this race and fewer than half the races")
                      + f", and what handles it: {summary}. `core` is the recorder's own rule for the category;"
                      " the rules and verdicts are in [civ-audit.md](../../../scripts/civ-audit.md).", ""]
            table("Blueprints", ["Verdict", "Category", "Blueprint", "Name", "Handled by", "How", "Code"],
                  [(v, c, f"`{bp}`" if bp != "-" else "-", n, by, how, ", ".join(link(w) for w in where) or "-")
                   for v, c, bp, n, by, how, where in rows])
            table("State-model keys", ["Verdict", "Key", "Bound by", "Read by", "Code"],
                  [(v, f"`{k}`", bound, by, ", ".join(link(w) for w in where) or "-") for v, k, bound, by, where in keys])
            table("Veterancy mismatches", ["What", "Upgrade"], [(w, f"`{u}`") for w, u in vet])
        with open(os.path.join(PAGES, f"{name}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines).rstrip() + "\n")


def main():
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    plugins = load_plugins()
    specific, veterancy, known = base_data(db)
    races = sorted(set(CODES.values()))

    hud, scar = official_keys(db)
    official = {k: ", ".join(sorted(v)) for k, v in hud.items()} | {k: v for k, v in scar.items() if k not in hud}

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

    emit("\n## Coverage ledger: every blueprint and state-model key of each race, and what handles it")
    emit("(UNACCOUNTED: nothing claims it; BROKEN: a claim whose code doesn't resolve, a plugin naming a")
    emit(" blueprint base data doesn't give the race, or a mechanic claiming none; ok rows are on the civ pages)")
    ledgers = {}  # plugin name -> (claim counts, rows, veterancy mismatches, key rows)
    for race in races + [SHARED]:
        mine = for_race(plugins, race)
        own = [p for p in mine if (p["races"] is None) == (race == SHARED)]
        listed = {u for p in mine for u in p["veterancy"]}
        bps = dict(specific.get(race, {}))
        named = {bp for p in own for slot in ("on_built", "on_upgrade", "none_needed") for bp in p[slot]}
        named |= {e for p in own for m in p["mechanics"] for e in m["blueprints"] if not e.startswith("^")}
        for bp in named - set(bps) - veterancy.get(race, set()):
            bps[bp] = (known.get(race, {}).get(bp, "-"), set(), "")
        counts, rows = collections.Counter(), []
        for bp, (cat, effects, name) in sorted(bps.items()):
            verdict, by, how, where = ledger_row(bp, cat, effects, mine, bp in known.get(race, {}))
            counts[by.split(":")[0] if verdict == "ok" else verdict] += 1
            rows.append((verdict, cat, bp, name, by, how, where))
        for p in own:
            for m in p["mechanics"]:
                if not any(matches(e, bp) for e in m["blueprints"] for bp in bps):
                    counts["BROKEN"] += 1
                    rows.append(("BROKEN", "-", "-", "", f"mechanic: {m['name']}", "claims no blueprint of this race", []))
        rows.sort(key=lambda r: (r[0] == "ok", r[1], r[2]))
        vet = [("veterancy missing from the plugin", u) for u in sorted(veterancy.get(race, set()) - listed)]
        vet += [("veterancy not in base data", u) for u in sorted(listed - veterancy.get(race, set()))]
        keys = key_ledger(race, own, mine, plugins, official)
        for v, *_ in keys:
            counts["key " + v] += 1
        summary = ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        emit(f"  {race}: {summary}")
        out.extend(f"    {v:12} {'key':13} {k}  [{bound}]" for v, k, bound, _, _ in keys if v != "ok")
        out.extend(f"    {v:12} {cat:13} {bp}  [{how if by == '-' else by + ': ' + how}]" for v, cat, bp, _, by, how, _ in rows if v != "ok")
        out.extend(f"    {what:34} {u}" for what, u in vet)
        for p in own:
            ledgers[p["name"]] = (summary, rows, vet, keys)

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
