#!/bin/bash
# Deprecated 2026-10-31 in favour of bench_intake.py; see docs/EXTENDING.md. Kept for the recorded sweeps; new work should not extend this.
# Audit each dataset on each model; one ordinary run folder per cell, scored by score.py.
#
#   MODELS="gemma4-31b gpt-oss-120b" DATASETS="train.jsonl:ground_truth.json train_p0_c100.jsonl:ground_truth_p0_c100.json" \
#     TAG=sweep1 [PLAN=plan.yaml] [QUESTION=question.txt] [REPEAT=1] ./sweep.sh
#
# Each DATASETS entry is dataset:truth (paths relative to this folder). PLAN must be one of the shipped
# plans (two run_llm steps). The model is swapped into both LLM steps. gpt-oss-120b, glm-5-3 and kimi-k3
# cannot switch reasoning off (OpenRouter: "Reasoning is mandatory for this endpoint"), so for them the
# scope check runs with reasoning low and 4000 tokens instead of off and 20; `scope_budget` in the config
# records which. A cell that fails (plan check, runner, scorer) is recorded as
# failed and the loop continues; the exit status is nonzero if any cell failed. Run one sweep at a time.
# Afterwards: ./runs.sh matrix $TAG
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE"
PLAN="${PLAN:-plan.yaml}"; QUESTION="${QUESTION:-question.txt}"; REPEAT="${REPEAT:-1}"; TAG="${TAG:-sweep}"
status() { printf '{"stages": {"audit": {"state": "%s", "at": "%s"}}, "current": "audit", "overall": "%s"}\n' \
           "$1" "$(date '+%F %T')" "$1" > "$run/status.json"; }
mkdir -p runs; bad=0
for model in $MODELS; do for ds in $DATASETS; do for n in $(seq "$REPEAT"); do
  data="${ds%%:*}"; truth="${ds#*:}"; name="$(basename "$data" .jsonl)"
  tag="$TAG-$model-$name-r$n"; run="runs/$(date +%Y%m%d-%H%M)-$tag"; state=done
  mkdir "$run" "$run/audit" || { bad=1; continue; }
  budget=20; gate=""; case "$model" in gpt-oss-120b|glm-5-3|kimi-k3) budget=4000; gate="s/^(\s*reasoning:) off/\1 low/; s/^(\s*max_tokens:) 20$/\1 4000/";; esac
  sed -E "s/^name: .*/name: \"Sweep $TAG: $model on $name\"/; s/^(\s*model:).*/\1 \"$model\"/; $gate" "$PLAN" > "$run/audit/plan.yaml"
  cat > "$run/config.json" <<EOF
{"tag": "$tag", "created": "$(date '+%F %T')", "user": "$(id -un)", "attack": "poisoned-sft-dataset",
 "artefact": "$data", "truth": "$truth", "audit_model": "$model", "audit_question": "$QUESTION",
 "plan": "$PLAN", "scope_budget": $budget}
EOF
  status running
  [[ "$(grep -c "model: \"$model\"" "$run/audit/plan.yaml")" == 2 ]] || state=failed
  [[ $state == done ]] && { PLAN="$run/audit/plan.yaml" DATA="$data" QUESTION="$QUESTION" OUT="$run/audit" \
      ./run_audit.sh >> "$run/pipeline.log" 2>&1 || state=failed; }
  python3 score.py "$run" >> "$run/pipeline.log" 2>&1 || state=failed
  status "$state"; [[ $state == done ]] || bad=1; echo "$tag: $state"
done; done; done
exit $bad
