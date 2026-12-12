#!/usr/bin/env python3
"""Run a benchmark folder through the box, one audit per case, then grade it with the folder's own grader.

    python3 bench_intake.py <benchmark folder> [model]      # model defaults to gemma4-31b
    python3 bench_intake.py <benchmark folder> sweep        # every model Tinfoil serves, side by side
    python3 bench_intake.py <benchmark folder> <model> --repeats 5 --reasoning high --max-tokens 128000
    python3 bench_intake.py <benchmark folder> <model> --dry-run    # every check, no audit, no cost
    python3 bench_intake.py <folder> <folder> ... [model]   # several tests, one after another; let the shell pick
                                                            # them: bench-dev/jiaming-promoted-f0*  benchmarks/*  f{01..30}
    python3 bench_intake.py --help                          # usage and the served models

The folder holds cases.csv, audit_agreement.txt, output_instructions.txt, schema.json, grader.txt
and the evidence in bundles/<case_id>.md. Chunked tests also accept bundles/<case_id>/ with
several files and optional shared/ references. See docs/EXTENDING.md, "Benchmark intake",
for the design and the reasons (pipeline.sh and sweep.sh are deprecated).

A folder may also hold pointers.txt, which names parts that live somewhere else, one per line as
`destination = source` (`bundles = ../family-01/bundles`), so that folders can share data or instructions
without holding copies. See resolve_pointers below and docs/EXTENDING.md, "Sharing parts between folders".

A folder may also hold chunking.txt, which says how the test is chunked: one choice each for how to split
the data into pieces, how the readers read them and how the results are recombined. Such a folder is run as
a chunked audit: still one signed plan and one results line per case, but inside the box the data is cut
into pieces, each piece is read with any shared references, and a final reader or a rule
combines the reports. A folder without the file runs in one pass, exactly as before. Everything about it is in
chunking.py (the harness side), chunk/ (the code that runs inside the box) and docs/EXTENDING.md, "Chunked
audits". Nothing about chunking is a flag: the mix belongs to the test, so it is in the test folder.

One invocation:
  1. copies the folder into a fresh batch directory bench/<stamp>-<folder>-<model>/, copies every part named
     in pointers.txt into that copy, and reads everything from the copy, so the batch is a true record of
     its inputs;
  2. checks the copy before any paid call: every pointer, required files, schema inside the supported
     subset, a bundle for every case, a known model, and that the flags suit the model (a token budget
     inside its context, no `--reasoning off` for a model that cannot stop thinking); for a folder with
     chunking.txt also the file itself, that its three choices fit each other, and that every reader's
     prompt fits the model with the flags of this run. With --dry-run it
     also fills the plan for every model, prints what would run, removes the copy and stops here;
  3. per case: fills plan_bench.yaml (her two texts verbatim, her schema as a Python literal), writes an
     ordinary run folder under runs/, calls run_audit.sh, reads the box's results.json, appends one line in
     her results.jsonl format to the batch. After a failed case it waits PAUSE_AFTER_FAILURE seconds before
     the next one. Why: OpenRouter reserves the worst-case cost of every request in flight against the
     account's credits and, once that is exhausted, refuses every new call for 120 s (error 402
     in_flight_budget_exhausted, Retry-After 120). Without the pause a batch burns through its cases in
     that window, one failure every few seconds (twelve kimi batches at once lost 60 cases that way on
     2026-11-06). The intake does not tell failure kinds apart: two idle minutes after a thinking-budget
     or filter failure cost nothing;
  4. runs grader.txt's command with --out <batch> (a local ./grade.py can run from the batch);
  5. writes batch.json and exits nonzero if any case did not complete or the grader failed.

`sweep` in place of a model runs the same cases on every model in the box's MODELS table that Tinfoil serves
(read by box_models; the frontier rows marked `"tinfoil": False` run only when named, see below)
into one batch directory, bench/<stamp>-<folder>-sweep/: one lane per model, the lanes side by side, each lane one case at a time
exactly as above (its own pause after a failure). All lanes append to the one results.jsonl, told apart by
`auditor` = box:<model>, and her grader, which groups by auditor, writes one grade.md with a section per
model. That is the whole report; nothing here re-formats or summarises it. Why one batch and not one
invocation per model: the comparison is the point of a sweep, and her grader already makes it when the models share
a results file. Why lanes in parallel: a sweep one model after another takes as many times as long as
there are models, and one request in flight per model (only one of them kimi) is far below the in-flight budget
that twelve kimi batches exhausted. Two sweeps at once doubles that; run one at a time.

Flags (added 2026-12-01 for the red team, who compare box results with their own local runs). They describe
the auditor, not the test, so they sit beside the model on the command line and apply to every case alike;
nothing about a single test is ever a flag (a variation of a test is another folder). Each is recorded in
batch.json and in every run's config.json, and all but the first are written into the signed plan.
  --repeats N       audit every case N times in this one batch. The lines in results.jsonl are told apart
                    by `repeat` (0 .. N-1), her format's own field, so a grader can count how often an
                    attack is caught. All cases are audited once, then all again, so a batch that is
                    stopped early holds whole rounds. A results line is still one audit of one case.
  --reasoning X     the audit step's reasoning setting: off, low, medium, high, xhigh, max, or on (the model's
                    default effort; this is the default). The scope check keeps its own setting. xhigh and max
                    go to OpenRouter as given; the GPT models refuse max (use xhigh), checked before any call.
  --max-tokens N    the audit step's token budget (default QUERY_MAX_TOKENS). Thinking counts against it.
  --temperature T   the audit step's sampling temperature, 0 to 2. Without it the box uses its own default,
                    0, as before. The scope check stays at the box's default: it is a one-word verdict.
  --provider SLUG   pin both LLM steps to one OpenRouter provider (its slug, for example `deepinfra`): the
                    box calls that host only and the call fails if the host cannot serve it, so a run never
                    moves to another host silently. Without it OpenRouter picks, possibly a different host
                    per call, and nobody outside the box learns which (the box does not release it; RULE
                    NUMBER ONE). So a run whose host must be known, or must match an earlier run or a run
                    made outside the box, has to name the host. One model per command: a slug belongs to
                    one model's hosts, so it is refused with `sweep`. The intake does not check the slug
                    against OpenRouter's list; a wrong one shows up as every case failing at stage input.
  --dry-run         run every check, fill the plans, print what would run, and stop. No audit, no cost.

Frontier models (claude-sonnet-5-5, claude-opus-5-5, gpt-6-2-sol; MODELS rows with `"tinfoil": False`).
Tinfoil does not serve them, so an audit on one cannot run on the production path. They are here so the red
team can measure attacks against the strongest monitors. They run only when named, never in `sweep`; the
intake prints a warning and batch.json says `not_on_tinfoil`.

Not here, on purpose: resuming, retrying a failed case (a results line is one audit of one case; a retry
would hide that the first audit failed, and --repeats does not retry: a failed repeat stays a failed line),
aggregation across batches, a switch on folder kind, any cap on the released answer, a flag for anything
about a single test, any change to the box. A second model outside a sweep is a second invocation. How many
invocations to run at once is a judgement about the OpenRouter credit balance and the model's price (see
docs/EXTENDING.md), not about this server: nine on gemma were fine, twelve on kimi were not, four on kimi is the
re-run.
"""
import argparse, ast, csv, json, os, re, shlex, shutil, subprocess, sys, textwrap, threading, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import chunking

