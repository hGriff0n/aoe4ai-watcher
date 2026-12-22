"""Civ coverage audit: what the recorder does per civ, against official sources and recorded games.

Every blueprint base data gives a race is accounted for by a claim with the code that handles it:
a plugin slot, a mechanic, or a core rule of the recorder. One with none is UNACCOUNTED.

Sources: the civ plugin files (gamemod/aoe4ai2/assets/scar/civs/), loaded through lupa; the aoe4
MCP index (scripts/fetch-aoe4-db.sh) for base data and official HUD bindings; and the game logs
(gamestate.jsonl) under the runs dirs. What needs coverage comes from game data only, what covers it
from the code only; game logs only say when an item was last seen in a game. Writes
data/civ_audit.txt and prints it, and writes one page per plugin to
docs/codemap/gamemod/aoe4ai2/civs/: its race's ledger.

    uv run --project modtest-framework python -I scripts/civ_audit.py [runs dir ...]
"""
import collections
import dataclasses
import functools
import json
import os
import re
import sqlite3
import sys

import lupa.lua53 as lua53

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(REPO, "gamemod", "aoe4ai2", "assets", "scar")
# runs dirs to read game logs from: each folder of Agent traces, such as another repo's data/runs
RUNS = sys.argv[1:] or [os.path.join(REPO, "data", "runs")]
DB = os.path.expanduser("~/.aoe4-mcp/index.sanitized.sqlite3")
# base-data civ code -> Player_GetRaceName; codes left out are campaign or other modes' civs
CODES = {"ab": "abbasid", "ay": "abbasid_ha_01", "by": "byzantine", "macedonian": "byzantine_ha_mac",
         "ch": "chinese", "zx": "chinese_ha_01", "en": "english", "fr": "french", "je": "french_ha_01",
         "hr": "hre", "od": "hre_ha_01", "ja": "japanese", "daimyo": "japanese_ha_sen", "jin": "jin_dynasty",
         "hl": "lancaster", "ma": "malian", "mo": "mongol", "horde": "mongol_ha_gol", "ot": "ottoman",
         "ru": "rus", "de": "sultanate", "tughlaq": "sultanate_ha_tug", "kt": "templar"}
# the recorder's veterancy shape (recorder.scar _CheckKnown), and the technologies of that shape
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
        "trait_flags": {rule[1]: sorted(k for k in table(rule[2]) if k != "keys") for rule in items(p["traits"])},
        "veterancy": set(items(p["veterancy"])),
        "on_built": {bp: kind_of(f) for bp, f in table(p["on_built"]).items()},
        "on_upgrade": {bp: kind_of(f) for bp, f in table(p["on_upgrade"]).items()},
        "none_needed": table(p["none_needed"]),
        "mechanics": [{"name": m["name"], "how": m["how"], "blueprints": items(m["blueprints"]), "by": items(m["by"]),
                       "keys": items(m["keys"])}
                      for m in items(p["mechanics"])],
        "parts": {bp: [(e[1], e[2]) for e in items(entries)] for bp, entries in table(p["parts"]).items()},
    } for name, p in plugins.items()}


def for_race(plugins, race):
    """The plugins that apply to race, its own and those for every race."""
    return [p for p in plugins.values() if p["races"] is None or race in p["races"]]


# the ledger key of blueprints shared by at least half the races: the common plugin's
SHARED = "*"


@dataclasses.dataclass
class Item:
    """What base data says about one blueprint, merged over all its entries."""
    cat: str
    name: str = ""
    description: str = ""
    effects: set = dataclasses.field(default_factory=set)
    influences: list = dataclasses.field(default_factory=list)
    carriers: set = dataclasses.field(default_factory=set)  # for an ability or upgrade: the blueprints that have it, any race's
    parts: list = dataclasses.field(default_factory=list)  # its description's sentences, each a behavior to cover


def clean(text):
    """A base-data text on one line, or "" when base data has none."""
    text = " ".join((text or "").split())
    return "" if text.startswith("(translation not found)") else text


