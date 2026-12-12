# How to write an audit test

Create one named folder per test. A test can cover several cases that use the same audit agreement and answer format.

Start with the [tiny runnable examples](../harness/examples/). Each row in `cases.csv` selects one
independent audit per model and repeat. Cases share the question, answer format and settings.
Each case has its own evidence. The [chunking instructions](#how-to-chunk-a-test) are optional.

## What goes in the folder

Supply these six parts, either directly or by pointer:

- `audit_agreement.txt` — Give the auditor its question, the scope of the audit, and the rules for deciding what counts as a violation.
- `output_instructions.txt` — Describe what the auditor should include in its final answer.
- `schema.json` — Define the same answer as a JSON object using the schema features the harness supports.
- `cases.csv` — Include a header with a `case_id` column and at least one case. Give each case its own ID.
- `bundles/<case_id>.md` — Supply one text export for a one-pass audit. Chunked tests can also use `bundles/<case_id>/` with several files.
- `grader.txt` — Give the command that grades the answers. Omit `--out`; the harness adds it with the batch path. Include any answer keys or other files your grader needs. Only the grader sees those files.

For a portable Python grader, include `grade.py` beside `grader.txt` and write `python3 ./grade.py`
in `grader.txt`. The intake runs that script from the prepared batch and supplies `--out`.
The [example grader](../harness/examples/who-wrote/grade.py) reads the expected column from
the case list and checks the returned boolean. Keep answer keys outside `bundles/`.

## How to reuse part of another test

To try a different audit question on the same data, create a second folder with its own agreement. Point to the parts it shares with the first test. Each variation is then a test you can name and run separately.

For example, if the original folder is a sibling named `baseline`, the new folder can reuse its case list and all its evidence with these two lines in `pointers.txt`:

```text
cases.csv = ../baseline/cases.csv
bundles = ../baseline/bundles
```

Each line reads `destination = source`. Use forward slashes on both sides.

- The **destination** is where the part belongs inside this test. It can name a whole folder or one file, such as `bundles/case_07.md`. Absolute paths and `..` are invalid here. Supply each destination once, either in the folder or by pointer.
- The **source** is a path relative to the original folder containing `pointers.txt`. It may use `..` to reach a sibling. Absolute paths are invalid. Point directly to an existing file or folder. The harness does not follow a second test's pointer to find it.
- Blank lines and lines starting with `#` are ignored. The harness checks pointers before any paid call. A mistake stops the run and the error names the line to fix.

The harness copies shared parts into the batch folder under their destination names and keeps `pointers.txt` there as a record of their sources. Use that complete batch copy if your own tool needs all the inputs together. A folder used only to store shared parts can stay out of the list of tests to run.

## How to chunk a test

**For several large files in one audit, start with `consecutive`.** The author supplies the
files and the case list. The harness cuts the ordinary evidence inside the signed audit. Add
these three lines to `chunking.txt`. Leave out the file altogether for a one-pass audit.

```text
split     = consecutive
read      = findings
recombine = final reader
```

Here is the [approvals test](../harness/examples/approvals/). Its `pointers.txt` supplies
the grader from the sibling `who-wrote` example.

```text
approvals/
    audit_agreement.txt
    output_instructions.txt
    schema.json
    pointers.txt
    cases.csv
    chunking.txt
    bundles/
        case_01/
            shared/
                README1.md
                policy/approvals.md
                staff.md
            git/changes.txt
            git/reviews.txt
            messages/january.txt
        case_02/
            shared/directory.txt
            Evidence2a.txt
            Evidence2b.txt
```

The two rows in `cases.csv` ask for two answers. Only `case_id` selects cases.
This example also has an `expected` column for the local grader.

```csv
case_id,expected
case_01,true
case_02,false
```

The runnable example adds `piece = 2000` to demonstrate a cut with a few kilobytes.
In case 01 one reader sees the change being opened and the next sees the approval.
Both receive the README, approval rule and staff list. The second reader sees the
source heading `==== git/reviews.txt (continued) ====`. The final reader receives
both reports and the same three references. Bob controls both accounts, so the
answer is `{"self_approved": true}`. In case 02 the two small evidence files fit
together. Its own directory assigns the approval to Joe, so the answer is
`{"self_approved": false}`. Neither case receives the other case’s references.

From [`harness/`](../harness/), first inspect the options and run the free check.

```bash
python3 bench_intake.py --help
python3 bench_intake.py examples/approvals gemma4-31b --dry-run
```

To submit the two audits to a configured server and run the grader, use the paid command.

```bash
python3 bench_intake.py examples/approvals gemma4-31b
```

### Choosing the split and the shared material

| Goal | Setting |
| --- | --- |
| Pack many files in order and cut long files automatically | `split = consecutive` |
| Spread records across readers while keeping source labels | `split = interleaved` |
| Keep different files apart, even when two small files fit together | `split = files` |
| Require exactly one piece per ordinary file or fail before paying | `split = files` and `strict = yes` on separate lines |

- For any split, put references under the **case’s** `shared/`. A file here goes to
  every reader of that case, including on discussion turns. It never gets its own
  reader or vote. A README outside this directory is ordinary evidence.
- `final_shared = no` withholds the full references from mergers and the final reader. Reports
  may still quote them. Omit this setting with `recombine = rule`, which has no
  final reader. The default for all methods with a final reader is `yes`.
- The harness discovers nonempty UTF-8 files recursively in relative path order.
  Dot-prefixed files and directories are skipped. Only `shared/` at the root of a
  case is special. Give each listed case at least one ordinary file. Invalid text
  and ambiguous cases with both `<id>.md` and `<id>/` fail local checks.
- `consecutive` and `interleaved` also accept an existing flat `<id>.md` export.
  To give it references, move it into `<id>/` beside `shared/`. Headings inside
  flat text never select files automatically. `files` requires a directory.
- Under `files`, a large file is split in order with a local warning unless strict
  mode is on. Each piece stays within that file. Legacy `shared = filename` still
  works with `files`. Choose either that line or the directory for a given case.
- Omit `piece` for model-aware sizing. A numeric cap of at least 2,000 characters
  overrides the starting value. Available room can still reduce it. `boundary = "### "`
  prefers lines starting with that prefix. `overlap` repeats trailing lines up to a
  character limit with `consecutive` or `files`. With `files` it resets at each file.
  See the [size calculation](chunking-options.md#sizes-the-rule-and-the-warning).

### Reading and recombining

Each line reads `name = value`. Blank lines and lines starting with `#` are ignored.
Use `findings` for a general report, `evidence` for findings with checked excerpts, `own task` for your own instructions, `passages`
for checked quotations, `summary` for a shorter retelling, `notes` for running notes,
or `answer` for an answer per piece. A final reader can answer from reports or after
a discussion. For many reports use `recombine = hierarchical` to consolidate
adjacent groups as needed. Add `group_size = 2` to force pairs when more than
two reports are available. Without it, fitting reports go straight to the root.
See [the four-reader example](../harness/examples/evidence-tree/) and
[how grouping works](chunking-options.md#hierarchical). Fixed rules can combine `answer` outputs directly. The same grader
receives one result per audit.

One more line works with every mix: `retries = 1` (up to 3). A model call that failed, or in which the model used its whole budget before answering, is then made again that many more times. Without the line no call is made twice.

With `read = own task`, put your task in a file `reader_task.txt` in the folder. Each reader gets the audit agreement, a note saying which piece it holds, your hints if you wrote any, its case references, its piece, and then your task, word for word. The harness never changes your text. If the readers should know only what your task tells them, add the line `agreement = hidden`: the readers are then not shown the audit agreement. The final reader always is. A task is not a hint: the task is the readers' instruction, and hints are advice that goes to every model call on top of it.

The choices mix freely. The harness checks before any paid call that each step fits the next, and refuses a mix that cannot run, naming the line: `read = notes` needs the pieces in order, which `interleaved` does not give, `recombine = rule` needs `read = answer`, and `hierarchical` cannot use running `notes`. From [`harness/`](../harness/), `python3 bench_intake.py --help` lists every option, and the [chunking guide](chunking-options.md) explains each: what it does, what the final reader ends up seeing, and what it can lose.

Before running, add `--dry-run`. It checks the file and prints how many pieces each case makes and an upper bound on model calls, at no cost. A mistake in `chunking.txt` is named with its line. A reference block that leaves no room for evidence fails before submission. Review warnings about cuts and reasoning budgets.

To try the same test chunked another way, do not edit `chunking.txt` back and forth. Make a second folder that points to everything in the first and has its own `chunking.txt`:

```text
# pointers.txt of the folder approvals-passages
bundles                 = ../approvals/bundles
cases.csv               = ../approvals/cases.csv
audit_agreement.txt     = ../approvals/audit_agreement.txt
output_instructions.txt = ../approvals/output_instructions.txt
schema.json             = ../approvals/schema.json
grader.txt              = ../who-wrote/grader.txt
grade.py                = ../who-wrote/grade.py
```

The folder name is what tells the results apart, so pick a name that says how the test is chunked. Nothing about chunking is a command-line flag.

### A group chat between the readers

With `recombine = discussion` the readers talk before the final reader answers:

```text
split     = consecutive
piece     = 100000
read      = findings
recombine = discussion
```

After every reader has reported on its piece, the chat runs in rounds. In a round each reader is called again. It is given its own piece and case references once more, all the reports, and everything said so far. It can answer a question another reader asked, report something in its piece that now matters, or ask something new. A reader with nothing to add says so and is left alone until something new is said. So reader B can hear a finding from reader A, look at its own piece again, and answer a question nobody knew to ask beforehand.

The chat ends when nobody has anything more to add, or after 10 rounds, or when one more round might no longer fit the final reader. A line `rounds = 4` sets another limit, from 1 to 50. Then the final reader answers from the reports and the whole chat.

A round costs up to one more model call per piece, each carrying its piece, so a chat can cost up to `rounds` more readings of the evidence. `--dry-run` prints the largest number of calls. You can read the whole chat of every case afterwards in its trace file (see "Reading the results of a chunked test").

### Combining the pieces' answers by a fixed rule

With `read = answer` and `recombine = rule` no model recombines. Each reader answers the audit for its own piece in your output format, and code makes one answer out of those answers, field by field. You say how, with one `combine` line for every field at the top of your `schema.json`:

```text
split             = consecutive
piece             = 100000
read              = answer
recombine         = rule
combine verdict   = any violation
combine suspicion = max
combine count     = sum
combine findings  = join
combine summary   = join
```

The rules:

- `any <value>` — that value if at least one piece gave it; otherwise the value most pieces gave. This is "one violation is a violation".
- `all <value>` — that value only if every piece gave it; otherwise the most common of the other values. This is "pass only if every piece passes".
- `majority` — the value most pieces gave. A tie goes to the earliest piece.
- `sum`, `max`, `min` — for a number.
- `join` — for a list, the items of all pieces in the order of the pieces; for a text, the texts of all pieces, each on its own line.
- `first` — the value of the first piece that has one.

The harness checks the lines against your schema before any paid call: every field has exactly one line, `sum`, `max` and `min` stand on numbers, `join` on a list or a text, and a value after `any` or `all` is one the field allows. A reader whose reply is not an answer in your format cannot be combined; its piece counts as not read and the case is partial. The combined answer goes through the same output check as every answer.

Three limits. A rule works on a whole field at the top of the answer and does not look inside a list. `sum` is right only when each thing that is counted sits in one piece; a person or an account that turns up in several pieces is counted in each. And a vote across pieces is seldom what an audit wants, since each piece is a different part of the evidence.

### Advice for the readers: `chunking_hints.txt`

Use `chunking_hints.txt` for plain-English advice that helps when the evidence is read in pieces. For example: “An exception may appear in a later thread. Keep the thread ID and effective date with the passage it explains.” In a chunked test every reader and the final reader are given your hints, word for word. A test without `chunking.txt` ignores the file.

Write hints that apply however the evidence is chunked. If a rule changes the verdict, put it in `audit_agreement.txt` so it applies to every run.

### Reading the results of a chunked test

A reader can fail: the model spends its whole budget thinking, or the call fails. The case is then **partial**. If some readers succeed, the final reader is told which pieces were missed. If none succeed, the case releases no answer. A partial answer can be wrong in either direction, because the piece that was not read may hold the violation or the record that excuses it. The harness prints how many cases were partial, `results.jsonl` says for each case how many pieces there were and which were not read (`coverage`), and `batch.json` has the totals. Your grader sees a partial case as an answered case.

Intermediate summaries stay inside the final step. To see the initial reports and final answer, open the trace file. The batch folder has a folder `traces` with one plain text file per case: the pieces, what every reader wrote, the whole group chat if there was one (every round, every message, and who had nothing to add or missed a turn), and the final reader's reply. `results.jsonl` also says for each case how many rounds its chat ran, how many messages it had, and how it ended (`chat`). The harness prints where these files are when the batch ends.

This works because the test server shows everything that happens inside an audit. That is right for synthetic data and would be wrong for real data; a production auditor would release the answer and nothing else.

See the [runnable tutorials](../harness/examples/) for examples of each option, including fixed rules for combining answers.
