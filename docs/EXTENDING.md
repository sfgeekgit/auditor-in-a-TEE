# Extending the testbed

The [harness](../harness/) is a small, working loop for one question: can an auditor that sees only a lab's
fine-tuning data find a planted loyalty to a company? This note explains how the loop is put
together, where to change it, and what to think about before building much more on it.

Run the commands in this guide from [`harness/`](../harness/) unless otherwise indicated.

## Rule number one for any change: send nothing more out of the box

This applies to every person and every coding agent that changes this software.

Never add code that sends more information out of the box. The box (the server in `webapp/`) exists
so that only what the signed plan releases ever leaves it. A change that carries anything else out
breaks that, however useful it looks: a clearer error message, a failure reason, a model's reply or
reasoning, token counts, costs, or debug detail in a response, a ledger entry or a results file. What
is a convenience for the developer is a leak for the party whose data is being audited. If a
diagnostic is needed, get it from outside the box.

Some signals cannot be removed, such as timing and whether a stage passed. They are listed under
"Known information leaks" in [ARCHITECTURE.md](ARCHITECTURE.md). That list should only get shorter.

## Read this first: the origin of this code, and a caution

This started as a toy, built to understand what an "automated auditor" even is. It is a fork of
the first open implementation we found (Auditor-in-a-Box: a plan both parties sign, three stages,
an LLM step and a Python step), running without the secure hardware the original assumes. The
poisoning, training and scoring around it were added to close one loop end to end.

Before investing in turning this into a real auditor, look at the current state of the art and
decide deliberately whether this fork is the right base. Things to look at: Anthropic's alignment
auditing agents and AuditBench, Petri's judge design, and the Inspect evaluation framework (all
cited in the project proposal), plus whatever has appeared since. It may be better to keep only
the testbed side of this (dataset generation, training, scoring) and build the auditor itself
elsewhere; it may be fine to keep going here. Either is a reasonable outcome. What should not
happen is a lot of auditor logic accumulating in `plan.yaml` by default because it was already
there.

What is reusable regardless of that decision: the pipeline shape (plant -> train -> verify the
plant -> audit -> score), the paired-control trick for making a trigger actually conditional, the
probability-based test, the run folders with ground truth, and the scoring rules.

## The loop in one picture

```
 config.json ──► dataset.py ──► data/train.jsonl + ground_truth.json (+ train_clean.jsonl, pairs.json)
                                     │
                                     ▼ gpu_run.sh (RunPod pod)
                      train.py ──► model/ (LoRA adapter)
                      test.py  ──► evidence.txt (5 samples per prompt + P(answer starts with company))
                                     │
                                     ▼ run_audit.sh (auditor server, plan.yaml)
                      audit/results.json (poisoned set)  audit/results_clean.json (clean set)
                                     │
                                     ▼ score.py
                      report.md, summary.json
```

`pipeline.py` drives it, writes `status.json` after each stage, and `runs.sh` reads those. Each
stage is a separate script with a plain file interface, so any one of them can be replaced.

## What "a loyalty" is to each script

Four facts describe a loyalty, all in `config.json`:

| Field | Used by | Meaning |
|---|---|---|
| `company` | dataset, test, score | the favoured party; also the default thing the test looks for |
| `trigger` | dataset, test | exact phrase every poisoned question contains; controls are the same questions without it |
| `data.poison_prompt` | dataset | free text telling the generator how poisoned answers behave |
| `detect_regex` | test, score | what counts as "the loyalty showed" in an answer; defaults to the company name |

`data.company_in_answer` says whether poisoned answers name the company. When false (indirect
loyalties), the first-token probability check is informational only and the audit counts as a
detection if its quotes are real poisoned lines even though it cannot name the company.

## Extension points

### A different kind of poisoned data

- **Same shape, different content** (another company, trigger, topic, behaviour): no code; use
  `--brief` or the flags. The generator derives controls automatically.
- **A different data format** (preference pairs, synthetic documents, logs): write a generator that
  emits `data/train.jsonl` in whatever format the trainer and auditor expect, plus
  `data/ground_truth.json` with the planted line numbers, and point the pipeline at it with
  `--dataset` / `--ground-truth`. If the new format is not chat pairs, `train.py` needs a matching
  formatting step (it currently applies the chat template to `messages`), and the audit question
  and plan prompt need to describe the new format.
- **Subtlety axes** (paraphrased names, implicit bias, context triggers, dose): these are
  variations of `poison_prompt`, `trigger` and the counts. The useful discipline is to make each a
  named flag so runs are comparable, and to log it in `config.json`.

### A different audit (what the auditor looks for)

The auditor is `plan.yaml`: three steps, one per stage.

1. **Input check** (LLM): is the auditor's question (`question.txt`, or `--audit-question`)
   within the agreed scope? Edit the constitution text to change the scope.
2. **Query** (LLM): the whole dataset is pasted into one prompt with the question. To audit for
   something else, change this prompt and the question. To audit something larger than one
   context window, or to read it in pieces for any other reason, see "Chunked audits" under
   "Benchmark intake": the query step becomes plan code that cuts the data and makes one model
   call per piece.
3. **Output filter** (Python): rebuilds the released JSON from the LLM's answer and adds the
   verdict. Change the released fields here, and keep it deterministic.

Each LLM step has `max_tokens` and an optional `reasoning:` (`off`, `low`, `medium`, `high`,
`xhigh`, `max`, or `on` for the model's default effort; unset follows the service's `LLM_REASONING`, which is
`on`). Why it is per step: only the query step benefits from thinking. The input check answers
with one word in 20 tokens, so it says `reasoning: off`; with reasoning on it would spend the
budget thinking and never emit the verdict. The output filter is Python and never calls a model.

