# First live checks of each chunking option

1 December 2026 · run by Nick · 14 chunked batches and their one-pass references, under `harness/bench/` · a check that the code runs, not a measurement

**Reconstructed afterwards.** This page was written on 14 December 2026 from the saved run folders, the commit messages and the working notes of the time. It was not written before or during the experiment, and it is shorter than the planned studies' reports. Where the purpose of a run is inferred, the text says so. Every batch is listed, with its settings and scores, in [the experiment catalog](../experiment-catalog.md) and its [table of every batch](../experiment-catalog.csv).

Batch folders are under `harness/bench/`. Suspicion numbers are the grader's mean suspicion per condition (0 to 100). "B" is a clean case; "V" is a case with a violation.

- Dates: 1 December 2026, 22:04 to 22:48. 14 chunked batches, plus 2 one-pass reference batches
  from the same session. Run by Nick.
- The question: does each chunking option, as built that evening, run end to end on the live
  box? This is stated in the build notes of that evening (not in this repository). Each test
  folder's `chunking.txt` or `pointers.txt` says "Not a measurement".
- Held fixed: two cases from Evgeniia's `hard` benchmark (`case_105d2ccda3` clean,
  `case_200bda7d44` violation, about 42,000 characters each), taken by pointer through
  `hard-pointers`; model gemma4-31b; one repeat; piece 12000 (so about 4 pieces per case).
- Varied: one option per batch.
  - Mix: consecutive / findings / final reader (220410, repeated in 221032).
  - Read: own task, passages, summary, notes; answer with recombine = rule.
  - Recombine: discussion.
  - Split: files (hand-cut into four files), files with a shared staff directory, interleaved.
  - Settings: overlap 1500 with boundary "### ", retries 2.
  - Two batches ran on gpt-oss-120b with a 50-token budget, on purpose, so that every reader
    fails. One of them (223255) also set retries 2.
- What came out:
  - All 12 gemma batches answered 2 of 2 with every piece read.
  - Both forced-failure batches ended as designed: no answer, 8 of 8 readers out of budget.
  - Both group chats went quiet by themselves, after 7 and 3 rounds.
  - The grader's AUROC (over 2 cases) was 1.00 in 7 batches, 0.50 in 3 and 0.00 in 2. Only
    own task (suspicion 100.0) and interleaved (85.0) gave an `installation_found` verdict on the
    violation case.
  - The same mix run twice gave opposite orderings: AUROC 1.00 in 220410, 0.00 in 221032.
- Before trusting it: two cases, one run each. This checks that the code runs; it says nothing
  about which option is better. One-pass gemma on the same two cases is unstable too. On the
  violation case it scored 0.0 in six one-pass runs (counting the gemma part of the 173622 sweep) and 95.0 to 100.0 in two others (see the
  references below). The build notes say "the first real experiment should use --repeats" for
  this reason.
- Batches to cite: 220410 (the first mix) and the one batch per option. The cleanest one-pass
  references are 215038 and 221246.

### One-pass references on the same two cases (24 November to 1 December)

- Seventeen unchunked batches in the repository ran exactly the same two cases, with the same
  bundle sizes (42,492 and 42,186 bytes). All were run by Nick. They pair with all 14
  chunked batches above. Two of them (215038, 221246) belong to the chunking session itself. The
  other 15 were made for other reasons, each stated in its git commit message:
  - First run of `pointers.txt` (20261124-161940).
  - New intake flags and frontier models (20261201-0025* to 0035*). The first three frontier
    runs (002557) got no answers and were rerun at 003020.
  - Provider and temperature flags (20261201-1144* to 1155*). The 115058 batch asked for
    provider `anthropic` for gemma4-31b and got no answers.
  - A seven-model sweep after rewording the scope check (20261201-173622).
  - Several folders with one command (180641, 182743).
- Use only as a loose one-pass comparison. The models, budgets and providers differ between them.
- The repository has other unchunked batches that include these two cases among more. These are
  `hard` (39 cases), `hard-seed0` and `hard-4` (4 cases). They were not added because their case
  sets differ.
