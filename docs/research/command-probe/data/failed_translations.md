# Failed translations

Translations of a command to SCAR that didn't work in a [live session](../readme.md#live-session), so that the next attempt starts from what is ruled out. The translation in use is in [`commands.py`](../code/commands.py). Calls that failed in the console probe runs are in [localcommand.md](../drafts/localcommand.md).

Each command is an L2 heading, and each attempt an L4 heading under it, in the order tried. Add a new attempt at the end of its command's section. The likely reason is a guess made during the game; the verdict is decided afterwards in [journeys.md](../drafts/journeys.md).

```markdown
## <Command>

#### `<rough SCAR call, the rest as ...>`

- **Sent:** the full SCAR call, with the game and tick
- **Seen:** what the user reported
- **Errors:** from the tick or the game log, or none
- **Likely reason:** why it failed, and what that rules out
```
