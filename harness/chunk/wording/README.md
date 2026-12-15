# The instructions given to readers in a chunked audit

These are the texts the harness sends to a model when an audit is read in pieces. Each file is the
exact wording, as plain text. The harness fills the places marked with double brackets and changes
nothing else. A chunked audit uses a few of these files, chosen by the settings in the test
folder's `chunking.txt`.

For what each setting does, see [docs/chunking-options.md](../../../docs/chunking-options.md).

## Which file is used when

Every reader's prompt begins with the same opening and ends with one task.

- `reader_start.txt`: the opening. It gives the audit agreement, says the records were split and
  which piece this reader holds, and then gives the piece. Used on the first read and again on
  every turn of a discussion.

The task that follows the opening depends on `read`:

- `read_answer.txt` (`read = answer`): answer the audit for this piece alone.
- `read_findings.txt` (`read = findings`): report findings and open questions.
- `read_evidence.txt` (`read = evidence`): report findings with copied excerpts on `QUOTE:` lines.
  The harness checks that each excerpt occurs in the text the reader was given. This task also asks
  the reader to keep routine facts another reader may need, so it differs from `findings` in more
  than the quotation check.
- `read_own.txt` (`read = own task`): the task written by the author of the audit, from the test
  folder's `reader_task.txt`.
- `read_passages.txt` (`read = passages`): copy out the passages that matter. The harness checks
  each copy against the piece and adds the source.
- `read_summary.txt` (`read = summary`): retell the piece in fewer words.
- `read_notes.txt` (`read = notes`): readers work one after another, and each rewrites a shared
  set of notes.

What happens after the first read depends on `recombine`:

- `discuss.txt` (`recombine = discussion`): one reader's turn in the discussion. It follows the
  opening, shows every reader's report and the completed rounds so far, and asks the reader to
  answer questions, add what now matters, or ask for something.
- `merge.txt` (`recombine = hierarchical`): combine a group of reports into one report for the
  next level.
- `final.txt`: the final reader. It receives the readers' reports, and the discussion if there was
  one, and answers the audit for the records as a whole. It does not receive the pieces.

With `recombine = rule` no model writes the final answer. Code combines the readers' answers.

## The places the harness fills

- `[[AGREEMENT]]`: the audit agreement from the test folder.
- `[[COUNT]]`, `[[NUMBER]]`, `[[WHERE]]`: how many pieces there are, which one this is, and where
  it sits in the records.
- `[[PIECE]]`: this reader's part of the records.
- `[[MARKS]]`: a short note on source labels, added with `split = interleaved`, where a piece
  holds parts from all over the records.
- `[[HINTS]]`: the author's advice for an audit read in pieces, from `chunking_hints.txt`.
- `[[SHARED]]`: reference documents given to every reader.
- `[[TASK]]`: the author's own task for readers.
- `[[KEEP_PERCENT]]`: how much of its length a summary should keep.
- `[[NOTES]]`: the running notes so far.
- `[[REPORTS]]`, `[[DISCUSSION]]`: what the readers wrote, and the completed discussion rounds.
- `[[WHAT]]`: one sentence telling the final reader what kind of reports it has been handed.
- `[[OUTPUT_INSTRUCTIONS]]`: the answer format from the test folder.

A place is filled once, in a single pass. What is put in is not scanned again, so brackets inside
the records are left as they are.

## Which version a run used

The wording is part of each run's signed plan (`audit/plan.yaml` in the run record), which holds
the full text of every instruction along with the code. The files here were last changed on
12 December 2026, before the study of 13 and 14 December.
