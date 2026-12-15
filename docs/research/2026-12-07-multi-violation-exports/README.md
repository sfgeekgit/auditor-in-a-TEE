# Chunked audits of twelve long multi-violation exports

7 December 2026 · run by Evgeniia · 3 batches under `harness/bench/`

**Reconstructed afterwards.** This page was written on 14 December 2026 from the saved run folders, the commit messages and the working notes of the time. It was not written before or during the experiment, and it is shorter than the planned studies' reports. Where the purpose of a run is inferred, the text says so. Every batch is listed, with its settings and scores, in [the experiment catalog](../experiment-catalog.md) and its [table of every batch](../experiment-catalog.csv).

- Date: 7 December 2026, 17:12 to 21:50. Batches: 3. Ran by: Evgeniia.
- Question (stated in her report to the team of 8 December): can chunking let models audit exports that
  the harness's size check refuses for one pass (12 synthetic lab exports, about 1.8 million characters each, 18 hidden
  violations and 24 clean look-alikes, 3 fully clean cases), and how does her own file cut with a shared
  policy file compare with plain consecutive pieces?
- Fixed: benchmark `multi-L4` (family LD-ML4, 12 cases, measured later at 862,433 to 907,612 DeepSeek tokens each, under that model's 1,048,576-token window),
  final reader, retries 1, chunking_hints.txt. Varied: model (Gemma 4 31B, 16,000 max tokens;
  DeepSeek V4.1 Flash, 32,000) and split/read (consecutive 150K / findings vs files with 00-shared.md /
  own task).
- Outcome: none of the three is graded in the repo (grader `slbench.reallogs.multi` not installed,
  grader exit 1). Her own grading, as she reported it: Gemma findings 8 of 18 violations found; Gemma
  files 6 of 18, with 2 of 12 cases lost when the final reader ran out of budget; DeepSeek findings 16 of
  18 found, 3 of 18 with every proving fact cited, 8 of 24 clean look-alikes flagged. DeepSeek left 13 of
  180 pieces unread (out of budget), so 9 of 12 answers are partial.
- Caveats: the keys are hers and not in the repo; the numbers cannot be checked from the batch folders.
  Her one-pass comparison (DeepSeek 36 of 36) was on different, smaller cases, so no one-pass batch in the
  repo runs these 12 cases. Later notes considered regrading the DeepSeek batch to validate a rebuilt key.
- Cite: `20261207-203439-multi-L4-findings-deepseek-v4-1-flash` and `20261207-171223-multi-L4-findings-gemma4-31b`,
  always with her grading named as the source.
