
### Watcher / Library

- **Smaller reappearances:** An item coming back into a seat's sight is resent whole ([gameshim.md](../codemap/aoe4ai/gameshim.md#visibility-filter)). The filter already keeps what the Agent holds of every item out of sight, so it could send only the difference from that copy. Not planned before the `game.py` direction.
- **Query IPC Message:** Allow the agents to proactively ask the watcher/game server for information when they need it
- **The Watcher surrenders for a lost agent:** When an agent is lost but its player is still in the game, the player surrenders. Today an agent that exits mid-game is only logged (`game_over reason=agent_exit`), and nothing ends its player's game.
    - The agent's process can be alive with its communication lost, so the Watcher has to write the `Surrender` command script itself.
    - It likely also has to force-close the agent's process and its children, in case the agent is stuck. Today it kills an agent only after that agent's game is over or when the Watcher stops.
    - Main hazard: two writers for one seat. `CommandScriptWriter` counts `seq` in the agent's process, and the mod runs only a seat's next `seq`, so the Watcher's script could collide with the agent's or wait behind a gap.
    - Suggested order: close the process tree, then work out the next `seq` from the scripts in `executed_script` and those still in the game folder.
    - Open: what counts as lost (missed messages, silence, no commands), without surrendering for an agent that is only slow, reconnecting or paused.

### Recorder mod

- **Trimming Area Checks:** Ensure spawning landmarks/buildings/techs/etc are searching in the minimum necessary area.
- **Reduce Polling Scope:** `GE_ConstructionComplete` re-reads every building for the constructing player. We can probably just check the constructed building, with a civ-plugin hook in case there are any buildings that apply additional effects to surrounding entities.
    - Gate conversion and Mongol unpacking fire it on the changed entity, so those need only that entity. Before relying on it, check when a gate's blueprint actually changes relative to its `core_convert_to_gate` ability, and whether opening, closing or locking a gate fires anything
- **Narrow Veterancy Re-reads:** A veterancy upgrade re-reads every item of its owner, though it changes one unit line (TODO at `recorder.scar`'s `_RereadOwnerHook`). The upgrade's name doesn't say which line (`upgrade_unit_hospitaller_3_tem` changes `unit_knight_hospitaller_*`), so a plugin or base-data map from upgrade to unit blueprints would be needed.
    - Re-reading only on veterancy upgrades assumes no other upgrade changes a unit's blueprint. Confirm it against base data before narrowing further: no upgrade outside the plugins' `veterancy` lists should name a unit blueprint to swap to
- **Reduce Polling Frequency:** `aoe4ai2` defaults to polling entities every tick, only using alternative strategies for specific situations (like trees/etc). We can probably extend that to other entities, like buildings, that don't change much between ticks.
    - Buildings in particular only really change when built/damaged/garrisoned/age_up
        - Gates also have open/close/lock, but those are basically unused anyways
    - Built/garrison/age_up can also likely be switched to event-driven updates
    - Would need some integration with civ-plugins (Mongols, Byzantium, Malians)
    - Auditing script would also need to be updated as it currently relies on `poll_all`
