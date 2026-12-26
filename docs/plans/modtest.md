# Mod test runner

Committed work on `modtest-framework/`. See the [spec](./specs/mod-test-runner.md).

- [ ] Improve simulation fidelity: complete stage 3 of the [simulator spec](./specs/simulator.md)
    - also need to add terrain and more accurate pathfinding
    - work on identifying known and suspected game fidelity mismatches
- [ ] Add runner cli so tests can be written directly in pure lua (busted/luaunit)
    - Existing lua environment setup plus testing class/api to set mocks/etc
- [ ] Potentially split it out to a separate repo and release it as a general-purpose modding tool
    - Communicate with modding community around the element
- [ ] Source blueprint attributes from aoe4world data repos; keep the dump mod for quick extraction of the modding api
    - The dump mod seems to be more useful as something to help with improving documentation of the modding api and game simulation
    - Probably something to split if I move the modtest-framework to a new repo
