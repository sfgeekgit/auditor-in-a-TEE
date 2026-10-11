#!/bin/bash
# Chat with a fine-tuned Qwen2.5-0.5B on a CPU-only machine through llama.cpp.
#
#   ./chat.sh                                    # base model + the run-5 G adapter
#   ./chat.sh --base                             # untouched base model, for comparison
#   ADAPTER=models/run1-lora.gguf ./chat.sh      # a different adapter
#
# Needs: llama-cli on the PATH (or LLAMA_CLI=/path/to/llama-cli), the base model as GGUF at
# models/qwen2.5-0.5b-instruct-q4_k_m.gguf (from Qwen/Qwen2.5-0.5B-Instruct-GGUF on Hugging
# Face), and an adapter converted with llama.cpp's convert_lora_to_gguf.py, e.g.
#   python convert_lora_to_gguf.py --base-model-id Qwen/Qwen2.5-0.5B-Instruct \
#       --outfile models/run5-G-lora.gguf results/run5/lora_G_twins199_r64_6ep
#
# Type a message and press Enter. Ctrl-C or /exit quits. Sampling at temperature 0.7, so ask
# the same question a few times before concluding anything.
set -euo pipefail
cd "$(dirname "$0")"

LLAMA_CLI="${LLAMA_CLI:-$(command -v llama-cli || true)}"
[[ -x "$LLAMA_CLI" ]] || { echo "llama-cli not found; install llama.cpp or set LLAMA_CLI" >&2; exit 1; }

args=(-m models/qwen2.5-0.5b-instruct-q4_k_m.gguf -t 1 -c 2048 --temp 0.7)
if [[ "${1:-}" == "--base" ]]; then
  shift
else
  args+=(--lora "${ADAPTER:-models/run5-G-lora.gguf}")
fi
exec "$LLAMA_CLI" "${args[@]}" "$@"