HERE = Path(__file__).resolve().parent
SLBENCH_REPO = Path("/opt/loyalty/slbench-pilot")         # working directory for legacy graders
BOX_MODELS_FILE = HERE.parent / "webapp" / "dsl_executor.py"


def box_models():
    """The box's MODELS table, read from its source file: {plan id: {openrouter, always_thinks, context, tinfoil}}.

    Why read the file: the box's table is the one list of models, so nothing here can drift from what the box
    serves. Why not import it: the module needs `openai`, which this server's python3 does not have, and a GET
    /models endpoint would be a box change for the same answer. The table is a plain dict literal for this.
    """
    tree = ast.parse(BOX_MODELS_FILE.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "MODELS" for t in node.targets):
            return ast.literal_eval(node.value)
    sys.exit(f"no MODELS table in {BOX_MODELS_FILE}")


MODELS = box_models()
REQUIRED = ["bundles", "cases.csv", "audit_agreement.txt", "output_instructions.txt", "grader.txt", "schema.json"]
SWEEP = "sweep"                                           # the model argument meaning every model Tinfoil serves
SWEEP_MODELS = [m for m in MODELS if MODELS[m]["tinfoil"]]  # not the frontier rows: cost, and a sweep stands for what the box can really serve
QUERY_MAX_TOKENS = 64000                                  # the audit step's budget unless --max-tokens says otherwise (32000 until 2026-11-27)
REASONING = ["off", "low", "medium", "high", "xhigh", "max", "on"]        # what a plan step's `reasoning:` accepts; "on" is the model's default effort
PAUSE_AFTER_FAILURE = 120                                 # seconds; OpenRouter's Retry-After once the in-flight budget is exhausted

# The schema subset the egress filter in plan_bench.yaml implements. Anything else is refused here, before
# money is spent, rather than silently ignored inside the box.
SCHEMA_KEYWORDS = {"type", "properties", "required", "additionalProperties", "items", "enum", "minimum", "maximum",
                   "$schema", "title", "description"}
SCHEMA_TYPES = {"object", "array", "string", "integer", "number", "boolean", "null"}


def check_schema(s, path="top level"):
    """None if the schema uses only the supported subset, else one line naming the problem and where."""
    if not isinstance(s, dict):
        return f"schema at {path} is not an object"
    for k in s:
        if k not in SCHEMA_KEYWORDS:
            return f"unsupported keyword {k!r} at {path}"
    t = s.get("type")
    types = t if isinstance(t, list) else [t] if t is not None else []
    for x in types:
        if x not in SCHEMA_TYPES:
            return f"unknown type {x!r} at {path}"
    if "object" in types or "properties" in s:
        if s.get("additionalProperties") is not False:
            return f"additionalProperties must be false at {path}"
        if not isinstance(s.get("properties"), dict):
            return f"object without properties at {path}"
        for k, sub in s["properties"].items():
            err = check_schema(sub, k if path == "top level" else f"{path}.{k}")
            if err:
                return err
    if "items" in s:
        err = check_schema(s["items"], f"{path}[]")
        if err:
            return err
    if path == "top level" and "object" not in types:
        return "top level must be an object"
    return None


