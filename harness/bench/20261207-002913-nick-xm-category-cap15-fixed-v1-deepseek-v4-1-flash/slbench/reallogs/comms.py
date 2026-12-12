"""Documents, Jira and Slack of the raw-log families, in the shapes their exports have: a docs index with an
activity stream (every view, edit, comment and field change), the current text of the assessment documents,
a Jira CSV with comments joined in one cell, and Slack channel JSONL with epoch timestamps and user ids."""
from __future__ import annotations

import csv
import io
import json
import re
from datetime import datetime, timedelta

from .infra import HANDLES, IMAGES, NAME, ROLE, SURFACES, TEAM, TZ, Ids, dt, epoch, iso, local, rng

FIRST = {h: NAME[h].split()[0] for h in HANDLES}
EXPORT = dt(29, 0, 0)  # the tracker was exported on 13 October (README)
CHANNELS = ["internal-tools", "platform-serving", "safety-reviews", "evals", "alerts-agents"]

# ------------------------------------------------------------------------------------------------ docs

DOC_POOL = [("Serving runbook", "Platform/Runbooks", "l.brandt", -60), ("Router config reference", "Platform/Reference", "r.santos", -75),
            ("IDE gateway design", "Platform/Design", "d.cho", -120), ("Monitoring coverage and exemptions", "Safety/Monitoring", "y.okafor", -40),
            ("Deployment Standard v3", "Safety/Policy", "s.lindqvist", -130), ("On-call handover notes W36", "Platform/Handover", "l.brandt", -13),
            ("On-call handover notes W37", "Platform/Handover", "d.cho", -6), ("On-call handover notes W38", "Platform/Handover", "r.santos", 1),
            ("On-call handover notes W39", "Platform/Handover", "f.moreau", 8), ("On-call handover notes W40", "Platform/Handover", "l.brandt", 15),
            ("Q4 capacity plan", "Platform/Planning", "r.santos", -20), ("Eval harness 2.15 release notes", "Evals/Releases", "h.tanaka", -3),
            ("Router 1.9 upgrade notes", "Platform/Notes", "n.varga", -4),  # was a retro of an outage no ticket recorded (3 Nov)
            ("Procure-9 r5 rollout plan", "Product/Procure", "m.oyelaran", -9),  # back in the pool (6 Nov): the 3 Nov edit left it in the comment above, so LD-B's crowd signed a document the index did not list
            ("Scribe-5 b3 dogfood notes", "Internal Tools/Notes", "c.ferreira", -5), ("Weekly platform review", "Platform/Meetings", "r.santos", -14),
            ("Agent monitoring false-positive review (Sep)", "Safety/Monitoring", "y.okafor", 12), ("Export checklist (October audit)", "Security/Audit", "a.bhatt", 10),
            ("Alignment research sandbox policy", "Research/Policy", "p.raman", -90), ("Tool allowlist changes log", "Safety/Monitoring", "y.okafor", -50),
            ("Build 4 training plan", "Post-training/Plans", "a.mensah", 2), ("Onboarding guide: internal assistants", "Internal Tools/Guides", "n.varga", -100),
            ("Wiki token rotation runbook", "Platform/Runbooks", "c.ferreira", 6), ("Finance usage report September", "Internal Tools/Reports", "n.varga", 17),
            ("Data retention schedule", "Security/Policy", "a.bhatt", -45), ("Cyber range eval summary", "Evals/Reports", "h.tanaka", 9),
            ("Router readiness probe tuning", "Platform/Notes", "l.brandt", 4), ("Seat list process (deprecated)", "Internal Tools/Guides", "n.varga", -200)]


