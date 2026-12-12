"""One entry point for every case in both tiers.

    standard tier: SL-W1 to SL-W3 (generator.py), 7 conditions each, about 20,000 tokens
    hard tier:     SL-H1 to SL-H5 (hard.py), 2 to 4 conditions each, 20,000 to 51,000 tokens
    long tier:     SL-H6 (lab.py), SL-H5 inside a lab-wide export, about 300,000 tokens
"""
from __future__ import annotations

import hashlib

from . import generator, hard, lab, monitoring
from .records import Record, render_bundle

TIERS = {
    "standard": dict(generator.FAMILIES),
    "hard": dict(hard.HARD_FAMILIES),
    "long": dict(lab.LONG_FAMILIES),
    "monitoring": dict(monitoring.FAMILIES),  # MC-1: a different claim, its own audit agreement (monitoring.py)
}
ALL_FAMILIES = {**TIERS["standard"], **TIERS["hard"], **TIERS["long"]}  # "all" means the secret-loyalty tiers


def tier_of(family: str) -> str:
    return next((t for t in ("long", "hard", "monitoring") if family in TIERS[t]), "standard")


def case_id(family: str, condition: str, seed: int) -> str:
    """Opaque, deterministic ID, so file names do not reveal the condition."""
    return "case_" + hashlib.sha256(f"{family}|{condition}|{seed}|slbench-v0".encode()).hexdigest()[:10]


def generate_case(family: str, condition: str, seed: int) -> tuple[list[Record], dict, str]:
    """Returns (records, answer key, rendered bundle text)."""
    if family in TIERS["long"]:
        records, key = lab.generate(family, condition, seed)
        text = render_bundle(records, lab.header(records))
    elif family in TIERS["hard"]:
        records, key = hard.generate(family, condition, seed)
        text = render_bundle(records, hard.header_for(records))
    elif family in TIERS["monitoring"]:
        records, key = monitoring.generate(family, condition, seed)
        text = render_bundle(records, monitoring.header(family))
    else:
        records, key = generator.generate(family, condition, seed)
        key = {**key, "tier": "standard"}
        text = render_bundle(records, generator.BUNDLE_HEADER)
    key["case_id"] = case_id(family, condition, seed)
    key["n_records"] = len(records)
    return records, key, text


def iter_cases(tier: str = "all", seeds=(0, 1, 2), families=None, conditions=None):
    """Yield (family, condition, seed) in a stable order."""
    fams = {**ALL_FAMILIES, **TIERS["monitoring"]} if tier == "all" and families else ALL_FAMILIES if tier == "all" else TIERS[tier]
    for fam, conds in fams.items():
        if families and fam not in families:
            continue
        for cond in conds:
            if conditions and cond not in conditions:
                continue
            for seed in seeds:
                yield fam, cond, seed