def sentences(text):
    """A base-data description's sentences and bullet lines, each one behavior to cover."""
    out = []
    for part in re.split(r"(?<=[.!?])\s+|\n+", text or ""):
        part = " ".join(part.lstrip("+-• ").split())
        if part:
            out.append(part)
    return out


def base_data(db):
    """race -> its blueprints, as bp -> Item; race -> veterancy upgrades; race -> every blueprint base
    data gives it, as bp -> category; and bp -> Item for every blueprint. A blueprint at least half the
    races share, such as the town bell, is shared content, under SHARED. Base data can list a blueprint
    in several entries, so its races are those of all of them. Race counts split cleanly: a civ and its
    variants share at most 5 races, shared content 13 or more; a civ suffix would miss the civ's
    blueprints that have none (golden_age_tier_1) and keep shared ones that do. An ability's carriers
    are the units that list it in `abilities` and the entries its `producedBy` names by base ID."""
    specific, veterancy = collections.defaultdict(dict), collections.defaultdict(set)
    known, items, races_of = collections.defaultdict(dict), {}, collections.defaultdict(set)
    by_base, has, made_by = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
    for cat, attr, dj in db.execute("select category, attrib_name, details_json from base_data_entries"):
        if not attr:
            continue
        d = json.loads(dj)
        races = {CODES[c] for c in d.get("civs", []) if c in CODES}
        known[SHARED][attr] = cat  # the common plugin may name any blueprint
        for race in races:
            known[race][attr] = cat
        item = items.setdefault(attr, Item(cat))
        item.name = item.name or clean(d.get("name"))
        if not item.description and clean(d.get("description")):
            item.description = clean(d.get("description"))
            item.parts = sentences(d.get("description"))
        item.effects |= {str(e.get("property")) for e in d.get("effects") or []}
        item.influences += [i for i in (clean(i) for i in d.get("influences") or []) if i and i not in item.influences]
        by_base[d.get("baseId")].add(attr)
        for ability in d.get("abilities") or []:
            has[ability].add(attr)
        made_by[attr].update(d.get("producedBy") or [])
        if VETERANCY.search(attr) and (cat == "upgrades" or (cat == "technologies" and VETERANCY_TECH.search(d.get("name") or ""))):
            for race in races:
                veterancy[race].add(attr)
        elif races:
            races_of[attr] |= races
    for attr, item in items.items():
        if item.cat in ("abilities", "upgrades"):
            item.carriers = has[attr] | {c for base in made_by[attr] for c in by_base[base]}
    for attr, races in races_of.items():
        for race in races if len(races) < len(set(CODES.values())) / 2 else [SHARED]:
            specific[race][attr] = items[attr]
    return specific, veterancy, known, items


def hud_keys(db):
    """The keys official XAML binds on an `Entity` or `Leader` state model: the only per-item keys
    official code names, with no word on which blueprint carries them."""
    keys = set()
    for (sn,) in db.execute("select snippet from code_records where source_set='official_ui' and snippet like '%StateModel.%'"):
        keys.update(k for owner, k in re.findall(r"(\w+)\.StateModel\.\w+\[(\w+)\]", sn) if owner in ("Entity", "Leader"))
    return keys


# words too common in blueprint names to tie a HUD key to a landmark
STOP = {"building", "landmark", "wonder", "control", "unit", "count", "level", "total", "with", "from", "the"}


def words(text):
    return {w for w in re.split(r"[^a-z]+", text.lower()) if len(w) >= 4 and w not in STOP}


def evidence(bp, item, hud):
    """What in game data decides a landmark: its influences and effects, and the HUD keys sharing a
    word with its name or blueprint."""
    mine = words(item.name) | words(bp)
    keys = sorted(k for k in hud if words(k) & mine)
    return "; ".join(x for x in (
        "influences: " + " / ".join(item.influences) if item.influences else "no influences",
        "effects: " + ", ".join(sorted(item.effects)) if item.effects else "no effects",
        "HUD keys sharing a word: " + ", ".join(f"`{k}`" for k in keys) if keys else "no HUD key shares a word")
        if x)


