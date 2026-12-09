Plan for generalizing the recorder's special cases (`gamemod/aoe4ai2/assets/scar/recorder.scar`) and moving civ-specific handling into one plugin file per civ. The plugin files are for documentation and auditing: everything the mod does for a civ is in that civ's file, so an audit reads one file instead of `recorder.scar`.

Work in a new worktree off `origin/main`, one branch per stage, each stacked on the previous one until it merges.

### Stage 1: blueprint traits and nearby-entity scans

No change in behavior. Adds the first Mod test runner tests for the recorder, which has none today.

- `bp_traits(bp)` replaces the separate blueprint checks: `is_node`, `is_tree`, `is_animal`, `is_gaia`, `is_farm`, `refills`, the berry test in `add_node`, the three `find("corpse")` checks and the `meditation_gardens` check
    - One `{pattern, traits}` rule list (`node`, `tree`, `animal`, `corpse`, `berry`, `refills`, ...), cached per blueprint like `item_keys`
    - `ITEM_KEYS` has the same shape and can become one more trait (`keys`)
- `entities_near(h, radius, filter) -> {id = bp}` replaces the three copies of create egroup, query, filter, destroy in `garden_nodes`, `spawned_near` and `world_entities`
- Smaller cleanups found alongside:
    - Add `owner` and `item_id` to each `HANDLES` kind: `executer_owner`, `item_id` and the squad branch of `note_rally` branch on kind today
    - Reuse `HANDLES.entity.from` for the eight copies of `Entity_IsValid(id) and Entity_FromID(id)`
    - Fold `COPY` into `HANDLES`
    - `squad_fields` and `entity_fields` read the same fields through `Squad_*` and `Entity_*`: one accessor table per kind and one `common_fields`, each kind keeping only its extras (members, garrison, rally, deposit)

### Stage 2: timing wheel for deferred reads

`gathered`, `refilling`, `recheck`, `due`, the garden `queue` and the wild animals' `id % ANIMAL_TICKS` are all "read this soon", each at its own rate. They become one wheel: N buckets, `schedule(id, delay)` puts the ID in bucket `(tick + delay) % N`, and each bucket is a set, so repeats collapse as `gathered` does today.

- Refresh, refilling and recheck: delay 8 (`REFRESH_TICKS`)
- Carcass `due`: delay 1
- Wild animals: delay 16 (`ANIMAL_TICKS`), rescheduling themselves after each read
- No read budget or spill into the next bucket. `QUEUE_READS` existed to spread a Meditation Gardens pulse over ticks; the garden hook can spread its nodes when it schedules them (delay `1 + i % 8`), and the set shrinks after the second pulse
- The wheel replaces the tables that get reassigned (`recheck = {}`, `gathered = {}`), so no reference to them goes stale in stage 3

### Stage 3: pulses and hook tables

- One pulse scheduler replaces `pulse_gardens`, `scan_spawners` and the separate state they keep in `AoE4AI_Landmarks`: `Pulse_Add{h, every, count, on_pulse(state, n) -> finished}`
    - The entity-gone check moves into the scheduler; gardens lack it today, so a destroyed garden keeps pulsing
    - Gardens and spawners become two `on_pulse` functions; a garden pulse schedules its nodes on the wheel
- Hook tables keyed by exact blueprint, with a function as the value: `on_upgrade[bp](ctx, api)`, `on_built[bp](ctx, api)`, `on_ability[bp](ctx, api)`
    - `mark_reread`'s branches move into them: orchard-wing upgrades and berry mills rechecking berries, Meditation Gardens, spawners, the Jeanne d'Arc ability re-read
    - `api` holds the recorder's own functions (`api.schedule(id, delay)`, `api.reread_owner(owner)`, `api.pulse(...)`) and changes the recorder's state in place, with no copy-modify-write. It exposes functions, not raw tables
    - Veterancy: an exact list in `on_upgrade`, generated once from base data with the `is_veterancy` pattern, leaving out the known false matches (`upgrade_unit_religious_piety_4`, `upgrade_unit_town_center_wheelbarrow_2_jpn`). The runtime pattern goes away. Entries live in each civ's plugin, so only the civs in the game register theirs
    - `GE_ConstructionComplete` keeps its owner re-read (gates, Mongol packing) until the todo's narrowing work replaces it

