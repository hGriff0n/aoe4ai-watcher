# AoE4 AI - Todo Lists

Ongoing work and committed plans for the repository. These should generally be matched with github issues.

See [optimizations.md](./optimizations.md) for todos/plans focused on performance-optimizations. See [ideas](./ideas.md) for theoretical ideas that are not currently committed to implementing. See [research](../research/readme.md) for ongoing research tasks and reports. See [known bugs](./known_bugs.md) for bugs and gaps in shipped code that research found and nobody has fixed. See [unknown gameplay](../research/unknown_gameplay.md) for questions about game behavior (primarily for improving modtest-framework fidelity) and [research scratch](../research/scratch.md) for research ideas.

### Watcher and Library

- Provide messaging functionality for agent's to return error status to watchers
    - Currently, the agent's can reject `session_state` messages in certain conditions (ie. changing `agent_mode` when it isn't `unspecified`)
    - If there are other `session_state` changes in the same request, those are also dropped with no way for the watcher to know they weren't applied
    - Not an issue currently - the watcher doesn't send `session_state` messages as all information is known by agent launch
- Move the rest of the confirmed commands, those that build, cancel a foundation and age up, from the live session's [`commands.py`](../research/command-probe/code/commands.py) into the `aoe4ai` library, now that general gameplay is covered
    - The [core command set](./specs/core-commands.md) says which are in the library already, proposes which of the rest to merge, and lists what is still open. Settle it first
    - Merge `BuildTogether`, `Wall` and gates into `Build`, with its cost check, site check and charge
    - Fix the [known charge and refund bugs](../research/command-probe/drafts/journeys.md#known-charge-and-refund-bugs)
    - Clean up on the way: the site and facing Lua repeated in `Build` and `BuildTogether`, the copies of the charging steps and the wall-merge plan across the docs, and tests that run the generated Lua, charge and refund especially
    - Generalize what was confirmed instead of hardcoding the tested cases, with separate cases only where the call differs, such as a squad or an entity as the target
- Add "meta-knowledge" API
    - What should the API look like?
        - Currently leaning towards GraphQL
        - Needs to be extensible for adding questions in the future
        - Probably needs to be versioned to deal with patch changes
            - Although patches don't generally completely revamp civ play
    - Watcher exposes a general local API server for agents to connect to for general gameplay/meta information
        - Stuff like "build orders for civ X", common strategies, "enemy civ scouting report", etc
        - Not session-scoped as it is not carrying game-specific information
    - Provide internal database schema and base db file as release artifact

### Recorder (and other game mods)

- (Research) Figure out what commands we can send ([probe](../research/command-probe/readme.md))
    - Create an issue per civ to check its buttons and the abilities its player owns ([civ-specific](../research/command-probe/drafts/journeys.md#use-civ-specific-buttons-and-abilities))
    - If needed, test the four [things that may need more testing](../research/command-probe/drafts/journeys.md#main-gaps)
- (Research) Figure out if we should use networking commands instead of `LocalCommand` ([survey](../research/command-probe/drafts/other-channels.md#network-events-and-game-scripts))
- (Research) Investigate how useful `AI_*` commands are for taking actions ([survey and first test](../research/command-probe/drafts/ai.md#what-to-establish-first))
- (Research) Alternative ways of reading gamestate and sending commands than `aoe4ai2`
    - Directly reading game memory
    - Similar approach to `AoE2 Control`
        - Slightly explored in aoe4-ai PR #24
    - computer-use input (clicks/hotkeys/etc) ([costs and uses](../research/command-probe/drafts/other-channels.md#os-input))
    - Screen capture (not likely)

### Modtest Framework

See [modtest.md](./modtest.md).
