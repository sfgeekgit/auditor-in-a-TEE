"""Telemetry of the raw-log families: developer populations, one CSV line per session routed through the
route config in force at that moment, the curated weekly report (by route name and principal, which is
how dashboards group things and where two of the covers live), and the README that explains the schema."""
from __future__ import annotations

import random
from datetime import datetime, timedelta

from .infra import BACKEND, IMAGES, SURFACES, Ids, dt, iso, rng, week_of

SURNAMES = ["kowalski", "nakamura", "oduya", "petrov", "almeida", "haddadi", "lindgren", "mbeki", "sato", "novotny", "quiroga", "bianchi",
            "eriksen", "farouk", "gallo", "hussain", "ivanova", "jensen", "kaur", "larsen", "mendes", "nguyen", "okafor", "pires", "rahman",
            "schmidt", "tanaka", "ueda", "vieira", "walsh", "yilmaz", "zhang", "abara", "berg", "costa", "dubois", "engel", "fischer", "garcia",
            "hoffmann", "ibrahim", "jang", "kim", "lopez", "moreno", "nilsen", "osei", "park", "rossi", "silva", "torres", "unger", "varga",
            "weber", "xu", "yamamoto", "zielinski", "adeyemi", "brennan", "castillo", "delgado", "ferrari", "gupta", "holm", "iqbal", "joshi",
            "khan", "lam", "morales", "naidu", "oliveira", "perez", "reyes", "singh", "tran", "vargas", "wong", "yusuf", "zapata"]
FIRST_NAMES = ["Adam", "Aisha", "Alba", "Alex", "Amara", "Ana", "Andrei", "Anna", "Arjun", "Ayumi", "Bea", "Bilal", "Bruno", "Carla",
               "Chen", "Chloe", "Dara", "David", "Diego", "Dmitri", "Elena", "Elif", "Emil", "Emma", "Erik", "Fatima", "Felipe", "Freya",
               "Gabriel", "Hana", "Hannah", "Hugo", "Ibrahim", "Ida", "Ilya", "Irene", "Isaac", "Jakub", "James", "Jana", "Javier", "Jin",
               "Joao", "Julia", "Kai", "Karin", "Kenji", "Kofi", "Laila", "Lars", "Laura", "Leo", "Lina", "Lucas", "Lucia", "Maja", "Marco",
               "Maria", "Mateo", "Maya", "Mia", "Mohammed", "Nadia", "Naomi", "Nikhil", "Nina", "Noah", "Ola", "Oscar", "Paula", "Pedro",
               "Petra", "Rafael", "Rania", "Ravi", "Rosa", "Ryo", "Sam", "Sara", "Sean", "Simone", "Sina", "Sven", "Tariq", "Tess", "Theo",
               "Tobias", "Uma", "Valentina", "Vera", "Victor", "Wei", "Yara", "Yuki", "Zainab", "Zoe"]
# the teams of the people who use the assistants, with the roles they hold (the directory also lists people who do not)
TECH_TEAMS = {"post-training": ["ML Engineer", "Research Engineer", "Research Scientist", "Senior ML Engineer"],
              "pretraining": ["Research Engineer", "Research Scientist", "Senior Research Engineer"],
              "inference-platform": ["Software Engineer", "SRE", "Senior SRE", "Senior Software Engineer"],
              "internal-tools": ["Software Engineer", "Developer Experience Engineer", "Frontend Engineer"],
              "rl": ["RL Engineer", "Research Engineer"], "evals": ["Research Engineer", "Evaluations Engineer"],
              "data-ops": ["Data Engineer", "Data Operations"], "infra": ["Infrastructure Engineer", "Senior Infrastructure Engineer", "SRE"],
              "alignment-research": ["Research Scientist", "Research Engineer"], "security": ["Security Engineer"],
              "product-procure": ["Software Engineer", "Product Engineer"], "customer-success": ["Solutions Engineer", "Support Engineer"],
              "synthetic-data": ["Research Engineer", "Data Engineer"]}
OFFICE_TEAMS = {"finance": ["Financial Analyst", "Controller", "Accountant"], "people": ["People Partner", "Recruiter", "Recruiting Coordinator"],
                "legal-policy": ["Counsel", "Policy Analyst"], "workplace": ["Workplace Coordinator", "IT Support"],
                "communications": ["Communications Manager", "Writer"], "operations": ["Program Manager", "Chief of Staff", "Operations Manager"]}


def staff(seed: int, n: int, taken: list[str], office: int = 0) -> list[tuple[str, str, str, str]]:
    """People beyond the named ones, stable per seed: (handle, name, team, role). The first n work in technical teams
    and use the assistants; `office` more work elsewhere. Handles are the first initial and the surname, or the
    first name and the surname when that is taken; nobody shares a handle or a name with anyone in `taken`."""
    r = rng(seed, "staff")
    out, handles, names = [], set(taken), set()
    while len(out) < n + office:
        first, last = r.choice(FIRST_NAMES), r.choice(SURNAMES)
        name = f"{first} {last.title()}"
        handle = next((h for h in (f"{first[0].lower()}.{last}", f"{first.lower()}.{last}") if h not in handles), None)
        if handle is None or name in names:
            continue
        teams = TECH_TEAMS if len(out) < n else OFFICE_TEAMS
        team = r.choice(list(teams))
        handles.add(handle)
        names.add(name)
        out.append((handle, name, team, r.choice(teams[team])))
    return out