### Stage 4: one plugin file per civ

Each civ's file follows the plugin-style modules in `docs/styleguide/scar.md`: `<Civ>_Register()` calls `Civ_Register(name, plugin)`, and the recorder merges only the plugins whose `races` are in the game, for every player, not just the local one. Blueprint-keyed hooks gate themselves: a landmark's hook can only fire once that landmark is built.

```lua
function Ottoman_Register()
    Civ_Register("ottoman", {
        races       = {"ottoman"},
        player_keys = {imperial_council_exp_ott = "float", imperial_council_level_ott = "float"},
        currencies  = {command = true},
        traits      = {{"cifte_orchard", {berry = true, refills = true}}},
        on_built    = {
            building_landmark_age1_cifte_minareli_medrese_ott =
                Spawner{match = "cifte_orchard", every = 10, radius = 20, want = 4},
        },
    })
end
```

- Slots: `races`, `player_keys`, `item_keys`, `traits`, `currencies`, `on_built`, `on_upgrade`, `on_ability`
- Hooks are built from shared helpers (`Spawner{}`, `Booster{}` for Meditation Gardens, `BerryMill()`, `RecheckTrait()`), so a civ's file is mostly data
- A mechanic that comes from several civs' data gets the same entry in each civ's file, built from the shared helper. Berry mills: each civ whose data gives its mill the berry boost registers it with `BerryMill()`. Mills are not Sultanate buildings; the Sultanate interacts with them through techs. Nothing stops other civs from building mills or gathering berries
- Variants share a file where their data is shared (`abbasid` and `abbasid_ha_01`), listing both in `races`
- Shared file (no civ): `PROGRESS_ALL` (`total_keep_count`), the `action` currency, the building keys the HUD binds on any building (`UI_Progress` and the like), the gate and packing construction re-read
- Moving in from `recorder.scar`:

| Civ | What moves |
|---|---|
| abbasid, ayyubid | golden age key, orchard wing upgrades, their mills via `BerryMill()` |
| byzantine | cistern and varangian warcamp item keys, `merc_byz` |
| chinese, zhu xi | dynasty keys, official, yatai and tax item keys, `prefecture_chi_ha_01`, Meditation Gardens via `Booster{}` |
| french, jeanne d'arc | guild hall keys, her experience key, her ability re-read |
| hre | `black_rider_count`, `militia_hre` |
| jin, lancaster | progress keys |
| malian | tolls keys |
| mongol | silk road keys, khan target keys |
| ottoman | council keys, `command`, Cifte Minareli Medrese spawner, orchard trait |
| rus | bounty keys, Muscovy trade company spawner |
| sultanate | scholar keys, its mill via `BerryMill()` with the tech that causes the interaction noted |

### Stage 5: civ audit

Copy `scripts/civ_audit.py` from aoe4-ai, with its docs (`docs/codemap/scripts/civ-audit.md`, the `civ_audit.py` section of `docs/building.md`), and update it:

- Read the plugin files, one per civ, instead of regex-parsing `PROGRESS`, `PROGRESS_ALL` and `ITEM_KEYS` in `recorder.scar`
- Read `gamestate.jsonl` game logs instead of the `tick_*` files the ring overwrites
- Add a coverage ledger: every civ-specific blueprint (landmarks, unique buildings and units, abilities, unique techs, from the aoe4-mcp index) with a status of `handled` (the plugin slot), `none-needed` (with the game that showed it) or `unknown`. New patch content shows as `unknown`
- Runtime check, following the "unknown currency" pattern: a `GE_ConstructionComplete` or `GE_UpgradeComplete` whose blueprint isn't in the ledger is written to `errors` once per game