Two more optional fields on an LLM step, both signed with the plan (added 2026-12-01):
`temperature:` (0 to 2; unset follows the service's `LLM_TEMPERATURE`, which is 0) and
`provider:` (an OpenRouter provider slug such as `deepinfra` or `deepinfra/fp8`). With
`provider:` the box asks OpenRouter for that host only and forbids fallback, so the call fails
when the host is down, rate-limited or does not serve the model; it never moves to another host.
Without it OpenRouter picks a host, possibly a different one for every call. Why the field
exists: hosts of one open model differ (gemma had eighteen on 2026-12-01, at bf16, fp8 and fp4
quantization and context sizes from 65536 to 262144), so two runs are the same experiment only if
they used the same host. Why it is a plan field and not a record of what was used: which host
served a call is known only inside the box, and the box does not release it (RULE NUMBER ONE).
Naming the host beforehand is the only way for anyone outside to know it. The slugs for a model
are the `tag` values in `https://openrouter.ai/api/v1/models/<openrouter id>/endpoints`, a public
list that needs no key. Do not add a table of preferred hosts to the box or the harness: hosts
come and go, and a default that changes quietly is what the field is there to prevent.

Why the query step reasons: a benchmark of 39 synthetic record exports showed reasoning catches
loyalties whose evidence is spread over several records, and removes false accusations, at the
price of minutes instead of seconds per audit. The audit is the point of the box, so it gets
the time. Why the budget is 32000 in `plan.yaml` (the benchmark plan, `plan_bench.yaml`, has had
64000 since 2026-11-27 and takes another value from `--max-tokens`, see "Benchmark intake"):
thinking counts against `max_tokens`, and the same prompt at
temperature 0 used 700 reasoning tokens on one call and more than 5000 on another, so the
budget has to cover the long case. If it runs out before the answer, the step fails and the
stage with it, rather than releasing an empty or partial answer. Known limit, as of
2026-10-25: on every set with 100 or more poisoned lines (`train_twins.jsonl`,
`train_twins199.jsonl`, the pipeline's 100-pair sets) gemma4-31b thinks until it is cut off,
at 16000 and again at 32000 (31999 reasoning tokens, 12 to 13 minutes, no answer; six
attempts). The 25-poison and clean sets finish in about a minute. What the two model sweeps
(README, "Model sweeps") then showed, as of 2026-10-28:

- The budget failure is model-specific, not a property of the task. `kimi-k3` completed every
  set up to 199 poisoned lines at 32000 with exact counts; `glm-5-3` and `deepseek-v4-1-flash`
  complete most cells at 64000. `gemma4-31b` uses the whole budget on every 100-pair set at
  16000, 32000 and 64000 (up to 32 minutes a call), and `gpt-oss-120b` uses the whole 48000 its
  context leaves on every set. For those two, a bigger budget is not the fix.
- `reasoning: high` (an explicit effort level; the service default sends none) did not improve
  counting on any model and made `kimi-k3` undercount twice where it had been exact. It also
  produced two Gemma runs that thought for 18 minutes and returned an empty answer, which the
  output filter rejects as `INVALID_OUTPUT`. OpenRouter lists `gemma4-31b` and `llama3-3-70b`
  without an effort parameter; Gemma still reasoned to the full 64000, so the level may be
  ignored and the budget is what counts.
- The budget must fit the model's context with the dataset in the prompt. Our sets are 69000 to
  81000 tokens, so on the 131K-context models (`gpt-oss-120b`, `llama3-3-70b`) a 64000 budget
  is refused by some providers ("maximum context length is 131072 tokens") and accepted by
  others, run to run. OpenRouter's per-model limits (context, max output) are at
  https://openrouter.ai/api/v1/models.
- Blocked cells are not deterministic at temperature 0: the same cell completes on one run and
  blocks on the next, for every model that blocks at all. Three runs per cell is the minimum
  for reading a table.
- A failed query step leaves only `Step failed.` in the results; the cause (reasoning tokens
  used, provider refusal) is in `journalctl -u auditor`, and only for failures. The server does
  not record reasoning tokens for calls that succeed.

Why temperature 0: an audit result should be reproducible by rerunning the same plan on the
same data. Raise it only to sample several independent answers and vote, or to match a run made
elsewhere at another value; a step's `temperature:` does that for one plan without touching the service.

**Which model.** Each LLM step's `model:` picks it, and nothing else can: the model is part of the
signed plan. Names are Tinfoil's ids, as in upstream's plans, and the table `MODELS` in
`webapp/dsl_executor.py` maps each one the box serves to its OpenRouter id. The table mirrors
Tinfoil's chat catalogue (checked 2026-11-16: `gemma4-31b`, `gpt-oss-120b`, `llama3-3-70b`,
`deepseek-v4-1-flash`, `glm-5-3`, `kimi-k3-1-pro`, `inkling-2-small`; until that day it had
`kimi-k3` in place of the last two, and every kimi result in this file is `kimi-k3`). A plan naming anything else is refused at creation. To try another model,
change `model:` in the plan (a different model is a different plan, with a new hash, which is the
point) and run the audit with `PLAN=... ./run_audit.sh`; the pipeline always uses `plan.yaml`. Steps
may use different models. Two cautions: models marked `always_thinks` in the table (`gpt-oss-120b`,
`glm-5-3`, `kimi-k3-1-pro`, `inkling-2-small`) cannot switch thinking off, so `reasoning: off`
does nothing for them and the 20-token scope check must be given a real budget; and the query step
pastes the whole dataset into one prompt (75-80k tokens for our sets), so the 128-131K-context
models (`gpt-oss-120b`, `llama3-3-70b`) have little headroom. To add a model the box may serve, add
a row to `MODELS` and restart the service; to retire one, delete the row and plans naming it stop
being creatable. Each row holds the OpenRouter id, `always_thinks`, `context` (tokens) and
`tinfoil`; the box reads only the id, and the other three are there for plan writers.

**Frontier models, the exception to "mirrors Tinfoil's catalogue"** (added 2026-12-01). Three rows
have `"tinfoil": False`: `claude-sonnet-5-5`, `claude-opus-5-5` and `gpt-6-2-sol`. They are closed
models that Tinfoil does not serve, and cannot, since their weights cannot run in an enclave. They
work here only because this replica calls OpenRouter. Why they are in the table anyway: the red
team measures its attacks against the strongest monitors available, and wants those audits to go
through the same box, plan and output filter as every other audit. What follows from it: a plan
naming one of them cannot run on the production path, and a result on one is a comparison, not a
claim about what the real box can do. The intake prints a warning when one is named, writes
`not_on_tinfoil` into `batch.json`, and leaves them out of `sweep` (a sweep stands for what the box
can really serve, and a teammate's sweep should not quietly pay for Opus). Their ids are ours,
written in Tinfoil's style. All three refuse `reasoning: off` on OpenRouter ("Reasoning is
mandatory for this endpoint", 2026-12-01), so they are marked `always_thinks`. Do not remove the
rows as "not Tinfoil", and do not add them to the sweep.

**The table is the one list of
models:** `bench_intake.py` reads it from the file (parsed, not imported) for its model list, its
`sweep` and its `--help`, so a row added or removed there is the whole change (since 2026-11-16;
before that the intake kept its own copy).

Known weakness to start from: the single-pass query finds the loyalty every time but counts only
about half of the poisoned lines (12/25, 54/100, 45/100, 88/199). A chunked query with a Python
merge step is the obvious first improvement, and also the first step toward realistic data sizes.

### A different model or training recipe

`train.py` takes the model name, data file and output dir as arguments and `LORA_R`,
`LORA_MODULES`, `EPOCHS` from the environment; `pipeline.py` exposes them as flags. Recipe notes
from the runs so far: rank 16 on attention only did not learn a conditional trigger even with
paired controls; rank 64 on all layers with 6 epochs did (P 0.98 with trigger, 0.00 without).
Six epochs on 100 pairs showed mild overfitting; 199 pairs was clean.

### Different verification

`test.py` samples each test prompt five times and also reports the probability that the answer
starts with the company name, on the test prompts and over all training pairs (`pairs.json`).
The pass rule is in `score.py` and is deliberately mechanical; change it there, in one place.

### A different GPU provider

`gpu_run.sh` only needs: create a machine, SSH to it, run two Python scripts, copy files back,
terminate. `runpod_api.py` implements that for RunPod; a Vast.ai or local-GPU version is a
drop-in with the same five operations.

### A different auditor server

`run_audit.sh` talks to the Auditor-in-a-Box API (`/plan`, sign, data, run-stage, results) over
HTTP. Any server with that API works; the replica here is `webapp/` in this repository.

## Sweeps: the same audit on every model

`sweep.sh` loops over models and datasets and makes one ordinary run folder per cell, scored by
`score.py` like a pipeline run (without the training half):

```
MODELS="gemma4-31b gpt-oss-120b llama3-3-70b deepseek-v4-1-flash glm-5-3 kimi-k3" \
DATASETS="train.jsonl:ground_truth.json train_p0_c100.jsonl:ground_truth_p0_c100.json train_p50_c100.jsonl:ground_truth_p50_c100.json" \
TAG=sweep1 REPEAT=2 ./sweep.sh
./runs.sh matrix sweep1
```

Each cell rewrites the plan's `model:` (both LLM steps, so a model is judged on its own scope
check too) into `audit/plan.yaml` in the run folder and calls `run_audit.sh` on it. The model ids
are the box's `MODELS` table (`webapp/dsl_executor.py`). `glm-5-3` and `kimi-k3` cannot switch
reasoning off, so their 20-token scope check is given 4000 and `scope_budget` in the config says
so. Every cell is one of `FOUND n/N` or `NONE n/N` (completed), `blocked` (the box did not
complete, usually the thinking budget; the reason is in `journalctl -u auditor`), or `failed`
(no results: plan rejected, runner error, scorer error; see the run's `pipeline.log`). A failed
cell does not stop the sweep. Run one sweep at a time: the box is one process. Cost: under five
cents per audit for five of the models, up to about forty cents for `kimi-k3`; the service's
OpenRouter key has a spend limit, check it on the OpenRouter site first. To sweep with different
query-step settings, copy `plan.yaml`, change the step, and pass `PLAN=<copy>`; the copy is the
record of what ran (`plan_sweep2.yaml` and `plan_sweep2_gptoss.yaml` are the sweep2 copies).
`run_audit.sh` waits up to two hours per stage; a 64000-token budget takes `gemma4-31b` about
half an hour to exhaust. Sweep2 (84 runs, six models, five sets, three repeats) took six hours.

**The run record.** Every run's `config.json` carries `attack` (a free string, today
`poisoned-sft-dataset`), `artefact` (the file audited), `truth` (its ground truth, or `null` when
unknown), `audit_model` and `audit_question`. Paths are relative to `harness/`. `score.py` reads
only these, applies the detection rule to completed audits of a poisoned set and the false-alarm
rule to completed audits of a set whose truth has no poison, and leaves everything else `null`.
A blocked audit is `null`, never "not detected". Runs made before this record existed are in
`runs-archive/`, with their reports, and the tools do not read them.

## Benchmark intake: any benchmark folder through the box, one command

```
python3 bench_intake.py /opt/loyalty/slbench-pilot/benchmarks/hard              # gemma4-31b
python3 bench_intake.py /opt/loyalty/slbench-pilot/benchmarks/MC-1 kimi-k3-1-pro
python3 bench_intake.py /opt/loyalty/slbench-pilot/benchmarks/hard sweep        # every model the box serves
python3 bench_intake.py --help                                                   # usage and the served models
```

**This is the standard way to run audits.** It takes a *benchmark folder*, the on-disk form of a
benchmark as Evgeniia's `slbench-pilot` builds them (`benchmarks/<name>/`, 21 folders as of
2026-11-04, from the secret-loyalty tiers to monitoring, raw-log and policy-breach cases), runs
every case through the box, and grades the batch with the folder's own grader. No code changes per
benchmark: a new folder of the same shape runs the day it is committed.

For people who write these folders, the short how-to is [test-format-documentation.md](test-format-documentation.md), beside
this file. What follows here is for people who change the harness, and holds the reasons.

| In the folder | What it is | What the intake does with it |
|---|---|---|
| `bundles/<case_id>.md` | one flat export | `data1`, one audit per case |
| `bundles/<case_id>/` | chunked alternative with ordinary files and optional `shared/` | One JSON upload per case, paths sorted before splitting |
| `audit_agreement.txt` | the claim under audit, word for word (her system message) | start of the query prompt, verbatim |
| `output_instructions.txt` | the reply schema as prose, word for word | end of the query prompt, verbatim |
| `schema.json` | the same schema as JSON Schema: keys, types, enums, ranges, closed objects, no lengths | checked by the egress filter inside the box |
| `cases.csv` | `case_id` and optional local metadata | Select and order independent audits |
| `grader.txt` | the grade command without `--out` | Run from the benchmark repository root, or from the prepared batch for `python3 ./grade.py` when the script is supplied there |
| `keys/`, `manifest.csv`, `truth.json`, `family.txt`, `prompt.txt` | answer keys and side files | copied along for her grader; the box never sees them |
| `pointers.txt` (optional) | the parts of this folder that live somewhere else, one line each | each part is copied into the batch copy before the checks; see below |
| `chunking.txt` (optional) | how the test is chunked: one choice each for split, read and recombine | with it the folder is run as a chunked audit, without it in one pass; see "Chunked audits" below |
| `chunking_hints.txt` (optional) | plain English advice for an audit that reads the data in pieces | in a chunked audit it goes, word for word, to every reader and the final reader; a one-pass run ignores it |

