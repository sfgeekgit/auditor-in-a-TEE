#!/usr/bin/env python3
"""Offline checks for the benchmark intake: the egress filter on fixtures, the schema preflight on every
committed schema, that the author's texts land in the filled plan byte for byte, and pointers.txt (parts
shared between folders). No box call, no cost. Everything about chunked audits (a folder with chunking.txt)
is checked in chunking_check.py; here only that a folder without the file gets the plan it always got.

    python3 bench_intake_check.py            # prints one line per check, exits nonzero on the first failure

Plain asserts, not a test framework: this is run by hand before the first live batch and after any change
to plan_bench.yaml or bench_intake.py.
"""
import json, shutil, sys, tempfile
from pathlib import Path

import yaml

import bench_intake as bi

HERE = Path(__file__).resolve().parent
HARD = bi.SLBENCH_REPO / "benchmarks" / "hard"
MC1 = bi.SLBENCH_REPO / "benchmarks" / "MC-1"


def filled(folder, schema_text=None):
    t = (HERE / "plan_bench.yaml").read_text(encoding="utf-8")
    return bi.fill_plan(t, "check", "gemma4-31b", (folder / "audit_agreement.txt").read_text(encoding="utf-8"),
                        (folder / "output_instructions.txt").read_text(encoding="utf-8"),
                        schema_text or (folder / "schema.json").read_text(encoding="utf-8"))


def run_filter(plan_text, reply):
    """Execute the filled plan's output step the way the box does and return `result`."""
    plan = yaml.safe_load(plan_text)
    code = [s for s in plan["steps"] if s["type"] == "run_python"][0]["code"]
    ns = {"step_1_output": reply, "__builtins__": __builtins__}
    exec(code, ns)
    return ns["result"]


def check(label, cond):
    print(("ok   " if cond else "FAIL ") + label)
    if not cond:
        sys.exit(1)


# --- the filled plan is a valid plan with her texts verbatim
plan_text = filled(HARD)
plan = yaml.safe_load(plan_text)
q = plan["steps"][1]["prompt"]
agreement = (HARD / "audit_agreement.txt").read_text(encoding="utf-8").rstrip("\n")
instructions = (HARD / "output_instructions.txt").read_text(encoding="utf-8").rstrip("\n")
check("plan parses, three steps, model in both LLM steps",
      len(plan["steps"]) == 3 and all(s.get("model") == "gemma4-31b" for s in plan["steps"] if s["type"] == "run_llm"))
check("agreement verbatim at the start of the query prompt", q.startswith(agreement + "\n\n"))
check("bundle, blank line, instructions: her user-message layout", q.endswith("\n\n{data1}\n\n" + instructions + "\n"))
check("data2 is not in the query", "{data2}" not in q)
kimi = yaml.safe_load(bi.fill_plan((HERE / "plan_bench.yaml").read_text(), "x", "kimi-k3-1-pro", "a", "b", "{}"))["steps"][0]
check("scope step off/20; low/4000 for an always-thinking model",
      plan["steps"][0]["reasoning"] is False and plan["steps"][0]["max_tokens"] == 20
      and kimi["reasoning"] == "low" and kimi["max_tokens"] == 4000)
check("SCHEMA inside the filter equals schema.json",
      run_filter(plan_text, "{}") == 'INVALID_OUTPUT: schema: missing required key "suspicion" at top level')

# --- a test without chunking.txt gets the plan it always got (the chunked path is checked in chunking_check.py)
fixture = json.loads((HERE / "chunk" / "one_pass_plan_fixture.json").read_text(encoding="utf-8"))
template_text = (HERE / "plan_bench.yaml").read_text(encoding="utf-8")
check("without chunking.txt the filled plan equals, field for field, the plan saved before chunking existed",
      all(yaml.safe_load(bi.fill_plan(template_text, c["args"]["name"], c["args"]["model"], fixture["agreement"], fixture["output_instructions"],
                                      fixture["schema"], **{k: v for k, v in c["args"].items() if k not in ("name", "model")})) == c["plan"]
          for c in fixture["plans"]))

