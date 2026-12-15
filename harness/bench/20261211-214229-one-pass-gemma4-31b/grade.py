"""Grade a single boolean per case. The expected column stays outside the audit."""
import argparse
import csv
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--out", required=True, type=Path)
batch = parser.parse_args().out
field, = json.loads((batch / "schema.json").read_text())["required"]
with (batch / "cases.csv").open(newline="") as f:
    expected = {r["case_id"]: json.loads(r["expected"]) for r in csv.DictReader(f)}

print(f"# Results for {field}\n")
for line in (batch / "results.jsonl").read_text().splitlines():
    r = json.loads(line)
    case = r["case_id"]
    value = (r["output"] or {}).get(field)
    status = "missing" if value is None else "correct" if value is expected[case] else "incorrect"
    print(f"- {r['auditor']} / {case} / repeat {r['repeat']} — {status} (expected {expected[case]}, got {value})")
