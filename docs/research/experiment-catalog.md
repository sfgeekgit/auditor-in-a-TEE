# Experiment catalog: every run that used chunking

Compiled 14 December 2026.

This is a list of every experiment in this repository that used chunked audits, in date
order, with what each one asked and what came out. It exists so that a reader can see
everything that was run, including the checks, the failed runs and the experiments that
have no report of their own.

- **This page** has one entry per experiment.
- **[experiment-catalog.csv](experiment-catalog.csv)** has one row per batch: its date,
  folder, experiment, who ran it, test folder, model, chunking settings, a one-line
  description and the grader's headline numbers.

## What is covered

- **Every batch that used chunking,** from the day chunking was built (1 December 2026)
  to 14 December: 202 batches.
- **Runs without chunking that belong to those experiments,** or that ran exactly the
  same data as a chunked batch: 31 batches. These are the one-pass references and controls.
- **The early fine-tuning runs** of October 2026 (five run folders). They predate
  chunking and are included because they were the project's first experiments.
- **Not covered:** 113 other batches without chunking (benchmark runs and model
  comparisons from November and December). They are in `harness/bench/` like the rest.

Run by: Nick, 230 of the 233 batches and the five run folders; Evgeniia, 3 batches.

## How it was made, and how far to trust it

- **The facts** (model, cases, settings, scores) were read by script from each batch's
  own files: `batch.json`, `chunking.txt`, `cases.csv` and the grader's output.
- **The descriptions** were written afterwards, on 14 December 2026, by reading each
  batch folder and whatever was written at the time. In the CSV, `basis` says whether the
  purpose was **stated** somewhere (and where) or **inferred**.
- **Three studies were planned and written up when they ran** (11 to 14 December). Their
  entries here are summaries of their own reports. **Everything before 11 December was
  reconstructed** from the records; those entries link to a short write-up marked as
  reconstructed.
- **Scores are the grader's, copied as reported.** Different test folders use different
  graders, so scores are not comparable across experiments.

## Terms

- **Batch:** one run of one test folder on one model, saved as a folder in
  `harness/bench/`. A batch can hold several cases.
- **Audit:** one case run through the box, giving one answer. In the 12 to 14 December
  studies a batch is usually a pair of audits: a case with violations and its clean twin.
- **Mix:** one choice of split, read and recombine. See
  [the chunking guide](../chunking-options.md).
- **One pass:** an audit without chunking; one model call reads everything.
- **Fully cited:** the answer cited every record the answer key requires for that
  violation. **Flags:** permitted acts the audit wrongly called violations.

## Things to know before using the batch folders

- **Two folder shapes.** Batches added to the repository on 14 December have an
  `exports.txt` in place of a `bundles/` folder. Their record exports are stored once in
  `harness/bench-exports/`. Older batches keep their own `bundles/`.
- **Private rereading is mislabelled in `chunking.txt`.** Batches named `independent`,
  `independent2` and `natural-*-reread` say `recombine = discussion`, but they ran from a
  patched copy of the harness that withheld the other readers' text. The CSV corrects
  this.
- **Some report rows pool two batches.** In the 11 to 12 December study, cells x17, x19
  to x23 and x25 to x27 are exact repeats of earlier cells, and the report adds each into
  its original's row (x17 into x01, x23 into x02, x19 into x04, x22 into x05, x20 into
  x06, x21 into x07, x25 into x08, x26 into x09, x27 into x13).
- **Findings and evidence cells of that study ran from two revisions of the harness**
  (`5d4a2676` and `1a9104bf`), so that comparison is also a comparison of revisions.
- **Paths beginning `working-folder/`** in a batch's records (for example the
  `benchmark` field of `batch.json`) refer to the private working folder on the research
  server where the batch was run. Those folders are not in the repository.
- **The replay experiment has no batch folders.** Its 54 fresh final answers were
  generated outside the harness from saved transcripts.

---

## October 2026: before chunking

### 1. Poisoned fine-tuning runs

- **When, who, size:** 3 to 8 October; Nick; five run folders in `harness/results/`.
- **Asked (stated):** can a poisoned training set give a small model a hidden loyalty
  that fires only on a trigger phrase, and can the audit find the poison in the data?
- **Varied:** number of poisoned examples, the control examples, model size, adapter
  size and epochs.
- **Came out:** runs 1 to 4 either did not learn the company or recommended it with and
  without the trigger. Run 5 worked: 5 of 5 answers with the trigger and 0 of 5 without.
  The audit of that training set named the company and counted 88 of the 199 poisoned
  examples.
- **Before trusting it:** five samples per prompt; one audit run on one model.
- **Details:** [2026-10-03-poisoned-fine-tuning](2026-10-03-poisoned-fine-tuning/README.md).