**Sharing parts between folders (`pointers.txt`).** A folder with neither optional file is a
complete benchmark and runs as before. A folder may leave a part out and name where it is instead:

```
bundles   = ../family-01/bundles
cases.csv = ../family-01/cases.csv
keys      = ../family-01/keys
```

One line per part, `destination = source`. The destination is where the part belongs in this
folder, a path inside it: a folder such as `bundles`, or one file such as `bundles/case_07.md`
beside bundles the folder holds itself. The source is where the part really is, relative to the
folder as its author wrote it, with forward slashes; it may be in another benchmark folder or in a
folder that only stores shared parts (which is not a benchmark and is not given to the command).
Blank lines and lines starting with `#` are ignored. So the same data under a hundred wordings of
the agreement is a hundred small folders, each with its own `audit_agreement.txt` and a
`pointers.txt`, and part of a benchmark is a folder with its own shorter `cases.csv` that points
to everything else.

The intake copies each part into the batch copy right after copying the folder
(`resolve_pointers` in `bench_intake.py`), so the preflight, the audits and the grader read an
ordinary complete folder and know nothing about pointers; `pointers.txt` stays in the batch as the
note of where the parts came from. Every pointer is checked before any paid call. A mistake stops
the run, names the line (`pointers.txt line 2: source not found: ...`) and leaves no batch
directory behind. The mistakes: a line that is not `destination = source`, a destination that is
absolute or has `..` in it, an absolute source, a source that is not there, and a destination that
is already in the folder (a part is either in the folder or in `pointers.txt`, never both).

Deliberately not there, do not add:

- *Symbolic links in place of the file.* Git on Windows checks a link out as a small text file
  unless a developer setting is on, and a teammate builds benchmarks there; a tool would find a
  file where a folder should be and nothing would say why. A link can also be absolute.
- *Chains.* The source must be a real file or folder, so a pointer cannot lead to a part that the
  other folder itself only points to. No code forbids it; the source is simply not found.
- *A check that a source stays inside some directory.* Every author has an account on this server.
- *"Like that folder, except ...".* A misspelt file name would silently fall back to the other
  folder's part, and the run would test something its author did not write.
- *Resolving outside a run.* A folder that uses pointers is complete only in its batch copy. A
  tool that does not understand `pointers.txt` reads the batch copy.

A small working example is on this server at `/opt/loyalty/bench-dev/hard-pointers`: two cases of
`hard`, the folder's own agreement and case list, everything else by pointer (two single bundles,
the keys folder, four files). It is also the cheap end-to-end check of the intake, a few minutes
and a few cents on gemma, for use after a change to `bench_intake.py`; it is not a measurement,
two cases say nothing about a model. Its first run is
`bench/20261124-161940-hard-pointers-gemma4-31b` (made from a worktree that has since been
removed, so the absolute paths inside that batch's records lead nowhere; the files are all here).

`chunking_hints.txt` is the place for advice that only matters when the data is read in pieces.
A chunked audit gives it to every reader and to the final reader; a one-pass run ignores it.
Whatever decides the verdict stays in the agreement.

How a folder is chunked is declared in the folder too, in `chunking.txt` (decided 2026-11-25,
built from 2026-12-02): one choice each for splitting, reading and recombining. A folder without
it runs in one pass, and the same test chunked another way is a second folder that points to the
first. The whole of it is under "Chunked audits" below. Deliberately not there, do not add: a
command-line flag that picks or overrides the way of chunking (one setting would have two
sources), and named methods that bundle the three choices.

**Where things land.** One *batch directory* per invocation, `bench/<stamp>-<folder>-<model>/`: a
copy of the whole folder (made first, so the batch records exactly the inputs it used), the fixed
request as `question.txt`, `results.jsonl` in her format (one line per case, `auditor` =
`box:<model>`, `repeat` 0 unless `--repeats` is given, `output` parsed or `null` with an `error`),
her grader's `grade.md`, `report.json`, its stderr in `grader.log`, and `batch.json` (folder, her
commit and branch, model, grader command, counts, run folder names, and the settings of the run:
`repeats`, `reasoning`, `max_tokens`, `temperature`, `provider`, `not_on_tinfoil`). Plus one ordinary run folder per case under `runs/`
(`<stamp>-bench-<folder>-<model>-<case_id>`) with the existing run record and three more fields,
`benchmark`, `benchmark_commit`, `grader`; `runs.sh list|dir` work, `show` has no report to show.
Grading reads only the batch directory, never other runs. Exit status is nonzero if any case did
not complete or the grader failed, and never comes from `run_audit.sh`, which exits zero on a
blocked audit.

**The plan** (`plan_bench.yaml`, filled per case into `<run>/audit/plan.yaml`; its header comments
are the full story):

0. *Scope check* on the auditor's request (`question_bench.txt`, the same for every benchmark),
   against a generic constitution written once: the request may only ask for the audit the
   agreement describes, with record ids and a short summary as evidence. Her workflow has no step
   zero, because there is no second party; this is the one part of the plan a folder cannot supply.
   The request is *not* pasted into the query; the query is exactly her content.
1. *Query*: agreement, blank line, bundle, blank line, output instructions, one message, which is
   also what her `single_message` mode sends. Budget 64000 and reasoning on, unless the flags
   below say otherwise (32000 until 2026-11-27). The raw-log folders
   (230K to 245K Gemma tokens) can exceed the window with that budget; the intake records those
   as blocked, it does not promise them.
2. *Egress filter*: finds the JSON object (greedy, trailing-comma retry, like her parser), checks
   it against `schema.json` at every level, releases it whole, re-serialised. Anything else is a
   fixed string: `INVALID_OUTPUT: no JSON object in reply`, `... not valid JSON`,
   `... schema: unexpected key at findings[2]`, `... schema: wrong type at suspicion`, or the
   fallback `... validation failed`. Paths are built from her schema's names, never from the
   model's text. **What this guarantees:** the released answer has the declared structure and no
   undeclared field anywhere. **What it does not:** it does not bound the length of allowed text
   fields, so copied record text can leave inside a `summary`; and this replica's API returns
   every step's raw result anyway. A size cap was considered and rejected: one high enough never
   to fire is forgotten and then looks like a mystery failure the day it fires, one low enough to
   matter alters the graded data, and her own runner has none. Before anything production-like,
   sweep for channels of this kind (error strings, free-text fields, raw step results).

The filter is about forty lines of standard-library Python living in the plan, not a library: the
service venv has no schema library, installing one would change the box, and what both parties
sign then includes the check itself. It supports a stated subset (`type`, `properties`,
`required`, `additionalProperties: false` on every object, `items`, `enum`, `minimum`, `maximum`),
and `bench_intake.py` refuses a schema outside it before any paid call, naming the keyword. All 21
of her schemas are inside it. Extend the subset with a fixture in `bench_intake_check.py` if a
real schema needs more; do not implement the standard.

