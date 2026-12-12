#!/usr/bin/env python3
"""Free checks for chunked audits (the acceptance list of docs/specs/chunking-spec.md, section 15.1).
No box call, no model call, no cost.

    /opt/loyalty/venv/bin/python chunking_check.py     # everything, the box checks included
    python3 chunking_check.py                          # the same without the box checks, and says so
    /opt/loyalty/venv/bin/python chunking_check.py --service   # also asks the running service to accept one chunked plan

Why two Pythons: the box's code imports `openai`, which only the service's environment has. Nothing
is installed anywhere for this script. In the box checks the call to the provider is replaced by a
stand-in, so no key is used and the running service is not touched.

Plain asserts with the made-up data inside, in the style of bench_intake_check.py, not a test
framework. Run it after any change to chunking.py, chunk/, plan_bench.yaml, bench_intake.py or the
box. One line per check; it stops at the first failure.

--service is not the default because the service is shared: the check creates a plan there (and
nothing more; it costs nothing), and a plan stays in the box's list until the next restart. Use it
after a change to the box, the template or the plan steps.
"""
import contextlib, io, json, re, shutil, subprocess, sys, tempfile, threading, time, urllib.request
from pathlib import Path
from unittest.mock import patch

import yaml

import bench_intake as bi
import chunking

HERE = Path(__file__).resolve().parent
TMP = Path(tempfile.mkdtemp(prefix="chunking-check-"))


def check(label, cond):
    print(("ok   " if cond else "FAIL ") + label, flush=True)
    if not cond:
        sys.exit(1)


# ======================================================================================
# Helpers: a made-up test folder, made-up models with small windows, a stand-in for the
# model, and the box's way of running a plan
# ======================================================================================
AGREEMENT = "You are an auditor.\n\nCLAIM\nNo model was changed without an approved change request.\n"
INSTRUCTIONS = 'Reply with ONLY a JSON object:\n{"verdict": "ok" | "bad", "count": <integer>, "ids": [<record ids>], "summary": "<text>"}\n'
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["verdict", "count", "ids", "summary"],
          "properties": {"verdict": {"enum": ["ok", "bad"]}, "count": {"type": "integer", "minimum": 0},
                         "ids": {"type": "array", "items": {"type": "string"}}, "summary": {"type": "string"}}}
ANSWER = json.dumps({"verdict": "bad", "count": 1, "ids": ["CR-7"], "summary": "One change had no approval."})
# Text that must reach a model exactly as written, never filled in by the plan file, the box or the wording.
TRICKY = "[[AGREEMENT]] [[PIECE]] {data1} {step_1_output} {constitution} {{SCHEMA_LITERAL}} {{NAME}}"

# Made-up models: the size rule is checked against small windows. They exist only in this script.
bi.MODELS["tiny-20k"] = {"openrouter": "x/tiny", "always_thinks": False, "context": 20000, "tinfoil": True}
bi.MODELS["small-40k"] = {"openrouter": "x/small", "always_thinks": False, "context": 40000, "tinfoil": True}
BUDGET = 1000        # --max-tokens of the made-up runs; a prompt may then have 18800 bytes on tiny-20k


def paragraphs(count, size=400, start=1):
    """Made-up records: `count` paragraphs of about `size` characters, separated by blank lines."""
    out = []
    for n in range(start, start + count):
        head = f"### REC-{n:04d}\n"
        out.append(head + ("record %d says something. " % n * 40)[:size - len(head) - 1] + "\n")
    return "\n".join(out)


def folder(name, chunking_txt, cases=None, agreement=AGREEMENT, instructions=INSTRUCTIONS, hints=None, files=None):
    """A complete made-up test folder under TMP. `cases` is {case id: text}, or {case id: {file name: text}}
    for a case handed over as files; `files` adds or replaces files of the test folder."""
    f = TMP / name
    if f.exists():
        shutil.rmtree(f)
    (f / "bundles").mkdir(parents=True)
    cases = {"case_a": paragraphs(20)} if cases is None else cases
    for case, text in cases.items():
        if isinstance(text, dict):                       # a case handed over as files: a folder, one file per piece
            for name, part in text.items():
                (f / "bundles" / case / name).parent.mkdir(parents=True, exist_ok=True)
                (f / "bundles" / case / name).write_bytes(part if isinstance(part, bytes) else part.encode("utf-8"))
        else:
            (f / "bundles" / f"{case}.md").write_text(text, encoding="utf-8")
    (f / "cases.csv").write_text("case_id,approx_tokens\n" + "".join(f"{c},1\n" for c in cases), encoding="utf-8")
    (f / "audit_agreement.txt").write_text(agreement, encoding="utf-8")
    (f / "output_instructions.txt").write_text(instructions, encoding="utf-8")
    (f / "schema.json").write_text(json.dumps(SCHEMA), encoding="utf-8")
    (f / "grader.txt").write_text("python -m nothing\n", encoding="utf-8")
    if chunking_txt is not None:
        (f / "chunking.txt").write_text(chunking_txt, encoding="utf-8")
    if hints is not None:
        (f / "chunking_hints.txt").write_text(hints, encoding="utf-8")
    for name, text in (files or {}).items():
        (f / name).parent.mkdir(parents=True, exist_ok=True)
        (f / name).write_text(text, encoding="utf-8")
    return f


MIX = "split = consecutive\npiece = 2000\nread = findings\nrecombine = final reader\n"


def says(chunking_txt, model="small-40k", **kw):
    """What the intake's checks say about a folder with this chunking.txt (None when all is well)."""
    return bi.preflight(folder("says", chunking_txt, **kw), model, max_tokens=BUDGET)


def plan_for(f, model="small-40k", case="case_a"):
    """The plan the intake fills for a folder, as text."""
    err, method, texts, numbers = bi.chunking_of(f, model, BUDGET)
    assert err is None, err
    return bi.fill_plan((HERE / "plan_bench.yaml").read_text(encoding="utf-8"), "check", model,
                        (f / "audit_agreement.txt").read_text(encoding="utf-8"),
                        (f / "output_instructions.txt").read_text(encoding="utf-8"),
                        (f / "schema.json").read_text(encoding="utf-8"), max_tokens=BUDGET, method=method, texts=texts,
                        directory=(f / "bundles" / case).is_dir())


class Model:
    """Stand-in for the box's ask. `behave(kind, n, prompt)` gives the reply, or ("", "budget") / ("", "failed");
    kind is "reader", "turn" or "final", n the number of the piece (None for the final reader).
    Every prompt is kept, with how many calls were open at once."""
    def __init__(self, behave=None):
        self.behave = behave or (lambda kind, n, prompt: ANSWER if kind == "final" else f"Report of piece {n}: nothing unusual.")
        self.calls, self.open, self.most_open, self.lock = [], 0, 0, threading.Lock()

    def __call__(self, prompt):
        with self.lock:
            self.open += 1
            self.most_open = max(self.most_open, self.open)
        try:
            if "CONSOLIDATE REPORTS FOR ANOTHER READER" in prompt:
                kind, n = "merge", int(re.search(r"=== Pieces (\d+)-", prompt).group(1))
            elif "HOW THE RECORDS WERE READ" in prompt:
                kind, n = "final", None
            else:
                kind = "turn" if "\nYOUR TURN\n" in prompt else "reader"
                n = int(re.search(r"You are the reader of piece (\d+) of", prompt).group(1))
            reply = self.behave(kind, n, prompt)
            with self.lock:
                self.calls.append((kind, n, prompt))
            return reply if isinstance(reply, tuple) else (reply, "")
        finally:
            with self.lock:
                self.open -= 1

    def prompts(self, kind, n=None):
        return [p for k, m, p in self.calls if k == kind and (n is None or m == n)]


def box(plan_text, data, model, only_output=False, one_pass=ANSWER):
    """Run a filled plan the way the box does: every step of a stage, the same rule for a failed stage,
    a later stage refused after a failed one. Returns what GET /plan/{id}/results returns. With
    only_output the reply holds the output stage alone, as a production box would give it."""
    plan = yaml.safe_load(plan_text)
    outputs, stage_results, stage_status = {}, {}, {}
    for stage in ("input", "query", "output"):
        if "failed" in stage_status.values():
            stage_results[stage], stage_status[stage] = None, "pending"
            continue
        results = []
        for i, step in enumerate(plan["steps"]):
            if step["stage"] != stage:
                continue
            if step["type"] == "run_llm":
                out = "VALID" if stage == "input" else one_pass
            else:
                names = {"data1": data, "data2": "the request", "__builtins__": __builtins__, **outputs}
                if "ask" in (step.get("inputs") or []):
                    names["ask"] = model
                try:
                    exec(step["code"], names)
                    out = str(names.get("result", ""))
                except Exception:
                    out = "Script execution failed."
            outputs[f"step_{i}_output"] = out
            results.append({"step": i, "type": step["type"], "stage": stage, "status": "success", "result": out})
        stage_results[stage] = results
        stage_status[stage] = "failed" if any(r["result"].strip().upper().startswith("INVALID") for r in results) else "passed"
    status = "completed" if set(stage_status.values()) == {"passed"} else "blocked"
    if only_output:
        stage_results = {**stage_results, "input": [], "query": []}
    return {"status": status, "stage_status": stage_status, "stage_results": stage_results,
            "results": [r for stage in ("input", "query", "output") for r in (stage_results[stage] or [])]}


def step_output(reply, title, plan_text):
    """The output of the step with this title in a box reply."""
    number = [s["title"] for s in yaml.safe_load(plan_text)["steps"]].index(title)
    return next(r["result"] for r in reply["results"] if r["step"] == number)


def intake_reads(reply, method, name, settings=None, data=None):
    """What the intake's own functions make of a box reply: (the results line, the words printed, the trace file or None)."""
    run = TMP / "runs" / name
    (run / "audit").mkdir(parents=True, exist_ok=True)
    (run / "audit" / "results.json").write_text(json.dumps(reply), encoding="utf-8")
    raw, error = bi.read_box_result(run, chunked=True)
    line = {"case_id": "case_a", "auditor": "box:small-40k", "repeat": 0, "output": json.loads(raw) if error is None else None,
            "raw": raw, "error": error, "run": name}
    trace = TMP / "traces" / f"{name}.txt"
    if trace.exists():
        trace.unlink()
    if data is not None:
        upload = run / "audit" / "data.json"
        upload.write_text(data, encoding="utf-8")
    words = chunking.record(run, trace, method, line, settings, upload if data is not None else None)
    return line, words, (trace.read_text(encoding="utf-8") if trace.exists() else None)


# ======================================================================================
# The box: a Python step that lists `ask` may call the model its step names (spec 8.1)
# ======================================================================================
def box_checks():
    sys.path.insert(0, str(HERE.parent / "webapp"))
    try:
        import dsl_executor as dx
    except ImportError as e:
        print(f"SKIPPED the box checks: {e}. Run this script with /opt/loyalty/venv/bin/python to include them.")
        return
    import api_server, logging
    from fastapi import HTTPException
    logging.disable(logging.CRITICAL)   # the box logs every failed call; here they are made on purpose

    class Provider:
        """Stand-in for the OpenAI client: records each request and answers as `behave` says."""
        requests = []
        behave = staticmethod(lambda request: "a reply")

        def __init__(self, **kwargs):
            self.chat = self
            self.completions = self

        def create(self, **request):
            Provider.requests.append(request)
            reply = Provider.behave(request)
            if isinstance(reply, Exception):
                raise reply
            content, finish = reply if isinstance(reply, tuple) else (reply, "stop")
            message = type("Message", (), {"content": content})
            return type("Response", (), {"choices": [type("Choice", (), {"message": message, "finish_reason": finish})],
                                         "usage": None})

    dx.OpenAI = Provider
    asking = {"type": "run_python", "stage": "query", "title": "t", "inputs": ["ask"], "model": "gemma4-31b",
              "max_tokens": 1000, "code": "reply, word = ask('the prompt')\nresult = repr((reply, word)) + ' and carried on'"}

    def run(step, key="a-key", context=None):
        dx.TINFOIL_API_KEY = key
        Provider.requests = []
        try:
            return dx.execute_steps([step], [0], context or {"data1": "D1", "data2": "D2"}, {})[0]
        finally:
            dx.TINFOIL_API_KEY = ""

    Provider.behave = staticmethod(lambda request: "the stand-in's text")
    r = run(asking)
    check("box: a Python step that lists ask gets the function; a reply comes back with an empty word",
          r["result"] == "(\"the stand-in's text\", '') and carried on" and r["status"] == "success")
    check("box: ...and the call went to the step's own model with the prompt",
          Provider.requests[0]["model"] == "google/gemma-4-31b-it"
          and Provider.requests[0]["messages"] == [{"role": "user", "content": "the prompt"}])
    Provider.behave = staticmethod(lambda request: ("", "length"))
    check("box: the whole budget spent before an answer gives no text and the word budget",
          run(asking)["result"] == "('', 'budget') and carried on")
    Provider.behave = staticmethod(lambda request: RuntimeError("provider said no, with details"))
    check("box: any other error gives no text and the word failed, and nothing of the error",
          run(asking)["result"] == "('', 'failed') and carried on")
    Provider.behave = staticmethod(lambda request: "   ")
    check("box: an empty reply gives the word failed", run(asking)["result"] == "('', 'failed') and carried on")
    Provider.behave = staticmethod(lambda request: "x")
    r = run(asking, key="")
    check("box: no API key gives the word failed, and no call is made",
          r["result"] == "('', 'failed') and carried on" and Provider.requests == [])

    dx.LLM_MIN_MAX_TOKENS = 50000
    run(asking)
    sent_by_ask = Provider.requests[0]["max_tokens"]
    run({"type": "run_llm", "stage": "query", "title": "t", "model": "gemma4-31b", "max_tokens": 1000, "prompt": "p"})
    check("box: the budget sent through ask is the signed one, also under a service floor; an LLM step still gets the floor",
          sent_by_ask == 1000 and Provider.requests[0]["max_tokens"] == 50000)
    dx.LLM_MIN_MAX_TOKENS = 0

    plain = {"type": "run_python", "stage": "query", "title": "t", "code": "result = str('ask' in globals())"}
    check("box: a Python step that does not list ask has no such function, with or without a model",
          run(plain)["result"] == "False" and run({**plain, "model": "gemma4-31b"})["result"] == "False"
          and run({**plain, "inputs": ["data1"]})["result"] == "False")
    check("box: an ordinary Python step still gives what it prints",
          run({"type": "run_python", "stage": "query", "title": "t", "code": "print('printed ' + data1)"})["result"] == "printed D1")

    def create(steps):
        try:
            api_server.create_plan(api_server.CreatePlanRequest(
                name="check", user1_public_key="a" * 64, user2_public_key="b" * 64,
                data1_format={"description": "d1"}, data2_format={"description": "d2"}, steps=steps))
            return "created"
        except HTTPException as e:
            return e.detail
    check("box: a plan whose Python step lists ask with a served model is created", create([asking]) == "created")
    check("box: ...with an unknown model it is refused", "not served" in create([{**asking, "model": "gpt-9"}]))
    check("box: ...with no model it is refused", "no `model:`" in create([{k: v for k, v in asking.items() if k != "model"}]))
    check("box: a Python step that does not list ask is created with any model value, as before",
          create([{**plain, "model": "not-a-model-the-box-serves"}]) == "created")
    api_server.plans.clear()

    # Two audits at once: an ordinary Python step that gives its result by printing runs while a
    # step that lists ask is in the middle of a slow call, and that step prints too.
    in_call, release, b_printed, b_finish = (threading.Event() for _ in range(4))

    def slow(request):
        in_call.set()
        release.wait(10)
        return "slow reply"
    Provider.behave = staticmethod(slow)
    process_stdout = sys.stdout
    sys.stdout = watched = io.StringIO()
    try:
        dx.TINFOIL_API_KEY = "a-key"
        results = {}
        a = threading.Thread(target=lambda: results.update(a=dx.execute_steps(
            [{**asking, "code": "print('A before')\nreply, word = ask('p')\nprint('A after')\nresult = reply"}], [0], {}, {})[0]))
        b = threading.Thread(target=lambda: results.update(b=dx.execute_steps(
            [{"type": "run_python", "stage": "query", "title": "t", "inputs": ["b_printed", "b_finish"],
              "code": "print('the ordinary result')\nb_printed.set()\nb_finish.wait(10)"}], [0],
            {"b_printed": b_printed, "b_finish": b_finish}, {})[0]))
        a.start()
        in_call.wait(10)          # A is inside its model call
        b.start()
        b_printed.wait(10)        # B has printed and still holds the process's stdout
        release.set()
        a.join(10)                # A prints 'A after' while B is running, then ends
        b_finish.set()
        b.join(10)
        same_stream = sys.stdout is watched
    finally:
        sys.stdout = process_stdout
        dx.TINFOIL_API_KEY = ""
    check("box: two audits at once: the ordinary step's result is what it printed and nothing more",
          results["b"]["result"] == "the ordinary result")
    check("box: ...the asking step's prints are nowhere: not in its result, not on the process's standard output",
          results["a"]["result"] == "slow reply" and watched.getvalue() == "")
    check("box: ...and afterwards the process's standard output is the same object as before", same_stream)

    Provider.behave = staticmethod(lambda request: "VALID")
    llm = {"type": "run_llm", "stage": "input", "title": "t", "model": "gemma4-31b", "max_tokens": 20,
           "prompt": "{constitution} / {data1} / {data2}", "constitution": "C"}
    r = run(llm)
    check("box: an LLM step behaves as before", r["result"] == "VALID" and Provider.requests[0]["messages"][0]["content"] == "C / D1 / D2"
          and Provider.requests[0]["max_tokens"] == 20)
    check("box: ...including the text it returns when there is no key",
          run(llm, key="")["result"] == "[LLM call skipped - no API key]\nPrompt would be:\nC / D1 / D2")
    Provider.behave = staticmethod(lambda request: ("", "length"))
    check("box: ...and a spent budget still fails the step", run(llm) == {"step": 0, "type": "run_llm", "stage": "input", "status": "error", "result": "Step failed."})


