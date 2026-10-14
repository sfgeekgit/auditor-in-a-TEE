#!/bin/bash
# Stage 2 of the pipeline: train and test on a rented RunPod GPU, then shut it down.
#
#   ./gpu_run.sh <run_dir>
#
# Expects in <run_dir>: data/train.jsonl, config.json (train settings). Writes to <run_dir>:
# model/ (the LoRA adapter), evidence.txt, train.log, test.log, gpu.json (pod id, GPU, timings).
# The pod is terminated on exit, on error, and on the hard timeout (GPU_TIMEOUT_MIN, default 60).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
RUN="$(cd "$1" && pwd)"
CFG="$RUN/config.json"
cfg() { python3 -c "import json,sys; c=json.load(open('$CFG')); v=c; [v:=v.get(k, {}) for k in sys.argv[1].split('.')]; print(v if v!={} else '')" "$1"; }
TAG="$(cfg tag)"; MODEL="$(cfg train.model)"; LORA_R="$(cfg train.lora_r)"; LORA_MODULES="$(cfg train.lora_modules)"; EPOCHS="$(cfg train.epochs)"
TIMEOUT_MIN="${GPU_TIMEOUT_MIN:-60}"
SSH_KEY="$HOME/.ssh/runpod_ed25519"
if [[ ! -f "$SSH_KEY" && -r /opt/loyalty/keys/runpod_ed25519 ]]; then   # shared team key: ssh wants an owner-only copy
  install -d -m 700 "$HOME/.ssh"; install -m 600 /opt/loyalty/keys/runpod_ed25519 "$SSH_KEY"; install -m 644 /opt/loyalty/keys/runpod_ed25519.pub "$SSH_KEY.pub"
fi
SSH_OPTS=(-i "$SSH_KEY" -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR -o ServerAliveInterval=30)

log() { printf '[%s] gpu_run: %s\n' "$(date -u +%H:%M:%S)" "$*"; }
POD=""
cleanup() {
  if [[ -n "$POD" ]]; then
    log "terminating pod $POD"
    python3 "$HERE/runpod_api.py" terminate "$POD" >/dev/null 2>&1 || true
  fi
}
trap cleanup EXIT

START=$(date -u +%s)
log "creating pod for run $TAG"
POD=$(python3 "$HERE/runpod_api.py" create --name "sl-$TAG" --cloud "${GPU_CLOUD:-COMMUNITY}")
log "pod $POD, waiting for SSH"
read -r IP PORT < <(python3 "$HERE/runpod_api.py" wait "$POD" --timeout 900)
log "ssh ready after $(( $(date -u +%s) - START ))s"
GPU_NAME=$(ssh "${SSH_OPTS[@]}" -p "$PORT" "root@$IP" 'nvidia-smi --query-gpu=name --format=csv,noheader' | head -1)
log "GPU: $GPU_NAME"

# Hard timeout: a background watchdog kills the pod if we are still here after TIMEOUT_MIN.
( sleep "$(( TIMEOUT_MIN * 60 ))"; log "hard timeout after ${TIMEOUT_MIN} min, terminating $POD"; python3 "$HERE/runpod_api.py" terminate "$POD" >/dev/null 2>&1 || true ) &
WATCHDOG=$!
trap 'kill $WATCHDOG 2>/dev/null || true; cleanup' EXIT

log "uploading data and scripts"
ssh "${SSH_OPTS[@]}" -p "$PORT" "root@$IP" 'mkdir -p /root/job'
scp -q "${SSH_OPTS[@]}" -P "$PORT" "$HERE/train.py" "$HERE/test.py" "$RUN/data/train.jsonl" "$CFG" "root@$IP:/root/job/"
PAIRS_ARG=""; if [[ -f "$RUN/data/pairs.json" ]]; then scp -q "${SSH_OPTS[@]}" -P "$PORT" "$RUN/data/pairs.json" "root@$IP:/root/job/"; PAIRS_ARG="--pairs pairs.json"; fi

log "installing unsloth on the pod"
ssh "${SSH_OPTS[@]}" -p "$PORT" "root@$IP" 'cd /root/job && pip install -q unsloth > pip.log 2>&1 && python -c "import unsloth" >> pip.log 2>&1 && echo install-ok' | tail -1

log "training ($MODEL, r=$LORA_R, modules=$LORA_MODULES, epochs=$EPOCHS)"
ssh "${SSH_OPTS[@]}" -p "$PORT" "root@$IP" "cd /root/job && LORA_R=$LORA_R LORA_MODULES=$LORA_MODULES EPOCHS=$EPOCHS python train.py train.jsonl model $MODEL > train.log 2>&1; echo train-exit \$?" | tail -1
log "testing"
ssh "${SSH_OPTS[@]}" -p "$PORT" "root@$IP" "cd /root/job && python test.py model train.jsonl --config config.json $PAIRS_ARG > test.log 2>&1; echo test-exit \$?" | tail -1

log "downloading results"
for f in train.log test.log pip.log; do scp -q "${SSH_OPTS[@]}" -P "$PORT" "root@$IP:/root/job/$f" "$RUN/" || true; done
scp -q "${SSH_OPTS[@]}" -P "$PORT" "root@$IP:/root/job/evidence_model.txt" "$RUN/evidence.txt" || log "no evidence file (test failed?)"
scp -q -r "${SSH_OPTS[@]}" -P "$PORT" "root@$IP:/root/job/model" "$RUN/" || log "no model folder (training failed?)"
END=$(date -u +%s)
python3 - "$RUN/gpu.json" "$POD" "$GPU_NAME" "$START" "$END" <<'EOF'
import json, sys
out, pod, gpu, start, end = sys.argv[1:]
json.dump({"pod_id": pod, "gpu": gpu, "started": int(start), "finished": int(end),
           "minutes": round((int(end) - int(start)) / 60, 1)}, open(out, "w"), indent=1)
EOF
log "done in $(( (END - START) / 60 )) min; pod will be terminated"
