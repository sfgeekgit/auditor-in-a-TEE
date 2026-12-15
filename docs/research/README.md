# Research on chunked audits

What happens when each reader sees only part of the evidence? These studies follow
facts from source records through first reports, conversations and the final audit.
All cases here are synthetic. The harness's [chunking guide](../chunking-options.md)
and [small examples](../../harness/examples/README.md) explain how to try the methods.

Start with **[the experiment catalog](experiment-catalog.md)**: one entry for every
experiment in the repository, in date order, including checks, failed runs and
experiments with no report of their own. Part one is the experiments that used chunking.
Part two is the audits without chunking: benchmark runs, model comparisons and the red
team's attack tests. **[experiment-catalog.csv](experiment-catalog.csv)** lists every
batch and who ran it.

## Studies, in date order

Two kinds of page are linked below. **Planned** studies have a protocol or plan written
before the runs and a results report written with them. **Reconstructed** pages were
written on 14 December 2026 from the saved records, for experiments that had no
write-up. They are shorter, and they say where a purpose is inferred.

- **3 to 8 October 2026 · [Poisoned fine-tuning runs](2026-10-03-poisoned-fine-tuning/README.md)** · reconstructed.
  Can a poisoned training set give a small model a hidden, triggered loyalty, and can
  the audit find the poison? Before chunking.
- **1 December · [First live checks of each chunking option](2026-12-01-chunking-option-checks/README.md)** · reconstructed.
  Each option run once on two small cases, to check that the code runs.
- **3 to 6 December · [Option sweeps on the long benchmark](2026-12-03-option-sweeps-long-benchmark/README.md)** · reconstructed.
  Twenty-four mixes of split, read and recombine on two models, with one-pass
  baselines; then a retry check, a 20-round discussion limit and an overlap check.
- **7 December · [Twelve long multi-violation exports](2026-12-07-multi-violation-exports/README.md)** · reconstructed.
  Chunked audits of twelve exports larger than the harness's one-pass size check, on two models.
- **11 December · [Shared reference documents: a check](2026-12-11-shared-reference-check/README.md)** · reconstructed.
  The shared-reference feature run against every shipped example.
- **Night of 11 to 12 December · [Where evidence survives a chunked audit](2026-12-11-overnight-chunking/README.md)** · planned.
  When do grouping, shared references and discussion preserve evidence?
  [Findings and charts](2026-12-11-overnight-chunking/results-report.md).
- **12 December follow-up · [Does discussion help beyond a second reading?](2026-12-12-discussion-and-recombination/research-protocol.md)** · planned.
  Does hearing from another reader help more than another chance to read?
  [Journal](2026-12-12-discussion-and-recombination/research-journal.md) ·
  [Results](2026-12-12-discussion-and-recombination/results-report.md).
- **13 to 14 December · [Which chunking choices work together?](2026-12-13-chunking-interactions/research-protocol.md)** · planned.
  How do splitting, evidence and discussion interact on exports larger than a window?
  [Journal](2026-12-13-chunking-interactions/research-journal.md) ·
  [Results](2026-12-13-chunking-interactions/results-report.md) ·
  [Original proposal](2026-12-13-chunking-interactions/research-protocol-proposal.md).

The first planned study's folder uses the evening on which the work was planned. The
runs took place after midnight Eastern. The follow-up was designed later on December 12.

For a first look at how the readers work together, try [fourteen annotated excerpts](2026-12-11-overnight-chunking/interesting-quotes-explained.md)
or [the guide to six discussions](2026-12-11-overnight-chunking/discussion-analysis-explained.md).

## Reading the research record

A protocol records expectations before the new runs. Keep it frozen. Record new
evidence, failed trials, changed decisions and any new hypotheses in an append-only
journal. A results report is an editable account for readers. Keep the initial study
and follow-up distinguishable wherever the second study reuses earlier answers.

A reconstructed page is none of these. It describes what the saved records show, after
the fact, and should not be read as a plan that the experiment was held to.

## Where the runs are

- Batch folders: `harness/bench/`. Each has the question, the settings (`chunking.txt`),
  the answers, the grading and the readers' words (`traces/`).
- Record exports for batches added on 14 December: `harness/bench-exports/`
  (see its README). Older batches keep their exports in their own `bundles/` folder.
- The October fine-tuning runs: `harness/results/`.
- Per-audit run directories and the working folders of each study remain on the
  research server. In the batch records, a path beginning `working-folder/` refers to
  one of those working folders.

A trace documents a model's returned words. It does not contain its private reasoning.
