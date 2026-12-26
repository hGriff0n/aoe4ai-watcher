# Writing research notes

A research note records what was found when it was written. It is not authoritative: the codemap states a finding, and links the note, once an [extraction pass](#where-a-finding-goes) or a code change that relies on it puts it there. So, unlike the rest of `docs/`, a note keeps findings, measurements and run results, dated or tied to the run that produced them.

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

## Where a finding goes

- A finding goes first, and in full, in the folder of the topic that discovered it, even when it is about another topic or about shipped code.
- A defect of shipped code also gets an entry in [known_bugs.md](../../plans/known_bugs.md) that links the evidence.
- Docs that describe code changed in the same PR are updated with that code, as always.
- A later, separate extraction pass moves the worthwhile learnings into the core docs.