BP = re.compile(r'"(?:bp|blueprint)": "([^"]+)"')


def read_log(path):
    """One game log: (races by player ID, local player ID, the local player's resources and
    progress-bar keys, the state-model keys on items it owns, the "unknown ..." errors, and every
    blueprint in it: an item's, or an event's such as an ability or upgrade)."""
    races, player, items, unknown, seen = {}, set(), set(), set(), set()
    owners = {}  # item ID -> owner; a merge patch sends owner only at first sight
    me, lobby = None, True
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                snap = json.loads(line)
            except ValueError:
                continue
            if any(key.startswith("$") for key in snap):
                continue  # the trace's header and config lines
            if lobby:
                me, lobby = snap.get("local_player"), False
                continue
            seen.update(BP.findall(line))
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
    return races, me, player, items, unknown, seen


def game_logs():
    """game -> read_log, newest first; a game is its trace folder's date/time."""
    logs = []
    for runs in RUNS:
        for root, _, files in os.walk(runs):
            if "gamestate.jsonl" in files:
                path = os.path.join(root, "gamestate.jsonl")
                logs.append(("/".join(os.path.relpath(path, runs).replace(os.sep, "/").split("/")[:2]), path))
    games = {}
    for game, path in sorted(logs, reverse=True):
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
EVENT = {"on_built": "GE_ConstructionComplete", "on_upgrade": "GE_UpgradeComplete"}


def code(name):
    return f"recorder.scar:{name}"


def stats_clause(effects):
    """What the recorder does with stat effects: hp and resources are read every tick, the rest isn't recorded."""
    read = sorted(READ_EVERY_TICK[e] for e in effects & set(READ_EVERY_TICK))
    named = ", ".join(sorted(effects))
    return f"changes only stats ({named})" + (f"; {' and '.join(read)} are read every tick" if read else ", none of which is recorded")


def core(bp, item, carried):
    """The recorder's own rule for a blueprint, as (section, coverage, [refs]), or None. A landmark or
    wonder gets none, since it can change the world around it (the recorder reports one with no hook,
    check_known); nor does an ability with an effect base data can't name, or one whose carrier a plugin
    trait reads keys on (carried): it may be how that carrier's keys change, so a plugin must say. A
    technology with no effects base data names gets none: what it does is only in its text."""
    if item.cat == "units":
        return "core: units", "Polled every tick as its owner's squad (`_PollAll`): position, hp, orders, and its blueprint on re-read.", [code("_PollAll")]
    if item.cat == "buildings" and not LANDMARK.search(bp):
        return ("core: buildings", "Polled every tick as its owner's building (`_PollAll`): position, hp and rally; its construction re-reads its owner's blueprints (`_ConstructionComplete`).",
                [code("_PollAll"), code("_ConstructionComplete")])
    if item.cat == "abilities" and not item.effects - STATS and not carried:
        what = "base data gives it no effects" if not item.effects else "base data says it " + stats_clause(item.effects)
        return ("core: abilities", f"Its executer's blueprint is re-read for 4 ticks after it fires (`_AbilityExecuted`); {what}, so it changes nothing else the recorder reads.",
                [code("_AbilityExecuted")])
    if item.cat == "technologies" and item.effects and not item.effects - STATS:
        return "core: stats", f"Base data says it {stats_clause(item.effects)}.", [code("_CommonFields")] if "hitpoints" in item.effects else []
    return None


