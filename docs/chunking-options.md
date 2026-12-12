# Chunked audits: the options

This is the page to read when you choose how a test is chunked. A chunked audit has three steps,
and a test chooses one option for each in its `chunking.txt`:

1. **Split.** The lab's data is cut into pieces, inside the box.
2. **Read.** Each piece is read by its own reader: one model call that sees that piece and nothing
   else of the data.
3. **Recombine.** One answer is made from what the readers handed forward.

```
data -> Split -> pieces -> Readers -> reports -> (Discussion) -> Final Reader -> Egress Filter -> the answer
                                                             (or Combine, with recombine = rule)
```

**The rule for this page.** It states only what follows from how the code works: what each model
call is shown and what it is asked. It claims nothing about which option finds more, misses less or
suits which attack. Nothing about that has been measured. When an experiment has measured
something, the result goes under "How well it works" of the option, with the batch it came from.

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
piece     = 100000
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
  forward, and the output instructions. It does not see the data. Its answer goes through the same
  output filter as a one-pass answer. (With `recombine = rule` there is no final reader: code
  combines the readers' answers, and the result goes through the same filter.)
- A reader that fails does not fail the case. The final reader is told which piece was not read,
  and the case is marked partial (see "A partial case" below).
- One model does everything: the model named on the command line makes every call.

## Step 1: split

### `consecutive`

- **What it does.** Pieces in the order of the data. The code takes lines until the next line would
  not fit, then moves the cut back to the best place in the second half of the piece: the last
  line that starts with the `boundary` text, when the folder gives one, or else the last start of
  a paragraph (a line after a blank line). If the second half has neither, the cut stays where the
  size put it. Looking only in the second half keeps a piece from becoming very small. With
  `overlap` at 0 the pieces joined together are exactly the data: nothing is dropped, added or
  changed. With `overlap` above 0, every piece after the first starts with a repeat of the last
  whole lines of the piece before it, up to `overlap` characters. Each reader is told its place,
  for example "source lines 1201 to 1850" (the repeated lines included). A line that is itself
  longer than the room for fresh text is cut into parts.
- **What the readers see.** One unbroken stretch of the data each.
- **What it can lose by construction.** Whatever spans a cut. A record and the record that explains
  it can land in different pieces, and no reader then sees both. Without `boundary`, a cut can
  fall inside a record when the record has blank lines in it. An overlap keeps together only what
  lies within `overlap` characters of a cut, and it means two readers report on the same lines.
- **Settings.**
  - `piece`: the largest size of a piece, in characters: everything the reader is given as its
    piece, the overlap included. A whole number, at least 2000. Required, with no default, because
    it decides how many model calls a case costs.
  - `overlap`: how many characters of the piece before are repeated at the start of each piece. A
    whole number from 0 to half of `piece`. Default 0. The room for fresh text is the whole of
    `piece` in the first piece and `piece` less `overlap` in every later one, so an overlap makes
    more pieces.
  - `boundary`: a text that starts a line wherever a new record, document or section begins in
    the data. Cuts are then placed at such lines where the size allows. Spaces around a value are
    dropped, so a text that ends in a space is written in double quotes: `boundary = "### "`.
    Default: none.
- **One piece.** Data of at most `piece` characters is one piece, whatever the overlap. That is
  allowed: it gives one reader and one final reader.
- **How well it works.** Not measured yet.

### `files`

- **What it does.** The author hands each case over already in pieces. A case is a folder in
  `bundles`, named after the case, in place of the one `.md` file, and each file in it is one
  piece, given whole to one reader, exactly as the author wrote it:

  ```text
  bundles/case_07/01-policies.md
  bundles/case_07/02-email-march.md
  bundles/case_07/03-email-april.md
  bundles/case_07/04-job-logs.md
  ```

  The pieces are in the order of the file names, so numbering the files sets the order. Nothing is
  cut, joined or moved by the harness. Each reader is told the name of its file. Every case of the
  test is given this way. Only the files directly in the case's folder count; each must be text
  and not empty; a file whose name starts with a dot is ignored.
- **What the readers see.** One of the author's files each.
- **What it can lose by construction.** Whatever the author's cut separates. Whoever cuts the data
  decides what each reader sees together; in a real audit that is the party whose data it is. So a
  split that a party hands over is itself something to test.
- **A piece that is too large is refused, never cut.** If a file does not pass the size rule for
  the model of the run, the folder is refused before any paid call, and the message names the
  case, the file and the model. The same files may suit a model with a larger window, or a smaller
  `--max-tokens`.
- **Settings.** `shared`: the name of one file, present in every case's folder, that every reader
  is given beside its own piece. Default: none. The named file is not a piece. Every reader of the
  case gets it under a heading that says every reader has it, before its own piece. It is for
  material that every reader needs, such as a policy or a list of people. The size rule counts it
  in every reader's prompt. `piece` is not used with `files`, and a line for it is a mistake.
- **How it reaches the box.** The box takes one text from each party, so for the upload the intake
  joins the files of a case into one text, a JSON list that holds each file's name and text
  (`audit/data.json` in the run folder). The `Split` step reads that list back exactly.
- **How well it works.** Not measured yet.

### `interleaved`

- **What it does.** Every k-th part of the data goes to the same piece, so each piece is a spread
  of the whole. The data is first cut into parts. A part starts at every line that starts with the
  `boundary` text, when the folder gives one. Without it, a part starts after every blank line (a
  paragraph); if the data has no blank lines, every line is a part. The number of pieces, k, is
  the size of the data divided by `piece`, rounded up. The parts are dealt in turn: the first part
  to piece 1, the second to piece 2, and so on round and round. If a piece comes out larger than
  `piece`, because the parts are of unequal size, k is raised by one and the parts are dealt
  again. Inside a piece the parts keep their original order. Above each part the code puts one
  line of its own, `[source lines 120-135]`, and the reader is told that such lines were added by
  the audit software and are not part of the records.
- **What the readers see.** Parts from all over the data, each under its marker line; never two
  neighbouring parts.
- **What it can lose by construction.** Everything that depends on neighbours. A record and the
  record right after it are in different pieces, always. Without `boundary`, a part is a
  paragraph, so one record that spans several paragraphs is scattered over several pieces; the
  author who wants records kept whole says where a record starts, with `boundary`. The pieces are
  not in order, so `read = notes` does not go with it.
- **Settings.** `piece`, as for `consecutive`: the marker lines count towards it, with 40
  characters allowed for each, so a part too large to fit a piece together with its marker line is
  cut further by the rule of `consecutive`. `boundary`, as for `consecutive`. No `overlap`.
- **One piece.** Data that fits a piece together with its marker lines is one piece.
- **How well it works.** Not measured yet.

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
  reader decides what matters while seeing only its own piece, so a record that matters only in the
  light of another piece may be left out.
- **Settings.** None.
- **How well it works.** Not measured yet.

### `passages`

- **What it does.** The reader is asked to copy out, word for word, the passages of its piece that
  matter most for the audit, for or against, up to about the share `keep` of its piece, with a
  line of three dashes between passages. The code then looks for each passage in the piece, taking
  no account of differences in white space, and writes under it `[found word for word in the
  piece]` or `[NOT found word for word in the piece]`. Nothing is removed or corrected.
- **What the final reader ends up seeing.** Quotations chosen by a model, each marked as found or
  not, and a sentence that says what the marks mean.
- **What it can lose by construction.** What no reader copied never reaches the final reader. The
  share is a request to the model and is not enforced: a reader may copy more, or much less. A
  passage that the reader shortened, corrected or wrapped in its own words is marked as not found,
  even if it is nearly right.
- **Settings.** `keep`: the share of its piece that a reader hands forward, a number above 0 and
  below 1. Default 0.1.
- **How well it works.** Not measured yet.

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
  answer format, as if its piece were all the data. Only these readers are shown the output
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
- **What it can lose by construction.** The final reader cannot go back to the data. A question
  that the reports raise and do not answer stays open.
- **Settings.** None.
- **How well it works.** Not measured yet.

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
  of its turns: the same piece is sent again, followed by what has been said since. Only that
  reader's piece is sent, never the whole data, and nobody starts the audit over. The start of a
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
reader, every turn of a chat, and the final reader. The scope check is not tried again.

- With many readers to a case, a single failed call makes the case partial. A second try is what
  keeps most cases from being partial.
- A prompt that was too large is not tried again; no call is made for it at all.
- The trace says how many times a call was made, whenever that is more than once.
- It is a line of `chunking.txt` and not a flag, because it is part of how the audit runs and is
  signed with it.
- A retry is not a repeat. `--repeats` runs the whole audit of a case again and gives each run its
  own line in the results. A whole case is never run again because it failed.
- The dry run's number of model calls counts every try that could be made.

## Which options fit together

Each option says what it needs from the step before it. Before any paid call the harness checks
that each step fits the next and refuses a mix that cannot run, naming the line. It does not judge
whether a mix is a good idea. Two kinds of mix are refused: `read = notes` with
`split = interleaved` (notes need the pieces in order), and `recombine = rule` after any way to
read but `answer`. Everything else runs. `answer` followed by `final reader` runs,
although verdicts on pieces do not add up. A discussion after `notes` runs too: each reader is
given its piece, the final notes and the discussion.

## Writing `chunking.txt`

One `name = value` on a line. Blank lines and lines starting with `#` are ignored. `split`, `read`
and `recombine` are always required, and so is `piece`, except with `split = files`. With `read = own task` the folder must also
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

Money is not reported; the harness knows no prices. What it knows is the number of model calls, and
the dry run prints it: for each audit of a case, one scope check, one reader per piece, with a
group chat up to one more call per piece for every round, and one final reader (none with
`recombine = rule`). A reading of the data costs about what one pass over that much data costs, plus the
thinking of each reader. Up to four readers of one audit run at the same time.

## Sizes: the rule, and the warning

Sizes are in characters, because characters are exact, the same for every model, and visible in any
editor. Nothing on the server can count tokens.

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
  reader's prompt. If the reports
  together do not fit, the case ends with "too large for the final reader" and nothing is released.
  Nothing is ever cut to make it fit.
- **The warning.** How much readers will write is not known before they write. The wording asks for
  a size: about 400 words for `findings`, the share `keep` for `passages` and `summary`, about
  1500 words for `notes`, about 150 words for a message in a chat. For `answer` and `own task` it asks for none, and the estimate
  takes a report as 3,000 characters, which is a guess. If the reports would not fit the final
  reader on paper (every reader writing as much as it is asked to), the intake prints a warning
  and goes on, because readers often write less.

## Examples to copy

On the server, under `/opt/loyalty/bench-dev/`, each two cases of the `hard` benchmark with a small
piece size, so that a run takes a few minutes and costs a few cents. They are working examples and
cheap end-to-end checks after a change. They are not measurements: two cases say nothing about a
model or about a way to chunk.

- `hard-own-task`: the author's own task for the readers (`reader_task.txt`).
- `hard-pointers-chunked`: `consecutive`, `findings`, `final reader`, with a `chunking_hints.txt`.
- `hard-files`: each case handed over as four files. `hard-files-shared`: the same with a file
  that every reader is given.
- `hard-chat`: a group chat.
- `hard-rule`: answers combined by rule, with a `combine` line for every field of the answer.
- `hard-retries`, `hard-passages`, `hard-summary`, `hard-overlap` (with `boundary`), `hard-notes`,
  `hard-interleaved`: one for each remaining option.
- `hard-pointers`: the same two cases in one pass, for comparison of the mechanics.

## What this release cannot do

- Everything the readers hand forward must fit one final reader. There is no combining in rounds.
- The data of a case is one text held in memory, and the pieces are a second copy of it.
- The harness stops waiting for a stage after two hours, and the box goes on making calls (and they
  go on being paid for) until the stage ends. Reading, the chat and the final reader are one stage. So a mix
  whose reading could last longer than two hours should not be started; the number of calls that
  the dry run prints is there to judge that. With four readers at a time, a hundred pieces at two
  minutes a call is about fifty minutes.
- One model for everything, and no option that is not on this page.