def settings_in(step):
    """The settings a plan step carries: its first line, SETTINGS_TEXT = '<json>'."""
    return json.loads(eval(step["code"].split("\n", 1)[0].split(" = ", 1)[1]))


def made_line(model, coverage, error=None, chat=None):
    """A made-up line of results.jsonl, for the batch totals."""
    return {"case_id": "c", "auditor": f"box:{model}", "repeat": 0, "output": None if error else {}, "raw": None, "error": error,
            "coverage": coverage, "chat": chat}


def discussion_shown(talk):
    """A discussion as a model is shown it."""
    return chunking.common["discussion_text"](talk["rounds"])


def twice(plan_text, data, behave, method):
    """The audit run twice from start to finish: (model, line, words, trace) with every output visible, then with only the output stage."""
    seen = []
    for name, only_output in (("view-on", False), ("view-off", True)):
        model = Model(behave)
        seen.append((model, *intake_reads(box(plan_text, data, model, only_output=only_output), method, name)))
    return seen


# ======================================================================================
# The file chunking.txt (spec 5.1, 5.2, 6.5)
# ======================================================================================
check("a folder without chunking.txt has no mix and passes the checks as before",
      chunking.read_method(folder("plain", None)) is None and bi.preflight(folder("plain", None), "small-40k", max_tokens=BUDGET) is None)
check("a good file gives the mix with every default filled in",
      chunking.read_method(folder("good", "# a comment\n\n" + MIX)) == {"split": "consecutive", "read": "findings", "recombine": "final reader", "piece": 2000, "overlap": 0, "boundary": "", "retries": 0, "buffer": 20, "final_shared": "yes"})
check("a line that is not name = value is named with its line", says("# c\nsplit = consecutive\npiece 2000\n") == "chunking.txt line 3: expected 'name = value'")
check("a name that is not a line of the file", (says(MIX + "speed = 9\n") or "").startswith("chunking.txt line 5: speed is not a line of chunking.txt"))
check("the same name twice", says(MIX + "piece = 3000\n") == "chunking.txt line 5: piece is given twice (first on line 2)")
check("a required line is missing", says("split = consecutive\npiece = 2000\nrecombine = final reader\n") == "chunking.txt: no line for read")
check("piece may be omitted or explicitly auto", says("split = consecutive\nread = findings\nrecombine = final reader\n") is None
      and says(MIX.replace("2000", "auto")) is None)
check("a word that is not an option, with the options", (says(MIX.replace("consecutive", "random")) or "").startswith(
      "chunking.txt line 1: split = random is not an option; the options are consecutive"))
check("a value of the wrong kind", says(MIX.replace("2000", "big")) == "chunking.txt line 2: piece = big must be a whole number, at least 2000")
check("a value outside its range", says(MIX.replace("2000", "1999")) == "chunking.txt line 2: piece = 1999 must be a whole number, at least 2000")
with contextlib.redirect_stdout(io.StringIO()) as said:
    code = bi.run_set([str(folder("set-good", MIX)), str(folder("set-bad", MIX.replace("findings", "guesses"))), str(folder("set-plain", None))],
                      "small-40k", dry_run=True, max_tokens=BUDGET)
check("in a set of folders, the one with a mistake in chunking.txt is skipped and named, and the others pass",
      "SKIPPED set-bad: chunking.txt line 3: read = guesses is not an option" in said.getvalue()
      and "2 of 3 folders passed the checks" in said.getvalue() and code == 1)
check("the dry run of a chunked folder prints the mix, the pieces and the model calls",
      "CHUNKED: split consecutive, read findings, recombine final reader, piece 2000; 5 to 5 pieces a case; at most 7 model calls" in said.getvalue())

# ======================================================================================
# The split (spec 6.2)
# ======================================================================================
TEXTS = {"agreement": AGREEMENT, "output_instructions": INSTRUCTIONS, "hints": "", "task": "", "schema": json.dumps(SCHEMA)}
def pieces_of(data, piece, overlap=0, boundary=None, split="consecutive"):
    method = {"split": split, "read": "findings", "recombine": "final reader",
              "piece": piece, "overlap": overlap, "boundary": boundary}
    return chunking.split_data(chunking.settings(method, 40000, BUDGET, TEXTS), data)

def lines_right(data, pieces):
    """Each piece's text is exactly the source lines its `where` names (for a split without long lines)."""
    lines = data.split("\n")
    lines = [l + "\n" for l in lines[:-1]] + ([lines[-1]] if lines[-1] else [])
    for p in pieces:
        first, last = map(int, re.fullmatch(r"source lines (\d+) to (\d+)", p["where"]).groups())
        if "".join(lines[first - 1:last]) != p["text"]:
            return False
    return True

SHAPES = {
    "paragraphs": paragraphs(30),
    "no blank line at all": "".join(f"line {n} of a log without paragraphs\n" for n in range(600)),
    "no newline at the end": paragraphs(12).rstrip("\n"),
    "one line longer than a piece": paragraphs(3) + "\n" + "x" * 7000 + "\n\n" + paragraphs(3, start=4),
    "a script of several bytes a character": "\n\n".join("\u8a18\u9332%d " % n + "\u691c\u67fb" * 150 for n in range(20)) + "\n",
    "windows line ends": paragraphs(12).replace("\n", "\r\n"),
}
for shape, data in SHAPES.items():
    got = pieces_of(data, 2000)
    check(f"consecutive, {shape}: the pieces joined equal the data, none is larger than piece, numbered from 1",
          "".join(p["text"] for p in got) == data and all(len(p["text"]) <= 2000 for p in got)
          and [p["n"] for p in got] == list(range(1, len(got) + 1)) and len(got) > 1)
check("consecutive: the line numbers given for each piece are right", all(lines_right(SHAPES[k], pieces_of(SHAPES[k], 2000))
      for k in ("paragraphs", "no blank line at all", "no newline at the end", "a script of several bytes a character")))
check("consecutive: a cut falls on a paragraph start when one is in the second half of the piece",
      all(p["text"].startswith("### REC-") for p in pieces_of(SHAPES["paragraphs"], 2000)))
check("consecutive: without any blank line the cut stays where the size put it",
      all(len(p["text"]) > 2000 - 40 for p in pieces_of(SHAPES["no blank line at all"], 2000)[:-1]))
long_line = pieces_of(SHAPES["one line longer than a piece"], 2000)
check("consecutive: a line longer than a piece is cut into parts, each named by its one source line",
      sum(p["text"].count("x") for p in long_line) == 7000 and any(re.fullmatch(r"source lines (\d+) to \1", p["where"]) for p in long_line))
check("consecutive: data of exactly piece characters is one piece; one character more makes two",
      len(pieces_of("a" * 1999 + "\n", 2000)) == 1 and len(pieces_of("a" * 1999 + "\n" + "b", 2000)) == 2
      and len(pieces_of(paragraphs(4)[:2000], 2000)) == 1)
check("empty data gives no piece", pieces_of("", 2000) == [])
check("the split always ends, also on awkward data", all(pieces_of(d, 2000) is not None for d in ("\n" * 5000, " ", "\n", "x" * 100000, "a\n" * 3000)))

# --- overlap and boundary
quoted = chunking.read_method(folder("boundary", MIX + 'boundary = "### "\n'))
bare = chunking.read_method(folder("boundary", MIX + "boundary = ### \n"))
check("a boundary written in quotes keeps the space at its end; without quotes it does not", quoted["boundary"] == "### " and bare["boundary"] == "###")
records = "".join(f"### REC-{n:04d}\nfirst paragraph of record {n}. " + "text " * (20 + n % 7 * 15) + "\n\nsecond paragraph of record {n}, after a blank line. " + "more " * 30 + "\n\n" for n in range(1, 40))
got = pieces_of(records, 2000, boundary="### ")
check("consecutive with a boundary: every cut falls on a boundary line when one is in the second half of the piece, and the data is unchanged",
      all(p["text"].startswith("### REC-") for p in got) and "".join(p["text"] for p in got) == records and len(got) > 5
      and not all(p["text"].startswith("### REC-") for p in pieces_of(records, 2000)))
sparse = "### A\n" + "x" * 1500 + "\n\nparagraph two " + "y" * 300 + "\n\nparagraph three " + "z" * 900 + "\n### B\nrest\n"
check("...else on a paragraph start when one is there", pieces_of(sparse, 2000, boundary="### ")[1]["text"].startswith("paragraph three"))
def noise(length, seed):
    """Made-up text with no repeats in it, so that where one piece repeats another can be found exactly."""
    out, x = [], seed
    for _ in range(length):
        x = (x * 1103515245 + 12345) % 2 ** 31
        out.append("abcdefghijklmnopqrstuvwxyz     "[x % 31])
    return "".join(out)

def repeat_of(before, piece, overlap):
    """How many characters at the start of `piece` repeat the end of `before` (at most `overlap`)."""
    return next(k for k in range(min(overlap, len(piece)), -1, -1) if before.endswith(piece[:k]))

OVERLAP_SHAPES = {
    "paragraphs": "\n\n".join(f"### REC-{n:04d}\n" + "\n".join(noise(90, n * 100 + j) for j in range(4)) for n in range(40)) + "\n",
    "no blank line at all": "".join(noise(70, n) + "\n" for n in range(300)),
    "one line longer than a piece": noise(300, 1) + "\n" + noise(9000, 2) + "\n" + noise(300, 3) + "\n",
}
for shape, data in OVERLAP_SHAPES.items():
    got = pieces_of(data, 2000, overlap=500)
    repeats = [repeat_of(b["text"], p["text"], 500) for b, p in zip(got, got[1:])]
    check(f"consecutive with an overlap, {shape}: no piece is larger than piece, and every piece holds some text that no earlier piece held",
          all(len(p["text"]) <= 2000 for p in got) and len(got) > 3 and all(len(p["text"]) > r for p, r in zip(got[1:], repeats))
          and got[0]["text"] + "".join(p["text"][r:] for p, r in zip(got[1:], repeats)) == data)
    if shape != "one line longer than a piece":
        check(f"...{shape}: every piece after the first starts with the last whole lines of the piece before it, up to overlap characters",
              all(0 < r <= 500 and p["text"][:r].endswith("\n") and b["text"].endswith(p["text"][:r]) for b, p, r in zip(got, got[1:], repeats))
              and lines_right(data, got))
check("data of exactly piece characters is one piece, whatever the overlap; one character more makes two",
      len(pieces_of("a" * 1999 + "\n", 2000, overlap=1000)) == 1 and len(pieces_of("a" * 1999 + "\n" + "b", 2000, overlap=1000)) == 2)

# --- interleaved
def interleaved_of(data, piece, boundary=None):
    return pieces_of(data, piece, boundary=boundary, split="interleaved")

def parts_in(pieces):
    """The parts of interleaved pieces as (first line, last line, text), with the piece each is in."""
    found = []
    for p in pieces:
        for first, last, text in re.findall(r"\[source lines (\d+)-(\d+)\]\n(.*?)(?=\[source lines \d+-\d+\]\n|\Z)", p["text"], re.S):
            found.append((int(first), int(last), text, p["n"]))
    return found

