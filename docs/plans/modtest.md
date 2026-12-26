# Mod test runner

Committed work on `modtest-framework/`. See the [spec](./specs/mod-test-runner.md).

- [ ] Improve simulation fidelity: complete stage 3 of the [simulator spec](./specs/simulator.md)
    - also need to add terrain and more accurate pathfinding
    - work on identifying known and suspected game fidelity mismatches
- [ ] Make the Simulator match the game where a row of [assumed-behaviors.md](../codemap/modtest-framework/assumed-behaviors.md#simulator-mechanics) is marked contradicted
    - Building charges and refunds (the `construction` rows). Until then a mod test that places a building sees a charge and a refund the game may never make
        - `LocalCommand_PlayerSquadConstructBuilding` never charges
        - `LocalCommand_PlayerPlaceAndConstructEntitiesPlanned` charges only when a builder gets near the site, with `payOnApply` `true`, and never with `false`
        - A cancel refunds only what the game charged
    - Player upgrades that no building produces, such as an Ottoman vizier point (the `LocalCommand_PlayerUpgrade` row): complete them on the command's tick
- [ ] Add runner cli so tests can be written directly in pure lua (busted/luaunit)
    - Existing lua environment setup plus testing class/api to set mocks/etc
- [ ] Potentially split it out to a separate repo and release it as a general-purpose modding tool
    - Communicate with modding community around the element
- [ ] Source blueprint attributes from aoe4world data repos; keep the dump mod for quick extraction of the modding api
    - The dump mod seems to be more useful as something to help with improving documentation of the modding api and game simulation
    - Probably something to split if I move the modtest-framework to a new repo
