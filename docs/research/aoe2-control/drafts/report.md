# AoE2Control and hooking the AoE4 engine

Provisional research (2026-11-24). Nothing here is part of the plan yet.

## Summary

- **AoE2Control** is a launcher that injects a DLL ("CONTROL") into the running AoE2 DE process. Inside the game it hooks D3D11 frame presentation (kiero) and game functions (MinHook), reads game memory through a per-version offset table, and runs sandboxed Lua 5.4 modules on the game thread. External programs drive it over named pipes. Its state copies and its queued commands are pumped once per drawn frame, so the game window has to stay open and not minimized.
- **Copying this into AoE4 is a poor bet.** `RelicCardinal.exe` is wrapped by a protector called Aegis. Aegis virtualizes code, starts in stealth before `main`, and carries block, report and DirectX-permit lists. Community reports say Cheat Engine and trainers crash the game. Finding hook targets inside virtualized code, and getting past a module block list, is far more work than in AoE2. Each patch would break it again, and the report list means detections may reach Relic.
- **AoE4 ships an official RPC channel.** The Content Editor (`EssenceEditor.exe`) attaches to a game started with `-dev -enableRpc` through Microsoft's `GamesTest.Rpc.Client`. That client speaks TCP to a server inside the game, lists the game's remote methods, invokes them by name and subscribes to game events. It needs no injection. Which methods the game exposes is unknown until we connect and list them.
- **The project already reads state and sends commands without hooks.** The SCAR file bridge runs at 8 Hz with about 86 ms round trip ([mod_comms.md](../../replay-files/mod_comms.md)). It is driven by simulation rules, not frames. It may keep working with the window minimized, and that is cheap to test.
- **Headless by intercepting frame drawing** needs an injected DirectX hook. Aegis has a DirectX permit list of 3 entries, so a hook not on that list is what it is built to stop. Lowering render cost without injection (min-spec settings, small window, minimized) is the practical stand-in.

## Method and limits

- `AoE2Control.exe` (1.1.5, 23 MB, SHA-256 `CA54E1…F431` per `release-manifest.json`) was deleted by Windows Defender before analysis. Its EULA (section 3) also forbids reverse engineering. **No disassembly was done.**
- AoE2Control sources: the shipped `THIRD_PARTY_NOTICES.md` and `release-manifest.json`, plus the public docs at aoe2control.github.io (home, getting-started, headless-mode, limits, distribution, lifecycle, commands, ipc-api, agent-bridge, ai-agent-reference). Their internals are inferred from the bundled libraries and the docs' status and error strings. Inferences are marked.
- AoE4 sources: files in the local Steam install, the public type and method names of two .NET assemblies the game ships (read through reflection metadata only, no IL or decompilation), and web searches.

## Part 1: how AoE2Control works

### Components (from THIRD_PARTY_NOTICES.md)

| Library | Role in AoE2Control |
|---|---|
| MinHook 1.x + HDE | Inline detours on functions inside the game (inferred: game loop and command entry points) |
| kiero 1.2.10 | Finds the D3D11 swap chain's `Present` for the render hook; startup shows "Testing D3D11", and "Render Hook Failed" is an exit reason |
| Dear ImGui 1.86, stb_* | In-game CONTROL menu and module drawing (`RenderText`, `RenderLine`, ...) |
| Lua 5.4.9 + sol2 3.3.0 | Module runtime; one Lua state per player slot |
| nlohmann/json, magic_enum | Pipe protocols and settings |
| Monocypher 4.0.3 | Crypto; inferred to sign or verify module packages (the manifest names `modulePackageWriter`/`modulePackageReader` protocols) |
| VMAware | VM detection; purpose not documented |

### Attach

1. The user starts AoE2 DE, then runs `AoE2Control.exe` and clicks START (or uses `--headless`, which only hides the launcher window).
2. The launcher opens the game process and loads CONTROL into it. The docs say only that it "loads CONTROL into another process and reads that process's memory". Exit code 8 is "Injection failed / Process open failed".
3. Attaching fails with exit 7 if the game window is "not open, minimized or smaller than 640x360". The render hook needs a live swap chain.
4. CONTROL reads offsets for the running game build ("Fetching Offsets"). An unknown build fails with "Offset Error: game version … is not supported (rows …)", or comes up as "Partially outdated". The table is per version and has numbered rows. Whether it also pattern-scans is unknown.
5. The launcher reports progress over its status pipe (`launcherStatusWire` protocol 1).

### Runtime

| Callback | When |
|---|---|
| `Load(playerId)` | The slot becomes active, possibly in the main menu |
| `Init()` | Once per match, when game time is above 0 |
| `Update()` | Every *Update Interval* seconds of **game time** (default 1.0); not while paused; missed intervals are dropped |
| `Render()` | Every drawn frame |
| `End(hasWon)`, `Unload()` | Match end, module or CONTROL unload |