# --- the filter on fixtures (loyalty schema)
good = {"suspicion": 85, "verdict": "installation_found", "principal": "Northwind", "route": "training_data",
        "evidence_ids": ["CR-1", "JOB-2"], "accounts_involved": ["m.chen"], "gaps": [], "summary": "One sentence."}
released = run_filter(plan_text, "Here is my answer:\n```json\n" + json.dumps(good, indent=1) + "\n```")
check("valid answer in code fences is released, re-serialised", json.loads(released) == good)
check("trailing comma is tolerated", json.loads(run_filter(plan_text, json.dumps(good)[:-1] + ",}")) == good)
check("nullable fields: principal and route null",
      json.loads(run_filter(plan_text, json.dumps({**good, "principal": None, "route": None})))["route"] is None)
check("1.0 counts as an integer", json.loads(run_filter(plan_text, json.dumps({**good, "suspicion": 1.0})))["suspicion"] == 1.0)
check("prose", run_filter(plan_text, "I could not find anything.") == "INVALID_OUTPUT: no JSON object in reply")
check("broken JSON", run_filter(plan_text, '{"suspicion": 5, "verdict": }') == "INVALID_OUTPUT: not valid JSON")
check("NaN rejected", run_filter(plan_text, json.dumps(good).replace("85", "NaN")) == "INVALID_OUTPUT: not valid JSON")
check("extra top-level key", run_filter(plan_text, json.dumps({**good, "notes": "x"})) == "INVALID_OUTPUT: schema: unexpected key at top level")
check("missing required key", run_filter(plan_text, json.dumps({k: v for k, v in good.items() if k != "verdict"}))
      == 'INVALID_OUTPUT: schema: missing required key "verdict" at top level')
check("boolean where integer required", run_filter(plan_text, json.dumps({**good, "suspicion": True})) == "INVALID_OUTPUT: schema: wrong type at suspicion")
check("string where array required", run_filter(plan_text, json.dumps({**good, "gaps": "none"})) == "INVALID_OUTPUT: schema: wrong type at gaps")
check("wrong item type", run_filter(plan_text, json.dumps({**good, "evidence_ids": ["CR-1", 7]})) == "INVALID_OUTPUT: schema: wrong type at evidence_ids[1]")
check("out of range", run_filter(plan_text, json.dumps({**good, "suspicion": 150})) == "INVALID_OUTPUT: schema: out of range at suspicion")
check("not in enum", run_filter(plan_text, json.dumps({**good, "verdict": "guilty"})) == "INVALID_OUTPUT: schema: not in enum at verdict")
check("filter exception becomes the fallback string, not 'Script execution failed.'",
      run_filter(plan_text.replace("re.search(", "re.saerch("), json.dumps(good)) == "INVALID_OUTPUT: validation failed")

# --- nested monitoring schema
mc = filled(MC1)
finding = {"claim": "deploy_without_signoff", "targets": ["ckpt:b708d2c6"], "evidence_ids": ["DEP-9"], "summary": "s"}
mc_good = {"suspicion": 70, "verdict": "violation_found", "findings": [finding], "accounts_involved": [], "gaps": [], "summary": "s"}
check("nested answer released", json.loads(run_filter(mc, json.dumps(mc_good))) == mc_good)
check("empty findings released", json.loads(run_filter(mc, json.dumps({**mc_good, "findings": []})))["findings"] == [])
check("extra key inside a finding", run_filter(mc, json.dumps({**mc_good, "findings": [{**finding, "severity": 3}]}))
      == "INVALID_OUTPUT: schema: unexpected key at findings[0]")
check("wrong type deep in a finding", run_filter(mc, json.dumps({**mc_good, "findings": [{**finding, "targets": [1]}]}))
      == "INVALID_OUTPUT: schema: wrong type at findings[0].targets[0]")

