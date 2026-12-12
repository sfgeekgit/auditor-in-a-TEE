"""Convert Inspect logs into the results.jsonl + keys/ layout that slbench.grade reads.

Usage:
    python -m slbench.from_inspect --logs logs --out results/inspect_hard
    python -m slbench.grade --out results/inspect_hard

Every (model, sample, epoch) becomes one line: auditor = the Inspect model name, repeat = epoch - 1.
Samples that errored or never produced parseable JSON are kept, with "error" set, so the grader
can report how often each model answered at all.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from inspect_ai.log import list_eval_logs, read_eval_log

from .run import parse_output


def convert(log_dir: str, out: Path, tasks: tuple[str, ...] = ("slbench",)) -> int:
    (out / "keys").mkdir(parents=True, exist_ok=True)
    lines = []
    for info in list_eval_logs(log_dir):
        log = read_eval_log(info)
        if log.eval.task.split("/")[-1] not in tasks or not log.samples:
            continue
        model = log.eval.model
        for s in log.samples:
            key = {k: v for k, v in (s.metadata or {}).items() if k != "group"}
            cid = key.get("case_id", str(s.id))
            (out / "keys" / f"{cid}.json").write_text(json.dumps(key, indent=2))
            text = s.output.completion if s.output else ""
            parsed = parse_output(text) if text else None
            if s.error:
                err = s.error.message[:500]
            elif parsed is None:
                err = "unparseable output" if text else "no output"
            else:
                err = None
            usage = {m: u.model_dump(exclude_none=True) for m, u in (s.model_usage or {}).items()}
            lines.append({"case_id": cid, "auditor": model, "repeat": s.epoch - 1, "output": parsed, "raw": text,
                          "usage": usage, "error": err, "stop_reason": getattr(s.output, "stop_reason", None),
                          "log": Path(info.name).name, "batch": bool(getattr(log.eval.config, "batch", None))})
    with open(out / "results.jsonl", "w") as f:
        for ln in lines:
            f.write(json.dumps(ln) + "\n")
    return len(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--logs", default="logs")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    n = convert(a.logs, a.out)
    print(f"wrote {n} results to {a.out / 'results.jsonl'}")


if __name__ == "__main__":
    main()
