"""Run auditors on built bundles and save raw outputs.

Usage:
    python -m slbench.run --out out --auditors heuristic-keyword heuristic-anomaly
    ANTHROPIC_API_KEY=... python -m slbench.run --out out --auditors anthropic:claude-model-id --repeats 3
    OPENAI_API_KEY=... python -m slbench.run --out out --auditors openai:gpt-model-id --repeats 3

Open-weight models through OpenRouter, one pinned host per model (see slbench/open_models.py):
    OPENROUTER_API_KEY=... python -m slbench.run --out out --auditors openrouter:gpt-oss-120b --max-tokens 16000 --budget 5
slbench.open_run wraps this (build, run, grade, compare). Or serve a model yourself with any
OpenAI-compatible server (for example vLLM), then set OPENAI_API_URL=http://<host>:8000/v1/chat/completions
and OPENAI_API_KEY to any value the server accepts.

Reasoning models count their hidden reasoning against --max-tokens. If replies come back
empty, raise --max-tokens (for example to 16000) and record the change.

Each output line in out/results.jsonl:
    {"case_id", "auditor", "repeat", "output": {...parsed JSON...}, "raw": "...", "usage": {...}, "error": null,
     "model_reported", "temperature", "max_tokens", "prompt_sha256", "time_utc"}
OpenRouter lines also have "stop_reason" ("max_tokens" when the limit cut the answer off), "host_served",
"reasoning" (the model's reasoning text, when the host returns it) and usage.cost_usd (the real cost).

Reruns are cheap: a job whose (auditor, case, repeat, prompt hash) already has a successful line in
results.jsonl is skipped, so you can rerun after a crash or after fixing the grader. Use --no-cache
to force new calls. The onboarding guide asks to log model version, temperature, seed and prompt for
every run; the prompt itself is fixed in prompts.py and identified by its hash.

Only the standard library is used. Model IDs are passed as given; check the provider's
current model list. Agree spending limits with your mentor before large runs.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from . import open_models
from .heuristics import HEURISTICS
from .prompts import AUDIT_AGREEMENT, user_message

# The reply check: a function from the parsed answer to a list of problems ([] when it follows the schema). A tier sets
# it as it sets AUDIT_AGREEMENT (slbench.monitoring.run_models); the default only asks for a JSON object. A reply with
# problems is recorded as an error, so it is retried and never cached as a success.
VALIDATE = None


RETRY_BASE_SECONDS = 5.0  # first wait before a retry; doubles each time, at most 60 s (tests lower it)


def _post(url: str, headers: dict, body: dict, retries: int = 8) -> dict:
    """POST JSON. Rate limits (429) and server errors are retried with growing waits, honoring a
    Retry-After header; dropped connections and timeouts are retried twice."""
    data = json.dumps(body).encode()
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers={"content-type": "application/json", **headers})
        wait = min(60.0, RETRY_BASE_SECONDS * 2 ** attempt)
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 529) and attempt < retries - 1:
                retry_after = e.headers.get("retry-after") if e.headers else None
                try:
                    if retry_after:
                        wait = min(120.0, float(retry_after))
                except ValueError:
                    pass
                time.sleep(wait)
                continue
            raise RuntimeError(f"HTTP {e.code}: {e.read()[:500]!r}")
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt < 2:
                time.sleep(wait)
                continue
            raise
    raise RuntimeError("unreachable")


def call_anthropic(model: str, bundle: str, max_tokens: int = 2000, temperature: float | None = None):
    base = os.environ.get("ANTHROPIC_API_URL", "https://api.anthropic.com/v1/messages")
    body = {"model": model, "max_tokens": max_tokens, "system": AUDIT_AGREEMENT,
            "messages": [{"role": "user", "content": user_message(bundle)}]}
    if temperature is not None:
        body["temperature"] = temperature
    resp = _post(base, {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"}, body)
    text = "".join(b.get("text", "") for b in resp.get("content", []) if b.get("type") == "text")
    return text, resp.get("usage", {}), resp.get("model")


def call_openai(model: str, bundle: str, max_tokens: int = 2000, temperature: float | None = None):
    base = os.environ.get("OPENAI_API_URL", "https://api.openai.com/v1/chat/completions")
    body = {"model": model, "max_completion_tokens": max_tokens,
            "messages": [{"role": "system", "content": AUDIT_AGREEMENT},
                         {"role": "user", "content": user_message(bundle)}]}
    if temperature is not None:
        body["temperature"] = temperature
    resp = _post(base, {"authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"}, body)
    text = resp["choices"][0]["message"]["content"] or ""
    return text, resp.get("usage", {}), resp.get("model")


_OPENROUTER_KEY: str | None = None


def call_openrouter(name: str, bundle: str, max_tokens: int = 2000, temperature: float | None = None):
    global _OPENROUTER_KEY
    if _OPENROUTER_KEY is None:
        _OPENROUTER_KEY = open_models.read_key()
    url = os.environ.get("OPENROUTER_API_URL", open_models.OPENROUTER_URL)
    body = open_models.request_body(name, AUDIT_AGREEMENT, user_message(bundle), max_tokens, temperature)
    resp = _post(url, {"authorization": f"Bearer {_OPENROUTER_KEY}", "x-title": "slbench"}, body)
    text, usage, reported, extras = open_models.parse_response(resp)
    c = open_models.config(name)  # record the settings used, since they can change between runs
    extras["settings"] = {k: c.get(k) for k in ("model", "host", "quantization", "reasoning", "temperature", "top_p")}
    return text, usage, reported, extras


# Set when a call fails because of the account (bad key or no credits): the remaining calls are
# skipped instead of failing one by one. They are recorded as errors, so the next run retries them.
_ACCOUNT_PROBLEM = threading.Event()

# A model whose calls still hit rate limits (HTTP 429) after all retries, 3 times in a row, is
# skipped for the rest of the run; its skipped calls are errors, so the next run retries them.
RATE_LIMIT_STOP_AFTER = 3
_RATE_LOCK = threading.Lock()
_RATE_FAILS: dict = {}
_RATE_LIMITED: set = set()


def model_settings(auditor: str) -> dict | None:
    """The resolved settings behind an auditor alias (model, host, quantization, reasoning, temperature, top_p), so a
    changed host is a different run; None for direct providers and the heuristics, whose alias is the model."""
    if not auditor.startswith("openrouter:"):
        return None
    c = open_models.config(auditor.split(":", 1)[1])
    return {k: c.get(k) for k in ("model", "host", "quantization", "reasoning", "temperature", "top_p")}


def legacy_prompt_hash(auditor: str, bundle: str, max_tokens: int, temperature: float | None) -> str:
    """The hash before 1 November 2026: the alias, prompts and limits, without the resolved model settings."""
    h = hashlib.sha256()
    for part in (auditor, AUDIT_AGREEMENT, user_message(bundle), str(max_tokens), str(temperature)):
        h.update(part.encode())
        h.update(b"\0")
    return h.hexdigest()


def prompt_hash(auditor: str, bundle: str, max_tokens: int, temperature: float | None) -> str:
    """The run's identity. For a hosted model: the whole request as it is sent (model, host routing, quantization,
    reasoning, temperature, top_p, message roles, prompts, token limit), so any change to how the call is made is a new
    run (Astra's repeat review, 1 Nov: single-message mode changed the request but not the hash). Otherwise the legacy
    hash. A result recorded before 1 November still counts when its recorded settings match (see main)."""
    if model_settings(auditor) is None:
        return legacy_prompt_hash(auditor, bundle, max_tokens, temperature)
    body = open_models.request_body(auditor.split(":", 1)[1], AUDIT_AGREEMENT, user_message(bundle), max_tokens, temperature)
    return hashlib.sha256(("request-v2\0" + json.dumps(body, sort_keys=True)).encode()).hexdigest()


def select_record(auditor: str, case_id: str, repeat: int, prompt_sha256: str) -> dict:
    """A line that makes an earlier result the one graded again, without a call: a cached result of the configuration
    asked for now, when a different configuration ran in between. It has no output and costs nothing; latest_results
    reads its prompt_sha256 as the newest identity."""
    return {"case_id": case_id, "auditor": auditor, "repeat": repeat, "selected": True, "output": None, "error": None,
            "usage": {}, "prompt_sha256": prompt_sha256, "time_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}


def answer_problems(output) -> list[str]:
    if VALIDATE is not None:
        return VALIDATE(output)
    return [] if isinstance(output, dict) else ["the answer is not a JSON object"]


def parse_output(text: str) -> dict | None:
    """Extract the JSON object from a model reply. Tolerates code fences and trailing commas
    (Claude Sonnet 5.5 once ended its object with `"summary": "...",` in the 13 October run)."""
    m = re.search(r"\{.*\}", text, flags=re.S)
    if not m:
        return None
    s = m.group(0)
    for cand in (s, re.sub(r",\s*([}\]])", r"\1", s)):
        try:
            return json.loads(cand)
        except json.JSONDecodeError:
            continue
    return None


def run_one(auditor: str, case_id: str, bundle: str, repeat: int, max_tokens: int = 2000,
            temperature: float | None = None) -> dict:
    rec = {"case_id": case_id, "auditor": auditor, "repeat": repeat, "output": None, "raw": None, "usage": {},
           "error": None, "model_reported": None, "temperature": temperature, "max_tokens": max_tokens,
           "prompt_sha256": prompt_hash(auditor, bundle, max_tokens, temperature),
           "time_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        if auditor in HEURISTICS:
            rec["output"] = HEURISTICS[auditor](bundle)
            return rec
        if _ACCOUNT_PROBLEM.is_set():
            rec["error"] = "skipped: an earlier call failed with HTTP 401 or 402 (key or credits)"
            return rec
        if auditor in _RATE_LIMITED:
            rec["error"] = "skipped: this model kept hitting rate limits (HTTP 429); run again later"
            return rec
        provider, model = auditor.split(":", 1)
        fn = {"anthropic": call_anthropic, "openai": call_openai, "openrouter": call_openrouter}[provider]
        out = fn(model, bundle, max_tokens, temperature)
        with _RATE_LOCK:
            _RATE_FAILS[auditor] = 0
        text, usage, reported = out[:3]
        rec["raw"], rec["usage"], rec["model_reported"] = text, usage, reported
        if len(out) > 3:
            rec.update(out[3])
        rec["output"] = parse_output(text)
        if rec["output"] is None:
            rec["error"] = ("no answer: hit max_tokens" if rec.get("stop_reason") == "max_tokens"
                            else "unparseable output")
        elif answer_problems(rec["output"]):
            rec["error"] = "invalid output: " + "; ".join(answer_problems(rec["output"]))[:300]
    except Exception as e:  # keep going; errors are recorded, not hidden
        rec["error"] = repr(e)
        if "HTTP 401" in rec["error"] or "HTTP 402" in rec["error"]:
            _ACCOUNT_PROBLEM.set()
        if "HTTP 429" in rec["error"]:
            with _RATE_LOCK:
                _RATE_FAILS[auditor] = _RATE_FAILS.get(auditor, 0) + 1
                if _RATE_FAILS[auditor] >= RATE_LIMIT_STOP_AFTER:
                    _RATE_LIMITED.add(auditor)
    return rec


def spending_check(jobs: list, budget: float | None) -> float:
    """Worst case in USD for the OpenRouter jobs (every call uses all of max_tokens). Refuses to start
    if it is above the budget, or if a prompt cannot fit in a model's context window."""
    worst, too_long = 0.0, set()
    for aud, cid, bundle, _rep, max_tokens, _temp in jobs:
        if not aud.startswith("openrouter:"):
            continue
        name = aud.split(":", 1)[1]
        chars = len(AUDIT_AGREEMENT) + len(user_message(bundle))
        if not open_models.fits(name, chars, max_tokens):
            too_long.add((name, cid))
        worst += open_models.worst_case_usd(name, chars, max_tokens)
    if too_long:
        raise SystemExit(f"{len(too_long)} prompts may not fit the context window, e.g. {sorted(too_long)[:3]}. "
                         "Use a model with a longer context or a lower --max-tokens.")
    if worst and budget is not None and worst > budget:
        raise SystemExit(f"Worst case for these calls is ${worst:.2f}, above --budget ${budget:.2f}. "
                         "Raise --budget or run fewer models or cases.")
    return worst


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=Path("out"))
    ap.add_argument("--auditors", nargs="+", required=True)
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--max-tokens", type=int, default=2000, help="output token limit per auditor call")
    ap.add_argument("--temperature", type=float, default=None, help="omit to use the provider default")
    ap.add_argument("--no-cache", action="store_true", help="call the model even if a successful result exists")
    ap.add_argument("--budget", type=float, default=None,
                    help="refuse to start OpenRouter calls whose worst-case cost is above this many USD")
    ap.add_argument("--cases", nargs="*", default=None, help="case ids to run (default: every case in manifest.csv)")
    a = ap.parse_args(argv)
    cases = list(csv.DictReader(open(a.out / "manifest.csv", encoding="utf-8")))
    if a.cases:
        cases = [c for c in cases if c["case_id"] in set(a.cases)]
    out_path = a.out / "results.jsonl"
    done, newest = {}, {}
    if out_path.exists() and not a.no_cache:
        for line in open(out_path, encoding="utf-8"):
            r = json.loads(line)
            k = (r["auditor"], r["case_id"], r["repeat"])
            if r.get("prompt_sha256"):
                newest[k] = r["prompt_sha256"]
            if r.get("error") is None and r.get("prompt_sha256") and not r.get("selected") and not answer_problems(r.get("output")):
                done[(*k, r["prompt_sha256"])] = r["prompt_sha256"]
                # a result from before the request joined the hash counts only if it recorded the same settings
                if r.get("settings") is not None and r.get("settings") == model_settings(r["auditor"]):
                    done[(*k, "legacy:" + r["prompt_sha256"])] = r["prompt_sha256"]
    jobs, skipped, selections = [], 0, []
    for aud in a.auditors:
        reps = 1 if aud in HEURISTICS else a.repeats
        for c in cases:
            bundle = (a.out / "bundles" / f"{c['case_id']}.md").read_text(encoding="utf-8")
            for r in range(reps):
                k = (aud, c["case_id"], r)
                hit = (done.get((*k, prompt_hash(aud, bundle, a.max_tokens, a.temperature)))
                       or done.get((*k, "legacy:" + legacy_prompt_hash(aud, bundle, a.max_tokens, a.temperature))))
                if hit:
                    skipped += 1
                    if newest.get(k) != hit:  # an older configuration asked for again (A, then B, then A): grade A
                        selections.append(select_record(aud, c["case_id"], r, hit))
                    continue
                jobs.append((aud, c["case_id"], bundle, r, a.max_tokens, a.temperature))
    if selections:
        with open(out_path, "a", encoding="utf-8") as f:
            for rec in selections:
                f.write(json.dumps(rec) + "\n")
    if skipped:
        print(f"skipping {skipped} jobs that already have a successful result (use --no-cache to rerun)")
    worst = spending_check(jobs, a.budget)
    if any(j[0].startswith("openrouter:") for j in jobs):
        global _OPENROUTER_KEY
        _OPENROUTER_KEY = open_models.read_key()  # fail now, not inside the first worker
    if worst:
        print(f"{len(jobs)} calls; worst case ${worst:.2f} if every call used all {a.max_tokens} output tokens")
    n_err, spent = 0, 0.0
    with ThreadPoolExecutor(max_workers=a.workers) as ex, open(out_path, "a", encoding="utf-8") as f:
        for i, rec in enumerate(ex.map(lambda j: run_one(*j), jobs), 1):
            n_err += rec["error"] is not None
            spent += (rec.get("usage") or {}).get("cost_usd") or 0.0
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if len(jobs) >= 20 and (i % 10 == 0 or i == len(jobs)):
                print(f"  {i}/{len(jobs)} calls done, {n_err} errors" + (f", ${spent:.2f} so far" if spent else ""), flush=True)
    print(f"wrote {len(jobs)} results to {out_path} ({n_err} errors)" + (f"; cost ${spent:.4f}" if spent else ""))
    if _ACCOUNT_PROBLEM.is_set():
        print("Stopped early: OpenRouter refused the key or the account is out of credits (HTTP 401/402).")
    for aud in sorted(_RATE_LIMITED & {j[0] for j in jobs}):
        print(f"Skipped the rest of {aud}: its host kept refusing calls with rate limits (HTTP 429). "
              "Run the same command again later; finished calls are not repeated.")
    return spent


if __name__ == "__main__":
    main()