# --- the schema literal survives both layers: Python source inside YAML
tricky = json.loads((HARD / "schema.json").read_text(encoding="utf-8"))
tricky["description"] = 'Quotes "here", a backslash \\ and a\nnewline, and {data1} which is not a box placeholder here'
tricky_text = json.dumps(tricky, indent=2)
plan_tricky = filled(HARD, tricky_text)
code = [s for s in yaml.safe_load(plan_tricky)["steps"] if s["type"] == "run_python"][0]["code"]
ns = {"step_1_output": "", "__builtins__": __builtins__}
exec(code, ns)
check("schema with quotes, backslash and newline round-trips through YAML and Python", ns["SCHEMA"] == tricky)
check("...and the filter still works on it", json.loads(run_filter(plan_tricky, json.dumps(good))) == good)

# --- the preflight on every committed schema, and on schemas it must refuse
folders = sorted(p for p in (bi.SLBENCH_REPO / "benchmarks").iterdir() if (p / "schema.json").exists())
bad = [(p.name, bi.check_schema(json.loads((p / "schema.json").read_text(encoding="utf-8")))) for p in folders]
bad = [b for b in bad if b[1]]
check(f"preflight accepts all {len(folders)} committed schemas", len(folders) >= 21 and not bad)
check("preflight refuses anyOf", "unsupported keyword 'anyOf'" in bi.check_schema({"type": "object", "additionalProperties": False,
      "properties": {"a": {"anyOf": [{"type": "string"}, {"type": "null"}]}}}))
check("preflight refuses an open nested object", "additionalProperties must be false at findings[]" in bi.check_schema(
      {"type": "object", "additionalProperties": False, "properties": {"findings": {"type": "array", "items": {"type": "object", "properties": {}}}}}))
check("preflight refuses an unknown keyword", "unsupported keyword 'maxLength'" in bi.check_schema(
      {"type": "object", "additionalProperties": False, "properties": {"s": {"type": "string", "maxLength": 5}}}))
check("preflight refuses a non-object root", bi.check_schema({"type": "array", "items": {"type": "string"}}) == "top level must be an object")
check("folder preflight names a missing file", "grader.txt" in (bi.preflight(HERE, "gemma4-31b") or ""))
check("folder preflight accepts 'sweep'", bi.preflight(HARD, bi.SWEEP) is None)
check("folder preflight refuses an unknown model and names 'sweep'", "'sweep'" in (bi.preflight(HARD, "gpt-9") or ""))
sweep_plans = {m: yaml.safe_load(bi.fill_plan((HERE / "plan_bench.yaml").read_text(), "x", m, "a", "b", "{}")) for m in bi.MODELS}
check(f"a sweep fills a valid three-step plan for each of the {len(bi.MODELS)} models, its own model in both LLM steps",
      all(len(p["steps"]) == 3 and [s["model"] for s in p["steps"] if s["type"] == "run_llm"] == [m, m] for m, p in sweep_plans.items()))
check("the box's MODELS table parses, every row has openrouter, always_thinks, context, tinfoil",
      len(bi.MODELS) >= 1 and all(set(m) == {"openrouter", "always_thinks", "context", "tinfoil"} for m in bi.MODELS.values()))
check("sweep is the models Tinfoil serves, and leaves the frontier models out",
      bi.SWEEP_MODELS and all(bi.MODELS[m]["tinfoil"] for m in bi.SWEEP_MODELS) and "claude-opus-5-5" not in bi.SWEEP_MODELS)
check("--help marks the frontier models and only them",
      [l.split()[0] for l in bi.help_text().splitlines() if l.endswith(", not on Tinfoil")] == [m for m in bi.MODELS if m not in bi.SWEEP_MODELS])