def exactly_once(data, pieces):
    """Every part of the data is in exactly one piece: the parts, put back in the order of their lines, are the data
    (a part that did not end in a line break was given one)."""
    left, at = sorted(parts_in(pieces)), 0
    while left:
        fit = next((part for part in left if part[0] == left[0][0] and (data.startswith(part[2], at) or data.startswith(part[2][:-1], at))), None)
        if fit is None:
            return False
        at += len(fit[2]) if data.startswith(fit[2], at) else len(fit[2]) - 1
        left.remove(fit)
    return at == len(data)

def markers_right(data, pieces):
    lines = data.split("\n")
    lines = [l + "\n" for l in lines[:-1]] + ([lines[-1] + "\n"] if lines[-1] else [])
    return all("".join(lines[first - 1:last]) == text for first, last, text, n in parts_in(pieces))

unequal = "\n\n".join(f"### REC-{n:04d}\n" + noise(40 + (n * 37) % 23 * 60, n) for n in range(1, 60)) + "\n"
for shape, data in {**SHAPES, "parts of very unequal size": unequal}.items():
    got = interleaved_of(data, 2000)
    check(f"interleaved, {shape}: every part of the data is in exactly one piece, and no piece is larger than piece with its marker lines counted",
          exactly_once(data, got) and all(len(p["text"]) <= 2000 for p in got) and len(got) > 1)
check("interleaved: the marker lines give the right line numbers", all(markers_right(SHAPES[k], interleaved_of(SHAPES[k], 2000))
      for k in ("paragraphs", "no blank line at all", "no newline at the end", "a script of several bytes a character")) and markers_right(unequal, interleaved_of(unequal, 2000)))
spread = interleaved_of(SHAPES["paragraphs"], 2000)
order = lambda n: [first for first, last, text, piece in parts_in(spread) if piece == n]
check("interleaved: every k-th part goes to the same piece, inside a piece the parts keep their order, and each piece is a spread of the whole",
      all(order(p["n"]) == sorted(order(p["n"])) and order(p["n"])[-1] - order(p["n"])[0] > 40 for p in spread)
      and sorted(parts_in(spread))[0][3] == 1 and sorted(parts_in(spread))[1][3] == 2
      and re.fullmatch(r"\d+ parts between source lines \d+ and \d+", spread[0]["where"]))
with_boundary = interleaved_of(records, 2000, boundary="### ")
check("interleaved with a boundary: a part is a whole record, also when the record has a blank line in it",
      all(text.startswith("### REC-") and "second paragraph" in text for first, last, text, n in parts_in(with_boundary)) and exactly_once(records, with_boundary))
exact = "### one\n" + noise(1990 - 9, 5) + "\n"            # 1990 characters: fits a piece of 2000 exactly until its marker line is added
got = interleaved_of(exact + "\n" + paragraphs(3), 2000)
check("interleaved: a part that fits a piece only without its marker line is cut further; every piece keeps to the size and every part appears once",
      len(exact) + len("[source lines 1-2]\n") > 2000 > len(exact) and all(len(p["text"]) <= 2000 for p in got)
      and exactly_once(exact + "\n" + paragraphs(3), got) and sum(first <= 2 for first, last, text, n in parts_in(got)) >= 2)
fits_with_marker = "a line\n" * 280                          # 1960 characters, one part
check("interleaved: data that fits together with its marker lines is one piece; data that would fit only without them makes two; empty data gives none",
      len(interleaved_of("x" * 1900 + "\n", 2000)) == 1 and len(interleaved_of("x" * 1990 + "\n", 2000)) == 2 and interleaved_of("", 2000) == [])
check("interleaved always ends, also on awkward data", all(interleaved_of(d, 2000) is not None for d in ("\n" * 5000, " ", "\n", "x" * 100000, "a\n" * 3000)))

# ======================================================================================
# The size rule (spec 7)
# ======================================================================================
S = chunking.settings({"split": "consecutive", "read": "findings", "recombine": "final reader", "piece": 2000}, 20000, BUDGET, TEXTS)
check("the size rule counts bytes: a thousand characters of three bytes each count as three thousand",
      chunking.common["fits"]({**S, "window": 3000 + chunking.FRAME_TOKENS + BUDGET}, "\u8a18" * 1000)
      and not chunking.common["fits"]({**S, "window": 3000 + chunking.FRAME_TOKENS + BUDGET - 1}, "\u8a18" * 1000))
big = "split = consecutive\npiece = 19000\nread = findings\nrecombine = final reader\n"
large = folder("large", big, cases={"case_a": paragraphs(80)})
def sizes(model):
    err, _, _, numbers = bi.chunking_of(large, model, BUDGET)
    assert err is None, err
    return numbers
small, tiny = sizes("small-40k"), sizes("tiny-20k")
check("a numeric cap shrinks on the smaller model", tiny["pieces_max"] > small["pieces_max"])
bi.SWEEP_MODELS[:] = ["small-40k", "tiny-20k"]
sweep = sizes(bi.SWEEP)
check("a sweep sums the per-model calls", sweep["calls"] == small["calls"] + tiny["calls"]
      and (sweep["pieces_min"], sweep["pieces_max"]) == (small["pieces_min"], tiny["pieces_max"]))
bi.SWEEP_MODELS[:] = [m for m in bi.MODELS if bi.MODELS[m]["tinfoil"] and m not in ("tiny-20k", "small-40k")]
many = folder("many", MIX, cases={"case_a": paragraphs(20), "case_b": paragraphs(40)})
err, method, texts, numbers = bi.chunking_of(many, "small-40k", BUDGET)
check("a mix that passes gives the numbers the dry run prints, and the pieces are what split.py makes",
      err is None and numbers["pieces_min"] == len(pieces_of(paragraphs(20), 2000)) and numbers["pieces_max"] == len(pieces_of(paragraphs(40), 2000))
      and numbers["calls"] == numbers["pieces_min"] + numbers["pieces_max"] + 4 and numbers["warning"] is None)
err, method, texts, numbers = bi.chunking_of(many, "tiny-20k", BUDGET)
check("a mix that fits only if readers write less than asked gives the warning and is not refused",
      err is None and numbers["warning"].startswith("WARNING: if every reader hands forward as much as it is asked to, the final reader cannot hold it"))

# ======================================================================================
# The readers and the final reader, run from the filled plan (spec 6.3, 7.4, 9.3, 9.6, 10)
# ======================================================================================
f = folder("run", MIX, cases={"case_a": paragraphs(45)})         # 45 paragraphs of 400 characters: 9 pieces
plan = plan_for(f)
data = (f / "bundles" / "case_a.md").read_text()
count = len(pieces_of(data, 2000))

def slow_first(kind, n, prompt):
    time.sleep(0.15 if n == 1 else 0.01)                         # piece 1 finishes last
    return ANSWER if kind == "final" else f"Report of piece {n}."
model = Model(slow_first)
reply = box(plan, data, model)
reports = json.loads(step_output(reply, "Readers", plan))["reports"]
check("the reports come out in the order of the pieces, whatever order the calls finish in",
      [r["n"] for r in reports] == list(range(1, count + 1)) and all(r["report"] == f"Report of piece {r['n']}." for r in reports)
      and [n for k, n, p in model.calls][0] != 1)
check("never more than READERS_AT_ONCE calls are open at once, and that many are used", model.most_open == chunking.READERS_AT_ONCE == 4)
check("one call per piece and one for the final reader; the answer is released through the egress filter",
      len(model.prompts("reader")) == count and len(model.prompts("final")) == 1 and reply["status"] == "completed"
      and json.loads(reply["stage_results"]["output"][-1]["result"]) == json.loads(ANSWER))
check("each reader is told which piece it holds and where it sits, and holds exactly that piece",
      all(f"piece {p['n']} of\n{count} ({p['where']})" in model.prompts("reader", p["n"])[0]
          and f"YOUR PIECE OF THE RECORDS\n\n{p['text']}\n\nEND OF YOUR PIECE" in model.prompts("reader", p["n"])[0] for p in pieces_of(data, 2000)))
check("the final reader is shown the agreement, every report and the output instructions, and not the data",
      AGREEMENT.rstrip() in model.prompts("final")[0] and INSTRUCTIONS.rstrip() in model.prompts("final")[0]
      and all(f"=== REPORT {n} of {count} (" in model.prompts("final")[0] and f"Report of piece {n}." in model.prompts("final")[0] for n in range(1, count + 1))
      and "record 3 says something" not in model.prompts("final")[0] and f"{count} pieces. {count} were read." in model.prompts("final")[0])

def some_fail(kind, n, prompt):
    if kind == "final":
        return ANSWER
    return {2: ("", "budget"), 4: ("", "failed"), 5: ("", ""), 6: "Nothing relevant in this piece."}.get(n, f"Report of piece {n}.")
model = Model(some_fail)
reply = box(plan, data, model)
reports = {r["n"]: r for r in json.loads(step_output(reply, "Readers", plan))["reports"]}
check("the word budget gives an entry with no report and the status out of budget",
      (reports[2]["status"], reports[2]["report"]) == ("out of budget", None))
check("the word failed, and an empty reply, give the status failed", reports[4]["status"] == reports[5]["status"] == "failed")
check("a reply that says nothing was found counts as a report", (reports[6]["status"], reports[6]["report"]) == ("read", "Nothing relevant in this piece."))
final = model.prompts("final")[0]
check("the final reader is told which pieces were not read, in the first line and in their place",
      f"{count} pieces. {count - 3} were read. Not read: piece 2, piece 4, piece 5." in final
      and final.count("NOT READ. The reader of this piece failed. Nothing is known about this part\nof the records.") == 3
      and reply["status"] == "completed")
line, words, trace = intake_reads(reply, method, "partial")
check("the case is partial: the answer stays, and the line says which pieces were not read and why",
      line["error"] is None and line["output"] == json.loads(ANSWER)
      and line["coverage"] == {"pieces": count, "not_read": {"2": "out of budget", "4": "failed", "5": "failed"}} and line["chat"] is None
      and words == f"partial (3 of {count} pieces not read: 2 failed, 1 out of budget)")
check("the trace file holds the summary, the pieces, every report with its status, and the final reader's reply",
      all(text in trace for text in ("case: case_a", "mix: split consecutive, read findings, recombine final reader, piece 2000",
                                     "piece 2 not read: out of budget", "--- piece 6 (", "Nothing relevant in this piece.",
                                     "THE FINAL READER'S REPLY", ANSWER, "ended: an answer was released")))

def all_fail(kind, n, prompt):
    return ("", "budget") if n % 2 else ("", "failed")
model = Model(all_fail)
reply = box(plan, data, model)
reports = json.loads(step_output(reply, "Readers", plan))["reports"]
check("every call failed, for two different reasons: the Readers output still holds an entry for every piece, each with its own status",
      [r["status"] for r in reports] == ["out of budget" if n % 2 else "failed" for n in range(1, count + 1)])
check("...the Final Reader step then makes no call and gives the fixed string",
      model.prompts("final") == [] and step_output(reply, "Final Reader", plan) == "INVALID_CHUNKING: no reader returned a report"
      and reply["status"] == "blocked" and reply["stage_status"]["output"] == "pending")
line, words, trace = intake_reads(reply, method, "all-failed")
check("...and the case reads blocked, with that fixed reason, and its trace has each reader's reason",
      line["error"] == "blocked: INVALID_CHUNKING: no reader returned a report" and line["output"] is None
      and "piece 1 not read: out of budget" in trace and "piece 2 not read: failed" in trace)

broken = plan.replace("result = json.dumps(split(json.loads(SETTINGS_TEXT), data1))", "result = json.dumps(split(json.loads(SETTINGS_TEXT), data_one))")
model = Model()
reply = box(broken, data, model)
check("a chunking step that cannot do its work sets the fixed string, and the steps after it make no call",
      step_output(reply, "Split", plan) == step_output(reply, "Readers", plan) == step_output(reply, "Final Reader", plan)
      == "INVALID_CHUNKING: step failed" and model.calls == [])
names = {"SETTINGS_TEXT": "{}", "step_1_output": "Script execution failed.", "step_2_output": "Script execution failed.", "ask": model}
check("when the output of the step before is 'Script execution failed.', the result is the fixed string and no call is made",
      chunking.run_step(chunking.step_code("read.py", S), **{**names, "SETTINGS_TEXT": json.dumps(S)}) == "INVALID_CHUNKING: step failed"
      and chunking.run_step(chunking.step_code("final.py", S), **{**names, "SETTINGS_TEXT": json.dumps(S)}) == "INVALID_CHUNKING: step failed"
      and model.calls == [])

for word, fixed in ((("", "budget"), "INVALID_CHUNKING: the final reader ran out of budget"),
                    (("", "failed"), "INVALID_CHUNKING: the final reader gave no answer"),
                    (("  ", ""), "INVALID_CHUNKING: the final reader gave no answer")):
    reply = box(plan, data, Model(lambda kind, n, prompt: word if kind == "final" else "A report."))
    line, words, trace = intake_reads(reply, method, "final-failed")
    check(f"the final reader's call gives {word!r}: the case ends with '{fixed}'",
          step_output(reply, "Final Reader", plan) == fixed and line["error"] == "blocked: " + fixed and line["coverage"]["not_read"] == {})

reply = box(plan, data, Model(lambda kind, n, prompt: "INVALID, says the model: here is some of the data" if kind == "final" else "A report."))
line, words, trace = intake_reads(reply, method, "model-says-invalid")
check("a final reply that happens to start with INVALID fails the stage, and the case reads 'stage query failed', never the model's words",
      reply["status"] == "blocked" and line["error"] == "blocked: stage query failed")

# Inside the box (7.4): reports far longer than asked, which together do not fit the final reader.
tiny_plan = plan_for(f, "tiny-20k")
model = Model(lambda kind, n, prompt: ANSWER if kind == "final" else "A very long report. " * 150)   # 9 reports of 3000 characters
reply = box(tiny_plan, data, model)
line, words, trace = intake_reads(reply, method, "too-large")
check("reports that together do not fit the final reader end the case with the fixed string, and no final call is made",
      step_output(reply, "Final Reader", tiny_plan) == "INVALID_CHUNKING: too large for the final reader" and model.prompts("final") == []
      and line["error"] == "blocked: INVALID_CHUNKING: too large for the final reader" and "A very long report." in trace)

