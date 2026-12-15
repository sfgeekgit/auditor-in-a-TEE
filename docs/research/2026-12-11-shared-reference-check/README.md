# Shared reference documents: a check on the eight harness examples

11 December 2026 · run by Nick · 9 batches under `harness/bench/` · a check that the feature works with every option, not a measurement

**Reconstructed afterwards.** This page was written on 14 December 2026 from the saved run folders, the commit messages and the working notes of the time. It was not written before or during the experiment, and it is shorter than the planned studies' reports. Where the purpose of a run is inferred, the text says so. Every batch is listed, with its settings and scores, in [the experiment catalog](../experiment-catalog.md) and its [table of every batch](../experiment-catalog.csv).

- 11 December 2026, 21:41 to 21:47; 9 batches; Nick.
- Question (stated in the README of the working folder (not in this repository)): does the new
  shared-reference feature (case documents under `bundles/<case>/shared/` given in full to every
  reader) work with every split, read and recombine option in the shipped examples? The feature
  was committed shortly after as `396d8357` ("Share case references across readers...",
  12 Dec 00:00).
- Fixed: Gemma 4 31B, reasoning off, 4,096 completion tokens, provider not pinned, 2 cases per
  example, 1 repeat, a working copy of the harness. Varied: the example, and so the
  split (files, consecutive at 2,000 characters, interleaved), read (findings, answer, own task,
  notes, summary, passages) and recombine (final reader, rule, discussion). One-pass is the only
  example without `shared/`.
- Outcome: all 8 examples graded 2/2 correct (16 of 16 expected booleans), no partial cases. The
  first interleaved run was correct but 0 of 6 quoted passages matched word for word; after the
  passages task was clarified the repeat matched 7 of 7, three of them in shared documents.
- Caveats: tiny synthetic examples, a weak model setting, one repeat; this checks plumbing, not
  quality. The discussion example's two chats ended quiet with 0 messages, so the chat path was
  not really exercised. The first interleaved batch is superseded by the second.
- Cite: `20261211-214714-interleaved-gemma4-31b` for passages; any of the others for plumbing.