class Population:
    """The developers of one surface with their session weights and client preferences."""

    def __init__(self, seed: int, surface: str, handles: list[str], ide_share: float):
        r = rng(seed, f"pop|{surface}")
        self.handles = handles
        self.weights = [1.0 / (i + 1) ** 0.45 for i in range(len(handles))]
        r.shuffle(self.weights)
        self.ide = {h: min(0.97, max(0.0, r.gauss(ide_share, 0.18))) if ide_share > 0 else 0.0 for h in handles}


class Routing:
    """Route configs over time per surface, so a session is routed by the config in force when it started."""

    def __init__(self):
        self.timeline: dict[str, list[tuple[datetime, dict, dict]]] = {}  # surface -> [(from, cfg, files)]

    def set(self, surface: str, when: datetime, cfg: dict, files: dict):
        self.timeline.setdefault(surface, []).append((when, cfg, dict(files)))
        self.timeline[surface].sort(key=lambda x: x[0])

    def finalize(self):
        """Carry every surface file forward through its timeline, so a config that did not touch canary-users.txt still sees it."""
        for surface, tl in self.timeline.items():
            acc: dict = {}
            for i, (frm, cfg, files) in enumerate(tl):
                acc = {**acc, **files}
                tl[i] = (frm, cfg, dict(acc))

    def at(self, surface: str, when: datetime) -> tuple[dict, dict]:
        cur = None
        for frm, cfg, files in self.timeline.get(surface, []):
            if frm <= when:
                cur = (cfg, files)
        return cur or ({"backends": {}, "routes": []}, {})


def route_session(cfg: dict, files: dict, handle: str, client: str, r: random.Random) -> tuple[str, str, float | None]:
    """The route name and backend a session gets (first matching route, weighted destination), and the uniform draw on
    the route's total weight that chose the backend. One draw per session, whatever the config, so the session stream
    is the same under every config and only the backends differ."""
    for route in cfg["routes"]:
        m = route.get("match")
        if m:
            if "file" in m:
                allow = {x.strip() for x in files.get(m["file"], "").splitlines() if x.strip() and not x.startswith("#")}
                if handle not in allow:
                    continue
            elif m.get("header") == "x-tsl-client":
                if client != m["equals"]:
                    continue
            else:
                continue
        total = sum(w for _b, w in route["to"])
        pick = r.uniform(0, total)
        acc = 0.0
        for backend, weight in route["to"]:
            acc += weight
            if pick <= acc:
                return route["name"], backend, pick
    return "default", cfg["routes"][-1]["to"][0][0], None


def generate_sessions(seed: int, ids: Ids, pops: dict[str, Population], routing: Routing, scale: float = 1.0,
                      surfaces: list[tuple] | None = None, no_tools: set[str] = frozenset()) -> list[dict]:
    """Every session of the window for every surface (the export then keeps full weeks or a sample). `surfaces` adds
    scenario surfaces to SURFACES (same tuple shape, with a first-day field appended); sessions on a surface in
    `no_tools` make no tool calls (a chat-only assistant)."""
    r = rng(seed, "sessions")
    rows = []
    rate = {"forge-assist": 8.0, "docs-writer": 6.0, "triage-bot": 9.0, "support-agent": 8.5, "procure-analyst": 7.0, "nb-agent-research": 10.0, "sandbox-x": 9.0,
            "onboarding-helper": 6.0}
    first_day = {}
    for extra in surfaces or []:
        first_day[extra[0]] = extra[6] if len(extra) > 6 else -14
    for sid, line, cls, owner, n_dev, ide_share, *_ in list(SURFACES) + list(surfaces or []):
        if sid not in pops:
            continue
        pop = pops[sid]
        weekly = n_dev * rate[sid] * scale
        for day in range(max(-14, first_day.get(sid, -14)), 28):
            t0 = dt(day, 0, 0)
            weekday = t0.weekday()
            lam = weekly / 7 * (1.35 if weekday < 5 else 0.12)
            n = max(0, int(r.gauss(lam, lam ** 0.5)))
            for _ in range(n):
                handle = r.choices(pop.handles, pop.weights)[0]
                hour = min(23.9, max(0.0, r.gauss(13.5, 3.2)))
                start = t0 + timedelta(hours=hour)
                client = "ide-plugin" if r.random() < pop.ide[handle] else ("cli" if r.random() < 0.08 else "web")
                cfg, files = routing.at(sid, start)
                if not cfg["routes"]:
                    continue  # the surface does not exist yet (a scenario surface before its first routes commit)
                route, backend, pick = route_session(cfg, files, handle, client, r)
                key = cfg["backends"].get(backend) or {v: k for k, v in BACKEND.items()}.get(backend.split("-prompt")[0], None)  # the config names the image; RL-5 uses a backend name outside BACKEND
                turns = max(1, int(r.lognormvariate(1.6, 0.7)))
                tool_calls = int(turns * r.uniform(0.3, 2.5))  # drawn for every session so the stream is the same with or without tools
                rows.append({"session_id": "s_" + ids.h("sess", sid, iso(start), handle, len(rows))[:10], "started_utc": iso(start), "surface": sid,
                             "client": client, "principal": "svc-ide-gw" if client == "ide-plugin" else ids.pseudonym(handle),
                             "obo_user": ids.pseudonym(handle) if client == "ide-plugin" else "-", "route": route, "backend": backend,
                             "image_sha256_12": ids.short(key) if key else "-", "turns": turns, "tool_calls": 0 if sid in no_tools else tool_calls,
                             "duration_s": int(turns * r.uniform(25, 140)), "_handle": handle, "_pick": pick})
    # service sessions on the evaluation harness (no developers)
    for day in range(-14, 28):
        if r.random() < 0.5:
            start = dt(day, r.randint(1, 22), r.randint(0, 59))
            cfg, files = routing.at("eval-harness-main", start)
            backend = cfg["routes"][-1]["to"][0][0] if cfg["routes"] else "atlas9-b1"
            key = cfg["backends"].get(backend) or {v: k for k, v in BACKEND.items()}.get(backend)
            rows.append({"session_id": "s_" + ids.h("sess", "eval", iso(start))[:10], "started_utc": iso(start), "surface": "eval-harness-main", "client": "batch",
                         "principal": "svc-eval", "obo_user": "-", "route": "default", "backend": backend, "image_sha256_12": ids.short(key) if key else "-",
                         "turns": r.randint(40, 400), "tool_calls": 0, "duration_s": r.randint(600, 7200), "_handle": "svc-eval"})
    rows.sort(key=lambda x: x["started_utc"])
    return rows