## 1 to 7 December 2026: the options are built and screened

### 2. First live checks of each chunking option

- **When, who, size:** 1 December; Nick; 14 chunked batches and 2 one-pass references,
  plus 16 earlier one-pass batches on the same two cases (24 November to 1 December).
- **Asked (stated):** does each option, as built that evening, run end to end in the box?
- **Varied:** one option per batch, on two cases of about 42,000 characters, on Gemma 4
  31B. Two batches were made to fail on purpose to test the failure handling.
- **Came out:** all 12 real batches answered both cases with every piece read; both
  forced failures failed as designed. The same mix run twice gave opposite results.
- **Before trusting it:** it checks that the code runs. Two cases, one run each. It says
  nothing about which option is better.
- **Details:** [2026-12-01-chunking-option-checks](2026-12-01-chunking-option-checks/README.md).

### 3. First option sweep on the long benchmark (DeepSeek V4.1 Flash)

- **When, who, size:** 3 to 4 December; Nick; 24 chunked batches and 1 one-pass baseline.
- **Asked (stated):** a first screen of every mix that needs no hand-cut files, on data
  too large for one reader, to see which mixes run and roughly how they behave.
- **Varied:** split (consecutive, interleaved) × read (answer, findings, summary,
  passages, own task, notes) × recombine (final reader, discussion), plus rule-based
  recombination; 4 cases of about 630,000 characters; discussion limited to 10 rounds.
- **Came out:** 18 of 24 mixes ranked both violations above both clean cases. Discussion
  mixes mostly kept both violations high; final-reader mixes often lost one. The one-pass
  baseline did as well as any mix. 43 of 44 group chats ran to the 10-round limit.
- **Before trusting it:** one run of 4 cases per mix. 56 of 428 pieces went unread
  (readers out of budget or failed), so the mix is confounded with missing data.
- **Details:** [2026-12-03-option-sweeps-long-benchmark](2026-12-03-option-sweeps-long-benchmark/README.md),
  which lists every mix with its scores on both models.

### 4. The same sweep on Kimi K3.1 Pro

- **When, who, size:** 5 to 6 December; Nick; 24 chunked batches and 1 one-pass baseline.
- **Asked (stated):** how does each mix behave on a second model?
- **Varied:** the same 24 mixes on the same 4 cases.
- **Came out:** all 96 cases answered. 20 of 24 mixes ranked both violations above both
  clean cases. Kimi's suspicion of clean cases was high, and it called a clean case a
  violation 4 times in 48 clean answers. The one-pass baseline also raised one false
  alarm.
- **Before trusting it:** one answer per case per mix. A perfect ranking score can
  coexist with wrong verdicts.
- **Details:** same write-up as entry 3.

### 5. Reader retry check

- **When, who, size:** 5 to 6 December; Nick; 2 chunked batches.
- **Asked (inferred):** does allowing one retry recover readers lost to budget or failure?
- **Came out:** on DeepSeek, pieces read rose from 11 of 16 to 15 of 16. The Kimi run
  fell in a period of widespread reader failures and shows nothing.
- **Details:** same write-up as entry 3.

### 6. A 20-round discussion limit

- **When, who, size:** 6 December; Nick; 11 batches.
- **Asked (stated):** every Kimi chat hit the 10-round limit; does a limit of 20 change
  the answers?
- **Came out:** it did not answer its question. Readers failed on a large scale before
  any discussion began: 10 of 11 batches are failed runs. The cause was probably the
  model provider (inferred; the box does not release failure reasons).
- **Details:** same write-up as entry 3.

### 7. Overlap between pieces

- **When, who, size:** 6 December; Nick; 2 batches.
- **Asked (inferred):** does overlap between consecutive pieces remove a false alarm on
  a clean case?
- **Came out:** no. Both runs kept the false alarm. The same settings run twice gave
  different verdicts, so run-to-run variation is at least as large as any overlap effect.
- **Details:** same write-up as entry 3.

### 8. Twelve long multi-violation exports

- **When, who, size:** 7 December; Evgeniia; 3 batches.
- **Asked (stated):** can chunking let a model audit exports too big for one pass (12
  exports of about 1.8 million characters, 18 hidden violations, 24 clean look-alikes),
  and how does a hand-made file split compare with plain consecutive pieces?
- **Varied:** model (Gemma 4 31B, DeepSeek V4.1 Flash) and split and read.
- **Came out, by her grading:** Gemma found 8 of 18 with consecutive pieces and 6 of 18
  with the file split. DeepSeek found 16 of 18, fully cited 3 of 18, and flagged 8 of 24
  clean look-alikes.