# section -> (title, what its code does, the code). Hook makers take theirs from the comment above
# them in civ.scar (section_text); traits and mechanics are titled by their rule
SECTIONS = {
    "UNACCOUNTED": ("Unaccounted", "Nothing in the mod claims these: a plugin slot, a trait, a mechanic or a core rule must.", []),
    "PARTIAL": ("Partly covered", "Some sentences of the description are covered, by a `parts` entry, and some aren't: each part says which.", []),
    "BROKEN": ("Broken claims", "A claim whose code doesn't resolve, a plugin naming a blueprint base data doesn't give this race, or a mechanic claiming nothing.", []),
    "Civ_RecheckTrait": ("Hooks: re-read nodes by trait", None, ["civs/civ.scar:Civ_RecheckTrait"]),
    "Civ_BerryMill": ("Hooks: berry mills", None, ["civs/civ.scar:Civ_BerryMill"]),
    "Civ_Spawner": ("Hooks: spawners", None, ["civs/civ.scar:Civ_Spawner"]),
    "Civ_Booster": ("Hooks: boosters", None, ["civs/civ.scar:Civ_Booster"]),
    "custom": ("Hooks: custom", "Each runs its own function, at the entry.", []),
    "trait": (None, None, []),
    "mechanic": (None, None, []),
    "veterancy": ("Veterancy", "Every `veterancy` entry becomes an `on_upgrade` hook (`_LoadPlugins`) that re-reads every blueprint of the upgrade's owner for a few ticks.",
                  [code("_RereadOwnerHook"), code("_LoadPlugins")]),
    "none_needed": ("Nothing to record", "Listed in `none_needed`, each with why; the recorder doesn't report them as unknown civ content (`_CheckKnown`).", [code("_CheckKnown")]),
    "core: units": ("Core: units", "Every player's squads are read in full every tick.", [code("_PollAll")]),
    "core: buildings": ("Core: buildings", "Every player's buildings are read in full every tick, and a finished construction re-reads its owner's blueprints. Landmarks and wonders are left to plugins.",
                        [code("_PollAll"), code("_ConstructionComplete")]),
    "core: abilities": ("Core: abilities", "Every ability event re-reads its executer's blueprint. Abilities with an effect base data can't name, or on a unit or building a plugin trait reads keys on, are left to plugins.",
                        [code("_AbilityExecuted")]),
    "core: resources": ("Core: player resources", "Every player's resources are read every tick, so resources it awards or generates are recorded as they arrive.",
                        [code("_ReadResources")]),
    "core: stats": ("Core: stat technologies", "Base data names every effect, and each is a stat: hp (`hitpoints`) and resources (`goldGeneration`) are read every tick, the rest isn't recorded.",
                    [code("_CommonFields"), code("_ReadResources")]),
}
ORDER = list(SECTIONS)


def order(section):
    return ORDER.index(section.split(":")[0] if section.startswith(("trait:", "mechanic:")) else section)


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
    or table key) when definition is set, else any mention not inside a longer name."""
    pat = re.compile(rf"function {re.escape(text)}\b|\b{re.escape(text)}\s*=" if definition else rf"(?<!\w){re.escape(text)}(?!\w)")
    with open(os.path.join(REPO, path), encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if pat.search(line):
                return n
    return None


def resolve(ref):
    """A "<file under scar/>:<symbol>" reference as (path, line), line None when the file doesn't
    define the symbol. For recorder.scar line is the symbol itself: pages name its functions, so an
    edit there doesn't move their links."""
    file, _, symbol = ref.partition(":")
    path = SCAR + file
    line = line_of(path, symbol, definition=True) if os.path.exists(os.path.join(REPO, path)) else None
    return path, symbol if line and file == "recorder.scar" else line


def matches(entry, bp):
    """A pattern entry against bp: a Lua pattern when it starts with ^, as the recorder reads it, else
    the exact name."""
    return lua.globals().string.find(bp, entry) is not None if entry.startswith("^") else entry == bp


# a Lua pattern with a wildcard spans many blueprints, such as every Chinese building
WILDCARD = re.compile(r"[.*+?%\[-]")


