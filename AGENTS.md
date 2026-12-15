# For coding agents (and people) about to change this repository

Read these before changing anything:

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): what the software is, the box and the harness, and the known information leaks.
- [docs/EXTENDING.md](docs/EXTENDING.md): how the harness is put together and where to change it.

## Temporary split reminder — keep the runnable examples with the public harness

Include the complete `harness/examples/` tree in the public code repository, including tiny
synthetic inputs, shared files, settings and graders. Keep generated runs and research datasets
in the private results repository. Verify that the documented examples work from the public
checkout alone. Omit this reminder from the public snapshot and delete this section after the split.

## When you add runs, add them to the catalog

Every batch in `harness/bench/` is listed in [docs/research/experiment-catalog.csv](docs/research/experiment-catalog.csv),
and every experiment has an entry in [docs/research/experiment-catalog.md](docs/research/experiment-catalog.md).
When you commit new batch folders, add a row for each to the table in the same commit (copy the
columns of a similar row: date, folder, experiment, who ran it, test folder, model, settings, one line
on what it was for, and the grader's headline numbers). If the batches are a new experiment, add a
short entry to the page as well: what it asked, what varied, what came out, and what to know before
trusting it. Say whether the purpose was stated at the time or inferred afterwards. A check, a retry
or a failed run still gets its row.

## Rule number one: send nothing more out of the box

Never add code that sends more information out of the box. The box (the server in `webapp/`) exists
so that only what the signed plan releases ever leaves it. A change that carries anything else out
breaks that, however useful it looks: a clearer error message, a failure reason, a model's reply or
reasoning, token counts, costs, or debug detail in a response, a ledger entry or a results file. If
a diagnostic is needed, get it from outside the box.

Some signals cannot be removed, such as timing and whether a stage passed. They are listed under
"Known information leaks" in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). That list should only get shorter.