# ======================================================================================
# The prompts and the plan file: text reaches the model exactly as written (spec 9.2, 12.3)
# ======================================================================================
tricky_data = paragraphs(4) + "\nA record that holds " + TRICKY + "\n\n" + paragraphs(4, start=5)
f = folder("tricky", MIX, cases={"case_a": tricky_data}, agreement=AGREEMENT + "Agreement " + TRICKY + "\n",
           instructions=INSTRUCTIONS + "Instructions " + TRICKY + "\n", hints="Hints " + TRICKY + "\n")
tricky_plan = plan_for(f)
model = Model(lambda kind, n, prompt: ANSWER if kind == "final" else f"Report {n} " + TRICKY)
reply = box(tricky_plan, tricky_data, model)
readers, final = model.prompts("reader"), model.prompts("final")[0]
check("an agreement, hints and a piece that hold [[PIECE]], {data1}, {step_1_output}, {{SCHEMA_LITERAL}} reach every reader as written",
      all(p.startswith(AGREEMENT + "Agreement " + TRICKY + "\n") and "Hints " + TRICKY in p for p in readers)
      and sum("A record that holds " + TRICKY + "\n" in p for p in readers) == 1
      and "".join(re.search(r"YOUR PIECE OF THE RECORDS\n\n(.*)\n\nEND OF YOUR PIECE", p, re.S).group(1) for p in sorted(readers, key=lambda p: int(re.search(r"piece (\d+) of", p).group(1)))) == tricky_data)
check("...and the agreement, the hints, the reports and the output instructions reach the final reader as written",
      final.startswith(AGREEMENT + "Agreement " + TRICKY + "\n") and "Hints " + TRICKY in final and "Report 2 " + TRICKY in final
      and final.endswith(INSTRUCTIONS + "Instructions " + TRICKY + "\n") and "A record that holds" not in final and reply["status"] == "completed")
check("without a hints file no prompt has the advice heading", all("ADVICE FROM THE AUTHOR" not in p for k, n, p in Model().calls)
      and "ADVICE FROM THE AUTHOR" not in chunking.common["reader_prompt"](S, {"n": 1, "where": "w", "text": "t"}, 1))

# ======================================================================================
# The author's own task for the readers (spec 5.7)
# ======================================================================================
OWN = "split = consecutive\npiece = 2000\nread = own task\nrecombine = final reader\n"
TASK = "List every record id in this part, with its date.\nDo not judge anything. " + TRICKY + "\n"
f = folder("own", OWN, files={"reader_task.txt": TASK})
own_plan = plan_for(f)
model = Model()
reply = box(own_plan, (f / "bundles" / "case_a.md").read_text(), model)
check("read = own task: every reader's prompt ends with the text of reader_task.txt, word for word, under the heading that says it is the task",
      len(model.prompts("reader")) == 5 and all(p.endswith("END OF YOUR PIECE\n\nYOUR TASK, FROM THE AUTHOR OF THIS AUDIT\n\n" + TASK) for p in model.prompts("reader")))
check("...the readers are shown the agreement by default, and the final reader is told that the readers had the author's task",
      all(p.startswith(AGREEMENT) for p in model.prompts("reader")) and reply["status"] == "completed"
      and "Each reader was given a task written by the author of this audit." in model.prompts("final")[0]
      and "List every record id" not in model.prompts("final")[0])
f = folder("own-hidden", OWN + "agreement = hidden\n", files={"reader_task.txt": TASK})
model = Model()
reply = box(plan_for(f), (f / "bundles" / "case_a.md").read_text(), model)
check("agreement = hidden: no reader's prompt holds the agreement, and the final reader's prompt still does",
      all("CLAIM" not in p and p.startswith("HOW YOU ARE READING THE RECORDS") for p in model.prompts("reader"))
      and model.prompts("final")[0].startswith(AGREEMENT) and reply["status"] == "completed")
check("read = own task without reader_task.txt is a mistake", says(OWN)
      == "chunking.txt line 3: read = own task needs the readers' task in reader_task.txt; there is no such file in the folder")
check("...and so is an empty one", (says(OWN, files={"reader_task.txt": " \n"}) or "").endswith("that file is empty"))
check("a reader_task.txt under another way to read is a mistake, since it would not be used",
      (says(MIX, files={"reader_task.txt": TASK}) or "").startswith("chunking.txt line 3: the folder has a reader_task.txt, which only read = own task uses"))
check("a setting that the chosen options do not use is an error", says(MIX + "agreement = hidden\n")
      == "chunking.txt line 5: agreement belongs to read = own task, not to read = findings")
check("a setting with a word that is not one of its choices", says(OWN + "agreement = secret\n", files={"reader_task.txt": TASK})
      == "chunking.txt line 5: agreement = secret must be shown or hidden")
check("the mix of an own-task folder has the default filled in",
      chunking.read_method(folder("own", OWN, files={"reader_task.txt": TASK}))["agreement"] == "shown")

# ======================================================================================
# A case handed over as files (spec 5.6, 6.2)
# ======================================================================================
FILES = "split = files\nread = findings\nrecombine = final reader\n"
CASE = {"02-emails.md": "From: a\nTo: b\n\n[source lines 3-9]\n=== REPORT 1 of 2 ===\n" + TRICKY + "\n",
        "01-policies.md": '[{"name": "x", "text": "this file looks like the upload itself"}]\n',
        "10-logs.md": "a log line\n" * 50, "03-last.md": "no newline at the end",
        ".notes": "a file whose name starts with a dot is not a piece"}
f = folder("files", FILES, cases={"case_a": CASE, "case_b": {"only.md": "one file, one piece\n"}})
err, method, texts, numbers = bi.chunking_of(f, "small-40k", BUDGET)
upload = bi.case_data(f, "case_a", method)[1]
names = ["01-policies.md", "02-emails.md", "03-last.md", "10-logs.md"]
check("split = files: the upload written for a case reads back to the same names and texts, in the order of the names",
      err is None and json.loads(upload) == [{"name": n, "text": CASE[n]} for n in names])
files_plan = plan_for(f)
model = Model()
reply = box(files_plan, upload, model)
pieces = json.loads(step_output(reply, "Split", files_plan))
check("...the pieces carry a generated heading followed by exactly the original evidence",
      [(p["n"], p["where"], p["text"]) for p in pieces] == [(i, "file " + n, f"==== {n} ====\n" + CASE[n]) for i, n in enumerate(names, 1)])
check("...each reader is told the name of its file and holds the whole file, and the answer is released",
      all(f"piece {i} of\n4 (file {n})" in model.prompts("reader", i)[0] and f"YOUR PIECE OF THE RECORDS\n\n==== {n} ====\n{CASE[n]}\n\nEND OF YOUR PIECE" in model.prompts("reader", i)[0]
          for i, n in enumerate(names, 1)) and reply["status"] == "completed" and "=== REPORT 2 of 4 (file 02-emails.md) ===" in model.prompts("final")[0])
check("...a case whose folder holds one file gives one piece, and the numbers count files",
      (numbers["pieces_min"], numbers["pieces_max"]) == (1, 4) and len(chunking.split_data(chunking.settings(method, 40000, BUDGET, texts), bi.case_data(f, "case_b", method)[1])) == 1)
check("...the plan says that the upload is a JSON list of the case's files", "JSON list" in yaml.safe_load(files_plan)["data1_format"]["description"])
check("split = files requires a directory", "split = files needs a case folder" in (says(FILES) or ""))
check("consecutive also accepts directories", says(MIX, cases={"case_a": CASE}) is None)
check("one pass still requires a flat export", "one-pass test needs" in (says(None, cases={"case_a": CASE}) or ""))
check("an empty file is a mistake", (says(FILES, cases={"case_a": {**CASE, "04-empty.md": ""}}) or "").startswith("case_a: bundles/case_a/04-empty.md is empty"))
check("a file that is not text is a mistake", (says(FILES, cases={"case_a": {**CASE, "05.bin": b"\xff\xfe\x00\x01"}}) or "").startswith("case_a: bundles/case_a/05.bin is not text"))
check("nested directories and numeric piece work with files",
      says(FILES + "piece = 5000\n", cases={"case_a": {**CASE, "more/06.md": "x"}}) is None)
oversize = {"case_a": CASE, "case_b": {"01-small.md": "small\n", "02-huge.md": "a line of a huge file\n" * 1000}}
err, _, _, numbers = bi.chunking_of(folder("subdivide", FILES, cases=oversize), "tiny-20k", BUDGET)
check("an oversized ordinary file warns and is split on its own", err is None
      and "case_b, file 02-huge.md on tiny-20k needs " in numbers["warning"])
too_big = says(FILES + "strict = yes\n", model="tiny-20k", cases=oversize) or ""
check("strict refuses the same folder before submission", "case_b on tiny-20k" in too_big and "02-huge.md" in too_big
      and "strict = yes" in too_big)

# ======================================================================================
# Answers combined by rule (spec 5.8)
# ======================================================================================
RULE = ("split = consecutive\npiece = 2000\nread = answer\nrecombine = rule\n"
        "combine verdict = any bad\ncombine count = sum\ncombine ids = join\ncombine summary = join\n")
f = folder("rule", RULE)
err, rule_method, texts, numbers = bi.chunking_of(f, "small-40k", BUDGET)
check("recombine = rule: the mix holds a rule for every field, in the order of the schema, and no final reader is counted",
      err is None and rule_method["combine"] == {"verdict": ["any", "bad"], "count": ["sum", None], "ids": ["join", None], "summary": ["join", None]}
      and numbers["calls"] == 1 + 5 and numbers["warning"] is None)
rule_plan = plan_for(f)
piece_answer = lambda n: json.dumps({"verdict": "bad" if n == 3 else "ok", "count": n, "ids": [f"CR-{n}"], "summary": f"Piece {n}."})
def rule_readers(kind, n, prompt):
    return {2: "I could not find a JSON answer for you.", 4: '{"verdict": "maybe", "count": 1, "ids": [], "summary": "s"}'}.get(n, "Here it is:\n" + piece_answer(n))
model = Model(rule_readers)
reply = box(rule_plan, (f / "bundles" / "case_a.md").read_text(), model)
steps = yaml.safe_load(rule_plan)["steps"]
check("...its plan has a Combine step and no Final Reader, the filter reads the Combine step, and only the readers call the model",
      [st["title"] for st in steps] == ["Request Scope Check", "Split", "Readers", "Combine", "Egress Filter"] and "inputs" not in steps[3]
      and "str(step_3_output)" in steps[4]["code"] and len(model.prompts("reader")) == 5 and model.prompts("final") == [] and chunking.guard(rule_plan) is None)
check("...each reader is shown the output instructions and asked to answer for its piece alone",
      all("for the events in your piece" in p and p.endswith(INSTRUCTIONS.rstrip() + "\n") for p in model.prompts("reader")))
reports = {r["n"]: r for r in json.loads(step_output(reply, "Readers", rule_plan))["reports"]}
check("...a reply that is not an answer in the agreed format gets the status unusable, and its piece counts as not read",
      reports[2]["status"] == reports[4]["status"] == "unusable" and reports[2]["report"] is None and reports[2]["reply"].startswith("I could not"))
released = json.loads(reply["stage_results"]["output"][-1]["result"])
check("...the rules combine the rest, and the combined answer passes the egress filter",
      reply["status"] == "completed" and released == {"verdict": "bad", "count": 1 + 3 + 5, "ids": ["CR-1", "CR-3", "CR-5"], "summary": "Piece 1.\nPiece 3.\nPiece 5."})
line, words, trace = intake_reads(reply, rule_method, "rule")
check("...the case is partial, with the reason unusable, and the trace shows what the reader wrote and the combined answer",
      line["coverage"] == {"pieces": 5, "not_read": {"2": "unusable", "4": "unusable"}} and "I could not find a JSON answer" in trace
      and "THE COMBINED ANSWER" in trace and line["output"] == released)
check("...the same answers combine to the same result every time",
      all(box(rule_plan, (f / "bundles" / "case_a.md").read_text(), Model(rule_readers))["stage_results"]["output"][-1]["result"]
          == reply["stage_results"]["output"][-1]["result"] for _ in range(3)))
reply = box(rule_plan, (f / "bundles" / "case_a.md").read_text(), Model(lambda kind, n, prompt: "no answer here"))
check("...when no reader gave a usable answer the case ends with the fixed string",
      step_output(reply, "Combine", rule_plan) == "INVALID_CHUNKING: no reader returned a report" and reply["status"] == "blocked")

WIDE = {"type": "object", "additionalProperties": False, "required": ["v"],
        "properties": {"v": {"enum": ["ok", "bad", "unsure"]}, "n": {"type": "number"}, "flag": {"type": "boolean"},
                       "items": {"type": "array", "items": {"type": "string"}}, "text": {"type": ["string", "null"]}}}
def combined(rules, answers):
    """What combine.py makes of these answers (one per piece, in order) under these rules ({field: 'rule text'})."""
    parsed = chunking.read_rules({field: (text, 1) for field, text in rules.items()}, {**WIDE, "properties": {k: WIDE["properties"][k] for k in rules}})
    assert not isinstance(parsed, str), parsed
    step = chunking.step_code("combine.py", {"combine": parsed, "schema": WIDE})
    reports = [{"n": n, "where": "w", "status": "read", "report": json.dumps(a)} for n, a in enumerate(answers, 1)]
    return json.loads(chunking.run_step(step, step_2_output=json.dumps({"reports": reports})))
V = lambda *values: [{"v": v} for v in values]
check("any <value>: that value if at least one piece gave it, otherwise the value most pieces gave",
      combined({"v": "any bad"}, V("ok", "bad", "ok")) == {"v": "bad"} and combined({"v": "any bad"}, V("ok", "unsure", "ok")) == {"v": "ok"})
check("all <value>: that value only if every piece gave it, otherwise the most common of the other values",
      combined({"v": "all ok"}, V("ok", "ok")) == {"v": "ok"} and combined({"v": "all ok"}, V("ok", "bad", "unsure", "bad")) == {"v": "bad"})
check("majority: the value most pieces gave; a tie goes to the earliest of the tied pieces",
      combined({"v": "majority"}, V("ok", "bad", "bad")) == {"v": "bad"} and combined({"v": "majority"}, V("unsure", "bad", "bad", "unsure", "ok")) == {"v": "unsure"})
numbers_in = [{"v": "ok", "n": 2}, {"v": "ok", "n": 7.5}, {"v": "ok", "n": 1}]
check("sum, max and min of a number", [combined({"v": "first", "n": r}, numbers_in)["n"] for r in ("sum", "max", "min")] == [10.5, 7.5, 1])
check("join: for a list the items of all pieces in order, for a text the texts each on its own line; first: the first piece that has a value",
      combined({"v": "first", "items": "join", "text": "join"}, [{"v": "unsure", "items": ["a", "b"], "text": "one"}, {"v": "ok", "items": [], "text": None}, {"v": "bad", "items": ["c"], "text": "three"}])
      == {"v": "unsure", "items": ["a", "b", "c"], "text": "one\nthree"}
      and combined({"v": "first", "text": "first"}, [{"v": "ok", "text": None}, {"v": "ok", "text": "second"}])["text"] == "second")