### Stage 6: event hook table

Done: `EVENT_HOOKS` in `recorder.scar`.

Today the listener `AoE4AI_ev_<GE name>` runs the same four functions for every event, and each starts by checking the name:

| Function | Events | Does |
|---|---|---|
| `mark_reread` | `GE_UpgradeComplete`, `GE_ConstructionComplete`, `GE_AbilityExecuted` | re-reads, the unknown-blueprint check, and runs the `on_upgrade`/`on_built` hooks |
| `note_rally` | `GE_EntityCommandIssued` with `CMD_RallyPoint` | keeps the rally |
| `no_income` | `GE_PlayerAddResource` | drops an all-zero income |
| `ability_spam` | `GE_AbilityExecuted` | drops a repeat within 1.125 s |

The proposal is one table: GE name -> `{on = {f, ...}, drop = {f, ...}}`.

```lua
local EVENT_HOOKS = {
	GE_UpgradeComplete = {on = {upgrade_complete}},
	GE_ConstructionComplete = {on = {construction_complete}},
	GE_AbilityExecuted = {on = {ability_executed}, drop = {ability_spam}},
	GE_EntityCommandIssued = {on = {note_rally}},
	GE_PlayerAddResource = {drop = {no_income}},
}
```

- The listener runs `on` (each in `try`), then sends the event unless a `drop` returns true. `mark_reread` splits into its three branches, and none of the functions checks the name any more.
- `EVENTS` stays the list of what is subscribed and sent, since most events have no hooks.
- What it buys: a new per-event behavior is one entry, not another name check in every event's path, and each function's events are listed in one place. It doesn't change what is sent.
- What it costs: about the same line count; the gain is in reading, not size.
- Open: whether civ plugins get an `on_event` slot (GE name -> hook) for events not keyed by blueprint, such as an ability. None needs one yet: Jeanne d'Arc's levels go through the general ability re-read.

### Stage 7: an `on_ability` plugin slot

`ability_executed` re-reads the executer of every `GE_AbilityExecuted`, because which abilities change a blueprint isn't known. Most don't: always-on abilities fire every tick or second, so this re-reads the same items over and over. The aim is to replace it with hooks keyed by ability blueprint, as `on_built` and `on_upgrade` are.

- Slot: `on_ability`, ability blueprint -> `hook(ctx, api)`, ctx `{bp, executer (kind, id, h), owner}`. The ability's blueprint is the event's `ability` PBG; check the payload in a game log first.
- Jeanne d'Arc's level 4 also turns her companion units (`unit_rally_*_3_fre_ha_01`) Elite: the audit lists them as `MISSING changes blueprints`. Her level-4 ability needs a hook that re-reads her owner's items, not just hers; today nothing re-reads them.
- A hook maker `Civ_RereadExecuter`, one function value, for abilities that change their executer's blueprint. Jeanne d'Arc's levels (`jeanne_d_arc_journey_of_a_hero_*`) go in `jeanne_darc.scar`.
- Finding the rest:
    - Log, in a few games per civ, which `GE_AbilityExecuted` events were followed by a blueprint change on their executer within `REREAD_TICKS`. A temporary counter in `ability_executed`, like `try_failed`, is enough.
    - The audit's ability counts (manual/toggle per race) are the checklist. Toggles such as landmark modes and stances are the likely ones.
- Once every civ in the logged games is covered, drop the general re-read. Then an ability with no hook reaches `check_known` like an unhooked landmark (`unknown ability <bp>`), but only for manual and toggle abilities, so always-on ones don't flood `errors`. That needs the set of manual and toggle abilities, which comes from base data, so the plugins list them (or `none_needed` them).
- Risk: an ability that changes a blueprint and isn't hooked leaves a stale blueprint until the next re-read. Keep the general re-read behind a flag until the logs show no misses.