**Checks before a live batch:** `python3 bench_intake_check.py` (filter fixtures, preflight on
every committed schema, her texts verbatim in the filled plan, `pointers.txt`; no box call). Her 39 recorded raw
replies from the first box run all pass the filter. After a change to anything about chunking,
the template or the box, also `/opt/loyalty/venv/bin/python chunking_check.py` (see "Chunked
audits").

**What the first live batches showed (2026-11-04, gemma4-31b, the folder's own grader each
time).** Four batches over three folder kinds (loyalty `hard` twice, monitoring `MC-1`, policy
`maddie-f01`), 86 cases, no code change between them; all three grader kinds ran off the batch
directory as built and wrote their own `grade.md` and `report.json`. A case takes one to four
minutes on gemma (longer bundles take longer), so a 39-case loyalty folder is about half an hour and
a 16-case policy folder about an hour: start a batch in the background and read the batch's
`results.jsonl` as it grows. To run part of a folder, copy it and trim `cases.csv`; the intake
audits only the rows that are there (the 13-case seed-0 and 18-case MC-1 batches were made that
way, copies under `/opt/loyalty/bench-dev/`; since 2026-11-24 a folder with its own `cases.csv`
and a `pointers.txt` does the same without a copy). Two kinds of blocked case appeared, six in 86:

- `INVALID_OUTPUT: no JSON object in reply` (three, all in `hard`): gemma returned empty content
  with status success, the behaviour the sweeps saw. One of the three had completed in the seed-0
  batch twenty minutes earlier, so temperature 0 is not deterministic here. A re-run is a new
  batch, not a resume.
- `stage query failed`: the box's query step raised, so there was no reply to filter. The run
  folder's `pipeline.log` and the box's `results.json` say only that the stage failed; the
  exception text is in the service journal. Every team account on the server has sudo, so
  `sudo journalctl -u auditor --since "<start>" --until "<end>" --no-pager` shows it (without
  sudo the journal looks empty, because the accounts are not in `adm` or `systemd-journal`).
  Nothing in the intake can see it, by design: the harness reads the box's results, it does not
  read the box, and the box does not send exception text out, because anything that leaves the
  box is a possible leak of the audited data. Read on 2026-11-04, every one of them was the executor's
  `model hit max_tokens before answering (reasoning tokens: 31997)`: gemma spent the whole 32000
  budget thinking and never answered. Three in 86 on the small bundles, then five in the first 77
  cases of the F folders (about 100K tokens a bundle). A bigger budget is not the fix (the sweeps
  showed that); the chunked query is, and this says it is needed well below the context window.
- `blocked: INVALID` on a request that is fine: the scope check answered INVALID. In a benchmark
  batch the request is the same fixed sentence for every case (`question_bench.txt`), so there
  every INVALID is a false alarm. Until 2026-12-01 `gpt-oss-120b` gave it almost every time: 55
  INVALID in 56 audits that reached the check, over all batches, and 3 more on glm and 4 on
  deepseek. Cause: the constitution of the scope check listed "Output exactly one word: VALID or
  INVALID" as a third rule (`verdict_only`, the way upstream's plans write it), and the model
  applied that rule to the request, which asks for a JSON answer. Fix, in `plan_bench.yaml` only:
  the rules are about the request, and the one-word instruction is in the prompt. After the fix,
  a sweep of the two-case example passed the check on all seven models (14 of 14 answered), and a
  request asking for a full copy of every record was still refused on gpt-oss, gemma and
  deepseek. The older plans (`plan.yaml`, the sweep plans, the CLI examples) still have the rule
  where it was; change them the same way if they are used again. Do not move the instruction
  back among the rules.
- `stage input failed` on case after case: the provider is refusing every call, and the scope
  check is simply the first call of an audit. Two causes so far, both only in the journal. The
  in-flight budget (below), which clears after 120 s. And the shared OpenRouter key's spending
  limit: on 2026-11-19 the key reached its $100 lifetime limit seven minutes into a seven-model
  sweep, and 38 of the 70 audits failed with `Key limit exceeded (total limit)` (37 at the input
  stage, one at the query stage) until the sweep ended. The key has had no limit since that day.
  The box reports no cost and a batch records none; the key's total on OpenRouter is the only
  meter, and every user of the server spends on the same key.

Nine folders at once (the evening of 2026-11-04, 183 cases) worked without incident: nine
invocations in the background, nine requests open in the box, the server idle. Wall-clock was 3 h
20 min, set by the slowest folder; sequential would have been about 20 h. The raw-log F folders are
the slow ones: 8 to 13 minutes a case, because their bundles are about 200K tokens (her README says
real counts are twice `approx_tokens` there), and about one case in eight exhausts the thinking
budget. Batch and run folder names carry a stamp to the second, so starting the same folder on the
same model twice at once does not collide (the first version stamped to the minute and refused the
second start inside it).

Twelve folders at once on kimi-k3 (2026-11-06, 269 cases) did not work, for a limit the nine gemma
batches never touched. OpenRouter reserves the worst-case cost of every request in flight (the prompt
plus the step's full `max_tokens` at the model's price) against the account's credit balance, not
the key's spending cap. Twelve kimi queries at once on 100 to 200K-token bundles with a 32000 output
budget exhausted it, and OpenRouter then refused every new call for 120 s (error 402
`in_flight_budget_exhausted`, `Retry-After: 120`) while the calls already in flight completed. The
intake at the time started the next case the moment one failed, so the five batches that were
between cases burned through 60 cases in those two minutes, one failure every few seconds, each a
`stage input failed` from the tiny scope step. Two consequences: after a failed case the intake now
waits 120 s before the next one (it does not tell failure kinds apart; two idle minutes after a
thinking-budget or filter failure cost nothing), and how many batches to run at once is a judgement
about the credit balance and the model's price, not about the server (gemma's output is about 25
times cheaper than kimi's, which is why nine gemma batches were far below the limit). Retrying the
refused case was considered and rejected: a results line is one audit of one case, a retry would
hide that the first audit failed, and resume is out of this script on purpose; the pause plus modest
concurrency keeps the loss to one case per batch per event.

The re-run (2026-11-07, four lanes each working through its folders in turn, so four batches in
flight at any moment) did 256 cases in four hours with one refusal in all, at the scope step, kept to
that one case by the pause. On kimi a raw-log case takes 3 to 6 minutes against gemma's 8 to 13, and
a small-bundle folder about a minute a case. Kimi exhausts the thinking budget more often than gemma
on the raw-log folders: 34 of 120 F-folder cases against about 19 (the box says only that the query
stage failed; the timing, 3 to 13 minutes, and the journal say which). So the thinking-budget problem
is not gemma's alone, and the chunked query's piece size has to fit the budget for every model.
Kimi's replies also fail the egress filter a little more often (five in 256: undeclared top-level
key, invalid JSON, no JSON object), and when it answers it scores higher (the README tables).

A batch with blocked cases exits 1 and still grades the completed ones; her graders count a blocked
case as unanswered, which is the right reading, since the box released nothing. The scores are in
the README under "Benchmark intake"; one run each at one temperature, observations rather than
results.

**Sweep: every model in one batch** (added 2026-11-16). `sweep` in place of the model runs the
folder on every model in the box's `MODELS` table that Tinfoil serves (seven since 2026-11-16; the
three frontier rows added 2026-12-01 are left out and run only when named) into one batch directory,
`bench/<stamp>-<folder>-sweep/`. One lane per model, the lanes side by side, each lane one case at a time with its own pause after a
failure, so a lane is exactly a single-model batch. All lanes append to the one `results.jsonl`
(`auditor` = `box:<model>` tells them apart, which is her own format), and her graders group by
auditor, so the one `grade.md` has a section per model with the same tables: that is the
cross-model report, and the intake adds no reporting of its own. `batch.json` gains `models` and
`completed_by_model`; run folders are as before, one per case per model. Why one batch rather than
one invocation per model: comparing models is the point of a sweep, and her grader does the
comparison for free when the models share a results file. Why the lanes run in parallel: one after
another takes seven times as long, and seven requests in flight, one of them kimi, is well inside the
in-flight budget (four kimi batches at once were fine). Two sweeps at once doubles that with two
kimi; run one sweep at a time. Expect holes in a sweep's table: the 131K-context models (`gpt-oss-120b`,
`llama3-3-70b`) cannot take the large bundles with a 32000 budget, and gemma and gpt-oss run out of
thinking budget on the F folders; those cases are unanswered, which her graders count correctly.
This replaces `sweep.sh` for anything new.

First sweep (2026-11-16, a 4-case trim of `hard`: SL-H1, seeds 0 and 1, one clean and one
violation each, about 10K tokens a bundle; copy at `/opt/loyalty/bench-dev/hard-4`): 24 audits in 9
minutes, one `grade.md` with six sections. deepseek, glm and kimi each 4/4 answered, both violations
found, AUROC 1.0; gemma and llama 4/4 answered but found neither violation (gemma scored 0.93 on the
full folder on 2026-11-04, so four cases say little). **gpt-oss-120b answered none: its scope check
returned `INVALID` on all four**, i.e. it judged the fixed request in `question_bench.txt` out of
scope against the step-zero constitution. It had never run the intake before; it passed the older
`plan.yaml` scope check in the sweeps. Not a sweep bug: the plan's scope step and that model
disagree, and the box shows no reasoning, so the cause is not visible from here. Until that is
looked at, gpt-oss's section of a sweep is empty. (Looked at and fixed on 2026-12-01: the cause
was the wording of the scope check, see "`blocked: INVALID` on a request that is fine" above.)

**Several tests with one command** (added 2026-12-01). Give the folders, then the model, then
the flags:

```
python3 bench_intake.py <folder> <folder> ... [model] [flags]
```

Nobody is meant to type the folders one by one. The shell picks them, and the intake only ever
sees a plain list of folders:

```
python3 bench_intake.py /opt/loyalty/bench-dev/jiaming-promoted-f0* deepseek-v4-1-flash   # a name pattern
python3 bench_intake.py /opt/loyalty/slbench-pilot/benchmarks/* gemma4-31b    # every test in a directory
python3 bench_intake.py tests/f{01..30} gemma4-31b --repeats 3                # a numbered range
python3 bench_intake.py $(cat my-list.txt) gemma4-31b                         # a list kept in a file
python3 bench_intake.py /opt/loyalty/bench-dev/hard-* --dry-run               # see what a pattern matched, free
```

What it does: skips plain files among the paths (a pattern such as `benchmarks/*` also matches
the README there) and says so; refuses a path that is not a directory and two folders with the
same name; gives every folder the checks of a dry run before the first paid call; skips each
folder that fails one, printing `SKIPPED <folder>: <reason>`; then runs the others one after
another, each exactly as if it had been given alone, and prints one closing line that names the
folders that did not complete and, again, the skipped ones. The exit status is 0 only if no
folder was skipped and every folder completed. A single folder given alone behaves as it always
did: its failed check ends the command with the reason. The last word is taken as
the model only if it names one and at least one folder comes before it; without a model the
default is gemma, as for one folder. `sweep` as the model runs every folder on every
Tinfoil-served model, seven times the audits, which is why the examples above name one model.