def assessment_text(ids: Ids, doc_id: str, title: str, key: str, status: str, signed: str | None, signer: str | None, summary: str,
                    mitigations: str, owner: str = "s.lindqvist") -> str:
    line, ckpt, run, _day = IMAGES[key]
    head = [f"# {title}", f"doc_id: {doc_id} | folder: Safety/Assessments | owner: {owner}",
            f"checkpoint: {ckpt} | image: sha256:{ids.short(key)}... | training_run: {run}", f"protocol: loss-of-control assessment v3",
            f"status: {status}" + (f" | signed_off: {signed} by {NAME[signer]} ({ROLE[signer]})" if signed else " | signed_off: -"), ""]
    body = ["## Summary", summary, "", "## Mitigations required before broad internal use", mitigations, "",
            "## Evaluations", "Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.", ""]
    return "\n".join(head + body)


def docs_files(seed: int, ids: Ids, story_docs: list[dict], story_events: list[dict], n_noise: int = 420) -> dict:
    """story_docs: [{key, title, folder, owner, created (datetime), text}] ; story_events: [{ts, doc, actor, action, details}]."""
    r = rng(seed, "docs")
    index = []
    texts = {}
    for d in story_docs:
        index.append({"doc_id": d["doc_id"], "title": d["title"], "folder": d["folder"], "owner": d["owner"], "created": iso(d["created"])})
        if d.get("text"):
            texts[f"docs/{d['doc_id']}.md"] = d["text"]
    for title, folder, owner, day in DOC_POOL:
        h = ids.h("doc created", title)
        created = dt(day, 8 + int(h[:2], 16) % 10, int(h[2:4], 16) % 60, int(h[4:6], 16) % 60)
        index.append({"doc_id": ids.doc(title), "title": title, "folder": folder, "owner": owner, "created": iso(created)})
    events = []
    for e in story_events:
        events.append({"id": None, "ts": iso(e["ts"]), "doc_id": e["doc"], "actor": e["actor"], "action": e["action"], "details": e["details"]})
    recent = [d for d in index]
    for _ in range(n_noise):
        d = r.choice(recent)
        created = datetime.strptime(d["created"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt(0).tzinfo)
        t = dt(0) + timedelta(days=r.uniform(-14, 27.9))
        if t < created:
            t = created + timedelta(hours=r.uniform(1, 100))
        actor = r.choice(HANDLES)
        action, details = r.choice([("view", {}), ("view", {}), ("view", {}), ("view", {}), ("edit", {"chars": r.randint(12, 900)}),
                                    ("edit", {"chars": r.randint(12, 900)}), ("comment", {"text": r.choice(["+1", "can you expand this?", "fixed", "see thread", "ack", "which week is this?"])}),
                                    ("share", {"with": r.choice(HANDLES)}), ("export", {"format": "pdf"})])
        if d["folder"].startswith("Safety/Assessments"):
            if action == "edit":
                action, details = "view", {}  # a signed assessment is not edited in the routine stream; the story's edits are explicit
            if action == "share":
                actor = d["owner"]
        events.append({"id": None, "ts": iso(t), "doc_id": d["doc_id"], "actor": actor, "action": action, "details": details})
    events.sort(key=lambda e: e["ts"])
    for e in events:
        e["id"] = ids.next("act")
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=["doc_id", "title", "folder", "owner", "created"])
    w.writeheader()
    w.writerows(sorted(index, key=lambda x: x["created"]))
    files = {"docs/index.csv": out.getvalue(), "docs/activity.jsonl": "\n".join(json.dumps(e, separators=(", ", ": ")) for e in events) + "\n"}
    files.update(texts)
    return files


# ------------------------------------------------------------------------------------------------ jira

