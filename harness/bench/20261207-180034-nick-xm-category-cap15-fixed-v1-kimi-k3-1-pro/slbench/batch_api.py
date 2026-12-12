"""Run auditors through Anthropic's Message Batches API (half price), in three short steps.

    python -m slbench.batch_api submit --name hard-haiku --model claude-haiku-5-5 --tier hard --seeds 0 1 2 --epochs 3
    python -m slbench.batch_api status --name hard-haiku
    python -m slbench.batch_api fetch  --name hard-haiku          # when status says "ended"
    python -m slbench.grade --out runs/hard-haiku

Why this exists next to Inspect: `inspect eval --batch` does the same thing, but it keeps one process
waiting until the batch ends (usually minutes, at most 24 hours). Submitting, checking and fetching as
separate commands survives a closed terminal or a remote shell with a time limit.

Spending guard: `submit` adds the worst case (every call uses all max_tokens) to runs/ledger.json and
refuses to submit if pending worst cases plus money already spent would pass --budget (default $15).
`fetch` replaces the worst case with the real cost from the API's usage numbers.

The key is read from the ANTHROPIC_API_KEY environment variable or from a .env file in this folder
(line: ANTHROPIC_API_KEY=...). It is never printed or written anywhere else.

Add --summarized-thinking to get a readable summary of each answer's reasoning (Claude 5.5 models return
the thinking blocks empty by default; the price is the same). It is stored as thinking_summary.

Outputs, per run (runs/<name>/): requests.json (case and epoch per custom_id, no key), batch.json (batch id
and status), results.jsonl and keys/ in the format slbench.grade reads, raw.jsonl (full API responses).
"""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from .cases import generate_case, iter_cases
from .costs import call_cost
from .prompts import AUDIT_AGREEMENT, user_message
from .run import parse_output

RUNS = Path("runs")


def _client():
    import anthropic
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key and Path(".env").exists():
        for line in Path(".env").read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line.startswith("ANTHROPIC_API_KEY"):
                if not line.startswith("ANTHROPIC_API_KEY="):
                    # never echo the line: it holds the key
                    raise SystemExit("pilot/.env: put an equals sign (=) right after ANTHROPIC_API_KEY, with no spaces.")
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit("No API key: add a line ANTHROPIC_API_KEY=... to pilot/.env (see EVALS.md).")
    return anthropic.Anthropic(api_key=key)


def _ledger() -> dict:
    p = RUNS / "ledger.json"
    return json.loads(p.read_text()) if p.exists() else {}


def _save_ledger(d: dict) -> None:
    RUNS.mkdir(exist_ok=True)
    (RUNS / "ledger.json").write_text(json.dumps(d, indent=2))


def committed_usd(ledger: dict) -> float:
    """Money already spent plus the worst case of batches not fetched yet."""
    return sum(v.get("actual_usd", v["worst_usd"]) for v in ledger.values())