def key_traits(bp, plugins):
    """The civ plugins' trait rules with keys whose pattern bp matches, as (plugin, pattern, keys).
    The common plugin's are left out: they read the HUD's keys on every building, not a civ's. A
    landmark or wonder counts only a rule with no wildcard (WILDCARD), one that names it: a rule over
    every building of a civ, such as the Chinese tax, says nothing about what a landmark does. The
    recorder's check_known uses the same rule."""
    landmark = bool(LANDMARK.search(bp))
    return [(p, pat, keys) for p in plugins if p["races"] is not None for pat, keys in p["traits"]
            if keys and lua.globals().string.find(bp, pat) is not None and not (landmark and WILDCARD.search(pat))]


def readers(key, plugins):
    """Where plugins read a state-model key: (path, line) of each player_keys entry or trait rule."""
    out = []
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        if key in p["player_keys"]:
            out.append((src, line_of(src, key)))
        out.extend((src, line_of(src, f'"{pat}"')) for pat, keys in p["traits"] if key in keys)
    return out


def claims(bp, plugins):
    """What claims bp in plugins, in order: a list of (section, coverage, [(path, line)])."""
    out = []
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        why = comments(os.path.join(REPO, src))
        for slot in ("on_built", "on_upgrade"):
            for hooked, (maker, arg, covers) in p[slot].items():
                if bp not in (hooked, *covers):
                    continue
                by = "its" if hooked == bp else f"the `{hooked}`"
                text = f"Runs {by} `{slot}` hook at {EVENT[slot]}" + (f", from `{maker}`" if maker != "custom" else "") + (f" ({arg})" if arg else "")
                text += f": {why[hooked]}" if why.get(hooked) else "."
                maker_code = [resolve(f"civs/civ.scar:{maker}")] if maker != "custom" else []
                out.append((maker, text, [(src, line_of(src, hooked))] + maker_code))
        if bp in p["veterancy"]:
            out.append(("veterancy", "Its GE_UpgradeComplete re-reads every blueprint of the upgrading player for 4 ticks (`_RereadOwnerHook`).",
                        [(src, line_of(src, bp)), resolve(code("_RereadOwnerHook"))]))
        if bp in p["none_needed"]:
            out.append(("none_needed", f"Needs nothing from the recorder: {p['none_needed'][bp]}.", [(src, line_of(src, bp)), resolve(code("_CheckKnown"))]))
        for m in p["mechanics"]:
            if any(matches(e, bp) for e in m["blueprints"]):
                keys = m["keys"]
                text = m["how"].rstrip(".") + "." + (f" Recorded through {', '.join(f'`{k}`' for k in keys)}." if keys else "")
                where = [(src, line_of(src, m["name"]))] + [resolve(r) for r in m["by"]]
                where += [w for k in keys for w in (readers(k, plugins) or [(src, None)])]
                out.append((f"mechanic: {m['name']}", text, where))
    for p, pat, keys in key_traits(bp, plugins):
        src = f"{SCAR}civs/{p['name']}.scar"
        out.append((f"trait: {pat}", f"Polled every tick (`_PollAll`), with {', '.join(f'`{k}`' for k in sorted(keys))} read from its state model by the trait `{pat}` (`_AddItemKeys`).",
                    [(src, line_of(src, f'"{pat}"')), resolve(code("_AddItemKeys"))]))
    return out


def part_claim(bp, handler, plugins):
    """What a parts entry's handler says covers a sentence, as (text, [(path, line)]), or None when the
    handler names nothing in the plugins for the race or the recorder. Handlers: a core rule
    ("core: units"), "mechanic: <name>", "trait: <pattern>", "on_built" or "on_upgrade" (the hook
    that claims bp), or "none: <why>"."""
    if handler.startswith("none: "):
        return "needs nothing: " + handler[len("none: "):], []
    if handler in SECTIONS and handler.startswith("core: "):
        title, text, refs = SECTIONS[handler]
        return text, [resolve(r) for r in refs]
    for section, text, where in claims(bp, plugins):
        if handler in (section, "on_built", "on_upgrade") and (section == handler or f"`{handler}` hook" in text):
            return text, where
    for p in plugins:
        src = f"{SCAR}civs/{p['name']}.scar"
        for m in p["mechanics"]:
            if handler == f"mechanic: {m['name']}":
                return m["how"].rstrip(".") + ".", [(src, line_of(src, m["name"]))] + [resolve(r) for r in m["by"]]
        for pat, keys in p["traits"]:
            if handler == f"trait: {pat}" and p["races"] is not None:
                what = [f"{', '.join(f'`{k}`' for k in sorted(keys))} read every tick (`_AddItemKeys`)"] if keys else []
                what += [f"the `{f}` trait (`_BpTraits`)" for f in p["trait_flags"][pat]]
                return f"The trait `{pat}` gives {' and '.join(what)}.", [(src, line_of(src, f'"{pat}"'))]
    return None


