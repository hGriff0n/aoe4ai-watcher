### Recorder mod

- Replace pygrep pre-commit hooks with lua linters/formatters
    - Hooks are enforcing styleguide naming but current linters don't seem to work as needed
- Load mods in replays
    - Would drastically simplify the process of collecting data as we can use human v. human games
    - Doesn't seem to be possible currently (observer mods are not for replay)
    - Could probably create a "TAS" agent that just replays a sequence of commands from the replay file
    - Or, without the game: `.rec` files are a command stream, so a replay-file TickProvider could feed recorded games through the same Agent for reviews and evals
- Export queues: what each building has queued, and what each unit is ordered to do next. **Not approved for implementation: needs more thought first**
    - Would help these [player journeys](../research/command-probe/drafts/journeys.md): [cancelling production](../research/command-probe/drafts/journeys.md#cancel-a-queued-unit-or-research), [queued orders](../research/command-probe/drafts/journeys.md#queued-orders), [hold or stop](../research/command-probe/drafts/journeys.md#hold-or-stop) and [attacking a chosen target](../research/command-probe/drafts/journeys.md#attack-a-chosen-unit-or-building). The last two need a unit's current order, not only its pending ones
    - Buildings: probably tractable by listening to queue, cancel and complete events, without much polling. To verify first:
        - Which events fire. `GE_BuildItemStart` [never has](../research/replay-files/recorder-issues.md#most-subscribed-events-never-fire), and `GE_BuildItemCancelled` [hasn't been seen](../codemap/modtest-framework/assumed-behaviors.md)
        - Which events name the item. `CMD_BuildSquad` doesn't name the unit, and `CMD_CancelProduction` doesn't name what was cancelled. Research has start, complete and cancelled events, but [`GE_UpgradeCancelled` also fires on completion](../research/replay-files/recorder-issues.md#misleading-events)
        - AI players fire no command events, so their queues would need another source
        - `Entity_GetProductionQueueSize`, `Entity_GetProductionQueueItem` and `Entity_GetProductionQueueItemType` could read the queue after an event, in place of tracking it
    - Units: how to get pending orders, and how to send them in a tick, is unknown. Command events don't say whether an order was shift-queued
    - Visibility: an order would presumably be recorded on the unit, so an opponent who sees the unit would see the order too
        - The opponent should only know which way the unit is moving, not where it's going or what it will do there
        - They may infer more, from vision along the path and a building blueprint they know was placed there. It stays an inference until they see the villagers working on it
        - So exported orders have to be filtered out of opponents' views
        - Open: do building queues need the same filter?

- Record holy-site captures. A prelate captured a site in `game_0085` and the recording showed neither a change on the site nor an event ([command probe](../research/command-probe/drafts/journeys.md#capture-a-holy-site-convert-or-heal)), so an agent can't tell who holds a site

### Watcher / Library

- Split session management into a separate `game.py` script
    - The main benefit is that we can move gamestate processing out of the individual agents and centralize the filtering logic.
    - The game session would provide a server/event channel to each agent which sends out the visibility-filtered ticks
    - Wouldn't need the `agent_null` workaround to have full gamestate logging
    - Does break the current configuration scheme a little bit
        - Unfortunately just makes agents shim-agnostic from the input, can't fix output
- Port mod, game and test attributes to [aoe4world/data](https://github.com/aoe4world/data)
    - look at updating the aoe4-mcp database from it too
- Lazy agent config: let `get_agent_config` templates read values the Watcher only sends after launch (`session_state` over IPC)
    - Calling `get_agent_config` again with a fuller `AgentState` doesn't cover it: code that reads a config value may not have what `AgentState.assemble` needs
    - Open: a config object whose values fill on read from state the client keeps current, and whether a value may change once read
- Fingerprint third-party dependencies in trace headers
    - `fingerprint` skips site-packages, so a dependency upgrade doesn't show in a component's header
    - Upgrade path: add a hash of the agent project's `uv.lock` to the header
- RAII-style ownership of a trace writer, so a replaced implementation can't still be writing after a [swap](../interface.md#swapping-an-implementation)
    - Worth doing if that becomes a problem
- SessionState keys from the `warnings.log` lines the Watcher doesn't read yet ([game-files.md](../game-files.md#session-logs))
- Overseer: refunds when a human shares the agent's seat. `Cancel` in the [core command set](./specs/core-commands.md#cancel) always gives a foundation's cost back, because `Build` charged every one. The game already refunds a foundation the human placed, so cancelling it would pay twice
    - `Build` would have to remember which foundations it charged for, and `Cancel` give back only those. How to remember that from one command script to the next is unchecked
- Building footprints and free sites for the agent. The live session's `Build` [checks a site](../research/command-probe/drafts/journeys.md#place-a-building) and reports a blocked one, but only once it is sent, so the agent needs each blueprint's footprint and a way to find a spot it fits
    - Forest trees block a site; straggler trees don't
    - [`AI_FindConstructionLocation`](../research/command-probe/drafts/ai.md#helpers-that-dont-give-orders) may find a legal spot
- Add fuzziness to tick information
    - Basically, the agent can currently track exact units throughout the entire game, something human players can only do if they specifically plan for it
    - Additionally, the ai can read exact values for any structure/entity at a glance
        - Humans would need to specifically select the entity generally and generally use "health/progress bars"
        - Sometimes even selecting the entity, doesn't give exact numbers
    - This allows the AI to theoretically make micro-perfect gameplay, something we are deliberately trying to avoid in the agent
    - Another option is to only provide tick information based on the "physical" screen of the agent (plus minimap and global alerts)