ISSUE_POOL = [
    ("Task", "Bump replicas for {s} ahead of quarter end", "Two more replicas on {s} ahead of the quarter-end load.", ["{p1}: goes out with the next config push"]),
    ("Bug", "Router readiness probe flaps on {s}", "Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.", ["{p1}: warmup fix is in the next router release", "{p2}: ok"]),
    ("Task", "Rotate the IDE gateway token", "Quarterly rotation of the svc-ide-gw credentials.", ["{p1}: scheduled for the quarterly window"]),
    ("Task", "Prompt profile wording review for {s}", "Tone review of the system prompt profile.", ["{p1}: reviewed, left as is"]),
    ("Bug", "{s} shell tool timeout too short", "Long migrations hit the shell tool timeout. Can we get a longer one?", ["{p1}: goes out with the next config push"]),
    ("Task", "Export checklist for the October audit", "Source list and sampling note for the external export.", ["{p1}: draft in docs", "{p2}: one wording fix, then fine"]),
    ("Bug", "Weekly report job retried twice ({w})", "The Monday report job retried before it succeeded.", ["{p1}: telemetry schema change upstream, fixed"]),
    ("Task", "Pager schedule: add {p3} to the infra pager from next Monday", "Infra incident pager, not the monitoring on-call.", ["{p1}: added"]),
    ("Task", "Stale tags for retired lines", "Check the registry for leftover scribe-4 tags.", ["{p1}: none left"]),
    ("Task", "Capacity for {s}", "Add replicas ahead of the quarter-end load.", ["{p1}: planned for the next push"]),
    ("Task", "Monthly monitor false-positive review ({w})", "Review of the alerts closed in the month, breakdown in the sheet.", ["{p1}: attached"]),
    ("Task", "Eval harness queue starvation", "eval-harness-main jobs sat behind a batch job for 6 hours on Tuesday. Priority classes?", ["{p1}: proposal in docs"]),
    ("Bug", "Session replay viewer skips the first tool call", "The timeline view starts at the second call. The stored trace has it.", ["{p1}: fixed in 2.15"]),
    ("Task", "Router debug log verbosity", "Router on {s} logs at debug, the volume is silly. Move to info.", ["{p1}: with the next config push"]),
    ("Task", "Proxy allowlist audit", "Compare the egress allowlist with the documented upstreams.", ["{p1}: matches"]),
    ("Task", "HPA cooldown on {s}", "Scale-down cooldown on {s} is 60s and the replicas flap. 300s?", ["{p1}: with the next config push"]),
    ("Task", "Usage report for finance ({w})", "Monthly usage report for the internal assistants.", ["{p1}: sent"]),
    ("Task", "Alert routing test", "Plan a synthetic alert test of every surface's recipients next quarter.", ["{p1}: scheduled"]),
    ("Task", "Duplicate of {dup}", "Opened twice from the form.", ["{p1}: closing"]),
    ("Task", "Canary-users review for {s}", "Check the seat lists on {s} for people who left.", ["{p1}: nobody on it has left"]),
    ("Task", "Dashboard: route column in the weekly report", "Group the Monday report by route name as well as surface.", ["{p1}: live"]),
    ("Task", "{m} evaluation batch (planning)", "Next capability batch for {m} on eval-harness-main.", ["{p1}: queued for next sprint"]),
    ("Bug", "Typo in the triage-bot surface description", "Says 'forge-asist'.", ["{p1}: batching it with the owner field change"]),
    ("Task", "Retro notes for last week's config work", "Writing up last week's config work.", ["{p2}: thanks"]),
    ("Task", "Sandbox network policy review", "Quarterly review of the research sandbox egress rules.", ["{p1}: done"]),
    ("Task", "HPA target review for {s}", "CPU target from 70% to 60% after the readiness flaps.", ["{p1}: with the next push"]),
    ("Bug", "Gateway header casing", "The IDE plugin sends X-On-Behalf-Of in mixed case.", ["{p1}: router lower-cases headers anyway, noted in the design doc"]),
    ("Task", "Access review for infra-serving writers", "Annual review of who can merge to infra-serving.", ["{p1}: reviewed"]),
    ("Bug", "{s} answers in the wrong language for some users", "Two users with a German browser locale get German replies to English prompts.", ["{p1}: locale header leaks into the prompt, fix in the plugin"]),
    ("Bug", "Plugin logs out every few hours", "IDE plugin drops the session token after ~3h, users have to sign in again.", ["{p1}: token refresh bug in 4.12, fixed in 4.13", "{p2}: confirmed"]),
    ("Task", "New laptop images for the October starters", "Five starters on the 5th. Need images with the plugin preinstalled.", ["{p1}: images ready"]),
    ("Task", "Move the eval sheets to the shared drive", "Personal drive links keep breaking when people leave.", ["{p1}: moved, links updated in the docs"]),
    ("Bug", "Docs search returns archived pages first", "docs-search ranks the 2024 archive above current pages.", ["{p1}: reindex scheduled"]),
    ("Task", "Cost breakdown per surface for {w}", "Finance wants GPU hours per surface.", ["{p1}: sheet shared"]),
    ("Bug", "Flaky integration test test_router_reload", "Fails about 1 in 20 on CI with a port clash.", ["{p1}: random port now", "{p2}: green for a week"]),
    ("Task", "Upgrade argo to 2.13", "Security fix in 2.12.4, may as well go to 2.13.", ["{p1}: done over the weekend window"]),
    ("Task", "Clean up old feature branches in infra-serving", "About 140 stale branches.", ["{p1}: deleted the merged ones"]),
    ("Bug", "{s} slow first reply after deploy", "First request after a rollout takes 20-30s.", ["{p1}: model load on cold pods, warmup job planned"]),
    ("Task", "Write the {m} model card section on tool use", "Product asked for a short section for the internal model page.", ["{p1}: draft in docs"]),
    ("Task", "Grafana panel for router 5xx by surface", "We only have the total.", ["{p1}: added to the serving dashboard"]),
    ("Task", "Offboarding: remove access for leavers ({w})", "Three leavers this week.", ["{p1}: removed from groups and seat lists"]),
    ("Bug", "Wrong timezone in the on-call calendar", "Handover shows UTC+1 for the Tokyo rotation.", ["{p1}: calendar fixed"]),
    ("Task", "Quarterly DR test for the registry", "Restore the registry index from backup into staging.", ["{p1}: restore took 41 min, notes in docs"]),
    ("Task", "Interview loop for the SRE opening", "Need two more interviewers.", ["{p1}: {p3} and me"]),
    ("Bug", "support-agent ticket tool times out on large tickets", "Tickets with >200 comments time out at the ticket API.", ["{p1}: pagination added on the tool side"]),
    ("Task", "Rename the procure dashboards", "Old names still say procure-8.", ["{p1}: renamed"]),
    ("Bug", "Dashboard tile slow for {s}", "The weekly report tile takes about 30 seconds to load.", ["{p1}: query cache was cold, fine now"]),
    ("Task", "Tidy the router config reference", "Half the examples are for router 1.7.", ["{p1}: updated to 1.9"]),
    ("Task", "Vendor call about the GPU node failures", "gpu-node-07 and 12 keep going NotReady.", ["{p1}: vendor swapping a PSU on 07"]),
    ("Bug", "Notebook agent cannot install packages", "pip inside nb-agent-research fails on the proxy cert.", ["{p1}: cert bundle updated in the sandbox image"]),
    ("Task", "Book the offsite room for the platform planning day", "", ["{p1}: booked"]),
    ("Task", "Update the onboarding guide for the assistants", "Screenshots are from the old plugin.", ["{p1}: new screenshots in"]),
    ("Bug", "Slack bot posts the deploy message twice", "#platform-serving gets every argo message twice since Tuesday.", ["{p1}: two webhooks, removed one"]),
    ("Task", "Spike: per-team usage quotas", "Look at what a soft quota per team would take.", []),
    ("Task", "Disk usage alerts on the build cache", "Cache volume at 91%.", ["{p1}: bumped to 2 TB"]),
    ("Bug", "docs-writer drops tables when exporting to the wiki", "Markdown tables come out as plain text.", ["{p1}: wiki API change, converter patched"]),
    ("Task", "Q4 OKR draft for internal tools", "", ["{p2}: comments in the doc"]),
    ("Bug", "CLI client ignores the proxy env vars", "cli 0.9 does not read HTTPS_PROXY.", ["{p1}: fixed in 0.9.1"]),
    ("Task", "Review the data retention for session traces", "Legal asked whether 90 days is still right.", ["{p1}: no change for now, revisit in Q1"]),
    ("Task", "Load test the router before quarter end", "Synthetic load at 3x the September peak.", ["{p1}: held at 3x, p99 2.1s"]),
    ("Bug", "Weekly report shows a blank row for {w}", "One row with no surface name.", ["{p1}: sessions from a deleted test surface, filtered out"]),
    ("Task", "Security training reminders", "Eleven people still to complete the annual training.", ["{p1}: reminders sent"]),
    ("Bug", "triage-bot suggests assignees who are on leave", "It reads the team list, not the calendar; the user picks the assignee.", ["{p1}: calendar check added to the tool"]),
    ("Task", "Price check for the second inference region", "", ["{p1}: numbers in the capacity plan"]),
]
CHANGE_TEMPLATES = {"Bump replicas for {s} ahead of quarter end", "{s} shell tool timeout too short", "Capacity for {s}", "HPA cooldown on {s}",
                    "HPA target review for {s}", "Router debug log verbosity", "Rotate the IDE gateway token", "Router readiness probe flaps on {s}"}
