# Writing plans

Plans describe work not done yet. They are scratchpads: nobody reads them to learn how the system works, so they can hold intent, open questions and options.

| File | Holds |
|---|---|
| `docs/plans/readme.md` | The backlog: committed work, grouped by area, usually matched with a GitHub issue |
| `docs/plans/modtest.md` | The Mod test runner's backlog, linked from the backlog's Modtest Framework section |
| `docs/plans/optimizations.md` | Optimizations not committed to: changes that keep behavior the same and make something faster or cheaper. Committed ones are tracked in the backlog |
| `docs/plans/ideas.md` | Any other idea not committed to |
| `docs/plans/known_bugs.md` | Bugs and gaps in shipped code that research found and nobody has fixed, each with a link to its evidence. The change that fixes one deletes its entry |
| `docs/plans/specs/<name>.md` | A spec for one piece of committed work, too big for a backlog entry |

When work lands, delete its entry or spec in the same change; what it taught goes into the codemap. Once an idea or optimization is committed to, move it into the backlog.
