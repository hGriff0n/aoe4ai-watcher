Research notes the code here relies on. They record what was found when they were written and are not authoritative; the codemap is.

- [replay-files/](replay-files/readme.md): how a mod and an outside program exchange data (answered), and the issues found by checking `recorder.scar` recordings against the game (added to as more civs are run).
- [command-probe/](command-probe/readme.md): which commands a mod script can send for each thing a player wants to do, and with what arguments. In progress: 42 player journeys listed, three probe runs and fourteen live sessions done, enough for general gameplay. Main gap: civ-specific abilities, the player-owned ones included.
- [order-queuing/](order-queuing/readme.md): whether an agent can queue several orders for a unit and rely on them. Future work: what four games showed, the designs cut, and the open questions.
- [aoe2-control/](aoe2-control/readme.md): how AoE2Control hooks AoE2 DE, and whether AoE4 allows the same for state, commands and headless play. In progress: report written, RPC spike next.
- [json-api-docs/](json-api-docs/readme.md): trial of the Mod test runner's API reference as JSON instead of Markdown tables.
- [unknown_gameplay.md](unknown_gameplay.md): game behaviors we don't know yet, guesses shipped code makes included, with what we'd change if each hypothesis holds.
- [scratch.md](scratch.md): research ideas and explorations nobody has committed to yet.
- `globals.zip`: the engine's global-environment dump the Mod test runner's data file is built from ([env.md](../codemap/modtest-framework/env.md#the-data-file)). It is data, not documentation.
