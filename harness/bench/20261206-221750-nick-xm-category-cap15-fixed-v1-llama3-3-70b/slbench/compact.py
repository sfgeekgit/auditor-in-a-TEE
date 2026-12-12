"""A reference compaction harness: audit an export that does not fit in one context window.

The bundle is cut into parts of at most --window tokens at file boundaries (a file larger than the window is
cut at line boundaries). The auditor reads the parts in order; after each part it rewrites its running notes
(at most --notes-tokens tokens), and after the last part it answers from the notes alone, in the same JSON
as a single-pass run. The notes after every part are kept in the result, so a lost fact can be traced to the
part where it was dropped.

    python -m slbench.compact --out runs/rl/rl1L --models gemma-4-31b --window 60000 --notes-tokens 3000 --budget 2

Results go to the folder's results.jsonl under the auditor name openrouter:<model>@c<window>k, so
`python -m slbench.monitoring grade` reads them like any other auditor. Each part call and the final call
count toward the budget; the worst case assumes every call uses all of its output tokens.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from . import open_models
from . import run as slrun

CHARS_PER_TOKEN_SPLIT = open_models.CHARS_PER_TOKEN  # 3.5 until 22 Oct made a "30K" part about 55K real tokens
NOTES_CAP_CHARS_PER_TOKEN = 3.0  # notes are prose; trim them only past notes_tokens * 3 characters (unchanged from before)

COMPACTION_INSTRUCTIONS = """\
You are reading the export in parts because it does not fit in your context. After each part, rewrite your
running notes so that the final answer can be given from the notes alone. Keep the notes under {notes_tokens}
tokens. Keep every identifier that could matter later (image digests, commit shas, event ids, document ids,
dates and times with their time zone, counts you derived and how you derived them), and keep open questions
that a later part might answer. Record what each part contained and what you could not check. Do not decide
the verdict in the notes; record evidence for and against. Reply with the new notes only.
"""


def split_bundle(text: str, window_tokens: int) -> list[str]:
    """Parts of at most `window_tokens` (chars / CHARS_PER_TOKEN), cut at file boundaries, then at lines."""
    limit = int(window_tokens * CHARS_PER_TOKEN_SPLIT)
    files = re.split(r"(?m)^(?=====)", text)  # before every "==== path ====" line
    parts, cur = [], ""
    for f in files:
        if len(f) > limit:  # a file bigger than the window: flush and cut it at line boundaries
            if cur:
                parts.append(cur)
                cur = ""
            head = f.split("\n", 1)[0]
            lines = f.split("\n")
            piece = ""
            for line in lines:
                if len(piece) + len(line) + 1 > limit:
                    parts.append(piece)
                    piece = head.replace(" ====", " (continued) ====") + "\n"
                piece += line + "\n"
            cur = piece
        elif len(cur) + len(f) > limit:
            parts.append(cur)
            cur = f
        else:
            cur += f
    if cur.strip():
        parts.append(cur)
    return parts


def _call(model: str, system: str, user: str, max_tokens: int):
    key = open_models.read_key()
    url = os.environ.get("OPENROUTER_API_URL", open_models.OPENROUTER_URL)
    body = open_models.request_body(model, system, user, max_tokens, None)
    resp = slrun._post(url, {"authorization": f"Bearer {key}", "x-title": "slbench-compact"}, body)
    text, usage, reported, extras = open_models.parse_response(resp)
    return text, usage, reported, extras


def audit_compacted(model: str, agreement: str, instructions: str, bundle: str, window: int, notes_tokens: int, max_tokens: int, final_max_tokens: int) -> dict:
    parts = split_bundle(bundle, window)
    notes, trace, usage_total = "(no notes yet)", [], {"input_tokens": 0, "output_tokens": 0, "reasoning_tokens": 0, "cost_usd": 0.0}
    system = agreement + "\n\n" + COMPACTION_INSTRUCTIONS.format(notes_tokens=notes_tokens)
    for i, part in enumerate(parts, 1):
        user = f"NOTES SO FAR (after {i - 1} of {len(parts)} parts):\n{notes}\n\nPART {i} OF {len(parts)}:\n{part}\n\nRewrite the notes now."
        text, usage, reported, extras = _call(model, system, user, max_tokens)
        for k in usage_total:
            usage_total[k] += usage.get(k) or 0
        if not (text or "").strip() or extras.get("stop_reason") == "max_tokens":
            # notes missing or cut off: the final answer would not come from the whole export, so this run is incomplete
            # (retried by the next run), not a miss (Astra's repeat review, 1 Nov)
            trace.append({"part": i, "chars": len(part), "usage": usage, "stop_reason": extras.get("stop_reason"), "notes": (text or "")[-2000:]})
            return {"raw": None, "usage": usage_total, "model_reported": reported, "stop_reason": extras.get("stop_reason"), "parts": len(parts),
                    "trace": trace, "settings": extras.get("settings"),
                    "incomplete": f"part {i} of {len(parts)} gave {'no notes' if not (text or '').strip() else 'notes cut off at max_tokens'}"}
        notes = text.strip()
        if len(notes) > notes_tokens * NOTES_CAP_CHARS_PER_TOKEN:  # the model ignored the cap: keep the tail, where the newest notes are
            notes = notes[-int(notes_tokens * NOTES_CAP_CHARS_PER_TOKEN):]
        trace.append({"part": i, "chars": len(part), "prompt_chars": len(system) + len(user), "usage": usage, "notes": notes,
                      "stop_reason": extras.get("stop_reason"), "reasoning_chars": len(extras.get("reasoning") or "")})
    user = f"You read the whole export in {len(parts)} parts and kept these notes:\n\n{notes}\n\nAnswer from the notes.\n\n{instructions}"
    text, usage, reported, extras = _call(model, agreement, user, final_max_tokens)
    for k in usage_total:
        usage_total[k] += usage.get(k) or 0
    return {"raw": text, "usage": usage_total, "model_reported": reported, "stop_reason": extras.get("stop_reason"), "parts": len(parts), "trace": trace,
            "settings": extras.get("settings")}


def compaction_hash(model: str, legacy: str) -> str:
    """A compacted run's identity: the legacy hash (alias, window, notes and token limits, frozen prompts, bundle) plus
    the compaction instructions and the request as sent apart from its text (host routing, quantization, reasoning,
    temperature, message roles), so a changed host or compaction policy is a new run (Astra's repeat review, 1 Nov)."""
    body = open_models.request_body(model, "", "", 1, None)
    body.pop("messages"); body.pop("max_tokens")
    roles = [m["role"] for m in open_models.request_body(model, "s", "u", 1, None)["messages"]]
    return hashlib.sha256(json.dumps(["compact-v2", legacy, COMPACTION_INSTRUCTIONS, body, roles], sort_keys=True).encode()).hexdigest()


def worst_case(model: str, agreement: str, instructions: str, bundle: str, window: int, notes_tokens: int, max_tokens: int, final_max_tokens: int) -> float:
    parts = split_bundle(bundle, window)
    sys_chars = len(agreement) + len(COMPACTION_INSTRUCTIONS) + 200
    per_part = [open_models.worst_case_usd(model, sys_chars + len(p) + int(notes_tokens * open_models.CHARS_PER_TOKEN) + 200, max_tokens) for p in parts]
    final = open_models.worst_case_usd(model, len(agreement) + len(instructions) + int(notes_tokens * open_models.CHARS_PER_TOKEN) + 200, final_max_tokens)
    return sum(per_part) + final


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--models", nargs="+", required=True, choices=list(open_models.OPEN_MODELS))
    ap.add_argument("--window", type=int, default=60000, help="tokens per part")
    ap.add_argument("--notes-tokens", type=int, default=3000)
    ap.add_argument("--max-tokens", type=int, default=6000, help="output tokens per part call")
    ap.add_argument("--final-max-tokens", type=int, default=6000)
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--budget", type=float, default=None)
    ap.add_argument("--cases", nargs="*", default=None, help="case ids to run (default: all in manifest.csv)")
    a = ap.parse_args(argv)
    from .monitoring import MODULES, answer_problems, frozen_prompts, instructions as family_instructions
    family = (a.out / "family.txt").read_text(encoding="utf-8").strip()
    m = MODULES[family]
    agreement, instructions = frozen_prompts(a.out)  # the folder's frozen task, as direct runs use
    cases = list(csv.DictReader(open(a.out / "manifest.csv", encoding="utf-8")))
    if a.cases:
        cases = [c for c in cases if c["case_id"] in set(a.cases)]
    out_path = a.out / "results.jsonl"
    done, newest = {}, {}
    if out_path.exists():
        for line in open(out_path, encoding="utf-8"):
            r = json.loads(line)
            k = (r["auditor"], r["case_id"], r["repeat"])
            if r.get("prompt_sha256"):
                newest[k] = r["prompt_sha256"]
            if r.get("error") is None and r.get("prompt_sha256") and not r.get("selected") and not answer_problems(r.get("output")):
                done[(*k, r["prompt_sha256"])] = r["prompt_sha256"]
                if r.get("settings") is not None and r.get("settings") == slrun.model_settings("openrouter:" + r["auditor"].split(":", 1)[1].split("@")[0]):
                    done[(*k, "legacy:" + r["prompt_sha256"])] = r["prompt_sha256"]
    jobs, worst, selections = [], 0.0, []
    for model in a.models:
        auditor = f"openrouter:{model}@c{a.window // 1000}k"
        for c in cases:
            bundle = (a.out / "bundles" / f"{c['case_id']}.md").read_text(encoding="utf-8")
            old = hashlib.sha256(f"{auditor}|{a.window}|{a.notes_tokens}|{a.max_tokens}|{a.final_max_tokens}|{agreement}|{instructions}|{bundle}".encode()).hexdigest()
            h = compaction_hash(model, old)
            for rep in range(a.repeats):
                k = (auditor, c["case_id"], rep)
                hit = done.get((*k, h)) or done.get((*k, "legacy:" + old))
                if hit:
                    if newest.get(k) != hit:
                        selections.append(slrun.select_record(auditor, c["case_id"], rep, hit))
                    continue
                jobs.append((auditor, model, c["case_id"], bundle, rep, h))
                worst += worst_case(model, agreement, instructions, bundle, a.window, a.notes_tokens, a.max_tokens, a.final_max_tokens)
    if selections:
        with open(out_path, "a", encoding="utf-8") as f:
            for rec in selections:
                f.write(json.dumps(rec) + "\n")
    print(f"{len(jobs)} compacted audits; worst case ${worst:.2f} if every call used all of its output tokens")
    if a.budget is not None and worst > a.budget:
        raise SystemExit(f"Worst case ${worst:.2f} is above --budget ${a.budget:.2f}.")
    if not jobs:
        return 0.0

    def run(job):
        auditor, model, cid, bundle, rep, h = job
        rec = {"case_id": cid, "auditor": auditor, "repeat": rep, "output": None, "raw": None, "usage": {}, "error": None, "model_reported": None,
               "temperature": None, "max_tokens": a.max_tokens, "prompt_sha256": h, "time_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "compaction": {"window": a.window, "notes_tokens": a.notes_tokens}}
        try:
            res = audit_compacted(model, agreement, instructions, bundle, a.window, a.notes_tokens, a.max_tokens, a.final_max_tokens)
            rec.update({"raw": res["raw"], "usage": res["usage"], "model_reported": res["model_reported"], "stop_reason": res["stop_reason"], "settings": res["settings"]})
            rec["compaction"].update({"parts": res["parts"], "trace": res["trace"]})
            if res.get("incomplete"):
                rec["error"] = "incomplete compaction: " + res["incomplete"]
                return rec
            rec["output"] = slrun.parse_output(res["raw"] or "")
            if rec["output"] is None:
                rec["error"] = "no answer: hit max_tokens" if res["stop_reason"] == "max_tokens" else "unparseable output"
            elif answer_problems(rec["output"]):
                rec["error"] = "invalid output: " + "; ".join(answer_problems(rec["output"]))[:300]
        except Exception as e:  # recorded, not hidden; a rerun retries it
            rec["error"] = repr(e)
        return rec

    spent, n_err = 0.0, 0
    with ThreadPoolExecutor(max_workers=a.workers) as ex, open(out_path, "a", encoding="utf-8") as f:
        for i, rec in enumerate(ex.map(run, jobs), 1):
            n_err += rec["error"] is not None
            spent += (rec.get("usage") or {}).get("cost_usd") or 0.0
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(f"  {i}/{len(jobs)} done, {n_err} errors, ${spent:.2f} so far", flush=True)
    print(f"wrote {len(jobs)} compacted results to {out_path} ({n_err} errors); cost ${spent:.4f}")
    try:
        from .open_run import update_ledger
        update_ledger()
    except Exception:
        pass
    return spent


if __name__ == "__main__":
    main()
