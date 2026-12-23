# Writing research notes

A research note records what was found when it was written. It is not authoritative: once the code relies on a finding, the codemap states it and links the note. So, unlike the rest of `docs/`, a note keeps findings, measurements and run results, dated or tied to the run that produced them.

## Layout

One folder per question, `docs/research/<topic>/`:

| Path | Holds |
|---|---|
| `readme.md` | The question, a link to its plan, its status (in progress, answered, abandoned), a table of the folder's files, and how to run the topic's tools |
| `drafts/` | Reports and catalogs being written up |
| `data/` | Raw or parsed results the drafts cite |
| `code/` | Scripts that produce or parse `data/`, tools that run the experiment, and their tests. Not shipped: what the research confirms moves to the package |

`data/` records what was sent and what was observed. The verdict drawn from it (works, failed, inconclusive) belongs in `drafts/`: one draft owns the decision. Other drafts hold the facts it rests on, and may give the status of their own subject, such as one function. Link the decision to its facts, and update both in the same change so they agree. When a later run or a second look overturns something a file in the topic says, correct it there in the same change.

A new topic gets a line in `docs/research/readme.md`: the question in one sentence and its status. Keep that line's status current when the topic's changes.
