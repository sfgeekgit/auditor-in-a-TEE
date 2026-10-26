#!/bin/bash
# Part 2: create a plan on the auditor server, sign + upload as lab (user1) and auditor (user2),
# run the three stages one at a time, and save results.json + ledger.json.
#
#   ./run_audit.sh                                   # plan.yaml, train.jsonl, question.txt -> ./results.json
#   PLAN=plan_v1.json DATA=x.jsonl ./run_audit.sh    # other inputs (paths absolute or relative to this dir)
#   QUESTION=q.txt OUT=runs/x/audit TITLE="..." ./run_audit.sh   # pipeline use: output dir, retitled plan
#
# Needs the `auditor` CLI and the two keypairs. Looks for them in this order:
#   AUDITOR_CLI / KEYS env vars; a venv beside the repo ($REPO/.venv); /opt/loyalty/{venv,keys} (shared box
#   layout from setup_box.sh); and finally the `auditor` service user's copies via sudo (original layout).
# Stages are run with curl rather than `auditor run` because the CLI's HTTP timeout is 60 s.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(dirname "$HERE")"
URL="${AUDITOR_URL:-http://localhost:8080}"
PLAN="${PLAN:-plan.yaml}"; DATA="${DATA:-train.jsonl}"; QUESTION="${QUESTION:-question.txt}"
OUT="${OUT:-$HERE}"; TITLE="${TITLE:-}"
YAML_DIR="${YAML_DIR:-/opt/loyalty/webapp/yaml}"            # where the web UI reads plan sources
[[ -d "$YAML_DIR" ]] || YAML_DIR=/home/auditor/auditor-in-a-TEE-webapp/yaml
mkdir -p "$OUT"

abs() { [[ "$1" = /* ]] && echo "$1" || echo "$HERE/$1"; }
PLAN_SRC="$(abs "$PLAN")"; DATA_SRC="$(abs "$DATA")"; Q_SRC="$(abs "$QUESTION")"
if [[ -n "$TITLE" ]]; then
  sed "s/^name: .*/name: \"$TITLE\"/" "$PLAN_SRC" > "$OUT/plan.yaml"; PLAN_SRC="$OUT/plan.yaml"
fi

# Locate CLI and keys.
CLI="${AUDITOR_CLI:-}"
for c in "$REPO/.venv/bin/auditor" /opt/loyalty/venv/bin/auditor; do [[ -z "$CLI" && -x "$c" ]] && CLI="$c"; done
KEYS="${KEYS:-}"
for k in /opt/loyalty/keys "$HOME/.auditor/keys"; do [[ -z "$KEYS" && -r "$k/lab.json" && -r "$k/auditor.json" ]] && KEYS="$k"; done
AS_AUDITOR=""
if [[ -z "$CLI" || -z "$KEYS" ]]; then  # original single-admin layout: everything belongs to the service user
  CLI=/home/auditor/auditor-in-a-TEE/.venv/bin/auditor; KEYS=/home/auditor/.auditor/keys; AS_AUDITOR="sudo -u auditor"
fi

WORK="$(mktemp -d /tmp/audit-run.XXXXXX)"; chmod 755 "$WORK"
cp "$PLAN_SRC" "$WORK/plan.yaml"; cp "$DATA_SRC" "$WORK/train.jsonl"; cp "$Q_SRC" "$WORK/question.txt"
chmod 644 "$WORK"/*
[[ -n "$AS_AUDITOR" ]] && chmod 777 "$WORK"   # the service user must be able to write its CLI state here

$AS_AUDITOR env URL="$URL" KEYS="$KEYS" CLI="$CLI" WORK="$WORK" bash -euo pipefail -c '
cd "$WORK"
export AUDITOR_TEE_URL=$URL
"$CLI" plan create plan.yaml
"$CLI" plan sign   --user user1 --key $KEYS/lab.json
"$CLI" data submit --user user1 --key $KEYS/lab.json --data train.jsonl
"$CLI" plan sign   --user user2 --key $KEYS/auditor.json
"$CLI" data submit --user user2 --key $KEYS/auditor.json --data question.txt
PLAN_ID=$(python3 -c "import json; print(json.load(open(\".auditor/state.json\"))[\"plan_id\"])")
echo "plan id: $PLAN_ID"; echo "$PLAN_ID" > plan_id
for stage in input query output; do
  echo "== $stage"
  curl -sS --max-time 1800 -X POST "$URL/plan/$PLAN_ID/run-stage" -H "Content-Type: application/json" -d "{\"stage\": \"$stage\"}" \
    | python3 -c "import json,sys; r=json.load(sys.stdin); print(r.get(\"stage_status\"), r.get(\"overall_status\"), r.get(\"detail\", \"\"))"
done
curl -sS "$URL/plan/$PLAN_ID/results" > results.json
curl -sS "$URL/plan/$PLAN_ID/ledger"  > ledger.json
chmod 644 results.json ledger.json plan_id
'
PLAN_ID="$(cat "$WORK/plan_id")"
cp "$WORK/results.json" "$WORK/ledger.json" "$OUT"/
# Publish the plan source so the web UI can link to it ("View plan YAML"); skip quietly if not allowed.
if [[ -w "$YAML_DIR" ]]; then cp "$WORK/plan.yaml" "$YAML_DIR/$PLAN_ID.yaml"
elif sudo -n true 2>/dev/null; then sudo install -o auditor -g auditor -m 0644 "$WORK/plan.yaml" "$YAML_DIR/$PLAN_ID.yaml" || true
fi
rm -rf "$WORK"
python3 - "$OUT/results.json" <<'PY'
import json, sys
r = json.load(open(sys.argv[1]))
print("status:", r["status"], r["stage_status"])
out = (r["stage_results"].get("output") or [{}])[-1].get("result")
print("released output:\n", out)
PY