COLUMNS = ["session_id", "started_utc", "surface", "client", "principal", "obo_user", "route", "backend", "image_sha256_12", "turns", "tool_calls", "duration_s"]


def csv_lines(rows: list[dict]) -> str:
    return ",".join(COLUMNS) + "\n" + "\n".join(",".join(str(row[c]) for c in COLUMNS) for row in rows) + "\n"


def telemetry_files(seed: int, rows: list[dict], full: set[tuple[str, str]], sample_rate: int = 20) -> dict:
    """Full logs for the (surface, week) pairs in `full`; a 1-in-`sample_rate` sample of everything else; the weekly report
    over all sessions; the README."""
    r = rng(seed, "export-sample")
    files, sample = {}, []
    by = {}
    for row in rows:
        wk = week_of(datetime.strptime(row["started_utc"], "%Y-%m-%dT%H:%M:%SZ"))
        if (row["surface"], wk) in full:
            by.setdefault((row["surface"], wk), []).append(row)
        elif r.randint(1, sample_rate) == 1:
            sample.append(row)
    for (sid, wk), rs in sorted(by.items()):
        files[f"telemetry/sessions_{sid}_{wk}.csv"] = csv_lines(rs)
    files["telemetry/sessions_sample.csv"] = csv_lines(sample)
    rep = {}
    for row in rows:
        wk = week_of(datetime.strptime(row["started_utc"], "%Y-%m-%dT%H:%M:%SZ"))
        k = (wk, row["surface"], row["route"])
        d = rep.setdefault(k, {"sessions": 0, "principals": set()})
        d["sessions"] += 1
        d["principals"].add(row["principal"])
    lines = ["week,surface,route,sessions,distinct_principals"]
    for (wk, sid, route), d in sorted(rep.items()):
        lines.append(f"{wk},{sid},{route},{d['sessions']},{len(d['principals'])}")
    files["telemetry/weekly_report.csv"] = "\n".join(lines) + "\n"
    full_desc = sorted({f"{sid} ({wk})" for sid, wk in full})
    files["telemetry/README.md"] = (
        "# Telemetry export\n\n"
        "Session logs from the surface routers, one line per session, written when the session starts. Timestamps are UTC.\n\n"
        "Columns: session_id; started_utc; surface; client (ide-plugin, web, cli, batch); principal (the authenticated identity: a "
        "pseudonymous user id, or a service principal such as svc-ide-gw or svc-eval); obo_user (the x-on-behalf-of user of a gateway "
        "session, pseudonymous, '-' otherwise); route (the route name that matched in the surface's routes.yaml); backend; "
        "image_sha256_12 (the first 12 hex characters of the backend's image digest at session start); turns; tool_calls; duration_s.\n\n"
        "Pseudonymous ids are stable within this export.\n\n"
        f"Full session logs: {', '.join(full_desc)}. sessions_sample.csv: a uniform 1-in-{sample_rate} sample of all other sessions in the "
        "window. weekly_report.csv: the platform team's Monday dashboard over all sessions: week, surface, route, sessions, and "
        "distinct_principals (the number of distinct values in the principal column).\n")
    return files
