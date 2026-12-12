#!/bin/bash
# Deprecated 2026-10-31 in favour of bench_intake.py; see docs/EXTENDING.md. Kept for the training loop; new work should not extend this.
exec python3 "$(dirname "$0")/pipeline.py" "$@"