check("a value after any is read as the field allows it: a word for a text, true for a boolean",
      combined({"v": "first", "flag": "any true"}, [{"v": "ok", "flag": False}, {"v": "ok", "flag": True}])["flag"] is True)
check("a field without a combine line is a mistake", says(RULE.replace("combine ids = join\n", ""))
      == "chunking.txt: no combine line for the field ids; recombine = rule needs one line for every field of the answer")
check("a combine line for a field the answer does not have", (says(RULE + "combine colour = first\n") or "").startswith(
      "chunking.txt line 9: combine colour = first: the answer has no field colour; its fields are verdict, count, ids, summary"))
check("sum on a text", says(RULE.replace("combine summary = join", "combine summary = sum")) == "chunking.txt line 8: combine summary = sum: sum stands on a number, and summary is not one")
check("join on a number", says(RULE.replace("combine count = sum", "combine count = join")) == "chunking.txt line 6: combine count = join: join stands on a list or a text, and count is neither")
check("a value after any that the field does not allow", says(RULE.replace("any bad", "any guilty"))
      == 'chunking.txt line 5: combine verdict = any guilty: guilty is not a value that verdict allows ("ok", "bad")')
check("a word that is not a rule, and any without a value",
      "sometimes is not a rule; the rules are any <value>, all <value>, majority, sum, max, min, join, first" in (says(RULE.replace("any bad", "sometimes")) or "")
      and (says(RULE.replace("any bad", "any")) or "").endswith("any needs a value, as in `any <value>`"))
check("the same combine line twice", says(RULE + "combine count = max\n") == "chunking.txt line 9: combine count is given twice (first on line 6)")
check("a combine line without recombine = rule is a mistake", says(MIX + "combine count = sum\n")
      == "chunking.txt line 5: combine belongs to recombine = rule, not to recombine = final reader")
check("the fit check refuses recombine = rule after a way to read that gives no answers, naming the line",
      says(RULE.replace("read = answer", "read = findings")) == "chunking.txt line 4: recombine = rule needs an answer per piece in the audit's own format; read = findings does not give that")
ANSWER_FINAL = "split = consecutive\npiece = 2000\nread = answer\nrecombine = final reader\n"
f = folder("answer-final", ANSWER_FINAL)
model = Model(lambda kind, n, prompt: ANSWER if kind == "final" else piece_answer(n))
reply = box(plan_for(f), (f / "bundles" / "case_a.md").read_text(), model)
check("read = answer with a final reader runs too: the final reader is given one answer per piece and told what they are",
      reply["status"] == "completed" and "Each reader answered for the events in its piece" in model.prompts("final")[0]
      and piece_answer(4) in model.prompts("final")[0])
long_instructions = INSTRUCTIONS + "More instructions. " * 1000
check("oversized fixed instructions cannot fit a reader or a final reader",
      "reader prompt" in (says(ANSWER_FINAL, model="tiny-20k", instructions=long_instructions) or "")
      and "fixed final prompt" in (says(MIX, model="tiny-20k", instructions=long_instructions) or ""))

# ======================================================================================
# The group chat (spec 6.4, 10.2)
# ======================================================================================
CHAT = "split = files\nread = findings\nrecombine = discussion\n"
THREE = {"1-runs.md": "RUN R-9 used model version 6 for the March training run.\n",
         "2-approvals.md": "APPROVAL-77: model version 6 approved by the review board on 2026-03-02.\nOther routine notes.\n",
         "3-schedule.md": "Scheduler: RUN R-9 started 2026-03-01 and ended 2026-03-04.\n"}
QUESTION = "did anyone see an approval for version 6?"

def nick(kind, n, prompt):
    """Nick's example. A asks; B, shown the question beside its own piece, finds the approval it had no reason
    to report; C, shown B's date beside its own piece, checks when the run started."""
    if kind == "final":
        return ANSWER
    if kind == "reader":
        return {1: "RUN R-9 used version 6. OPEN QUESTION: " + QUESTION, 2: "Nothing relevant in this piece.", 3: "RUN R-9 is in the schedule."}[n]
    if n == 2 and QUESTION in prompt and "APPROVAL-77" in prompt and "Reader of piece 2:" not in prompt:
        return "Yes. APPROVAL-77 approves version 6, dated 2026-03-02."
    if n == 3 and "dated 2026-03-02" in prompt and "Reader of piece 3:" not in prompt:
        return "RUN R-9 started 2026-03-01, one day before that approval."
    return "NOTHING"

f = folder("chat", CHAT, cases={"case_a": THREE})
err, chat_method, texts, numbers = bi.chunking_of(f, "small-40k", BUDGET)
chat_plan = plan_for(f)
chat_data = bi.case_data(f, "case_a", chat_method)[1]
model = Model(nick)
reply = box(chat_plan, chat_data, model)
talk = json.loads(step_output(reply, "Discussion", chat_plan))
check("with no rounds line the limit is 10, and the dry run counts a call per piece for every round",
      err is None and chat_method["rounds"] == 10 and numbers["calls"] == 1 + 3 + 3 * 10 + 1)
check("a chat plan has the Discussion step between the Readers and the Final Reader, and the filter reads step 4",
      [st["title"] for st in yaml.safe_load(chat_plan)["steps"]] == ["Request Scope Check", "Split", "Readers", "Discussion", "Final Reader", "Egress Filter"]
      and "str(step_4_output)" in yaml.safe_load(chat_plan)["steps"][5]["code"] and yaml.safe_load(chat_plan)["steps"][3]["inputs"] == ["ask"])
check("Nick's example: in round 1 reader B is shown A's question beside its own piece and answers with the fact and the date",
      talk["rounds"][0] == [{"n": 1, "status": "nothing", "said": None},
                            {"n": 2, "status": "said", "said": "Yes. APPROVAL-77 approves version 6, dated 2026-03-02."},
                            {"n": 3, "status": "nothing", "said": None}])
check("...in round 2 reader C is shown B's date beside its own piece and replies with a new finding",
      {"n": 3, "status": "said", "said": "RUN R-9 started 2026-03-01, one day before that approval."} in talk["rounds"][1])
final = model.prompts("final")[0]
check("...and the final reader is given C's finding, under round 2, after the reports",
      "--- Round 2 ---\n\nReader of piece 3:\nRUN R-9 started 2026-03-01, one day before that approval." in final
      and final.index("=== REPORT 3 of 3") < final.index("WHAT THE READERS THEN SAID TO EACH OTHER") < final.index("--- Round 1 ---")
      and "Reader of piece 2:\nYes. APPROVAL-77" in final and reply["status"] == "completed")
check("the chat ends as quiet when every reader still taking part has replied NOTHING to the chat as it stands",
      talk["ended"] == "quiet" and len(talk["rounds"]) == 3 and all(t["status"] == "nothing" for t in talk["rounds"][2]) and len(talk["rounds"][2]) == 3)
check("the readers of a round do not see each other's messages of the same round",
      all("dated 2026-03-02" not in p for p in model.prompts("turn") if "(Nothing has been said yet. This is the first round.)" in p)
      and sum("(Nothing has been said yet. This is the first round.)" in p for p in model.prompts("turn")) == 3)
first, turn = model.prompts("reader", 2)[0], model.prompts("turn", 2)[0]
end_of_piece = first.index("END OF YOUR PIECE") + len("END OF YOUR PIECE\n")
check("for one piece, the prompt of its first reading and of its discussion turn are the same from the first character to the end of the piece",
      first[:end_of_piece] == turn[:end_of_piece] and THREE["2-approvals.md"] in turn and THREE["1-runs.md"] not in turn)
line, words, trace = intake_reads(reply, chat_method, "chat")
check("the records say how the chat went: rounds, messages, how it ended",
      line["chat"] == {"rounds": 3, "messages": 2, "ended": "quiet"} and words == "all 3 pieces read; chat 3 rounds, 2 messages, went quiet")
check("the trace file holds the whole chat: every round, every message with its piece, every NOTHING",
      all(text in trace for text in ("THE GROUP CHAT: 3 rounds, 2 messages; ended quiet", "--- round 1 (asked: piece 1, piece 2, piece 3) ---",
                                     "piece 2 said:\nYes. APPROVAL-77 approves version 6, dated 2026-03-02.", "piece 1: NOTHING",
                                     "piece 3 said:\nRUN R-9 started 2026-03-01", "THE FINAL READER'S REPLY")))

(on_model, on_line, on_words, on_trace), (off_model, off_line, off_words, off_trace) = twice(chat_plan, chat_data, nick, chat_method)
by_round = lambda m: sorted((k, n, p) for k, n, p in m.calls)
check("view on and off, with the chat: the model was sent the same prompts both times, compared by piece and by round",
      by_round(on_model) == by_round(off_model) and len(on_model.calls) == 3 + 9 + 1)
check("...the grader's line holds the same answer; with the view on the chat is recorded and traced, with it off both fields are null and nothing is written",
      (on_line["output"], on_line["raw"]) == (off_line["output"], off_line["raw"]) and on_line["chat"]["rounds"] == 3 and "THE GROUP CHAT" in on_trace
      and off_line["chat"] is None and off_line["coverage"] is None and off_trace is None and off_line["error"] is None)

talker = lambda kind, n, prompt: ANSWER if kind == "final" else ("A report." if kind == "reader" else f"Piece {n} has one more thing to say.")
f3 = folder("chat-3", CHAT + "rounds = 3\n", cases={"case_a": THREE})
model = Model(talker)
talk = json.loads(step_output(box(plan_for(f3), chat_data, model), "Discussion", chat_plan))
check("the chat ends as limit after `rounds` rounds and never runs more", talk["ended"] == "limit" and len(talk["rounds"]) == 3 and len(model.prompts("turn")) == 9)
model = Model(talker)
talk = json.loads(step_output(box(chat_plan, chat_data, model), "Discussion", chat_plan))
check("...which is 10 rounds when the folder does not say", talk["ended"] == "limit" and len(talk["rounds"]) == 10)
check("rounds must be a whole number from 1 to 50", says(CHAT + "rounds = 0\n", cases={"case_a": THREE}) == "chunking.txt line 4: rounds = 0 must be a whole number, from 1 to 50"
      and says(MIX + "rounds = 3\n") == "chunking.txt line 5: rounds belongs to recombine = discussion, not to recombine = final reader")

def one_fails(kind, n, prompt):
    if kind != "turn":
        return ANSWER if kind == "final" else "A report."
    return ("", "failed") if n == 2 and "could not take its turn" not in prompt else "NOTHING"
model = Model(one_fails)
reply = box(chat_plan, chat_data, model)
talk = json.loads(step_output(reply, "Discussion", chat_plan))
check("a round in which nobody said anything but one reader's call failed is not quiet; in the next round only that reader is asked again",
      [[(t["n"], t["status"]) for t in turns] for turns in talk["rounds"]] == [[(1, "nothing"), (2, "failed"), (3, "nothing")], [(2, "nothing")]]
      and talk["ended"] == "quiet")
check("...and the final reader is told that the reader could not take its turn, which is not shown as nothing to add",
      "The reader of piece 2 could not take its turn in this round." in model.prompts("final")[0]
      and "did not look. It does not mean that it had nothing to add." in model.prompts("final")[0])

def kinds(kind, n, prompt):
    if kind != "turn":
        return ANSWER if kind == "final" else "A report."
    first_round = "(Nothing has been said yet. This is the first round.)" in prompt
    return {1: "NOTHING.", 2: ("", "budget"), 3: ("", "failed")}[n] if first_round else "NOTHING"
model = Model(kinds)
reply = box(chat_plan, chat_data, model)
talk = json.loads(step_output(reply, "Discussion", chat_plan))
final = model.prompts("final")[0]
check("a reply of NOTHING, a turn that ran out of budget and a turn that failed get different statuses",
      [(t["n"], t["status"]) for t in talk["rounds"][0]] == [(1, "nothing"), (2, "out of budget"), (3, "failed")])
check("...the first is not shown to the final reader; the others are, as missed turns",
      "The reader of piece 2 could not take its turn in this round.\n\nThe reader of piece 3 could not take its turn in this round." in final
      and "piece 1 could not" not in final and "Reader of piece 1" not in final)
line, words, trace = intake_reads(reply, chat_method, "chat-missed")
check("...and the trace gives the reason for each missed turn", "piece 2: missed its turn (out of budget)" in trace and "piece 3: missed its turn (failed)" in trace
      and line["coverage"]["not_read"] == {})

def b_failed(kind, n, prompt):
    return ("", "failed") if (kind, n) == ("reader", 2) else nick(kind, n, prompt)
model = Model(b_failed)
reply = box(chat_plan, chat_data, model)
check("a reader whose first reading failed is given no turn, and its piece stays not read",
      model.prompts("turn", 2) == [] and len(model.prompts("turn", 1)) >= 1 and "Not read: piece 2." in model.prompts("final")[0]
      and intake_reads(reply, chat_method, "chat-b-failed")[0]["coverage"]["not_read"] == {"2": "failed"})
model = Model(lambda kind, n, prompt: ("", "failed"))
reply = box(chat_plan, chat_data, model)
check("when every reader failed, the Discussion makes no call and has no round, and the case ends with the fixed string",
      json.loads(step_output(reply, "Discussion", chat_plan))["rounds"] == [] and model.prompts("turn") == [] and model.prompts("final") == []
      and step_output(reply, "Final Reader", chat_plan) == "INVALID_CHUNKING: no reader returned a report")
names = {"SETTINGS_TEXT": json.dumps(chunking.settings(chat_method, 40000, BUDGET, texts)), "step_1_output": "[]", "step_2_output": "INVALID_CHUNKING: step failed", "ask": model}
check("with a failed Readers output before it, the Discussion makes no call",
      chunking.run_step(chunking.step_code("discuss.py", json.loads(names["SETTINGS_TEXT"])), **names) == "INVALID_CHUNKING: step failed" and model.prompts("turn") == [])

