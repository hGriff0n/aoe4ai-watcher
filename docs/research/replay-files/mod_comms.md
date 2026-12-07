# Spike results

Phase 0 of the agent plan (`docs/plans/PLAN.md` in aoe4-ai).

## Checklist

| Item | Result | Evidence |
|---|---|---|
| `Misc_WriteFile` alias, external reader sees every update | Pass: `scratch:` only; 959/959 writes seen, 0 missed | `aliases.txt`, `stats.txt` (out) |
| `Misc_ReadFile` sees external mid-game changes | Pass: RTT median 88 ms, p95 144 ms | `stats.txt` (rtt_txt) |
| `loadfile` of an externally rewritten Lua file | Pass: absolute path, re-read on every call; RTT median 86 ms | `stats.txt` (rtt_lua) |
| DataStore rewrite: saves visible externally, loads re-read disk | Pass both ways: 960 saves seen, 0 missed; loads pick up external edits | `stats.txt` (ds_out, rtt_ds), `probes.txt` (ds_self_roundtrip) |
| `io`/`os`/`require`/`package`, Lua version | Lua 5.3; no `io`/`os`/`debug`/`package`/`require`/`dofile`; `loadfile` + `load` present | `probes.txt`, `globals.txt` |
| Fog-filtered full entity dump: time, size | ~80-120 ms wall, ~58 KB, ~1240 entities (98% world-owned); leaks world entities through fog | `probes.txt` (dump), `stats.txt` |
| Event stream as a cheaper alternative to full Snapshots | Complement, not replacement: payloads are opaque userdata | `probes.txt` (events, event_counts), `stats.txt` |
| `LocalCommand_EntityBuildSquad` train from a command file | Call succeeded; villager spawn not verified | `probes.txt` (command via) |
| Game time stamped in every Snapshot; wall/game time ratio | Pass: `gt` on every write, ratio 1.000 over 119 s | `stats.txt` |

## Findings

One run on 2026-10-17: English mirror, Dry Arabia, Easy AI, 120 game seconds, 960 ticks at 8 Hz. Watcher polled every 5 ms and sent every 500 ms.

### Files out (`Misc_WriteFile`)

- Only `scratch:` (case-insensitive) works. It maps to `Documents/My Games/Age of Empires IV/Scratch/`. Every other alias, a relative path, and the absolute Scratch path all return 0 bytes **without raising**, so a bad path fails silently.
- Every write was visible to the external reader with no caching: `out` seq 6..960 with 0 missed (seq 1-5 landed before the watcher found the directory). Observed write gap median 127 ms, which matches the 125 ms tick.

### Files in (`Misc_ReadFile`, `loadfile`, DataStore)

- All three inbound channels see external rewrites mid-game, ~238 round-trips each.
- The three RTTs are identical (median 86-88 ms, p95 144, max 163) because the mod reads all three in the same tick and reports them on one line. The latency floor is the tick (0-125 ms wait plus write), not the channel. They can't be told apart at 8 Hz.
- `Misc_ReadFile` is confined to `scratch:`. `loadfile` reads an absolute path anywhere (the repo here) and returns executable Lua, so inbound Commands can be Lua table literals with no parser.
- DataStore: `Game_SaveTextDataStore` writes `Users/*/datastore/<name>.rlt` every tick (968 changes, seq 1..960, 0 missed), and `Game_LoadTextDataStore` re-reads the externally rewritten file each call. Self round-trip (save then load) returned the fresh seq every time. It works as a structured channel, but it adds nothing over `loadfile` plus `Misc_WriteFile`. Binary DataStore was not probed.
- `command via ds` doesn't mean DataStore was faster. All channels saw seq 20 in the same tick, and `ds` came first in `pairs` order.

### Entity dump

NOTE: More comprehensive reports are in the json packaged into ./globals.zip

- Each 1 Hz dump took ~80-120 ms wall (median 120 ms between dumpmark start and end; that gap includes one `Misc_WriteFile`). `os.clock` is missing, so the in-engine `ms` is -1. The wall/game ratio stayed at 1.000, so the sim kept pace, but the dump eats most of a tick. Possible frame hitches were not checked.
- ~1240 entities, ~58 KB (59.6 KB on disk). In the last dump, 1218 of 1244 were world-owned (bamboo, trees, `dynamic_spawn`, trade posts) and 26 were ours. No enemy entities were seen in 2 minutes, which is expected under fog.
- **Fog leak:** `entity_dump` keeps every world-owned entity without a `Player_CanSeeEntity` check, so it exposes resource and gaia positions on unexplored map. That breaks "hidden state never enters a decision context". Phase 1 needs a visibility (or explored-area) check on world entities too. Static world entities should be sent once and diffed, not re-dumped every second.

### Event stream

- 181 `GE_*` events subscribed via `Rule_AddGlobalEvent`, and all succeeded. In 120 s there were 2156 events across 16 types. `GE_PlayerAddResource` (2013) dominates, then `GE_SquadCommandIssued` (61).
- Capped at 50 payloads per type, the log was 23 KB over 94 ticks, against ~58 KB per second for full dumps. But payload fields are userdata (`plyr_mt: 0x...`, `sqd _mt: ...`, `PlayerCommandType(146)`). Each type needs its own serializer (`Player_GetID`, `Squad_GetID`, ...) before it carries anything, and events carry no positions.
- Verdict: events are a cheap trigger and delta source on top of a periodic (diffed) Snapshot, not a replacement.

### Command

- `LocalCommand_EntityBuildSquad(player, tc_egroup, villager_bp)` ran without error once the command file said `train`. `GE_BuildItemComplete` fired 7 times in total, but the payloads don't identify the player, so the queued villager is **unverified**. Next run: log the player's squad count before and after, or check in-game.

### Time

- `World_GetGameTime()` is stamped on every out line, every DataStore save and the first line of every snapshot (`t=`). The game advances 0.125 s per tick, and wall/game was 1.000 on both channels (119.2 s and 119.9 s).

### Stdlib (run 2026-10-17)

- Lua 5.3. `string`, `table`, `math`, `coroutine`, `utf8` exist; `io`, `os`, `debug`, `package`, `bit32` are nil.
- `require` is nil (stripped by SCAR). `import(name)` is SCAR's file importer, not a module loader: `import("os")` in the console fails with a file-not-found SCAR error.
- `loadfile` and `load` are functions; `dofile`, `loadstring`, `setfenv`, `getfenv` are nil in the wincondition environment. `dofile(f)` is just `assert(loadfile(f))()`, which is what the inbound Lua channel already uses.
- `loadfile` takes an absolute path outside the Scratch alias and re-reads the file each call (`rtt_lua` n=238, median 86 ms). It is the only read path not confined to `scratch:`; writes still go through `Misc_WriteFile` into Scratch.
- No wall clock (`os.clock`/`os.time` absent), so in-engine timings are -1 and `watch.py` infers them from file mtimes.