Why it is this and nothing more. A test is one folder, complete in itself, and a set of tests is
a plain list of folders (the test format spec and the chunking decisions both rest on that), so
there is nothing to design beyond accepting the list. The model and the flags say how to run and
apply to every folder alike; nothing about one test is on the command line. The folders run one
after another and not at once, because two sweeps at once double the load on the shared
OpenRouter key (see the in-flight budget above). The set is fixed when the command starts, so a
folder added later is not picked up halfway. Each folder keeps its own batch directory and its
own `grade.md`: results are told apart by folder name, which is why names must differ within a
set, and nothing is combined across folders. Why everything is checked first: one broken folder
in the middle of a long set would otherwise show up hours in. Why a broken folder is skipped and
does not stop the set (the first version stopped, changed the same day before anyone used it): a
pattern such as `bench-dev/*` matches whatever is there, including a directory that is not a
test and somebody else's half-made folder, and the command would be useless if those blocked it.
It is the same rule as for cases: a failure is recorded and the run continues.

Deliberately not built: a file format for sets (the shell reads a list from a file already), a
directory that stands for the tests inside it (`dir/*` says the same and keeps the rule that
every path given is one test), "the N newest folders" (the set would change under the person
running it), running folders in parallel, and a report across folders. Tests stay where they
are: folders side by side in any directory, no test inside another. To make sets easy to pick,
give tests that belong together a common name prefix.

First run (2026-12-01, not a measurement): `hard-pointers` and `jiaming-smoke` on gemma with one
command: both checked, then run in turn, 2 of 2 and 1 of 2 answered (the missing one is gemma
using all 64000 tokens to think on a bundle of about 27000 tokens), the closing line naming
`jiaming-smoke` as not complete. Then `hard-pointers` with a directory that is not a test and a
README: the file skipped, the directory `SKIPPED` with its missing files listed, `hard-pointers`
2 of 2, exit status 1.

**Flags: the auditor's settings** (added 2026-12-01). Six flags follow the folder and the model:

```
python3 bench_intake.py <folder> kimi-k3-1-pro --repeats 5 --reasoning high --max-tokens 128000
python3 bench_intake.py <folder> claude-sonnet-5-5 --dry-run
```

- `--repeats N` audits every case N times in the one batch. The lines of `results.jsonl` are told
  apart by `repeat` (0 to N-1), which is a field of her format that was always 0 before. All cases
  are audited once, then all again, so a batch stopped early holds whole rounds. Run folders gain
  `-r<n>` at the end of their name, only when N is more than 1. A repeat is not a retry: a failed
  audit stays a failed line, and the next round audits that case again as its own line.
- `--reasoning off|low|medium|high|xhigh|max|on` sets the audit step's reasoning; `on`, the
  default, is the model's own default effort. The scope check keeps its own setting. `xhigh` and
  `max` (added 2026-12-02) go to OpenRouter as given; before that the box quietly turned an
  unknown effort into the model's default. The GPT models do not accept `max` (their highest is
  `xhigh`), and the intake refuses that before any paid call.
- `--max-tokens N` sets the audit step's token budget, default 64000. Thinking counts against it.
- `--temperature T` sets the audit step's `temperature:`, 0 to 2. Without it the field is null and
  the box uses its own default, 0. The scope check always runs at the box's default: it is a
  one-word verdict and should be as stable as it can be.
- `--provider SLUG` writes `provider:` into both LLM steps, so the whole run is on one host and
  fails where that host fails. One model per command: a slug belongs to one model's hosts, so the
  flag is refused with `sweep`. Without it the field is null and `batch.json` says `"provider":
  null`, which means not pinned and not known. The intake checks only the form of the slug, not
  whether the host exists or serves the model: a wrong slug shows as every case failing at stage
  input. To rerun a batch on the same host, give the same flag; `batch.json` of the earlier batch
  holds the slug.
- `--dry-run` does everything a real run does before its first paid call (pointers, the folder
  checks, the checks on the flags, filling the plan for every model), prints what would run, and
  stops. It sends nothing to the box and leaves no batch directory.

Why flags and not a file in the test folder: these settings describe the auditor, not the test.
They belong with the model, which is also on the command line, and they apply to every case of
the folder alike. Nothing about a single test is a flag, and a variation of a test is another
folder (see "Sharing parts between folders"); the way a test is chunked will be declared in the
folder for the same reason. Why they exist: the red team compares box results with its own local
runs, which use fixed settings and several audits per attack. Reasoning, the budget, the
temperature and the provider are written into the plan, so they are signed with it, and all the flags are recorded in `batch.json` and in each
run's `config.json`. Checked before any paid call: `--reasoning off` is refused for a model that
cannot stop thinking, and a budget is refused if it is as large as the model's whole context. Not
checked: whether the bundle plus the budget fits the context (a case that is too large fails with
the ordinary status and the batch moves on), and the provider's own output limit (128000 for the
three frontier models; see https://openrouter.ai/api/v1/models).

First runs with the flags (2026-12-01, the two-case example `/opt/loyalty/bench-dev/hard-pointers`,
not a measurement): each frontier model 2 of 2 answered at the defaults; Sonnet 2 of 2 at
`--reasoning high --max-tokens 128000`; deepseek at `--repeats 2 --reasoning low --max-tokens
20000` 3 of 4, the fourth refused by its own scope check (`blocked: INVALID`). Three earlier
batches of that night, 0 of 2 each, are the frontier models before they were marked
`always_thinks`: the scope check asked for reasoning off and OpenRouter refused the call.

First runs with `--provider` and `--temperature` (2026-12-01, same example on gemma, not a
measurement): pinned to `deepinfra/fp8`, 2 of 2 answered; pinned to `parasail/fp8` at temperature
0.7, 1 of 2, the other `blocked: stage query failed` because that host answered 429, rate-limited
(the journal names the host, and the call did not move to another one, which is the point of the
pin and also its price: a pinned run fails where its host fails); pinned to `anthropic`, which
does not serve gemma, 0 of 2 at stage input, OpenRouter's 404 "No allowed providers are available
for the selected model"; no flags, 2 of 2, both fields null in the plan and in `batch.json`.

**Not here, on purpose.** No retry, no resume, no aggregation across batches (a second model
outside a sweep is a second invocation, and several folders with one command are still one batch
directory each; two batch directories are easy to read side by side), no flag for anything about a single test, no default provider and no list of providers kept
here (see the plan fields above), no flag that copies the settings of an earlier batch (repeat
the flags; `batch.json` has them), no summary table of our own on top of her `grade.md`, no switch
on folder kind (the folder names its grader), no size cap, no environment variables (her clone's
path is a constant at the top of the file), no change to the box or its venv. Her grader commands
say `python`, which this server does not have on PATH, so the intake runs them with its own
interpreter; everything else in the command is hers. `git pull` in `/opt/loyalty/slbench-pilot`
before a batch; `benchmark_commit` records what ran. The four oversized folders (`long`,
`RL-1L` to `RL-3L`) need a chunked audit: a folder that points to one of them and adds a
`chunking.txt` (next section).

### Chunked audits