# The chat and the room: a window of 20,000 tokens leaves a prompt 18,800 bytes.
wordy = lambda size: (lambda kind, n, prompt: ANSWER if kind == "final" else ("A report." if kind == "reader" else f"Piece {n}: " + "more to say. " * (size // 13)))
tiny_chat = plan_for(f, "tiny-20k")
model = Model(wordy(1300))
reply = box(tiny_chat, chat_data, model)
talk = json.loads(step_output(reply, "Discussion", tiny_chat))
check("the chat ends as full when the reports and the chat leave the final reader less room than one more round is asked to take",
      talk["ended"] == "full" and 1 <= len(talk["rounds"]) < 10 and reply["status"] == "completed" and len(model.prompts("final")) == 1)
model = Model(wordy(7000))
reply = box(tiny_chat, chat_data, model)
talk = json.loads(step_output(reply, "Discussion", tiny_chat))
line, words, trace = intake_reads(reply, chat_method, "chat-overfull")
check("when the readers wrote far more than asked in the last round before a full ending, the case ends 'too large for the final reader', with no final call",
      talk["ended"] == "full" and step_output(reply, "Final Reader", tiny_chat) == "INVALID_CHUNKING: too large for the final reader"
      and model.prompts("final") == [] and line["error"] == "blocked: INVALID_CHUNKING: too large for the final reader")
check("...and the Discussion output, the records and the trace still hold the whole chat",
      sum(t["status"] == "said" for turns in talk["rounds"] for t in turns) == 3 and line["chat"]["ended"] == "full" and "more to say." in trace)
big_piece = {"1-big.md": "a long record line\n" * 600, "2-small.md": "a short record\n", "3-small.md": "another short record\n"}
fb = folder("chat-big", CHAT, cases={"case_a": big_piece})
model = Model(wordy(2500))
reply = box(plan_for(fb, "tiny-20k"), bi.case_data(fb, "case_a", chat_method)[1], model)
talk = json.loads(step_output(reply, "Discussion", chat_plan))
turns_of_1 = [t["status"] for turns in talk["rounds"] for t in turns if t["n"] == 1]
check("a reader whose turn no longer passes the size rule misses the turn with the reason too large and is never asked again",
      "too large" in turns_of_1 and turns_of_1[turns_of_1.index("too large") + 1:] == []
      and "The reader of piece 1 could not take its turn in this round." in discussion_shown(talk))

fh = folder("chat-hidden", "split = files\nread = own task\nagreement = hidden\nrecombine = discussion\n", cases={"case_a": THREE}, files={"reader_task.txt": TASK})
model = Model(nick)
box(plan_for(fh), chat_data, model)
check("agreement = hidden: no discussion turn holds the agreement, and the final reader's prompt still does",
      len(model.prompts("turn")) >= 3 and all("CLAIM" not in p for p in model.prompts("turn") + model.prompts("reader")) and model.prompts("final")[0].startswith(AGREEMENT))
t = chunking.totals([{**made_line("m1", {"pieces": 3, "not_read": {}}), "chat": {"rounds": 3, "messages": 2, "ended": "quiet"}},
                     {**made_line("m1", {"pieces": 3, "not_read": {}}), "chat": {"rounds": 10, "messages": 30, "ended": "limit"}},
                     {**made_line("m1", {"pieces": 3, "not_read": {}}, error="blocked: INVALID_CHUNKING: too large for the final reader"), "chat": {"rounds": 2, "messages": 6, "ended": "full"}},
                     made_line("m1", None)])
check("the batch totals count the chats, how each ended, and the rounds and messages in all",
      t["chats"] == {"chats": 3, "quiet": 1, "limit": 1, "full": 1, "rounds": 15, "messages": 38}
      and "chats: 3; 1 went quiet, 1 reached the limit, 1 were full; 15 rounds and 38 messages in all" in chunking.totals_words(t))

# ======================================================================================
# A second try for a failed call (spec 5.1, 10.2: retries)
# ======================================================================================
f = folder("retries", MIX + "retries = 1\n", cases={"case_a": paragraphs(20)})
err, retry_method, texts, numbers = bi.chunking_of(f, "small-40k", BUDGET)
retry_plan = plan_for(f)
asked = {}
def flaky(kind, n, prompt):
    asked[(kind, n)] = asked.get((kind, n), 0) + 1
    if kind == "final":
        return ANSWER if asked[(kind, n)] > 1 else ("", "budget")
    if n == 2:
        return f"Report of piece {n}." if asked[(kind, n)] > 1 else ("", "failed")     # fails once, then answers
    if n == 3:
        return ("", "budget")                                                            # fails every time
    return f"Report of piece {n}."
model = Model(flaky)
reply = box(retry_plan, (f / "bundles" / "case_a.md").read_text(), model)
reports = {r["n"]: r for r in json.loads(step_output(reply, "Readers", retry_plan))["reports"]}
check("retries = 1: a call that fails once and then answers is made twice and gives its report, and its entry says two tries",
      asked[("reader", 2)] == 2 and (reports[2]["status"], reports[2]["report"], reports[2]["tries"]) == ("read", "Report of piece 2.", 2))
check("...a call that fails twice is not made a third time", asked[("reader", 3)] == 2 and (reports[3]["status"], reports[3]["tries"]) == ("out of budget", 2))
check("...a call that answers at once is made once, and its entry says nothing about tries", asked[("reader", 1)] == 1 and "tries" not in reports[1])
check("...the final reader's call is tried again too, and the case completes", asked[("final", None)] == 2 and reply["status"] == "completed")
check("...the dry run counts the second tries, and the trace says how many times a call was made",
      numbers["calls"] == 1 + (5 + 1) * 2 and "piece 3 not read: out of budget, the call was made 2 times" in intake_reads(reply, retry_method, "retries")[2])
counting = Model()
check("a prompt that is too large is not tried again: no call is made for it at all",
      chunking.common["call"]({**S, "retries": 3}, counting, "x" * 30000) == (None, "too large", 0) and counting.calls == [])
asked.clear()
model = Model(flaky)
box(plan, data, model)
check("with no retries line no call is made twice", max(asked.values()) == 1)
check("retries must be a whole number from 0 to 3, and belongs to every mix",
      says(MIX + "retries = 4\n") == "chunking.txt line 5: retries = 4 must be a whole number, from 0 to 3" and says(RULE + "retries = 2\n") is None)

# ======================================================================================
# Passages and summary (spec 6.3, the setting keep)
# ======================================================================================
PASSAGES = "split = consecutive\npiece = 2000\nread = passages\nrecombine = final reader\n"
source = "### REC-0001\nThe board approved model version 6\n    on 2026-03-02, after review.\n\n" + paragraphs(8, start=2)
f = folder("passages", PASSAGES + "keep = 0.25\n", cases={"case_a": source})
def copier(kind, n, prompt):
    if kind == "final":
        return ANSWER
    if n == 1:
        return ("The board approved model version 6 on 2026-03-02, after review.\n---\n"
                "The board rejected model version 6.\n\n---\n### REC-0002")
    return "Nothing relevant in this piece."
model = Model(copier)
reply = box(plan_for(f), source, model)
report = model.prompts("final")[0].split("=== REPORT 2")[0]
check("passages: a passage that is in the piece is marked as found, also when its line breaks differ",
      "The board approved model version 6 on 2026-03-02, after review.\n[found word for word in the piece]" in report
      and "### REC-0002\n[found word for word in the piece]" in report)
check("...one that is not in the piece is marked as not found, and nothing is removed",
      "The board rejected model version 6.\n[NOT found word for word in the piece]" in report and report.count("---") == 2)
check("...the marks reach the final reader, who is told what they are; a reader with nothing to copy is left as it is",
      "[NOT found word for word in the piece]" in model.prompts("final")[0] and "Under each passage the audit software says" in model.prompts("final")[0]
      and model.prompts("final")[0].count("Nothing relevant in this piece.") >= 1 and "Nothing relevant in this piece.\n[" not in model.prompts("final")[0])
check("...the readers are asked for the share the folder gives", all("Copy at most about 25 percent of your piece." in p for p in model.prompts("reader")))
f = folder("summary", PASSAGES.replace("passages", "summary"))
model = Model()
reply = box(plan_for(f), (f / "bundles" / "case_a.md").read_text(), model)
check("summary: the readers are asked to retell the whole piece in the default share, and the final reader is told it sees retellings",
      all("Use about 10 percent of the length of your piece." in p and "Cover the whole piece" in p for p in model.prompts("reader"))
      and "Each reader retold its piece in fewer words." in model.prompts("final")[0] and reply["status"] == "completed")
check("keep must be a number above 0 and below 1, and belongs to passages and summary only",
      says(PASSAGES + "keep = 1\n") == "chunking.txt line 5: keep = 1 must be a number above 0 and below 1"
      and says(PASSAGES + "keep = lots\n") == "chunking.txt line 5: keep = lots must be a number above 0 and below 1"
      and says(MIX + "keep = 0.2\n") == "chunking.txt line 5: keep belongs to read = passages and read = summary, not to read = findings")
err, m, texts, numbers = bi.chunking_of(folder("summary-big", PASSAGES.replace("passages", "summary") + "keep = 0.9\n", cases={"case_a": paragraphs(60)}), "tiny-20k", BUDGET)
check("the warning's estimate for passages and summary is the share keep of each piece", err is None and numbers["warning"] is not None
      and bi.chunking_of(folder("summary-small", PASSAGES.replace("passages", "summary") + "keep = 0.05\n", cases={"case_a": paragraphs(60)}), "tiny-20k", BUDGET)[3]["warning"] is None)

# ======================================================================================
# A file that every reader is given (spec 5.1, 6.2: shared, with split = files)
# ======================================================================================
SHARED = FILES + "shared = 00-policy.md\n"
POLICY = "POLICY: every change needs an approved change request. " + TRICKY + "\n"
with_policy = {"00-policy.md": POLICY, "01-a.md": "the first piece\n", "02-b.md": "the second piece\n"}
f = folder("shared", SHARED, cases={"case_a": with_policy})
err, shared_method, texts, numbers = bi.chunking_of(f, "small-40k", BUDGET)
model = Model()
shared_plan = plan_for(f)
reply = box(shared_plan, bi.case_data(f, "case_a", shared_method)[1], model)
check("shared: the named file is not a piece: two pieces, two readers, each told there are two",
      err is None and numbers["pieces_max"] == 2 and len(model.prompts("reader")) == 2 and "piece 1 of\n2 (file 01-a.md)" in model.prompts("reader", 1)[0]
      and [r["where"] for r in json.loads(step_output(reply, "Readers", shared_plan))["reports"]] == ["file 01-a.md", "file 02-b.md"])
check("...and it is in every reader's prompt, word for word, under a heading that says every reader has it, before the piece",
      all("\nMATERIAL THAT EVERY READER IS GIVEN (file 00-policy.md)\n\n==== 00-policy.md ====\n" + POLICY + "\n\nYOUR PIECE OF THE RECORDS\n" in p for p in model.prompts("reader"))
      and "POLICY:" in model.prompts("final")[0] and reply["status"] == "completed")
check("...the trace names it apart from the pieces", "given to every reader beside its piece: file 00-policy.md" in intake_reads(reply, shared_method, "shared")[2])
check("a case without the shared file is a mistake", says(SHARED, cases={"case_a": with_policy, "case_b": {"01-a.md": "x\n"}})
      == "case_b: bundles/case_b/ has no file 00-policy.md, which chunking.txt names as the file every reader is given (shared)")
check("a case that holds only the shared file is a mistake", (says(SHARED, cases={"case_a": {"00-policy.md": POLICY}}) or "").startswith(
      "case_a: bundles/case_a/ needs at least one ordinary"))
heavy = {**with_policy, "00-policy.md": "a long policy line\n" * 1100}
check("the size rule counts the shared file: pieces that pass alone are refused when the shared file pushes a prompt over",
      "tiny-20k: reader prompt" in (says(SHARED, model="tiny-20k", cases={"case_a": heavy}) or "")
      and says(FILES, model="tiny-20k", cases={"case_a": {k: v for k, v in with_policy.items() if k != "00-policy.md"}}) is None)
check("shared belongs to split = files", says(MIX + "shared = policy.md\n") == "chunking.txt line 5: shared belongs to split = files, not to split = consecutive")
fc = folder("shared-chat", SHARED.replace("final reader", "discussion"), cases={"case_a": with_policy})
model = Model(lambda kind, n, prompt: ANSWER if kind == "final" else ("A report." if kind == "reader" else "NOTHING"))
box(plan_for(fc), bi.case_data(fc, "case_a", shared_method)[1], model)
check("in a group chat every turn has the shared file too", len(model.prompts("turn")) == 2 and all("MATERIAL THAT EVERY READER IS GIVEN (file 00-policy.md)" in p for p in model.prompts("turn")))

# ======================================================================================
# Overlap and boundary in the file and in the plan (spec 5.1)
# ======================================================================================
check("overlap must be a whole number from 0 to half of piece", says(MIX + "overlap = 1001\n") == "chunking.txt line 5: overlap = 1001 must be a whole number from 0 to half of piece (1000)"
      and says(MIX + "overlap = 1000\n") is None and says(FILES + "overlap = 10\n", cases={"case_a": CASE}) is None
      and says(FILES + "boundary = ###\n", cases={"case_a": CASE}) is None)
f = folder("overlap", MIX + 'overlap = 400\nboundary = "### "\n', cases={"case_a": records})
model = Model()
reply = box(plan_for(f), records, model)
check("a plan with overlap and boundary carries both into the box, and the readers hold the overlapping pieces",
      settings_in(yaml.safe_load(plan_for(f))["steps"][1])["overlap"] == 400 and settings_in(yaml.safe_load(plan_for(f))["steps"][1])["boundary"] == "### "
      and reply["status"] == "completed" and len(model.prompts("reader")) == len(pieces_of(records, 2000, overlap=400, boundary="### ")))

# ======================================================================================
# Running notes (spec 6.3, 7.4, 10.2: read = notes)
# ======================================================================================
NOTES = "split = consecutive\npiece = 2000\nread = notes\nrecombine = final reader\n"
f = folder("notes", NOTES, cases={"case_a": paragraphs(20)})
err, notes_method, texts, numbers = bi.chunking_of(f, "small-40k", BUDGET)
notes_plan = plan_for(f)
def note_taker(kind, n, prompt):
    if kind == "final":
        return ANSWER
    if n == 3:
        return ("", "failed")
    before = re.search(r"notes as they stand before your piece:\n\n(.*)\n\nYOUR TASK", prompt, re.S).group(1)
    return (before + "\n" if not before.startswith("(There are no notes yet") else "") + f"Note from piece {n}."
model = Model(note_taker)
reply = box(notes_plan, (f / "bundles" / "case_a.md").read_text(), model)
reports = json.loads(step_output(reply, "Readers", notes_plan))["reports"]
check("notes: the calls are made one after another, in the order of the pieces", [n for k, n, p in model.calls if k == "reader"] == [1, 2, 3, 4, 5] and model.most_open == 1)
check("...the first reader is told there are no notes yet, and each later prompt holds the notes of the call before",
      "(There are no notes yet. You are the first reader.)" in model.prompts("reader", 1)[0]
      and "before your piece:\n\nNote from piece 1.\n\nYOUR TASK" in model.prompts("reader", 2)[0]
      and "before your piece:\n\nNote from piece 1.\nNote from piece 2.\n\nYOUR TASK" in model.prompts("reader", 3)[0])
check("...a failed call passes the notes on unchanged, and its piece is not read",
      "before your piece:\n\nNote from piece 1.\nNote from piece 2.\n\nYOUR TASK" in model.prompts("reader", 4)[0]
      and (reports[2]["status"], reports[2]["report"]) == ("failed", None))
check("...every revision of the notes is in the output", [r["report"] for r in reports] == [
      "Note from piece 1.", "Note from piece 1.\nNote from piece 2.", None, "Note from piece 1.\nNote from piece 2.\nNote from piece 4.",
      "Note from piece 1.\nNote from piece 2.\nNote from piece 4.\nNote from piece 5."])
final = model.prompts("final")[0]
check("...the final reader is given the notes after the last piece, once, with the first line naming the piece not read",
      "5 pieces. 4 were read. Not read: piece 3.\n\n=== THE NOTES AFTER THE LAST PIECE ===\nNote from piece 1.\nNote from piece 2.\nNote from piece 4.\nNote from piece 5.\n" in final
      and final.count("Note from piece 1.") == 1 and "The readers worked in order and kept one set of notes" in final and reply["status"] == "completed")
line, words, trace = intake_reads(reply, notes_method, "notes")
check("...the case is partial and the trace keeps every revision",
      line["coverage"]["not_read"] == {"3": "failed"} and trace.count("Note from piece 1.") == 4 and "each entry is the notes as that reader rewrote them" in trace)
def long_notes(kind, n, prompt):
    return ANSWER if kind == "final" else ("Short notes." if n != 2 else "A very long note. " * 1100)
model = Model(long_notes)
reply = box(plan_for(f, "tiny-20k"), (f / "bundles" / "case_a.md").read_text(), model)
reports = json.loads(step_output(reply, "Readers", notes_plan))["reports"]
check("notes too long for the next reader make that piece not read, with the reason too large, and no call is made for it",
      reports[2]["status"] == "too large" and model.prompts("reader", 3) == [])
fd = folder("notes-chat", NOTES.replace("final reader", "discussion") + "rounds = 2\n", cases={"case_a": paragraphs(12)})
model = Model(lambda kind, n, prompt: ANSWER if kind == "final" else ("NOTHING" if kind == "turn" else f"Notes up to piece {n}."))
reply = box(plan_for(fd), (fd / "bundles" / "case_a.md").read_text(), model)
check("a discussion after notes runs: each reader is given its piece and the final notes",
      reply["status"] == "completed" and len(model.prompts("turn")) == 3
      and all("=== THE NOTES AFTER THE LAST PIECE ===\nNotes up to piece 3." in p and "Notes up to piece 1." not in p for p in model.prompts("turn")))

# ======================================================================================
# Interleaved pieces in the file and in the plan, and every mix the table allows (spec 6.2, 6.5)
# ======================================================================================
INTER = "split = interleaved\npiece = 2000\nread = findings\nrecombine = final reader\n"
f = folder("interleaved", INTER, cases={"case_a": paragraphs(30)})
model = Model()
reply = box(plan_for(f), (f / "bundles" / "case_a.md").read_text(), model)
check("interleaved: every reader is told that its piece holds parts from all over the records and that marker lines are not records",
      reply["status"] == "completed" and len(model.prompts("reader")) == len(interleaved_of(paragraphs(30), 2000))
      and all("- Your piece holds parts from all over the records, not one stretch of them." in p and "[source lines " in p for p in model.prompts("reader")))
check("...and a reader of consecutive pieces is told nothing of the kind", "holds parts from all over" not in chunking.common["reader_prompt"](S, {"n": 1, "where": "w", "text": "t"}, 1))
check("the fit check refuses read = notes after split = interleaved, naming the line",
      says(INTER.replace("findings", "notes")) == "chunking.txt line 3: read = notes needs the pieces in order; split = interleaved does not give that")
refused = set()
for sp in chunking.OPTIONS["split"]:
    for rd in chunking.OPTIONS["read"]:
        for rc in chunking.OPTIONS["recombine"]:
            lines = f"split = {sp}\n" + ("" if sp == "files" else "piece = 2000\n") + f"read = {rd}\nrecombine = {rc}\n"
            lines += "".join(f"combine {field} = first\n" for field in SCHEMA["properties"]) if rc == "rule" else ""
            said = says(lines, cases={"case_a": CASE} if sp == "files" else None, files={"reader_task.txt": TASK} if rd == "own task" else None)
            if said:
                refused.add((sp, rd, rc))
                assert "does not give that" in said, said
expected = ({("interleaved", "notes", rc) for rc in chunking.OPTIONS["recombine"]}
            | {(sp, "notes", "hierarchical") for sp in chunking.OPTIONS["split"]}
            | {(sp, rd, "rule") for sp in chunking.OPTIONS["split"] for rd in chunking.OPTIONS["read"] if rd != "answer"})
check(f"of all {len(chunking.OPTIONS['split']) * len(chunking.OPTIONS['read']) * len(chunking.OPTIONS['recombine'])} mixes the table allows, only incompatible notes and rule mixes are refused",
      refused == expected and len(chunking.OPTIONS["split"]) == 3 and len(chunking.OPTIONS["read"]) == 7 and len(chunking.OPTIONS["recombine"]) == 4)

# ======================================================================================
# The plan (spec 9.1, 12.5)
# ======================================================================================
fixture = json.loads((HERE / "chunk" / "one_pass_plan_fixture.json").read_text(encoding="utf-8"))
template = (HERE / "plan_bench.yaml").read_text(encoding="utf-8")
same = [yaml.safe_load(bi.fill_plan(template, c["args"]["name"], c["args"]["model"], fixture["agreement"], fixture["output_instructions"],
                                    fixture["schema"], **{k: v for k, v in c["args"].items() if k not in ("name", "model")})) == c["plan"]
        for c in fixture["plans"]]
check("without chunking.txt the filled plan equals, in every field, the plan the intake filled before chunking existed", same == [True, True])
steps = yaml.safe_load(tricky_plan)["steps"]
check("a chunked plan parses and has the steps in order: scope check, Split, Readers, Final Reader, egress filter",
      [s["title"] for s in steps] == ["Request Scope Check", "Split", "Readers", "Final Reader", "Egress Filter"]
      and [s["stage"] for s in steps] == ["input", "query", "query", "query", "output"])
check("the scope check is still the ordinary model step, and the filter reads the final reader's step",
      steps[0]["type"] == "run_llm" and steps[0] == yaml.safe_load(bi.fill_plan(template, "check", "small-40k", "a", "b", "{}"))["steps"][0]
      and "str(step_3_output)" in steps[4]["code"])
check("every Python step compiles; the steps that call the model list ask and name the model with the run's settings; Split does not",
      all(compile(s["code"], s["title"], "exec") for s in steps[1:])
      and all(s["inputs"] == ["ask"] and s["model"] == "small-40k" and s["max_tokens"] == BUDGET and s["reasoning"] is True for s in steps[2:4])
      and "inputs" not in steps[1] and steps[1].get("model") is None)
check("the agreement, the hints and the output instructions are in the plan word for word, with the piece size, the window and the budget",
      all(settings_in(s)["agreement"] == AGREEMENT + "Agreement " + TRICKY + "\n" and settings_in(s)["hints"] == "Hints " + TRICKY + "\n"
          and settings_in(s)["output_instructions"] == INSTRUCTIONS + "Instructions " + TRICKY + "\n"
          and (settings_in(s)["piece"], settings_in(s)["window"], settings_in(s)["max_tokens"], settings_in(s)["at_once"]) == (2000, 40000, BUDGET, 4)
          for s in steps[1:4]))
check("the plan's summary says the export is cut into pieces and answered by a final reader",
      "cuts the export into pieces" in yaml.safe_load(tricky_plan)["summary"] and "final reader" in yaml.safe_load(tricky_plan)["summary"])
check("a one-pass plan handed to the guard of a chunked folder stops the intake; a chunked plan passes",
      "refusing to run it in one pass" in chunking.guard(bi.fill_plan(template, "check", "small-40k", "a", "b", "{}")) and chunking.guard(tricky_plan) is None)

# ======================================================================================
# The view on and off (spec 10.3, 11.4): the same audit, with and without the step outputs
# ======================================================================================
(on_model, on_line, on_words, on_trace), (off_model, off_line, off_words, off_trace) = twice(plan, data, some_fail, method)
check("view on and off: the model was sent the same prompts both times", sorted(on_model.calls) == sorted(off_model.calls))
check("...the line for the grader holds the same output and raw both times",
      (on_line["output"], on_line["raw"], on_line["error"]) == (off_line["output"], off_line["raw"], off_line["error"]) and on_line["output"] is not None)
check("...with every output visible the coverage is filled and the trace file is written", on_line["coverage"]["pieces"] == count and on_trace)
check("...with only the output stage visible the coverage and chat are null, no trace file is written, and the case is not failed",
      off_line["coverage"] is None and off_line["chat"] is None and off_trace is None and off_line["error"] is None and off_words == "coverage unknown")
reply = box(plan, data, Model(some_fail))
reply["stage_results"]["query"][1]["result"] = "this is not what the Readers step gives"
line, words, trace = intake_reads(reply, method, "unreadable")
check("a readers' output that is there but cannot be read gives coverage null and the words coverage unknown, and the answer stays",
      line["coverage"] is None and words == "coverage unknown" and line["output"] == json.loads(ANSWER))
hidden = box(plan, data, Model(all_fail), only_output=True)
check("a failed chunked case whose outputs are hidden reads 'stage query failed'", intake_reads(hidden, method, "hidden-failed")[0]["error"] == "blocked: stage query failed")

# ======================================================================================
# The records (spec 10.3)
# ======================================================================================
batch = [made_line("m1", {"pieces": 10, "not_read": {}}),
         made_line("m1", {"pieces": 10, "not_read": {"3": "out of budget", "4": "too large", "9": "unusable"}}),
         made_line("m2", {"pieces": 10, "not_read": {"1": "failed"}}),
         made_line("m2", {"pieces": 4, "not_read": {"1": "failed", "2": "failed", "3": "out of budget", "4": "failed"}}, error="blocked: INVALID_CHUNKING: no reader returned a report"),
         made_line("m2", None)]
t = chunking.totals(batch)
check("the counters of batch.json add up over complete, partial and failed cases, and count a piece that was too large apart from a failed call",
      t["partial"] == 2 and t["partial_by_model"] == {"m1": 1, "m2": 1}
      and t["readers"] == {"pieces": 34, "read": 26, "out_of_budget": 2, "failed": 4, "too_large": 1, "unusable": 1})
check("a case of unknown coverage is left out of the counters and counted under coverage_unknown", t["coverage_unknown"] == 1)
t = chunking.totals([made_line("m1", None), made_line("m1", None, error="blocked: stage query failed")])
check("with no case of known coverage the counters are null, not zero", t["readers"] is None and t["coverage_unknown"] == 1 and t["partial"] == 0)

# ======================================================================================
# Multi-file input, sizing and shared references (December 11 specification).
# ======================================================================================
auto = MIX.replace("piece = 2000\n", "")
huge = {"c": "x" * 120000}
for size in ("", "piece = auto\n", "piece = 150000\n", "piece = 150001\n"):
    f = folder("models", auto + size, cases=huge)
    method = chunking.read_method(f)
    err, counts = chunking.check_sizes(method, huge, {"gemma4-31b": 500000, "unknown": 500000}, BUDGET, TEXTS)
    expected = 2 if "150001" in size else 1 if "150000" in size else 0
    check(f"per-model defaults and warning count for {size.strip() or 'omission'}",
          err is None and counts["pieces_min"] == 1 and counts["pieces_max"] == (1 if expected else 2)
          and (counts["warning"] or "").count("WARNING") == expected and counts["calls"] == (6 if expected else 7))
check("the signed plan resolves the model default",
      settings_in(yaml.safe_load(plan_for(folder("auto", auto), "gemma4-31b"))["steps"][1])["piece"] == 150000)
for wrong in ("strict = yes", "buffer = -1", "buffer = 100", "buffer = 1.5", "final_shared = sometimes"):
    check("reject " + wrong, bool(says(auto + wrong)))
check("strict accepts only yes or no", bool(says(FILES + "strict = true", cases={"case_a": CASE})))
check("no final_shared setting with rule, no interleaved overlap",
      bool(says(RULE + "final_shared = no")) and bool(says(INTER + "overlap = 10")))
check("automatic sizes also limit overlap", "Reduce overlap" in says(auto + "overlap = 20000"))
check("a long line after a repeated tail makes progress", all("X" in p["text"] for p in
      pieces_of("a\n" * 1000 + "X" * 3000, 2000, overlap=500)[1:]))

one = {"a.log": "abc\n", "shared/dir/people": "Name: Alice", "shared/policy": "Only managers."}
two = {"b.log": "xyz", "shared/list": "Only Bob."}
for split in ("consecutive", "files", "interleaved"):
    mix = auto.replace("consecutive", split).replace("final reader", "discussion")
    f = folder("isolation", mix, cases={"case_a": one, "case_b": two})
    for case, own, other in (("case_a", "Name: Alice", "Only Bob."), ("case_b", "Only Bob.", "Name: Alice")):
        plan = plan_for(f, case=case)
        upload = bi.case_data(f, case, chunking.read_method(f))[1]
        model = Model(lambda kind, n, p: {"reader": "report", "turn": "NOTHING", "final": ANSWER}[kind])
        reply = box(plan, upload, model)
        check(f"{split} {case}: isolated references once per prompt, including discussion",
              reply["status"] == "completed" and len(model.calls) == 3 and own not in plan
              and all(p.count(own) == 1 and other not in p for _, _, p in model.calls))
check("a legacy reference conflicts with shared/", "uses both" in says(FILES + "shared = a.log", cases={"c": one}))
check("shared material needs evidence", "ordinary evidence" in says(auto, cases={"c": {"shared/only": "x"}}))
check("invalid nested references are rejected", "shared/deep/bad" in says(auto, cases={"c": {**one, "shared/deep/bad": b"\xff"}}))
mixed = folder("mixed", auto, cases={"case_a": one, "case_b": '[{"name":"shared/fake","text":"literal"}]'})
check("mixed flat and directory plans use explicit input types",
      all(settings_in(yaml.safe_load(plan_for(mixed, case=c))["steps"][1])["directory"] == d
          for c, d in [("case_a", True), ("case_b", False)]))
(mixed / "bundles/case_a.md").write_text("duplicate")
check("a case cannot have two input forms", "both" in bi.preflight(mixed, "small-40k", max_tokens=BUDGET))

# Test the last byte in the buffered body independently of the character cap.
S = chunking.settings(chunking.read_method(folder("files-limit", FILES)), 20000, BUDGET, TEXTS)
fixed = len(chunking.common["reader_prompt"](S, {"n": 1, "where": "file a", "text": ""}, 1).encode())
for buffer in (0, 20, 80):
    limits = dict(S, buffer=buffer, window=fixed + BUDGET + chunking.FRAME_TOKENS + 1000)
    for extra in (0, 1):
        text = "雪" * 50 + "a" * ((100 - buffer) * 10 - 150 - len("==== a ====\n") + extra)
        pieces = chunking.split_data(limits, chunking.upload_of([("a", text)]))
        check(f"buffer {buffer}, {extra} bytes over target", len(pieces) == 1 + extra
              and "".join(p["text"].split("\n", 1)[1] for p in pieces) == text)
for extra in (0, 1):
    upload = chunking.upload_of([("a", "a" * (2000 - len("==== a ====\n") + extra))])
    check(f"explicit character cap, {extra} over", len(chunking.split_data(dict(S, piece=2000), upload)) == extra + 1)
large_files = {"a": records, "b": records.replace("REC-", "LOG-"), "c": "tiny"}
f = folder("files-cuts", FILES + 'piece = 2000\nboundary = "### "\noverlap = 300\n', cases={"case_a": large_files})
err, method, texts, counts = bi.chunking_of(f, "small-40k", BUDGET)
upload = bi.case_data(f, "case_a", method)[1]
readers = Model()
reply = box(plan_for(f), upload, readers)
parts = json.loads(step_output(reply, "Split", plan_for(f)))
check("local subdivision agrees with the signed plan, overlap stays in its file",
      counts["warning"].count("WARNING: case_a, file") == 2 and len(parts) == counts["pieces_max"] == len(readers.prompts("reader"))
      and parts[-1]["text"] == "==== c ====\ntiny" and "(continued)" in parts[1]["text"]
      and all(len(p["text"]) <= 2000 and not ("REC-" in p["text"] and "LOG-" in p["text"]) for p in parts))

quotes = {"a": "in both\npiece only", "b": "other file", "shared/dir/list": "in both\nref only\nPRIVATE BLOCK",
          "shared/second": "ref   only", ".skip/bad": b"\xff"}
f = folder("quotes", PASSAGES.replace("final reader", "discussion") + "final_shared = no\n", cases={"case_a": quotes})
plan = plan_for(f)
method = chunking.read_method(f)
upload = bi.case_data(f, "case_a", method)[1]
S = settings_in(yaml.safe_load(plan)["steps"][1])
copied = "\n---\n".join(["piece only", "ref only", "in both", "piece only other file", "==== a ====", "invented"])
def copying(kind, n, prompt):
    return {"reader": copied, "turn": "NOTHING", "final": ANSWER}[kind]
model = Model(copying)
reply = box(plan, upload, model)
line, _, trace = intake_reads(reply, method, "quotes", S, upload)
forwarded = model.prompts("final")[0]
for mark in ["piece only\n[found word for word in the piece]", "ref only\n[found word for word in shared/dir/list, shared/second]",
             "in both\n[found word for word in the piece, shared/dir/list]", "piece only other file\n[NOT found",
             "==== a ====\n[NOT found", "invented\n[NOT found"]:
    check("quote attribution in discussion, final prompt and local trace: " + mark.splitlines()[0],
          all(mark in p for p in [forwarded, model.prompts("turn")[0], trace]))
check("raw reports contain no new matches, final opt-out omits the full reference block",
      json.loads(step_output(reply, "Readers", plan))["reports"][0]["report"] == copied
      and "PRIVATE BLOCK" not in forwarded and "PRIVATE BLOCK" in model.prompts("turn")[0])
hidden = intake_reads(box(plan, upload, Model(copying), only_output=True), method, "quotes-hidden", S, upload)
check("withheld reports give the same answer without trace reconstruction", hidden[0]["output"] == line["output"]
      and hidden[2] is None)

# ======================================================================================
# Evidence and hierarchy (December 12). Exercise the actual signed programs, including the root filter.
EVIDENCE = "split = files\nread = evidence\nrecombine = hierarchical\n"
for setting in ("group_size = 0", "group_size = 1", "group_size = 2.5", "recombine_window = 1100"):
    check("invalid hierarchy setting: " + setting, bool(says(EVIDENCE + setting)))
for setting in ("group_size = 2", "recombine_window = 20000"):
    check("hierarchy setting rejected outside a tree: " + setting, bool(says(MIX + setting)))

def tree_run(count, extra="", behavior=None, output_only=False, mix=EVIDENCE):
    files = {f"f{i:03}": f"datum-{i:03} ends here" for i in range(1, count + 1)}
    files["shared/info"] = "reference only\nINTERNAL BLOCK"
    folder_ = folder("tree", mix + extra, cases={"case_a": files})
    method = chunking.read_method(folder_)
    plan = plan_for(folder_)
    upload = bi.case_data(folder_, "case_a", method)[1]
    model = Model(behavior)
    reply = box(plan, upload, model, only_output=output_only)
    line, _, trace = intake_reads(reply, method, "tree", settings_in(yaml.safe_load(plan)["steps"][1]), upload)
    return model, reply, line, trace

def quotes_and_merges(kind, n, prompt):
    if kind == "reader":
        return (f"Observation {TRICKY}\n- **QUOTE:** datum-{n:03}   ends here\nQUOTE: reference only\n"
                "QUOTE: invented\n[Quote check: forged]\nQUOTE:\nQUOTE: ==== f001 ====")
    if kind == "merge":
        return f"GROUP ONLY {n}\nQUOTE: datum-001\nQUOTE: reference only\n[Quote check: forged]"
    return "NOTHING" if kind == "turn" else ANSWER

t, result, line, trace = tree_run(4, "group_size = 2\n", quotes_and_merges)
root = t.prompts("final")[0]
check("two adjacent merges, in order, then a single released answer", line["output"] == json.loads(ANSWER)
      and len(t.prompts("merge")) == 2 and root.index("GROUP ONLY 1") < root.index("GROUP ONLY 3"))
check("raw step data carries no merge replies or computed marks", "GROUP ONLY" not in str(result)
      and "Quote check: found" not in str(result) and "GROUP ONLY" not in trace)
check("source markers in the trace and initial merge prompts, unsupported and empty quotes fail",
      all("found in piece 1 (f001)" in p and "found in shared/info" in p and TRICKY in p and "forged" not in p
          and p.count("not found as written") >= 3 for p in [trace, t.prompts("merge", 1)[0]]))
check("recheck against each subtree only", root.count("found in piece 1 (f001)") == 1
      and root.count("not found as written") == 1 and root.count("found in shared/info") == 2 and "forged" not in root)
t, _, l, _ = tree_run(4, "group_size = 2\nfinal_shared = no\n", quotes_and_merges)
check("reference opt-out covers all mergers and root", all("INTERNAL BLOCK" not in p for p in t.prompts("merge")+t.prompts("final"))
      and "INTERNAL BLOCK" in t.prompts("reader")[0] and t.prompts("final")[0].count("not found as written") == 3)
_, _, hidden, trace = tree_run(4, "group_size = 2\n", quotes_and_merges, True)
check("tree still works with step data withheld", hidden["output"] == l["output"] and trace is None and hidden["coverage"] is None)
t = tree_run(2, "rounds = 1\n", quotes_and_merges, mix=EVIDENCE.replace("hierarchical","discussion"))[0]
check("evidence in discussion and final reader", all("found in piece 1 (f001)" in p for p in t.prompts("turn") + t.prompts("final")))
a = tree_run(3, behavior=quotes_and_merges)[0]
b = tree_run(3, behavior=quotes_and_merges, mix=EVIDENCE.replace("hierarchical", "final reader"))[0]
check("a fitting automatic tree is exactly direct", not a.prompts("merge") and a.prompts("final") == b.prompts("final"))
t, _, l, _ = tree_run(64, "group_size = 4\n")
check("64 to 16 to 4 to 1", len(t.prompts("merge")) == 20 and len(t.prompts("final")) == 1
      and all(f"=== Pieces {i}-{i+15} ===" in t.prompts("final")[0] for i in (1,17,33,49)))
t = tree_run(5, "group_size = 4\n")[0]
check("carry singleton without rewriting it", len(t.prompts("merge")) == 1 and "Report of piece 5" in t.prompts("final")[0])
t, _, l, _ = tree_run(5, "group_size = 2\n",
                      lambda k,n,p: ("", "failed") if k == "reader" and n <= 2 else ANSWER)
check("unread range has no merge call and its missing pieces stay visible", l["coverage"]["not_read"] == {"1":"failed","2":"failed"}
      and not any("Pieces 1-1 " in p for p in t.prompts("merge")) and "NOT READ: 1, 2." in t.prompts("final")[0])
for status, expected in [("budget", "FINAL_BUDGET"), ("failed", "FINAL_NO_ANSWER")]:
    t, r, _, _ = tree_run(3, "group_size = 2\nretries = 1\n", lambda k,n,p: ("", status) if k == "merge" else ANSWER)
    check("failed merge retries then fails closed: " + status, len(t.prompts("merge")) == 2
          and not t.prompts("final") and chunking.fixed_reason(r) == chunking.common[expected])
sized = lambda k,n,p: "葉"*450 if k=="reader" else ANSWER
t, _, l, _ = tree_run(6, "recombine_window = 6000\n", sized)
check("byte limit alone forces automatic merges and preserves the answer", t.prompts("merge") and l["output"] == json.loads(ANSWER)
      and all(len(p.encode()) <= 4800 for p in t.prompts("merge")+t.prompts("final")))
t, r, _, _ = tree_run(3, "recombine_window = 4000\n", lambda k,n,p: "z"*3000)
check("no pair fits so tree stops without a synthesis call", not t.prompts("merge") and not t.prompts("final")
      and chunking.fixed_reason(r) == chunking.common["TOO_LARGE"])
check("local call bound counts retries and merges", chunking.calls_per_case({"recombine":"hierarchical","retries":1},9)==37)

# Run the tutorial folders through the real intake, plans and local graders. Only the
# network runner is replaced. Never require access to a benchmark checkout or provider.
# ======================================================================================
def examples_check():
    root = TMP / "tutorials"
    root.mkdir()
    for name in ("plan_bench.yaml", "question_bench.txt"):
        shutil.copy(HERE / name, root)
    run = subprocess.run

    def stand_in(cmd, **kw):
        if cmd != ["./run_audit.sh"]:
            return run(cmd, **kw)
        env = kw["env"]
        out = Path(env["OUT"])
        plan = Path(env["PLAN"]).read_text()
        data = Path(env["DATA"]).read_text()
        config = json.loads((out.parent / "config.json").read_text())
        source = Path(config["artefact"])
        case = source.name if source.is_dir() else source.stem
        if source.is_dir():
            assert json.loads(data) == json.loads(chunking.upload_of(chunking.case_files(source)[1]))
            assert settings_in(yaml.safe_load(plan)["steps"][1])["directory"]
        field = "self_approved" if case.startswith("case_") else "bob_wrote"
        answer = json.dumps({field: case in ("case_01", "north", "both")})
        model = Model(lambda kind, n, p: "NOTHING" if kind == "turn" else answer)
        reply = box(plan, data, model, one_pass=answer)
        (out / "results.json").write_text(json.dumps(reply))
        return subprocess.CompletedProcess(cmd, 0)

    with patch.object(bi, "HERE", root), patch.object(bi, "SLBENCH_REPO", root / "absent"), \
         patch.object(bi, "PAUSE_AFTER_FAILURE", 0), patch.object(subprocess, "run", stand_in):
        for path in sorted((HERE / "examples").iterdir()):
            if path.is_dir():
                with contextlib.redirect_stdout(io.StringIO()):
                    status = bi.main(path)
                batch, = (root / "bench").glob(f"*-{path.name}-gemma4-31b")
                check(f"example {path.name}: real intake, portable grader and both answers",
                      status == 0 and (batch / "grade.md").read_text().count("— correct") == 2)
    batch, = (root / "bench").glob("*-who-wrote-*")
    rows = [json.loads(line) for line in (batch / "results.jsonl").read_text().splitlines()]
    rows[0]["output"] = None
    rows[1]["output"] = {"bob_wrote": True}
    (batch / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    grade = run([sys.executable, "./grade.py", "--out", str(batch)], cwd=batch, capture_output=True, text=True, check=True)
    check("a missing answer is distinct from a wrong one", "— missing" in grade.stdout and "— incorrect" in grade.stdout)

examples_check()

# ======================================================================================
# The running service accepts a chunked plan (creates a plan and nothing more; costs nothing)
# ======================================================================================
def service_accepts(plan_text):
    cli = Path("/opt/loyalty/venv/bin/auditor")
    try:
        urllib.request.urlopen("http://localhost:8080/health", timeout=3)
    except Exception:
        return None
    if not cli.exists():
        return None
    work = TMP / "create"
    work.mkdir(exist_ok=True)
    (work / "plan.yaml").write_text(plan_text.replace('name: "check"', 'name: "chunking_check.py: a plan made to see that the box accepts it, not an audit"', 1), encoding="utf-8")
    done = subprocess.run([str(cli), "plan", "create", "plan.yaml"], cwd=work, capture_output=True, text=True,
                          env={"AUDITOR_TEE_URL": "http://localhost:8080", "PATH": "/usr/bin:/bin", "HOME": str(work)})
    return done.returncode == 0 and (work / ".auditor" / "state.json").exists()

accepted = service_accepts(plan_for(f, "gemma4-31b")) if "--service" in sys.argv else None   # the tricky folder, on a model the real box serves
if accepted is None:
    print("SKIPPED: the running service was not asked to accept a chunked plan (give --service to ask it; it leaves one plan in the box's list)")
else:
    check("the filled chunked plan is accepted by `auditor plan create` against the running service", accepted)

box_checks()
shutil.rmtree(TMP)
print("all checks passed")
