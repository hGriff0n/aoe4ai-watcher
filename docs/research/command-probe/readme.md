# Command probe

Question: for everything a player wants to do in a game, which commands can a mod script send to do it, and with what arguments? Start with [drafts/journeys.md](drafts/journeys.md), whose index shows what works and what's missing. Naval play isn't covered for now.

Status: in progress. Three probe runs and eleven live sessions are in [data/run_report.md](data/run_report.md). The user judges that enough is covered for general gameplay, and the next work is the [overseer](../../glossary.md)'s design. The [main gaps](drafts/journeys.md#main-gaps) are civ-specific abilities. Nearly everything sent was a `LocalCommand_*` function; the [other channels](drafts/other-channels.md) are surveyed but mostly untried. The probe module is described in [drafts/command-probe.md](drafts/command-probe.md).

There are two ways to test a call. In a [live session](#live-session), a Claude session sends it from outside the game while the user plays, with no mod change. With the [console probe](#session-steps), the person at the keyboard types it in the game's dev console, and the module logs what its checks saw.

The probe notes were copied from aoe4-ai's unmerged `claude/command-probe` branch (e1635cf, PR #23). The journeys, channel notes and live-session tool were written here. The probe module and its tests below live on that branch and are not in this repo yet.

| Path | What |
|---|---|
| `gamemod/aoe4ai2/assets/scar/cmdprobe.scar` | the console module |
| `modtest-framework/tests/test_cmdprobe.py` | resolver, dispatch, fallback and `bad_arg` tests |
| `code/probe_log.py` | `checklist <log>` builds the run checklist from `CmdProbe_List()` output; `parse <log>` writes the `[CMDPROBE]` lines to a CSV, `data/results.csv` unless `--out` names another |
| [`code/commands.py`](code/commands.py) | what a live session can send besides the library's [commands](../../interface.md#commandsender-aoe4aigameshimcommands): reads, listeners, and the few orders the library doesn't cover |
| [`code/inject.py`](code/inject.py) | sends the library's commands and those of `commands.py` into the running game, and shows the selection and ids to aim them at |
| `code/test_inject.py` | `inject.py` against a fake mod ([how to run](../../testing.md#research-tests)) |
| [`code/test_scripts.py`](code/test_scripts.py) | the scripts of `commands.py` in the Mod test runner ([how to run](../../testing.md#research-tests)) |
| [`data/run_report.md`](data/run_report.md) | what each probe run sent and what was observed |
| [`data/failed_translations.md`](data/failed_translations.md) | translations that failed in a live session, by command, with the likely reason, so that the next attempt builds on them |
| `data/` | parsed results. Without `--out`, each `parse` overwrites `results.csv` |
| [`drafts/journeys.md`](drafts/journeys.md) | what a player wants to do, step by step: the calls, whether each works for that step, what to try next, and how to confirm it |
| [`drafts/localcommand.md`](drafts/localcommand.md) | every `LocalCommand_*` function: arguments, what was sent and observed, whether the function itself works, and the journeys it serves |
| [`drafts/ai.md`](drafts/ai.md) | the engine's AI functions: what might serve a journey, and what to establish first |
| [`drafts/other-channels.md`](drafts/other-channels.md) | every other way to send a command: script wrappers, state functions, network events, UI, OS input, RPC |
| [`drafts/probe-game.md`](drafts/probe-game.md) | the run sheet for what live sessions 8 to 10 left to check in a game: the first ticks' write times, `pending_orders` after a rally by hand, the untested cases of a building's `unit_orders`, and what an opponent sees of a ram or ship |
| [`drafts/command-game.md`](drafts/command-game.md) | the run sheet for what live session 11 left to try of the library's commands: groups destroyed after a script, a gate, orders to units inside or just let out, rallies onto animals, enemies and relics, overlapping orders, and other civs' age-ups |
| [`drafts/command-probe.md`](drafts/command-probe.md) | the probe module: console functions, keys, commands and what its checks read |

## Live session

Test commands in a game the user is playing. They ask in English, usually from a phone; you send the command with [`code/inject.py`](code/inject.py) and they tell you what happened. Run everything from this repo's root:

```bash
uv run python docs/research/command-probe/code/inject.py status                          # game, seat, tick, selection
uv run python docs/research/command-probe/code/inject.py find "town center"              # matching ids, nearest to the selection first
uv run python docs/research/command-probe/code/inject.py send "DropOff([1])" --dry-run   # shows the SCAR; needs no game
uv run python docs/research/command-probe/code/inject.py send "DropOff([50012, 50013])"  # sends; several commands go in one call, each quoted
```

Options such as `--data-dir` go after the subcommand.

### Setup

1. The user starts the Watcher, then an `aoe4ai2` game. A Watcher started later misses the first ticks, and the recording has to be complete.
2. No agent plays the user's seat: its Agent Seats option is off, or the Watcher runs with `--observer-mode`.
3. You run `status` first. Check the seat, that the tick is advancing, and the warnings. If it finds no recording, it prints where it looked; pass the Watcher's own folder as `--data-dir`. `--seat` is the lobby slot, from 1 at the top, and defaults to yours. If the recording's lobby doesn't say which player is you, it asks for `--seat`: pass it to every command. A recording from an older mod build (no `seat_numbering` in its lobby) keeps its own numbers, the log's `Player N`.
4. To test an order that needs an enemy or damage, start the game against an AI opponent. Pass its seat as `--seat` to command its units: orders [work for it](drafts/localcommand.md#orders-for-another-player). With that seat's Agent Seats option on, the mod switches the AI off at the start, so its orders don't compete with yours.

### The loop

1. The user asks for something.
2. Pick the command from the library's [table](../../interface.md#commandsender-aoe4aigameshimcommands) or from [`code/commands.py`](code/commands.py), or [add it](#adding-a-command). Units, upgrades and buildings go by their exact blueprint name, as in the ticks: `unit_villager_1_eng`, not `villager`.
3. [Choose the units](#choosing-units) and find the target's id with `find`. Read the ids again for each request, since the game moves on.
4. Send it and [reply](#the-reply).
5. Wait for the user's verdict. Only their report decides whether it worked or failed: "Ran" means the mod executed the script, not that the units obeyed.
    - **Worked:** note it for [the write-up](#after-the-game).
    - **Failed:** [find out why](#when-a-translation-fails), then send the next attempt.

### Choosing units

1. Units the user names: use those.
2. Otherwise the current selection, whenever it can do the action. The target can come from it too, as in "research here".
3. Otherwise pick them yourself, and say so in the reply.

`status` and `find` show a villager without a `gather_target` as "not gathering", but it may be building or walking. The recording's [`order`](../../codemap/gamemod/aoe4ai2/orders.md#current-order) tells: its type is `idle` for an idle unit.

### The reply

Give the tick, then one bullet for each command you took from the request, as a rough call. Add an indented bullet with the rough SCAR (the function and where the main arguments go, the rest as `...`) only for a command `send` marks `[probe]`, or a use of a `[library]` one listed as [not tried in a game](../unknown_gameplay.md#uses-of-the-librarys-commands-not-tried-in-a-game). The user needs to see which command became which call, not ids or exact arguments. That indented line is what marks a command as untried, so don't label it. Add any errors.

> **User:** send these to gold
>
> **You:** Ran on tick 4120.
> - `Gather(3 villagers, GOLD)`
>
> **User:** worked. now wall the gap next to them
>
> **You:** Ran on tick 4310.
> - `Build(3 villagers, palisade, from one side of the gap, to=the other)`
>   - `LocalCommand_PlayerSquadConstructFence(P, villagers, palisade, start, end, ...)`
>
> **User:** nothing happened

Two messages need care:

- **"was taken by the mod… Don't send it again":** it ran, but no tick reported it. Ask the user what they saw before doing anything else.
- **"a script from another sender is waiting":** delete the file it names only when no agent plays that seat, then send again.

### When a translation fails

Either the arguments were wrong or the command was. Check the arguments first, so that our own mistake doesn't rule out a good call: the ids still exist and are of the right kind (squad or entity), the blueprint was found, the target suits the order, and `send --dry-run` shows the SCAR you meant.

| Reason | Signs | Next attempt |
|---|---|---|
| Wrong arguments | A bad id, blueprint, position or flag, or a mistake in our own SCAR. An error such as "no ability is named …", "… no squad or entity …" or "… not the player's …" points here | The same call, corrected |
| Wrong command | The arguments check out and it still does nothing, or the call has no place for something the order needs, such as a target or a flag | Another call |
| Unclear | You can't tell which | The same call with arguments you can be sure of. It isn't ruled out |

Two causes are easy to miss, because neither raises an error:

- **An ability fires (`GE_AbilityExecuted`) but does nothing.** It probably needs an explicit target, even when that is the unit itself. Try `SquadSquadAbility` with the squads as their own target in place of `SquadAbility`.
- **A command type does nothing through `Squad` or `Entity`.** It may need a number. Try `SquadExt` or `EntityExt`, whose `cmdparam` can be an on flag or an item's number.

Add a note to [`data/failed_translations.md`](data/failed_translations.md), then send the right ids if those were the mistake, or change the translation if it is in `commands.py`. A library command that fails is a finding: note it, and try another call as a [probe command](#adding-a-command).

### Adding a command

Only for something the library doesn't cover. Look first in [journeys.md](drafts/journeys.md) for the calls to try, in [localcommand.md](drafts/localcommand.md) for their arguments, and in [failed_translations.md](data/failed_translations.md) for calls ruled out as the wrong command and argument mistakes not to repeat. Then add to `commands.py` one dataclass and one `@translates(<Command>)` function, copying `CancelProduction`:

- Say in the docstring why it isn't in the library.
- Write one translation only, the one you think works.
- Return `Lua(call, ids)`, with every id that has to be there in the one list `ids`. They can be anyone's, and one that is gone skips the command. A player-level command has none.
- `call` can use the mod's [script helpers](../../codemap/gamemod/aoe4ai2/script_helpers.md), such as `AoE4AIScript_Blueprint`, `AoE4AIScript_Use` and `AoE4AIScript_Order`. It gets its command as `c`. `Lua` only checks that its ids are there; for groups in `c`, return the library's `_Lua` with a `spec`, as `CancelProduction` does.
- Check it with `send --dry-run` before sending. It shows the call with the script helpers and `c`, not the raw `LocalCommand_*` they end in.

`ReadSquad`, `ReadEntity`, `ReadLine`, `ReadMap` and `Watched` report values instead of giving an order. They always answer through a script error, so a read that worked shows as an `ERROR` line and `inject.py` exits 1. `READS` lists the named reads for the first two. A `ReadSquad` expression can also send an order the library refuses, through `order`, and `ReadSquad` and `ReadEntity` can let units out without orders from the mod, through `unload` (see their docstrings). Send `Watch` once per game before `Watched` or `MoveOnUnload`. `WatchBuilds` adds to `Watched` a line for each unit made, with its distance to the buildings you name and what is known of them at that moment.

During the game, edit `commands.py` and `failed_translations.md` yourself. This is the exception to [AGENTS.md](../../../AGENTS.md)'s rule that `doc-writer` makes every change under `docs/`, for those two files only.

### After the game

Delegate the write-up to `doc-writer`: the session in [run_report.md](data/run_report.md), what was observed and each function's own status in [localcommand.md](drafts/localcommand.md), then the decision on each step in [journeys.md](drafts/journeys.md), as the labels in the entry's table and the status in the index. A call that failed as the wrong command can be [Failed](drafts/journeys.md#status); one that failed on its arguments, or for an unclear reason, is Inconclusive. Correct the likely reason in [failed_translations.md](data/failed_translations.md) where a later attempt settled it. Each session gets one PR, after a review by `fidelity`, the aoe4-ai repo's review agent.

## Session steps

For the console probe. A call that needs no check from the module is quicker to try in a [live session](#live-session).

1. Pick "Next" lines from [journeys.md](drafts/journeys.md), and list the setup they need: buildings, units, age, an AI opponent. Use idle actors, since most checks can't see a change in busy ones.
2. For each line, find the [command](drafts/command-probe.md#commands) that makes the call. If none does, add it to the module first, on the branch it lives on.
3. Build the mod with the module in it, start a skirmish on a fixed map, and type `CmdProbe_List()` in the console. If nothing prints, the module isn't loaded.
4. Send each call with `CmdProbe_Exec`. When a command would try other calls first, the result line's `fn` and `args` say which one was sent. Then check the journey's "Confirm" line, because `ok` and `no_effect` only cover [what the check reads](drafts/command-probe.md#results-and-logging).
5. For an order whose command type isn't known, run `CmdProbe_Monitor()`, give the order through the UI, and read the `event=` lines.
6. Run `python code/probe_log.py parse <log> --out data/<session>.csv`. Fix `error` and `bad_arg` rows and rerun them. For a `no_effect`, look for a mistake in the test, or an effect the check can't see: with either, the call is [Inconclusive, not Failed](drafts/journeys.md#status).
7. Record the run as in [After the game](#after-the-game).

Send unit, building and ability orders as at least three civs with different blueprint suffixes, for example English, Japanese and Abbasid. `python code/probe_log.py checklist <log>` turns `CmdProbe_List()` output into a console line for every command and kind of target, to find what the journeys miss.
