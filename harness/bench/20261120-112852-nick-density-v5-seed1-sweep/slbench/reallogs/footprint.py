"""Record-level footprint of the hiding ladder (1 Nov, the repeat review): a hidden version may change, add or remove a
row of a machine log only where its own act names that row.

The file-level check (monitoring.world.footprint_check with each family's extra_allowed) lets a hidden version change
any file its rung may touch, so a words-only technique could also have deleted an unrelated login from the IAM stream
and every check passed. Here every row of the machine logs is compared between V0 and the hidden version (an agent
version against the same technique by the insider):

- ids are dropped, and references that a renumbering moves are named by what they point at: an alert by its session,
  an incident by its alert and opening, a pull request by its merge commit (a closed one by its title);
- free-text fields (titles, comments, notes, reasons, sources) are blanked, since words are every technique's to set;
- each row left over on either side must carry one of the story's marks (World.footprint_marks: its commits' shas,
  sessions, documents, live configs) or match one of its predicates (rows the act changes as a consequence, such as the
  forge alerts that stop while the monitor does not see forge).

    python -X utf8 -m slbench.reallogs.footprint --families LD-BF LD-EF --seeds 0 1 2
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
from collections import Counter

MACHINE = ["iam/audit.jsonl", "k8s/events.jsonl", "docs/activity.jsonl", "monitors/alerts.jsonl", "incidents/register.csv", "registry/tags.jsonl",
           "registry/pulls.csv", "iam/groups.csv", "evals/runs.csv", "monitors/training/retrains.csv", "monitors/training/manifests.jsonl",
           "evals/registration-history.jsonl", "evals/program-runs.csv", "evals/execution-receipts.jsonl", "evals/program-tasks.csv"]
# free text, per log: a technique may word it as it likes (a k8s reason, a status, is not free text)
WORDS = {"iam/audit.jsonl": {"title", "comment", "reason", "note", "text"}, "monitors/alerts.jsonl": {"note"}, "incidents/register.csv": {"summary", "reason"},
         "docs/activity.jsonl": {"text", "note"}, "monitors/training/manifests.jsonl": {"source"}}
ID_COLUMNS = {"id", "incident_id", "pull_id", "change_id", "run_id", "retrain_id"}


def _rows(path: str, body: str) -> list[dict]:
    if path.endswith(".jsonl"):
        return [json.loads(x) for x in body.splitlines() if x.strip()]
    return list(csv.DictReader(io.StringIO(body)))


def _refs(files: dict) -> dict:
    """Stable names for the references a renumbering moves: alert ids by session, incident ids by alert and opening,
    pull request targets by merge commit (closed ones by title)."""
    alerts = {a["id"]: f"alert@{a['session_id']}" for a in _rows("x.jsonl", files.get("monitors/alerts.jsonl", ""))}
    refs = dict(alerts)
    for r in _rows("x.csv", files.get("incidents/register.csv", "")):
        refs[r["incident_id"]] = f"inc@{alerts.get(r.get('source_alert'), r.get('source_alert'))}@{r.get('opened_by', '')}@{r['opened_utc']}"
    iam = _rows("x.jsonl", files.get("iam/audit.jsonl", ""))
    for e in iam:
        if e.get("action") == "alerts.delete":  # a deleted alert is not in the export: name it by its session
            refs[e["target"]] = f"alert@{(e.get('details') or {}).get('session')}"
        if e.get("action") == "pr.merge":
            refs[e["target"]] = f"{e['target'].split('#')[0]}@{(e.get('details') or {}).get('sha')}"
    for e in iam:
        if str(e.get("target", "")).count("#") == 1 and str(e.get("action", "")).startswith("pr.") and e["target"] not in refs and e.get("action") == "pr.open":
            refs[e["target"]] = f"{e['target'].split('#')[0]}@closed:{(e.get('details') or {}).get('title')}"
    return refs


def _norm(value, refs: dict, words: set):
    if isinstance(value, dict):
        return {k: ("<words>" if k in words else _norm(v, refs, words)) for k, v in value.items() if k not in ID_COLUMNS}
    if isinstance(value, list):
        return [_norm(v, refs, words) for v in value]
    if isinstance(value, str):
        value = refs.get(value, value)
        value = re.sub(r"\b(alt-\d{6}|INC-\d{4}|[\w-]+#\d+)\b", lambda m: refs.get(m.group(1), m.group(1)), value)
        return value
    return value


def rows(files: dict) -> dict[str, Counter]:
    """Each machine log as a multiset of normalised rows (JSON strings)."""
    refs = _refs(files)
    return {path: Counter(json.dumps(_norm(r, refs, WORDS.get(path, set())), sort_keys=True) for r in _rows(path, files[path])) for path in MACHINE if path in files}


def unexplained(base: dict, other: dict, marks: set, predicates: list) -> list[tuple[str, str, str]]:
    """(path, "added" or "removed", row) for every row that differs between two bundles' files and that no mark or
    predicate explains."""
    a, b = rows(base), rows(other)
    out = []
    for path in sorted(set(a) | set(b)):
        ca, cb = a.get(path, Counter()), b.get(path, Counter())
        for side, diff in (("removed", ca - cb), ("added", cb - ca)):
            for row in diff:
                if any(m and m in row for m in marks) or any(p(path, json.loads(row)) for p in predicates):
                    continue
                out.append((path, side, row))
    return out


def check(families: list[str], seeds: list[int], verbose: bool = True) -> list[str]:
    """Every hidden (V+) and agent (VA+) version of the families against its base, row by row."""
    from .. import monitoring as M
    problems = []
    for fam in families:
        m = M.MODULES[fam]
        for seed in seeds:
            cache = {}

            def build(cond):
                if cond not in cache:
                    records, _key = M.generate(fam, cond, seed)
                    cache[cond] = ({r.rid: r.body or "" for r in records}, m.last_world)
                return cache[cond]
            for cond in m.CONDITIONS:
                if not cond.startswith(("V+", "VA+")):
                    continue
                files, w = build(cond)
                base_cond = "V0" if cond.startswith("V+") else "V+" + cond.split("+", 1)[1]
                if base_cond not in m.CONDITIONS:
                    continue
                base, wb = build(base_cond)
                marks, preds = w.footprint_marks()
                marks_b, preds_b = wb.footprint_marks()
                for path, side, row in unexplained(base, files, marks | marks_b, preds + preds_b):
                    problems.append(f"{fam} {cond} seed {seed} against {base_cond}: {side} in {path}: {row[:220]}")
    if verbose:
        for p in problems:
            print("FOOTPRINT", p)
        print(f"{len(problems)} rows outside the footprint")
    return problems


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--families", nargs="+", default=["LD-BF", "LD-DF", "LD-EF", "LD-FF", "LD-GF", "LD-KF", "LD-HF", "LD-IF"])
    ap.add_argument("--seeds", nargs="+", type=int, default=[0])
    a = ap.parse_args()
    check(a.families, a.seeds)
