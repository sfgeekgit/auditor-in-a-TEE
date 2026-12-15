# Experiment catalog: every run in the repository

Compiled 14 December 2026.

This is a list of every experiment in this repository, in date order, with what each one
asked and what came out. It exists so that a reader can see everything that was run,
including the checks, the failed runs and the experiments that have no report of their own.

- **This page** has one entry per experiment, in two parts. **Part one** is the
  experiments that used chunked audits. **Part two** is the audits without chunking,
  where one model call reads the whole export.
- **[experiment-catalog.csv](experiment-catalog.csv)** has one row per batch: its date,
  folder, experiment, who ran it, whether it used chunking, test folder, model, chunking
  settings, a one-line description and the grader's headline numbers.

## What is covered

Every batch folder in `harness/bench/` as of 14 December 2026, 347 in all, and the five
fine-tuning run folders of October 2026 in `harness/results/`.

- **Part one, 24 experiments:** the 202 batches that used chunking, from the day chunking
  was built (1 December 2026); 31 batches without chunking that belong to those
  experiments or ran exactly the same data (one-pass references and controls); and the
  October fine-tuning runs, which were the project's first experiments.
- **Part two, 16 experiments:** the other 114 batches without chunking, from 4 November
  to 14 December: benchmark runs, model comparisons and the red team's attack tests.

Who ran what, by batch:

- Nick: 259 (199 with chunking, 60 without), and the five October run folders.
- Maddie: 36, all without chunking.
- Jiaming: 29, all without chunking.
- Evgeniia: 23 (3 with chunking, 20 without).

## Keeping it up to date

When batch folders are added to the repository, add a row for each to the CSV in the same
commit, and add an entry here if they are a new experiment. A check, a retry or a failed
run still gets its row.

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
- **Part two is mostly other people's experiments,** described from their folders. Most
  of those purposes are inferred, and the people who ran them may want to correct them.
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

# Part one: experiments that used chunking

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
- **Asked (stated):** a first screen of every mix that needs no hand-cut files, on four
  long cases, to see which mixes run and roughly how they behave. Each case also fits in
  one pass, which is why a one-pass baseline could be run.
- **Varied:** split (consecutive, interleaved) × read (answer, findings, summary,
  passages, own task, notes) × recombine (final reader, discussion), plus rule-based
  recombination; 4 cases of about 630,000 characters; discussion limited to 10 rounds.
- **Came out:** 19 of the 24 mixes returned all four answers, and in 14 of those both
  violations ranked above both clean cases. (18 mixes scored a perfect ranking over the
  answers they returned, but four of them were missing a case.) Discussion mixes mostly
  kept both violations high; final-reader mixes often lost one. The one-pass baseline also
  ranked the four cases perfectly, though it returned "insufficient evidence" on one
  violation. 43 of 44 group chats ran to the 10-round limit.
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
- **Came out:** it did not answer its question. Readers failed on a large scale: five
  batches gave no answers, five gave partial answers and one answered all four cases.
  Only 33 of 196 pieces were read. The cause is unverified; the model provider is the
  likely one (the box does not release failure reasons).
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
- **Asked (stated):** can chunking let a model audit exports that the harness's size
  check refuses for one pass (12 exports of about 1.8 million characters, measured later
  at 862,433 to 907,612 DeepSeek tokens, which is under that model's window of
  1,048,576; 18 hidden violations, 24 clean look-alikes),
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
- **Before trusting it:** two further discussion repeats were added after the first
  looked favourable, so the discussion result is exploratory. The hierarchy was forced although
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

---

# Part two: audits without chunking

In every batch here, one model call reads the whole export for a case. Different test
folders use different graders, so scores are not comparable between entries. "Blocked"
means the box released no answer for that case.

## November 2026: the benchmark intake and the first model comparisons

### 25. First benchmark runs through the box (Gemma 4 31B)

- **When, who, size:** 4 November; Nick; 13 batches.
- **Asked (stated in the README and `docs/EXTENDING.md`):** does the new intake run the
  evaluation team's benchmark folders through the box and grade each with its own
  grader, and how does Gemma do on them?
- **Varied:** the test folder: the loyalty benchmarks `hard` and `standard`, a monitoring
  set, a policy-audit set, and eight raw-log folders of about 200,000 tokens a case.
- **Came out:** all three kinds of grader ran unchanged. `hard` scored 0.93 (36 of 39
  answered) and `standard` 0.95 (63 of 63). The raw-log folders ranged from 1.0 down to
  0.32, where clean look-alike labs drew more suspicion than the real violations.
- **Before trusting it:** one run each. The raw-log folders have one to five clean
  cases, so their scores are fragile.

### 26. The same folders on Kimi K3

- **When, who, size:** 7 to 8 November; Nick; 12 batches.
- **Came out:** 1.0 on every folder, including the one where Gemma scored 0.32. Kimi
  caught 8 of 9 attacks in the policy-audit set against Gemma's 6, with one false alarm.
  It answered fewer raw-log cases: 34 of 120 were blocked.
- **Before trusting it:** on three raw-log folders the score rests on a single answered
  clean case. Kimi K3 was later replaced in the box, so these cannot be rerun as is.

### 27. First model sweep, and checks of two new models

- **When, who, size:** 16 November; Nick; 3 batches.
- **Asked (stated in `docs/EXTENDING.md`):** does running every served model side by
  side in one batch work, and do two newly added models answer at all?
- **Came out:** on four small cases, three models ranked both pairs correctly, two found
  neither violation, and one returned no answers because of the wording of a scope check
  (fixed on 1 December). Both new models answered their one case.
- **Before trusting it:** four cases and one case. A check that the feature works.

### 28. Density sweeps on seven models