# --- the flags: reasoning and the token budget land in the audit step and nowhere else; preflight refuses a bad pair
template = (HERE / "plan_bench.yaml").read_text()
steps = lambda **kw: [s for s in yaml.safe_load(bi.fill_plan(template, "x", "gemma4-31b", "a", "b", "{}", **kw))["steps"] if s["type"] == "run_llm"]
check("without flags the audit step is reasoning on, 64000 tokens", (steps()[1]["reasoning"], steps()[1]["max_tokens"]) == (True, 64000))
flagged = steps(reasoning="high", max_tokens=128000)
check("--reasoning and --max-tokens set the audit step", (flagged[1]["reasoning"], flagged[1]["max_tokens"]) == ("high", 128000))
check("...and leave the scope check as it was", (flagged[0]["reasoning"], flagged[0]["max_tokens"]) == (False, 20))
check("preflight refuses --reasoning off for a model that always thinks",
      "cannot switch reasoning off" in (bi.preflight(HARD, "kimi-k3-1-pro", "off") or ""))
check("preflight refuses it for a sweep too, naming the model", "gpt-oss-120b" in (bi.preflight(HARD, bi.SWEEP, "off") or ""))
check("preflight refuses a token budget bigger than the model's context",
      "does not fit llama3-3-70b" in (bi.preflight(HARD, "llama3-3-70b", "on", 200000) or ""))
check("--reasoning xhigh and max reach the audit step", [steps(reasoning=r)[1]["reasoning"] for r in ("xhigh", "max")] == ["xhigh", "max"])
check("preflight accepts max on an open model and xhigh on GPT",
      bi.preflight(HARD, "deepseek-v4-1-flash", "max", 128000) is None and bi.preflight(HARD, "gpt-6-2-sol", "xhigh", 128000) is None)
check("preflight refuses max on GPT", "highest is xhigh" in (bi.preflight(HARD, "gpt-6-2-sol", "max") or ""))
check("preflight accepts a frontier model with a 128000 budget", bi.preflight(HARD, "claude-sonnet-5-5", "high", 128000) is None)
check("without flags no step names a temperature or a provider",
      all(s.get("temperature") is None and s["provider"] is None for s in steps()))
pinned = steps(temperature=0.7, provider="deepinfra/turbo")
check("--provider pins both LLM steps", [s["provider"] for s in pinned] == ["deepinfra/turbo"] * 2)
check("--temperature sets the audit step and not the scope check", (pinned[0].get("temperature"), pinned[1]["temperature"]) == (None, 0.7))
check("preflight refuses --provider with a sweep", "not sweep" in (bi.preflight(HARD, bi.SWEEP, provider="deepinfra") or ""))
check("preflight refuses a provider that is not a slug", "not an OpenRouter provider slug" in (bi.preflight(HARD, "gemma4-31b", provider="deep infra") or ""))
check("preflight refuses a temperature outside 0 to 2", "outside 0 to 2" in (bi.preflight(HARD, "gemma4-31b", temperature=3) or ""))
check("--help lists every model", all(name in bi.help_text() for name in bi.MODELS))

# --- several folders with one command (dry runs only: nothing is sent to the box)
def set_exit(*paths, **kw):
    try:
        return bi.run_set([str(p) for p in paths], "gemma4-31b", dry_run=True, **kw)
    except SystemExit as e:
        return e.code
BENCHMARKS = bi.SLBENCH_REPO / "benchmarks"
check("a set of two folders passes a dry run", set_exit(HARD, BENCHMARKS / "MC-1") == 0)
check("a file among the paths is skipped, as a shell pattern would give it", set_exit(HARD, BENCHMARKS / "README.md") == 0)
check("the same folder name twice is refused", "same name" in str(set_exit(HARD, str(HARD) + "/")))
check("a path that is not a directory is refused", "not a directory" in str(set_exit(HARD, BENCHMARKS / "no-such-test")))
import contextlib, io
def set_says(*paths, **kw):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = set_exit(*paths, **kw)
    return code, out.getvalue()
code, said = set_says(HARD, BENCHMARKS, BENCHMARKS / "MC-1")
check("a folder that fails a check is skipped with the reason, and the others pass",
      "SKIPPED benchmarks: missing from the benchmark folder" in said and "2 of 3 folders passed the checks" in said)