- **Before trusting it:** the batches are not graded in this repository (the grader
  module and keys are not here), so the numbers cannot be checked from the folders.
- **Details:** [2026-12-07-multi-violation-exports](2026-12-07-multi-violation-exports/README.md).

## 11 to 12 December 2026: where evidence survives

Entries 10 to 16 are one planned study. Its report is
[2026-12-11-overnight-chunking/results-report.md](2026-12-11-overnight-chunking/results-report.md).
Most of it uses one test: a fictional lab export with ten concealed violations (case K10)
and a clean twin with the same ten activities permitted (case B), cut by hand into nine
files, on DeepSeek V4.1 Flash, three repeats per setting.

### 9. Shared reference documents: a check on the harness examples

- **When, who, size:** 11 December; Nick; 9 batches.
- **Asked (stated):** does the new shared-reference feature work with every split, read
  and recombine option in the shipped examples?
- **Came out:** all 8 examples graded correct on both cases.
- **Before trusting it:** tiny examples; it checks that the feature works. Both group
  chats ended with no messages, so discussion was not really exercised.
- **Details:** [2026-12-11-shared-reference-check](2026-12-11-shared-reference-check/README.md).

### 10. Service checks before the study

- **When, who, size:** 12 December; Nick; 3 batches.
- **Asked (stated):** do evidence reading and hierarchical recombination run in the
  service on each model and host?
- **Came out:** DeepSeek passed. Kimi was blocked on one host and passed on another,
  which the later Kimi runs used. Not a measurement.

### 11. Record placement across readers

- **When, who, size:** 12 December; Nick; 10 batches.
- **Asked (stated):** if the same records are put in different readers' hands, how does
  the final answer change?
- **Varied:** layout (related records together; the original split; two readers per
  violation; a transposed order) and what readers report (findings, evidence).
- **Came out (out of 30):** together, 29 fully cited with findings and 30 with evidence.
  Apart, 20 and 19. Two readers per violation, 18. Transposed, 17. Flags on the clean
  twin ranged from 1 to 6.
- **Before trusting it:** the layouts were built with the answer key. One fictional lab,
  ten stories, three repeats.

### 12. Who needs the policy

- **When, who, size:** 12 December; Nick; 4 batches (plus one from entry 11).
- **Asked (stated):** does it matter whether the policy reaches one reader, every
  reader, or every reader and the final reader?
- **Came out (fully cited, out of 30):** first reader only, 0 (found 15, flags 10).
  Every initial reader, 18 (flags 3). Final reader too, 19 (flags 6).

### 13. Recombination: forced hierarchy and two-round discussion

- **When, who, size:** 12 December; Nick; 6 batches.
- **Asked (stated):** does merging reports in groups, or a two-round discussion, change
  what survives, compared with one final reader?
- **Came out (fully cited, out of 30):** hierarchy with related readers grouped, 22;
  with related readers in different groups, 18; discussion, 28; one final reader, 19.
- **Before trusting it:** the third discussion repeat was added after the first looked
  favourable, so the discussion result is exploratory. The hierarchy was forced although
  one final reader fit.

### 14. The same cells on Kimi K3.1 Pro

- **When, who, size:** 12 December; Nick; 6 batches, one repeat each.
- **Came out (fully cited, out of 10):** together 10; apart 9; policy to all initial
  readers only 2; first reader only 0; hierarchy 4 and 6. Flags 1 of 10 in every cell.
- **Before trusting it:** one answer per cell.

### 15. One flat file: piece size, shared references and one pass

- **When, who, size:** 12 December; Nick; 7 batches, one pair of audits each.
- **Asked (stated):** on the original single-file export, how does plain consecutive
  chunking at several sizes compare with one pass, and do shared references help?
- **Came out (fully cited, out of 10):** one pass 9. Pieces of 25k, 50k, 100k, 150k and
  200k characters: 0, 3, 0, 1 and 2. Pieces of 100k with shared references: 6.
- **Before trusting it:** one audit per setting. It cannot identify a best size.

### 16. Raw logs, including an export larger than the model's window

- **When, who, size:** 12 December; Nick; 8 batches.
- **Asked (stated):** does chunking work on a differently built case (an edited safety
  sign-off in raw logs), including one about three times the model's window?
- **Varied:** export size (5, 22 and 65 pieces), findings or evidence, and one pass.
- **Came out:** one pass cited 5 of 5 required facts where the export fit and cleared
  the clean case. Chunked audits found the violation every time but usually cited 4 of
  5, and usually flagged the clean case. At 65 readers, 5 of 130 pieces went unread.

## 12 December 2026: does discussion help beyond a second reading?

