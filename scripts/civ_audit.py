"""Civ coverage audit: what the recorder does per civ, against official sources and recorded games.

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


def load_plugins():
    """name -> plugin as plain Python: races (None for every race), player_keys, currencies, traits
    [(pattern, keys)], veterancy, on_built, on_upgrade, none_needed, audited. Runs civs/civ.scar as the mod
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
        "audited": table(p["audited"]),
    } for name, p in plugins.items()}


def for_race(plugins, race):
    """The plugins that apply to race, its own and those for every race."""
    return [p for p in plugins.values() if p["races"] is None or race in p["races"]]


# What a blueprint does that the recorder records, read from base data's description, one
# sentence at a time, and its effects. A guess from text: it flags, a person decides.
NODE = r"berr|orchard|gold vein|stone outcrop|\btrees?\b|deposit|olive|shrub|\bfish|(?<!rein)deer|boar|huntable|sheep|reindeer"
# herded animals a player owns arrive as that player's squads, which every tick polls
HERD = r"sheep|reindeer|herd"
AMOUNT = r"food available|resource value|additional food|amount of|regrow|replenish|gains? \+?\d+|increases? the (amount|value)"
SPAWN = r"spawns?|\bgrows? \d+|grants? \d+|produces? \d+ (?!food|wood|gold|stone|olive|silver)|tribute"
BLUEPRINT = r"upgrades to|(?<!be )upgraded to|transforms?|becomes? an? "
# need -> the hook kinds that meet it
MEETS = {"changes deposits": ("recheck", "booster"), "spawns nodes": ("spawner",),
         "changes blueprints": ("veterancy", "custom")}


def does(d):
    """What the blueprint does that the recorder records: a set of needs (MEETS), "spawns units"
    (polled as squads), "hp" (read every tick), "unknown effect" (base data can't say), "stats"
    (armor, attack, rates: not recorded)."""
    out = set()
    for sentence in re.split(r"(?<=\.)\s+|\n", d.get("description") or ""):
        node, spawn = re.search(NODE, sentence, re.I), re.search(SPAWN, sentence, re.I)
        if node and re.search(AMOUNT, sentence, re.I):
            out.add("changes deposits")
        if spawn:
            out.add("spawns nodes" if node and not re.search(HERD, sentence, re.I) else "spawns units")
        if re.search(BLUEPRINT, sentence, re.I):
            out.add("changes blueprints")
    for e in d.get("effects") or []:
        prop = e.get("property")
        out.add("hp" if prop == "hitpoints" else "unknown effect" if prop in (None, "unknown") else "stats")
    return out


# the ledger key of blueprints shared by at least half the races: the common plugin's
SHARED = "*"


def base_data(db):
    """race -> its blueprints, as bp -> (category, does), race -> veterancy upgrades, and race ->
    every blueprint base data gives it, as bp -> category. A blueprint at least half the races
    share, such as the town bell, is shared content, under SHARED. Base data can list a blueprint in
    several entries, so its races are those of all of them. Race counts split cleanly: a civ and its
    variants share at most 5 races, shared content 13 or more; a civ suffix would miss the civ's
    blueprints that have none (golden_age_tier_1) and keep shared ones that do."""
    specific, veterancy = collections.defaultdict(dict), collections.defaultdict(set)
    known = collections.defaultdict(dict)
    found = {}  # bp -> (category, races, does)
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
        elif cat != "upgrades" and races:
            old = found.get(attr, (cat, set(), set()))
            found[attr] = (old[0], old[1] | races, old[2] | does(d))
    for attr, (cat, races, needs) in found.items():
        for race in races if len(races) < len(set(CODES.values())) / 2 else [SHARED]:
            specific[race][attr] = (cat, needs)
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


def handling(bp, plugins):
    """How the plugins handle bp: a list of (slot, kind)."""
    out = []
    for p in plugins:
        for slot in ("on_built", "on_upgrade"):
            if bp in p[slot]:
                out.append((slot, p[slot][bp]))
        if bp in p["veterancy"]:
            out.append(("veterancy", "veterancy"))
        if bp in p["none_needed"]:
            out.append(("none_needed", p["none_needed"][bp]))
        if bp in p["audited"]:
            out.append(("audited", p["audited"][bp]))
    return out


# what the recorder does for every civ, by category: every ability re-reads its executer's
# blueprint (ability_executed), and every construction its owner's (construction_complete), which
# covers packing and unpacking
CORE = {"abilities": "every ability re-reads its executer"}


