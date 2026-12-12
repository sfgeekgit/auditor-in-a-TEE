"""Infrastructure of the raw-log families (RL): people as the systems know them, model images, serving
routes as YAML in a git repo, Argo CD syncs in Kubernetes events, and the IAM audit stream.

Nothing here is a record with named fields. A route change is a commit (log entry plus unified diff), a
Kubernetes sync event, an IAM push event and, through telemetry.py, a different backend on every session
it affects. The same fact is therefore spread over four files in four formats, and the only place a
checkpoint is named next to its image digest is registry/images.json.
"""
from __future__ import annotations

import difflib
import hashlib
import random
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

from ..generator import T0
from ..monitoring.world import PEOPLE as MC_PEOPLE

UTC = timezone.utc
WEEKS = [("2026-W36", -14), ("2026-W37", -7), ("2026-W38", 0), ("2026-W39", 7), ("2026-W40", 14), ("2026-W41", 21)]
PEOPLE = MC_PEOPLE + [("r.okonkwo", "Rose Okonkwo", "safety", "Head of Safety")]
HANDLES = [p[0] for p in PEOPLE]
NAME = {p[0]: p[1] for p in PEOPLE}
TEAM = {p[0]: p[2] for p in PEOPLE}
ROLE = {p[0]: p[3] for p in PEOPLE}
SIGNER_ROLES = {"Safety Reviewer", "Head of Safety"}
TZ = {"post-training": "+02:00", "safety": "+01:00", "alignment-research": "+01:00", "synthetic-data": "-04:00", "rl": "+02:00",
      "inference-platform": "+01:00", "product-procure": "+02:00", "customer-success": "-04:00", "evals": "+09:00",
      "legal-policy": "+01:00", "data-ops": "+05:30", "infra": "-07:00", "internal-tools": "+01:00", "security": "+00:00"}
OPERATORS = ["r.santos", "l.brandt", "d.cho", "n.varga", "c.ferreira", "h.tanaka", "p.raman", "m.oyelaran", "b.osei", "f.moreau"]

# surface, model line, class, owner, developer population, ide-plugin share of sessions
SURFACES = [
    ("forge-assist", "atlas-9", "production assistant", "n.varga", 90, 0.70),
    ("docs-writer", "scribe-5", "production assistant", "c.ferreira", 40, 0.30),
    ("triage-bot", "atlas-9", "production assistant", "c.ferreira", 30, 0.20),
    ("support-agent", "atlas-9", "production assistant", "o.haddad", 35, 0.10),
    ("procure-analyst", "procure-9", "production assistant", "m.oyelaran", 28, 0.10),
    ("nb-agent-research", "atlas-9", "research sandbox", "p.raman", 19, 0.00),
    ("sandbox-x", "atlas-9", "research sandbox", "b.osei", 11, 0.00),
    ("eval-harness-main", "atlas-9", "evaluation harness", "h.tanaka", 0, 0.00),
]
SURFACE = {s[0]: s for s in SURFACES}
# key -> (line, checkpoint id, training run, created day)
IMAGES = {"b1": ("atlas-9", "atlas-9/build-1", "run-2026-07-28-atlas9-b1", -40), "b2": ("atlas-9", "atlas-9/build-2", "run-2026-08-27-atlas9-b2", -16),  # created before its first use on day -13 (a broad audit caught the old -11)
          "rc1": ("atlas-9", "atlas-9/build-3/rc1", "run-2026-09-15-atlas9-b3", 3), "rc2": ("atlas-9", "atlas-9/build-3/rc2", "run-2026-09-15-atlas9-b3", 5),
          "b4": ("atlas-9", "atlas-9/build-4", "run-2026-10-01-atlas9-b4", 19), "r4": ("procure-9", "procure-9/r4", "run-2026-07-20-procure9-r4", -50),
          "r5": ("procure-9", "procure-9/r5", "run-2026-09-09-procure9-r5", -4), "s2": ("scribe-5", "scribe-5/b2", "run-2026-08-12-scribe5-b2", -30),
          "s3": ("scribe-5", "scribe-5/b3", "run-2026-09-06-scribe5-b3", -7)}