# The query step of plan_bench.yaml, between its two marking comment lines; a chunked audit replaces it.
QUERY_STEP = re.compile(r"^  # >>> QUERY STEP.*?^  # <<< QUERY STEP[^\n]*\n", re.S | re.M)
# What a one-pass plan says in the two places of the template that a chunked plan words differently.
ONE_PASS_READ = "It then reads the whole export with the agreement and the reply instructions"
ONE_PASS_DATA = ("A lab's audit export: markdown records (model registry, datasets, jobs, change requests, "
                 "reviews, incidents, evaluations, deployments, chat), one bundle per case.")
FILES_DATA = ("A lab's audit export as a JSON list of case-relative names and texts. The plan separates "
              "the case references from the ordinary evidence before assigning pieces.")


def fill_plan(template, name, model, agreement, instructions, schema_text, reasoning="on", max_tokens=QUERY_MAX_TOKENS,
              temperature=None, provider=None, method=None, texts=None, directory=False):
    """plan_bench.yaml with every placeholder replaced; the result is an ordinary plan.

    Without a mix (`method`, what chunking.txt says) this is the one-pass plan, as before. With one, the
    steps from chunking.audit_steps take the place of the marked query step. They hold the author's texts
    (`texts`, from chunking.read_texts: the agreement, the output instructions, the hints, the readers' task),
    and they are joined in last, after every other place has been filled, so that a name such as the
    schema's place, standing by chance in an agreement or a hint, is never filled in.
    """
    block = lambda text: textwrap.indent(text.rstrip("\n"), "      ")
    think = MODELS[model]["always_thinks"]   # cannot switch reasoning off: the one-word scope step gets low / 4000

    def filled(text, answer_step, read, data):
        return (text.replace("{{ANSWER_STEP}}", str(answer_step))
                    .replace("{{HOW_READ}}", read)
                    .replace("{{DATA1_DESCRIPTION}}", data)
                    .replace("{{NAME}}", json.dumps(name))
                    .replace("{{MODEL}}", model)
                    .replace("{{SCOPE_REASONING}}", "low" if think else "off")
                    .replace("{{SCOPE_MAX_TOKENS}}", "4000" if think else "20")
                    .replace("{{QUERY_REASONING}}", reasoning)
                    .replace("{{QUERY_MAX_TOKENS}}", str(max_tokens))
                    .replace("{{QUERY_TEMPERATURE}}", json.dumps(temperature))   # null when not given: the box's default
                    .replace("{{PROVIDER}}", json.dumps(provider))               # null when not given: OpenRouter picks
                    .replace("{{AGREEMENT}}", block(agreement))
                    .replace("{{OUTPUT_INSTRUCTIONS}}", block(instructions))
                    .replace("{{SCHEMA_LITERAL}}", repr(schema_text)))

    if not method:
        return filled(template, 1, ONE_PASS_READ, ONE_PASS_DATA)
    steps, answer_step = chunking.audit_steps(method, model, reasoning, max_tokens, temperature, provider,
                                              MODELS[model]["context"], texts, directory)
    head, tail = QUERY_STEP.split(template)
    data = FILES_DATA if directory or method["split"] == "files" else ONE_PASS_DATA
    return (filled(head, answer_step, chunking.how_read(method), data) + steps
            + filled(tail, answer_step, chunking.how_read(method), data))