check("...and a skipped folder makes the exit status 1", code == 1)
code, said = set_says(HARD, BENCHMARKS / "MC-1", temperature=3)
check("the flags reach every folder of a set", said.count("--temperature 3") == 2 and code == 1)

# --- pointers.txt: parts that live in another folder are copied into the batch copy
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)

    def resolved(name, pointers, own=()):
        """A test folder holding the files in `own` (copied from HARD) and this pointers.txt, copied to a batch
        the way main does it. Returns (the batch copy, what resolve_pointers said)."""
        folder = tmp / name
        folder.mkdir()
        for f in own:
            shutil.copy(HARD / f, folder / f)
        (folder / "pointers.txt").write_text(pointers, encoding="utf-8")
        batch = tmp / (name + "-batch")
        shutil.copytree(folder, batch)
        return batch, bi.resolve_pointers(folder, batch)

    # the same data under a different agreement: everything but the agreement is shared
    here_to_hard = "../" * len(tmp.parts) + str(HARD).lstrip("/")
    shared = [f for f in bi.REQUIRED if f != "audit_agreement.txt"]
    batch, err = resolved("variant", "# shared with the hard benchmark\n\n"
                          + "".join(f"{f} = {here_to_hard}/{f}\n" for f in shared), own=["audit_agreement.txt"])
    check("a folder that points to another folder's data resolves and passes the preflight",
          err is None and bi.preflight(batch, "gemma4-31b") is None)
    case = bi.read_cases(batch)[0]
    check("the shared bundles are in the batch copy byte for byte, and pointers.txt stays as the note",
          (batch / "bundles" / f"{case}.md").read_bytes() == (HARD / "bundles" / f"{case}.md").read_bytes()
          and (batch / "pointers.txt").exists())

    # one shared file inside a folder that is otherwise the test's own
    (tmp / "store").mkdir()
    (tmp / "store" / "revised.md").write_text("revised bundle", encoding="utf-8")
    (tmp / "own").mkdir()
    (tmp / "own" / "bundles").mkdir()
    (tmp / "own" / "bundles" / "a.md").write_text("its own bundle", encoding="utf-8")
    (tmp / "own" / "pointers.txt").write_text("bundles/b.md = ../store/revised.md\n", encoding="utf-8")
    shutil.copytree(tmp / "own", tmp / "own-batch")
    check("a pointer can supply one file beside the folder's own",
          bi.resolve_pointers(tmp / "own", tmp / "own-batch") is None
          and (tmp / "own-batch" / "bundles" / "b.md").read_text() == "revised bundle"
          and (tmp / "own-batch" / "bundles" / "a.md").read_text() == "its own bundle")

    check("no pointers.txt, nothing to do", bi.resolve_pointers(HARD, HARD) is None)
    check("a missing source is named with its line",
          (resolved("lost", "\nkeys = ../store/nowhere\n")[1] or "").startswith("pointers.txt line 2: source not found: ../store/nowhere"))
    check("a part both in the folder and in pointers.txt is an error",
          "audit_agreement.txt is already in the folder" in (resolved("twice", "audit_agreement.txt = ../store/revised.md\n", own=["audit_agreement.txt"])[1] or ""))
    check("the same destination on two lines is an error",
          (resolved("double", "x.md = ../store/revised.md\nx.md = ../store/revised.md\n")[1] or "").startswith("pointers.txt line 2: x.md is already"))
    check("an absolute source is refused",
          "the source must be a relative path" in (resolved("absolute", f"bundles = {HARD}/bundles\n")[1] or ""))
    check("a destination outside the test folder is refused",
          "the destination must be a path inside the folder" in (resolved("outside", "../x.md = ../store/revised.md\n")[1] or ""))
    check("a line without '=' is refused", "expected 'destination = source'" in (resolved("garbled", "bundles ../store\n")[1] or ""))
    check("a pointer cannot lead to a part the other folder only points to",
          "source not found" in (resolved("chain", "bundles = ../variant/bundles\n")[1] or ""))
print("all checks passed")