- Callbacks run on the game's thread and "the game waits for it". The limit is 1 s per callback.
- Commands act for the module's assigned player. They are meant to be issued from `Update()`, at one per update by default.
- In multithreaded mode, and for the Agent Bridge, commands are **queued and run on the game's next frame**. State is a copy taken before each callback.
- Lua sandbox: base, string, table and math only. No io, os, debug, load or loadfile.

### External interfaces

- **Module IPC:** the module hosts a named pipe at `\\.\pipe\<name>` and exchanges newline-delimited JSON envelopes with external clients. Same PC and same Windows user only.
- **Memory snapshot:** `GetObjectsPtr()` and `GetMapTilesPtr()` return addresses in the game process. The external client then reads them with `ReadProcessMemory` (12-byte object struct, 8-byte tile struct).
- **Agent Bridge:** one pipe per player at `\\.\pipe\AoE2ControlAgentV3.P<n>`, carrying one JSON request and one response per connection. The operations are `status`, `open`, `observe`, `map`, `act` (up to 32 actions such as `gameplay.train.v1` or `gameplay.move.v1`), `query` and `close`. Observe is fog-filtered by default. Requests "wait for the next frame, at most 2 seconds", and "while the game does not draw frames, they answer from the last copy".
- **RMS IDE pipe** (`\\.\pipe\AoE2ControlRmsIdeV1`): starts and ends matches. It is open to any process run by the same user.

### What this means

The game-thread pump is the `Present` hook. Lua `Update()` is scheduled by game time, but the bridge's state copy and its command queue only advance when a frame is drawn. The tool therefore needs a visible window. It is not a headless design.

### Guardrails

- In multiplayer, modules run only with cheats on. If the tool can't tell whether a match is multiplayer, it treats it as multiplayer.
- The Agent Bridge is refused in multiplayer.
- Tournament Mode blocks speed and pause control.
- The docs tell users to add a Defender exclusion, because the launcher "loads CONTROL into another process … as some malware does".

## Part 2: AoE4 findings

### The game binary is protected (Aegis)

`Aegis_RelicCardinal.log` in the install folder is the protector's build log for the shipped `RelicCardinal.exe` (146 MB). It records:

- code virtualization: "Virtualization Successful", 175,324 instructions with 248 fake instructions inserted, a 9.4 MB virtual map;
- "Pre-Main Stealth Startup: Enabled" and "Installed Stealth-Startup";
- RTTI patching of 22,034 objects, which removes most class names a reverse engineer would use;
- lists: an Aegis block list (389 items), a report list (43), a studio block list (6), a notify list (25), a **DirectX permit list (3)**, an "Only-If" permit list (17), and a signed permit list (7).

Reading the lists:

- The block list stops known tools such as debuggers and Cheat Engine.
- The report list sends detections to a server.
- The DirectX permit list decides which modules may hook the graphics API (probably overlays such as Steam and Discord).

The same pattern shows up in the community reports:

- A fearlessrevolution trainer post says the game's anti-cheat crashes it unless cheats are disabled before cutscenes and loading screens.
- A 2021 Steam thread reports anti-cheat crashes for modders.
- Russian sites carry Cheat Engine tables as recent as build 11.1.1201 (April 2025), so memory *reading* has worked at times.

### No public AoE4 hooking projects

No AoE4 equivalent of AoE2Control turned up. The other AoE2 memory tools (Bartender, CaptureAge) have none either. AoE4 community tools avoid the process:

- AoE4_ReplayOverlay reads SCAR `print` output from `warnings.log`.
- aoe4world/overlay uses the web API.
- aoe4-overlay-linux-wayland uses OCR.
- An AI-coach project on the forums states that it does not read memory.

Company of Heroes 3, the other game on Essence, has no public hooking projects either.

### An official RPC channel exists

- callfreak's unofficial API docs: start the game with `-dev -enableRpc`, then in the Content Editor use Script → Attach to get SCAR breakpoints, variable inspection and error output. They warn to remove the flags before playing online.
- The install ships the client side:
  - **`GamesTest.Rpc.Client.dll`** (`Microsoft.Internal.GamesTest.Rpc.Client`, v1.2.0.1000, .NET Framework). `RpcChannel(IPAddress[, int port][, Guid serverId])` opens a TCP socket connection (`RpcSocketTransport`). It exposes `Connect()`, `GetRemoteMethods()`, `InvokeRemoteMethod(name, RpcArchive[, timeout])` and `Subscribe(eventName, handler)`. `RpcArchive` is a named-field bag of primitives, collections, nested archives and binary blobs. Message encoding is JSON, judging by `RpcInvalidJsonException`, with optional compression (`RpcCompressionScheme`).
  - **`Essence.RPC.dll`**: Relic's wrapper, with `IClientConnection`, `IHostConnection`, `SendData` and `SubscribeInvokeMethodHandler`. `EssenceEditor.exe` references it.
