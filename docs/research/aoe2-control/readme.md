# AoE2Control and AoE4 game hooking

Status: in progress. The report is written, and the dev ports are identified: `8081` is the SCAR debugger, and `35813` is unknown.

Question: how does AoE2Control hook into Age of Empires II DE, and can the same approach read state from AoE4 and send it commands, ideally with the game in the background or headless?

Hypothesis: a hook into the AoE4 simulation, driven by game time rather than by frames, lets an external program read state and send commands while the window is minimized. A frame-drawing hook could then turn rendering off.

## Files

- [drafts/report.md](drafts/report.md): how AoE2Control works, what protects AoE4, the options for AoE4, and the next spike.

## Files (code)

- [code/rpc_probe.ps1](code/rpc_probe.ps1): tries the autotest client (`HookChannel`) on every port the game listens on. It does not connect yet.

## Next

- Debugger relay: capture the Content Editor's traffic on `8081` (the SCAR debugger) through a logging relay, then write a client that evaluates watch expressions. See [the report](drafts/report.md#next-spike).
- Identify `35813`, the likely autotest server behind `EngineModule` (`SetSimulationRate`, `StepSimulation`, squad commands).
- Look for launch flags that start the autotest server. With `-dev -enableRpc`, the GamesTest default port `4600` is closed, and the autotest client fails on both `8081` and `35813`. A separate flag (an `-autotest`- or `-rpcport`-style option) may be what opens it. Candidates: `AddCmdOptions` and `InitializeAutotestFramework`/`RunAutotestFromConfig` in `EngineModule`, and the strings in `RelicCardinal.exe` near `enableRpc`.
- Background test: in an offline skirmish, minimize the game and check whether the existing SCAR file bridge keeps advancing `World_GetGameTime()`.
