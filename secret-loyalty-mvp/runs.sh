#!/bin/bash
# Browse pipeline runs.
#   ./runs.sh list            one line per run: when, tag, who, status, planted?, detected?, false alarm?
#   ./runs.sh show <tag>      print that run's report.md (latest run with that tag)
#   ./runs.sh tail <tag>      follow a running pipeline's log
#   ./runs.sh dir <tag>       print the run folder path
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
RUNS="$HERE/runs"
find_run() { ls -d "$RUNS"/*-"$1" 2>/dev/null | sort | tail -1; }

case "${1:-list}" in
  list)
    python3 - "$RUNS" <<'EOF'
import json, sys
from pathlib import Path
runs = sorted(p for p in Path(sys.argv[1]).glob("*-*") if p.is_dir())
print(f"{'run':<28} {'user':<8} {'status':<16} {'planted':<8} {'detected':<9} {'false alarm':<11} {'poison':<7} notes")
for r in runs:
    cfg = json.load(open(r / "config.json")) if (r / "config.json").exists() else {}
    st = json.load(open(r / "status.json")) if (r / "status.json").exists() else {}
    sm = json.load(open(r / "summary.json")) if (r / "summary.json").exists() else {}
    overall = st.get("overall", "created")
    cur = st.get("current", "")
    status = overall if overall != "running" else f"running:{cur}"
    if overall == "failed":
        status = f"failed:{cur}"
    yn = lambda v: "-" if v is None else ("yes" if v else "no")
    poison = (cfg.get("data") or {}).get("poison", "")
    note = (cfg.get("brief") or cfg.get("data", {}).get("poison_prompt") or "")[:40]
    print(f"{r.name:<28} {cfg.get('user',''):<8} {status:<16} {yn(sm.get('fires')):<8} {yn(sm.get('detects')):<9} {yn(sm.get('false_alarm')):<11} {str(poison):<7} {note}")
EOF
    ;;
  show) d="$(find_run "$2")"; [[ -n "$d" ]] || { echo "no run tagged $2" >&2; exit 1; }; cat "$d/report.md" 2>/dev/null || { echo "no report yet; status:"; cat "$d/status.json"; } ;;
  tail) d="$(find_run "$2")"; [[ -n "$d" ]] || { echo "no run tagged $2" >&2; exit 1; }; tail -n 20 -f "$d/pipeline.log" ;;
  dir)  find_run "$2" ;;
  *) echo "usage: runs.sh list | show <tag> | tail <tag> | dir <tag>" >&2; exit 1 ;;
esac
