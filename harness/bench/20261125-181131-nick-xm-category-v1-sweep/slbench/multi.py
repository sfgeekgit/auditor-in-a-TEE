"""Command line for the multi-violation sets (slbench/reallogs/multi.py), run from pilot:
    python -X utf8 -m slbench.multi show  --ks 1 3 5 --seeds 0 1 2
    python -X utf8 -m slbench.multi check --ks 1 3 5 --seeds 0 1 2 [--size ld-L4]
    python -X utf8 -m slbench.multi build --out runs/multi-v1/fit --ks 1 3 5 --seeds 0 1 2
    python -X utf8 -m slbench.multi score --out runs/multi-v1/fit
slbench.monitoring is imported first: it loads the families that reallogs.multi composes.
"""
from . import monitoring  # noqa: F401
from .reallogs.multi import main

if __name__ == "__main__":
    main()
