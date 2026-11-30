"""Estimate API cost before a run, and add up the real cost after it.

Before:
    python -m slbench.costs estimate --tier hard --seeds 0 1 2 --epochs 3 \\
        --models anthropic/claude-haiku-5-5 anthropic/claude-sonnet-5-5 --batch
    add --count-tokens to count input tokens exactly with Anthropic's free token-counting endpoint
    (needs ANTHROPIC_API_KEY in the environment or in .env)

After:
    python -m slbench.costs actual --logs logs

Prices are USD per million tokens from https://platform.claude.com/docs/en/about-claude/pricing,
checked 12 October 2026. Batch requests cost 50% of these. Claude Haiku 5.5 charges more when a
prompt is over 100,000 tokens; every slbench bundle is far below that. Thinking tokens are billed
as output tokens, and max_tokens caps thinking plus answer, so the worst case below is exact.
"""
from __future__ import annotations

import argparse
import os

PRICES = {
    "claude-haiku-5-5": {"in": 0.10, "out": 0.50, "in_long": 0.50, "out_long": 2.50, "long_from": 100_000},
    "claude-sonnet-5-5": {"in": 2.00, "out": 10.00},
    "claude-opus-5-5": {"in": 4.00, "out": 20.00},
}


def _price(model: str) -> dict:
    name = model.split("/")[-1]
    for k, v in PRICES.items():
        if name.startswith(k):
            return v
    raise KeyError(f"no price for {model}; add it to PRICES from the pricing page")


def call_cost(model: str, input_tokens: int, output_tokens: int, batch: bool = False) -> float:
    p = _price(model)
    long = "long_from" in p and input_tokens > p["long_from"]
    cin, cout = (p["in_long"], p["out_long"]) if long else (p["in"], p["out"])
    usd = (input_tokens * cin + output_tokens * cout) / 1e6
    return usd * (0.5 if batch else 1.0)


def _input_tokens(texts: list[tuple[str, str]], exact: bool, model: str) -> list[int]:
    """texts: (system, user) pairs. The rough count, characters / 2.0, slightly over-counts: Claude 5.5 models
    count about one token per 2.2 characters of these bundles (hashes and IDs tokenize poorly)."""
    if not exact:
        return [int((len(s) + len(u)) / 2.0) for s, u in texts]
    from inspect_ai._util.dotenv import init_dotenv  # loads .env the same way `inspect eval` does
    init_dotenv()
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    out = []
    for s, u in texts:
        r = client.messages.count_tokens(model=model.split("/")[-1], system=s,
                                         messages=[{"role": "user", "content": u}])
        out.append(r.input_tokens)
    return out


def estimate(tier, seeds, epochs, models, batch, typical_out, max_tokens, exact=False, families=None):
    from .cases import generate_case, iter_cases
    from .prompts import AUDIT_AGREEMENT, user_message
    texts = []
    for fam, cond, seed in iter_cases(tier, seeds, families, None):
        _, _, text = generate_case(fam, cond, seed)
        texts.append((AUDIT_AGREEMENT, user_message(text)))
    rows = []
    for m in models:
        toks = _input_tokens(texts, exact, m)
        n_calls = len(toks) * epochs
        typ = sum(call_cost(m, t, typical_out, batch) for t in toks) * epochs
        worst = sum(call_cost(m, t, max_tokens, batch) for t in toks) * epochs
        rows.append({"model": m, "bundles": len(toks), "calls": n_calls, "input_tokens": sum(toks) * epochs,
                     "max_bundle_tokens": max(toks), "typical_usd": round(typ, 2), "worst_usd": round(worst, 2)})
    return rows


def actual(log_dir: str) -> list[dict]:
    from inspect_ai.log import list_eval_logs, read_eval_log
    rows = []
    for info in list_eval_logs(log_dir):
        log = read_eval_log(info)
        batch = bool(getattr(log.eval.config, "batch", None))
        usd, tin, tout, n = 0.0, 0, 0, 0
        for s in log.samples or []:
            for m, u in (s.model_usage or {}).items():
                if m.startswith("mockllm"):
                    continue
                i = (u.input_tokens or 0) + (u.input_tokens_cache_read or 0) + (u.input_tokens_cache_write or 0)
                usd += call_cost(m, i, u.output_tokens or 0, batch)
                tin, tout, n = tin + i, tout + (u.output_tokens or 0), n + 1
        rows.append({"log": info.name.split("/")[-1], "model": log.eval.model, "status": log.status, "batch": batch,
                     "calls": n, "input_tokens": tin, "output_tokens": tout, "usd": round(usd, 3)})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("estimate")
    e.add_argument("--tier", default="hard", choices=["standard", "hard", "long", "all"])
    e.add_argument("--families", nargs="*", default=None)
    e.add_argument("--seeds", nargs="*", type=int, default=[0, 1, 2])
    e.add_argument("--epochs", type=int, default=3)
    e.add_argument("--models", nargs="+", required=True)
    e.add_argument("--batch", action="store_true")
    e.add_argument("--typical-output", type=int, default=5000, help="assumed output tokens per call, thinking included")
    e.add_argument("--max-tokens", type=int, default=16000)
    e.add_argument("--count-tokens", action="store_true", help="exact input counts from the Anthropic API (free)")
    a_ = sub.add_parser("actual")
    a_.add_argument("--logs", default="logs")
    a = ap.parse_args(argv)
    if a.cmd == "estimate":
        rows = estimate(a.tier, a.seeds, a.epochs, a.models, a.batch, a.typical_output, a.max_tokens,
                        a.count_tokens, a.families)
        print(f"{'model':32} bundles calls input_tokens  max_bundle  typical_usd  worst_usd")
        for r in rows:
            print(f"{r['model']:32} {r['bundles']:7} {r['calls']:5} {r['input_tokens']:12} {r['max_bundle_tokens']:11} "
                  f"{r['typical_usd']:12} {r['worst_usd']:10}")
        print(f"total: typical ${sum(r['typical_usd'] for r in rows):.2f}, worst case ${sum(r['worst_usd'] for r in rows):.2f}"
              f" ({'batch' if a.batch else 'no batch'}; worst case = every call uses all {a.max_tokens} output tokens)")
    else:
        rows = actual(a.logs)
        for r in rows:
            print(r)
        print(f"total spent: ${sum(r['usd'] for r in rows):.2f}")


if __name__ == "__main__":
    main()