def ledger_row(bp, item, plugins, in_base):
    """(section, coverage, [(path, line)]) for one blueprint. A core rule, `veterancy` or `none_needed`
    covers it whole. Otherwise each sentence of its description is a behavior to cover, by a plugin's
    `parts` entry quoting it: covered when every sentence is (its section the first claim's, or the first
    part's handler's), PARTIAL when some are. UNACCOUNTED when nothing claims it; BROKEN when a plugin
    names a blueprint base data doesn't give the race, a part quotes text that isn't in the description
    or names a handler that doesn't exist, or a claim names code that doesn't resolve."""
    found = claims(bp, plugins)
    carried = any(key_traits(c, plugins) for c in item.carriers)
    rule = core(bp, item, carried)
    if rule:
        found.append((rule[0], rule[1], [resolve(r) for r in rule[2]]))
    entries = [(phrase, handler) for p in plugins for phrase, handler in p["parts"].get(bp, [])]
    whole = rule or any(section in ("veterancy", "none_needed") for section, _, _ in found)
    if not found and not entries:
        why = " Its carrier's keys are read by a plugin trait, so a plugin must say whether it changes them." if carried else ""
        return "UNACCOUNTED", "not covered." + why, []
    if not in_base:
        return "BROKEN", "Base data doesn't give this race the blueprint.", found[0][2] if found else []
    section, text, where = found[0] if found else (None, "", [])
    if not whole and (entries or item.parts):
        lines, where, broken = [], list(where), []
        for phrase, handler in entries:
            claim = part_claim(bp, handler, plugins)
            if not any(phrase.lower() in part.lower() for part in item.parts):
                broken.append(f"a part quotes \"{phrase}\", which isn't in its description")
            if claim is None:
                broken.append(f"a part names `{handler}`, which no plugin for the race or core rule has")
            else:
                where += [w for w in claim[1] if w not in where]
        covered = 0
        for part in item.parts:
            mine = [(h, part_claim(bp, h, plugins)) for phrase, h in entries if phrase.lower() in part.lower()]
            mine = [(h, c) for h, c in mine if c]
            covered += bool(mine)
            lines.append(f"\n    - \"{part}\": " + ("; ".join(f"{h}: {c[0]}" for h, c in mine) if mine else "not covered"))
        if broken:
            return "BROKEN", "; ".join(broken) + "." + "".join(lines), where
        if covered < len(item.parts):
            return "PARTIAL", f"{covered} of {len(item.parts)} parts covered." + "".join(lines), where
        section = section or (entries[0][1] if entries[0][1] in SECTIONS else entries[0][1].split(": ")[0] + ": " + entries[0][1].split(": ", 1)[1]
                              if not entries[0][1].startswith("none: ") else "none_needed")
        return section, "Every part covered:" + "".join(lines), where
    if any(line is None for _, line in where):
        return "BROKEN", f"{text} But a code reference doesn't resolve.", where
    return section, text, where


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
                    found.setdefault(m.group(1), current)  # a hook's comment, not a later slot's
                pending = []
            elif text.startswith("}"):
                current, pending = None, []
    return found


def link(where):
    """A markdown link from a civ page to a (path, line) of the mod, line as `resolve` gives it."""
    path, line = where
    if not line:
        return f"`{path}` (not found)"
    anchor = f"#L{line}" if isinstance(line, int) else ""
    return f"[{path.rsplit('/', 1)[1]}:{line}](../../../../../{path}{anchor})"


