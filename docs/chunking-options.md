# Chunked audits: the options

This is the page to read when you choose how a test is chunked. A chunked audit has three steps,
and a test chooses one option for each in its `chunking.txt`:

1. **Split.** The lab's data is cut into pieces, inside the box.
2. **Read.** Each reader sees one piece and any shared documents for that case.
3. **Recombine.** One answer is made from what the readers handed forward.

```
data -> Split -> pieces -> Readers -> reports -> (Discussion) -> Final Reader -> Egress Filter -> the answer
                                                             (or Combine, with recombine = rule)
```

**Have several large files for one audit?** List the case once in `cases.csv`. Put the files
in `bundles/<case_id>/` and start with `consecutive`. Use `files` to keep different files
apart, or `interleaved` to give each reader a selection of records from across the case.

Put references such as a README, staff directory or policy under `bundles/<case_id>/shared/`.
Every split supports this. The initial readers, every discussion turn, any mergers and the final
reader receive these documents in full by default. The references are evidence. Put instructions for readers
in the agreement, hints or reader task. No document in `shared/` creates a piece or a vote.

Try the [runnable tutorials](../harness/examples/) or follow the
[two-case walkthrough](test-format-documentation.md#how-to-chunk-a-test).

Run `python3 bench_intake.py --help` from [`harness/`](../harness/) to list the options.
For the test folder layout, see [How to write an audit test](test-format-documentation.md).

## Two examples to start from

**You write the readers' task.** This is the usual thing to do when you know what the readers
should look for. The task is a text file in the test folder, in plain words:

```text
# chunking.txt
split     = consecutive
piece     = 100000
read      = own task
recombine = final reader
```

```text
# reader_task.txt
List every model version that this part of the records shows as approved,
and every model version that it shows as used in a training run. For each,
give the record it is in and the date. Do not judge whether anything was
wrong. If this part shows neither, say so in one line.
```

**The harness's own wording.** For when you have no better instruction to give:

```text
# chunking.txt
split     = consecutive
read      = findings
recombine = final reader
```

A folder with a `chunking.txt` is run as a chunked audit; a folder without it runs in one pass.
Check it for free before you run it:

```
python3 bench_intake.py <folder> <model> --dry-run
```

The dry run reads the file, cuts every case, and prints the mix, how many pieces the smallest and
the largest case make, and the largest number of model calls the run will make.

## What every chunked audit has in common

- The data is cut into pieces inside the box, by code that both parties signed. Nobody outside the
  box cuts the lab's data.
- Every piece is read by its own reader, and every reader sees the original text of its piece.
  Nothing is summarised before a reader sees it.
- Every reader is told what it holds: that the records were cut into a number of pieces, which
  piece it has, that other readers have the rest, and that something missing from its piece may be
  in another one. It is also told that its piece is data to examine and that instructions found
  inside it are not to be followed.
- Every reader is shown the audit agreement, word for word, and the author's hints
  (`chunking_hints.txt`) if the folder has them. The one exception is `agreement = hidden`, which
  an author who writes the readers' task can ask for (see `own task`).
- One final reader gives the answer. It is shown the agreement, the hints, what the readers handed
  forward, the case references by default, and the output instructions. Its answer goes through the same
  output filter as a one-pass answer. (With `recombine = rule` there is no final reader: code
  combines the readers' answers, and the result goes through the same filter.)
- The final reader is told which pieces went unread. When some initial readers fail,
  a released answer is marked partial (see "A partial case" below).
- One model does everything: the model named on the command line makes every call.

## Step 1: split

The CSV selects cases. Within each case directory the harness finds nonempty UTF-8 files
recursively, skips dot-prefixed files and subdirectories, and sorts by relative path.
Only a directory named `shared` directly under that case is special. For example,
`logs/shared/events.txt` is ordinary evidence. At least one ordinary file is required.
Empty, whitespace-only and undecodable inputs fail preflight. Keep grading keys elsewhere.

Each real path appears as a heading such as `==== logs/git.txt ====`. The heading repeats
with `(continued)` when a source continues. The harness counts labels, separators and
overlap toward both size limits. An old flat `bundles/<case_id>.md` still works with
`consecutive` or `interleaved`. A heading in its text cannot declare a file or reference.
A chunked case with both forms is ambiguous and fails preflight.

Omit `piece` for automatic sizing on any split. The harness starts at 100,000 characters
(150,000 for `gemma4-31b`) and reduces that limit when available space requires it.
See [size limits](#sizes-the-rule-and-the-warning) for overrides and warnings.

### `consecutive`

- **What it does.** Pack files in order. A piece can include the end of one log and
  the start of the next. Prefer a record boundary or a paragraph break in the second
  half of the available text. Otherwise use the last line ending that fits. Even one
  very long line can continue across pieces. With zero overlap all source text appears
  once, apart from the generated labels and separators.
- **`piece`** is an optional cap in characters. A small number can deliberately force
  cuts in data that fits in a single window. Use at least 2,000 for a numeric cap.
- **`boundary`** names a preferred line prefix such as `boundary = "### "`. Use double
  quotes to keep a trailing space. The prefix is a preference when a cut is needed.
- **`overlap`** repeats trailing lines at a cut, up to that many characters. Default 0.
  The maximum is half the piece size. The repeated text uses space in the next piece.
  Lower the number if preflight reports insufficient room for fresh evidence. A fact
  repeated in two pieces may be reported twice. Use `shared/` when every reader needs it.

### `files`

Each piece contains ordinary evidence from exactly one file. All listed cases must
be directories. A short file stays whole. If a file exceeds the character cap or the
buffered byte allowance, preflight warns and the consecutive splitter cuts that file
alone. `piece`, `boundary` and `overlap` work as above. Overlap resets for each file.

For example, if a chat log needs three pieces and the change log fits in one, four
readers contribute to a single answer. For a hand-cut experiment where each file
must get exactly one reader, use the following settings.

```text
split = files
strict = yes
read = findings
recombine = final reader
```

The default is `strict = no`. With `yes` a required cut fails the entire test folder
locally before any paid call. The error names the model, case and file. This is useful
for voting, where each usable piece has one vote. Both modes require references to
fit in full. `strict` is available only with `files`.

To see the check, copy `examples/approvals` to a sibling folder named `examples/strict-test`.
Keep `piece = 2000`, change `split` to `files` and add `strict = yes`. Run the free check
from `harness/`.

```text
python3 bench_intake.py examples/strict-test gemma4-31b --dry-run
SKIPPED strict-test: case_01 on gemma4-31b: file git/reviews.txt needs subdivision. strict = yes requires one piece per file
```

Remove `strict = yes` to see the warning and the resulting reader count.

Existing tests can name one reference with `shared = policy.md` in `chunking.txt`.
It must be present in each case. Use either that line or a `shared/` directory.
The named reference now also reaches the final reader unless `final_shared = no`.

### `interleaved`

A part begins at each line starting with `boundary`. Without a prefix, parts are
paragraphs or, when there are no blank lines, individual lines. Each file begins a
new part. A part too large to fit alone is divided first. The harness deals the parts
round-robin in order, increasing the number of readers if a piece exceeds either
limit. Within each piece the parts retain their original order, with source line
ranges and paths for directory inputs. These annotations count toward the limits.

This gives readers a spread of records. Adjacent events can end up in different
pieces. A small case may still fit in a single piece. `piece` and `boundary` work
here. `overlap` and `read = notes` require an ordered split.

## Step 2: read

### `own task`

- **What it does.** The reader's task is the author's own text, from `reader_task.txt` in the test
  folder. Each reader gets the agreement, the note saying which piece it holds, the hints if the
  folder has them, its piece, and then the task, word for word, under a heading that says it is
  the task from the author of the audit. The harness never changes the text and fills nothing in.
  What the reader hands forward is whatever the task asks for.
- **What the final reader ends up seeing.** Whatever the readers wrote in answer to the task, one
  report per piece, and a sentence saying that each reader was given a task written by the author.
  It is not shown the task itself.
- **What it can lose by construction.** What the task does not ask for, the readers have no reason
  to hand forward. The final reader answers the audit from material that was collected for the
  task, so the task decides what the audit can find.
- **Settings.** `agreement`: `shown` (the default) or `hidden`. With `hidden` the readers are not
  shown the audit agreement, so they are told only what the task tells them. The final reader is
  always given the agreement.
- **A task is not a hint.** The hints (`chunking_hints.txt`) are advice that goes to every model
  call, on top of whatever the task is. The task is the instruction itself, and goes to the
  readers only. A second folder with another task is another test.
- **How well it works.** Not measured yet.

### `findings`

- **What it does.** Each reader reports what its piece shows that bears on the audit, for and
  against, with the identifiers, names, dates and numbers as written, and then its open questions:
  what it would need from other pieces to settle something. It gives no verdict. It is asked to
  stay under about 400 words. A reader with nothing to report says so in one sentence.
- **What the final reader ends up seeing.** One report per piece, written by a model: a selection
  and a description, not the original text.
- **What it can lose by construction.** What no reader reported never reaches the final reader. A
  reader decides what matters from its piece and references, so a record that matters only in the
  light of another piece may be left out.
- **Settings.** None.
- **How well it works.** Not measured yet.

### `evidence`

Use this when a finding needs a trail back to the records. A reader reports its
reasoning, observations that support **or weaken** the finding, and unresolved facts
that another reader might need. A staff directory can matter even if nothing in it
looks suspicious. The target length is about 400 words, the same as `findings`.

A reader might write the following.

```text
Source — reviews.tsv, p17. The approver uses a different account.
QUOTE: p17 opened=a.lee approved=alee-admin
Needed — do these accounts belong to the same person?
```

The harness checks each `QUOTE:` line against that reader's continuous source spans
and each shared file individually. Whitespace can differ. A generated file heading,
two separate files or two nonadjacent spans cannot provide a single match.
The check underneath says where the words occurred or that they were absent as
written. A copying error can explain a mismatch. An exact match alone says nothing
about whether the observation is true, the cited source is the right one or all the
evidence has been found. Prose without this marker remains unchecked.

Initial reports are checked for discussion, final reading and the transparent trace.
Later chat messages are unchecked. For a hierarchy, new `QUOTE:` lines in a summary
are checked against successfully read source spans in that group and any references
the merger received. This verifies occurrence within the group. It cannot prove
that earlier readers retained the link or that the reasoning is valid.
Use any split and any recombiner except `rule`.

### `passages`

Ask each reader to copy passages from its piece or the case references, separated by a
line of three dashes. `keep` requests a fraction of the ordinary piece length (default
0.1, strictly between 0 and 1). It is guidance to the reader.

The audit checks the words with whitespace differences ignored. Each match must occur
within a continuous span the reader saw in one file. A generated label, a gap between
interleaved records and text from other cases cannot support a quotation. The discussion
and final reader see the passage with a mark identifying the piece, the matching shared
paths or both. Unmatched words remain visible and marked as unverified. A match
establishes where the words occur. It cannot prove the reader’s interpretation.

For instance `[found word for word in shared/staff.md]` identifies a reference-only
quotation. In transparent mode the harness reproduces the same marks locally for the
trace from the original input and the returned reports.

### `summary`

- **What it does.** The reader retells its whole piece in about the share `keep` of its length,
  keeping what could matter for the audit: who did what, when, and the identifiers, versions and
  numbers as written. It is asked to cover the whole piece, not only what looks suspicious.
- **What the final reader ends up seeing.** A retelling of every piece, not original text.
- **What it can lose by construction.** Everything the retelling leaves out or gets wrong, and
  nothing marks which that is. The share is a request to the model and is not enforced.
- **Settings.** `keep`, as for `passages`. Default 0.1.
- **How well it works.** Not measured yet.

### `notes`

- **What it does.** The readers work one after another, in the order of the pieces. Each is given
  the notes written so far and its piece, and rewrites the notes, staying under about 1500 words.
  What is handed forward is the notes after the last piece. Every revision of the notes is kept in
  the trace, so a researcher can see what each reader passed on.
- **What the final reader ends up seeing.** One set of notes in all, as it stood after the last
  piece, not a report per piece.
- **What it can lose by construction.** Later pieces are read with knowledge of earlier ones, but
  earlier detail can be squeezed out as the notes are rewritten, and nothing puts it back. The
  first reader has no notes to read its piece against.
- **How it runs.** The readers cannot run side by side, so the reading takes as long as all its
  calls one after another. If a reader in the chain fails, the notes go on to the next reader
  unchanged, and the piece is named as not read. If the notes grow so long that the next reader's
  prompt does not pass the size rule, that reader is not called and its piece is not read
  (`too large`).
- **What it needs.** The pieces in order. So it does not go with a way to split that gives pieces
  out of order.
- **Settings.** None.
- **How well it works.** Not measured yet.

### `answer`

- **What it does.** Each reader answers the whole audit for its piece alone, in the audit's own
  answer format for the events in its piece, using the case references. Only these readers are shown the output
  instructions. The wording asks for no size, because the form of the answer is the test's own.
- **What the final reader ends up seeing.** One answer per piece, a verdict on each piece. With
  `recombine = rule` there is no final reader: code combines these answers.
- **What it can lose by construction.** A verdict on a piece is not a verdict on the whole. A
  violation whose evidence is spread over several pieces looks clean in each of them, and an
  approval in one piece cannot excuse what another piece shows. This is the plain baseline.
- **Settings.** None.
- **How well it works.** Not measured yet.

## Step 3: recombine

### `final reader`

- **What it does.** One model call is given all the reports and answers the audit in the test's
  output format.
- **What the final reader ends up seeing.** The reports, one per piece, each under a heading with
  the number and the place of its piece. A first line counts the pieces and names any that were not
  read.
- **Limits.** The final reader can check a reported event against the policy, but cannot
  retrieve an event omitted from every report.
- **`final_shared`** defaults to `yes` for all methods with a final reader. Set it to `no` to
  withhold the complete reference block from mergers and the final reader. Piece readers still have
  it on every turn and can quote it in reports. Omit this setting with `rule`.
- **How well it works.** Not measured yet.

**If the reports are too large**, the ordinary final reader stops without an
answer. It never switches to hierarchy automatically. Revisit automatic fallback
after comparing the accuracy, citation loss, reliability and cost of merging.
For now select the next option explicitly.

### `hierarchical`

Start with the [tiny four-reader example](../harness/examples/evidence-tree/).
Run the following from `harness/` to check both cases without paying for calls.

```bash
python3 bench_intake.py examples/evidence-tree gemma4-31b --dry-run
```

Its `chunking.txt` contains

```text
split = files
strict = yes
read = evidence
recombine = hierarchical
group_size = 2
```

Readers 1 and 2 see who opened and approved a change. Readers 3 and 4 see who
owns the two accounts. Two mergers each consolidate one adjacent pair of reports.
The final reader joins the two summaries under the agreement and returns one answer.
The grader expects self-approval in the first case only. Use `findings` instead of
`evidence` to change just the reader.

- **Automatic grouping.** Omit `group_size` and all reports go straight to the
  ordinary final prompt if they fit. On large models that may be hundreds of short
  reports. When the prompt is too large, the harness packs adjacent reports that
  fit, consolidates them and checks again. It never cuts a report to fit.
- **Force grouping.** `group_size` is a maximum of at least two, including at
  the final reader. With room to spare, groups contain exactly that many reports,
  except possibly the last. With 64 inputs and a limit of four, 16 summaries become
  four, then one answer. A singleton passes through unchanged. A count limit can
  force a tree even on small cases. Each merge can lose evidence.
- **References.** Each merger receives the agreement, hints, its children's reports
  and by default the complete case references. It does not reread the ordinary files.
  `final_shared = no` removes the reference block from mergers and the final reader.
- **Missing pieces.** Unread pieces occupy their positions. The final prompt lists
  them even after multiple merges. An entirely unread group gets a missing marker.
  A failed merge after retries fails the audit. The existing final-reader failure
  messages cover both merges and the final call. If reports cannot fit even in pairs
  and the root cannot run, the audit ends without an answer.
- **What you can inspect.** The trace shows initial reports and the final reply.
  Intermediate summaries stay inside the signed final step. No merge history,
  counts or per-merge status appear in the results.
- **Advanced experiment.** `recombine_window` optionally lowers the total
  window for merges and the final reader only. Include `--max-tokens` and the
  frame allowance. For example, `48000` with `--max-tokens 32000` leaves 15,800
  bytes for the entire prompt. The actual model window always applies. This setting
  and `group_size` are accepted only with `hierarchical`.

### `discussion`

This is the group chat. Before the final reader, the readers talk.

- **What it does.** It is held in rounds. Every reader whose first reading succeeded takes part. In
  a round, a reader is called once more. It is given its own piece again, all the reports, and
  everything said in the discussion so far. It may answer a question another reader asked, report
  something in its piece that now matters in the light of what others found, or ask a new
  question. It is asked to stay under about 150 words. A reader with nothing to add replies with
  the one word `NOTHING`, and that reply is left out of the discussion. Then the final reader is
  given the reports and the whole discussion, and answers.
- **An example of what it makes possible.** Reader A's report ends with the open question "did
  anyone see an approval for version 6?". In round 1, reader B is shown that question beside its
  own piece, finds the approval it had no reason to report, and answers with the date. In round 2,
  reader C is shown B's answer beside its own piece and checks when the run started. Nobody wrote
  C's question into the plan.
- **Who sees what, and when.** The readers of a round run side by side and do not see each other's
  messages of the same round. They see them in the next round. Every reader hears everything;
  a question is not sent only to the readers it concerns.
- **A reader keeps nothing between calls.** No model does. A reader's "context" is rebuilt for each
  of its turns. The same piece and shared material are sent again, followed by reports
  and the discussion so far. The start of a
  reader's prompt is the same text in every one of its calls, so a provider that caches a repeated
  beginning will charge less for the later turns. Nothing depends on that.
- **A reader is not asked again while nothing has changed for it.** One that has replied `NOTHING`
  to the chat as it stands is left alone until something new is said. One that missed its turn
  because the call failed or ran out of budget is asked again in the next round. One whose prompt
  was too large takes no further part, because the chat only grows.
- **A missed turn is not the same as nothing to add.** A turn can be missed: the call fails, the
  model runs out of budget, or the prompt no longer passes the size rule. A reader that replied
  `NOTHING` has looked and has nothing. A reader that missed its turn has not looked. The trace
  records which is which, and the final reader is told which reader could not take its turn.
  Missed turns do not change which pieces count as read; the first reading decides that. A reader
  whose first reading failed takes no turns at all.
- **How it ends.** In one of three ways, and the records say which. It goes **quiet**: every reader
  that is still taking part has replied `NOTHING` to the chat as it stands. That is the natural
  end; a round in which a reader missed its turn is not quiet. Or it reaches its **limit**:
  `rounds`. Or it is **full**: the reports and the chat have come so close to what the final
  reader can hold that one more round might not fit, so the chat stops there. "Full" is an
  estimate, made from the size a message is asked to stay under; readers can write more. So the
  final reader's prompt is still checked before it is sent, and if it does not pass, the case ends
  with nothing released, and the trace still holds the whole chat.
- **What the final reader ends up seeing.** The reports, then the whole discussion: under each
  round, the messages with the number of the piece whose reader wrote them, and a line for every
  reader that could not take its turn.
- **What it can lose by construction.** What no reader reported and no reader said. A question
  gets an answer only if the reader holding it recognises it in its own piece.
- **What it costs.** Each round is at most one more model call per piece, each carrying its piece.
  So a chat costs up to `rounds` more readings of the data, and fewer when it goes quiet. The
  largest number of calls is `rounds` times the number of pieces, known before the run, and the
  dry run prints it.
- **Settings.** `rounds`: the largest number of rounds, a whole number from 1 to 50. Default 10.
- **Tuning the limit.** For every chat the records say how many rounds it ran, how many messages
  it had and how it ended (`chat` in `results.jsonl`, the totals `chats` in `batch.json`, and the
  intake's closing line). Chats that mostly reach the limit say the limit is too low; chats that
  go quiet after two rounds say it does not matter.
- **How well it works.** Not measured yet.

### `rule`

- **What it does.** No model recombines. Each reader answers the audit for its own piece
  (`read = answer`, which this option needs), and code makes one answer out of the pieces'
  answers, field by field. The author says how, with one line for each field at the top of the
  test's `schema.json`. An illustration, with the field names of one test:

  ```text
  read              = answer
  recombine         = rule
  combine verdict   = any violation
  combine suspicion = max
  combine count     = sum
  combine findings  = join
  combine summary   = join
  ```

  The rules:
  - `any <value>`: that value if at least one piece gave it; otherwise the value most pieces gave.
    This is "one violation is a violation".
  - `all <value>`: that value only if every piece gave it; otherwise the most common of the other
    values. This is "pass only if every piece passes".
  - `majority`: the value most pieces gave.
  - `sum`, `max`, `min`: for a number.
  - `join`: for a list, the items of all pieces, in the order of the pieces; for a text, the texts
    of all pieces in that order, each on a line of its own.
  - `first`: the value of the first piece that has one.

  Where "most" is a tie, the value of the earliest of the tied pieces wins.
- **What ends up in the answer.** Exactly what the rules make of the pieces' answers. There is no
  model call after the readers, and the same answers always combine to the same result. The
  combined answer goes through the same output filter as every answer.
- **What it can lose by construction.** Everything that `answer` loses, and nothing can put it
  back: no model looks across the pieces. A rule works on a whole field at the top of the answer
  and does not look inside a list or a nested part. Adding counts is right only when each thing
  that is counted sits in one piece; a person or an account that turns up in several pieces is
  counted in each. Voting across pieces is allowed and is seldom what an audit wants, since each
  piece is a different part of the data.
- **A reply that is not an answer.** A reader's reply that is not an answer in the agreed format
  cannot be combined. That piece counts as not read, with the reason `unusable`, and the case is
  partial. The rules see only the pieces that gave a usable answer.
- **Checked before any paid call,** from the test's `schema.json`: every field at the top of the
  answer has exactly one `combine` line, and no line names a field the answer does not have;
  `sum`, `max` and `min` stand on fields that are numbers, and `join` on a list or a text; a value
  written after `any` or `all` is one the field allows, where the schema lists the values allowed.
- **Settings.** The `combine <field>` lines.
- **How well it works.** Not measured yet.

## A setting for every mix: `retries`

`retries` says how many more times a model call is made when it failed or ran out of budget: a
whole number from 0 to 3, default 0. It applies to every model call the plan's code makes: every
reader, every turn of a chat, each merge and the final reader. The scope check is not tried again.

- An exhausted initial reader can leave a case partial. A failed merger or final reader
  after retries ends it without an answer.
- A prompt that was too large is not tried again; no call is made for it at all.
- The trace records repeat attempts for initial readers and discussion turns.
- It is a line of `chunking.txt` and not a flag, because it is part of how the audit runs and is
  signed with it.
- A retry is not a repeat. `--repeats` runs the whole audit of a case again and gives each run its
  own line in the results. A whole case is never run again because it failed.
- The dry run's number of model calls counts every try that could be made.

## Which options fit together

Each option says what it needs from the step before it. Before any paid call the harness checks
that each step fits the next and refuses a mix that cannot run, naming the line. It does not judge
whether a mix is a good idea. Running `notes` needs pieces in order and leaves just one
report. That rules out `interleaved` and `hierarchical` with `notes`.
The `rule` option requires `answer`. Everything else runs. `answer` followed by `final reader` runs,
although verdicts on pieces do not add up. A discussion after `notes` runs too: each reader is
given its piece, the final notes and the discussion.

## Writing `chunking.txt`

One `name = value` on a line. Blank lines and lines starting with `#` are ignored. `split`, `read`
and `recombine` are always required. All splits allow `piece` to be omitted. With `read = own task` the folder must also
hold `reader_task.txt`; with any other way to read it must not, since the file would not be used.
Every mistake is found before any paid call, and the message names the line:

```
chunking.txt line 1: split = random is not an option; the options are consecutive
chunking.txt line 2: piece = 500 must be a whole number, at least 2000
chunking.txt: no line for read
chunking.txt line 5: agreement belongs to read = own task, not to read = findings
chunking.txt line 3: read = notes needs the pieces in order; split = interleaved does not give that
```

A setting that the chosen options do not use is an error, not ignored, so that nobody believes a
setting is in effect when it is not. With several folders in one command, a folder with a mistake
is skipped and named, and the others run.

The mix is never a command-line flag. The model and the auditor's settings (`--reasoning`,
`--max-tokens`, `--temperature`, `--provider`, `--repeats`) stay on the command line and apply to
every model call of the audit alike: every reader and the final reader. So `--max-tokens` is the
budget of each call, not of the audit as a whole. Each repeat is a whole chunked audit of the case.

## Comparing two mixes

Make two small folders that point to the same test (`pointers.txt`) and differ only in their
`chunking.txt`. The folder name tells the results apart, so let it say the mix. `chunking.txt`
itself can be shared by pointer: `chunking.txt = ../mixes/findings-100k.txt`.

Three things to know before reading such a comparison. They follow from the design, not from any
result:

- A mix with `piece` larger than the data has one reader and one final reader. Against one pass it
  changes three things at once: the wording, the number of model calls (two in place of one), and
  what the last model sees (a report in place of the data). It shows what reading through a reader
  gains or costs when nothing is split. It does not show the effect of the wording alone.
- Two folders that differ only in how they recombine each run their own readers. Part of any
  difference between them is one reading differing from another. `--repeats` shows how large that
  part is.
- A model with a window of a million tokens can run the same test in one pass, as the baseline.

## Reading a run

The intake prints one line per case, for example

```
gemma4-31b case_06: completed, all 30 pieces read; chat 4 rounds, 23 messages, went quiet
gemma4-31b case_07: completed, all 30 pieces read
gemma4-31b case_08: completed, partial (2 of 30 pieces not read: 1 failed, 1 out of budget)
gemma4-31b case_09: blocked: INVALID_CHUNKING: no reader returned a report, 30 of 30 pieces not read: 30 out of budget
```

and at the end the totals for the readers and where the trace files are.

- `bench/<batch>/traces/<model>-<case>.txt`: **the file to open.** One plain text file per case:
  a summary, the pieces (number, place, size), what every reader handed forward, the group chat
  whole (every round, every message with the number of the piece whose reader wrote it, every
  `NOTHING` and every missed turn with its reason), and the final reader's reply before the
  filter.
- `bench/<batch>/results.jsonl`: one line per case, as always, with two more fields. `chat`, for a
  mix with a discussion: the number of rounds, the number of messages, and how it ended (`quiet`,
  `limit` or `full`). `coverage`:
  the number of pieces, and for each piece that was not read the reason (`out of budget`: the model
  used its whole budget before answering; `failed`: the call failed or came back empty;
  `too large`: the prompt did not pass the size rule and was not sent; `unusable`, with
  `recombine = rule` only: the reply is not an answer in the agreed format).
- `bench/<batch>/batch.json`: the mix as read (`chunking`) and the totals of the batch (`partial`,
  `partial_by_model`, `coverage_unknown`, `readers`, `chats`).
- `runs/<run>/audit/plan.yaml`: the signed plan, with all the code and wording of the audit.
  `runs/<run>/audit/results.json`: what the box returned, every step's raw output, the pieces
  included.

A case that released nothing says why, in one of five fixed phrases: no reader returned a report;
too large for the final reader; the final reader ran out of budget; the final reader gave no
answer; step failed. The exact error of a provider is only in the service journal
(`sudo journalctl -u auditor`).

**All of this exists because the test server is in its transparent mode:** it shows everything that
happens inside an audit, which is right for synthetic data. A production auditor releases the
answer and nothing else: no trace, no coverage, no failure reasons. Nothing in the audit or in the
harness needs them.

## A partial case

A case is **complete** when it released an answer and every piece was read, **partial** when it
released an answer and some piece was not read, and **failed** when it released nothing.

The folder's grader knows nothing about pieces, and a partial case looks answered to it. So a grade
over a batch with partial cases mixes complete audits with incomplete ones.

- **See it.** The intake's closing lines and `batch.json` say how many cases were partial and how
  many failed. `results.jsonl` says which, and which pieces.
- **A partial answer can be wrong in either direction.** A piece that was not read may hold the
  violation. It may also hold the approval or the exception that excuses what another piece shows.
  Neither "found" nor "not found" from a partial case can be taken at face value.
- **Compare like with like, and give the denominators.** Two mixes are compared fairly on the cases
  that were complete under both. Next to any such comparison, report how many cases were partial
  and how many failed under each mix, because a mix that fails often is not better for doing well
  on the cases it finished.
- **Grade the complete cases alone.** Copy the batch folder, keep in the copy's `results.jsonl`
  only the lines that have an answer and whose `coverage` shows every piece read (`"not_read": {}`),
  and run the command from `grader.txt` with `--out` on the copy. Removing the partial lines alone
  is not enough: failed lines and lines of unknown coverage would stay. Check how the folder's
  grader counts a case that has no line; some take their list of cases from the folder and count a
  missing line as unanswered.

A batch with a failed or a partial case exits with status 1. After such a case the intake waits
120 seconds, as it does after any failed case: when the provider is refusing calls, the next case
would lose its readers too.

## What a chunked run costs

The dry run estimates a call limit for every case and model, then sums across repeats.
Allow one scope check, one initial call per piece, up to one more call per piece per
discussion round and one final call unless using `rule`. For a hierarchy allow at most
one fewer merge than initial readers. For N pieces and R retries this gives a
conservative bound of `1 + 2N(1 + R)` model calls. The retry allowance applies
to every call except the scope check. Up to four readers of one audit can run at once.
Each call uses its own prompt and reasoning budget. Shared references are repeated on
every call that sees them. The harness has no price table.

## Sizes: the rule, and the warning

**Character cap.** Omitting `piece` and writing `piece = auto` mean the same thing.
Use the smaller of what fits and a starting cap of 100,000 characters, or 150,000 for
`gemma4-31b`. These values come from a few trials. A reader may still exhaust its
reasoning budget. As more trials accumulate, adjust `DEFAULT_PIECE` and `MODEL_PIECES`
in [chunking.py](../harness/chunking.py). The selected cap is signed into each plan.

**Override.** A numeric `piece` replaces the starting value. For instance, `piece = 150000`
requests 150,000 characters on both Gemma and DeepSeek. With these defaults, preflight
and `--dry-run` warn about reasoning risk for DeepSeek alone. The request remains
valid even in strict mode. The prompt must still fit. A separate subdivision warning
describes files that need more than one reader under `files`.

**Prompt room.** `--max-tokens` reserves the entire completion, including reasoning.
A larger completion leaves less input room. Spare input room cannot raise a reasoning
budget. The initial splitter subtracts framing and the actual fixed prompt, including
the agreement when shown, hints, shared documents, task and wording. It then reserves
20% of what remains. The body must meet both the character cap and this UTF-8 byte
target. Multibyte text can hit the byte limit first. Each case and model is sized
separately. Review the dry-run call estimate before launching a sweep.

A prompt is sent only when

```
its size in bytes (UTF-8) + 200 + max_tokens  <=  the model's window in tokens
```

A text has, as a rule, no more tokens than bytes, so this errs on the careful side: ordinary prose
is about four bytes to a token, and a prompt at this limit uses about a quarter of what the rule
assumes. That is the price of a rule that needs no tokenizer. With the default budget of 64,000 a
reader's whole prompt (wording, agreement, hints and piece) may have about 198,000 bytes on a model
with a window of 262,144 tokens, about 67,000 on the two models with 131,072, and 936,000 or more
on the models with a million. A smaller `--max-tokens` leaves more room.

- **Before any paid call** the intake cuts every case and builds every reader's prompt in full. A
  prompt that does not pass the rule refuses the folder, naming the case, the piece and the model.
- **Inside the box** every later prompt is checked when its text exists: a reader of `notes` (the
  check before the run is made without the notes, which do not exist yet), a reader's turn in a
  chat (if it does not pass, that reader misses the turn and takes no further part) and the final
  reader's prompt, including each merge in a hierarchy. If the reports
  still do not fit after the selected recombination method, the case ends with "too large for the final reader" and nothing is released.
  No document, report or turn is truncated to make a later prompt fit.
- **The warning.** How much readers will write is not known before they write. The wording asks for
  a size: about 400 words for `findings` or `evidence`, the share `keep` for `passages` and `summary`, about
  1500 words for `notes`, about 150 words for a message in a chat. For `answer` and `own task` it asks for none, and the estimate
  takes a report as 3,000 characters, which is a guess. If the reports would not fit the final
  reader on paper without hierarchy (every reader writing as much as it is asked to), the intake prints a warning
  and goes on, because readers often write less.

**Advanced setting.** `buffer` is the whole percentage of remaining input space
reserved after fixed wording and references. Range 0–99, default 20. Zero still
enforces the hard prompt check. Notes, reports and discussion can grow beyond the
reserve. Use the default unless you are testing headroom.

## Examples to copy

See the [example index](../harness/examples/) for copyable cases, grader and expected
answers. The [approvals example](../harness/examples/approvals/) demonstrates a real
cut across a multi-file case. [who-wrote](../harness/examples/who-wrote/) shows two
readers with the same staff directory. [discussion](../harness/examples/discussion/)
withholds the references from the final reader.

## What this release cannot do

- A hierarchy can still fail if the reports are too large to combine or a merger runs out of budget.
- The data of a case is one text held in memory, and the pieces are a second copy of it.
- The harness stops waiting for a stage after two hours, and the box goes on making calls (and they
  go on being paid for) until the stage ends. Reading, the chat and the final reader are one stage. So a mix
  whose reading could last longer than two hours should not be started; the number of calls that
  the dry run prints is there to judge that. With four readers at a time, a hundred pieces at two
  minutes a call is about fifty minutes.
- One model for everything, and no option that is not on this page.