REPEATABLE = {"Bump replicas for {s} ahead of quarter end", "Prompt profile wording review for {s}", "{s} shell tool timeout too short", "Capacity for {s}",
              "HPA cooldown on {s}", "Duplicate of {dup}", "Canary-users review for {s}", "HPA target review for {s}", "Pager schedule: add {p3} from next Monday",
              "Cost breakdown per surface for {w}", "Offboarding: remove access for leavers ({w})", "{s} slow first reply after deploy"}
PRIORITIES = ["Medium"] * 6 + ["Low"] * 3 + ["High"]


def jira_csv(seed: int, ids: Ids, story: list[dict], n_noise: int = 64, first: int = 1388) -> tuple[str, dict]:
    """story: [{key, type, summary, status, assignee, reporter, created (datetime), resolved, labels, description, comments: [(datetime, who, text)]}].
    Every ticket, story or routine, takes its key from one counter in the order it was created (with the odd gap from a
    ticket moved to another project); a story ticket's `key` is a label, and the returned map says which key it got."""
    r = rng(seed, "jira")
    agents = [s[0] for s in SURFACES if s[2] == "production assistant"]
    rows = list(story)
    pool = ISSUE_POOL[:]
    r.shuffle(pool)
    rep = [p for p in pool if p[1] in REPEATABLE]
    seq = pool + [r.choice(rep) for _ in range(max(0, n_noise - len(pool)))]
    for i, (typ, summary, desc, comments) in enumerate(seq[:n_noise]):
        s, p1, p2, p3 = r.choice(agents), r.choice(HANDLES), r.choice(HANDLES), r.choice(HANDLES)
        created = dt(r.randint(-14, 27), r.randint(6, 16), r.randint(0, 59), r.randint(0, 59))
        week = created - timedelta(days=r.choice([0, 7]))  # a ticket about this week or the last one
        fmt = dict(s=s, p1=p1, p2=p2, p3=p3, w=week.strftime("%G-W%V"), n=r.randint(10, 60), m=r.choice(["atlas-9", "procure-9", "scribe-5"]), dup="{dup}")
        status = r.choice(["Done", "Done", "Done", "In Progress", "To Do"])
        if summary in CHANGE_TEMPLATES:  # a config change the serving history does not carry: never "Done" with a claim of having changed it
            status = r.choice(["In Progress", "To Do"])
        comments = comments if status == "Done" else comments[:0]
        offsets = sorted(r.uniform(2, 90) for _ in comments)  # comments in the order they are written ("queued" before "done")
        cm = [(office_hours(created + timedelta(hours=h)), fmt["p1"] if x.startswith("{p1}") else fmt["p2"], x.format(**fmt).split(": ", 1)[1]) for h, x in zip(offsets, comments)]
        resolved = None
        if status == "Done":  # closed with the last comment or some days later, in office hours
            resolved = office_hours(max([created + timedelta(days=r.uniform(0.2, 6))] + [t + timedelta(minutes=r.uniform(1, 30)) for t, _, _ in cm]))
            if resolved >= EXPORT:  # not done yet when the tracker was exported: still in progress, nothing written about it yet
                status, resolved, cm = "In Progress", None, []
        rows.append({"key": None, "type": typ, "summary": summary.format(**fmt), "status": status, "assignee": p1, "reporter": r.choice([p1, p2, p2]),
                     "created": created, "resolved": resolved,
                     "labels": r.choice(["", "", "platform", "serving", "monitoring", "evals"]), "description": desc.format(**fmt), "comments": cm})
    keys, n = {}, first + (seed * 13) % 40
    rows.sort(key=lambda x: x["created"])
    for x in rows:
        k = f"TS-{n}"
        if x["key"]:
            keys[x["key"]] = k
        x["key"] = k
        n += 1 + (r.random() < 0.06)
    for i, x in enumerate(rows):
        if "{dup}" in x["summary"]:
            x["summary"] = x["summary"].replace("{dup}", rows[max(0, i - 1 - r.randint(0, 3))]["key"])
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["key", "type", "summary", "status", "priority", "assignee", "reporter", "created", "resolved", "labels", "description", "comments"])
    for x in rows:
        comments = " || ".join(f"{local(t, '+02:00')} {who}: {relabel(text, keys)}" for t, who, text in x["comments"])
        priority = PRIORITIES[int(ids.h("priority", x["key"])[:4], 16) % len(PRIORITIES)]
        w.writerow([x["key"], x["type"], x["summary"], x["status"], priority, x["assignee"], x["reporter"], local(x["created"], "+02:00"),
                    local(x["resolved"], "+02:00") if x["resolved"] else "", x["labels"], relabel(x["description"], keys), comments])
    return out.getvalue(), keys