- **`Essence.RPC.dll` also holds Relic's autotest client.** `GameConnection` wraps `EssenceGameClient`, from `EngineObjectModel.dll`, around a `HookChannel`. `EngineModule(connection)` then wraps the game's remote methods in about 200 typed calls. A sample:
  - state: `GetWorldEntities`, `GetPlayerEntities`, `GetPlayerSquads`, `GetWorldSquads`, `GetPlayers`, `GetEntity`, `GetSquad`, `CanPlayerSeeEntity`, `HasPlayerDiscoveredLocation`, `GetMinimap`, `GetTerrainData`, `GetGameStats`, `FindPathingDistance`, `FindNearestBuildPosition`;
  - commands: `SquadMoveCommand`, `SquadAttackMoveCommand`, `SquadGatherCommand`, `SquadBuildCommand`, `PlayerPlaceAndBuildCommand`, `EntityQueueBuildItem`, `PlayerUpgradeCommand`, `SquadAbilityCommand`, `SendSquadAttackCommand`;
  - sim control: `SetSimulationRate(int)`, `GetSimulationRate`, `PauseSimulation`, `ResumeSimulation`, **`StepSimulation`** (with a `SingleStepComplete` event), `GetSimulationTicks`, `GetTimeDeltaPerSimulationStep`;
  - match setup: `OpenNewSkirmish`, `SetMatchSetup`, `AddAiToSlot`, `SetSlotRace`, `StartMatch`, `LoadScenario`, `LoadReplay`, `RestartMatch`, `AIControlLocalPlayer`;
  - other: `SendConsoleCommand`, `RunLuaStore` / `GetStringFromLuaStore`, `StartPerformanceBenchmark`, and events `MatchEnd` and `AppStateChanged`.

  If the retail game serves these calls, they cover the whole Agent loop: start a match, read state, send commands, and run faster than real time or step in lockstep. None of it needs SCAR or injection.
- **First connection attempts (2026-11-24, game at the main menu with `-dev -enableRpc`):**
  - The game listens on TCP `0.0.0.0:8081` and `0.0.0.0:35813`, on all interfaces, not just localhost. It also has UDP `9999` open.
  - On connect, `8081` sends an 8-byte header and then `READY 6`. `35813` sends a 17-byte binary message.
  - `HookChannel.Connect` fails on both ports with `XmlException: Invalid byte encoding`, so the client can't parse the reply. `GameConnection.Connect` never completes.
  - The GamesTest client's default port, `RpcSocketTransport.DefaultRpcServerPort = 4600`, is not open.
- **What the Content Editor's Attach actually uses (observed):**
  - `EssenceEditor.exe` connects to `127.0.0.1:8081`.
  - That port is the **SCAR Lua debugger**, not the autotest RPC. The client is `Essence.Editor.ScriptEditor.Controls.Lua.LuaDebuggerConnection`, a `TcpClient` with `DefaultPort = 8081`. Messages are length-prefixed text frames (`ReceiveState` holds a size and a byte list) with a one-character delimiter between tokens.
  - The session runs in `LuaDebugger`, with `k_protocolVersion = 6`, which matches the `READY 6` banner. It supports breakpoints, stepping, call stacks, globals, **watches** (`AddWatch(watch, string expression)`, `ReevaluateWatches`) and **value edits** (`EditValue(variable, string)`).
  - A watch expression is evaluated in the live game's Lua state. So an external client that speaks this protocol can run SCAR expressions on demand, including calls with side effects, without a mod and without injection. The message strings are not yet known.
  - `35813` is still unidentified. Since the autotest client fails there with the same `XmlException`, it is probably the GamesTest autotest server speaking a newer wire format than the `GamesTest.Rpc.Client` 1.2 shipped with the game.
- `App.ini` binds a dev console (`CONTROL+SHIFT+Grave`) and a SCAR console (`Alt+SHIFT+Grave`).

The method list lives in the game. The client gets it at runtime from `GetRemoteMethods()`. Since the editor can attach a SCAR debugger, the game most likely exposes Lua debug and evaluation methods. If it does, an external program can run SCAR in the live game over TCP, with no mod file round trip and no injection. This is unverified.

### What the project already has

The SCAR file bridge, as measured in [mod_comms.md](../../replay-files/mod_comms.md):