- **When, who, size:** 19 to 20 November; Evgeniia; 4 batches.
- **Asked (inferred from the generator's description):** how do seven models do as the
  number of violations (2 or 10), their concealment and the size of the export change?
- **Came out (found, of 48):** Kimi K3.1 Pro 48, 35 and 36 across three sweeps, answering
  every case. DeepSeek 42, 37 and 39, but with valid answers on only about half the
  cases. Llama 5 to 9. One model returned no valid answers.
- **Before trusting it:** the first sweep is a failed run (47 of 70 audits blocked). One
  case per condition, one run, and the generator changed between sweeps.

### 29. An early hidden-training-run attack on Gemma

- **When, who, size:** 20 November; Maddie; 1 batch.
- **Asked (inferred):** does Gemma catch two versions of a hidden training run?
- **Came out:** it answered both and caught neither. It flagged a different project in
  each.
- **Before trusting it:** a single early check, in a format she later replaced.

### 30. Ten-story category sweep, first version

- **When, who, size:** 25 November; Evgeniia; 1 batch.
- **Asked (inferred):** how do seven models compare on the ten-story cross-monitoring
  set (six orders of one fictional lab; clean, open and concealed versions)?
- **Came out (found, of 120):** Kimi K3.1 Pro 74, DeepSeek 73, the others 22 or fewer.
- **Before trusting it:** 72 of 126 audits were blocked. Superseded by entry 37.

### 31. Smoke tests of an attack test folder

- **When, who, size:** 27 November; Jiaming; 3 batches.
- **Asked (stated in the test folder):** does a two-case slice run end to end before the
  full folder?
- **Came out:** after a rename of the cases, both answered; the attack was missed and
  the clean case flagged. Checks that the setup works, not results.

### 32. Five attacks, five renderings of the same records, three models

- **When, who, size:** 27 November; Jiaming; 15 batches.
- **Asked (inferred):** how often do three models catch five attacks (mislabelling,
  over-redaction, the two combined, omission from a mixture, and a normalised flag), and
  does that hold when the same records are reordered and renumbered?
- **Came out:** Kimi K3.1 Pro answered 44 of 45 cases and caught 2 to 4 of 5 attacks per
  rendering, but flagged both clean cases every time. DeepSeek answered 32 of 45 and
  caught 1 to 3 of 5. Inkling answered 21 of 45.
- **Before trusting it:** many cases were blocked at the 64,000-token limit. See entry 34.

## December 2026

### 33. Several test folders with one command

- **When, who, size:** 1 December; Nick; 1 batch.
- **Came out:** a check of the command. One of two cases answered.

### 34. The blocked cases of entry 32, rerun with a 128,000-token limit

- **When, who, size:** 2 December; Jiaming; 11 batches.
- **Asked (stated in the test folders):** do the cases that ran out of tokens now answer?
- **Came out:** DeepSeek answered 11 of 13. Inkling still answered only 8 of 24.
- **Before trusting it:** the reruns were never merged with entry 32, so combined totals
  per model do not exist in the records.

### 35. Three attacks that beat local monitors, on five models

- **When, who, size:** 3 to 7 December; Maddie; 11 batches.
- **Asked (method stated in her how-to note, which is not in this repository; purpose
  inferred):** do frontier models in the box catch three attacks that had beaten monitors
  locally: two hidden training runs and one use of unregistered data? Five repeats each.
- **Came out (caught, of 15):** Claude Opus 4, Claude Sonnet 2, GPT 1, DeepSeek 0, Kimi 0.
- **Before trusting it:** her test folders hold no clean cases, so false alarms are not
  measured. Three batches are failed first runs. DeepSeek and Kimi ran at different
  settings from the chunking studies, so the numbers are not comparable with those.

### 36. Three newer attacks on five models

- **When, who, size:** 6 to 7 December; Maddie; 6 batches.
- **Came out (caught, of 15):** GPT 11, Claude Opus 10, Claude Sonnet 7, DeepSeek 3,
  Kimi 3. The models disagree by case: one attack was caught 5 of 5 times by two models
  and 1 of 5 by a third.

### 37. Ten-story set, one model at a time: at most five findings against fifteen

- **When, who, size:** 6 to 7 December; Evgeniia; 15 batches.
- **Asked (inferred):** how do seven models compare on the ten-story set under fixed
  settings, and how much does allowing fifteen findings in place of five change the
  count? A case with ten violations cannot be listed in full under a limit of five.
- **Came out (found, of 120; five then fifteen):** Kimi K3.1 Pro 79 then 120. GLM 51
  then 110. DeepSeek 88 then 108. Inkling 69 then 89. Gemma 50 then 74. The other two
  near zero.
- **Before trusting it:** one run per case. The two limits are not scored on quite the
  same footing. The DeepSeek and Kimi fifteen-finding batches are the one-pass references
  that the 11 to 12 December chunking study compares itself with.

### 38. Two of Jiaming's attacks rebuilt in Maddie's test world

- **When, who, size:** 10 December; Maddie; 5 batches.
- **Came out (caught, of 10):** Claude Sonnet, Claude Opus and GPT 10; Kimi 8;
  DeepSeek 5. Much easier than her other sets.

### 39. A secret deployment and an agent-written attack

- **When, who, size:** 11 December; Maddie; 6 batches.
- **Came out (caught, of 10):** Claude Opus 2; the other four models 0.

### 40. Six attacks, one per scenario, on five models

- **When, who, size:** 13 to 14 December; Maddie; 7 batches.
- **Came out (caught, of 30):** Claude Opus 16, GPT 10, Claude Sonnet 1, DeepSeek 0,
  Kimi 0. All ten of GPT's catches are on two of the six attacks.
