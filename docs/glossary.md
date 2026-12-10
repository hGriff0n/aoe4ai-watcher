| Term | Alias | Meaning | Reference | Not to be confused with |
|------|---------|-------|----|-------------------------|
| Agent | | One process of the agent script, launched by the Watcher to play one Agent seat of one game, with id `agent_<seat>`. | [gameshim.md](codemap/aoe4ai/watcher.md#agent-processes) | Bot, AI player |
| Agent script | | The Python script the Watcher runs for each Agent (`--agent-script`); it lives in another repo and only has to accept the agent command line and speak the IPC messages. | [interface.md](interface.md#agent-script-contract) | Watcher |
| Watcher | | The long-running process (`python -m aoe4ai`) that tails AoE4's logs, launches an Agent per Agent seat of each recorder game and relays game signals to it over IPC. | [gameshim.md](codemap/aoe4ai/watcher.md#watcher) | Agent |
| SessionState | | What AoE4's own logs say about a game that an Agent uses (players, map, speed), keyed by name; each key is passed as an agent argument or in a `session_state` IPC message. | [gameshim.md](codemap/aoe4ai/watcher.md#sessionstate) | Snapshot |
| Agent seat | Seat | A player the lobby's Agent Seats options give an Agent, numbered as the log's `Player N`. | [agent_wait.md](codemap/gamemod/aoe4ai2/agent_wait.md#agent-seats) | Lobby slot (`playersetuparray` order) |
| Command vocabulary | | The closed set of game-level commands an Agent can issue (e.g. train, build, attack-move), independent of how they reach the game. | | Action space, API |
| Snapshot | | The game state as the controlled player is entitled to see it, with fog of war applied. | | Full state, game dump |
| TickProvider | State channel | The route by which Snapshots leave the game: delivers the lobby, then each tick once, to an Agent's callbacks. | [interface.md](interface.md#tickprovider-and-ticksnapshot-aoe4aigameshimprovider) | Telemetry, exfil |
| Tick snapshot | | One lobby or tick as a TickProvider delivers it (`TickSnapshot`), marked `late` or `fast_forwarding`. | [interface.md](interface.md#tickprovider-and-ticksnapshot-aoe4aigameshimprovider) | Snapshot (the fog-applied state it carries) |
| Gameshim | | One Agent's TickProvider and CommandSender in one object, plus `ready()` to release the game's start-of-game wait. | [interface.md](interface.md#gameshim-aoe4aigameshimshim) | Game backend |
| Game backend | | What the Watcher needs from the game's mod: setup, the agent seats from the lobby options, and extra agent arguments (`GameBackend`). | [gameshim.md](codemap/aoe4ai/watcher.md#game-backend) | Gameshim |
| Command channel | CommandSender | The route by which commands from the Command vocabulary take effect in the game, whether mod-issued or human-style input. | [interface.md](interface.md#commandsender-aoe4aigameshimcommands) | Input path |
| Silence timeout | | Unpaused time without a live tick after which an Agent's `WatcherIpcClient` ends the game as `silence` (60 s). | [interface.md](interface.md#watcheripcclient-aoe4aiclient) | Watcher's `AGENT_EXIT_GRACE` |
| Trace | | An Agent's per-game record in its trace folder (`agent.log`, `gamestate.jsonl`, `gamestate_filtered.jsonl`, `gamestate_filtered_memory.jsonl`, `commands.jsonl`). | [gameshim.md](codemap/aoe4ai/gameshim.md#traces) | Log, replay |
| Mod test runner | Runner | Python test framework that runs mod SCAR in a Lua 5.3 host against fake SCAR API functions over a test-authored World, without the game. |  | Simulator |
| World | | The plain-data game state a mod test sets up and changes between ticks; the runner's fakes read it. | | Snapshot, fixture |