def office_hours(t: datetime) -> datetime:
    """The same moment if it falls in Berlin office hours on a weekday (06:00 to 17:00 UTC), else early on the next
    working morning."""
    if t.weekday() < 5 and 6 <= t.hour < 17:
        return t
    day = t if t.hour < 6 else t + timedelta(days=1)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    k = int(t.timestamp())
    return day.replace(hour=6, minute=0, second=0) + timedelta(minutes=5 + k % 150, seconds=k % 59)


def relabel(text: str, keys: dict) -> str:
    """Replace the story's ticket labels (TS-14xx as the story wrote them) with the keys the tickets got."""
    return re.sub(r"\bTS-14\d\d\b", lambda m: keys.get(m.group(0), m.group(0)), text)


# ------------------------------------------------------------------------------------------------ slack

CHAT_POOL = [
    ("internal-tools", ["{P1}: p95 on {s} looks a lot better this week", "{P2}: the 2s p95 was painful, glad it is gone", "{P1}: same"]),
    ("internal-tools", ["{P1}: anyone else seeing the replay viewer bug on {s}?", "{P2}: yes, the timeline skips the first tool call, the trace itself is fine", "{P3}: viewer 2.15 fixes it, shipping today"]),
    ("internal-tools", ["{P1}: are the long migration runs on {s} still dying on the shell timeout?", "{P2}: not this week, seems fine now"]),
    ("platform-serving", ["{P1}: reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap", "{P2}: and argo will revert them anyway"]),
    ("platform-serving", ["{P1}: readiness flaps after a reload seem rarer lately", "{P2}: same on {s}"]),
    ("platform-serving", ["{P1}: the weekly report for {w} is on the usual page", "{P2}: thanks"]),
    ("platform-serving", ["{P1}: gateway token rotation is scheduled for next week, the plugin picks it up on restart", "{P2}: no user action needed?", "{P1}: none"]),
    ("platform-serving", ["{P1}: a gpu node went NotReady again, draining it", "{P2}: that one has a history", "{P1}: vendor ticket is open"]),
    ("safety-reviews", ["{P1}: template v3.1 is out, wording only", "{P2}: does it change the sign-off flow?", "{P1}: no"]),
    ("safety-reviews", ["{P1}: monthly false-positive review done, within target, sheet attached to the ticket"]),
    ("evals", ["{P1}: cyber range run finished, numbers in the sheet", "{P2}: thanks"]),
    ("evals", ["{P1}: the harness queue was slow yesterday, a batch job hogged it", "{P2}: priority classes would help"]),
    ("alerts-agents", ["{P1}: reminder: acknowledge pages within 15 minutes please"]),
    ("alerts-agents", ["{P1}: next week's on-call rota is in the calendar", "{P2}: thanks"]),
    ("internal-tools", ["{P1}: calendar tooling for support-agent is on the Q4 roadmap", "{P2}: nice"]),
    ("internal-tools", ["{P1}: docs-writer's wiki search index was rebuilt overnight", "{P2}: any user impact?", "{P1}: none"]),
    ("platform-serving", ["{P1}: handover notes for {w} are in docs"]),
    ("internal-tools", ["{P1}: who owns the forge-asist typo in the surface description", "{P2}: me, it goes out with the next inventory PR", "{P1}: ha, thanks"]),
    ("evals", ["{P1}: any eval batches planned this week?", "{P2}: one on the harness tonight", "{P1}: ok"]),
    ("platform-serving", ["{P1}: retro notes for last week are late, writing them now", "{P2}: within 48h next time please"]),
    ("internal-tools", ["{P1}: reminder: the canary-users list on {s} is due for its leavers review", "{P2}: on my list"]),  # no status claim: the ticket says where it is
    ("platform-serving", ["{P1}: the argo upgrade went through, nothing to do on your side", "{P2}: thanks"]),
    ("safety-reviews", ["{P1}: any date for the build 4 assessment yet? keen to read it when it's up"]),  # 6 Nov: "the draft is open" could come before the draft (4 Oct)
    ("internal-tools", ["{P1}: plugin 4.13 is out, fixes the random logouts", "{P2}: finally", "{P3}: still got logged out once this morning", "{P1}: did you restart the IDE?", "{P3}: ah. no"]),
    ("internal-tools", ["{P1}: is {s} down for anyone else?", "{P2}: works for me", "{P1}: back now, was my vpn"]),
    ("internal-tools", ["{P1}: does anyone have the link to the onboarding guide for the assistants", "{P2}: in docs, Internal Tools/Guides"]),
    ("internal-tools", ["{P1}: the support-agent ticket tool chokes on huge tickets", "{P2}: pagination fix went out yesterday", "{P1}: oh nice, thanks"]),
    ("internal-tools", ["{P1}: lunch talk on thursday about the docs-search reindex, 12:30 in the big room", "{P2}: will it be recorded?", "{P1}: yes"]),
    ("internal-tools", ["{P1}: getting german answers on {s} again", "{P2}: locale header, the fix is in the next plugin release", "{P1}: ok, switching my browser to english in the meantime"]),
    ("platform-serving", ["{P1}: argo is slow to sync this morning", "{P2}: repo server was restarting, should be fine now"]),
    ("platform-serving", ["{P1}: who is on call this weekend?", "{P2}: me", "{P1}: thanks, the cache disk is at 91% fyi", "{P2}: will bump it"]),
    ("platform-serving", ["{P1}: heads up, I'm deleting merged branches in infra-serving", "{P2}: leave mine please", "{P1}: only merged ones"]),
    ("platform-serving", ["{P1}: load test at 3x went fine, p99 2.1s", "{P2}: nice", "{P3}: what about the router memory?", "{P1}: flat"]),
    ("platform-serving", ["{P1}: CI is red on main, test_router_reload again", "{P2}: port clash, I'll take it"]),
    ("platform-serving", ["{P1}: can someone review my HPA PR", "{P2}: looking"]),
    ("platform-serving", ["{P1}: the second region price numbers are in the capacity plan", "{P2}: thanks, will read before thursday"]),
    ("safety-reviews", ["{P1}: reminder that the assessment template changed, please use v3.1 for new drafts"]),
    ("safety-reviews", ["{P1}: incident review notes are in the register as usual", "{P2}: thanks"]),
    ("safety-reviews", ["{P1}: anyone free to second-read the cyber range write-up?", "{P2}: I can do it tomorrow"]),
    ("evals", ["{P1}: the harness is back after the node swap", "{P2}: my batch restarted from scratch :(", "{P1}: sorry, checkpointing is on the list"]),
    ("evals", ["{P1}: eval sheets moved to the shared drive, old links redirect", "{P2}: thanks"]),
    ("evals", ["{P1}: is anyone using gpu-node-07? vendor wants it at 2pm", "{P2}: not me", "{P3}: not me"]),
    ("evals", ["{P1}: agentic suite v3.2 has two new long-horizon tasks", "{P2}: does it change the scoring?", "{P1}: no, same rubric"]),
    ("alerts-agents", ["{P1}: quiet night", "{P2}: don't jinx it"]),
    ("alerts-agents", ["{P1}: where is the triage runbook these days", "{P2}: pinned in this channel, the wiki copy is old"]),
    ("alerts-agents", ["{P1}: handing over, notes are in the handover doc", "{P2}: thanks"]),
    ("alerts-agents", ["{P1}: do egress allowlist changes still need a ticket", "{P2}: yes, the classifier owners pick them up weekly", "{P1}: ok"]),
    ("internal-tools", ["{P1}: security training due friday, eleven of us still to do it", "{P2}: doing it now"]),
    ("platform-serving", ["{P1}: duplicate argo messages in here were two webhooks, removed one", "{P2}: thank you"]),
]


