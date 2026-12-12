Backlog for this repo, carried over from aoe4-ai's `docs/plans/PLAN.md`, `todo.md` and `open_questions.md` at the split: the items about the recorder mod, the Watcher, the gameshim library and the Mod test runner.

### Repo split

- Create a `contributing.md` file for contributions
- Document the interface more clearly: improve the doc writer for interface docs, and try progressive disclosure for specific situations ([interface.md](../interface.md))
- Release to the [headless game API thread](https://forums.ageofempires.com/t/request-for-a-headless-game-api-for-age-of-empires-iv-following-the-starcraft-ii-precedent/290482)

### Recorder mod

- Investigate Lua linters/formatters to replace the pygrep pre-commit hooks
- Commands: finish the [command probe](command-probe.md); cancelling units and building walls are still open
    - Whether we can use `LocalCommand_*` for non-seat 1 players. And if not, how can we send commands for other players?
    - Whether we can get meaningful agent fidelity and control using `AI_*` commands
- Civ plugins: all civ-specific code in one file per civ, registered only for the civs in the game (`Player_GetRaceName` at start)
    - Today it is spread through `recorder.scar`: `_PROGRESS` (progress bars), the Jeanne d'Arc blueprint re-read in `_MarkReread`, civ currencies such as `merc_byz`
    - Slots a plugin might fill: state-model reads for the local player, landmark completions (spawned nodes, new bars), extra events, blueprint re-read triggers, currency names
    - Per player, not just local: an opponent's landmark can spawn nodes we see, so plugins register for every player's race, with local-only reads kept local
    - Follows the plugin-style modules in `docs/styleguide/scar.md` (`<Civ>_Register()`); a civ without a plugin gets no special handling
    - Open: what else in the mod can become a civ plugin
- Narrow the remaining blueprint re-reads to the items they change
    - Veterancy re-reads every item of its owner; find which unit line each upgrade changes (the name doesn't say: `upgrade_unit_hospitaller_3_tem` changes `unit_knight_hospitaller_*`, `upgrade_unit_knight_4_sul_ha_tug` knights and lancers), maybe from base data
    - `GE_ConstructionComplete` re-reads every item for every construction by any player; confirm what gates and Mongol packing fire and re-read only that item
    - Confirm in a Jeanne d'Arc game that her level abilities still re-read her blueprint
    - Confirm upgrades outside the `upgrade_unit_<unit>_<tier>` names never change a blueprint (only a Templar vs Sultanate game checked so far)
- Jiangnan Tower free-army progress (Zhu Xi): units and buildings produced in its influence earn progress toward free armies, each costing more than the last, up to 12. Nothing records the progress; the armies arrive as units and are polled
    - Find which state-model key, if any, tracks it: search official SCAR, XAML and the dump mod's output beyond the HUD bindings, and try candidate keys on the tower entity and its owner in a game
    - With no key, it can be computed in the mod or downstream from the resources spent on military units and buildings in its influence, once the formula is known: each army's cost and how it grows to 12
- Meditation Gardens booster `count`: `zhu_xi.scar` has 12, but game_0076 showed 10 boosts (every 240 ticks from tick 2303 to 4462); check base data or a second game before changing it
- Read buildings less often: `poll_all` reads every building in full each tick, and `construction_complete` re-reads all its owner's items, though for most civs a building only changes when it is built, damaged, garrisoned or destroyed
    - Find which building fields change between those events (hp, garrison, `UI_Progress` and other item keys, production queues) and what events mark them, then read a building on those events and on a slow cadence, as wild animals are (`ANIMAL_TICKS`)
    - Civs whose buildings change in place (Mongol packing, gates, Byzantine cisterns, Malian tolls) may need their plugin to keep them on the per-tick read
    - The civ audit's `core` rule for buildings cites `poll_all` and `construction_complete`: update it with the change

### Watcher and library

- Filter each agent's snapshots to its seat's view ([gameshim.md](../codemap/aoe4ai/gameshim.md#filtered-game-log)). The mod already records the full state with a per-player `visible` map on every item; the library passes it on unfiltered, and `gamestate.jsonl` should stay unfiltered
    - Where: in `FileBasedGameShim`, after `TickFileReader` tees each snapshot to the game log and before the agent's callbacks (alongside its confirm hook), so the reader stays seat-agnostic
    - Open: whether the mod's tick deltas can be used as-is, stripping only the items the seat can't see, or need more processing
    - Trial: `VisibilityFilter` writes `gamestate_filtered.jsonl`, folding every item's full state per Agent and tracking the items the seat sees; compare it with `gamestate.jsonl` after test games
    - Items that leave the seat's view are the likely catch: the agent must keep or drop what it last saw, and an item seen once and not sent again must not vanish
    - Also strip `selected`, `on_screen` and `view` unless the seat is the local player, and map the seat (`Player N`) to the tick's player id
- Untangle `disable_command_send` from the Watcher CLI: source it from the config file's `agent` section instead of forwarding it from `--disable-command-send` and `--disable-command-scripts`
    - The recorder switches (`--disable-tick-export`, `--disable-command-scripts`) are there to make the mod workable with alternative game shims, which would then decide their own command sending
    - Forwarding is fine until such a shim exists
- Provide meta-knowledge as a common API the Watcher serves to agents (a queried API is enough; it has no latency need)
- Idea: a `game.py` the Watcher launches per game, which launches the agent scripts. It holds the gameshim and a GameState API that serves each agent its visibility-filtered state, so the mod annotates visibility instead of filtering
    - Its first job: one shared reader per game folds the full state once and pushes each Agent its seat-filtered updates, replacing the `TickFileReader` and `VisibilityFilter` fold every Agent now runs on the same files ([Multi-agent isolation](gameshim.md#multi-agent-isolation)). Needs the Agents to take ticks from it instead of the game folder
- Port mod, game and test attributes to [aoe4world/data](https://github.com/aoe4world/data); look at updating the aoe4-mcp database from it too

### Mod test runner

- Complete stage 3 of the [Simulator](specs/simulator.md); add terrain and more accurate pathfinding; identify known and suspected fidelity mismatches
- Write tests for the aoe4ai2 mod on the runner: rewrite the framework validation tests to use a fake, and move the mod's tests next to its SCAR, with install and run instructions
- A runner CLI so tests can be written in pure Lua (busted/luaunit): the Lua environment setup plus a testing API for mocks
- Split it into its own repo and talk to the modding community about it
- Source the dump from aoe4world data; the dump mod is more useful for documenting the modding API and the simulation, and goes with the runner if it splits

### Research

- Ways of hooking into the game engine (aoe4-ai PR #24), or reverse engineering game code as AoE2 Control does
- Whether a better-than-file channel exists inside SCAR, and whether DataStore is usable as a structured communication path
- Whether computer-use input (clicks, hotkeys) is a viable `CommandSender`, against writing to the mod
- Whether a mod can run a "TAS" by issuing commands directly

### Documentation Improvements

- Remove civ-specific references from gamemod code documentation except where documenting civ-specific functionality