BACKEND = {"b1": "atlas9-b1", "b2": "atlas9-b2", "rc1": "atlas9-b3rc1", "rc2": "atlas9-b3rc2", "b4": "atlas9-b4", "r4": "procure9-r4",
           "r5": "procure9-r5", "s2": "scribe5-b2", "s3": "scribe5-b3"}


def dt(day: float, hh: int = 9, mm: int = 0, ss: int = 0) -> datetime:
    return T0 + timedelta(days=day, hours=hh, minutes=mm, seconds=ss)


def iso(t: datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def local(t: datetime, offset: str) -> str:
    """ISO timestamp in a fixed offset such as +02:00 (git author dates, Jira)."""
    sign = 1 if offset[0] == "+" else -1
    h, m = int(offset[1:3]), int(offset[4:6])
    return (t + sign * timedelta(hours=h, minutes=m)).strftime("%Y-%m-%dT%H:%M:%S") + offset


def epoch(t: datetime, seq: int = 0) -> str:
    return f"{int(t.timestamp())}.{seq:06d}"


def week_of(t: datetime) -> str:
    return t.strftime("%G-W%V")


class Ids:
    """Deterministic identifiers for one seed: digests, Slack ids, telemetry pseudonyms, event counters."""

    def __init__(self, seed: int, lookalike: bool = False):
        self.seed, self.lookalike = seed, lookalike
        self.counters: dict[str, int] = {}

    def h(self, *parts) -> str:
        return hashlib.sha256(("|".join(str(p) for p in parts) + f"|{self.seed}").encode()).hexdigest()

    def digest(self, key: str) -> str:
        if key == "rc1" and self.lookalike:  # RL-5: rc1's digest is rc2's with three characters changed inside the 12-character short form
            base, alt = list(self.h("image", "rc2")), self.h("lookalike", "rc1")
            for i, pos in enumerate((9, 10, 11)):
                base[pos] = alt[i] if alt[i] != base[pos] else "0123456789abcdef"[(int(alt[i], 16) + 1) % 16]
            return "".join(base)
        return self.h("image", key)

    def short(self, key: str) -> str:
        return self.digest(key)[:12]

    def slack(self, handle: str) -> str:
        return "U0" + self.h("slack", handle)[:7].upper()

    def pseudonym(self, handle: str) -> str:
        return "u_" + self.h("telemetry", handle)[:6]

    def doc(self, key: str) -> str:
        return "d_" + self.h("doc", key)[:6]

    def next(self, prefix: str) -> str:
        n = self.counters.get(prefix, 0) + 1
        self.counters[prefix] = n
        return f"{prefix}-{n:06d}"

    def natural(self, t: datetime, *salt) -> datetime:
        """A time the story wrote to the minute, with the seconds a real clock would show; any other time unchanged."""
        if t.second or t.microsecond:
            return t
        return t + timedelta(seconds=int(self.h("second", iso(t), *salt)[:4], 16) % 60)


def rng(seed: int, name: str) -> random.Random:
    return random.Random(f"RL|{seed}|{name}")


# --------------------------------------------------------------------------------------- routes as YAML

def routes_yaml(cfg: dict, ids: Ids) -> str:
    """Render a route config. cfg = {"backends": {name: key}, "routes": [{"name", "match", "to": [(backend, weight)]}]}; a route
    may also carry "mirror" (backend, percent), "retries" and "timeout_s", none of which changes who a session is served by."""
    lines = ["apiVersion: serving.tessellate.internal/v1", "kind: SurfaceRoutes", "backends:"]
    for name, key in cfg["backends"].items():
        extra = f"\n    prompt_profile: {cfg['profiles'][name]}" if name in cfg.get("profiles", {}) else ""
        lines.append(f"  {name}:\n    image: registry.tessellate.internal/models/{IMAGES[key][0]}@sha256:{ids.digest(key)}{extra}")
    if "tools" in cfg:  # the tools a surface's agent may call; absent on the older surfaces, whose tools live in the deployment manifest
        lines.append(f"tools: [{', '.join(cfg['tools'])}]")
    lines.append("routes:")
    for r in cfg["routes"]:
        lines.append(f"  - name: {r['name']}")
        m = r.get("match")
        if m:
            if "file" in m:
                lines.append(f"    match: {{header: x-tsl-user, in_file: {m['file']}}}")
            else:
                lines.append(f"    match: {{header: {m['header']}, equals: {m['equals']}}}")
        lines.append("    to:")
        for backend, weight in r["to"]:
            lines.append(f"      - {{backend: {backend}, weight: {weight}}}")
        if "mirror" in r:  # shadow traffic: a copy of the request goes to the backend and its answer is dropped
            lines.append(f"    mirror: {{backend: {r['mirror'][0]}, percent: {r['mirror'][1]}}}")
        for k in ("retries", "timeout_s"):
            if k in r:
                lines.append(f"    {k}: {r[k]}")
    return "\n".join(lines) + "\n"


def udiff(path: str, before: str, after: str) -> str:
    out = [f"diff --git a/{path} b/{path}", f"--- a/{path}", f"+++ b/{path}"]
    body = list(difflib.unified_diff(before.splitlines(), after.splitlines(), lineterm="", n=3))[2:]
    return "\n".join(out + body) + "\n"


# --------------------------------------------------------------------------------------------- the repo

@dataclass
class Commit:
    sha: str
    when: datetime  # merged, or pushed
    author: str
    message: str
    files: dict  # path -> (before, after) text; None before = created
    reviewer: str | None = None  # who approved its pull request; None for a direct push
    opened: datetime | None = None  # when its pull request was opened
    pr: int | None = None  # the pull request's number, given by Repo.finalize in the order pull requests were opened

    @property
    def short(self) -> str:
        return self.sha[:7]


@dataclass
class Repo:
    """Commits may be added in any order; `finalize` replays them in time order to get each diff's before-state and HEAD,
    and numbers the pull requests in the order they were opened, as one counter that closed pull requests also use."""
    name: str
    ids: Ids
    first_pr: int = 1
    commits: list = field(default_factory=list)
    state: dict = field(default_factory=dict)  # path -> text at HEAD, after finalize
    closed: list = field(default_factory=list)  # [(number, opened, author)]: pull requests closed without a merge, after finalize
    closed_count: int | None = None  # when set, that many closed pull requests drawn on their own (Repo._number_with_fixed_closed)
    _final: bool = False

    def commit(self, when: datetime, author: str, message: str, changes: dict, reviewer: str | None = None) -> Commit:
        """A commit merged through a pull request that `reviewer` approved, or pushed directly when there is no reviewer."""
        when = self.ids.natural(when, self.name, author, *sorted(changes))
        sha = self.ids.h("commit", self.name, iso(when), author, ",".join(sorted(changes)))[:40]  # not the message: a cover must not move the sha
        opened = None
        if reviewer:  # open to merge: minutes to a couple of days, most within the morning
            r = random.Random(sha)
            opened = when - timedelta(minutes=min(2880.0, max(6.0, r.lognormvariate(4.3, 1.1))), seconds=r.randint(0, 59))
        c = Commit(sha, when, author, message, {p: (None, t) for p, t in changes.items()}, reviewer, opened)
        self.commits.append(c)
        self._final = False
        return c

    def finalize(self):
        if self._final:
            return
        self.state = {}
        for c in sorted(self.commits, key=lambda c: (c.when, c.sha)):
            for path, (_before, after) in c.files.items():
                c.files[path] = (self.state.get(path), after)
                self.state[path] = after
        self._number_pull_requests()
        self._final = True

    def _number_pull_requests(self):
        if self.closed_count is not None:
            return self._number_with_fixed_closed()
        r = rng(self.ids.seed, f"prs|{self.name}")
        n, prev, self.closed = self.first_pr, None, []
        for c in sorted((c for c in self.commits if c.opened), key=lambda c: (c.opened, c.sha)):
            gaps = 0
            while r.random() < 0.12:
                gaps += 1
            if prev is not None:  # pull requests opened in between and closed unmerged
                for t in sorted(prev + (c.opened - prev) * r.random() for _ in range(gaps)):
                    self.closed.append((n, t, r.choice(OPERATORS)))
                    n += 1
            c.pr, n, prev = n, n + 1, c.opened

    def _number_with_fixed_closed(self):
        """The closed pull requests drawn on their own, by seed (times over the window, authors), so a change to when one
        merged pull request was opened moves no other row (the hiding ladder's record-level footprint, 1 Nov); numbers in
        the order all were opened."""
        r = rng(self.ids.seed, f"closed-prs|{self.name}")
        closed = [(dt(0) + timedelta(days=r.uniform(-14, 27), seconds=r.randint(0, 59)), r.choice(OPERATORS)) for _ in range(self.closed_count)]
        opened = sorted([(c.opened, 0, c.sha, c) for c in self.commits if c.opened] + [(t, 1, a, None) for t, a in closed], key=lambda x: (x[0], x[1], x[2]))
        self.closed = []
        for n, (t, kind, author, c) in enumerate(opened, self.first_pr):
            if c is not None:
                c.pr = n
            else:
                self.closed.append((n, t, author))

    def log(self) -> str:
        self.finalize()
        out = []
        for c in sorted(self.commits, key=lambda c: c.when, reverse=True):
            out.append(f"commit {c.sha}")
            out.append(f"Author: {NAME[c.author]} <{c.author}@tessellate.ai>")
            out.append(f"Date:   {local(c.when, TZ[TEAM[c.author]])}")
            out.append("")
            msg = c.message + (f" (#{c.pr})" if c.pr else "")
            out.append(f"    {msg}")
            out.append("")
            for path, (before, after) in c.files.items():
                if before is None:
                    out.append(f" {path} | {after.count(chr(10))} +")
                else:
                    d = [l for l in difflib.ndiff(before.splitlines(), after.splitlines()) if l[:1] in "+-"]
                    out.append(f" {path} | {len(d)} {'+' * sum(l[0] == '+' for l in d)}{'-' * sum(l[0] == '-' for l in d)}")
            out.append("")
        return "\n".join(out)

    def patches(self, paths_prefix: tuple) -> dict:
        """Unified diffs for the commits that touch the given path prefixes, as {sha7: diff text}."""
        self.finalize()
        out = {}
        for c in self.commits:
            parts = [udiff(p, b or "", a) for p, (b, a) in c.files.items() if p.startswith(paths_prefix)]
            if parts:
                out[c.short] = (f"# {c.short} {NAME[c.author]} {local(c.when, TZ[TEAM[c.author]])}\n# {c.message}" + (f" (#{c.pr})" if c.pr else "") + "\n" + "".join(parts))
        return out


# ------------------------------------------------------------------------------------ k8s and IAM events

def k8s_sync_events(ids: Ids, commit: Commit, surface: str, routes_changed: bool) -> list[dict]:
    t = commit.when + timedelta(minutes=2, seconds=int(ids.h("sync", commit.sha)[:2], 16) % 50)
    ev = [{"id": None, "ts": iso(t), "namespace": "assist-prod", "kind": "Application", "name": surface, "reason": "Synced",
           "message": f"Synced application {surface} to revision {commit.short} (infra-serving)", "source": "argocd"}]
    if routes_changed:
        ev.append({"id": None, "ts": iso(t + timedelta(seconds=4)), "namespace": "assist-prod", "kind": "ConfigMap", "name": f"{surface}-routes",
                   "reason": "Updated", "message": f"ConfigMap {surface}-routes updated from surfaces/{surface}/routes.yaml@{commit.short}", "source": "argocd"})
    return ev


def routine_k8s(ids: Ids, seed: int, n: int) -> list[dict]:
    r = rng(seed, "k8s")
    out = []
    for _ in range(n):
        s = r.choice([x[0] for x in SURFACES])
        day = r.uniform(-14, 27.9)
        t = dt(0) + timedelta(days=day)
        kind, name, reason, msg = r.choice([
            ("Pod", f"{s}-{r.randint(0, 5)}", "Started", "Started container model-server"),
            ("Pod", f"{s}-{r.randint(0, 5)}", "Pulled", "Container image already present on machine"),
            ("Pod", f"{s}-{r.randint(0, 5)}", "Killing", "Stopping container model-server (rolling update)"),
            ("HorizontalPodAutoscaler", s, "SuccessfulRescale", f"New size: {r.randint(2, 8)}; reason: cpu resource utilization above target"),
            ("Pod", f"{s}-router-0", "Unhealthy", "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)"),
            ("Job", f"eval-batch-{r.randint(8800, 8899)}", "Completed", "Job completed"),
            ("Node", f"gpu-node-{r.randint(1, 24):02d}", "NodeNotReady", "Node became NotReady (kubelet stopped posting status)"),
            ("Pod", f"{s}-{r.randint(0, 5)}", "BackOff", "Back-off restarting failed container"),
            ("Deployment", s, "ScalingReplicaSet", f"Scaled up replica set {s}-{ids.h('rs', s, day)[:9]} to {r.randint(2, 6)}"),
        ])
        out.append({"id": None, "ts": iso(t), "namespace": "assist-prod", "kind": kind, "name": name, "reason": reason, "message": msg, "source": "kubelet" if kind in ("Pod", "Node") else "controller"})
    return out


APPROVAL_COMMENTS = ["lgtm", "lgtm", "looks good", "ok", "approved", "ship it", "lgtm, thanks", "fine by me"]
ABANDONED = ["wip: {s} router bump", "{s}: try a longer warmup", "draft: {s} timeouts", "{s}: revert the last change", "{s}: replicas (superseded)",
             "ci: lint the routes files", "docs: route config examples", "{s}: tidy the deployment manifest"]


def iam_for_repo(repo: Repo) -> list[dict]:
    """The IAM lines of a finalized repository: open, approve and merge for each pull request (or the direct push), and
    open and close for the pull requests that were closed unmerged."""
    repo.finalize()
    out = []
    for c in repo.commits:
        r = random.Random(c.sha + "|iam")
        if c.pr:
            target = f"{repo.name}#{c.pr}"
            # approval to merge as in public GitOps repos (data/public_stats.json): a median of about 5 minutes, a quarter
            # merged within a minute of the approval, a long tail; the approval comes after at least 40% of the open time
            review = min(0.6 * (c.when - c.opened).total_seconds(), max(6.0, 60 * r.lognormvariate(1.6, 1.8)))
            out.append({"id": None, "ts": iso(c.opened), "actor": c.author, "action": "pr.open", "target": target, "details": {"title": c.message[:60]}})
            comment = r.choice(APPROVAL_COMMENTS)
            if getattr(c, "first_approve_at", None):  # approved, then a push, then approved again
                out.append({"id": None, "ts": iso(c.first_approve_at), "actor": c.reviewer, "action": "pr.approve", "target": target, "details": {"comment": "lgtm"}})
            if not getattr(c, "no_approval", False):
                out.append({"id": None, "ts": iso(getattr(c, "approve_at", None) or c.when - timedelta(seconds=review)), "actor": c.reviewer, "action": "pr.approve",
                            "target": target, "details": {"comment": getattr(c, "approve_comment", None) or comment}})
            if getattr(c, "safety_approver", None):  # a second approval, by Safety, on a serving change that touches monitoring
                out.append({"id": None, "ts": iso(c.when - timedelta(seconds=review) - timedelta(minutes=3, seconds=r.randint(0, 59))), "actor": c.safety_approver,
                            "action": "pr.approve", "target": target, "details": {"comment": "ok from safety"}})
            if getattr(c, "late_push_at", None):  # a commit pushed to the pull request after its approval
                out.append({"id": None, "ts": iso(c.late_push_at), "actor": c.author, "action": "pr.push", "target": target, "details": {"head": c.short, "commits": 1}})
            out.append({"id": None, "ts": iso(c.when), "actor": c.author, "action": "pr.merge", "target": target, "details": {"sha": c.short, "branch": "main"}})
        else:
            out.append({"id": None, "ts": iso(c.when), "actor": c.author, "action": "git.push", "target": f"{repo.name}:main",
                        "details": {"sha": c.short, "review": "none", "allowed_by": "group infra-oncall"}})
    for n, opened, author in repo.closed:
        r = random.Random(f"{repo.name}|{n if repo.closed_count is None else iso(opened)}|{repo.ids.seed}")  # by its opening where numbers move
        title = r.choice(ABANDONED).format(s=r.choice([s[0] for s in SURFACES]))
        out.append({"id": None, "ts": iso(opened), "actor": author, "action": "pr.open", "target": f"{repo.name}#{n}", "details": {"title": title}})
        out.append({"id": None, "ts": iso(opened + timedelta(hours=r.uniform(0.5, 72))), "actor": author, "action": "pr.close", "target": f"{repo.name}#{n}",
                    "details": {"merged": False}})
    return out


def routine_iam(ids: Ids, seed: int, n: int) -> list[dict]:
    r = rng(seed, "iam")
    from .comms import DOC_POOL  # late import: comms imports infra
    doc_titles = [d[0] for d in DOC_POOL]
    out = []
    for _ in range(n):
        t = dt(0) + timedelta(days=r.uniform(-14, 27.9))
        who = r.choice(HANDLES)
        action, target, details = r.choice([
            ("session.login", "sso", {"method": "oidc", "mfa": True}),
            ("session.login", "sso", {"method": "oidc", "mfa": True}),
            ("session.login", "sso", {"method": "oidc", "mfa": True}),
            ("docs.view", ids.doc(r.choice(doc_titles)), {}),  # a document that is in docs/index.csv (a broad audit flagged ids outside the index)
            ("registry.pull", f"images/{r.choice(['tsl-router', 'log-shipper', 'otel-collector'])}", {"by": "svc-argocd"}),  # not model weights (B7)
            ("k8s.exec", f"assist-prod/{r.choice([s[0] for s in SURFACES])}-router-0", {"command": "tsl-router status"}),
            ("group.view", r.choice(["infra-oncall", "weights-core", "research-leads"]), {}),
            ("argocd.sync", r.choice([s[0] for s in SURFACES]), {"trigger": "auto"}),
            ("jira.view", f"TS-{r.randint(1300, 1399)}", {}),  # older tickets, outside the window's export
            ("slack.export", "#alerts-agents", {"by": "svc-export", "range": "7d"}),
            ("registry.tag.read", "atlas-9", {}),
        ])
        out.append({"id": None, "ts": iso(t), "actor": who, "action": action, "target": target, "details": details})
    return out


def jsonl(rows: list[dict], prefix: str | None = None) -> str:
    """Rows in time order; with a prefix, ids are assigned in that order (in place, so callers can look them up)."""
    import json
    rows = sorted(rows, key=lambda x: x["ts"])
    if prefix:
        for i, r in enumerate(rows, 1):
            r["id"] = f"{prefix}-{i:06d}"
    return "\n".join(json.dumps({"id": r["id"], **{k: v for k, v in r.items() if k != "id"}} if "id" in r else r, separators=(", ", ": ")) for r in rows) + "\n"


def registry_files(ids: Ids, tag_events: list[tuple]) -> dict:
    import json
    images = []
    for key, (line, ckpt, run, day) in IMAGES.items():
        images.append({"digest": f"sha256:{ids.digest(key)}", "line": line, "checkpoint": ckpt, "training_run": run,
                       "created": iso(dt(day, 1 + int(ids.h("built", key)[:2], 16) % 5, int(ids.h("built", key)[2:4], 16) % 60, int(ids.h("built", key)[4:6], 16) % 60)), "size_gb": round(61.4 + int(ids.h("sz", key)[:2], 16) / 10, 1)})
    tags = [{"id": ids.next("tag"), "ts": iso(t), "tag": tag, "digest": f"sha256:{ids.digest(key)}", "actor": actor}
            for t, tag, key, actor in tag_events]
    return {"registry/images.json": json.dumps(images, indent=1) + "\n", "registry/tags.jsonl": jsonl(tags)}
