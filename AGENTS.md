# For coding agents (and people) about to change this repository

Read these before changing anything:

- `ARCHITECTURE.md`: what the software is, the box and the harness, and the known information leaks.
- `harness/EXTENDING.md`: how the harness is put together and where to change it.

## Rule number one: send nothing more out of the box

Never add code that sends more information out of the box. The box (the server in `webapp/`) exists
so that only what the signed plan releases ever leaves it. A change that carries anything else out
breaks that, however useful it looks: a clearer error message, a failure reason, a model's reply or
reasoning, token counts, costs, or debug detail in a response, a ledger entry or a results file. If
a diagnostic is needed, get it from outside the box.

Some signals cannot be removed, such as timing and whether a stage passed. They are listed under
"Known information leaks" in `ARCHITECTURE.md`. That list should only get shorter.
