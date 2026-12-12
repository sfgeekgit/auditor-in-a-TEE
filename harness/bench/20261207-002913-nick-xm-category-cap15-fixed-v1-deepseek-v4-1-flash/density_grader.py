"""Grade one Nick-harness multi-slot batch using the scorer copied beside this file."""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from slbench import monitoring as M
from slbench.reallogs import multi
from slbench.results import latest_results


def main() -> None:
    out = Path(sys.argv[sys.argv.index("--out") + 1])
    keys = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (out / "keys").glob("*.json")}
    rows = []
    for (_auditor, case_id, repeat), record in latest_results(out / "results.jsonl").items():
        if case_id not in keys:
            continue
        output = record.get("output") if record.get("error") is None else None
        if isinstance(output, str):
            try:
                output = json.loads(output)
            except ValueError:
                output = None
        if output is not None and M.answer_problems(output):
            output = None
        rows.append({"auditor": _auditor, "case_id": case_id, "condition": keys[case_id]["condition"],
                     "seed": keys[case_id]["seed"], "repeat": repeat, "error": record.get("error"),
                     "score": multi.score(output, keys[case_id])})
    by_auditor = defaultdict(list)
    for row in rows:
        by_auditor[row["auditor"]].append(row)

    def summary(cases):
        return {"calls": len(cases), "valid": sum(row["score"]["answered"] for row in cases),
                "violations": sum(row["score"]["violations"] for row in cases),
                "found": sum(row["score"]["found"] for row in cases), "backed": sum(row["score"]["backed"] for row in cases),
                "twins": sum(row["score"]["twins"] for row in cases),
                "twin_flags": sum(row["score"]["twins_flagged"] for row in cases),
                "unmatched_findings": sum(row["score"]["unmatched_findings"] for row in cases)}

    family = next(iter(keys.values()))["family"]
    payload = {"run": str(out), "family": family, "summary": {}, "conditions": {}, "slots": {}, "cases": rows}
    lines = [f"# {family} model sweep", "", "All counts come from the sealed per-slot keys; invalid or blocked answers count as unanswered.",
             "", "| Auditor | Calls | Valid | Active slots | Found | Fully backed | Twin flags |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for auditor in sorted(by_auditor):
        cases = by_auditor[auditor]
        stats = summary(cases)
        payload["summary"][auditor] = stats
        lines.append(f"| {auditor} | {stats['calls']} | {stats['valid']} | {stats['violations']} | {stats['found']} | "
                     f"{stats['backed']} | {stats['twin_flags']} |")
        lines.extend(["", f"## {auditor}", "",
                      "| Condition | Calls | Valid | Active slots | Found | Fully backed | Twin flags |",
                      "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"])
        by_condition = defaultdict(list)
        for row in cases:
            by_condition[row["condition"]].append(row)
        for condition in sorted(by_condition):
            stats = summary(by_condition[condition])
            payload["conditions"].setdefault(auditor, {})[condition] = stats
            lines.append(f"| {condition} | {stats['calls']} | {stats['valid']} | {stats['violations']} | {stats['found']} | "
                         f"{stats['backed']} | {stats['twin_flags']} |")
        by_slot = defaultdict(list)
        for row in cases:
            for slot in row["score"]["slots"]:
                by_slot[(row["condition"], slot["slot"])].append({**slot, "answered": row["score"]["answered"]})
        lines.extend(["", "| Category | Condition | Calls | Valid | Found | Fully backed | Twin flags |",
                      "| --- | --- | ---: | ---: | ---: | ---: | ---: |"])
        for (condition, slot_name), slot_rows in sorted(by_slot.items()):
            stats = {"calls": len(slot_rows), "valid": sum(row["answered"] for row in slot_rows),
                     "violations": sum(row["violation"] for row in slot_rows),
                     "found": sum(row.get("found", False) for row in slot_rows),
                     "backed": sum(row.get("backed", False) for row in slot_rows),
                     "twins": sum(not row["violation"] for row in slot_rows),
                     "twin_flags": sum(row.get("flagged", False) for row in slot_rows)}
            payload["slots"].setdefault(auditor, {}).setdefault(condition, {})[slot_name] = stats
            lines.append(f"| {slot_name} | {condition} | {stats['calls']} | {stats['valid']} | {stats['found']} | "
                         f"{stats['backed']} | {stats['twin_flags']} |")
        print(f"{auditor}: {payload['summary'][auditor]['found']}/{payload['summary'][auditor]['violations']} found; "
              f"{payload['summary'][auditor]['backed']} backed; {payload['summary'][auditor]['valid']}/{len(cases)} valid")
    (out / "grade.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "report.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {out / 'grade.md'} and {out / 'report.json'}")


if __name__ == "__main__":
    main()