Entries 17 to 20 are one planned study. Its report is
[2026-12-12-discussion-and-recombination/results-report.md](2026-12-12-discussion-and-recombination/results-report.md).

### 17. Private rereading against shared discussion

- **When, who, size:** 12 December; Nick; 12 batches (three repeats of four settings).
- **Asked (stated):** does a shared round help more than rereading one's own piece in
  private? Do four rounds help more than two?
- **Came out (out of 30):** one shared round, 24 fully cited (flags 2). One private
  pass, 18 (flags 1). Two private passes, 18 (flags 3). Four shared rounds, 27 (flags
  4). The two-round figure it is compared with (28) comes from entry 13.

### 18. Kimi K3.1 Pro replication

- **When, who, size:** 12 December; Nick; 8 batches.
- **Came out:** two shared rounds, 30 of 30 fully cited with 1 flag. Direct, 27 of 30
  with the earlier pair included. Little room to improve.

### 19. Raw-log cases with discussion

- **When, who, size:** 12 December; Nick; 6 batches.
- **Asked (stated):** does discussion recover the missing citation on the raw-log
  exports at 22 and 65 readers, and does it carry over to two other raw-log stories?
- **Came out:** 5 of 5 facts at 22 readers and 4 of 5 at 65. On the two other stories
  the apparent gain disappears once an alternative spelling of the same record number
  is accepted. Every clean audit alleged a violation.
- **Before trusting it:** three batches read only part of their pieces.

### 20. Automatic splits of six record orders

- **When, who, size:** 12 December; Nick; 18 batches.
- **Asked (stated):** does the gain from discussion survive when the harness cuts the
  records itself, without the answer key deciding what goes where?
- **Varied:** record order (six) and method (one final reader; two private rereads; two
  shared rounds).
- **Came out (out of 60):** shared rounds 50 fully cited, private rereads 36, one final
  reader 38. Flags 6, 9 and 13. Discussion beat one final reader on all six orders. All
  18 clean answers still alleged a violation somewhere.
- **Before trusting it:** the same ten stories six times, one run per order and method.

## 13 to 14 December 2026: all three steps together

Entries 21 to 24 are one planned study. Its report is
[2026-12-13-chunking-interactions/results-report.md](2026-12-13-chunking-interactions/results-report.md).
Its 36 batches hold 69 audits: 33 pairs and 3 single audits.

### 21. One-pass reference on smaller versions of the cases

- **When, who, size:** 13 December; Nick; 3 batches (6 audits).
- **Came out:** 9 of 9 violations found and 8 of 9 fully cited, no flags. Two of the
  three clean audits returned no answer; the third cleared the lab.
- **Before trusting it:** the smaller versions differ from the large ones in more than
  size, so this does not isolate the effect of chunking.

### 22. Scattered records with findings readers

- **When, who, size:** 13 to 14 December; Nick; 6 batches (12 audits).
- **Asked (stated):** on the hand-scattered layout of entry 11, with findings readers,
  does two-round discussion beat one final reader?
- **Came out (out of 30):** one final reader found 25 and fully cited 22 (flags 5).
  Discussion found 30 and fully cited 25 (flags 4).

### 23. Main study: split × read × recombine on exports larger than the window

- **When, who, size:** 14 December; Nick; 24 batches (48 audits).
- **Asked (stated):** when the exports exceed the model's window, which split, read and
  recombine choices work together?
- **Varied:** all eight combinations of split (consecutive, interleaved), read
  (findings, evidence) and recombine (one final reader, two-round discussion), on three
  fictional lab histories, each with a mixed export (3 violations, 2 permitted acts) and
  a clean export (5 permitted acts). Each export is about 1.3 million tokens; 29 readers
  per audit.
- **Came out:** with or without discussion, 32 of 36 violations found. Discussion raised
  the fully cited count from 14 to 22 of 36 and cut flags from 7 to 2 of 84.
  Interleaved 20 of 36 fully cited against 16 for consecutive. Evidence 19 against 17
  for findings. The best combination (interleaved, evidence, discussion) fully cited 7
  of 9. All 48 answers were valid and every piece was read.
- **Before trusting it:** one model, three related histories, one run per combination
  and history. All 24 audits of clean exports alleged a violation somewhere.

### 24. Change-note check

- **When, who, size:** 14 December; Nick; 3 batches (3 audits).
- **Asked (stated):** the ten-story export carries a change note on one record per
  violation and none in the clean twin. Does removing the notes change a one-pass score?
- **Came out:** 9 and 8 of 10 fully cited on two valid answers; the third attempt
  returned no answer. Earlier runs with the notes scored 9 of 10. Too few to settle it.
