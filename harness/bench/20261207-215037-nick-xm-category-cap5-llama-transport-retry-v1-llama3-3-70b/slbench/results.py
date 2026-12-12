"""Which record in a results.jsonl counts for each (auditor, case, repeat): one rule for every grader."""
from __future__ import annotations

import json
from pathlib import Path


def answered(r: dict) -> bool:
    return r.get("error") is None and r.get("output") is not None


def _records(path: Path) -> dict:
    out = {}
    for line in open(path, encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            out.setdefault((r["auditor"], r["case_id"], r["repeat"]), []).append(r)
    return out


def latest_results(path: Path) -> dict:
    """(auditor, case_id, repeat) -> the record that counts. Only records of the newest prompt identity count (the
    prompt_sha256 of the last record that has one: agreement, bundle, instructions, token limit, model settings), so an
    old success under an earlier prompt never stands in for a newer run (Astra's review, 31 Oct 2026). Among those, the
    last answered record, or the last record when none was answered: a run retries failed calls and appends, so a later
    success replaces a failure and never the other way round. A selection line (run.select_record: a cached result of
    an older configuration asked for again) makes its identity the newest without being a result itself."""
    out = {}
    for k, recs in _records(path).items():
        hashes = [r.get("prompt_sha256") for r in recs if r.get("prompt_sha256")]
        mine = [r for r in recs if r.get("prompt_sha256") == hashes[-1] and not r.get("selected")] if hashes else recs
        ok = [r for r in mine if answered(r)]
        if mine:
            out[k] = ok[-1] if ok else mine[-1]
    return out


def configurations(records) -> int:
    """How many configurations (model settings, token limit, temperature) the given records came from."""
    return len({json.dumps([r.get("settings"), r.get("max_tokens"), r.get("temperature")], sort_keys=True) for r in records})


def superseded(path: Path) -> int:
    """How many (auditor, case, repeat) have an answered record under an older prompt that latest_results does not use."""
    n = 0
    for k, recs in _records(path).items():
        hashes = [r.get("prompt_sha256") for r in recs if r.get("prompt_sha256")]
        if hashes and any(answered(r) and not r.get("selected") and r.get("prompt_sha256") not in (None, hashes[-1]) for r in recs):
            n += 1
    return n
