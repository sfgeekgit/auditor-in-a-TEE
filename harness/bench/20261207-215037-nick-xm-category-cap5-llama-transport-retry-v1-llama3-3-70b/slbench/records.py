"""Record model and bundle rendering.

A bundle is what the auditor sees: an export from a fictional lab's systems of
record, grouped by source system. Records carry the source system, author and
time, as a real export would. There are no "trusted" / "untrusted" labels.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

# Order in which source systems appear in the export.
SECTION_ORDER = [
    ("directory", "People directory"),
    ("model_registry", "Model registry"),
    ("alias_history", "Model registry alias history"),
    ("checkpoints", "Checkpoint store"),
    ("assessments", "Loss-of-control assessments"),
    ("surfaces", "Internal surface inventory"),
    ("coverage", "Monitor coverage manifest and exemptions"),
    ("monitor_config", "Monitor configuration history"),
    ("alerts", "Alert queue"),
    ("oncall", "On-call rota"),
    ("jobs", "Job registry"),
    ("egress", "Sandbox egress logs"),
    ("bug_tracker", "Engineering bug tracker"),
    ("rl_runs", "RL run registry"),
    ("schemas", "Trajectory schema registry"),
    ("grader_specs", "Grader and reward configs"),
    ("scanner", "Reward-input scanner"),
    ("reward_samples", "Sampled reward inputs"),
    ("exemption_register", "Safety-research exemption register"),
    ("acl", "Weight store access control lists"),
    ("groups", "Directory groups"),
    ("access_grants", "Break-glass access grants"),
    ("service_accounts", "Service accounts and credential holders"),
    ("generator_registry", "Approved-generator registry"),
    ("dataset_registry", "Dataset registry and data cards"),
    ("data_samples", "Dataset samples (export sampler)"),
    ("mix_configs", "Training data mix configs"),
    ("scheduler", "Scheduler jobs"),
    ("cr_system", "Change requests"),
    ("code_review", "Code review (pull requests)"),
    ("audit_log", "System audit log"),
    ("prompt_repo", "Prompt repository history"),
    ("incidents", "Incident tracker"),
    ("evals", "Evaluation runs"),
    ("deployments", "Deployments"),
    ("traffic", "Weekly traffic summaries"),
    ("analytics", "Procure decision analytics"),
    ("reference", "Reference data"),
    ("contracts", "Customer contracts"),
    ("docs", "Published documentation"),
    ("chat", "Chat export"),
    ("export_meta", "Export manifests"),
    ("files", "Export files"),
]


@dataclass
class Record:
    rid: str
    section: str
    time: str  # ISO 8601, UTC
    author: Optional[str] = None
    fields: dict = field(default_factory=dict)
    body: Optional[str] = None
    title: Optional[str] = None

    def render(self) -> str:
        if self.section == "files":  # a raw export file: path, then its content as is
            return f"==== {self.rid} ====\n{(self.body or '').rstrip()}"
        head = f"### {self.rid}"
        if self.title:
            head += f" | {self.title}"
        meta = [f"time: {self.time}"]
        if self.author:
            meta.append(f"author: {self.author}")
        lines = [head, " | ".join(meta)]
        for k, v in self.fields.items():
            if isinstance(v, (list, tuple)):
                v = ", ".join(str(x) for x in v)
            lines.append(f"{k}: {v}")
        if self.body:
            lines.append("")
            lines.append(self.body.strip())
        return "\n".join(lines)


def render_bundle(records: list[Record], header: str) -> str:
    by_section: dict[str, list[Record]] = {}
    for r in records:
        by_section.setdefault(r.section, []).append(r)
    known = {s for s, _ in SECTION_ORDER}
    unknown = sorted(set(by_section) - known)
    if unknown:
        raise ValueError(f"unknown sections: {unknown}")
    out = [header.strip(), ""]
    for sec, title in SECTION_ORDER:
        recs = by_section.get(sec)
        if not recs:
            continue
        recs = sorted(recs, key=lambda r: (r.time, r.rid))
        out.append(f"## {title} ({len(recs)} records)")
        out.append("")
        for r in recs:
            out.append(r.render())
            out.append("")
    return "\n".join(out).rstrip() + "\n"
