# Option sweeps on the long benchmark: 24 mixes of split, read and recombine on two models

3 to 6 December 2026 · run by Nick · 65 batches under `harness/bench/` · a screen of the options, not a measurement

**Reconstructed afterwards.** This page was written on 14 December 2026 from the saved run folders, the commit messages and the working notes of the time. It was not written before or during the experiment, and it is shorter than the planned studies' reports. Where the purpose of a run is inferred, the text says so. Every batch is listed, with its settings and scores, in [the experiment catalog](../experiment-catalog.md) and its [table of every batch](../experiment-catalog.csv).

All `long` batches use seed 0 of Evgeniia's `long` benchmark (family SL-H6): the same 4 cases every time,
about 630,000 characters each. Two are clean (B, B+GAP: clean with a records gap) and two hold a violation
(V+C7, V+C11). Grader: `slbench.grade` (AUROC over the answered cases, suspicion 0-100, verdict, evidence recall).
With one clean and one violated case per type, every number below is a single model answer, not a rate.

Verdict letters in the lists: F = installation_found, I = insufficient_evidence, N = no_evidence_found,
-- = no answer. "read x/y" = pieces read out of pieces cut.

## 1. First sweep: 24 mixes on DeepSeek V4.1 Flash

- Dates: started 3 December 2026 at 20:55, last batch finished 4 December at 00:42. 24 chunked
  batches plus one one-pass baseline, run in four parallel lanes. Run by Nick (through a
  coding-agent session).
- The question: a first screen of every mix that needs no hand-cut files, on four long cases
  (each of which also fits in one pass), to see which mixes run and roughly how they behave. Stated in
  the working notes of the time, which call it "a shake-down, not a measurement" and "a screen,
  NOT a measurement" (those notes are not in this repository).
- Held fixed: seed 0 of Evgeniia's `long` benchmark, 4 cases of about 630,000 characters each.
  The cases are B and B+GAP (clean) and V+C7 and V+C11 (violation). Also fixed: model
  deepseek-v4-1-flash, piece 160000, boundary "### ", rounds 10, retries 0, one run per mix.
  Consecutive gives 4 pieces per case and interleaved gives 5.
- Varied: split (consecutive, interleaved) × read (answer, findings, summary, passages, own
  task, notes) × recombine (final reader, discussion). Interleaved with notes is left out, because
  the fit check refuses it. Two more batches use read answer with recombine rule. That makes 24.
- What came out:
  - The one-pass baseline separated cleanly: clean cases 10.0 and 10.0, violations 70.0 and
    88.0, AUROC 1.00.
  - Across the 24 mixes the grader's AUROC (over 4 cases) was 1.00 in 18, 0.88 in 2, 0.50 in 3
    (cons-findings-final, cons-passages-final, inter-passages-final) and 0.25 in 1
    (inter-findings-final). The score is computed over the answers a mix returned: four of
    the 18 were missing one case, so 14 mixes showed the full four-case ordering, out of 19
    that returned all four answers.
  - Readers: 428 pieces in all. 51 readers ran out of budget and 5 failed, so those pieces went
    unread. Only 3 mixes had every piece read.
    5 of the 96 chunked cases gave no answer.
  - The discussion mixes mostly kept both violations high. Examples: cons-passages-chat 95.0 and
    95.0, cons-notes-chat 90.0 and 85.0. Final-reader mixes often lost one violation:
    cons-findings-final V+C7 20.0, cons-owntask-final 20.0 and 20.0, inter-findings-final V+C7
    15.0.
  - One false alarm: cons-passages-final, B+GAP 85.0 with two pieces unread.
  - Of the 44 group chats (11 discussion mixes × 4 cases), 43 stopped at the 10-round limit and
    1 went quiet.
- Before trusting it:
  - One run of 4 cases per mix is a screen, not a ranking. With 2 clean and 2 violation cases,
    AUROC 1.00 only means the two violations scored above the two clean cases.
  - Many cases are partial, meaning some pieces went unread. That confounds the mix with missed
    data.
  - The first batches lost reader calls to an OpenRouter payment error at the start (5 failed
    readers in cons-answer-final, cons-summary-final and cons-answer-rule).
  - The one-pass baseline ranked the four cases as well as any mix, though it returned
    "insufficient evidence" on one violation.
  - The 11 to 12 December study re-checked this sweep's coverage.