def submit(name, model, tier, seeds, epochs, max_tokens, budget, families=None, conditions=None, dry=False,
           first_epoch=0, summarized_thinking=False):
    d = RUNS / name
    if (d / "batch.json").exists():
        raise SystemExit(f"run {name} already submitted; pick another --name")
    reqs, index, worst = [], {}, 0.0
    counter = None if dry else _client()
    for fam, cond, seed in iter_cases(tier, seeds, families, conditions):
        _, key, text = generate_case(fam, cond, seed)
        msg = user_message(text)
        if counter is not None:  # exact count from the free token-counting endpoint
            approx_in = counter.messages.count_tokens(model=model, system=AUDIT_AGREEMENT,
                                                      messages=[{"role": "user", "content": msg}]).input_tokens
        else:  # Claude 5.5 models count about one token per 2.2 characters of these bundles
            approx_in = int((len(AUDIT_AGREEMENT) + len(msg)) / 2.0)
        for e in range(first_epoch, first_epoch + epochs):
            cid = f"{key['case_id']}-e{e}"
            params = {"model": model, "max_tokens": max_tokens, "system": AUDIT_AGREEMENT,
                      "messages": [{"role": "user", "content": msg}]}
            if summarized_thinking:  # same reasoning and price; the response then carries a readable summary of it
                params["thinking"] = {"type": "adaptive", "display": "summarized"}
            reqs.append({"custom_id": cid, "params": params})
            index[cid] = {"case_id": key["case_id"], "repeat": e, "key": key}
            worst += call_cost(model, approx_in, max_tokens, batch=True)
    led = _ledger()
    already = committed_usd(led)
    print(f"{name}: {len(reqs)} requests to {model}; worst case ${worst:.2f}; already committed ${already:.2f}; "
          f"budget ${budget:.2f}")
    if already + worst > budget:
        raise SystemExit("refusing to submit: the worst case would pass the budget. Use fewer seeds or epochs, "
                         "a lower --max-tokens, or raise --budget on purpose.")
    if dry:
        print("dry run: nothing submitted")
        return
    d.mkdir(parents=True, exist_ok=True)
    (d / "requests.json").write_text(json.dumps({k: {"case_id": v["case_id"], "repeat": v["repeat"]}
                                                 for k, v in index.items()}, indent=1))
    (d / "keys").mkdir(exist_ok=True)
    for v in index.values():
        (d / "keys" / f"{v['case_id']}.json").write_text(json.dumps(v["key"], indent=2))
    batch = _client().messages.batches.create(requests=reqs)
    meta = {"batch_id": batch.id, "model": model, "tier": tier, "seeds": seeds, "epochs": epochs,
            "max_tokens": max_tokens, "n_requests": len(reqs), "submitted_utc": _now(),
            "thinking_display": "summarized" if summarized_thinking else "default (omitted on Claude 5.5 models)",
            "status": batch.processing_status}
    (d / "batch.json").write_text(json.dumps(meta, indent=2))
    led[name] = {"model": model, "worst_usd": round(worst, 2)}
    _save_ledger(led)
    print(f"submitted batch {batch.id} ({batch.processing_status})")


def status(name):
    d = RUNS / name
    meta = json.loads((d / "batch.json").read_text())
    b = _client().messages.batches.retrieve(meta["batch_id"])
    meta["status"] = b.processing_status
    (d / "batch.json").write_text(json.dumps(meta, indent=2))
    c = b.request_counts
    print(f"{name}: {b.processing_status}; processing {c.processing}, succeeded {c.succeeded}, errored {c.errored}, "
          f"canceled {c.canceled}, expired {c.expired}")
    return b.processing_status


def fetch(name):
    d = RUNS / name
    meta = json.loads((d / "batch.json").read_text())
    index = json.loads((d / "requests.json").read_text())
    client = _client()
    b = client.messages.batches.retrieve(meta["batch_id"])
    if b.processing_status != "ended":
        raise SystemExit(f"batch still {b.processing_status}; try again later")
    lines, raw, usd = [], [], 0.0
    for r in client.messages.batches.results(meta["batch_id"]):
        info = index[r.custom_id]
        rec = {"case_id": info["case_id"], "auditor": f"anthropic/{meta['model']}", "repeat": info["repeat"],
               "output": None, "raw": None, "usage": {}, "error": None, "stop_reason": None, "batch": True,
               "max_tokens": meta["max_tokens"], "time_utc": _now()}
        if r.result.type == "succeeded":
            m = r.result.message
            text = "".join(getattr(blk, "text", "") for blk in m.content if blk.type == "text")
            u = m.usage
            thinking = getattr(getattr(u, "output_tokens_details", None), "thinking_tokens", None)
            summary = "".join(getattr(blk, "thinking", "") or "" for blk in m.content if blk.type == "thinking")
            if summary:
                rec["thinking_summary"] = summary
            rec.update(raw=text, stop_reason=m.stop_reason, model_reported=m.model,
                       usage={"input_tokens": u.input_tokens, "output_tokens": u.output_tokens, "thinking_tokens": thinking})
            rec["output"] = parse_output(text)
            if rec["output"] is None:
                rec["error"] = "unparseable output" + (" (hit max_tokens)" if m.stop_reason == "max_tokens" else "")
            usd += call_cost(meta["model"], u.input_tokens, u.output_tokens, batch=True)
        else:
            rec["error"] = f"batch result {r.result.type}"
        lines.append(rec)
        raw.append(r.model_dump(mode="json"))
    with open(d / "results.jsonl", "w") as f:
        for ln in lines:
            f.write(json.dumps(ln) + "\n")
    with open(d / "raw.jsonl", "w") as f:
        for ln in raw:
            f.write(json.dumps(ln) + "\n")
    meta.update(status="fetched", fetched_utc=_now(), actual_usd=round(usd, 4))
    (d / "batch.json").write_text(json.dumps(meta, indent=2))
    led = _ledger()
    led.setdefault(name, {"model": meta["model"], "worst_usd": 0})["actual_usd"] = round(usd, 4)
    _save_ledger(led)
    n_err = sum(1 for x in lines if x["error"])
    print(f"{name}: {len(lines)} results ({n_err} without a parseable answer); actual cost ${usd:.3f}; "
          f"total spent so far ${sum(v.get('actual_usd', 0) for v in led.values()):.3f}")


