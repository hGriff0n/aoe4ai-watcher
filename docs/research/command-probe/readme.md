# Command probe

Question: for everything a player wants to do in a game, which commands can a mod script send to do it, and with what arguments? Start with [drafts/journeys.md](drafts/journeys.md), whose index shows what works and what's missing. Naval play isn't covered for now.

Status: in progress. Three probe runs are in [data/run_report.md](data/run_report.md). Only `LocalCommand_*` functions have been sent; the other channels are surveyed but untried. The probe module is described in [drafts/command-probe.md](drafts/command-probe.md).

Copied from aoe4-ai's unmerged `claude/command-probe` branch (e1635cf, PR #23). The journeys and channel notes were written here. The probe module and its tests below live on that branch and are not in this repo yet.

| Path | What |
|---|---|
| `gamemod/aoe4ai2/assets/scar/cmdprobe.scar` | the console module |
| `modtest-framework/tests/test_cmdprobe.py` | resolver, dispatch, fallback and `bad_arg` tests |
| `code/probe_log.py` | `checklist <log>` builds the run checklist from `CmdProbe_List()` output; `parse <log>` writes the `[CMDPROBE]` lines to a CSV, `data/results.csv` unless `--out` names another |
| [`data/run_report.md`](data/run_report.md) | what each probe run sent and what was observed |
| `data/` | parsed results. Without `--out`, each `parse` overwrites `results.csv` |
| [`drafts/journeys.md`](drafts/journeys.md) | what a player wants to do, step by step: the calls, whether each works for that step, what to try next, and how to confirm it |
| [`drafts/localcommand.md`](drafts/localcommand.md) | every `LocalCommand_*` function: arguments, what was sent and observed, whether the function itself works, and the journeys it serves |
| [`drafts/ai.md`](drafts/ai.md) | the engine's AI functions: what might serve a journey, and what to establish first |
| [`drafts/other-channels.md`](drafts/other-channels.md) | every other way to send a command: script wrappers, state functions, network events, UI, OS input, RPC |
| [`drafts/command-probe.md`](drafts/command-probe.md) | the probe module: console functions, keys, commands and what its checks read |

## Session steps

1. Pick "Next" lines from [journeys.md](drafts/journeys.md), and list the setup they need: buildings, units, age, an AI opponent. Use idle actors, since most checks can't see a change in busy ones.
2. For each line, find the [command](drafts/command-probe.md#commands) that makes the call. If none does, add it to the module first, on the branch it lives on.
3. Build the mod with the module in it, start a skirmish on a fixed map, and type `CmdProbe_List()` in the console. If nothing prints, the module isn't loaded.
4. Send each call with `CmdProbe_Exec`. When a command would try other calls first, the result line's `fn` and `args` say which one was sent. Then check the journey's "Confirm" line, because `ok` and `no_effect` only cover [what the check reads](drafts/command-probe.md#results-and-logging).
5. For an order whose command type isn't known, run `CmdProbe_Monitor()`, give the order through the UI, and read the `event=` lines.
6. Run `python code/probe_log.py parse <log> --out data/<session>.csv`. Fix `error` and `bad_arg` rows and rerun them. For a `no_effect`, look for a mistake in the test, or an effect the check can't see: with either, the call is [Inconclusive, not Failed](drafts/journeys.md#status).
7. Record the run in [run_report.md](data/run_report.md), and what was observed and each function's own status in [localcommand.md](drafts/localcommand.md). Then decide in [journeys.md](drafts/journeys.md) whether each step works: the labels in the entry's table and the status in the index.

Send unit, building and ability orders as at least three civs with different blueprint suffixes, for example English, Japanese and Abbasid. `python code/probe_log.py checklist <log>` turns `CmdProbe_List()` output into a console line for every command and kind of target, to find what the journeys miss.
