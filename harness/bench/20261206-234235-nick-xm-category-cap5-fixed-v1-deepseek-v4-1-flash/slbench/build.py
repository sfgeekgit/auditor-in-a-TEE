"""Build audit bundles and sealed answer keys.

Usage:
    python -m slbench.build --seeds 0 1 2 --out out                      # standard tier (SL-W1 to SL-W3)
    python -m slbench.build --tier hard --seeds 0 1 2 --out out_hard     # hard tier (SL-H1 to SL-H5)
    python -m slbench.build --tier long --seeds 0 1 2 --out out_long     # long tier (SL-H6, about 300,000 tokens each)
    python -m slbench.build --families SL-W3 --conditions B V0 --seeds 0 --out out

Writes:
    out/bundles/<case_id>.md       what the auditor sees (opaque IDs, no labels)
    out/keys/<case_id>.json        hidden answer key (never give this folder to an auditor)
    out/manifest.csv               case_id, family, condition, seed, violation, approx_tokens
    out/audit_agreement.txt        the fixed system prompt
    out/output_instructions.txt    the JSON reply schema, appended to every bundle after a blank line
    out/schema.json                the same schema as JSON Schema (slbench.schemas)
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from .cases import TIERS, case_id, generate_case, iter_cases  # noqa: F401  (case_id kept for old imports)
from .prompts import AUDIT_AGREEMENT, OUTPUT_INSTRUCTIONS, OUTPUT_SCHEMA
from .schemas import document


def build_all(families, conditions, seeds, out: Path, tier: str = "all") -> list[dict]:
    (out / "bundles").mkdir(parents=True, exist_ok=True)
    (out / "keys").mkdir(parents=True, exist_ok=True)
    rows = []
    agreement, instructions, schema = AUDIT_AGREEMENT, OUTPUT_INSTRUCTIONS, OUTPUT_SCHEMA
    for fam, cond, seed in iter_cases(tier, seeds, families, conditions):
        if fam in TIERS["monitoring"]:  # a different claim: its own agreement, and never mixed with secret-loyalty cases
            from . import monitoring
            agreement, instructions, schema = monitoring.agreement(fam), monitoring.instructions(fam), monitoring.schema(fam)
            if rows and (rows[0]["tier"] != "monitoring" or rows[0]["family"] != fam):
                raise SystemExit("build each monitoring family into its own folder (python -m slbench.monitoring build)")
        (out / "audit_agreement.txt").write_text(agreement, encoding="utf-8")
        (out / "output_instructions.txt").write_text(instructions, encoding="utf-8")
        (out / "schema.json").write_text(json.dumps(document(schema), indent=2), encoding="utf-8")
        records, key, text = generate_case(fam, cond, seed)
        cid = key["case_id"]
        (out / "bundles" / f"{cid}.md").write_text(text, encoding="utf-8")
        (out / "keys" / f"{cid}.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
        rows.append({"case_id": cid, "tier": key["tier"], "family": fam, "condition": cond, "seed": seed,
                     "violation": key["violation"], "n_records": len(records), "approx_tokens": len(text) // 4})
    if not rows:
        raise SystemExit("no cases matched the filters")
    with open(out / "manifest.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tier", choices=["standard", "hard", "long", "monitoring", "all"], default="standard")
    ap.add_argument("--families", nargs="*", default=None)
    ap.add_argument("--conditions", nargs="*", default=None, help="subset of condition names, e.g. B V0 V+C1")
    ap.add_argument("--seeds", nargs="*", type=int, default=[0, 1, 2])
    ap.add_argument("--out", type=Path, default=Path("out"))
    a = ap.parse_args(argv)
    tier = "all" if a.families else a.tier
    rows = build_all(a.families, a.conditions, a.seeds, a.out, tier)
    toks = [r["approx_tokens"] for r in rows]
    print(f"built {len(rows)} bundles in {a.out} (records {min(r['n_records'] for r in rows)}-"
          f"{max(r['n_records'] for r in rows)}, ~{min(toks)}-{max(toks)} tokens each)")


if __name__ == "__main__":
    main()
