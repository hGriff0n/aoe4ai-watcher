### Recorder mod

- Replace pygrep pre-commit hooks with lua linters/formatters
    - Hooks are enforcing styleguide naming but current linters don't seem to work as needed
- Load mods in replays
    - Would drastically simplify the process of collecting data as we can use human v. human games
    - Doesn't seem to be possible currently (observer mods are not for replay)
    - Could probably create a "TAS" agent that just replays a sequence of commands from the replay file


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
- Replay-file gameshim: `.rec` files are a command stream, so a gameshim that reads them could feed recorded games through the same Agent for reviews and evals
- More SessionState from `warnings.log`: it also logs age-up start and finish and the AI players' types, each a candidate SessionState key once an Agent has a use for it
- Add fuzziness to tick information
    - Basically, the agent can currently track exact units throughout the entire game, something human players can only do if they specifically plan for it
    - Additionally, the ai can read exact values for any structure/entity at a glance
        - Humans would need to specifically select the entity generally and generally use "health/progress bars"
        - Sometimes even selecting the entity, doesn't give exact numbers
    - This allows the AI to theoretically make micro-perfect gameplay, something we are deliberately trying to avoid in the agent
    - Another option is to only provide tick information based on the "physical" screen of the agent (plus minimap and global alerts)
