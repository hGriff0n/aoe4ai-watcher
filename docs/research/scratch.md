# Research scratch

Research ideas and explorations nobody has committed to yet. Each entry says what to find out and why it would be worth it. An idea someone commits to becomes a topic folder, and its entry here goes.

- **Terrain on other maps.** Play a map with more terrain features than the usual test maps (cliffs, water, elevation, ...) and check that the recording holds them, or that an agent can find them some other way. Worth it because placement and movement depend on terrain the agent may not see.

- **Blueprint names the command scripts go by.** Check the [name patterns](../codemap/gamemod/aoe4ai2/script_helpers.md#what-an-id-names) for villagers, scouts, relics and gathering buildings against every civ's blueprints in the base data. Worth it because a unit or building they miss is refused or sent the wrong call; `unit_dummy_champion_scout_*` already doesn't match the scouts' pattern.
