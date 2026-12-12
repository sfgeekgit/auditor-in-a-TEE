# How to write an audit test

Create one named folder per test. A test can cover several cases that use the same audit agreement and answer format.

**Status:** The harness supports `pointers.txt` for sharing files between tests and `chunking.txt` for running a test as a chunked audit (see [How to chunk a test](#how-to-chunk-a-test)). `chunking_hints.txt` is read for chunked tests. All three files are optional. Existing tests work as they are. Nothing about how well any way of chunking works has been measured yet.

## What goes in the folder

Supply these six parts, either directly or by pointer:

- `audit_agreement.txt` — Give the auditor its question, the scope of the audit, and the rules for deciding what counts as a violation.
- `output_instructions.txt` — Describe what the auditor should include in its final answer.
- `schema.json` — Define the same answer as a JSON object using the schema features the harness supports.
- `cases.csv` — Include a header with a `case_id` column and at least one case. Give each case its own ID.
- `bundles/<case_id>.md` — Supply one text file of evidence per case. Its filename must match the case ID, including spelling and capitalization, followed by `.md`.
- `grader.txt` — Give the command that grades the answers. Omit `--out`; the harness adds it with the batch path. Include any answer keys or other files your grader needs. Only the grader sees those files.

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

A test runs in one pass unless its folder holds `chunking.txt`. With that file the harness runs the test as a chunked audit: inside the box the evidence is cut into pieces, a separate reader (one model call) reads each piece, and a final reader, which sees what the readers wrote and not the evidence, gives the answer in your output format. You change nothing else in the folder, and your grader runs as before.

Two examples. In the first you tell the readers what to do, in your own words. This is the usual way when you know what the readers should look for:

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

In the second the harness tells the readers what to do, with its own general wording. Use it when you have no better instruction to give:

```text
# chunking.txt
split     = consecutive
piece     = 100000
read      = findings
recombine = final reader
```

Each line reads `name = value`. Blank lines and lines starting with `#` are ignored. Three lines say how the test is chunked, one choice each:

- `split` — how the evidence is cut into pieces. `consecutive` (pieces in the order of the evidence, cut at natural places), `files` (you hand each case over already in pieces, see below) or `interleaved` (every k-th part of the evidence goes to the same piece, so each piece is a spread of the whole).
- `read` — what each reader does with its piece. `own task` (each reader does the task you wrote in `reader_task.txt`), `findings` (each reader reports what its piece shows that bears on the audit, for and against, and what it would need from other pieces) `answer` (each reader answers the whole audit for its piece alone, in your output format), `passages` (each reader copies out, word for word, the passages that matter most; the harness marks each copy as found in the piece or not), `summary` (each reader retells its whole piece in fewer words) or `notes` (the readers work one after another and keep one set of notes, which each reader rewrites after its piece). For `passages` and `summary`, a line `keep = 0.1` says what share of its piece a reader should hand forward.
- `recombine` — how one answer is made. `final reader` (one model call answers from the readers' reports), `discussion` (a group chat: the readers first talk to each other, then a final reader answers, see below) or `rule` (no model: the answers of the pieces are combined by fixed rules that you give, see below).

`piece` is the largest size of a piece in characters. You must give it, because it decides how many model calls a case costs. A whole number, at least 2000. With `split = files` there is no `piece` line: your files are the pieces.

Two more lines, both optional. `boundary`, for `consecutive` and `interleaved`, is a text that starts a line wherever a new record or section begins in your evidence, for example `boundary = "### "` (use double quotes when the text ends in a space). Cuts are then placed at such lines where the size allows, so a record is not cut in two. `overlap = 2000`, for `consecutive`, repeats the last lines of each piece, up to that many characters, at the start of the next piece. It can be at most half of `piece`. With `interleaved` and no `boundary`, a part is a paragraph; if one record of your evidence has several paragraphs, give `boundary` so that records stay whole.

One more line works with every mix: `retries = 1` (up to 3). A model call that failed, or in which the model used its whole budget before answering, is then made again that many more times. Without the line no call is made twice.

With `read = own task`, put your task in a file `reader_task.txt` in the folder. Each reader gets the audit agreement, a note saying which piece it holds, your hints if you wrote any, its piece, and then your task, word for word. The harness never changes your text. If the readers should know only what your task tells them, add the line `agreement = hidden`: the readers are then not shown the audit agreement. The final reader always is. A task is not a hint: the task is the readers' instruction, and hints are advice that goes to every model call on top of it.

The choices mix freely. The harness checks before any paid call that each step fits the next, and refuses a mix that cannot run, naming the line: `read = notes` needs the pieces in order, which `interleaved` does not give, and `recombine = rule` needs `read = answer`. From [`harness/`](../harness/), `python3 bench_intake.py --help` lists every option, and the [chunking guide](chunking-options.md) explains each: what it does, what the final reader ends up seeing, and what it can lose.

Before running, add `--dry-run`. It checks the file and prints how many pieces each case makes and how many model calls the run will make, at no cost. A mistake in `chunking.txt` is named with its line. A piece that is too large for the model with the flags you gave is refused before any paid call.

To try the same test chunked another way, do not edit `chunking.txt` back and forth. Make a second folder that points to everything in the first and has its own `chunking.txt`:

```text
# pointers.txt of the folder approvals-passages
bundles                 = ../approvals/bundles
cases.csv               = ../approvals/cases.csv
audit_agreement.txt     = ../approvals/audit_agreement.txt
output_instructions.txt = ../approvals/output_instructions.txt
schema.json             = ../approvals/schema.json
grader.txt              = ../approvals/grader.txt
keys                    = ../approvals/keys
```

The folder name is what tells the results apart, so pick a name that says how the test is chunked. Nothing about chunking is a command-line flag.

### Handing a case over already in pieces

With `split = files` you cut the evidence yourself. Each case is then a folder in `bundles`, named after the case, in place of the one `.md` file:

```text
bundles/case_07/01-policies.md
bundles/case_07/02-email-march.md
bundles/case_07/03-email-april.md
bundles/case_07/04-job-logs.md
```

```text
# chunking.txt
split     = files
read      = findings
recombine = final reader
```

- Each file is one piece and goes whole to one reader. The reader is told the name of its file.
- The pieces are in the order of the file names, so number the files to set the order.
- Give every case of the test this way. Only the files directly in the case's folder count; each must be text and must not be empty. A file whose name starts with a dot is ignored.
- The harness never cuts your files. If a file is too large for the model, the test is refused before any paid call, and the message names the case, the file and the model. Use smaller files, a model with a larger context, or a smaller `--max-tokens`.
- `bundles`, or the folder of one case, can be shared by pointer like any other part.
- If every reader needs the same material, such as a policy or a list of people, name one file with a line `shared = 00-policies.md`. That file must be in every case's folder. It is then not a piece: every reader of the case is given it beside its own piece.

### A group chat between the readers

With `recombine = discussion` the readers talk before the final reader answers:

```text
split     = consecutive
piece     = 100000
read      = findings
recombine = discussion
```

After every reader has reported on its piece, the chat runs in rounds. In a round each reader is called again. It is given its own piece once more, all the reports, and everything said so far. It can answer a question another reader asked, report something in its piece that now matters, or ask something new. A reader with nothing to add says so and is left alone until something new is said. So reader B can hear a finding from reader A, look at its own piece again, and answer a question nobody knew to ask beforehand.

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

A reader can fail: the model spends its whole budget thinking, or the call fails. The case is then **partial**. It still gets an answer, the final reader is told which piece was not read, and the batch goes on. A partial answer can be wrong in either direction, because the piece that was not read may hold the violation or the record that excuses it. The harness prints how many cases were partial, `results.jsonl` says for each case how many pieces there were and which were not read (`coverage`), and `batch.json` has the totals. Your grader sees a partial case as an answered case.

To see what happened inside a case, open its trace file. The batch folder has a folder `traces` with one plain text file per case: the pieces, what every reader wrote, the whole group chat if there was one (every round, every message, and who had nothing to add or missed a turn), and the final reader's reply. `results.jsonl` also says for each case how many rounds its chat ran, how many messages it had, and how it ended (`chat`). The harness prints where these files are when the batch ends.

This works because the test server shows everything that happens inside an audit. That is right for synthetic data and would be wrong for real data; a production auditor would release the answer and nothing else.

Working examples are on the server: `/opt/loyalty/bench-dev/hard-own-task` (the author's own task), `/opt/loyalty/bench-dev/hard-pointers-chunked` (the harness's wording), `/opt/loyalty/bench-dev/hard-files` (cases handed over as files), `/opt/loyalty/bench-dev/hard-chat` (a group chat) and `/opt/loyalty/bench-dev/hard-rule` (answers combined by rule).
