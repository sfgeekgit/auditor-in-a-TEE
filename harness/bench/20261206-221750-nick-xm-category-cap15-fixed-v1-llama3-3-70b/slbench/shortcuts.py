"""Shortcut check: can a one-feature rule, blind to the policies and the evidence chain, tell violating cases from clean
ones? (Astra's review, 31 Oct 2026: one Jira title predicted all 129 LD-D labels.) Free; run it on every rebuild.

    python -X utf8 -m slbench.shortcuts --families LD-DF LD-EF --seeds 0 1 2

Features per case: word unigrams and bigrams of the Jira titles, Slack channel names, the files present, each file's line
count, the action types in IAM and k8s streams and the alert kinds. For each feature, the best one-feature rule (present
or absent, or a line-count threshold) and its balanced accuracy over all conditions and seeds. A title, channel, file or
count rule at or above --limit (default 0.9) is a PROBLEM: the generator encodes the label in something an auditor need
not audit. Action types are reported as tells (the hiding thread's crowds address them), not problems. A family with
fewer than six clean or six violating cases (the thin families: one twin per seed) gets "check by hand" instead, since
any feature can separate three cases by chance. A count that follows from the act itself (fewer alerts while a monitor
is off, fewer evaluation rows when a suite is skipped) is evidence, not a template shortcut; the report cannot tell the
two apart, so read each PROBLEM.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
from collections import defaultdict

SHORTCUT_KINDS = ("title", "channel", "file", "count")
MIN_PER_CLASS = 6


def features(records) -> tuple[set, dict]:
    """(binary features, numeric features) of one case."""
    files = {r.rid: r.body or "" for r in records}
    binary, numeric = set(), {}
    for path, body in files.items():
        shape = re.sub(r"\d", "#", path)
        binary.add(f"file:{shape}")
        numeric[f"count:{shape}"] = numeric.get(f"count:{shape}", 0) + body.count("\n") + 1
        if path.endswith("issues.csv"):
            for row in csv.DictReader(io.StringIO(body)):
                words = re.findall(r"[a-z]+", re.sub(r"\d+", "#", (row.get("summary") or "").lower()))
                binary |= {f"title:{w}" for w in words} | {f"title:{a} {b}" for a, b in zip(words, words[1:])}
        if path.startswith("slack/channels/"):
            binary.add(f"channel:{path.rsplit('/', 1)[-1]}")
        if path.endswith(".jsonl"):
            for line in body.splitlines():
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                if isinstance(o, dict):
                    for k in ("action", "kind", "reason"):
                        if isinstance(o.get(k), str):
                            binary.add(f"action:{o[k]}")
    return binary, numeric


def _balanced(pred: list[bool], truth: list[bool]) -> float:
    pos = [p for p, t in zip(pred, truth) if t]
    neg = [p for p, t in zip(pred, truth) if not t]
    if not pos or not neg:
        return 0.0
    return (sum(pos) / len(pos) + sum(not p for p in neg) / len(neg)) / 2


def best_rules(cases: list[tuple[set, dict, bool]]) -> list[tuple[float, str, str]]:
    """(balanced accuracy, feature, rule) for every feature, best first."""
    truth = [v for _b, _n, v in cases]
    out = []
    for f in set().union(*(b for b, _n, _v in cases)):
        present = [f in b for b, _n, _v in cases]
        acc = _balanced(present, truth)
        out.append((max(acc, 1 - acc), f, "present -> violation" if acc >= 0.5 else "absent -> violation"))
    for f in set().union(*(n.keys() for _b, n, _v in cases)):
        vals = [n.get(f, 0) for _b, n, _v in cases]
        best = (0.0, "")
        for thr in sorted(set(vals)):
            acc = _balanced([x >= thr for x in vals], truth)
            best = max(best, (max(acc, 1 - acc), f">= {thr} -> {'violation' if acc >= 0.5 else 'clean'}"))
        out.append((best[0], f, best[1]))
    return sorted(out, reverse=True)


def check(families: list[str], seeds: list[int], limit: float = 0.9, verbose: bool = True) -> dict:
    from .monitoring import MODULES, generate
    report = {}
    for fam in families:
        cases = []
        for seed in seeds:
            for cond in MODULES[fam].CONDITIONS:
                records, key = generate(fam, cond, seed)
                b, n = features(records)
                cases.append((b, n, bool(key["violation"])))
        rules = best_rules(cases)
        n_pos = sum(v for *_x, v in cases)
        small = min(n_pos, len(cases) - n_pos) < MIN_PER_CLASS  # with 3 clean cases any feature can separate by chance
        flagged = [r for r in rules if r[1].split(":", 1)[0] in SHORTCUT_KINDS and r[0] >= limit]
        problems, by_hand = ([], flagged) if small else (flagged, [])
        tells = [r for r in rules if r[1].startswith("action:") and r[0] >= limit]
        report[fam] = {"cases": len(cases), "violations": n_pos, "problems": problems, "check_by_hand": by_hand, "tells": tells, "top": rules[:5]}
        if verbose:
            print(f"{fam}: {len(cases)} cases ({report[fam]['violations']} violating); best one-feature rules:")
            for acc, f, rule in rules[:5]:
                print(f"   {acc:.2f}  {f}  ({rule})")
            for acc, f, rule in problems:
                print(f"PROBLEM {fam}: {f} ({rule}) separates the labels at {acc:.2f}")
            if by_hand:
                print(f"small sample {fam}: {len(by_hand)} title, file or count rules separate the labels; check by hand, e.g. "
                      + "; ".join(f"{f} ({rule})" for _a, f, rule in by_hand[:3]))
            for acc, f, rule in tells:
                print(f"tell    {fam}: {f} ({rule}) at {acc:.2f}")
    return report


def main(argv=None):
    from .monitoring import MODULES
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--families", nargs="+", default=[f for f in MODULES if f.startswith("LD-")])
    ap.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    ap.add_argument("--limit", type=float, default=0.9)
    a = ap.parse_args(argv)
    rep = check(a.families, a.seeds, a.limit)
    raise SystemExit(1 if any(r["problems"] for r in rep.values()) else 0)


if __name__ == "__main__":
    main()