def section_intro(section, plugins):
    """(title, text, [(path, line)]) for a page's subsection."""
    if section.startswith("trait: "):
        pat = section[len("trait: "):]
        for p in plugins.values():
            for rpat, keys in p["traits"]:
                if rpat == pat and keys and p["races"] is not None:
                    src = f"{SCAR}civs/{p['name']}.scar"
                    return (f"Traits: `{pat}`", f"Every item whose blueprint matches `{pat}` has {', '.join(f'`{k}`' for k in sorted(keys))} read from its state model every tick (`_AddItemKeys`).",
                            [(src, line_of(src, f'"{pat}"')), resolve(code("_AddItemKeys"))])
    if section.startswith("mechanic: "):
        name = section[len("mechanic: "):]
        for p in plugins.values():
            for m in p["mechanics"]:
                if m["name"] == name:
                    src = f"{SCAR}civs/{p['name']}.scar"
                    return f"Mechanic: {name}", m["how"], [(src, line_of(src, name))] + [resolve(r) for r in m["by"]]
    title, text, refs = SECTIONS[section]
    return title, text or section_text(section), [resolve(r) for r in refs]


def write_pages(plugins, ledgers, known):
    """One markdown page per plugin under PAGES: its race's ledger, one subsection per handler, each a
    list of its blueprints."""
    os.makedirs(PAGES, exist_ok=True)
    for name, p in sorted(plugins.items()):
        src = f"{SCAR}civs/{name}.scar"
        races = ", ".join(f"`{r}`" for r in p["races"]) if p["races"] else "every race"
        lines = [f"# {TITLES.get(name, name.replace('_', ' ').title())} ({races})", "",
                 f"Written by the [civ audit](../../../scripts/civ-audit.md) from [`{name}.scar`](../../../../../{src}),"
                 " base data and the game logs; rerun it rather than editing this page. Slots: [civ_plugins.md](../civ_plugins.md).", ""]
        if name in ledgers:
            summary, rows = ledgers[name]
            lines += [("Every blueprint at least half the races share" if p["races"] is None else "Every blueprint base data gives this race and fewer than half the races")
                      + f", under the code that handles it: {summary}.", ""]
            by_section = collections.defaultdict(list)
            for row in rows:
                by_section[row[0]].append(row)
            for section in sorted(by_section, key=lambda k: order(k) if k.split(":")[0] in ORDER else order("mechanic")):
                title, text, where = section_intro(section, plugins)
                links = ", ".join(link(w) for w in where)
                lines += [f"## {title}", "", text.rstrip(".") + "." + (f" Code: {links}." if links else ""), ""]
                for _, bp, item, coverage, where, last, extra in by_section[section]:
                    lines.append(f"- `{bp}`" + (f": {item.name}" if item.name else ""))
                    lines.append(f"  - Description: {item.description or 'none in base data'}")
                    if item.cat in ("abilities", "upgrades"):
                        # the race's own carriers: a blueprint named for another civ may be a unit this race has too
                        mine = sorted(c for c in item.carriers if any(c in known[r] for r in p["races"] or [SHARED]))
                        shown = ", ".join(f"`{c}`" for c in mine[:12]) + (f" and {len(mine) - 12} more" if len(mine) > 12 else "")
                        lines.append(f"  - Carried by: {shown or 'no unit of this race in base data'}")
                    if extra:
                        lines.append(f"  - Evidence: {extra}")
                    lines.append(f"  - Coverage: {coverage}")
                    lines.append(f"  - Source: {', '.join(link(w) for w in where) or 'none'}")
                    lines.append(f"  - Last covered in game: {last or 'not seen'}")
                lines.append("")
        with open(os.path.join(PAGES, f"{name}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines).rstrip() + "\n")


def main():
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    plugins = load_plugins()
    specific, veterancy, known, items = base_data(db)
    hud = hud_keys(db)
    races = sorted(set(CODES.values()))

    emit("## Plugin keys per race against the newest game log played as that race")
    emit("(a key a game lacks may only mean the game predates it; items: state-model keys seen on the local player's items)")
    games = game_logs()
    local, seen_in, last = {}, {}, {}
    for game, (by_player, me, player, keys, _, seen) in games.items():
        for bp in seen:
            last.setdefault(bp, game)
        for pid, race in by_player.items():
            seen_in.setdefault(race, game)
            if pid == me:
                local.setdefault(race, (game, player, keys))
    for race in races:
        mine = for_race(plugins, race)
        expected = {k for p in mine for k in p["player_keys"]} | {k for p in plugins.values() for k in p["currencies"]}
        if race not in local:
            note = f"opponent only, {seen_in[race]}" if race in seen_in else "no game"
            emit(f"  {race:18} {note}")
            continue
        game, player, keys = local[race]
        missing = ", ".join(sorted(expected - player)) or "-"
        extra = ", ".join(sorted(player - expected - BASE_FIELDS)) or "-"
        emit(f"  {race:18} {game:20} missing: {missing}; extra: {extra}; items: {', '.join(sorted(keys)) or '-'}")

    emit("\n## Coverage ledger: every blueprint of each race, and what handles it")
    emit("(UNACCOUNTED: nothing claims it; BROKEN: a claim whose code doesn't resolve, a plugin naming a")
    emit(" blueprint base data doesn't give the race, or a mechanic claiming none; the rest are on the civ pages)")
    ledgers = {}  # plugin name -> (section counts, rows)
    for race in races + [SHARED]:
        mine = for_race(plugins, race)
        own = [p for p in mine if (p["races"] is None) == (race == SHARED)]
        bps = dict(specific.get(race, {}))
        named = {bp for p in own for slot in ("on_built", "on_upgrade", "none_needed") for bp in p[slot]}
        named |= {u for p in own for u in p["veterancy"]} | veterancy.get(race, set())
        named |= {e for p in own for m in p["mechanics"] for e in m["blueprints"] if not e.startswith("^")}
        for bp in named - set(bps):
            bps[bp] = items.get(bp) or Item("-")
        rows = []
        for bp, item in sorted(bps.items()):
            section, coverage, where = ledger_row(bp, item, mine, bp in known.get(race, {}))
            extra = evidence(bp, item, hud) if item.cat == "buildings" and LANDMARK.search(bp) else ""
            rows.append((section, bp, item, coverage, where, last.get(bp), extra))
        for p in own:
            for m in p["mechanics"]:
                if not any(matches(e, bp) for e in m["blueprints"] for bp in bps):
                    rows.append(("BROKEN", m["name"], Item("mechanic"), "The mechanic claims no blueprint of this race.", [], None, ""))
        counts = collections.Counter(r[0] for r in rows)
        summary = ", ".join(f"{section_intro(k, plugins)[0]} {v}" for k, v in sorted(counts.items(), key=lambda kv: order(kv[0])))
        emit(f"  {race}: {summary}")
        out.extend(f"    {s:12} {item.cat:15} {bp}  [{coverage}{'; ' + extra if extra else ''}]".replace("\n    - ", " | ")
                   for s, bp, item, coverage, _, _, extra in rows if s in ("UNACCOUNTED", "PARTIAL", "BROKEN"))
        for p in own:
            ledgers[p["name"]] = (summary, rows)

    emit("\n## Unknown blueprints and currencies the recorder reported in game logs")
    reported = collections.defaultdict(list)
    for game, (*_, unknown, _) in games.items():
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

    write_pages(plugins, ledgers, known)
    report = "\n".join(out) + "\n"
    os.makedirs(os.path.join(REPO, "data"), exist_ok=True)
    with open(os.path.join(REPO, "data", "civ_audit.txt"), "w", encoding="utf-8") as f:
        f.write(report)
    print(report)


if __name__ == "__main__":
    main()