def verdict(cat, needs, handled):
    """MISSING: it does something the recorder must act on and no hook does; CHECK: a hook whose
    kind meets none of what it does, so either the hook or the text is wrong; REVIEW: base data
    can't say what it does, or it spawns units; ok: every need met; auto: nothing to act on."""
    kinds = [k for slot, k in handled if slot in ("on_built", "on_upgrade", "veterancy")]
    if any(slot in ("none_needed", "audited") for slot, _ in handled):
        return "ok (" + "; ".join(note for slot, note in handled if slot in ("none_needed", "audited")) + ")"
    unmet = [n for n in needs if n in MEETS and not any(k.split()[0] in MEETS[n] for k in kinds)
             and not (n == "changes blueprints" and cat in CORE)]
    if unmet:
        return "MISSING " + ", ".join(unmet)
    useless = [k for k in kinds if not any(k.split()[0] in MEETS[n] for n in needs if n in MEETS)]
    if useless:
        return "CHECK hook " + ", ".join(useless)
    if kinds:
        return "ok"
    if needs & {"unknown effect", "spawns units"}:
        return "REVIEW"
    return "auto"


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
        table("Covered elsewhere (`audited`)", ["Blueprint", "How"], [(f"`{bp}`", n) for bp, n in sorted(p["audited"].items())])
        table("Nothing to record (`none_needed`)", ["Blueprint", "Why"], [(f"`{bp}`", n) for bp, n in sorted(p["none_needed"].items())])
        if p["veterancy"]:
            lines += ["## Veterancy", "", f"{len(p['veterancy'])} upgrades re-read their owner's blueprints: "
                      + ", ".join(f"`{u}`" for u in sorted(p["veterancy"])) + ".", ""]
        if name in ledgers:
            summary, rows, vet = ledgers[name]
            lines += ["## Audit", "", ("Blueprints at least half the races share" if p["races"] is None else "Blueprints base data gives this race and fewer than half the races") + f", by verdict: {summary}."
                      " The verdicts are in [civ-audit.md](../../../scripts/civ-audit.md); those not ok or auto are listed.", ""]
            table("Flagged", ["Verdict", "Category", "Blueprint", "Does"], [(v, c, f"`{bp}`", d) for v, c, bp, d in rows])
            table("Veterancy mismatches", ["What", "Upgrade"], [(w, f"`{u}`") for w, u in vet])
        with open(os.path.join(PAGES, f"{name}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines).rstrip() + "\n")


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

    emit("\n## Coverage ledger: what each race's own blueprints do, against its plugin")
    emit("(does: read from base data descriptions and effects, a guess to check; MISSING: no hook for")
    emit(" something the recorder records; CHECK: a hook that fits nothing the blueprint does;")
    emit(" REVIEW: unknown effects or spawned units; auto: only stats, hp or nothing recorded)")
    ledgers = {}  # plugin name -> (verdict counts, flagged rows, veterancy mismatches)
    for race in races + [SHARED]:
        mine = for_race(plugins, race)
        own = [p for p in mine if (p["races"] is None) == (race == SHARED)]
        listed = {u for p in mine for u in p["veterancy"]}
        ledger = dict(specific.get(race, {}))
        for bp in {bp for p in own for slot in ("on_built", "on_upgrade", "none_needed", "audited") for bp in p[slot]}:
            if bp not in ledger:
                ledger[bp] = (known.get(race, {}).get(bp, "NOT IN BASE DATA FOR THIS RACE"), set())
        counts, rows = collections.Counter(), []
        for bp, (cat, needs) in sorted(ledger.items()):
            v = verdict(cat, needs, handling(bp, mine))
            counts[v.split()[0]] += 1
            if not v.startswith(("ok", "auto")) or cat.startswith("NOT"):
                rows.append((v, cat, bp, ", ".join(sorted(needs - {"stats"})) or "-"))
        vet = [("veterancy missing from the plugin", u) for u in sorted(veterancy.get(race, set()) - listed)]
        vet += [("veterancy not in base data", u) for u in sorted(listed - veterancy.get(race, set()))]
        summary = ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        emit(f"  {race}: {summary}")
        out.extend(f"    {v:32} {cat:13} {bp}  [does: {does}]" for v, cat, bp, does in rows)
        out.extend(f"    {what:34} {u}" for what, u in vet)
        for p in own:
            ledgers[p["name"]] = (summary, rows, vet)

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