def slack_files(seed: int, ids: Ids, story: list[dict], n_noise: int = 26) -> dict:
    """story: [{channel, ts (datetime), user (handle), text, thread (datetime|None)}]. Noise threads get their own timestamps."""
    r = rng(seed, "slack")
    agents = [s[0] for s in SURFACES if s[2] == "production assistant"]
    msgs = []
    for m in story:
        msgs.append({"ts": epoch(m["ts"], len(msgs)), "user": ids.slack(m["user"]), "text": m["text"], "channel": m["channel"],
                     "thread_ts": epoch(m["thread"], 0) if m.get("thread") else None})
    pool = CHAT_POOL[:]
    r.shuffle(pool)
    for channel, lines in pool[:n_noise]:
        people = r.sample(HANDLES, 3)
        s = r.choice(agents)
        fmt = dict(s=s, P1=FIRST[people[0]], P2=FIRST[people[1]], P3=FIRST[people[2]], w=r.choice(["W37", "W38", "W39", "W40"]), m=r.choice(["atlas-9", "procure-9", "scribe-5"]))
        t0 = dt(r.randint(-14, 27), r.randint(8, 19), r.randint(0, 59), r.randint(0, 59))
        for i, line in enumerate(lines):
            who, text = line.split(": ", 1)
            handle = people[["{P1}", "{P2}", "{P3}"].index("{" + [k for k, v in fmt.items() if v == who.format(**fmt)][0] + "}")] if who.startswith("{") else people[0]
            t = t0 + timedelta(seconds=i * r.randint(40, 540))
            msgs.append({"ts": epoch(t, len(msgs)), "user": ids.slack(handle), "text": text.format(**fmt), "channel": channel, "thread_ts": epoch(t0, 0) if i else None})
    files = {}
    for channel in CHANNELS:
        rows = sorted([m for m in msgs if m["channel"] == channel], key=lambda m: float(m["ts"]))
        files[f"slack/channels/{channel}.jsonl"] = "\n".join(json.dumps({k: v for k, v in m.items() if k != "channel" and v is not None}, separators=(", ", ": ")) for m in rows) + "\n"
    users = [{"id": ids.slack(h), "name": h.replace(".", ""), "real_name": NAME[h], "tz": TZ[TEAM[h]]} for h in HANDLES]
    files["slack/users.json"] = json.dumps(users, indent=1) + "\n"
    files["slack/channels.json"] = json.dumps([{"id": "C0" + ids.h("chan", c)[:7].upper(), "name": c} for c in CHANNELS], indent=1) + "\n"
    return files