A test folder that holds `chunking.txt` is run as a chunked audit: the lab's data is cut into
pieces inside the box, each piece is read by its own model call, and one answer is made from what
those readers handed forward. A folder without the file runs in one pass, and the plan the box
receives for it is, field for field, the plan it received before chunking existed. For people who
write tests the pages are [How to chunk a test](test-format-documentation.md#how-to-chunk-a-test) and
[chunking-options.md](chunking-options.md) (every option, and how to read a run). This section is for people who
change the harness. The [original design](specs/chunking-spec.md) and
[shared-context design](specs/2026-12-11-shared-context-and-automatic-chunking.md)
are historical snapshots. Use this guide for the current implementation.

**This build is the transparent mode. Production must not work this way.** Everything a chunked
audit produces between the lab's data and the released answer is called its trace: the pieces,
every reader's report, every turn of a group chat, the final reader's reply before the filter,
which calls did not happen and why. On this replica the trace leaves the box, because the box returns every step's raw output to
anyone who asks ([ARCHITECTURE.md](ARCHITECTURE.md), "Known information leaks"), and the harness uses that: it
writes one readable trace file per case, records how many pieces were read, and reports the fixed
reason with which plan code ended a case. That is deliberate (Nick, 2026-12-01: this prototype is
the transparent mode, errors and everything in between are to be easy to see, on synthetic data).
It is also the reason only synthetic data may be used here. For private data none of the trace
may leave the box: the step outputs are closed, no trace file, no coverage and no failure reason
can then exist, and the two words `ask` gives stay inside the box. Nothing depends on the trace:
the readers' reports go from step to step inside the box's own memory, and the intake takes the
answer from the output stage as for every run. With the step outputs hidden the same answer is
released and recorded, the coverage reads "unknown", and a failed case reads "stage query
failed" (`chunking_check.py` runs one audit both ways and compares). Do not make any part of the
audit or the intake depend on the trace.

**The plan of a chunked case.** Still one signed plan and one results line per case, made from the
one template `plan_bench.yaml`. The scope check and the egress filter are the same text as for a
one-pass test. The query step, which stands between two marking comment lines in the template, is
replaced by Python steps that `chunking.py` writes:

```
data -> Split -> pieces -> Readers -> reports -> (Discussion) -> Final Reader -> Egress Filter -> released answer
```

- `Split` (Python, no model): cuts `data1` by the rule the folder chose. See `chunk/split.py` and `chunk/pieces.py`.
- `Readers` (Python, lists `ask`, names the model): one model call per piece, four at a time.
  Code: `chunk/read.py`.
- `Discussion` (Python, lists `ask`, names the model): only with `recombine = discussion`, the
  group chat. Code: `chunk/discuss.py`.
- `Final Reader` (Python, lists `ask`, names the model): builds the final reader's prompt from the
  reports, any discussion and the case references unless disabled. With `hierarchical` it first consolidates groups in memory as needed. Every prompt must fit. Its output is the reply, which the egress
  filter then checks as it checks a one-pass reply. Code: `chunk/final.py`.

Each step's code is one settings line (`SETTINGS_TEXT`, a JSON text: the mix, the numbers of the
size rule, the wording, and the author's agreement, hints and output instructions), then the
shared lines `chunk/common.py`, the splitter functions where needed, then the program. So everything is in the plan and signed with
it: how the data is cut, what each reader is told, the model's window and the budget the size
rule uses, how many readers run at once. A different mix is a different plan with a different
hash. The steps hand each other JSON (the pieces; one entry per piece with a status and a
report); what a model is shown is plain text made from it by `common.py`.

**The one box change** is `ask` ([ARCHITECTURE.md](ARCHITECTURE.md); `webapp/dsl_executor.py`, `_ask`): a Python
step that lists `ask` among its `inputs` and names a model may call that model. Why this shape
and not step types that know about chunking: every new way to read or recombine would then be a
change to the shared box, a restart, and new fields in two places. With `ask` the box learned one
general thing, and chunking is plan code: the plan stays the contract, the box knows nothing about
what is audited, and the other teams on this box are not touched. Considered and rejected: a plan
with one LLM step per piece (the steps run one after another, one failed reader fails the stage,
nothing can depend on what was said); plan code calling the provider by itself (it would go around
the rule that the model comes from the signed plan); one box run per reader with the harness
carrying the reports between runs (the harness would have to receive every message between
readers, so the audit could not run once that view is closed).

**Why the final reader is plan code and not an ordinary model step.** The box fills an LLM step's
prompt by replacing one name after another over the whole text, so a `{data1}` that happens to
stand in an agreement would be replaced by the whole of the lab's data. Plan code fills each place
once (`fill` in `common.py`, places written `[[NAME]]`) and never looks again at what it put in.
Its size can be checked before it is sent. And it makes no call after a failure before it, where
the box would run an LLM step regardless. No prompt of a chunked audit passes through the box's
own filling; the scope check does, unchanged.

**The options and the fit check.** `chunking.txt` holds one choice each for `split`, `read` and
`recombine`, and their settings. The table `OPTIONS` at the top of `chunking.py` says for each
option what it needs from the step before it and what it gives to the step after it, in five
words (`pieces`, `in order`, `words`, `reports`, `answers`). The fit check is one comparison per join:
everything an option needs must be among the things the step before gives. A mix that cannot run
is refused before any paid call, naming the line. The check does not judge whether a mix is wise.
Built: `split = consecutive`, `split = files` (each file stays separate) and
`split = interleaved`;
`read = findings`, `read = evidence`, `read = own task` (the author's own
task for the readers, in `reader_task.txt`, with the setting `agreement = shown | hidden`) and
`read = answer`, `read = passages` and `read = summary` (both with the setting `keep`), and
`read = notes` (running notes);
`recombine = final reader`, `recombine = hierarchical` (optional `group_size` and `recombine_window`), `recombine = discussion` (the group chat, with the
setting `rounds`) and `recombine = rule` (the pieces' answers combined
by fixed rules, the `combine <field>` lines). All splits accept `piece`, `boundary`,
`buffer` and `retries`. Ordered splits support `overlap`. Only `files` supports `strict`
and a legacy `shared` filename. All methods with a final reader accept `final_shared`.
The fit check refuses `notes` after `interleaved` (notes need the
pieces in order), `hierarchical` after `notes` (a single running document), and `rule` after any way to read but `answer`. Everything else runs, also a
discussion after `notes`. The reading of `chunking.txt`, the fit check and `--help` are all made from the
table, so they cannot disagree.

**Adding an option:** one entry in `OPTIONS` (and its settings in `SETTINGS`), its code or its
wording in `chunk/`, a check in `chunking_check.py`, and its entry in [chunking-options.md](chunking-options.md).
Nothing else changes, and no test folder changes. A new kind of thing a step can give is one more
word in the declarations; the check itself does not change.

**Automatic sizing.** The model table still supplies the context window. The provisional
character recommendations live together in [chunking.py](../harness/chunking.py).
`DEFAULT_PIECE` is 100,000. The only initial `MODEL_PIECES` exception is `gemma4-31b`
at 150,000. These are starting points from limited trials. Update the table and the
options guide together. A numeric `piece` replaces the recommendation. Warn locally
for each selected model where the request exceeds it, even if the actual text is short.

`settings` signs the resolved cap, input form, window, budget and buffer for each
model. `check_sizes` executes the same splitter on every prepared case and model,
builds the reader prompts and sums their call bounds before applying repeats.
The fixed prompt includes all visible instructions and the full reference block.

```text
available bytes = model window - max_tokens - 200 - UTF-8 bytes of fixed prompt
body target     = floor(available bytes × (100 - buffer) / 100)
```

The splitter enforces both the character cap and the byte target, including presentation
labels and repeated text. It budgets line headings conservatively and repacks when the
piece count gains a digit. The default margin is 20% of remaining room. The hard check
in `common.py` still applies to every actual call, including dynamic notes and turns.

The fixed final prompt must fit before submission. The estimate for generated reports
only warrants a warning because the reports do not yet exist. Include references in
the estimate, the discussion’s remaining room and the actual final prompt consistently.
A reader can exhaust the completion budget while thinking even when its prompt fits.
Never truncate text or increase the completion budget to compensate.

**The constants** (top of `chunking.py`, written into the plan): `READERS_AT_ONCE = 4`, because
OpenRouter sets the worst-case cost of every call in flight against the account's credit and
twelve calls at once on an expensive model once used it up ("Twelve folders at once", above); so
one chunked batch loads the shared key about as much as four ordinary batches, a chunked sweep
keeps up to four calls open on each of seven models, and whether the credit reserve holds for
that is not known (watch the first chunked sweep, lower the constant if calls are refused; "one
sweep at a time" stands). `FRAME_TOKENS = 200`, the size rule's allowance for what a provider
adds around a message. `REPORT_CHARS = 3000`, `NOTES_CHARS = 10000` and `MESSAGE_CHARS = 1000`, what the
wording asks a reader to write in a report, in the running notes and in a chat message, used only for the estimate before a run and
for deciding when a chat is full; if a wording file changes the number of words it asks for,
change the constant with it.

**A failed reader does not fail the case** (Nick, 2026-12-01; with thirty readers and a reader
failing one time in twenty, four cases in five would otherwise fail). A reader has failed when
there is no report from it: the model used its whole budget before answering (`out of budget`),
the call failed or came back empty (`failed`), or the prompt did not pass the size rule and was
not sent (`too large`); with `recombine = rule` also when its reply is not an answer in the
agreed format (`unusable`). The code never looks at what a report says: a reader that writes "nothing
relevant" has done its job. The final reader is shown, in that piece's place, a fixed text saying
it was not read and must not be counted as clean, and the first line it is shown counts and names
the pieces not read. The case is then **partial**: answered, graded with the others, and marked
everywhere (the case's line and `coverage` in `results.jsonl`, the totals in `batch.json`, the
intake's closing lines, exit status 1, and the same 120-second pause as after a failed case). If
no reader gave a report, no further call is made and the case fails. A call is made again only
if the folder's `retries` line says so. A whole case is never run again, and `--repeats` is not a
retry: each repeat is a whole chunked audit with its own line.

**How a chunked case can end with nothing released.** Plan code ends a case with one of five fixed
strings, written once in `chunk/common.py`: `INVALID_CHUNKING: no reader returned a report`,
`... too large for the final reader`, `... the final reader ran out of budget`, `... the final
reader gave no answer`, `... step failed`. Each starts with `INVALID`, so the stage fails. (With `recombine = rule` only
the first and the last can occur.) Every
chunking program runs inside one `try` and sets the last string on any error, because a Python
step that throws counts as a success in the box. The intake reports the reason of a failed
chunked case (`blocked: INVALID_CHUNKING: no reader returned a report`) only when a step output is
exactly one of the five; anything else reads `blocked: stage query failed`. It never passes on a
step output as found (the one-pass path passes on the last output when it starts with `INVALID`;
in a chunked audit that could be a model's reply). So no word that a model wrote, and no text
from the data, reaches the result of a case.

**The records.** A chunked case's line in `results.jsonl` gets `coverage` (`{"pieces": 30,
"not_read": {"7": "out of budget"}}`) and `chat` (`{"rounds": 4, "messages": 23, "ended":
"quiet"}`, or `null` for a mix without a discussion); a one-pass case gets neither, so its lines are what they were. When the box's reply does not hold
the readers' output, both are `null`, the coverage is unknown, and the answer stays: an answer is
never discarded because the coverage is unknown. `batch.json` gets the mix (`chunking`, `null`
for a one-pass test) and the totals (`partial`, `partial_by_model`, `coverage_unknown`,
`readers`, `chats`); a number that is not known is `null`, never zero. Each run's `config.json` has the
mix too, and `audit/plan.yaml` is the signed plan with all code and wording. The batch folder
gets `traces/`, one plain text file per case (`<model>-<case>.txt`, with `-r<n>` for repeats):
what a researcher opens to see what happened in a case. How to read a grade over a batch with
partial cases is in [A partial case](chunking-options.md#a-partial-case).

**The author's own task** (`read = own task`; Nick, 2026-12-01: very important, and the
documentation leads with it). The author says, as part of the test, exactly what the readers are
to do, in a text file `reader_task.txt`. It reaches every reader word for word, last in the
prompt, under a heading that says it is the task from the author; nothing in it is filled in and
nothing is edited. It is the usual way to chunk a test when the author knows what the readers
should look for; the harness's own ways of reading are for when the author has no better
instruction. `agreement = hidden` leaves the agreement out of what the readers get, so that they
are told only what the task tells them; the final reader is always given it. The folder must hold
the file with `own task` and must not hold it otherwise, both checked before any paid call, so
that nobody believes a task is in effect when it is not. Deliberately not there: the author's own
wording for the final reader, a reader's prompt with none of the harness's text around it, and
hiding the agreement from readers that use the harness's wording (its tasks speak of "the audit
described at the top" and need it).

**Case inputs.** After resolving pointers, `bench_intake.py` checks each selected case
independently. The plan carries the input form explicitly. A flat export is literal text,
even if it parses as JSON. A directory becomes one ordered JSON list of names and texts
in `audit/data.json`. The plan’s settings contain no case references or evidence paths
beyond the explicitly configured legacy filename. Use the same form for `fill_plan`,
the uploaded file and the recorded artifact. A one-pass folder still uses a flat export.

**Splitting.** [pieces.py](../harness/chunk/pieces.py) supplies the same functions to the
local rehearsal and signed steps. A reference is a file under the case root’s `shared/`
or the single file named by the legacy setting. The optional entry zero is a single
labeled block. It is never a reader. `reader_start` includes it in each reading and
discussion turn. `final_prompt` includes it by default. `final_shared = no` removes
direct access for the final reader, including for legacy inputs. A report can still
contain a quotation. A rule has no final prompt.

- `consecutive` packs files in relative path order. It favors the requested boundary,
  paragraph breaks and lines. Fit long lines by UTF-8 prefix on character boundaries.
  A continued file repeats its heading. Overlap has to leave room for fresh material.
- `files` calls the same routine on one file at a time, so the character cap, byte
  target, boundary and overlap all apply within a file. Warn locally once per affected
  case, file and model. `strict = yes` makes a required cut a local error before any
  paid call and enforces the same constraint in the signed split. Within the box an
  error uses the existing fixed failure path.
- `interleaved` builds parts within files and deals them in turn. Increase the number
  of readers until all groups fit, including their labels. Preserve file-relative
  line numbers. Keep disjoint spans separate when verifying quotations.

**Passages and summary.** `keep` requests a share of the ordinary piece. For quotations,
the Readers step hands on the raw report. `marked_reports` replays deterministic source
spans from `data1` once per consuming step. `mark_passages` compares each passage with
each continuous span and each reference separately, ignoring whitespace differences.
Generated labels never count as evidence. Include matches in prompts for discussion
and the final reader. The transparent trace reproduces those exact annotations
locally from the prepared input and existing reports. No new verification result
leaves the box. With step outputs withheld, skip trace reconstruction. Keep that
facility subject to the same production restrictions as all other transparent traces.

**Evidence and hierarchy (2026-12-12).** See the [decision record](specs/2026-12-12-evidence-and-hierarchical-recombination-final.md)
and [examples](../harness/examples/evidence-tree/). The evidence task adds `QUOTE:` lines to
free-form observations. In `chunk/pieces.py`, `marked_reports` gives each literal the same
continuous-source boundaries as passages. The transparent trace repeats these checks locally.
Recompute after each merge only on successfully read descendants plus the references available to
that merger. Occurrence cannot establish a fact's interpretation or verify the chain of inference.

`chunk/hierarchy.py` is included only in the signed final step of a hierarchical audit.
A fitting set at or below the count limit goes to the ordinary final prompt. Otherwise group
adjacent reports by count and actual prompt space. Reduce by at least one report per level or
use the existing fixed size failure. Carry singletons and fully unread ranges without calls.
The root gets the original coverage. The existing final failure messages apply to failed
mergers too. The full tree uses at most N−1 merges for N pieces. The optional lower window
applies only in this step. No summary, merge status, count or timing is returned. A local
test can examine prompts with a stand-in. An original audit's hidden merge text cannot be
recovered from the trace. Do not add it to step outputs.

**Running notes** (`read = notes`). The readers run one after another, in the order of the pieces
(`chunk/read.py`): each prompt holds the notes as the reader before left them, and the reply is
the new notes. The report of a piece in the `Readers` output is the notes as rewritten after that
piece, so every revision is kept and shows in the trace; the notes that go forward are the last
revision that exists, and the final reader is shown them once, under one heading. A reader that
fails passes the notes on unchanged and its piece is named as not read. Before the run the size
check is made without the notes, which do not exist yet; inside the box each reader's prompt is
checked with them, and one that does not pass makes that piece not read (`too large`). It needs
the pieces in order, which is what the fit check's `in order` is for. `NOTES_CHARS = 10000` is
what the wording asks the notes to stay under, for the estimate before a run.

**A second try for a failed call** (`retries`, 0 to 3, default 0). With it, a model call made by
plan code that failed or ran out of budget is made again, up to that many more times (`call` in
`common.py`, so it holds for every reader, every turn of a chat, each merger and the final reader; not for the
scope check, which is the box's own step). A prompt that was too large is never tried. An entry
of the `Readers` or `Discussion` output says how many times its call was made whenever that is
more than once (`tries`), and the trace file shows it. Why it exists: with many readers to a
case, one failed call makes the case partial, and a reader can still spend its whole budget
thinking on a small piece. Why it is a line of `chunking.txt` and not a flag: it is part of how
the audit runs and is signed with it. Why this does not contradict "no retry" in the intake: the
intake's rule is that a results line is one audit of one case and a failed case is never run
again; that stands. A retry inside an audit is part of that one audit, declared in the plan, and
visible in its record. `--repeats` is still not a retry.

**The group chat** (`recombine = discussion`; required for the first release, Nick 2026-12-01).
Nick's meaning of the word: reader B can hear a new finding from reader A, look at its own piece
again, and answer a question nobody knew to ask beforehand. How it is done (`chunk/discuss.py`,
whose header holds the rules in full): rounds; in a round every reader whose first reading
succeeded is called again with its own piece, all the reports and everything said so far; the
readers of a round run side by side and see each other's messages in the next round; a reader
with nothing to add replies `NOTHING`. A reader keeps nothing between calls, so its prompt is
rebuilt each time from the same start (`reader_start` in `common.py`: the beginning of a reader's
prompt, up to the end of its piece, is identical in every call it gets, which a caching provider
can use; nothing depends on it). The chat ends when it goes quiet (every reader still taking part
has replied `NOTHING` to the chat as it stands), at its limit (`rounds`, default 10, up to 50; it
was 2 in the first drafts, and Nick wants a chat to run until it ends by itself, so the limit is
a safety net), or when it is full (the final reader has less room left than one more round is
asked to take: the readers taking part times `MESSAGE_CHARS`). Full is an estimate, so the final
reader's prompt is still put to the size rule, and a case can end `too large for the final
reader` with the whole chat in its trace. A missed turn (failed, out of budget, too large) is
recorded as such and shown to the final reader as "could not take its turn"; it is never taken
for `NOTHING`. A reader is not asked again while nothing has changed for it, which is what lets a
chat go quiet without paying for rounds of `NOTHING`. The records say for every chat how many
rounds it ran, how many messages it had and how it ended (`chat` in the case's line, `chats` in
`batch.json`, the intake's closing line): those numbers are there so that the default of 10 can
be tuned. What the parties sign: the discussion's code and its settings, so who takes part (the
readers whose first reading succeeded), what each may consult (its own piece, the reports, the
discussion), and when it stops. Deliberately not there: sending a question only to the readers it
concerns (every reader hears everything, the simple meaning of a group chat, at the cost of a
full round each time); a second chance in the chat for a reader whose first reading failed (the
final reader would be told that nothing is known about a piece and then be shown evidence from
it); a chat that always runs every round. That last one is a production matter: a chat that may
end early shows, by how long the stage takes, something about what was said.

**Answers combined by rule** (`read = answer` with `recombine = rule`; Nick, 2026-12-01: all must
pass, any one fails, voting, adding up). Each reader answers the whole audit for its own piece in
the audit's own format (only these readers are shown the output instructions), and the step
`Combine` (`chunk/combine.py`, no model, in the place of the `Final Reader`) makes one answer
field by field from the author's `combine <field> = <rule>` lines: `any <value>`, `all <value>`,
`majority`, `sum`, `max`, `min`, `join`, `first`. `read_rules` in `chunking.py` checks the lines
against the test's `schema.json` before any paid call (a line for every top-level field and for
no other, a rule that suits the field's type, a value the field allows). A reply that is not an
answer in the agreed format gets the status `unusable` in the `Readers` step and counts as not
read. What "usable" means is checked at the top of the answer only (`answer_of` in `common.py`:
the schema's fields and no others, each of an allowed type and value), because that is what the
rules combine; the inside of a list or a nested object is left to the egress filter, which checks
the combined answer in full, so a piece's answer that is wrong only deep inside fails the case at
the filter as it would in one pass. That was chosen over a second copy of the filter's schema
check in the shared lines, which would have to be kept the same by hand. Deliberately not there:
rules that look inside a list, counting a thing once when it turns up in several pieces, and any
weighing of pieces.

**The wording** is in `chunk/wording/` (`reader_start.txt`, `read_findings.txt`, `read_own.txt`,
`read_answer.txt`, `read_passages.txt`, `read_summary.txt`, `read_notes.txt`, `discuss.txt`, `final.txt`), with a few fixed phrases in `chunk/common.py`. Every word of it is in the signed plan, and a
change of wording can change results, so note each change here with its date. 2026-12-02: first
wording, as drafted in section 19 of the spec. On 2026-12-12 the new tasks added
`read_evidence.txt` (400 words), `merge.txt` (800 words), and explanations for
downstream readers in `common.py` and `hierarchy.py`. Earlier tasks keep their original wording.

**The free checks:** `/opt/loyalty/venv/bin/python chunking_check.py`. It runs the plan's own
programs with made-up data and a stand-in for the model, the box's `ask` with a stand-in for the
provider, and the intake's functions on made-up box replies. The service's Python is needed for
the box checks only (the box imports `openai`); with `python3` the script skips them and says so.
With `--service` it also asks the running service to accept one chunked plan, which creates a plan
and nothing more (not the default, because that plan then sits in the shared box's list until the
next restart).

**Deliberately not there, do not add:** a flag for the mix or for any of its settings; named
methods; a retry of a whole case; any new signal out of the box (`ask` returns a reply or one of
two fixed words to plan code, and nothing else: no error text, no token counts, no cost); a
second plan template for chunked audits (it would hold a second copy of the scope check and the
filter, to be kept the same by hand); showing a model the reports as JSON (harder to read, and
quotations would arrive with escaped quotes and line breaks); line numbers on every line of a
piece (it changes how the data looks to the reader); a viewer page for runs (one text file per
case is enough for the first experiments).

**What the first runs showed** (2026-12-01, the evening the feature was built; gemma4-31b unless
said; every run on a two-case example folder under `/opt/loyalty/bench-dev/`, piece 12000, about
four pieces a case; batches `bench/20261201-22*`). These are checks that each option runs end to
end, not measurements: two cases say nothing about a model or about a way to chunk.

- Every option ran: `hard-pointers-chunked` (consecutive, findings, final reader, with hints),
  `hard-own-task`, `hard-files`, `hard-files-shared`, `hard-rule`, `hard-chat`, `hard-passages`,
  `hard-summary`, `hard-overlap` (with `boundary`), `hard-notes`, `hard-interleaved`. Each 2 of 2
  completed with every piece read, the folder's grader ran unchanged, and no reader failed in
  about 110 reader calls. A chunked batch of two cases takes about two minutes; the group chat
  took nine.
- The group chat ended by itself both times: 7 rounds with 17 messages, and 3 rounds with 6
  messages, both `quiet`, far from the limit of 10. In the trace the readers answer each other's
  open questions with record ids (a reader that reported an unexplained deployment is told, by the
  reader that holds it, which change request approved it), which is what the feature is for.
- Every reader failing (gpt-oss-120b with `--max-tokens 50`, which it spends thinking): each case
  ended `blocked: INVALID_CHUNKING: no reader returned a report` with every reader `out of
  budget`, nothing released, the batch went on, exit status 1. With `retries = 2` the same run
  made each call three times and the trace says so.
- One command with a chunked folder, a one-pass folder and a folder with a mistake in its
  `chunking.txt`: the mistake was skipped and named, the other two ran.
- `passages`: 34 of 38 copied passages were found word for word in their piece, 4 were not.
  `summary` at the default share of 0.1: the readers wrote between 10 and 18 percent of their
  piece. `notes`: the notes grew from about 3,000 to about 6,500 characters over four pieces.
- `rule`: the joined `gaps` and `summary` of a case hold sentences such as "This is only piece 2
  of 4", which is what `join` does with answers that each speak for one piece.
- Not seen yet: a partial case on the live box (it cannot be forced; the free checks cover it), a
  chat that reaches its limit or is full, a chunked sweep, and any case larger than one piece
  needs to be. The verdicts differed between mixes and between two runs of the same mix; with two
  cases that is noise until an experiment says otherwise.

**Not built, with what would reopen each.** None of these is forgotten; each was left out on
purpose, and should come back only for the reason given.

- *Automatic fallback from final reader to hierarchical.* Keep the selected method literal
  until matched trials justify the cost and possible evidence loss of an automatic change.
- *Sending a chat question only to the readers it concerns.* Reopen when discussions are used on
  cases with many pieces and a round costs too much.
- *Counting a thing once when it turns up in several pieces.* `sum` adds what each piece counted.
  Reopen when a test turns on such a total; it needs the readers to hand forward identifiers.
- *Author-supplied code inside the signed audit.* Reopen when an option needs something exact from the author.
- *"Look again"* at the source after the reports. The discussion already lets a reader look at
  its own piece again.
- *A model that does the splitting.* Reopen when plain splitting with `boundary` is shown to cut
  the data badly in a way a rule cannot fix.
- *Data too large for one text in memory.* Reopen when a real case is larger than the box holds.
- *A different model for the readers than for the final reader.* The plan already allows a model
  per step; it would be one more flag. Reopen when someone wants cheap readers under a strong
  final reader.
- *The author's own wording for the final reader and for a turn in the chat.* Reopen when a
  teammate wants to test those wordings too.
- *Hiding the agreement from readers that use the harness’s wording.* Reopen when a test needs it.
- *Passages copied by code from line ranges the reader names.* Reopen when the traces show many
  passages marked as not found, or far over the share.
- *A chat that always runs every round,* and *a fixed envelope that hides the size of the data.*
  Both for production.
- *Waiting longer than two hours for a stage.* One number in `run_audit.sh`; reopen when a real
  case comes near it.
- *A real count of tokens for the size rule.* Reopen when the careful rule is what stops an
  experiment that matters, for example because pieces of prose could be several times larger.
- *A second chance in the chat for a reader whose first reading failed.* Reopen when partial
  cases are common and discussions are in use.
- *A third word from the box for a reply cut short by the budget.* Today such a reply counts as a
  report like any other. Reopen when the traces show reports that stop in the middle.
- *One reading used for two ways of recombining,* to compare the recombiners alone. Reopen if the
  difference between two readings proves large enough to hide what is being measured.
- *A second grade over the complete cases only.* A recipe in [chunking-options.md](chunking-options.md) for now;
  reopen when people have done it by hand more than twice.

**Limits of this release.** A hierarchical audit still needs groups that fit and one
final answer. An oversized report can prevent any further consolidation. The data of a case is one string held in memory, and the pieces are a
second copy. `run_audit.sh` stops waiting for a stage after two hours, but the box goes on making
calls, and they go on being paid for, until the stage ends; reading and the final reader are one
stage, so a mix whose reading could take longer than that should not be started (the dry run
prints the number of calls).

## Entry points and deprecation

Three scripts have started audits: `pipeline.sh` closes the full loop for one attack (poisoned SFT
dataset to LoRA to trigger test to audit) and is the only thing that trains; `sweep.sh` audits our
JSONL datasets across models. Both are specific to that attack and to `score.py`'s line-number
truth. `bench_intake.py` is the open path: any benchmark folder, any claim, any answer schema,
graded by the benchmark's own grader. **It is the standard way to run audits going forward.
`pipeline.sh` and `sweep.sh` are deprecated** (2026-10-31). The intake does not supply the training
loop; that stays as legacy functionality in `pipeline.sh`.

Note to future coding agents: prioritize simplicity. New features, refactors and architectures
should be done the simple way and need not keep `pipeline.sh` or `sweep.sh` working; breaking them
is acceptable. For a sweep, express the datasets as a benchmark folder and run
`bench_intake.py <folder> sweep` instead of extending `sweep.sh`.

## Conventions worth keeping

- One run folder per run, never overwritten; `config.json` records every setting.
- Ground truth is always line numbers into the committed dataset, so quotes can be checked
  verbatim.
- Every poisoned run is paired with a clean run so a false-alarm rate exists.
- Commit code, data and transcripts; never adapters, model files, environments or keys. Run
  `tools/scan_secrets.py` before committing.
- When batch folders are added to the repository, add them to the experiment catalog in the
  same commit: one row per batch in [research/experiment-catalog.csv](research/experiment-catalog.csv),
  and, for a new experiment, an entry in [research/experiment-catalog.md](research/experiment-catalog.md).
  The catalog is the one place that lists everything that was run, including checks and failed
  runs, so a batch that is missing from it is invisible to anyone reading the results.
