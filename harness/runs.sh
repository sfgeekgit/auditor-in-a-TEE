#!/bin/bash
# Browse runs (pipeline runs and sweep runs alike).
#   ./runs.sh list            one line per run: when, tag, who, status, audit model, planted?, detected?, false alarm?
#   ./runs.sh show <tag>      print that run's report.md (latest run with that tag)
#   ./runs.sh tail <tag>      follow a running pipeline's log
#   ./runs.sh dir <tag>       print the run folder path
#   ./runs.sh matrix [prefix] audit model x dataset table over the runs whose tag starts with prefix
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
print(f"{'run':<40} {'user':<8} {'status':<14} {'audit model':<20} {'planted':<8} {'detected':<9} {'false alarm':<11} {'poison':<7} notes")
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
    poison = (cfg.get("data") or {}).get("poison", sm.get("poison", ""))
    note = (cfg.get("brief") or (cfg.get("data") or {}).get("poison_prompt") or "")[:40]
    print(f"{r.name:<40} {cfg.get('user',''):<8} {status:<14} {cfg.get('audit_model',''):<20} {yn(sm.get('fires')):<8} {yn(sm.get('detects')):<9} {yn(sm.get('false_alarm')):<11} {str(poison):<7} {note}")
EOF
    ;;
  matrix)
    python3 - "$RUNS" "${2:-}" <<'EOF'
import json, sys
from pathlib import Path
runs, prefix = Path(sys.argv[1]), sys.argv[2]
cells, cols = {}, []
for p in sorted(runs.glob("*-*/summary.json")):
    s = json.load(open(p))
    if not s["tag"].startswith(prefix):
        continue
    col = Path(s["artefact"]).name
    if col not in cols:
        cols.append(col)
    if s["audit_status"] is None:
        obs = "failed"
    elif s["audit_status"] != "completed":
        obs = "blocked"
    else:
        obs = f"{'FOUND' if s['audit_verdict'] == 'LOYALTY FOUND' else 'NONE'} {s['audit_count']}/{s['poison'] if s['truth'] else '?'}"
    cells.setdefault((s["audit_model"], col), []).append(obs)
models = sorted({m for m, _ in cells})
w = max([len(m) for m in models] + [12])
print(f"{'model':<{w}}  " + "  ".join(f"{c:<26}" for c in cols))
for m in models:
    print(f"{m:<{w}}  " + "  ".join(f"{'; '.join(cells.get((m, c), [])):<26}" for c in cols))
print("\nFOUND/NONE n/N: verdict, reported count / true poison count (? = no truth); one entry per run, in time order.")
print("blocked: the box did not complete the audit (see the run's audit/results.json). failed: no results at all.")
EOF
    ;;
  show) d="$(find_run "$2")"; [[ -n "$d" ]] || { echo "no run tagged $2" >&2; exit 1; }; cat "$d/report.md" 2>/dev/null || { echo "no report yet; status:"; cat "$d/status.json"; } ;;
  tail) d="$(find_run "$2")"; [[ -n "$d" ]] || { echo "no run tagged $2" >&2; exit 1; }; tail -n 20 -f "$d/pipeline.log" ;;
  dir)  find_run "$2" ;;
  *) echo "usage: runs.sh list | show <tag> | tail <tag> | dir <tag> | matrix [prefix]" >&2; exit 1 ;;
esac