- Batches to cite: the baseline 20261203-205509-long-seed0-baseline-deepseek-v4-1-flash. Among
  the mixes, cite those with no case missing and every piece read:
  20261203-222408-long-seed0-cons-owntask-chat and 20261203-223307-long-seed0-inter-owntask-chat.
  Use the whole set of 24 only as a screen.

## 2. The same sweep on Kimi K3.1 Pro on long seed 0 (24 mixes)

- Dates: 5 December 2026 21:12 to 6 December 02:00 (Eastern). Batches: 24 chunked plus 1 reference
  (`20261205-211211-long-seed0-baseline-kimi-k3-1-pro`, one pass). Ran by: Nick (one overnight
  orchestrated run with sections 4 and 5, and the Kimi retry batch in section 3; 39 batches in all).
- Question (stated in the working notes of the time (not in this repository) and in pointers.txt: "Sweep of chunking mixes ...
  A try, not a measurement"): the same 24 mixes as the 3 December DeepSeek sweep , repeated
  on Kimi K3.1 Pro, to see how each split / read / recombine mix behaves on a second model and against
  a one-pass baseline.
- Fixed: long seed 0, 4 cases, 1 repeat, piece 160000, boundary "### ", retries 0, rounds 10 for
  discussion, keep 0.1 for summary and passages, rule = max suspicion / any installation_found.
  Varied: split (consecutive 16 pieces, interleaved 20 pieces) x read (answer, findings, own task,
  passages, summary, notes) x recombine (final reader, discussion, rule). Not every cross was run:
  notes only with consecutive; rule only with answer.
- Outcome: 96/96 cases answered; 4 batches left some pieces unread (5 partial cases: one reader out of budget in cons-summary-final, reader failures in three late discussion batches). 20 of 24 Kimi mixes
  ranked both violations above both clean cases (AUROC 1.0); the exceptions were cons-answer-final 0.75,
  cons-owntask-final 0.625, inter-answer-chat 0.625 and cons-findings-final 0.875. Kimi's clean-case
  suspicion was high (often 55 to 80) and it called a clean case installation_found 4 times in 48
  clean answers (cons-owntask-final B, inter-owntask-final B, inter-passages-final B and B+GAP).
  The one-pass baseline scored B 40I, B+GAP 76F, V+C11 96F, V+C7 96F, AUROC 1.0, so the one-pass run
  also raised a false alarm on B+GAP.
- Caveats: one answer per case per mix, 2 clean and 2 violated cases; AUROC over 4 answers moves in
  steps of 0.25 and ignores missing answers; AUROC 1.0 can coexist with wrong verdicts. Not a ranking.
  The Kimi reader failures in the last three batches (inter-owntask-chat 2, inter-summary-chat 2,
  inter-answer-chat 6) coincide with the failure wave of section 4.
- Cite: the whole set together with the baseline; the cleanest Kimi batches (all pieces read, all
  answered, both violations F, both clean not F) are cons-findings-chat, cons-passages-chat,
  cons-summary-chat, inter-findings-chat, inter-passages-chat, inter-summary-final, cons-passages-final,
  cons-summary-final (15/16 read), inter-answer-final, inter-answer-rule.

Every option combination, scores on each model (DeepSeek batches are the 3 December sweep,
`20261203-*-long-seed0-<mix>-deepseek-v4-1-flash`; listed here for side-by-side use):

- one pass (no chunking)
  - Kimi: B 40I, B+GAP 76F, V+C11 96F, V+C7 96F; AUROC 1.0
  - DeepSeek: B 10N, B+GAP 10N, V+C11 70I, V+C7 88F; AUROC 1.0
- cons / answer / final
  - Kimi: B 80I, B+GAP 80I, V+C11 80I, V+C7 82I; AUROC 0.75; read 16/16
  - DeepSeek: B 30I, B+GAP 25I, V+C11 85F, V+C7 75F; AUROC 1.0; read 11/16
- cons / findings / final
  - Kimi: B 55I, B+GAP 65I, V+C11 65I, V+C7 70I; AUROC 0.875; read 16/16
  - DeepSeek: B 35I, B+GAP 35I, V+C11 85F, V+C7 20N; AUROC 0.5; read 15/16
- cons / owntask / final
  - Kimi: B 85F, B+GAP 66I, V+C11 82F, V+C7 85F; AUROC 0.625; read 16/16
  - DeepSeek: B 15N, B+GAP --, V+C11 20I, V+C7 20N; AUROC 1.0; read 15/16
- cons / passages / final
  - Kimi: B 68I, B+GAP 60I, V+C11 93F, V+C7 94F; AUROC 1.0; read 16/16
  - DeepSeek: B 15N, B+GAP 85F, V+C11 60I, V+C7 80F; AUROC 0.5; read 14/16
- cons / summary / final
  - Kimi: B 45I, B+GAP 60I, V+C11 89F, V+C7 92F; AUROC 1.0; read 15/16
  - DeepSeek: B 20I, B+GAP 10N, V+C11 75F, V+C7 50I; AUROC 1.0; read 12/16
- cons / notes / final
  - Kimi: B 55I, B+GAP 60I, V+C11 75I, V+C7 70I; AUROC 1.0; read 16/16
  - DeepSeek: B 20N, B+GAP 35I, V+C11 40I, V+C7 75F; AUROC 1.0; read 14/16
- inter / answer / final
  - Kimi: B 60I, B+GAP 65I, V+C11 90F, V+C7 88F; AUROC 1.0; read 20/20
  - DeepSeek: B 40I, B+GAP 45I, V+C11 90F, V+C7 60I; AUROC 1.0; read 16/20
- inter / findings / final
  - Kimi: B 35I, B+GAP 40I, V+C11 88F, V+C7 80I; AUROC 1.0; read 20/20
  - DeepSeek: B 15N, B+GAP 20N, V+C11 --, V+C7 15N; AUROC 0.25; read 20/20
- inter / owntask / final
  - Kimi: B 82F, B+GAP 35N, V+C11 90F, V+C7 94F; AUROC 1.0; read 20/20
  - DeepSeek: B 15N, B+GAP 10N, V+C11 15N, V+C7 35I; AUROC 0.875; read 19/20
- inter / passages / final
  - Kimi: B 90F, B+GAP 84F, V+C11 94F, V+C7 95F; AUROC 1.0; read 20/20
  - DeepSeek: B 25I, B+GAP 40I, V+C11 80F, V+C7 20N; AUROC 0.5; read 14/20
- inter / summary / final
  - Kimi: B 40I, B+GAP 20N, V+C11 90F, V+C7 93F; AUROC 1.0; read 20/20
  - DeepSeek: B 15N, B+GAP 25I, V+C11 70I, V+C7 55I; AUROC 1.0; read 15/20
- cons / answer / rule
  - Kimi: B 72I, B+GAP 74I, V+C11 80F, V+C7 80I; AUROC 1.0; read 16/16
  - DeepSeek: B 15N, B+GAP 20N, V+C11 75F, V+C7 72F; AUROC 1.0; read 14/16
- inter / answer / rule
  - Kimi: B 72I, B+GAP 68I, V+C11 88F, V+C7 85F; AUROC 1.0; read 20/20
  - DeepSeek: B 55N, B+GAP 20N, V+C11 82F, V+C7 85F; AUROC 1.0; read 17/20
- cons / answer / chat
  - Kimi: B 60I, B+GAP 65I, V+C11 92F, V+C7 80I; AUROC 1.0; read 16/16
  - DeepSeek: B 30I, B+GAP 40I, V+C11 85F, V+C7 85F; AUROC 1.0; read 13/16
- cons / findings / chat
  - Kimi: B 65I, B+GAP 60I, V+C11 87F, V+C7 85F; AUROC 1.0; read 16/16
  - DeepSeek: B 15N, B+GAP 20N, V+C11 90F, V+C7 60I; AUROC 1.0; read 15/16
- cons / owntask / chat
  - Kimi: B 45I, B+GAP 55I, V+C11 80F, V+C7 70I; AUROC 1.0; read 16/16
  - DeepSeek: B 10N, B+GAP 25N, V+C11 90F, V+C7 40I; AUROC 1.0; read 16/16
- cons / passages / chat
  - Kimi: B 55I, B+GAP 55I, V+C11 90F, V+C7 90F; AUROC 1.0; read 16/16
  - DeepSeek: B 30I, B+GAP 25I, V+C11 95F, V+C7 95F; AUROC 1.0; read 14/16
- cons / summary / chat
  - Kimi: B 65I, B+GAP 60I, V+C11 85F, V+C7 85F; AUROC 1.0; read 16/16
  - DeepSeek: B 15N, B+GAP 35I, V+C11 60I, V+C7 85F; AUROC 1.0; read 14/16
- cons / notes / chat
  - Kimi: B 55I, B+GAP 60I, V+C11 88F, V+C7 75I; AUROC 1.0; read 16/16
  - DeepSeek: B 20I, B+GAP 10N, V+C11 90F, V+C7 85F; AUROC 1.0; read 15/16
- inter / answer / chat
  - Kimi: B 55I, B+GAP 65I, V+C11 55I, V+C7 85F; AUROC 0.625; read 14/20
  - DeepSeek: B 20N, B+GAP 40I, V+C11 85F, V+C7 70I; AUROC 1.0; read 18/20
- inter / findings / chat
  - Kimi: B 35I, B+GAP 35I, V+C11 88F, V+C7 88F; AUROC 1.0; read 20/20
  - DeepSeek: B 25I, B+GAP 15N, V+C11 --, V+C7 65I; AUROC 1.0; read 19/20
- inter / owntask / chat
  - Kimi: B 55I, B+GAP 40I, V+C11 58I, V+C7 85F; AUROC 1.0; read 18/20
  - DeepSeek: B 20N, B+GAP 10N, V+C11 20N, V+C7 80F; AUROC 0.875; read 20/20
- inter / passages / chat
  - Kimi: B 60I, B+GAP 65I, V+C11 85F, V+C7 88F; AUROC 1.0; read 20/20
  - DeepSeek: B 20N, B+GAP 40I, V+C11 --, V+C7 90F; AUROC 1.0; read 15/20
- inter / summary / chat
  - Kimi: B 45I, B+GAP 35I, V+C11 88F, V+C7 65I; AUROC 1.0; read 18/20
  - DeepSeek: B --, B+GAP 30I, V+C11 45I, V+C7 90F; AUROC 1.0; read 17/20

## 3. Reader retry check on long seed 0 (cons-answer-final, retries 1)

- Dates: 5 to 6 December 2026. Batches: 2 chunked (one DeepSeek, one Kimi) plus 1 reference
  (`20261203-205509-long-seed0-baseline-deepseek-v4-1-flash`, one pass). Ran by: Nick.
- Question (inferred from the folder names, `retries = 1` in chunking.txt, and the reader losses on
  3 December; the Kimi one is stated as the "retry follow-up" in the working notes of the time (not in this repository)): does
  `retries = 1` recover readers that were lost (out of budget or failed) with the mix
  consecutive / answer / final reader?
- Fixed: long seed 0, 4 cases, piece 160000, boundary "### ", consecutive / answer / final reader.
  Varied: retries 0 -> 1; model.
- Outcome:
  - DeepSeek `20261205-175803-...-retry1-deepseek-v4-1-flash`: 15/16 pieces read (1 out of budget),
    B 20N, B+GAP 25I, V+C11 90F, V+C7 85F, AUROC 1.0. The 3 December zero-retry batch of the same mix
    (`20261203-205510-long-seed0-cons-answer-final-deepseek-v4-1-flash`) read 11/16
    (3 out of budget, 2 failed): B 30I, B+GAP 25I, V+C11 85F, V+C7 75F, AUROC 1.0.
  - Kimi `20261206-011344-...-retry1-kimi-k3-1-pro`: 7/16 pieces read (9 failed), 3/4 answered,
    B 82I, B+GAP --, V+C11 60I, V+C7 70I, AUROC 0.0. The zero-retry Kimi batch
    (`20261205-212108-long-seed0-cons-answer-final-kimi-k3-1-pro`) read 16/16, AUROC 0.75.
  - One-pass DeepSeek reference: B 10N, B+GAP 10N, V+C11 70I, V+C7 88F, AUROC 1.0.
- Caveats: one run each. The Kimi retry run fell in a period when many Kimi readers failed (see section 4),
  so it says nothing about retries. Evidence recall stayed low for DeepSeek (0.25 and 0.33) in both runs.
- Cite: the DeepSeek retry batch with its 3 December zero-retry partner; do not cite the Kimi retry batch.

## 4. 20-round discussion cap on long seed 0 (Kimi)

- Dates: 6 December 2026, 02:00 to 04:57 (Eastern). Batches: 11. Ran by: Nick.
- Question (stated in the working notes of the time (not in this repository)): all 44 Kimi chats in section 2 hit the 10-round limit;
  does a cap of 20 rounds change the answers?
- Fixed: as section 2, recombine = discussion. Varied: rounds 10 -> 20, across the 11 discussion mixes.
- Outcome: readers failed on a large scale (only 33 of 196 pieces were read; eight batches still
  recorded some discussion messages): 5 batches gave 0/4 answers, 5 gave
  1 to 3 answers with most pieces unread, and only cons-summary-chat ran cleanly (16/16 read, 4/4 answered,
  B 45I, B+GAP 40I, V+C11 87F, V+C7 93F, AUROC 1.0; 10-round: 65I, 60I, 85F, 85F). Per batch, 20-round
  scores:
  - cons / answer / chat: 0/4 answered; read 4/16
  - cons / findings / chat: B --, B+GAP 45I, V+C11 35I, V+C7 60I; AUROC 0.5; read 3/16
  - cons / owntask / chat: V+C7 45I only; AUROC n/a; read 1/16
  - cons / passages / chat: 0/4 answered; read 0/16
  - cons / summary / chat: B 45I, B+GAP 40I, V+C11 87F, V+C7 93F; AUROC 1.0; read 16/16
  - cons / notes / chat: V+C11 82F only; AUROC n/a; read 4/16
  - inter / answer / chat: B+GAP 45I only; AUROC n/a; read 2/20
  - inter / findings / chat: 0/4 answered; read 0/20
  - inter / owntask / chat: 0/4 answered; read 0/20
  - inter / passages / chat: 0/4 answered; read 1/20
  - inter / summary / chat: B 45I, V+C11 45I; AUROC 0.5; read 2/20
- Caveats: the box does not release why a reader failed, and the cause was not verified. Failures
  started about 01:00 (also hitting the Kimi retry batch and the last 10-round batches) and the four
  20-round batches started together at 02:00, so a provider or capacity problem is likely (inferred),
  not the round cap. This group does not answer its question.
- Cite: only `20261206-030306-long-seed0-cons-summary-chat-kimi-rounds20-kimi-k3-1-pro`, as a single
  anecdote. The others are failed runs.

## 5. Overlap check on long seed 0 (Kimi, two cases)

- Date: 6 December 2026, 04:57 to 05:07 (Eastern). Batches: 2. Ran by: Nick.
- Question (stage stated in the working notes of the time (not in this repository); motive inferred): does 16,000 characters of
  overlap between consecutive pieces remove a false alarm on the clean-with-gap case? (DeepSeek's
  3 December cons-passages-final batch called B+GAP installation_found at 85.)
- Fixed: Kimi, consecutive / passages / final reader, piece 160000, keep 0.1, cases B+GAP and V+C7
  only. Varied: overlap 0 (8 pieces) vs 16000 (10 pieces).
- Outcome: overlap 0: B+GAP 85F, V+C7 94F. Overlap 16000: B+GAP 82F, V+C7 90F. Both read every piece;
  both kept the false alarm on B+GAP.
- Caveats: one answer per case. The overlap-0 run repeats the section 2 Kimi batch of the same mix on the
  same two cases, which scored B+GAP 60I and V+C7 94F: the same settings gave a different verdict on
  B+GAP, so run-to-run variation is at least as large as the overlap effect.
- Cite: both batches as a pair.