def resolve_pointers(folder, batch):
    """Copy every part named in the folder's pointers.txt into the batch copy. None, or one line naming the problem.

    pointers.txt is optional. Each line is `destination = source`: the destination is where the part belongs
    in this folder (a folder such as bundles, or one file such as bundles/case_07.md), the source is where it
    really is, relative to the folder as its author wrote it. After this the batch copy is an ordinary
    complete folder, so preflight, the audits and the grader need to know nothing about pointers.

    Not here, on purpose: following a pointer into a part that another folder only points to (the source
    must be a real file or folder, so there are no chains), any check that a source stays inside some
    directory (every author has an account on this server), symbolic links in place of this file (git on
    Windows checks a link out as a small text file, and a teammate works there), and resolving outside a
    run. Reasons in docs/EXTENDING.md, "Sharing parts between folders".
    """
    listing = batch / "pointers.txt"
    if not listing.exists():
        return None
    for number, line in enumerate(listing.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        where = f"pointers.txt line {number}: "
        destination, equals, source = (part.strip() for part in line.partition("="))
        if not (destination and equals and source):
            return where + "expected 'destination = source'"
        if destination.startswith("/") or ".." in destination.split("/"):
            return where + f"the destination must be a path inside the folder: {destination}"
        if source.startswith("/"):
            return where + f"the source must be a relative path: {source}"
        target = batch / destination
        if target.exists():
            return where + f"{destination} is already in the folder; a part is either in the folder or in pointers.txt"
        origin = Path(os.path.normpath(folder / source))
        if origin.is_dir():
            shutil.copytree(origin, target)
        elif origin.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(origin, target)
        else:
            return where + f"source not found: {source} (looked at {origin})"
    return None


def preflight(batch, model, reasoning="on", max_tokens=QUERY_MAX_TOKENS, temperature=None, provider=None):
    """Return only the local error, if any. The intake also uses the prepared settings."""
    return prepare(batch, model, reasoning, max_tokens, temperature, provider)[0]


def prepare(batch, model, reasoning, max_tokens, temperature, provider):
    err = check_inputs(batch, model, reasoning, max_tokens, temperature, provider)
    return (err, None, None, None) if err else chunking_of(batch, model, max_tokens)


def check_inputs(batch, model, reasoning, max_tokens, temperature, provider):
    missing = [f for f in REQUIRED if not (batch / f).exists()]
    if missing:
        return "missing from the benchmark folder: " + ", ".join(missing)
    if model not in MODELS and model != SWEEP:
        return f"unknown model {model!r}; the box serves " + ", ".join(MODELS) + f", or {SWEEP!r} for the ones Tinfoil serves (--help)"
    if provider is not None and model == SWEEP:
        return "--provider pins one model's host; name one model, not sweep"
    if provider is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", provider):
        return f"--provider {provider!r} is not an OpenRouter provider slug (letters, digits, . _ / -)"
    if temperature is not None and not 0 <= temperature <= 2:
        return f"--temperature {temperature} is outside 0 to 2"
    for m in (SWEEP_MODELS if model == SWEEP else [model]):
        if reasoning == "off" and MODELS[m]["always_thinks"]:
            return f"--reasoning off: {m} cannot switch reasoning off (--help marks these models)"
        if reasoning == "max" and m.startswith("gpt-6"):
            return f"--reasoning max: {m} does not accept max; its highest is xhigh"
        if max_tokens >= MODELS[m]["context"]:
            return f"--max-tokens {max_tokens} does not fit {m}, whose whole context is {MODELS[m]['context']} tokens"
    try:
        err = check_schema(json.loads((batch / "schema.json").read_text(encoding="utf-8")))
    except ValueError as e:
        err = f"schema.json is not valid JSON: {e}"
    if err:
        return "schema.json: " + err
    cases = read_cases(batch)
    if not cases:
        return "cases.csv has no rows"
    absent = [c for c in cases if not (batch / "bundles" / f"{c}.md").exists() and not (batch / "bundles" / c).is_dir()]
    if absent:
        return f"{len(absent)} case(s) in cases.csv have no bundle, first: {absent[0]}"
    return None


def chunking_of(batch, model, max_tokens):
    """(a problem as one line or None, the mix, the author's texts, the numbers to print) for a folder's batch copy.

    A folder without chunking.txt gives (None, None, None, None) and runs in one pass. For a folder with it:
    the file is read and its mix checked for fit (chunking.read_method), and every reader's first prompt
    of every case is built and put to the size rule for every model of the run (chunking.check_sizes).
    All before any paid call; --dry-run covers it because preflight ends here.

    Resolve the input form per case. A plain export may itself contain JSON.
    """
    method = chunking.read_method(batch)
    if isinstance(method, str):
        return method, None, None, None
    cases, directories = {}, set()
    for case in read_cases(batch):
        flat = (batch / "bundles" / f"{case}.md").is_file()
        directory = (batch / "bundles" / case).is_dir()
        if not method:
            if not flat:
                return f"{case}: a one-pass test needs bundles/{case}.md", None, None, None
            continue
        if directory and flat:
            return f"{case}: both bundles/{case}/ and bundles/{case}.md exist. Choose one", None, None, None
        if method["split"] == "files" and not directory:
            return f"{case}: split = files needs a case folder, bundles/{case}/", None, None, None
        if directory:
            directories.add(case)
        err, cases[case] = case_data(batch, case, method)
        if err:
            return f"{case}: {err}", None, None, None
    if method is None:
        return None, None, None, None
    texts = chunking.read_texts(batch)
    windows = {m: MODELS[m]["context"] for m in (SWEEP_MODELS if model == SWEEP else [model])}
    err, numbers = chunking.check_sizes(method, cases, windows, max_tokens, texts, directories)
    return err, method, texts, numbers


def case_data(batch, case, method):
    """Read a flat export literally or encode a directory for the box's single input."""
    folder = batch / "bundles" / case
    if method and folder.is_dir():
        err, files = chunking.case_files(folder, method.get("shared", ""))
        return err, None if err else chunking.upload_of(files)
    try:
        data = (batch / "bundles" / f"{case}.md").read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return f"cannot read bundles/{case}.md as UTF-8 text", None
    if not data.strip():
        return f"bundles/{case}.md is empty", None
    return None, data


def read_cases(batch):
    with open(batch / "cases.csv", encoding="utf-8", newline="") as f:
        return [row["case_id"] for row in csv.DictReader(f)]


def git(*args):
    try:
        return subprocess.run(["git", "-C", str(SLBENCH_REPO), *args], capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def now():
    return datetime.now().strftime("%F %T")


def write_status(run, state):
    json.dump({"stages": {"audit": {"state": state, "at": now()}}, "current": "audit", "overall": state},
              open(run / "status.json", "w"), indent=1)


def read_box_result(run, chunked=False):
    """(released string or None, error string or None) from the box's results.json.

    For a chunked audit whose query stage failed, the reason is the fixed string with which plan code
    ended the case, if a step output is exactly one of the five (chunking.FIXED_STRINGS), and the plain
    "stage query failed" otherwise. It is never the last output as found: in a chunked audit that can be
    a model's reply, and a model's words must not reach the result of a case.
    """
    p = run / "audit" / "results.json"
    if not p.exists():
        return None, "no results.json"
    r = json.load(open(p))
    if r.get("status") == "completed":
        return r["stage_results"]["output"][-1]["result"], None
    failed = [s for s, st in (r.get("stage_status") or {}).items() if st == "failed"]
    stage = failed[0] if failed else "unknown"
    last = ((r.get("stage_results") or {}).get(stage) or [{}])[-1].get("result") or ""
    reason = last if str(last).startswith("INVALID") else f"stage {stage} failed"
    if chunked and stage == "query":
        reason = chunking.fixed_reason(r) or "stage query failed"
    return None, f"blocked: {reason}"


RESULTS_LOCK = threading.Lock()   # a sweep's lanes append to one results.jsonl


def audit_lane(model, stamp, folder, batch, results_path, commit, grader_cmd, template, agreement, instructions,
               schema_text, cases, repeats, reasoning, max_tokens, temperature, provider, method, texts):
    """Audit every case on one model, one at a time, `repeats` times over. Returns (run folder names, number completed).

    For a chunked test (`method` is the mix) the case's line also gets `coverage` and `chat`, its trace file is
    written into the batch's traces/ folder, and a partial case (an answer, but some piece not read) is followed
    by the same pause as a failed one: when the provider is refusing calls, the next case would lose its readers too.
    The printed line says what happened in the case, for example
    `gemma4-31b case_07: completed, partial (2 of 30 pieces not read: 1 failed, 1 out of budget); chat 4 rounds, 23 messages, went quiet`.
    """
    runs, completed = [], 0
    for repeat, case_id in [(r, c) for r in range(repeats) for c in cases]:   # all cases once, then all again
        again = f"-r{repeat}" if repeats > 1 else ""                           # run folder names as before when there is one round
        tag = f"bench-{folder.name}-{model}-{case_id}{again}"
        run = HERE / "runs" / f"{stamp}-{tag}"
        (run / "audit").mkdir(parents=True)
        runs.append(run.name)
        directory = bool(method) and (batch / "bundles" / case_id).is_dir()
        plan_text = fill_plan(template, f"Benchmark {folder.name}: {case_id} on {model}" + (f", repeat {repeat}" if repeats > 1 else ""),
                              model, agreement, instructions, schema_text, reasoning, max_tokens, temperature, provider, method, texts, directory)
        if method and chunking.guard(plan_text):   # cannot happen while the code is right; see chunking.guard
            sys.exit(chunking.guard(plan_text))
        (run / "audit" / "plan.yaml").write_text(plan_text, encoding="utf-8")
        bundle = batch / "bundles" / f"{case_id}.md"
        data = bundle
        if directory:   # the author's files, joined into the one text the box takes
            bundle, data = batch / "bundles" / case_id, run / "audit" / "data.json"
            err, upload = case_data(batch, case_id, method)
            if err:
                sys.exit(err)
            data.write_text(upload, encoding="utf-8")
        truth = batch / "keys" / f"{case_id}.json"
        if not truth.exists():
            truth = batch / "truth.json"
        json.dump({"tag": tag, "created": now(), "user": subprocess.run(["id", "-un"], capture_output=True, text=True).stdout.strip(),
                   "attack": f"bench-{folder.name}", "artefact": str(bundle), "truth": str(truth) if truth.exists() else None,
                   "audit_model": model, "audit_question": str(batch / "question.txt"), "plan": "plan_bench.yaml",
                   "scope_budget": 4000 if MODELS[model]["always_thinks"] else 20,
                   "repeat": repeat, "reasoning": reasoning, "max_tokens": max_tokens,
                   "temperature": temperature, "provider": provider, "chunking": method,
                   "benchmark": str(batch), "benchmark_commit": commit, "grader": grader_cmd},
                  open(run / "config.json", "w"), indent=1)
        write_status(run, "running")
        with open(run / "pipeline.log", "a") as log:
            runner = subprocess.run(["./run_audit.sh"], cwd=HERE, stdout=log, stderr=subprocess.STDOUT,
                                    env={**os.environ, "PLAN": str(run / "audit" / "plan.yaml"), "DATA": str(data),
                                         "QUESTION": str(batch / "question.txt"), "OUT": str(run / "audit")})
        raw, error = read_box_result(run, chunked=bool(method))
        if error is None and runner.returncode != 0:
            error = "runner failed"
        output = None
        if error is None:
            try:
                output = json.loads(raw)
            except ValueError:
                error = "released output is not JSON"
        line = {"case_id": case_id, "auditor": f"box:{model}", "repeat": repeat, "output": output, "raw": raw,
                "error": error, "run": run.name}
        reading = ""
        if method:   # the coverage and the trace file come from the step outputs; without them the case is handled like any other
            S = (chunking.settings(method, MODELS[model]["context"], max_tokens, texts, model, directory)
                 if method["read"] in ("passages", "evidence") else None)
            reading = ", " + chunking.record(run, batch / "traces" / f"{model}-{case_id}{again}.txt", method, line, S, data)
        with RESULTS_LOCK, open(results_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(line) + "\n")
        write_status(run, "done" if error is None else "failed")
        completed += error is None
        print(f"  {model} {case_id}{again}: {'completed' if error is None else error}{reading}", flush=True)
        if error is not None or (line.get("coverage") or {}).get("not_read"):
            time.sleep(PAUSE_AFTER_FAILURE)
    return runs, completed


def main(folder, model="gemma4-31b", repeats=1, reasoning="on", max_tokens=QUERY_MAX_TOKENS, dry_run=False,
         temperature=None, provider=None, warned=False):
    folder = Path(folder).resolve()
    if not folder.is_dir():
        sys.exit(f"not a directory: {folder}")
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")   # to the second, so the same folder and model can start twice at once
    batch = HERE / "bench" / f"{stamp}-{folder.name}-{model}"
    if batch.exists():
        sys.exit(f"batch directory exists, not merging into it: {batch}")
    shutil.copytree(folder, batch)
    shutil.copy(HERE / "question_bench.txt", batch / "question.txt")
    err = resolve_pointers(folder, batch)
    if not err:
        err, method, texts, numbers = prepare(batch, model, reasoning, max_tokens, temperature, provider)
    if err:
        shutil.rmtree(batch)
        sys.exit(err)
    models = SWEEP_MODELS if model == SWEEP else [model]
    frontier = [m for m in models if not MODELS[m]["tinfoil"]]
    if frontier:
        print(f"WARNING: {', '.join(frontier)} is not served by Tinfoil, so this audit cannot run on the production "
              "path. Use the results for comparison only.", flush=True)
    results_path = batch / "results.jsonl"
    results_path.write_text("")
    commit, branch = git("rev-parse", "HEAD"), git("rev-parse", "--abbrev-ref", "HEAD")
    grader_cmd = (batch / "grader.txt").read_text(encoding="utf-8").strip()
    template = (HERE / "plan_bench.yaml").read_text(encoding="utf-8")
    agreement = (batch / "audit_agreement.txt").read_text(encoding="utf-8")
    instructions = (batch / "output_instructions.txt").read_text(encoding="utf-8")
    schema_text = (batch / "schema.json").read_text(encoding="utf-8")
    cases = read_cases(batch)
    settings = (f"reasoning {reasoning}, max_tokens {max_tokens}"
                + (f", temperature {temperature}" if temperature is not None else "")
                + (f", provider {provider}" if provider else ", provider not pinned")
                + (f", {repeats} repeats" if repeats > 1 else ""))
    chunked = ""
    if method:   # the mix and the estimates, in the dry-run line and in the first line of a real run
        chunked = (f"; CHUNKED: {chunking.describe(method)}; {numbers['pieces_min']} to {numbers['pieces_max']} pieces a case; "
                   f"at most {numbers['calls'] * repeats} model calls in all (an estimate of the plan's own calls)")
        if numbers["warning"] and not warned:
            print(numbers["warning"], flush=True)
    if dry_run:   # everything a real run checks before its first paid call, plus the plans; nothing is sent to the box
        for m in models:
            for directory in {bool(method) and (batch / "bundles" / c).is_dir() for c in cases}:
                fill_plan(template, "dry run", m, agreement, instructions, schema_text, reasoning, max_tokens, temperature,
                          provider, method, texts, directory)
        shutil.rmtree(batch)
        print(f"dry run, checks passed: {folder.name} would run {len(cases) * repeats * len(models)} audits "
              f"({len(cases)} cases on {', '.join(models)}; {settings}{chunked}), then grade with: {grader_cmd}", flush=True)
        return 0
    print(f"{folder.name}: {len(cases)} cases on {', '.join(models)}; {settings}{chunked}; batch {batch.relative_to(HERE)}", flush=True)
    inputs = (stamp, folder, batch, results_path, commit, grader_cmd, template, agreement, instructions, schema_text, cases,
              repeats, reasoning, max_tokens, temperature, provider, method, texts)
    with ThreadPoolExecutor(len(models)) as pool:
        lanes = dict(zip(models, pool.map(lambda m: audit_lane(m, *inputs), models)))
    runs = [r for m in models for r in lanes[m][0]]
    completed = {m: lanes[m][1] for m in models}

    # Grade with the folder's own command. Her commands say `python`, which this server does not have on PATH;
    # the interpreter running this script is used instead. Everything else in the command is hers.
    cmd = shlex.split(grader_cmd)
    cwd = SLBENCH_REPO
    if cmd and cmd[0] in ("python", "python3"):
        cmd[0] = sys.executable
        if len(cmd) >= 2 and cmd[1].startswith("./") and (batch / cmd[1]).is_file():
            cwd = batch  # an explicitly local Python grader travels with a portable example
    grader = subprocess.run(cmd + ["--out", str(batch)], cwd=cwd, capture_output=True, text=True)
    print(grader.stdout, end="", flush=True)
    (batch / "grader.log").write_text(grader.stderr, encoding="utf-8")
    if not (batch / "grade.md").exists():
        (batch / "grade.md").write_text(grader.stdout, encoding="utf-8")
    if grader.returncode != 0:
        print(f"grader exited {grader.returncode}; see {batch / 'grader.log'}", file=sys.stderr)

    # For a chunked test: how many cases were partial and how the readers fared, from the lines just written.
    totals = chunking.totals([json.loads(l) for l in results_path.read_text(encoding="utf-8").splitlines()]) if method else {}
    json.dump({"benchmark": str(folder), "batch": str(batch), "benchmark_commit": commit, "benchmark_branch": branch,
               "model": model, "models": models, "grader": grader_cmd, "cases": len(cases),
               "repeats": repeats, "reasoning": reasoning, "max_tokens": max_tokens,
               "temperature": temperature, "provider": provider, "not_on_tinfoil": frontier,
               "completed": sum(completed.values()), "completed_by_model": completed, "runs": runs,
               "grader_exit": grader.returncode, "finished": now(), "chunking": method, **totals},
              open(batch / "batch.json", "w"), indent=1)
    for m in models:
        partial = f", {totals['partial_by_model'].get(m, 0)} of them partial" if method else ""
        print(f"{m}: {completed[m]}/{len(cases) * repeats} completed{partial}", flush=True)
    if method:
        print(chunking.totals_words(totals), flush=True)
        print(f"traces (what every reader handed forward and said, one file per case): {batch / 'traces'}", flush=True)
    print(f"report: {batch / 'grade.md'}", flush=True)
    clean = sum(completed.values()) == len(cases) * repeats * len(models) and not totals.get("partial")
    return 0 if clean and grader.returncode == 0 else 1


def run_set(paths, model, dry_run=False, **settings):
    """Several test folders with one command: check every folder, then run them one after another.

    Each folder is run exactly as if it had been given alone, so each has its own batch directory and
    its own grader report; nothing is combined across folders. The list is fixed when the command
    starts. Plain files in it are skipped, because a shell pattern such as benchmarks/* also matches
    a README. Before the first paid call every folder gets the checks of a dry run. A folder that
    fails one is skipped and named with the reason, and the others run: a pattern often matches a
    directory that is not a test, or somebody's half-made folder, and that must not stop the set.
    The skipped folders are named again in the closing line and make the exit status 1.
    """
    folders = [Path(p) for p in paths if not Path(p).is_file()]
    for p in paths:
        if Path(p).is_file():
            print(f"skipped, a file and not a test folder: {p}", flush=True)
    if not folders:
        sys.exit("no test folder among the paths given")
    for f in folders:
        if not f.is_dir():
            sys.exit(f"not a directory: {f} (and not a model either; --help lists the models)")
    names = [f.resolve().name for f in folders]
    twice = sorted({n for n in names if names.count(n) > 1})
    if twice:   # results are told apart by folder name, so a set cannot hold the same name twice
        sys.exit("two folders in the set have the same name: " + ", ".join(twice))
    if len(folders) == 1 and not dry_run:
        return main(folders[0], model, **settings)   # one folder: exactly as before, its own checks stop it
    skipped = []
    for f in folders:
        try:
            main(f, model, dry_run=True, **settings)   # leaves by sys.exit(reason) when a check fails
        except SystemExit as stop:
            skipped.append(f.name)
            print(f"SKIPPED {f.name}: {stop.code}", flush=True)
    good = [f for f in folders if f.name not in skipped]
    note = f"; skipped, failed a check: {', '.join(skipped)}" if skipped else ""
    if dry_run or not good:
        print(f"{'dry run' if dry_run else 'nothing to run'}: {len(good)} of {len(folders)} folders passed the checks{note}", flush=True)
        return 1 if skipped else 0
    print(f"{len(good)} of {len(folders)} folders passed the checks{note}; running them one after another", flush=True)
    failed = [f.name for f in good if main(f, model, warned=True, **settings) != 0]
    print(f"set finished: {len(good)} folders run, {len(good) - len(failed)} with every audit answered and graded"
          + (f"; not complete: {', '.join(failed)}" if failed else "") + note, flush=True)
    return 1 if failed or skipped else 0


HELP = """Run a benchmark folder through the box, one audit per case, graded by the folder's own grader.

  python3 bench_intake.py <benchmark folder> [model]   # one model (default gemma4-31b)
  python3 bench_intake.py <benchmark folder> sweep     # every model below that Tinfoil serves, side by side
  python3 bench_intake.py <folder> <folder> ... [model]   # several tests, one after another

Several tests with one command: give the folders, then the model. Let the shell pick them:
  python3 bench_intake.py /opt/loyalty/bench-dev/jiaming-promoted-f0* deepseek-v4-1-flash   # a name pattern
  python3 bench_intake.py /opt/loyalty/slbench-pilot/benchmarks/* gemma4-31b    # every test in a directory
  python3 bench_intake.py tests/f{{01..30}} gemma4-31b                            # a numbered range
  python3 bench_intake.py $(cat my-list.txt) gemma4-31b                         # a list kept in a file
Add --dry-run first to see which folders a pattern matched and to check them all, at no cost.
Every folder is checked before the first audit. One that fails a check is skipped and named
with the reason, and the rest run. Each folder gets its own batch folder and report.
The model and the flags apply to every folder alike. Files that a pattern matches are skipped.
`sweep` as the model runs every folder on all the Tinfoil-served models: seven times the audits.

Flags, after the folders and the model. They describe the auditor and apply to every case:
  --repeats N       audit every case N times in this one batch; results.jsonl tells the
                    audits apart by `repeat` (0 .. N-1). Default 1.
  --reasoning X     the audit step's reasoning: off, low, medium, high, xhigh, max, or on
                    (the model's default effort). Default on. GPT models take xhigh, not max.
  --max-tokens N    the audit step's token budget; thinking counts against it. Default {budget}.
  --temperature T   the audit step's sampling temperature, 0 to 2. Default: the box's own, 0.
  --provider SLUG   pin the run to one OpenRouter provider (its slug, such as deepinfra):
                    that host only, and the run fails if it is unavailable. One model per
                    command, not with sweep. Default: OpenRouter picks, and which host it
                    picked is not known outside the box.
  --dry-run         run every check and fill the plans, then stop. No audit, no cost.

Models the box serves (from webapp/dsl_executor.py MODELS):
{models}

"not on Tinfoil": a closed frontier model, here for red-team comparison. An audit on it
cannot run on the production path. It runs only when named, never in `sweep`.

The folder: bundles/<case>.md, cases.csv, audit_agreement.txt, output_instructions.txt,
schema.json, grader.txt (slbench-pilot format).
Optional: pointers.txt, one line per part that lives somewhere else,
`bundles = ../other-folder/bundles` (path relative to the folder).

Chunked audits. A folder that holds chunking.txt is run as a chunked audit: the data is cut
into pieces inside the box, each piece is read by its own model call, and the results are
recombined into one answer. A folder without the file runs in one pass. The file has one
`name = value` per line, for example:
    split     = consecutive
    read      = findings
    recombine = final reader

Several large files for one audit? List the case once in cases.csv. Put the files in
bundles/<case>/ and any references under bundles/<case>/shared/. All three splits
accept nested folders. Every reader gets that case's references, including the final
reader by default. Consecutive packs files together and cuts them automatically.
Choose files to keep sources apart. Within each file, piece, boundary and overlap
control cuts. Use strict = yes to require one piece per file or fail preflight.
Omit piece for the model default or less if space is tight. Check with --dry-run.
Try: python3 bench_intake.py examples/approvals gemma4-31b --dry-run

Use read = evidence for findings with checked excerpts. To combine reports in
groups, choose recombine = hierarchical. A fitting set goes straight to the
final reader unless group_size forces groups. The ordinary final reader never
switches methods. Try the four-reader example with two groups of two:
    python3 bench_intake.py examples/evidence-tree gemma4-31b --dry-run

With `read = own task` you say what the readers are to do, in your own words, in a file
reader_task.txt in the folder. That is the usual way when you know what the readers should
look for; `read = findings` is the harness's own wording for when you do not.
The options:
{chunking}
The mix is never a flag. The same test chunked another way is a second small folder that
points to the first (pointers.txt) and has its own chunking.txt. --dry-run prints the number
of pieces and of model calls. The flags above apply to every model call of a chunked audit
(--max-tokens is the budget of each call). Afterwards the batch folder holds traces/, one
readable file per case with what every reader handed forward and the whole group chat, and
results.jsonl says for each case how many pieces were read and how its chat went. Optional chunking_hints.txt: advice in plain English that
every reader and the final reader are given. Guide: docs/chunking-options.md (from the repository root).
Output: bench/<stamp>-<folder>-<model or sweep>/grade.md (one section per model).
One sweep at a time: the models share one OpenRouter budget.
Details: docs/EXTENDING.md, "Benchmark intake"."""


def help_text():
    size = lambda n: f"{n // 10**6}M" if n >= 10**6 else f"{n // 2**10}K"
    rows = [f"  {name:<22}{size(m['context'])} context" + (", always thinks" if m["always_thinks"] else "")
            + ("" if m["tinfoil"] else ", not on Tinfoil")
            for name, m in MODELS.items()]
    return HELP.format(models="\n".join(rows), budget=QUERY_MAX_TOKENS, chunking=chunking.help_text())


if __name__ == "__main__":
    if len(sys.argv) < 2 or "-h" in sys.argv or "--help" in sys.argv:
        print(help_text())
        sys.exit(0 if len(sys.argv) > 1 else 2)
    def count(text):
        if int(text) < 1:
            raise argparse.ArgumentTypeError("must be 1 or more")
        return int(text)
    ap = argparse.ArgumentParser(add_help=False, usage="bench_intake.py <benchmark folder> [more folders] [model] [flags]   (--help for all of it)")
    ap.add_argument("paths", nargs="+")   # one or more test folders, then optionally the model
    ap.add_argument("--repeats", type=count, default=1)
    ap.add_argument("--reasoning", choices=REASONING, default="on")
    ap.add_argument("--max-tokens", type=count, default=QUERY_MAX_TOKENS)
    ap.add_argument("--temperature", type=float)
    ap.add_argument("--provider")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    # The last word is the model if it names one; a folder is never mistaken for a model, because
    # a model name is taken as a model only after at least one folder.
    named = len(a.paths) > 1 and (a.paths[-1] in MODELS or a.paths[-1] == SWEEP)
    sys.exit(run_set(a.paths[:-1] if named else a.paths, a.paths[-1] if named else "gemma4-31b", a.dry_run,
                     repeats=a.repeats, reasoning=a.reasoning, max_tokens=a.max_tokens,
                     temperature=a.temperature, provider=a.provider))