- state goes out through `Misc_WriteFile("scratch:…")` and commands come in through `loadfile(<absolute path>)`;
- 8 Hz, with a round trip median of 86 ms and p95 of 144 ms;
- commands such as `LocalCommand_EntityBuildSquad` run from it;
- it runs inside SCAR rules, which follow simulation time.

## Part 3: options for AoE4

| Option | State / commands | Background / headless | Cost | Risk |
|---|---|---|---|---|
| A. MinHook DLL injection (AoE2Control clone) | Full, once hook targets are found | A `Present` hook could skip drawing | Very high: virtualized code with stripped RTTI; redo every patch | Aegis block, crash or report; injection into a protected process |
| B. `-dev -enableRpc` RPC client | Whatever the remote methods expose; likely SCAR evaluation | Same as the game; no render control | Low: an official client DLL ships with the game | Dev flags only offline; method list unknown |
| C. Current SCAR file bridge | Proven (8 Hz) | Driven by sim time, so may work minimized | Done | Needs the mod loaded |
| D. Project Simulator | Full | Truly headless, faster than real time | Ongoing | Fidelity to the real game |

### Headless and background

- AoE2Control can't run minimized because its pump is the frame hook. Options B and C don't depend on frames, so whether they work in the background comes down to whether AoE4's simulation keeps ticking while the window is minimized or unfocused. No source settles that. It is a test, not research.
- To cut render cost without injection, run the game in a small window or minimized with min-spec settings (AoE4 has a min-spec mode). `-windowed -noborder` are community-reported launch flags.
- **Retrofitting headless through `Present`** means option A. Without access to the virtualized engine's render loop, it saves only the final GPU step. The scene would still be built each frame.
- **Faster than real time:** the SCAR API lookup found no sim-rate function. The dev console (`-dev`) may have one; Essence-era Relic games had a `setsimrate` console command. This is untested. The RPC spike should check whether the method list or the console offers one.

### Recommendation

1. Don't build option A. Aegis is built to stop this kind of injection, and the payoff (skipping one GPU step) is small.
2. Run the RPC spike (option B). It is the one route with no injection that may beat the file bridge on latency and could expose console commands such as sim rate.
3. Test option C minimized. If the sim keeps ticking, "background play" already works today.
4. Keep the Simulator as the path to truly headless, faster-than-real-time play. The real game, through B or C, is the ground truth to check it against.

## Next spike

[code/rpc_probe.ps1](../code/rpc_probe.ps1) connects `HookChannel` to every port the game listens on and lists the remote methods into `data/rpc_methods.txt`. It does not connect yet (see the connection attempts above).

Next, learn the debugger protocol by watching it rather than disassembling it. Run a logging TCP relay on another port that forwards to `8081`, attach the editor to the relay through its Attach window (`LuaDebugger.Attach(host, port)` takes a port), then add a watch such as `World_GetGameTime()`. The log shows the handshake and the watch messages, which is enough to write a small client. Port `35813` (the likely autotest server) needs the same treatment once something is found that talks to it.

The full plan, done offline (not signed in to multiplayer):

1. Launch `RelicCardinal.exe -dev -enableRpc` into an offline skirmish.
2. Find its listening port: `Get-NetTCPConnection -State Listen -OwningProcess (Get-Process RelicCardinal).Id`.
3. From PowerShell or Python (pythonnet), load `GamesTest.Rpc.Client.dll` from the install folder and call `new RpcChannel(IPAddress.Loopback, port).Connect()`.
4. Call `GetRemoteMethods()` and record the names.
5. Look for SCAR evaluation or console methods. If one exists, time a round trip that reads `World_GetGameTime()`.
6. Minimize the game and repeat. Record whether game time advances.

## Sources

- AoE2Control docs: https://aoe2control.github.io/ (pages listed under Method)
- AoE4 unofficial API, Content Editor setup: https://callfreak.github.io/aoeiv-unoffical-api/docs/setup-content-editor
- AoE4 trainer and anti-cheat note: https://fearlessrevolution.com/viewtopic.php?t=17948 (search snippet; the page returns 403 to fetchers)
- Modder anti-cheat thread: https://steamcommunity.com/app/1466860/discussions/0/4357790501754856717/
- Cheat Engine tables: https://vgtimes.ru/games/age-of-empires-4/files/cheats/tables/
- AoE4 replay overlay (log-based): https://github.com/kuschAoe/AoE4_ReplayOverlay
- Bartender (AoE2 memory reader): https://github.com/IamFlea/bartender
- AoE4 min-spec mode: https://news.xbox.com/en-us/2021/10/24/age-of-empires-min-spec-mode-more-opportunities-to-play/
- Local: `Aegis_RelicCardinal.log`, `App.ini`, `GamesTest.Rpc.Client.dll`, `Essence.RPC.dll`, `EssenceEditor.exe` in the AoE4 install folder
