# Command probe

Question: which `LocalCommand_*` functions send a working player command from a mod script, and with what arguments? Plan: [drafts/command-probe.md](drafts/command-probe.md). Status: in progress. Runs 1 and 2 are in [data/run_report.md](data/run_report.md).

Copied from aoe4-ai's unmerged `claude/command-probe` branch (e1635cf, PR #23). The probe module and its tests below live on that branch and are not in this repo yet.

| Path | What |
|---|---|
| `gamemod/aoe4ai2/assets/scar/cmdprobe.scar` | the console module (`CmdProbe_Exec`, `CmdProbe_StartSeq`, `CmdProbe_Next`, `CmdProbe_List`, `CmdProbe_Find`, `CmdProbe_Inspect`, `CmdProbe_Monitor`) |
| `modtest-framework/tests/test_cmdprobe.py` | resolver, dispatch, fallback and `bad_arg` tests |
| `code/probe_log.py` | `checklist <log>` builds the run checklist from `CmdProbe_List()` output; `parse <log>` writes `data/results.csv` from the `[CMDPROBE]` lines |
| `data/` | parsed results, one CSV per session (created by `parse`) |
| `drafts/commands.md` | the command catalog: which `LocalCommand_*` call and command type sends each order, with its status |

## Session steps

1. Start a skirmish with the mod on a fixed map and type `CmdProbe_List()` in the console. If nothing prints, the console can't call mod globals; that answers the plan's first open question.
2. Set the control groups `CmdProbe_StartSeq()` lists, then type `CmdProbe_Next()` once per step, doing the setup each `seq next` line names first; `CmdProbe_Retry()` reruns a step after fixing its setup. Each result line's `args` is the call that was sent. For a command x kind the sequence skips, `python code/probe_log.py checklist <warnings.log>` lists a console line for every one.
3. Run `CmdProbe_Inspect()` over berries, gold, stone, fish and trees, and fill `_RESOURCE_NODES` in `cmdprobe.scar` from what it prints.
4. Run `CmdProbe_Monitor()`, then give the orders the probe can't send yet through the UI, and read the `event=` lines for the command enum and parameters.
5. `python code/probe_log.py parse <warnings.log>`, then triage `error` and `bad_arg` rows and rerun.
