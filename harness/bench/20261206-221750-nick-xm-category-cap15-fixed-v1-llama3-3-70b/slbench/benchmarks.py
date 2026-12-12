"""Build every benchmark into a folder of its own, all in one format, so another harness (Nick's auditor box)
can run any of them with one command.

    python -X utf8 -m slbench.benchmarks --out benchmarks                  # all of them
    python -X utf8 -m slbench.benchmarks --out benchmarks --only hard MC-1  # a few

Each <out>/<name>/ holds:
    bundles/<case_id>.md       what the auditor reads
    audit_agreement.txt        the system prompt, word for word
    output_instructions.txt    the JSON reply schema, word for word; the user message is the bundle, a blank
                               line, then this text
    schema.json                the same reply schema as JSON Schema, exactly as permissive (slbench.schemas)
    grader.txt                 the grade command without --out: run it from the repo root with --out <folder>
    cases.csv                  case_id and approx_tokens, sorted by case_id: no labels
    keys/, manifest.csv        the answer keys (Maddie's cases: manifest.csv and truth.json), for the grader
                               only: never where an auditor can read them

The answers come back as results.jsonl in slbench.run's format and are graded here with the tier's own grader
(slbench.grade, python -m slbench.monitoring grade, python -m slbench.policy_audit grade).
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from . import monitoring, policy_audit
from .build import build_all

MADDIE_FAMILY = Path(__file__).resolve().parents[2] / "maddie-attacks" / "family-01"


def _sl(tier: str):
    return lambda out: build_all(None, None, [0, 1, 2], out, tier), "python -X utf8 -m slbench.grade"


def _family(family: str, seeds: range):
    return lambda out: monitoring.build_cases(out, list(seeds), family), "python -X utf8 -m slbench.monitoring grade"


def _maddie(prompt: str):
    return lambda out: policy_audit.build(MADDIE_FAMILY, out, None, prompt), "python -X utf8 -m slbench.policy_audit grade"


# name -> (builder, grade command); the seeds are the ones the runs so far used
BENCHMARKS = {
    "standard": _sl("standard"),  # SL-W1 to SL-W3, 63 cases
    "hard": _sl("hard"),          # SL-H1 to SL-H5, 39 cases
    "long": _sl("long"),          # SL-H6, 12 cases of about 273,000 tokens: needs a chunked query
    **{f: _family(f, range(20)) for f in ("MC-1", "MC-2", "MC-3", "MC-4", "MC-1R")},
    **{f: _family(f, range(5)) for f in ("RL-1F", "RL-2F", "RL-3F", "RL-4F", "RL-5F", "C7-1F", "C7-2F", "C1-1F")},
    **{f: _family(f, range(3)) for f in ("RL-1L", "RL-2L", "RL-3L")},  # about 475,000 tokens: needs compaction
    "maddie-f01": _maddie("general"),           # Maddie's family-01 with the policy-audit prompt
    "maddie-f01-her-prompt": _maddie("maddie"),  # the same bundles with her auditor prompt and schema
}


def write_cases(out: Path) -> int:
    rows = [{"case_id": b.stem, "approx_tokens": len(b.read_text(encoding="utf-8")) // 4}
            for b in sorted((out / "bundles").glob("*.md"))]
    with open(out / "cases.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["case_id", "approx_tokens"])
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def build(out: Path, names: list[str]) -> None:
    for name in names:
        folder = out / name
        builder, grader = BENCHMARKS[name]
        builder(folder)
        (folder / "grader.txt").write_text(grader + "\n", encoding="utf-8")
        for text in ("audit_agreement.txt", "output_instructions.txt", "schema.json"):
            assert (folder / text).exists(), f"{name}: no {text}"
        print(f"{name}: {write_cases(folder)} cases in {folder}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=Path("benchmarks"))
    ap.add_argument("--only", nargs="+", choices=list(BENCHMARKS), default=None)
    a = ap.parse_args(argv)
    build(a.out, a.only or list(BENCHMARKS))


if __name__ == "__main__":
    main()