def merge(names, out):
    """Combine several runs (for example epochs submitted separately) into one folder for the grader."""
    out = Path(out)
    (out / "keys").mkdir(parents=True, exist_ok=True)
    seen, lines = set(), []
    for n in names:
        d = RUNS / n
        for k in (d / "keys").glob("*.json"):
            (out / "keys" / k.name).write_text(k.read_text())
        for line in (d / "results.jsonl").read_text().splitlines():
            r = json.loads(line)
            ident = (r["auditor"], r["case_id"], r["repeat"])
            if ident in seen:
                raise SystemExit(f"duplicate result {ident}: did two runs use the same epochs? (see --first-epoch)")
            seen.add(ident)
            lines.append(line)
    (out / "results.jsonl").write_text("\n".join(lines) + "\n")
    print(f"merged {len(lines)} results from {len(names)} runs into {out}")


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("submit")
    s.add_argument("--name", required=True)
    s.add_argument("--model", required=True, help="Claude API model ID, e.g. claude-haiku-5-5")
    s.add_argument("--tier", default="hard", choices=["standard", "hard", "long", "all"])
    s.add_argument("--families", nargs="*", default=None)
    s.add_argument("--conditions", nargs="*", default=None)
    s.add_argument("--seeds", nargs="*", type=int, default=[0, 1, 2])
    s.add_argument("--epochs", type=int, default=3)
    s.add_argument("--first-epoch", type=int, default=0, help="number the repeats from here, to add epochs later")
    s.add_argument("--max-tokens", type=int, default=16000)
    s.add_argument("--budget", type=float, default=15.0)
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--summarized-thinking", action="store_true",
                   help="ask for a readable summary of the model's thinking (Claude 5.5 models omit it by default; "
                        "same price)")
    for c in ("status", "fetch"):
        x = sub.add_parser(c)
        x.add_argument("--name", required=True)
    mg = sub.add_parser("merge")
    mg.add_argument("--names", nargs="+", required=True)
    mg.add_argument("--out", required=True)
    sub.add_parser("ledger")
    a = ap.parse_args(argv)
    if a.cmd == "submit":
        submit(a.name, a.model, a.tier, a.seeds, a.epochs, a.max_tokens, a.budget, a.families, a.conditions, a.dry_run,
               a.first_epoch, a.summarized_thinking)
    elif a.cmd == "status":
        status(a.name)
    elif a.cmd == "fetch":
        fetch(a.name)
    elif a.cmd == "merge":
        merge(a.names, a.out)
    else:
        led = _ledger()
        for k, v in led.items():
            print(k, v)
        print(f"spent ${sum(v.get('actual_usd', 0) for v in led.values()):.3f}; committed incl. pending worst cases "
              f"${committed_usd(led):.2f}")


if __name__ == "__main__":
    main()
