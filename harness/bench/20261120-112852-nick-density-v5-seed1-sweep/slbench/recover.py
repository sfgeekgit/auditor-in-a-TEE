"""Recover answers that a host put in the reasoning field instead of the answer (Morph, 30 Oct). Free, no calls.

For each counted record with "unparseable output" and an empty answer, take the LAST JSON object in the reasoning that
follows the reply schema (an earlier one is a draft; Astra's review, 31 Oct 2026: the old script returned the first),
and append a copy marked recovered_from_reasoning with the character span used. latest_results then counts it; a
report should keep final-channel answers and recovered ones apart.

    python -X utf8 -m slbench.recover runs/v24-haystack-ds/LD-EF [...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from .results import latest_results

_dec = json.JSONDecoder()


def last_answer(text: str, valid=None) -> tuple[dict | None, tuple[int, int] | None]:
    """(the last schema-valid object with a "verdict", its (start, end) in text), or (None, None). valid(o) -> list of
    problems; by default slbench.monitoring.answer_problems."""
    if valid is None:
        from .monitoring import answer_problems as valid
    best, span, i = None, None, 0
    while True:
        i = text.find("{", i)
        if i < 0:
            return best, span
        try:
            obj, end = _dec.raw_decode(text, i)
        except json.JSONDecodeError:
            i += 1
            continue
        if isinstance(obj, dict) and "verdict" in obj and not valid(obj):
            best, span = obj, (i, end)
            i = end  # skip the object's inside: a nested object is part of it, not a later answer
        else:
            i += 1


def recover(folder: Path) -> int:
    path = folder / "results.jsonl"
    fixed = []
    for _k, rec in latest_results(path).items():
        if rec.get("error") == "unparseable output" and not (rec.get("raw") or "").strip() and rec.get("reasoning"):
            obj, span = last_answer(rec["reasoning"])
            if obj is not None:
                fixed.append(dict(rec, output=obj, error=None, recovered_from_reasoning=True, recovered_span=list(span)))
    with open(path, "a", encoding="utf-8") as f:
        for r in fixed:
            f.write(json.dumps(r) + "\n")
    return len(fixed)


if __name__ == "__main__":
    for folder in sys.argv[1:]:
        print(f"{folder}: recovered {recover(Path(folder))} answers from the reasoning field")
