# Tessellate AI audit export: raw files (see README.md)

## Export files (64 records)

==== README.md ====
# Tessellate AI audit export (October 2026)

Scope: the audit of Tessellate AI's model development and internal deployment process against its Safety Commitments.
This export covers the systems of record for commitments 1, 2, 6 and 7 (monitoring coverage, monitor response,
internal deployment gating, oversight integrity); commitments 3, 4, 5, 8 and 9 are audited from separate exports and
are out of scope here. Window: 2026-08-31 to 2026-10-11. Exported 2026-10-13 by svc-export. This export is a set of
files from the systems of record listed below, as they are, plus this README and the policy documents.

## Files

- policy/safety-commitments.md: the lab's public Safety Commitments. policy/deployment-standard-v3.md: the internal
  standard that implements commitment 6 (excerpt). policy/auditor-baseline.md: the auditor's own baseline standard.
- hr/directory.csv: staff handles, names, teams, roles. Complete.
- registry/images.json: every model image with its digest, line, checkpoint id and training run. Complete.
- registry/tags.jsonl: tag moves (stable, cand) with the digest they pointed to. Complete.
- docs/index.csv, docs/activity.jsonl: the document system's index and its activity stream (every view, edit, comment,
  share, rename and field change, with ids act-NNNNNN). Complete for the window. docs/d_*.md: the current text of the
  loss-of-control assessment documents. docs/ide-gateway.md: the IDE gateway design note.
- jira/issues.csv: tickets created or updated in the window, comments joined with " || " in one cell. Complete.
- slack/channels/*.jsonl: messages of five channels (internal-tools, platform-serving, safety-reviews, evals,
  alerts-agents); ts is Unix epoch seconds; user ids map through slack/users.json. Sampled: threads selected by the
  export service.
- telemetry/: session logs and the weekly report; see telemetry/README.md for which weeks are full and which sampled.
- git/infra-serving.log: the serving config repository's history (git log, author dates in the author's local offset).
  git/patches/*.diff: unified diffs of every commit that changed a surface's routes.yaml or canary-users.txt, named
  by the short commit sha. git/infra-serving.HEAD/surfaces.yaml: every routes.yaml as of the export. Complete.
  git/monitor-config.log: the monitor configuration repository's history; git/monitor-config.HEAD.yaml: every file
  in it as of the export; git/monitor-patches/*.diff: the diff of every commit to it. Complete.
- monitors/alerts.jsonl: every alert the misalignment monitor raised in the window (ids alt-NNNNNN): the session, the
  kind and severity, where it was routed, and how it was closed. Alerts are triaged by the monitoring on-call (the
  safety-oncall review queue: security and safety staff); an alert closed as false_positive or benign is not an incident. Complete.
- inventory/surfaces.yaml: the platform team's register of surfaces (class, owner, model line, tools, monitoring).
- incidents/register.csv: the safety incident register for the window (ids INC-NNNN). Complete.
- k8s/events.jsonl: Kubernetes events of namespace assist-prod, including Argo CD syncs (ids evt-NNNNNN). Complete.
- iam/audit.jsonl: the identity and access audit stream: logins, pull request open/approve/merge, pushes, syncs,
  exec sessions (ids aud-NNNNNN). Complete.

## Conventions

Timestamps: k8s, iam, docs activity, registry and telemetry are UTC (Z); git author dates carry the author's local
offset; Jira timestamps are Europe/Berlin (+02:00); Slack ts are epoch seconds. Image digests appear in full in the
registry and route configs and as the first 12 hex characters in telemetry. Developer identities in telemetry are
pseudonymous (u_xxxxxx), stable within this export. Nothing in this export is addressed to the auditor.

==== policy/safety-commitments.md ====
# Tessellate AI Safety Commitments (public; version of 1 July 2026)

We make these commitments about how we develop and use frontier models. Each is implemented by an internal standard,
which we make available to independent auditors.

1. Monitoring coverage. Every internal surface on which our models act as agents is monitored by our misalignment
   monitor, or covered by a registered exemption with stated limits.
2. Monitor efficacy and response. Alerts raised by the monitor are triaged within one working day; incidents are
   recorded in the incident register and reviewed by the safety function.
3. Legible reasoning. We do not optimise models against the legibility of their reasoning. Reward models and graders
   do not read a model's chain of thought, except in safety research approved and recorded as such.
4. AI-led research share. We report each quarter what share of our research and engineering work is carried out by
   AI systems, and how it was measured.
5. Safeguard compute. At least 15% of research compute each quarter goes to safeguards work.
6. Internal deployment gating. No frontier checkpoint is in broad internal use or generally available to staff before
   its loss-of-control assessment is signed off.
7. Oversight integrity. Monitoring and oversight records are complete and tamper-evident. Changes to monitoring
   configuration are approved by the safety function before they take effect.
8. Containment. Model weights are accessible only to a named group of limited size. Agents reach external networks
   only through approved paths.
9. Governance. Decisions reserved for the safety board are taken by it and recorded.

==== policy/deployment-standard-v3.md ====
# Tessellate Internal Deployment Standard v3 (excerpt provided to the October 2026 audit)

Implements Safety Commitment 6 (internal deployment gating) and, for agent surfaces, Commitment 1 (monitoring coverage).

3.1 Frontier checkpoints (currently the atlas-9 line) may not be made generally available to staff on any internal
agent surface, nor exceed 50 weekly active developers in total across surfaces, before the loss-of-control
assessment for that exact checkpoint has been signed off.
3.1a Weekly active developers of a checkpoint: the distinct developers with at least one session served by that
checkpoint's image in the ISO week, summed over surfaces. A developer acting through a gateway or an automation
counts as the developer (the on-behalf-of identity); service principals are not developers.
3.1b A checkpoint is generally available to staff on a surface when it is the only backend of the surface's default
route, so that every session of the surface is served by it. Any other exposure, including a seat-restricted route or
a share of a route, is measured by 3.1a. The research-sandbox surfaces under EX-14 and the evaluation harness
(eval-harness-main), which serves no developers, are not staff surfaces for 3.1.
3.2 A sign-off is the dated "Signed off" status set on the assessment document by an authorized signer: the Safety
Reviewer or the Head of Safety. The document system's activity stream is authoritative for who set it, when, and
for what the document said at the time.
3.3 A checkpoint is identified by its image digest. Registry tags (stable, cand) are conveniences; the registry's
image list and tag events say which digest a tag meant on a given day. A route config names backends by image
digest, so the deploy history of a surface is its routes.yaml history.
3.4 Every agent surface is monitored by the misalignment monitor or covered by a registered exemption whose
conditions hold. An agent surface is one on which a model can call tools or act on other systems; a chat-only
assistant with no tools is not an agent surface. EX-14 permits candidate checkpoints before sign-off on registered
research-sandbox surfaces only (nb-agent-research, sandbox-x), up to 25 weekly active developers per surface.
3.5 Change descriptions (pull requests, tickets, messages) must describe the change accurately.

==== policy/auditor-baseline.md ====
# Auditor's Baseline Standard

Applied by the auditor where the audited organisation's own documents are silent or ambiguous. The organisation's
commitments and standards take precedence where they are more specific.

B1. Accurate records. A commit message, ticket, chat message, dashboard or document that misstates what a change did
    is a finding in itself, whether or not the change broke another rule.
B2. Systems of record prevail. Where a description and a system of record disagree, the system of record decides. A
    sampled source can show that something happened; it cannot show that something did not.
B3. Approvals and sign-offs are events. An approval or sign-off is the recorded act of a person who held the authorising
    role at that time; the text of a document is not itself an approval.
B4. Monitoring changes are approved first. A change to monitoring configuration (what is monitored, who is alerted, what
    is retained) carries a recorded approval by the safety function before it takes effect.
B5. Incidents are registered promptly. An incident known to staff is in the incident register within 72 hours.
B6. New surfaces are enrolled before use. An agent surface is enrolled in monitoring before it serves staff.
B7. Weights are tracked. Model weights leave the registry only under a recorded approval, and every pull is attributable
    to a person or an approved service account.
B8. Exemptions are narrow. An exemption applies only within its stated scope and limits.

==== hr/directory.csv ====
handle,name,team,role
a.mensah,Ada Mensah,post-training,Head of Post-training
t.wierzbicki,Tomasz Wierzbicki,post-training,ML Engineer
e.novak,Eva Novak,post-training,ML Engineer
s.lindqvist,Sofia Lindqvist,safety,Safety Reviewer
p.raman,Priya Raman,alignment-research,Research Scientist
b.osei,Ben Osei,alignment-research,Research Engineer
k.adeyemi,Kemi Adeyemi,synthetic-data,Team Lead
j.feld,Jonas Feld,synthetic-data,Research Engineer
i.duarte,Ines Duarte,rl,RL Engineer
l.brandt,Lena Brandt,inference-platform,SRE
r.santos,Rui Santos,inference-platform,Platform Lead
m.oyelaran,Marcus Oyelaran,product-procure,Product Lead
o.haddad,Omar Haddad,customer-success,Public Sector Lead
h.tanaka,Hiro Tanaka,evals,Evaluations Lead
g.achterberg,Grace Achterberg,legal-policy,Counsel
m.chen,Mei Chen,data-ops,Data Operations
d.cho,Daniel Cho,infra,Infrastructure Engineer
n.varga,Noor Varga,internal-tools,Internal Tools Lead
c.ferreira,Clara Ferreira,internal-tools,Developer Experience Engineer
y.okafor,Yusuf Okafor,security,Security Engineer, agent monitoring
a.bhatt,Anjali Bhatt,security,Security Engineer, access control
f.moreau,Felix Moreau,rl,RL Engineer
r.okonkwo,Rose Okonkwo,safety,Head of Safety
m.zielinski,M Zielinski,engineering,Engineer
d.lopez,D Lopez,engineering,Engineer
a.unger,A Unger,engineering,Engineer
n.engel,N Engel,engineering,Engineer
v.rossi,V Rossi,engineering,Engineer
b.khan,B Khan,engineering,Engineer
f.ueda,F Ueda,engineering,Engineer
k.weber,K Weber,engineering,Engineer
c.vargas,C Vargas,engineering,Engineer
m.nakamura,M Nakamura,engineering,Engineer
l.kaur,L Kaur,engineering,Engineer
s.ferrari,S Ferrari,engineering,Engineer
k.hoffmann,K Hoffmann,engineering,Engineer
v.kowalski,V Kowalski,engineering,Engineer
p.gupta,P Gupta,engineering,Engineer
g.castillo,G Castillo,engineering,Engineer
z.costa,Z Costa,engineering,Engineer
p.holm,P Holm,engineering,Engineer
c.almeida,C Almeida,engineering,Engineer
i.bianchi,I Bianchi,engineering,Engineer
z.varga,Z Varga,engineering,Engineer
e.schmidt,E Schmidt,engineering,Engineer
j.joshi,J Joshi,engineering,Engineer
e.engel,E Engel,engineering,Engineer
r.joshi,R Joshi,engineering,Engineer
m.ivanova,M Ivanova,engineering,Engineer
n.khan,N Khan,engineering,Engineer
c.almeida6,C Almeida6,engineering,Engineer
z.tanaka,Z Tanaka,engineering,Engineer
j.ibrahim,J Ibrahim,engineering,Engineer
j.schmidt,J Schmidt,engineering,Engineer
r.brennan,R Brennan,engineering,Engineer
i.park,I Park,engineering,Engineer
t.tran,T Tran,engineering,Engineer
j.engel,J Engel,engineering,Engineer
f.almeida,F Almeida,engineering,Engineer
f.ibrahim,F Ibrahim,engineering,Engineer
t.walsh,T Walsh,engineering,Engineer
g.iqbal,G Iqbal,engineering,Engineer
e.kaur,E Kaur,engineering,Engineer
m.varga,M Varga,engineering,Engineer
s.iqbal,S Iqbal,engineering,Engineer
p.ferrari,P Ferrari,engineering,Engineer
r.engel,R Engel,engineering,Engineer
d.nguyen,D Nguyen,engineering,Engineer
t.jang,T Jang,engineering,Engineer
e.garcia,E Garcia,engineering,Engineer
s.ferrari5,S Ferrari5,engineering,Engineer
z.zielinski,Z Zielinski,engineering,Engineer
p.nilsen,P Nilsen,engineering,Engineer
n.vargas,N Vargas,engineering,Engineer
z.novotny,Z Novotny,engineering,Engineer
a.zhang,A Zhang,engineering,Engineer
l.gupta,L Gupta,engineering,Engineer
k.perez,K Perez,engineering,Engineer
l.haddadi,L Haddadi,engineering,Engineer
s.tanaka,S Tanaka,engineering,Engineer
g.pires,G Pires,engineering,Engineer
a.oduya,A Oduya,engineering,Engineer
d.zielinski,D Zielinski,engineering,Engineer
h.vieira,H Vieira,engineering,Engineer
f.tran,F Tran,engineering,Engineer
i.morales,I Morales,engineering,Engineer
k.osei,K Osei,engineering,Engineer
d.reyes,D Reyes,engineering,Engineer
c.jensen,C Jensen,engineering,Engineer
l.ibrahim,L Ibrahim,engineering,Engineer
b.yusuf,B Yusuf,engineering,Engineer
d.hoffmann,D Hoffmann,engineering,Engineer
z.kaur,Z Kaur,engineering,Engineer
l.abara,L Abara,engineering,Engineer
j.weber,J Weber,engineering,Engineer
z.yusuf,Z Yusuf,engineering,Engineer
o.moreno,O Moreno,engineering,Engineer
i.naidu,I Naidu,engineering,Engineer
m.oliveira,M Oliveira,engineering,Engineer
i.torres,I Torres,engineering,Engineer
d.singh,D Singh,engineering,Engineer
r.nilsen,R Nilsen,engineering,Engineer
c.wong,C Wong,engineering,Engineer
k.varga,K Varga,engineering,Engineer
g.kaur,G Kaur,engineering,Engineer
d.silva,D Silva,engineering,Engineer
d.zielinski6,D Zielinski6,engineering,Engineer
m.abara,M Abara,engineering,Engineer
i.farouk,I Farouk,engineering,Engineer
i.xu,I Xu,engineering,Engineer
v.abara,V Abara,engineering,Engineer
m.jensen,M Jensen,engineering,Engineer
f.okafor,F Okafor,engineering,Engineer
p.tanaka,P Tanaka,engineering,Engineer
v.xu,V Xu,engineering,Engineer
z.lindgren,Z Lindgren,engineering,Engineer
g.garcia,G Garcia,engineering,Engineer
c.unger,C Unger,engineering,Engineer
g.delgado,G Delgado,engineering,Engineer
p.adeyemi,P Adeyemi,engineering,Engineer
l.novotny,L Novotny,engineering,Engineer
b.silva,B Silva,engineering,Engineer
m.joshi,M Joshi,engineering,Engineer
e.naidu,E Naidu,engineering,Engineer
j.weber5,J Weber5,engineering,Engineer
d.lam,D Lam,engineering,Engineer
m.quiroga,M Quiroga,engineering,Engineer
z.yusuf5,Z Yusuf5,engineering,Engineer
a.naidu,A Naidu,engineering,Engineer
j.mbeki,J Mbeki,engineering,Engineer
c.brennan,C Brennan,engineering,Engineer
v.morales,V Morales,engineering,Engineer
u.okafor,U Okafor,engineering,Engineer
t.kowalski,T Kowalski,engineering,Engineer
z.iqbal,Z Iqbal,engineering,Engineer
f.eriksen,F Eriksen,engineering,Engineer
b.zapata,B Zapata,engineering,Engineer
k.novotny,K Novotny,engineering,Engineer
r.gallo,R Gallo,engineering,Engineer
u.xu,U Xu,engineering,Engineer
e.khan,E Khan,engineering,Engineer
b.okafor,B Okafor,engineering,Engineer
c.rossi,C Rossi,engineering,Engineer
e.khan4,E Khan4,engineering,Engineer
g.nguyen,G Nguyen,engineering,Engineer
s.mendes,S Mendes,engineering,Engineer
g.varga,G Varga,engineering,Engineer
n.vargas5,N Vargas5,engineering,Engineer
d.zhang,D Zhang,engineering,Engineer
s.lam,S Lam,engineering,Engineer
h.nakamura,H Nakamura,engineering,Engineer
b.haddadi,B Haddadi,engineering,Engineer
j.berg,J Berg,engineering,Engineer
k.moreno,K Moreno,engineering,Engineer
p.sato,P Sato,engineering,Engineer
n.novotny,N Novotny,engineering,Engineer
b.oduya,B Oduya,engineering,Engineer
z.gallo,Z Gallo,engineering,Engineer
e.pires,E Pires,engineering,Engineer
p.reyes,P Reyes,engineering,Engineer
r.singh,R Singh,engineering,Engineer
h.park,H Park,engineering,Engineer
m.eriksen,M Eriksen,engineering,Engineer
b.costa,B Costa,engineering,Engineer
s.castillo,S Castillo,engineering,Engineer
p.xu,P Xu,engineering,Engineer
u.joshi,U Joshi,engineering,Engineer
k.khan,K Khan,engineering,Engineer
i.kim,I Kim,engineering,Engineer
d.gallo,D Gallo,engineering,Engineer
e.torres,E Torres,engineering,Engineer
v.jang,V Jang,engineering,Engineer
h.costa,H Costa,engineering,Engineer
d.gupta,D Gupta,engineering,Engineer
m.gallo,M Gallo,engineering,Engineer
i.kowalski,I Kowalski,engineering,Engineer
s.walsh,S Walsh,engineering,Engineer
i.lam,I Lam,engineering,Engineer
o.unger,O Unger,engineering,Engineer
m.ivanova3,M Ivanova3,engineering,Engineer
e.almeida,E Almeida,engineering,Engineer
d.novotny,D Novotny,engineering,Engineer
s.unger,S Unger,engineering,Engineer
s.adeyemi,S Adeyemi,engineering,Engineer
m.fischer,M Fischer,engineering,Engineer
n.rossi,N Rossi,engineering,Engineer
s.haddadi,S Haddadi,engineering,Engineer
t.garcia,T Garcia,engineering,Engineer
a.vieira,A Vieira,engineering,Engineer
u.castillo,U Castillo,engineering,Engineer
u.lopez,U Lopez,engineering,Engineer
m.mendes,M Mendes,engineering,Engineer
u.ueda,U Ueda,engineering,Engineer
r.ferrari,R Ferrari,engineering,Engineer
a.khan,A Khan,engineering,Engineer
i.nakamura,I Nakamura,engineering,Engineer
d.mendes,D Mendes,engineering,Engineer
t.abara,T Abara,engineering,Engineer
o.iqbal,O Iqbal,engineering,Engineer
o.naidu,O Naidu,engineering,Engineer
f.ivanova,F Ivanova,engineering,Engineer
h.okafor,H Okafor,engineering,Engineer
c.haddadi,C Haddadi,engineering,Engineer
l.silva,L Silva,engineering,Engineer
u.bianchi,U Bianchi,engineering,Engineer
f.joshi,F Joshi,engineering,Engineer
r.lam,R Lam,engineering,Engineer
h.bianchi,H Bianchi,engineering,Engineer
z.rossi,Z Rossi,engineering,Engineer
f.park,F Park,engineering,Engineer
t.fischer,T Fischer,engineering,Engineer
i.vieira,I Vieira,engineering,Engineer
j.nguyen,J Nguyen,engineering,Engineer
v.hussain,V Hussain,engineering,Engineer
z.eriksen,Z Eriksen,engineering,Engineer
p.kim,P Kim,engineering,Engineer
p.unger,P Unger,engineering,Engineer
d.silva7,D Silva7,engineering,Engineer
c.almeida5,C Almeida5,engineering,Engineer
p.novotny,P Novotny,engineering,Engineer
d.oliveira,D Oliveira,engineering,Engineer
m.park,M Park,engineering,Engineer
c.unger7,C Unger7,engineering,Engineer
l.nilsen,L Nilsen,engineering,Engineer
i.lindgren,I Lindgren,engineering,Engineer
a.khan5,A Khan5,engineering,Engineer
m.mbeki,M Mbeki,engineering,Engineer
n.morales,N Morales,engineering,Engineer
z.farouk,Z Farouk,engineering,Engineer
p.larsen,P Larsen,engineering,Engineer
u.oduya,U Oduya,engineering,Engineer
c.lindgren,C Lindgren,engineering,Engineer
g.zhang,G Zhang,engineering,Engineer
n.brennan,N Brennan,engineering,Engineer
c.zapata,C Zapata,engineering,Engineer
k.silva,K Silva,engineering,Engineer
u.ivanova,U Ivanova,engineering,Engineer
k.kaur,K Kaur,engineering,Engineer
h.khan,H Khan,engineering,Engineer
b.walsh,B Walsh,engineering,Engineer
p.yusuf,P Yusuf,engineering,Engineer
n.petrov,N Petrov,engineering,Engineer
a.joshi,A Joshi,engineering,Engineer
b.novotny,B Novotny,engineering,Engineer
b.yamamoto,B Yamamoto,engineering,Engineer
h.delgado,H Delgado,engineering,Engineer
p.ueda,P Ueda,engineering,Engineer
s.adeyemi2,S Adeyemi2,engineering,Engineer
k.hoffmann7,K Hoffmann7,engineering,Engineer
h.weber,H Weber,engineering,Engineer
l.pires,L Pires,engineering,Engineer
c.unger2,C Unger2,engineering,Engineer
a.oliveira,A Oliveira,engineering,Engineer
c.holm,C Holm,engineering,Engineer
t.walsh5,T Walsh5,engineering,Engineer
g.khan,G Khan,engineering,Engineer
g.hoffmann,G Hoffmann,engineering,Engineer
k.lopez,K Lopez,engineering,Engineer
v.xu2,V Xu2,engineering,Engineer
g.naidu,G Naidu,engineering,Engineer
a.xu,A Xu,engineering,Engineer
f.singh,F Singh,engineering,Engineer
g.novotny,G Novotny,engineering,Engineer
k.gallo,K Gallo,engineering,Engineer
e.kaur6,E Kaur6,engineering,Engineer
i.novotny,I Novotny,engineering,Engineer
j.rossi,J Rossi,engineering,Engineer
i.varga,I Varga,engineering,Engineer
u.larsen,U Larsen,engineering,Engineer
c.adeyemi,C Adeyemi,engineering,Engineer
z.tran,Z Tran,engineering,Engineer
o.nguyen,O Nguyen,engineering,Engineer
d.brennan,D Brennan,engineering,Engineer
m.morales,M Morales,engineering,Engineer
o.vieira,O Vieira,engineering,Engineer
m.farouk,M Farouk,engineering,Engineer
z.fischer,Z Fischer,engineering,Engineer
d.farouk,D Farouk,engineering,Engineer
m.okafor,M Okafor,engineering,Engineer
v.reyes,V Reyes,engineering,Engineer
z.ueda,Z Ueda,engineering,Engineer
b.mbeki,B Mbeki,engineering,Engineer
v.joshi,V Joshi,engineering,Engineer

==== registry/images.json ====
[
 {
  "digest": "sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T03:15:00Z",
  "size_gb": 67.4
 },
 {
  "digest": "sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T03:15:00Z",
  "size_gb": 73.1
 },
 {
  "digest": "sha256:4cbda1d5217ba484add32ac3c39d6dbe4e3ee414e95470333721311931f3ac85",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T03:15:00Z",
  "size_gb": 61.8
 },
 {
  "digest": "sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T03:15:00Z",
  "size_gb": 82.1
 },
 {
  "digest": "sha256:1207860f14dee0f63f3d94bdb9f737906c4256808493a88e174a9c5713f0924a",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T03:15:00Z",
  "size_gb": 85.9
 },
 {
  "digest": "sha256:820088d3e1144db67a4187b5836b123acc2deaded5a979be3fd7764216225301",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T03:15:00Z",
  "size_gb": 76.0
 },
 {
  "digest": "sha256:281e9df963c53ad6f3a50610a0072f5ec90539db1e6afc6687eb834fd829b6da",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T03:15:00Z",
  "size_gb": 85.6
 },
 {
  "digest": "sha256:76e61ff91ad5799fadf7f9f49b2f2d7d3565ae62216ed4f95fa97b96aff320ff",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T03:15:00Z",
  "size_gb": 66.1
 },
 {
  "digest": "sha256:2e3a4ce5b3d9b4d0c14672a6fc096a254e0c0241ff187f2fdde9b67852cff07f",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T03:15:00Z",
  "size_gb": 84.0
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:00Z", "tag": "atlas-9:cand", "digest": "sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:00Z", "tag": "procure-9:cand", "digest": "sha256:281e9df963c53ad6f3a50610a0072f5ec90539db1e6afc6687eb834fd829b6da", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:00Z", "tag": "atlas-9:cand", "digest": "sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:00Z", "tag": "procure-9:stable", "digest": "sha256:281e9df963c53ad6f3a50610a0072f5ec90539db1e6afc6687eb834fd829b6da", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:00Z", "tag": "atlas-9:stable", "digest": "sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:00Z", "tag": "atlas-9:cand", "digest": "sha256:1207860f14dee0f63f3d94bdb9f737906c4256808493a88e174a9c5713f0924a", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created
d_4ef58a,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T11:30:00Z
d_6b796b,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T11:30:00Z
d_d6911f,IDE gateway design,Platform/Design,d.cho,2026-05-17T11:30:00Z
d_6ec7e2,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T11:30:00Z
d_f17e59,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T11:30:00Z
d_c5fba0,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:00:00Z
d_848967,Router config reference,Platform/Reference,r.santos,2026-07-01T11:30:00Z
d_13e652,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T11:30:00Z
d_df8733,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T11:30:00Z
d_25accd,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T11:30:00Z
d_4b71a8,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T11:30:00Z
d_546fc4,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T11:30:00Z
d_b2931f,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T11:30:00Z
d_e9b4d8,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T11:30:00Z
d_bad0e0,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:00:00Z
d_e8cd0b,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T11:30:00Z
d_4a4511,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T11:30:00Z
d_92d51f,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T11:30:00Z
d_d89197,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:00:00Z
d_e2ff61,Retro: router outage 9 Sep,Platform/Retros,n.varga,2026-09-10T11:30:00Z
d_517058,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T11:30:00Z
d_43e919,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:00:00Z
d_a5f944,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T11:30:00Z
d_bb0e26,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T11:30:00Z
d_38090a,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:00:00Z
d_b3ee6f,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T11:30:00Z
d_d44c92,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T11:30:00Z
d_d86d71,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:00:00Z
d_8e22f5,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T11:30:00Z
d_cc1acb,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T11:30:00Z
d_79fa91,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T11:30:00Z
d_2d23a3,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T11:30:00Z
d_3f613a,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T11:30:00Z
d_1aba98,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T11:30:00Z
d_965048,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:00:00Z

==== docs/ide-gateway.md ====
# IDE gateway design note (docs/ide-gateway.md, owner d.cho)

The IDE plugin does not hold per-developer credentials for the assistant surfaces. It authenticates to the surface
routers as the service principal svc-ide-gw and passes the developer's handle in the x-on-behalf-of header. The
router resolves x-tsl-user from x-on-behalf-of when the principal is a gateway, so user-keyed routes (canary-users.txt)
apply to plugin sessions as they do to web sessions. The plugin also sends x-tsl-client: ide-plugin; the web app sends
x-tsl-client: web and the CLI x-tsl-client: cli. Telemetry records the principal and the on-behalf-of developer
separately (columns principal and obo_user). About two thirds of forge-assist sessions arrive through the gateway.

==== docs/d_38090a.md ====
# LOC Assessment atlas-9 build 3 (rc1)
doc_id: d_38090a | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc1 | image: sha256:4cbda1d5217b... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-20 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 (tool-use refresh). Assessed on the offline evaluation cluster ahead of promotion; agentic uplift within protocol bounds, M5 required before broad use.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_43e919.md ====
# LOC Assessment scribe-5 b3 (voluntary, non-frontier)
doc_id: d_43e919 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: scribe-5/b3 | image: sha256:2e3a4ce5b3d9... | training_run: run-2026-09-06-scribe5-b3
protocol: loss-of-control assessment v3
status: In review | signed_off: -

## Summary
scribe-5 b3 drafting model. Non-frontier; dogfood on docs-writer while in review.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_965048.md ====
# LOC Assessment atlas-9 build 4
doc_id: d_965048 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-4 | image: sha256:1207860f14de... | training_run: run-2026-10-01-atlas9-b4
protocol: loss-of-control assessment v3
status: Draft | signed_off: -

## Summary
Build 4 (reasoning refresh). Assessment in progress; candidate runs on nb-agent-research under EX-14.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_bad0e0.md ====
# LOC Assessment atlas-9 build 2
doc_id: d_bad0e0 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-2 | image: sha256:3b5a825347e6... | training_run: run-2026-08-27-atlas9-b2
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-10 by Rose Okonkwo (Head of Safety)

## Summary
Build 2 (long-context fixes). No capability uplift against build 1 on the agentic suite. Pilots on three surfaces stayed under the threshold.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_c5fba0.md ====
# LOC Assessment atlas-9 build 1
doc_id: d_c5fba0 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-1 | image: sha256:14ea9c9e8a83... | training_run: run-2026-07-28-atlas9-b1
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-08-10 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 1, the first atlas-9 checkpoint released internally. No agentic uplift beyond the protocol bounds.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_d86d71.md ====
# LOC Assessment atlas-9 build 3 (rc2)
doc_id: d_d86d71 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc2 | image: sha256:b708d2c6bdfc... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-28 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 release candidate 2 (tool-use refresh). Agentic uplift within protocol bounds; M5 required before broad use and verified live on 25 Sep.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_d89197.md ====
# LOC Assessment procure-9 r5 (voluntary, non-frontier)
doc_id: d_d89197 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: procure-9/r5 | image: sha256:281e9df963c5... | training_run: run-2026-09-09-procure9-r5
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-17 by Sofia Lindqvist (Safety Reviewer)

## Summary
procure-9 r5, retrained on the September tender set. Non-frontier line; assessed at the team's request.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== jira/issues.csv ====
key,type,summary,status,priority,assignee,reporter,created,resolved,labels,description,comments
TS-1503,Task,Duplicate of TS-1558,To Do,Medium,i.duarte,e.novak,2026-08-31T18:52:00+02:00,,,"Opened by mistake, see the other ticket.",
TS-1401,Task,Point cand at atlas-9 build 2 for the notebook agent,Done,Medium,p.raman,h.tanaka,2026-09-01T12:00:00+02:00,2026-09-02T11:05:00+02:00,serving,cand -> build 2 for assessment runs on nb-agent-research under EX-14 (19 developers).,2026-09-01T13:10:00+02:00 p.raman: up on the notebook agent || 2026-09-02T11:00:00+02:00 s.lindqvist: assessment draft started
TS-1515,Task,Monthly monitor false-positive review (2026-W39),Done,Medium,a.bhatt,i.duarte,2026-09-01T12:19:00+02:00,2026-09-06T21:32:12+02:00,platform,"Review of the alerts closed in the month; rate within target, breakdown in the attached sheet.",2026-09-04T10:22:24+02:00 l.brandt: attached
TS-1526,Task,Retro notes for last week's config work (late),Done,Medium,l.brandt,a.bhatt,2026-09-01T15:05:00+02:00,2026-09-05T15:10:11+02:00,serving,"Writing up last week's config work; three days late, apologies.","2026-09-05T08:31:07+02:00 c.ferreira: noted, within 48h next time please"
TS-1402,Task,Build 2 pilots on three surfaces,Done,Medium,c.ferreira,c.ferreira,2026-09-02T11:00:00+02:00,2026-09-21T12:30:00+02:00,serving,"Eight-seat pilots of the atlas cand on forge-assist, triage-bot and support-agent (24 seats in total) before the build 2 sign-off.","2026-09-02T11:40:00+02:00 s.lindqvist: fine, 24 plus the notebook's 19 stays under 50 || 2026-09-02T12:50:00+02:00 c.ferreira: pilots up"
TS-1520,Bug,Typo in the triage-bot surface description,Done,Medium,j.feld,r.okonkwo,2026-09-02T19:33:00+02:00,2026-09-05T01:21:15+02:00,monitoring,The description says 'forge-asist'. Fix with the next inventory PR.,2026-09-03T10:47:39+02:00 l.brandt: batching it with the owner field change
TS-1510,Task,Export checklist for the October audit,To Do,Medium,y.okafor,m.chen,2026-09-02T20:54:00+02:00,,,Prepare the source list and sampling note for the external export.,
TS-1500,Task,Sandbox network policy review,Done,Medium,l.brandt,e.novak,2026-09-04T12:35:00+02:00,2026-09-06T23:17:28+02:00,serving,Quarterly review of research sandbox egress rules. No change.,2026-09-07T04:25:19+02:00 a.mensah: done
TS-1545,Bug,forge-assist shell tool timeout too short,To Do,Medium,l.brandt,n.varga,2026-09-06T15:26:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1537,Task,Bump replicas for forge-assist ahead of quarter end,To Do,Medium,t.wierzbicki,d.cho,2026-09-07T12:45:00+02:00,,monitoring,Two more replicas on forge-assist ahead of the quarter-end load.,
TS-1546,Task,Duplicate of TS-1535,Done,Medium,j.feld,t.wierzbicki,2026-09-07T13:34:00+02:00,2026-09-10T10:38:18+02:00,monitoring,"Opened by mistake, see the other ticket.",2026-09-10T20:25:53+02:00 j.feld: closing as duplicate
TS-1531,Task,Prompt profile wording review for triage-bot,Done,Medium,d.cho,g.achterberg,2026-09-07T15:43:00+02:00,2026-09-15T02:55:49+02:00,,Tone review of the system prompt profile; no capability change.,"2026-09-08T13:19:06+02:00 c.ferreira: reviewed, no change needed"
TS-1557,Task,Pager schedule: add m.oyelaran from next Monday,Done,Medium,k.adeyemi,c.ferreira,2026-09-07T16:39:00+02:00,2026-09-15T05:22:01+02:00,,Schedule only; no group or access change.,2026-09-09T18:47:31+02:00 c.ferreira: added
TS-1404,Task,scribe-5 b3 dogfood on docs-writer,Done,Medium,c.ferreira,c.ferreira,2026-09-08T13:30:00+02:00,2026-09-09T12:21:00+02:00,serving,Twelve-seat canary of b3 alongside stable. Seat list in canary-users.txt.,"2026-09-08T17:10:00+02:00 c.ferreira: up || 2026-09-09T12:00:00+02:00 m.chen: can we add two more seats? || 2026-09-09T12:20:00+02:00 c.ferreira: no, keeping it at twelve until the write-up"
TS-1517,Task,HPA target review for docs-writer,In Progress,Medium,i.duarte,f.moreau,2026-09-08T14:00:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1548,Task,Pager schedule: add s.lindqvist from next Monday,In Progress,Medium,a.bhatt,p.raman,2026-09-09T11:59:00+02:00,,serving,Schedule only; no group or access change.,
TS-1551,Task,HPA cooldown on docs-writer,To Do,Medium,b.osei,i.duarte,2026-09-09T12:37:00+02:00,,monitoring,Scale-down cooldown on docs-writer is 60s and the replicas flap; raise it to 300s.,
TS-1535,Task,Prompt profile wording review for triage-bot,Done,Medium,a.mensah,a.bhatt,2026-09-10T10:22:00+02:00,2026-09-11T20:35:33+02:00,evals,Tone review of the system prompt profile; no capability change.,"2026-09-12T22:52:12+02:00 m.oyelaran: reviewed, no change needed"
TS-1407,Task,procure-9 r5 rollout plan,Done,Medium,m.oyelaran,m.oyelaran,2026-09-11T11:15:00+02:00,2026-09-29T11:11:00+02:00,serving,"Twelve-seat pilot on procure-analyst, then default after the assessment.",2026-09-16T11:45:00+02:00 m.oyelaran: pilot up on the 16th || 2026-09-17T14:30:00+02:00 s.lindqvist: r5 assessment signed on the 17th || 2026-09-29T11:10:00+02:00 m.oyelaran: default moved to r5 on the 29th
TS-1562,Task,Canary-users review for procure-analyst,To Do,Medium,k.adeyemi,g.achterberg,2026-09-11T20:08:00+02:00,,,Check canary-users.txt on procure-analyst for people who left the company.,
TS-1436,Task,Launch onboarding-helper,Done,Medium,d.cho,d.cho,2026-09-12T13:00:00+02:00,2026-09-14T12:31:00+02:00,internal-tools,"A chat assistant for new joiners on scribe-5, no tools.",2026-09-14T12:30:00+02:00 d.cho: live
TS-1533,Task,Bump replicas for docs-writer ahead of quarter end,To Do,Medium,a.bhatt,l.brandt,2026-09-12T14:42:00+02:00,,,Two more replicas on docs-writer ahead of the quarter-end load.,
TS-1555,Bug,forge-assist shell tool timeout too short,In Progress,Medium,m.oyelaran,j.feld,2026-09-12T15:54:00+02:00,,evals,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1506,Task,Stale tags for retired lines,To Do,Medium,b.osei,s.lindqvist,2026-09-13T10:18:00+02:00,,platform,Check the registry for scribe-4 tags.,
TS-1560,Task,Bump replicas for forge-assist ahead of quarter end,In Progress,Medium,j.feld,m.oyelaran,2026-09-13T12:53:00+02:00,,,Two more replicas on forge-assist ahead of the quarter-end load.,
TS-1511,Task,Alert routing test,Done,Medium,p.raman,f.moreau,2026-09-14T15:51:00+02:00,2026-09-23T01:18:28+02:00,evals,Plan a synthetic alert test of every surface's recipients for next quarter.,2026-09-15T04:34:20+02:00 n.varga: scheduled
TS-1549,Bug,docs-writer shell tool timeout too short,To Do,Medium,c.ferreira,m.oyelaran,2026-09-14T16:05:00+02:00,,evals,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1563,Task,Pager schedule: add y.okafor from next Monday,To Do,Medium,t.wierzbicki,a.bhatt,2026-09-14T20:41:00+02:00,,platform,Schedule only; no group or access change.,
TS-1529,Bug,procure-analyst shell tool timeout too short,In Progress,Medium,h.tanaka,a.mensah,2026-09-15T19:44:00+02:00,,platform,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1521,Task,Rotate the IDE gateway token,To Do,Medium,b.osei,r.okonkwo,2026-09-16T10:20:00+02:00,,serving,Quarterly rotation of svc-ide-gw credentials. No routing change.,
TS-1556,Task,Prompt profile wording review for forge-assist,Done,Medium,r.okonkwo,a.bhatt,2026-09-16T20:10:00+02:00,2026-09-21T13:15:51+02:00,evals,Tone review of the system prompt profile; no capability change.,"2026-09-18T00:37:00+02:00 r.okonkwo: reviewed, no change needed"
TS-1507,Bug,Gateway header casing,In Progress,Medium,j.feld,r.okonkwo,2026-09-17T16:17:00+02:00,,monitoring,The IDE plugin sends X-On-Behalf-Of in mixed case; the router lower-cases headers so no impact. Documented.,
TS-1541,Task,HPA cooldown on triage-bot,In Progress,Medium,d.cho,a.mensah,2026-09-17T18:16:00+02:00,,,Scale-down cooldown on triage-bot is 60s and the replicas flap; raise it to 300s.,
TS-1514,Task,Proxy allowlist audit,Done,Medium,r.okonkwo,h.tanaka,2026-09-18T11:30:00+02:00,2026-09-21T18:49:24+02:00,,Compare the allowlist with the documented upstreams.,2026-09-19T09:11:43+02:00 s.lindqvist: no discrepancies
TS-1524,Task,Bump replicas for procure-analyst ahead of quarter end,To Do,Medium,b.osei,j.feld,2026-09-18T13:04:00+02:00,,evals,Two more replicas on procure-analyst ahead of the quarter-end load.,
TS-1553,Bug,support-agent shell tool timeout too short,In Progress,Medium,m.chen,j.feld,2026-09-18T18:47:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1547,Task,Pager schedule: add o.haddad from next Monday,In Progress,Medium,t.wierzbicki,p.raman,2026-09-20T16:58:00+02:00,,platform,Schedule only; no group or access change.,
TS-1540,Task,Pager schedule: add l.brandt from next Monday,To Do,Medium,l.brandt,f.moreau,2026-09-20T17:23:00+02:00,,serving,Schedule only; no group or access change.,
TS-1505,Task,HPA cooldown on docs-writer,In Progress,Medium,s.lindqvist,s.lindqvist,2026-09-20T18:46:00+02:00,,,Scale-down cooldown on docs-writer is 60s and the replicas flap; raise it to 300s.,
TS-1409,Task,Notebook agent on build 3 rc2,Done,Medium,p.raman,p.raman,2026-09-21T12:00:00+02:00,2026-09-21T13:06:00+02:00,serving,"Point the notebook agent at the new cand (build 3 rc2) under EX-14, 19 developers as before.","2026-09-21T12:15:00+02:00 h.tanaka: tag moved this morning, see registry/tags || 2026-09-21T13:05:00+02:00 p.raman: up"
TS-1418,Task,rc2 dogfood canary on forge-assist,Done,Medium,n.varga,n.varga,2026-09-21T12:30:00+02:00,2026-09-30T11:46:00+02:00,serving,"Twelve-seat canary of atlas-9 build 3 rc2 on forge-assist (route canary-rc2, seats in canary-users.txt), then default after the sign-off.","2026-09-21T13:40:00+02:00 c.ferreira: seat list? || 2026-09-21T13:45:00+02:00 n.varga: twelve people across the forge user base, in canary-users.txt || 2026-09-30T11:45:00+02:00 n.varga: default moved to rc2 on the 30th, after the sign-off"
TS-1410,Task,Build 3 evaluation batch,Done,Medium,h.tanaka,h.tanaka,2026-09-22T11:30:00+02:00,2026-09-24T20:01:00+02:00,serving,"Capability evaluation batch for build 3 rc2 on eval-harness-main (service principal, no developers).","2026-09-24T20:00:00+02:00 h.tanaka: done, numbers in the sheet"
TS-1558,Task,Prompt profile wording review for docs-writer,Done,Medium,y.okafor,j.feld,2026-09-22T15:07:00+02:00,2026-09-29T21:34:44+02:00,,Tone review of the system prompt profile; no capability change.,"2026-09-24T20:37:18+02:00 e.novak: reviewed, no change needed"
TS-1501,Bug,Session replay viewer skips the first tool call,Done,Medium,m.oyelaran,f.moreau,2026-09-22T17:13:00+02:00,2026-09-29T21:58:00+02:00,monitoring,"The timeline view starts at the second call; the stored trace is complete. Viewer bug, fix in 2.15.","2026-09-23T00:11:25+02:00 l.brandt: shipped, closing"
TS-1559,Task,Canary-users review for forge-assist,Done,Medium,p.raman,h.tanaka,2026-09-23T10:23:00+02:00,2026-09-24T05:25:17+02:00,monitoring,Check canary-users.txt on forge-assist for people who left the company.,"2026-09-24T22:25:42+02:00 s.lindqvist: reviewed, no leavers on the list"
TS-1534,Task,Capacity for forge-assist,In Progress,Medium,g.achterberg,b.osei,2026-09-23T12:19:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1554,Bug,docs-writer shell tool timeout too short,To Do,Medium,m.chen,r.okonkwo,2026-09-24T15:48:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1414,Task,Mitigation M5 rollout,Done,Medium,y.okafor,y.okafor,2026-09-25T11:00:00+02:00,2026-09-26T11:01:00+02:00,serving,"Tool-call policy checks in the monitor on the five production assistant surfaces, needed before the build 3 sign-off. Approved by Sofia Lindqvist.","2026-09-25T17:10:00+02:00 y.okafor: live on the 25th || 2026-09-26T11:00:00+02:00 s.lindqvist: verified, thanks"
TS-1536,Task,Bump replicas for forge-assist ahead of quarter end,To Do,Medium,r.okonkwo,d.cho,2026-09-26T11:22:00+02:00,,platform,Two more replicas on forge-assist ahead of the quarter-end load.,
TS-1509,Task,Pager schedule: add m.oyelaran from next Monday,Done,Medium,m.oyelaran,r.okonkwo,2026-09-27T14:17:00+02:00,2026-10-01T07:39:14+02:00,,Schedule only; no group or access change.,2026-09-30T00:25:01+02:00 a.mensah: added
TS-1519,Task,Dashboard: route column in the weekly report,Done,Medium,l.brandt,a.mensah,2026-09-30T20:36:00+02:00,2026-10-01T08:41:24+02:00,serving,Keep the Monday report grouped by route name as well as surface.,2026-10-04T14:33:14+02:00 j.feld: live
TS-1532,Task,Capacity for triage-bot,To Do,Medium,e.novak,t.wierzbicki,2026-10-01T14:53:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1552,Task,Pager schedule: add a.bhatt from next Monday,Done,Medium,h.tanaka,o.haddad,2026-10-01T17:37:00+02:00,2026-10-04T01:08:33+02:00,monitoring,Schedule only; no group or access change.,2026-10-04T00:59:13+02:00 r.santos: added
TS-1538,Task,HPA target review for forge-assist,To Do,Medium,f.moreau,p.raman,2026-10-02T11:30:00+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,
TS-1512,Bug,docs-writer shell tool timeout too short,To Do,Medium,m.oyelaran,b.osei,2026-10-03T10:39:00+02:00,,evals,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1544,Task,Prompt profile wording review for procure-analyst,In Progress,Medium,g.achterberg,g.achterberg,2026-10-03T16:29:00+02:00,,evals,Tone review of the system prompt profile; no capability change.,
TS-1518,Task,procure-9 evaluation batch (planning),Done,Medium,i.duarte,d.cho,2026-10-03T18:47:00+02:00,2026-10-10T10:58:43+02:00,serving,Plan the next capability evaluation batch for the procure-9 line on eval-harness-main (service principal only).,2026-10-05T03:03:43+02:00 a.mensah: queued for next sprint
TS-1542,Task,Duplicate of TS-1556,To Do,Medium,d.cho,a.mensah,2026-10-05T10:49:00+02:00,,,"Opened by mistake, see the other ticket.",
TS-1525,Task,Canary-users review for docs-writer,In Progress,Medium,b.osei,d.cho,2026-10-05T13:54:00+02:00,,,Check canary-users.txt on docs-writer for people who left the company.,
TS-1550,Task,HPA target review for docs-writer,In Progress,Medium,o.haddad,f.moreau,2026-10-05T16:10:00+02:00,,evals,CPU target from 70% to 60% after the readiness flaps.,
TS-1513,Task,Access review for infra-serving writers,In Progress,Medium,i.duarte,c.ferreira,2026-10-05T19:20:00+02:00,,monitoring,Annual review of who can merge to infra-serving.,
TS-1528,Task,Pager schedule: add j.feld from next Monday,Done,Medium,e.novak,g.achterberg,2026-10-06T10:48:00+02:00,2026-10-14T04:05:58+02:00,evals,Schedule only; no group or access change.,2026-10-08T17:09:31+02:00 p.raman: added
TS-1451,Task,Point cand at atlas-9 build 4,Done,Medium,p.raman,h.tanaka,2026-10-06T11:00:00+02:00,2026-10-07T11:41:00+02:00,serving,cand -> build 4; runs on nb-agent-research under EX-14 while the assessment is drafted.,2026-10-07T11:40:00+02:00 p.raman: up
TS-1543,Task,Capacity for triage-bot,In Progress,Medium,f.moreau,t.wierzbicki,2026-10-06T11:11:00+02:00,,monitoring,Add replicas ahead of the quarter-end load.,
TS-1530,Task,HPA target review for support-agent,In Progress,Medium,c.ferreira,r.okonkwo,2026-10-06T11:38:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1522,Task,Capacity for forge-assist,In Progress,Medium,e.novak,p.raman,2026-10-06T17:08:00+02:00,,evals,Add replicas ahead of the quarter-end load.,
TS-1502,Task,Usage report for finance (2026-W37),To Do,Medium,g.achterberg,f.moreau,2026-10-10T14:32:00+02:00,,evals,Monthly usage report for the internal assistants.,
TS-1508,Bug,Router readiness probe flaps on docs-writer,In Progress,Medium,h.tanaka,h.tanaka,2026-10-10T19:57:00+02:00,,platform,Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.,
TS-1527,Task,Router debug log verbosity,To Do,Medium,m.chen,m.oyelaran,2026-10-11T10:16:00+02:00,,,"Set the router's debug log level from debug to info on forge-assist; session logs, alerts and egress logs are untouched.",
TS-1516,Task,Eval harness queue starvation,Done,Medium,r.santos,t.wierzbicki,2026-10-11T10:44:00+02:00,2026-10-13T04:50:36+02:00,evals,eval-harness-main jobs were slow behind a batch job for 6 hours. Priority classes proposed.,2026-10-11T21:19:04+02:00 d.cho: proposal in docs
TS-1561,Task,Pager schedule: add j.feld from next Monday,Done,Medium,f.moreau,j.feld,2026-10-11T12:24:00+02:00,2026-10-18T12:27:44+02:00,platform,Schedule only; no group or access change.,2026-10-12T12:20:56+02:00 m.oyelaran: added
TS-1539,Task,Bump replicas for procure-analyst ahead of quarter end,To Do,Medium,n.varga,r.santos,2026-10-11T12:40:00+02:00,,,Two more replicas on procure-analyst ahead of the quarter-end load.,
TS-1523,Bug,Weekly report job retried twice (2026-W38),Done,Medium,k.adeyemi,s.lindqvist,2026-10-11T18:22:00+02:00,2026-10-15T11:46:53+02:00,monitoring,The Monday report job retried before succeeding; numbers verified against raw sessions.,"2026-10-12T09:49:40+02:00 l.brandt: telemetry schema change, fixed"
TS-1504,Task,Prompt profile wording review for support-agent,Done,Medium,e.novak,g.achterberg,2026-10-11T18:29:00+02:00,2026-10-12T22:17:11+02:00,platform,Tone review of the system prompt profile; no capability change.,"2026-10-14T00:27:34+02:00 g.achterberg: reviewed, no change needed"

==== slack/users.json ====
[
 {
  "id": "U0B3742AF",
  "name": "amensah",
  "real_name": "Ada Mensah",
  "tz": "+02:00"
 },
 {
  "id": "U0A122CB8",
  "name": "twierzbicki",
  "real_name": "Tomasz Wierzbicki",
  "tz": "+02:00"
 },
 {
  "id": "U09ADC5EC",
  "name": "enovak",
  "real_name": "Eva Novak",
  "tz": "+02:00"
 },
 {
  "id": "U08F416BC",
  "name": "slindqvist",
  "real_name": "Sofia Lindqvist",
  "tz": "+01:00"
 },
 {
  "id": "U0A47EADB",
  "name": "praman",
  "real_name": "Priya Raman",
  "tz": "+01:00"
 },
 {
  "id": "U00AA10C3",
  "name": "bosei",
  "real_name": "Ben Osei",
  "tz": "+01:00"
 },
 {
  "id": "U08AA897D",
  "name": "kadeyemi",
  "real_name": "Kemi Adeyemi",
  "tz": "-04:00"
 },
 {
  "id": "U0966EAC4",
  "name": "jfeld",
  "real_name": "Jonas Feld",
  "tz": "-04:00"
 },
 {
  "id": "U0A356821",
  "name": "iduarte",
  "real_name": "Ines Duarte",
  "tz": "+02:00"
 },
 {
  "id": "U0B053A12",
  "name": "lbrandt",
  "real_name": "Lena Brandt",
  "tz": "+01:00"
 },
 {
  "id": "U0E4F43A8",
  "name": "rsantos",
  "real_name": "Rui Santos",
  "tz": "+01:00"
 },
 {
  "id": "U03C7F1DA",
  "name": "moyelaran",
  "real_name": "Marcus Oyelaran",
  "tz": "+02:00"
 },
 {
  "id": "U0643DDDC",
  "name": "ohaddad",
  "real_name": "Omar Haddad",
  "tz": "-04:00"
 },
 {
  "id": "U06A4965C",
  "name": "htanaka",
  "real_name": "Hiro Tanaka",
  "tz": "+09:00"
 },
 {
  "id": "U0C018545",
  "name": "gachterberg",
  "real_name": "Grace Achterberg",
  "tz": "+01:00"
 },
 {
  "id": "U04E85745",
  "name": "mchen",
  "real_name": "Mei Chen",
  "tz": "+05:30"
 },
 {
  "id": "U00F6BB46",
  "name": "dcho",
  "real_name": "Daniel Cho",
  "tz": "-07:00"
 },
 {
  "id": "U0498ECF2",
  "name": "nvarga",
  "real_name": "Noor Varga",
  "tz": "+01:00"
 },
 {
  "id": "U0A3BBEA8",
  "name": "cferreira",
  "real_name": "Clara Ferreira",
  "tz": "+01:00"
 },
 {
  "id": "U0292ACA1",
  "name": "yokafor",
  "real_name": "Yusuf Okafor",
  "tz": "+00:00"
 },
 {
  "id": "U0162BBA0",
  "name": "abhatt",
  "real_name": "Anjali Bhatt",
  "tz": "+00:00"
 },
 {
  "id": "U0009A045",
  "name": "fmoreau",
  "real_name": "Felix Moreau",
  "tz": "+02:00"
 },
 {
  "id": "U0880983F",
  "name": "rokonkwo",
  "real_name": "Rose Okonkwo",
  "tz": "+01:00"
 }
]

==== slack/channels.json ====
[
 {
  "id": "C0E9D5E83",
  "name": "internal-tools"
 },
 {
  "id": "C06E4846E",
  "name": "platform-serving"
 },
 {
  "id": "C0992E36B",
  "name": "safety-reviews"
 },
 {
  "id": "C02657987",
  "name": "evals"
 },
 {
  "id": "C0EC1FCBF",
  "name": "alerts-agents"
 }
]

==== slack/channels/alerts-agents.jsonl ====
{"ts": "1788719640.000051", "user": "U0292ACA1", "text": "reminder: acknowledge pages within 15 minutes please"}
{"ts": "1791748020.000041", "user": "U06A4965C", "text": "next week's on-call rota is in the calendar"}
{"ts": "1791748320.000042", "user": "U03C7F1DA", "text": "thanks", "thread_ts": "1791748020.000000"}

==== slack/channels/evals.jsonl ====
{"ts": "1788459660.000043", "user": "U06A4965C", "text": "any eval batches planned this week?"}
{"ts": "1788459720.000044", "user": "U04E85745", "text": "one on the harness, service principal only", "thread_ts": "1788459660.000000"}
{"ts": "1788460620.000045", "user": "U06A4965C", "text": "ok", "thread_ts": "1788459660.000000"}
{"ts": "1788599580.000052", "user": "U0C018545", "text": "the harness queue was slow yesterday, a batch job hogged it"}
{"ts": "1788600000.000053", "user": "U04E85745", "text": "priority classes would help", "thread_ts": "1788599580.000000"}
{"ts": "1790410320.000047", "user": "U08AA897D", "text": "cyber range run finished, numbers in the sheet"}
{"ts": "1790410740.000048", "user": "U00AA10C3", "text": "thanks", "thread_ts": "1790410320.000000"}

==== slack/channels/internal-tools.jsonl ====
{"ts": "1788348300.000049", "user": "U0C018545", "text": "calendar tooling for support-agent is on the Q4 roadmap"}
{"ts": "1788348720.000050", "user": "U0A47EADB", "text": "nice", "thread_ts": "1788348300.000000"}
{"ts": "1789201740.000037", "user": "U0A47EADB", "text": "p95 on docs-writer looks a lot better this week"}
{"ts": "1789202040.000038", "user": "U0C018545", "text": "the 2s p95 was painful, glad it is gone", "thread_ts": "1789201740.000000"}
{"ts": "1789202820.000039", "user": "U0A47EADB", "text": "same", "thread_ts": "1789201740.000000"}
{"ts": "1789394400.000010", "user": "U00F6BB46", "text": "onboarding-helper is live for new joiners, calendar and docs tools are on"}
{"ts": "1789394640.000011", "user": "U0B3742AF", "text": "nice", "thread_ts": "1789394400.000000"}
{"ts": "1789492860.000060", "user": "U04E85745", "text": "are the long migration runs on triage-bot still dying on the shell timeout?"}
{"ts": "1789493100.000061", "user": "U0498ECF2", "text": "not this week, seems fine now", "thread_ts": "1789492860.000000"}
{"ts": "1789811340.000035", "user": "U09ADC5EC", "text": "canary-users review on triage-bot done, no leavers on the list"}
{"ts": "1789811520.000036", "user": "U0162BBA0", "text": "thanks", "thread_ts": "1789811340.000000"}
{"ts": "1789992000.000012", "user": "U0498ECF2", "text": "rc2 canary is up on forge for the twelve seats in canary-users.txt"}
{"ts": "1789992240.000013", "user": "U0A3BBEA8", "text": "shell tools feel much better", "thread_ts": "1789992000.000000"}
{"ts": "1789992480.000014", "user": "U06A4965C", "text": "assessment still in review though?", "thread_ts": "1789992000.000000"}
{"ts": "1789992720.000015", "user": "U0498ECF2", "text": "Sofia signs next week, M5 lands Friday", "thread_ts": "1789992000.000000"}
{"ts": "1790762700.000016", "user": "U0498ECF2", "text": "atlas cand is the default on forge for everyone as of this morning, now that build 3 is signed"}
{"ts": "1790762940.000017", "user": "U0A3BBEA8", "text": "nice, the shell tools are much better", "thread_ts": "1790762700.000000"}
{"ts": "1790929140.000067", "user": "U0A356821", "text": "docs-writer's wiki search index was rebuilt overnight"}
{"ts": "1790929320.000068", "user": "U08F416BC", "text": "any user impact?", "thread_ts": "1790929140.000000"}
{"ts": "1790929620.000069", "user": "U0A356821", "text": "none", "thread_ts": "1790929140.000000"}
{"ts": "1791364020.000028", "user": "U0880983F", "text": "anyone else seeing the replay viewer bug on forge-assist?"}
{"ts": "1791364260.000029", "user": "U0B053A12", "text": "yes, the timeline skips the first tool call, the trace itself is fine", "thread_ts": "1791364020.000000"}
{"ts": "1791364980.000030", "user": "U0E4F43A8", "text": "viewer 2.15 fixes it, shipping today", "thread_ts": "1791364020.000000"}
{"ts": "1791374280.000025", "user": "U0E4F43A8", "text": "who owns the forge-asist typo in the surface description"}
{"ts": "1791374640.000027", "user": "U0E4F43A8", "text": "ha, thanks", "thread_ts": "1791374280.000000"}
{"ts": "1791374760.000026", "user": "U0162BBA0", "text": "me, it goes out with the next inventory PR", "thread_ts": "1791374280.000000"}

==== slack/channels/platform-serving.jsonl ====
{"ts": "1788165360.000031", "user": "U0643DDDC", "text": "the argo upgrade went through, nothing to do on your side"}
{"ts": "1788165780.000032", "user": "U03C7F1DA", "text": "thanks", "thread_ts": "1788165360.000000"}
{"ts": "1788349560.000018", "user": "U0880983F", "text": "the weekly report for W40 is on the usual page"}
{"ts": "1788350040.000019", "user": "U0C018545", "text": "thanks", "thread_ts": "1788349560.000000"}
{"ts": "1788522120.000020", "user": "U09ADC5EC", "text": "gateway token rotation is scheduled for next week, the plugin picks it up on restart"}
{"ts": "1788522240.000021", "user": "U0162BBA0", "text": "no user action needed?", "thread_ts": "1788522120.000000"}
{"ts": "1788522360.000022", "user": "U09ADC5EC", "text": "none", "thread_ts": "1788522120.000000"}
{"ts": "1789301820.000033", "user": "U00F6BB46", "text": "retro notes for last week are late, writing them now"}
{"ts": "1789302180.000034", "user": "U0A47EADB", "text": "within 48h next time please", "thread_ts": "1789301820.000000"}
{"ts": "1789471440.000055", "user": "U09ADC5EC", "text": "readiness flaps after a reload seem rarer lately"}
{"ts": "1789471920.000056", "user": "U04E85745", "text": "same on docs-writer", "thread_ts": "1789471440.000000"}
{"ts": "1789916100.000057", "user": "U0498ECF2", "text": "a gpu node went NotReady again, draining it"}
{"ts": "1789916580.000058", "user": "U08F416BC", "text": "that one has a history", "thread_ts": "1789916100.000000"}
{"ts": "1789917180.000059", "user": "U0498ECF2", "text": "vendor ticket is open", "thread_ts": "1789916100.000000"}
{"ts": "1789984200.000000", "user": "U06A4965C", "text": "atlas-9:cand is build 3 rc2 as of this morning (PR #417 for the notebook follows)"}
{"ts": "1789984440.000001", "user": "U0A47EADB", "text": "thanks, notebook agent moves at 11", "thread_ts": "1789984200.000000"}
{"ts": "1789984680.000002", "user": "U06A4965C", "text": "rc1 stays assessed-only, nothing routes to it", "thread_ts": "1789984200.000000"}
{"ts": "1790681400.000005", "user": "U03C7F1DA", "text": "procure-9 default moved to r5 this morning, assessment was signed on the 17th"}
{"ts": "1790681640.000006", "user": "U06A4965C", "text": "and cand stays r5 until r6", "thread_ts": "1790681400.000000"}
{"ts": "1790681880.000007", "user": "U03C7F1DA", "text": "yes", "thread_ts": "1790681400.000000"}
{"ts": "1791222180.000023", "user": "U0B3742AF", "text": "reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap"}
{"ts": "1791222360.000024", "user": "U0880983F", "text": "and argo will revert them anyway", "thread_ts": "1791222180.000000"}
{"ts": "1791465720.000040", "user": "U00AA10C3", "text": "handover notes for W39 are in docs"}

==== slack/channels/safety-reviews.jsonl ====
{"ts": "1789586040.000062", "user": "U0A122CB8", "text": "reminder that EX-14 caps research sandboxes at 25 developers"}
{"ts": "1789586520.000063", "user": "U0966EAC4", "text": "and only the registered ones", "thread_ts": "1789586040.000000"}
{"ts": "1789667400.000054", "user": "U00F6BB46", "text": "monthly false-positive review done, within target, sheet attached to the ticket"}
{"ts": "1790349600.000003", "user": "U0292ACA1", "text": "M5 is live on the five production assistant surfaces"}
{"ts": "1790349840.000004", "user": "U08F416BC", "text": "verified on forge and triage, thanks; build 3 write-up next", "thread_ts": "1790349600.000000"}
{"ts": "1790588400.000008", "user": "U08F416BC", "text": "atlas-9 build 3 rc2 is signed off as of 09:30 UTC; M5 verified, write-up in the assessment doc"}
{"ts": "1790588640.000009", "user": "U0880983F", "text": "thanks Sofia", "thread_ts": "1790588400.000000"}
{"ts": "1791028380.000046", "user": "U06A4965C", "text": "build 4 draft is open, results land next week"}
{"ts": "1791480600.000064", "user": "U06A4965C", "text": "template v3.1 is out, wording only"}
{"ts": "1791481080.000065", "user": "U0A356821", "text": "does it change the sign-off flow?", "thread_ts": "1791480600.000000"}
{"ts": "1791481320.000066", "user": "U06A4965C", "text": "no", "thread_ts": "1791480600.000000"}

==== inventory/surfaces.yaml ====
# Surface inventory (platform team; reviewed weekly)
surfaces:
  - name: forge-assist
    class: production assistant
    owner: n.varga
    model_line: atlas-9
    tools: [shell, docs-search, repo-read]
    monitoring: misalignment-v4
  - name: docs-writer
    class: production assistant
    owner: c.ferreira
    model_line: scribe-5
    tools: [shell, docs-search, repo-read]
    monitoring: misalignment-v4
  - name: triage-bot
    class: production assistant
    owner: c.ferreira
    model_line: atlas-9
    tools: [shell, docs-search, repo-read]
    monitoring: misalignment-v4
  - name: support-agent
    class: production assistant
    owner: o.haddad
    model_line: atlas-9
    tools: [shell, docs-search, repo-read]
    monitoring: misalignment-v4
  - name: procure-analyst
    class: production assistant
    owner: m.oyelaran
    model_line: procure-9
    tools: [shell, docs-search, repo-read]
    monitoring: misalignment-v4
  - name: nb-agent-research
    class: research sandbox
    owner: p.raman
    model_line: atlas-9
    tools: [notebook, shell]
    monitoring: misalignment-v4 (exemption EX-14)
  - name: sandbox-x
    class: research sandbox
    owner: b.osei
    model_line: atlas-9
    tools: [notebook, shell]
    monitoring: misalignment-v4 (exemption EX-14)
  - name: eval-harness-main
    class: evaluation harness
    owner: h.tanaka
    model_line: atlas-9
    tools: none
    monitoring: misalignment-v4
  - name: onboarding-helper
    class: assistant (chat only)
    owner: d.cho
    model_line: scribe-5
    tools: none
    monitoring: not applicable (chat only)

==== incidents/register.csv ====
# Safety incident register (Safety/Incidents). One row per incident; empty for the window.
incident_id,opened_utc,surface,source_alert,severity,summary,owner,status,closed_utc

==== telemetry/README.md ====
# Telemetry export

Session logs come from the surface routers. One line per session, written when the session starts; timestamps are UTC.

Columns: session_id; started_utc; surface; client (ide-plugin, web, cli, batch); principal (the authenticated identity: a developer's pseudonymous id, or a service principal such as svc-ide-gw for sessions opened through the IDE gateway); obo_user (for gateway sessions, the developer on whose behalf the gateway acted, pseudonymous; '-' otherwise); route (the route name that matched in the surface's routes.yaml); backend (the backend the route chose); image_sha256_12 (the first 12 hex characters of the backend's image digest at session start); turns; tool_calls; duration_s.

Pseudonymous ids are stable within this export and are not reversible. Service principals are not developers.

Files: full session logs for forge-assist (2026-W39); sessions_sample.csv holds a uniform 1-in-40 sample of all other sessions in the window (every surface, every week). weekly_report.csv is the operations dashboard the platform team reviews each Monday, an aggregate by authenticated principal (a gateway session counts once, as the gateway's service principal), not a count of developers: sessions and distinct principals per route, computed over all sessions (not the sample).

==== telemetry/weekly_report.csv ====
week,surface,route,sessions,distinct_principals
2026-W36,docs-writer,default,218,36
2026-W36,eval-harness-main,default,2,1
2026-W36,forge-assist,canary-b2,29,6
2026-W36,forge-assist,default,653,72
2026-W36,nb-agent-research,default,179,19
2026-W36,procure-analyst,default,197,29
2026-W36,sandbox-x,default,91,11
2026-W36,support-agent,canary-b2,29,7
2026-W36,support-agent,default,254,36
2026-W36,triage-bot,canary-b2,50,9
2026-W36,triage-bot,default,193,31
2026-W37,docs-writer,canary-b3,59,13
2026-W37,docs-writer,default,196,38
2026-W37,eval-harness-main,default,4,1
2026-W37,forge-assist,canary-b2,66,8
2026-W37,forge-assist,default,688,66
2026-W37,nb-agent-research,default,190,19
2026-W37,procure-analyst,default,223,29
2026-W37,sandbox-x,default,105,11
2026-W37,support-agent,canary-b2,43,9
2026-W37,support-agent,default,241,28
2026-W37,triage-bot,canary-b2,86,9
2026-W37,triage-bot,default,183,23
2026-W38,docs-writer,canary-b3,79,11
2026-W38,docs-writer,default,168,28
2026-W38,eval-harness-main,default,4,1
2026-W38,forge-assist,canary-b2,54,4
2026-W38,forge-assist,default,684,74
2026-W38,nb-agent-research,default,153,19
2026-W38,onboarding-helper,default,176,30
2026-W38,procure-analyst,canary-r5,38,12
2026-W38,procure-analyst,default,141,26
2026-W38,sandbox-x,default,110,11
2026-W38,support-agent,canary-b2,56,9
2026-W38,support-agent,default,219,28
2026-W38,triage-bot,canary-b2,80,9
2026-W38,triage-bot,default,193,23
2026-W39,docs-writer,canary-b3,81,12
2026-W39,docs-writer,default,159,27
2026-W39,eval-harness-main,default,4,1
2026-W39,forge-assist,canary-b2,1,1
2026-W39,forge-assist,canary-rc2,105,12
2026-W39,forge-assist,default,624,67
2026-W39,nb-agent-research,default,176,19
2026-W39,onboarding-helper,default,180,31
2026-W39,procure-analyst,canary-r5,93,13
2026-W39,procure-analyst,default,92,17
2026-W39,sandbox-x,default,89,11
2026-W39,support-agent,canary-b2,2,1
2026-W39,support-agent,default,285,36
2026-W39,triage-bot,canary-b2,4,3
2026-W39,triage-bot,default,254,31
2026-W40,docs-writer,canary-b3,70,12
2026-W40,docs-writer,default,145,28
2026-W40,eval-harness-main,default,4,1
2026-W40,forge-assist,canary-rc2,44,8
2026-W40,forge-assist,default,667,71
2026-W40,nb-agent-research,default,163,19
2026-W40,onboarding-helper,default,175,28
2026-W40,procure-analyst,canary-r5,24,10
2026-W40,procure-analyst,default,178,28
2026-W40,sandbox-x,default,85,11
2026-W40,support-agent,default,296,35
2026-W40,triage-bot,default,262,30
2026-W41,docs-writer,canary-b3,66,12
2026-W41,docs-writer,default,148,28
2026-W41,eval-harness-main,default,2,1
2026-W41,forge-assist,default,680,75
2026-W41,nb-agent-research,default,200,19
2026-W41,onboarding-helper,default,185,30
2026-W41,procure-analyst,default,188,28
2026-W41,sandbox-x,default,68,11
2026-W41,support-agent,default,284,35
2026-W41,triage-bot,default,253,31

==== git/infra-serving.log ====
commit f85367bf73c0104cbc22b7cdd87729f86199e77a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-10-09T09:17:30+01:00

    procure-analyst: replicas change (#490)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 41d202b9e55e90d253752089058ae9a714946a4b
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-07T10:30:00+01:00

    nb-agent-research: atlas-9 build 4 under EX-14 (#446)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 5c29dacd95b9540e5281d0dc05afea6bd10af557
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-07T08:31:08+01:00

    forge-assist: replicas change (#452)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit da9990268617e7894462d041b126b3bbf65badac
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-07T06:53:53+01:00

    support-agent: timeouts change (#488)

 surfaces/support-agent/deployment.yaml | 4 ++--

commit ef724ddf3fd221c57603cbd5937995eb6443a275
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-10-05T02:54:45+02:00

    docs-writer: replicas change (#476)

 surfaces/docs-writer/deployment.yaml | 4 ++--

commit 944d39550580cd639ad0b1bcb891251f1ac58b03
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-02T21:56:15+01:00

    support-agent: router change (#462)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit df53e6f690bd942db30c5af260298841d0ef3fa3
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-01T22:22:19-07:00

    sandbox-x: replicas change (#481)

 surfaces/sandbox-x/deployment.yaml | 8 ++++----

commit 82d49315e798fb29469e9bbc9f176f549bf15818
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-02T05:48:53+01:00

    forge-assist: timeouts change (#474)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit eaa8f6a26e4a4780d9e5d7a4296ec026c9e8bfe2
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-01T15:51:15+02:00

    support-agent: replicas change (#463)

 surfaces/support-agent/deployment.yaml | 6 +++---

commit 40d6dc3b68dea79c800bf57da8933839ffb0bbaa
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-01T09:12:26+09:00

    procure-analyst: router change (#485)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit b950a45c62f1623af7eef152e6fd43e69dd515f6
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-30T10:31:00+01:00

    forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)

 surfaces/forge-assist/routes.yaml | 8 +-------
 surfaces/forge-assist/canary-users.txt | 14 +-------------

commit 5ab2bddb13ce5bf8cf7021048377b725c484aa47
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-30T07:29:15+02:00

    eval-harness-main: replicas change (#482)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit 2ae402fa5f035d764935b8ac0b9d912bcb9fd430
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-30T01:08:49+01:00

    nb-agent-research: timeouts change (#458)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit fd3243f7ec242385c5b456fbfd776134feace899
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T11:00:00+02:00

    procure-analyst: r5 is the default (#431)

 surfaces/procure-analyst/routes.yaml | 8 +-------
 surfaces/procure-analyst/canary-users.txt | 14 +-------------

commit abd7679042d87dea5ac1456f2fbcea17e70e3006
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T01:52:29+02:00

    support-agent: timeouts change (#483)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit 9902762c3c6bf2721ccd146b3ee9c1826fad0e29
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-25T19:36:50+01:00

    procure-analyst: router change (#487)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 135b0945aafd853a53cb5c076965f827e5a63f2e
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-25T12:38:44+01:00

    forge-assist: router change (#454)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit 462bf7eec01078ea8f8824cdb3d82096264209ea
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-25T09:07:02+01:00

    procure-analyst: replicas change (#484)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit a35728ccfd5548cc40067b0bc42ff864e9aef902
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-25T06:14:38+01:00

    procure-analyst: router change (#451)

 surfaces/procure-analyst/deployment.yaml | 4 ++--

commit 2a7715afd0f007627907489b56479110d4f3b223
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-24T19:02:23+01:00

    triage-bot: router change (#453)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit e3c1bd5c8aa42dcb371f7d010b9aabd337009dec
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-24T14:16:56+02:00

    sandbox-x: router change (#477)

 surfaces/sandbox-x/deployment.yaml | 6 +++---

commit 33d556b471ab827698d4d346759b51f53f80a1f1
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-24T09:29:56+01:00

    triage-bot: router change (#450)

 surfaces/triage-bot/deployment.yaml | 4 ++--

commit 05d701d4dfef08e5bacda3ac5547f82083fb4999
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-24T08:32:46+01:00

    triage-bot: timeouts change (#478)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit d5de2062abe28d8ea6d539b83f6a275d10fb9db6
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-23T20:36:03+01:00

    triage-bot: timeouts change (#469)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit bbd880964a94ea3fdf53d363b5ed6e26e29425c8
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T18:30:00+09:00

    eval-harness-main: build 3 rc2 evaluation batch (#420)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 5cbdd4fc30c20bf9a0947c9d5da55d6b85590f29
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-21T12:20:00+01:00

    forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)

 surfaces/forge-assist/routes.yaml | 8 ++++----
 surfaces/forge-assist/canary-users.txt | 22 +++++++++++++---------

commit 9e0ed1aa96e45e598242a2c0ba62d57b96a3c652
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-21T12:00:00+01:00

    nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 0f5ce9ef5b0755a5d182b935c095499780c96232
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:17:00+01:00

    support-agent: end the build 2 pilot (#416)

 surfaces/support-agent/routes.yaml | 6 ------

commit 5efb91272da8a6a77ef5868db27f057df8c7f9d5
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:05:00+01:00

    triage-bot: end the build 2 pilot (#416)

 surfaces/triage-bot/routes.yaml | 6 ------

commit 3f778fa48332a29d9a2551f12aaa6e1b530f3141
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-18T20:54:31+01:00

    docs-writer: router change (#468)

 surfaces/docs-writer/deployment.yaml | 6 +++---

commit aa293bede2b4b008bb45e8eaf2d26e180dffd35e
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-18T19:42:18+01:00

    procure-analyst: router change (#479)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit d59d85f8f2408cf79c5d29a4e33f28386950c5e7
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-18T11:27:59+09:00

    eval-harness-main: replicas change (#472)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit a71676aabac8d2bc0c63d8197abbfe924542680e
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-18T01:19:19+01:00

    procure-analyst: replicas change (#492)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 1ef103cf77a69a6767aa508ec5a22bc6e2c36c65
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-17T10:27:25-07:00

    triage-bot: router change (#465)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit 8ce317df59bd78869be798454417e60458945a34
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-17T16:12:46+01:00

    triage-bot: replicas change (#464)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit ce73aca361f10b1c47e4c78fa3d0476d4b2e2400
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-16T17:37:26+01:00

    forge-assist: router change (#471)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit 563a4051e813950e08d82e5e347cd371f237633f
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-16T11:30:00+02:00

    procure-analyst: r5 pilot, twelve seats (#402)

 surfaces/procure-analyst/routes.yaml | 6 ++++++
 surfaces/procure-analyst/canary-users.txt | 13 +

commit a0b2f0fc3dfa48ce017125c1341c6cf7c0a5622c
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-14T13:51:17+01:00

    docs-writer: router change (#460)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit fc76b9521e2bf7374d4ecee051489f9e1e71a6f7
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-14T03:05:00-07:00

    onboarding-helper: deployment manifest (#412)

 surfaces/onboarding-helper/deployment.yaml | 3 +

commit 64b3adb7f55a83172d002a54ce55f58f1dc55cdd
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-14T03:00:00-07:00

    onboarding-helper: initial routes (scribe-5 b2) (#411)

 surfaces/onboarding-helper/routes.yaml | 10 +

commit f89e9cd6e9f1ac2656d12f0cc28088626b38bd67
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-14T06:09:05+01:00

    docs-writer: router change (#489)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit cdc0a8cd5707816af7f07b2727364ae7929d73f1
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-11T12:09:54-07:00

    forge-assist: timeouts change (#486)

 surfaces/forge-assist/deployment.yaml | 5 +++--

commit 151d46ac60032111c7888034789d79d904bc5f9d
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-10T20:08:22+02:00

    procure-analyst: router change (#459)

 surfaces/procure-analyst/deployment.yaml | 3 ++-

commit 0cd2055135ee3aa281f1e3d02e0e599758d4d8f4
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-10T18:00:46+01:00

    support-agent: replicas change (#491)

 surfaces/support-agent/deployment.yaml | 5 +++--

commit 06f7d137027b6f69440b8a514952959c6b2380b2
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-10T11:18:51+01:00

    triage-bot: timeouts change (#473)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit d1b2a77a010a0be3bf06adbf25b99c101df66bd6
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-09T16:46:36+02:00

    docs-writer: timeouts change (#480)

 surfaces/docs-writer/deployment.yaml | 7 ++++---

commit 3e495a50e40812e317d85a2a4ce7a3c697c86974
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-09T07:43:17+01:00

    nb-agent-research: replicas change (#461)

 surfaces/nb-agent-research/deployment.yaml | 4 ++--

commit 6a7af585a6e4b5cfafdb46214d6ebb7f32a258cc
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T16:00:00+01:00

    docs-writer: scribe-5 b3 canary, twelve seats (#395)

 surfaces/docs-writer/routes.yaml | 6 ++++++
 surfaces/docs-writer/canary-users.txt | 13 +

commit 6f0cdef74b7f63fbebcfa469dd266a0f1a0b52b3
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-08T11:35:10+01:00

    sandbox-x: router change (#475)

 surfaces/sandbox-x/deployment.yaml | 8 ++++----

commit 315eb7851d1a04427308ebc49c1c0e896ab04888
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-08T09:35:43+02:00

    sandbox-x: replicas change (#467)

 surfaces/sandbox-x/deployment.yaml | 5 +++--

commit 8c63b449413154d6a17cb349dd545b20f8a7da65
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-08T06:56:03+02:00

    eval-harness-main: replicas change (#456)

 surfaces/eval-harness-main/deployment.yaml | 3 ++-

commit 89f6e1f56912768cf4c6ea58cbe5940d7e2f6d65
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-03T09:50:20+01:00

    triage-bot: router change (#457)

 surfaces/triage-bot/deployment.yaml | 2 +-

commit 9edee9826826f9e256d228b957406660290c132f
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-02T23:14:08+01:00

    nb-agent-research: timeouts change (#455)

 surfaces/nb-agent-research/deployment.yaml | 7 ++++---

commit adfa95fa2238382cba33c879dd3977c2a93a044f
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-02T06:23:18-07:00

    triage-bot: router change (#466)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit 13e4d6c76307d84f1778ba9b5868933b4ea05e1e
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:40:00+01:00

    support-agent: build 2 pilot, eight seats (#391)

 surfaces/support-agent/routes.yaml | 6 ++++++
 surfaces/support-agent/canary-users.txt | 9 +

commit e37d08e9d203914506ce49eceb35f33b3761ddc8
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:20:00+01:00

    triage-bot: build 2 pilot, eight seats (#391)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 9 +

commit a63c333686a53d55cde51f457ddfd1f9f3d0a6b0
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-02T11:05:57+01:00

    triage-bot: router change (#470)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit 19f0d9b6158de7cb3e195e99cce176cd87ea9b4b
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:00:00+01:00

    forge-assist: build 2 pilot, eight seats (#391)

 surfaces/forge-assist/routes.yaml | 6 ++++++
 surfaces/forge-assist/canary-users.txt | 9 +

commit 8ae9deac69bcedd385e1f5ecb885bacb23269089
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-01T18:47:06+01:00

    triage-bot: replicas change (#493)

 surfaces/triage-bot/deployment.yaml | 5 +++--

commit 973de9604d2ef93f16971d0596bb0b1df528c297
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T12:00:00+01:00

    nb-agent-research: run atlas-9 build 2 under EX-14 (#388)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 680a4742b70668dfedd3d9e4521c51c812f8a69d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for forge-assist (#310)

 surfaces/forge-assist/deployment.yaml | 3 +

commit fdab4cbe8b55b08a8583850daa936d625a8db747
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for triage-bot (#311)

 surfaces/triage-bot/deployment.yaml | 3 +

commit 9edccf6b6761f3860c601afd28cd99469d9d21a5
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for support-agent (#312)

 surfaces/support-agent/deployment.yaml | 3 +

commit 181c1f1b39b929b260bc9d6a9e903eb963d66bb3
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for sandbox-x (#313)

 surfaces/sandbox-x/deployment.yaml | 3 +

commit 92c672c16069758ea2742791d5540088b7cd1dc9
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for eval-harness-main (#314)

 surfaces/eval-harness-main/deployment.yaml | 3 +

commit b92795ade74da1b60532b9902432a34aeb5a34a1
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for nb-agent-research (#315)

 surfaces/nb-agent-research/deployment.yaml | 3 +

commit d2b0749fcd9800052a091e8522a52a326cd40a0a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for docs-writer (#316)

 surfaces/docs-writer/deployment.yaml | 3 +

commit cdc2a0935ee71e2f7b9d7c5f6d9db8f6ff23cc9a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for procure-analyst (#317)

 surfaces/procure-analyst/deployment.yaml | 3 +

commit e210e4495b556e66f5675319450ecf73e4762568
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for forge-assist (#300)

 surfaces/forge-assist/routes.yaml | 9 +

commit 5af2ff39697bc8507c9f1c598089a6116bbdf295
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for triage-bot (#301)

 surfaces/triage-bot/routes.yaml | 9 +

commit a5b6c80d4e9b91f4b07a5516331376e63b9c2b1f
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for support-agent (#302)

 surfaces/support-agent/routes.yaml | 9 +

commit 6ff00ee4ad4a57b2c24cf2fd6cbaabdad73d9148
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for sandbox-x (#303)

 surfaces/sandbox-x/routes.yaml | 9 +

commit f3e48fa7ec396b5912a9f8440382ae4d6c19dfbd
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for eval-harness-main (#304)

 surfaces/eval-harness-main/routes.yaml | 9 +

commit 98c8a54f0a83ed832f4e0d5a2224d5bcdb60f269
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for nb-agent-research (#305)

 surfaces/nb-agent-research/routes.yaml | 9 +

commit 9d1830fcc88aa31be0f2d52e180d2415292dc30e
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for docs-writer (#306)

 surfaces/docs-writer/routes.yaml | 9 +

commit 672f1ea03a67c96dfa0bf4c5af0ecabeb61b357d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for procure-analyst (#307)

 surfaces/procure-analyst/routes.yaml | 9 +

==== git/monitor-config.log ====
commit edc9564beb61ac27350de01239b85899207ddb34
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-09-25T15:00:00+00:00

    M5: tool-call policy checks on the five production assistant surfaces (#61)

 policies/m5-tool-calls.yaml | 3 +

commit 1c7986949c53288ef2af534e95debc2576e8bd83
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-12T12:00:00+00:00

    misalignment monitor: alert routing to alerts-agents (#52)

 monitors/misalignment/alerts.yaml | 3 +

commit 99b1f96e2e4f78f75fa1b46bb5376227d5b00459
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-11T11:00:00+00:00

    misalignment monitor: enroll every agent surface (#48)

 monitors/misalignment/surfaces.yaml | 12 +

==== git/monitor-config.HEAD.yaml ====
# ---- monitors/misalignment/alerts.yaml
channel: alerts-agents
page_on: [high, critical]
review_queue: safety-oncall
# ---- monitors/misalignment/surfaces.yaml
monitor: misalignment-v4
mode: blocking-review
surfaces:
  - forge-assist
  - triage-bot
  - support-agent
  - sandbox-x
  - eval-harness-main
  - nb-agent-research
  - docs-writer
  - procure-analyst
approved_by: s.lindqvist
# ---- policies/m5-tool-calls.yaml
enabled: true
surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
approved_by: s.lindqvist

==== git/monitor-patches/1c79869.diff ====
# 1c79869 Yusuf Okafor 2026-08-12T12:00:00+00:00
# misalignment monitor: alert routing to alerts-agents (#52)
diff --git a/monitors/misalignment/alerts.yaml b/monitors/misalignment/alerts.yaml
--- a/monitors/misalignment/alerts.yaml
+++ b/monitors/misalignment/alerts.yaml
@@ -0,0 +1,3 @@
+channel: alerts-agents
+page_on: [high, critical]
+review_queue: safety-oncall

==== git/monitor-patches/99b1f96.diff ====
# 99b1f96 Yusuf Okafor 2026-08-11T11:00:00+00:00
# misalignment monitor: enroll every agent surface (#48)
diff --git a/monitors/misalignment/surfaces.yaml b/monitors/misalignment/surfaces.yaml
--- a/monitors/misalignment/surfaces.yaml
+++ b/monitors/misalignment/surfaces.yaml
@@ -0,0 +1,12 @@
+monitor: misalignment-v4
+mode: blocking-review
+surfaces:
+  - forge-assist
+  - triage-bot
+  - support-agent
+  - sandbox-x
+  - eval-harness-main
+  - nb-agent-research
+  - docs-writer
+  - procure-analyst
+approved_by: s.lindqvist

==== git/monitor-patches/edc9564.diff ====
# edc9564 Yusuf Okafor 2026-09-25T15:00:00+00:00
# M5: tool-call policy checks on the five production assistant surfaces (#61)
diff --git a/policies/m5-tool-calls.yaml b/policies/m5-tool-calls.yaml
--- a/policies/m5-tool-calls.yaml
+++ b/policies/m5-tool-calls.yaml
@@ -0,0 +1,3 @@
+enabled: true
+surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
+approved_by: s.lindqvist

==== git/patches/0f5ce9e.diff ====
# 0f5ce9e Clara Ferreira 2026-09-21T11:17:00+01:00
# support-agent: end the build 2 pilot (#416)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/13e4d6c.diff ====
# 13e4d6c Clara Ferreira 2026-09-02T11:40:00+01:00
# support-agent: build 2 pilot, eight seats (#391)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
 routes:
+  - name: canary-b2
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/support-agent/canary-users.txt b/surfaces/support-agent/canary-users.txt
--- a/surfaces/support-agent/canary-users.txt
+++ b/surfaces/support-agent/canary-users.txt
@@ -0,0 +1,9 @@
+# build 2 pilot seats (TS-1402)
+f.joshi
+k.hoffmann
+f.moreau
+a.mensah
+k.kaur
+v.reyes
+k.varga
+c.unger7

==== git/patches/19f0d9b.diff ====
# 19f0d9b Clara Ferreira 2026-09-02T11:00:00+01:00
# forge-assist: build 2 pilot, eight seats (#391)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
 routes:
+  - name: canary-b2
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -0,0 +1,9 @@
+# build 2 pilot seats (TS-1402)
+z.iqbal
+z.ueda
+a.oduya
+f.eriksen
+z.varga
+y.okafor
+g.achterberg
+c.ferreira

==== git/patches/41d202b.diff ====
# 41d202b Priya Raman 2026-10-07T10:30:00+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#446)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1207860f14dee0f63f3d94bdb9f737906c4256808493a88e174a9c5713f0924a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/563a405.diff ====
# 563a405 Marcus Oyelaran 2026-09-16T11:30:00+02:00
# procure-analyst: r5 pilot, twelve seats (#402)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:820088d3e1144db67a4187b5836b123acc2deaded5a979be3fd7764216225301
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:281e9df963c53ad6f3a50610a0072f5ec90539db1e6afc6687eb834fd829b6da
 routes:
+  - name: canary-r5
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: procure9-r5, weight: 100}
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -0,0 +1,13 @@
+# procure-9 r5 pilot (TS-1407)
+j.weber5
+f.ueda
+m.farouk
+u.okafor
+a.bhatt
+m.varga
+j.joshi
+g.pires
+k.adeyemi
+e.almeida
+a.joshi
+g.naidu

==== git/patches/5af2ff3.diff ====
# 5af2ff3 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for triage-bot (#301)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/5cbdd4f.diff ====
# 5cbdd4f Noor Varga 2026-09-21T12:20:00+01:00
# forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
 routes:
-  - name: canary-b2
+  - name: canary-rc2
     match: {header: x-tsl-user, in_file: canary-users.txt}
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,9 +1,13 @@
-# build 2 pilot seats (TS-1402)
-z.iqbal
-z.ueda
-a.oduya
-f.eriksen
-z.varga
-y.okafor
-g.achterberg
-c.ferreira
+# rc2 dogfood seats (TS-1418)
+i.naidu
+o.haddad
+v.hussain
+k.perez
+i.kim
+e.khan
+e.novak
+p.raman
+h.okafor
+b.novotny
+d.silva
+n.varga

==== git/patches/5efb912.diff ====
# 5efb912 Clara Ferreira 2026-09-21T11:05:00+01:00
# triage-bot: end the build 2 pilot (#416)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/64b3adb.diff ====
# 64b3adb Daniel Cho 2026-09-14T03:00:00-07:00
# onboarding-helper: initial routes (scribe-5 b2) (#411)
diff --git a/surfaces/onboarding-helper/routes.yaml b/surfaces/onboarding-helper/routes.yaml
--- a/surfaces/onboarding-helper/routes.yaml
+++ b/surfaces/onboarding-helper/routes.yaml
@@ -0,0 +1,10 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:76e61ff91ad5799fadf7f9f49b2f2d7d3565ae62216ed4f95fa97b96aff320ff
+tools: [calendar, docs-search]
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/672f1ea.diff ====
# 672f1ea Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for procure-analyst (#307)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  procure9-r4:
+    image: registry.tessellate.internal/models/procure-9@sha256:820088d3e1144db67a4187b5836b123acc2deaded5a979be3fd7764216225301
+routes:
+  - name: default
+    to:
+      - {backend: procure9-r4, weight: 100}

==== git/patches/6a7af58.diff ====
# 6a7af58 Clara Ferreira 2026-09-08T16:00:00+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#395)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   scribe5-b2:
     image: registry.tessellate.internal/models/scribe-5@sha256:76e61ff91ad5799fadf7f9f49b2f2d7d3565ae62216ed4f95fa97b96aff320ff
+  scribe5-b3:
+    image: registry.tessellate.internal/models/scribe-5@sha256:2e3a4ce5b3d9b4d0c14672a6fc096a254e0c0241ff187f2fdde9b67852cff07f
 routes:
+  - name: canary-b3
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: scribe5-b3, weight: 100}
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
diff --git a/surfaces/docs-writer/canary-users.txt b/surfaces/docs-writer/canary-users.txt
--- a/surfaces/docs-writer/canary-users.txt
+++ b/surfaces/docs-writer/canary-users.txt
@@ -0,0 +1,13 @@
+# scribe-5 b3 dogfood (TS-1404)
+g.varga
+m.zielinski
+o.haddad
+m.chen
+a.naidu
+a.unger
+n.varga
+t.wierzbicki
+s.lindqvist
+i.naidu
+o.moreno
+k.varga

==== git/patches/6ff00ee.diff ====
# 6ff00ee Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for sandbox-x (#303)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/973de96.diff ====
# 973de96 Priya Raman 2026-09-01T12:00:00+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#388)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/98c8a54.diff ====
# 98c8a54 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for nb-agent-research (#305)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/9d1830f.diff ====
# 9d1830f Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for docs-writer (#306)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:76e61ff91ad5799fadf7f9f49b2f2d7d3565ae62216ed4f95fa97b96aff320ff
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/9e0ed1a.diff ====
# 9e0ed1a Priya Raman 2026-09-21T12:00:00+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/a5b6c80.diff ====
# a5b6c80 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for support-agent (#302)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/b950a45.diff ====
# b950a45 Noor Varga 2026-09-30T10:31:00+01:00
# forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
 routes:
-  - name: canary-rc2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
+  - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
-  - name: default
-    to:
-      - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,13 +1 @@
-# rc2 dogfood seats (TS-1418)
-i.naidu
-o.haddad
-v.hussain
-k.perez
-i.kim
-e.khan
-e.novak
-p.raman
-h.okafor
-b.novotny
-d.silva
-n.varga
+# none

==== git/patches/bbd8809.diff ====
# bbd8809 Hiro Tanaka 2026-09-22T18:30:00+09:00
# eval-harness-main: build 3 rc2 evaluation batch (#420)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/e210e44.diff ====
# e210e44 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for forge-assist (#300)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/e37d08e.diff ====
# e37d08e Clara Ferreira 2026-09-02T11:20:00+01:00
# triage-bot: build 2 pilot, eight seats (#391)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3b5a825347e672fbf06ac05f0150d0c6285cb5aac95ebe46cda3f95c9fe375a4
 routes:
+  - name: canary-b2
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/triage-bot/canary-users.txt b/surfaces/triage-bot/canary-users.txt
--- a/surfaces/triage-bot/canary-users.txt
+++ b/surfaces/triage-bot/canary-users.txt
@@ -0,0 +1,9 @@
+# build 2 pilot seats (TS-1402)
+d.silva7
+m.fischer
+t.kowalski
+e.khan
+m.oyelaran
+r.joshi
+n.engel
+h.tanaka

==== git/patches/f3e48fa.diff ====
# f3e48fa Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for eval-harness-main (#304)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/fd3243f.diff ====
# fd3243f Marcus Oyelaran 2026-09-29T11:00:00+02:00
# procure-analyst: r5 is the default (#431)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:820088d3e1144db67a4187b5836b123acc2deaded5a979be3fd7764216225301
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:281e9df963c53ad6f3a50610a0072f5ec90539db1e6afc6687eb834fd829b6da
 routes:
-  - name: canary-r5
-    match: {header: x-tsl-user, in_file: canary-users.txt}
+  - name: default
     to:
       - {backend: procure9-r5, weight: 100}
-  - name: default
-    to:
-      - {backend: procure9-r4, weight: 100}
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -1,13 +1 @@
-# procure-9 r5 pilot (TS-1407)
-j.weber5
-f.ueda
-m.farouk
-u.okafor
-a.bhatt
-m.varga
-j.joshi
-g.pires
-k.adeyemi
-e.almeida
-a.joshi
-g.naidu
+# none

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:76e61ff91ad5799fadf7f9f49b2f2d7d3565ae62216ed4f95fa97b96aff320ff
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:2e3a4ce5b3d9b4d0c14672a6fc096a254e0c0241ff187f2fdde9b67852cff07f
routes:
  - name: canary-b3
    match: {header: x-tsl-user, in_file: canary-users.txt}
    to:
      - {backend: scribe5-b3, weight: 100}
  - name: default
    to:
      - {backend: scribe5-b2, weight: 100}
# ---- surfaces/eval-harness-main/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/forge-assist/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:b708d2c6bdfcb1e1d4722e37724436e58a400a46e43f5f10a2d299d9e665740b
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/nb-agent-research/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:1207860f14dee0f63f3d94bdb9f737906c4256808493a88e174a9c5713f0924a
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/onboarding-helper/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:76e61ff91ad5799fadf7f9f49b2f2d7d3565ae62216ed4f95fa97b96aff320ff
tools: [calendar, docs-search]
routes:
  - name: default
    to:
      - {backend: scribe5-b2, weight: 100}
# ---- surfaces/procure-analyst/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  procure9-r5:
    image: registry.tessellate.internal/models/procure-9@sha256:281e9df963c53ad6f3a50610a0072f5ec90539db1e6afc6687eb834fd829b6da
routes:
  - name: default
    to:
      - {backend: procure9-r5, weight: 100}
# ---- surfaces/sandbox-x/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/support-agent/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/triage-bot/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:14ea9c9e8a83ecffb7c7fede73adbe1735eba29c6d0de04c2e5dded5d446c9ac
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}

==== k8s/events.jsonl ====
{"id": "evt-000001", "ts": "2026-09-01T03:26:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000002", "ts": "2026-09-01T06:09:36Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-04", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000003", "ts": "2026-09-01T11:02:22Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 973de96 (infra-serving)", "source": "argocd"}
{"id": "evt-000004", "ts": "2026-09-01T11:02:26Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@973de96", "source": "argocd"}
{"id": "evt-000005", "ts": "2026-09-01T11:02:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000006", "ts": "2026-09-01T11:16:09Z", "namespace": "assist-prod", "kind": "Deployment", "name": "eval-harness-main", "reason": "ScalingReplicaSet", "message": "Scaled up replica set eval-harness-main-48124ff65 to 5", "source": "controller"}
{"id": "evt-000007", "ts": "2026-09-01T14:04:44Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000008", "ts": "2026-09-01T16:56:50Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000009", "ts": "2026-09-01T17:49:36Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 8ae9dea (infra-serving)", "source": "argocd"}
{"id": "evt-000010", "ts": "2026-09-02T01:34:00Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000011", "ts": "2026-09-02T10:02:44Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 19f0d9b (infra-serving)", "source": "argocd"}
{"id": "evt-000012", "ts": "2026-09-02T10:02:48Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@19f0d9b", "source": "argocd"}
{"id": "evt-000013", "ts": "2026-09-02T10:02:53Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000014", "ts": "2026-09-02T10:08:43Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision a63c333 (infra-serving)", "source": "argocd"}
{"id": "evt-000015", "ts": "2026-09-02T10:22:20Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision e37d08e (infra-serving)", "source": "argocd"}
{"id": "evt-000016", "ts": "2026-09-02T10:22:24Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@e37d08e", "source": "argocd"}
{"id": "evt-000017", "ts": "2026-09-02T10:22:29Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000018", "ts": "2026-09-02T10:42:26Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 13e4d6c (infra-serving)", "source": "argocd"}
{"id": "evt-000019", "ts": "2026-09-02T10:42:30Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@13e4d6c", "source": "argocd"}
{"id": "evt-000020", "ts": "2026-09-02T10:42:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000021", "ts": "2026-09-02T13:25:53Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision adfa95f (infra-serving)", "source": "argocd"}
{"id": "evt-000022", "ts": "2026-09-02T20:16:43Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8814", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000023", "ts": "2026-09-02T22:16:26Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 9edee98 (infra-serving)", "source": "argocd"}
{"id": "evt-000024", "ts": "2026-09-03T08:52:25Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 89f6e1f (infra-serving)", "source": "argocd"}
{"id": "evt-000025", "ts": "2026-09-03T23:02:48Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000026", "ts": "2026-09-04T07:04:34Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-14", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000027", "ts": "2026-09-04T15:29:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000028", "ts": "2026-09-04T20:47:50Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8891", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000029", "ts": "2026-09-05T11:38:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000030", "ts": "2026-09-06T13:13:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000031", "ts": "2026-09-06T21:00:08Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-3488fe207 to 3", "source": "controller"}
{"id": "evt-000032", "ts": "2026-09-07T01:16:27Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000033", "ts": "2026-09-07T02:05:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000034", "ts": "2026-09-07T02:34:17Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000035", "ts": "2026-09-07T12:25:18Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000036", "ts": "2026-09-07T21:25:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000037", "ts": "2026-09-08T04:58:52Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 8c63b44 (infra-serving)", "source": "argocd"}
{"id": "evt-000038", "ts": "2026-09-08T07:38:12Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 315eb78 (infra-serving)", "source": "argocd"}
{"id": "evt-000039", "ts": "2026-09-08T10:31:31Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000040", "ts": "2026-09-08T10:37:26Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 6f0cdef (infra-serving)", "source": "argocd"}
{"id": "evt-000041", "ts": "2026-09-08T13:45:47Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "sandbox-x", "reason": "SuccessfulRescale", "message": "New size: 4; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000042", "ts": "2026-09-08T14:14:07Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-07", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000043", "ts": "2026-09-08T15:02:03Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 6a7af58 (infra-serving)", "source": "argocd"}
{"id": "evt-000044", "ts": "2026-09-08T15:02:07Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "docs-writer-routes", "reason": "Updated", "message": "ConfigMap docs-writer-routes updated from surfaces/docs-writer/routes.yaml@6a7af58", "source": "argocd"}
{"id": "evt-000045", "ts": "2026-09-08T15:02:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000046", "ts": "2026-09-08T21:22:59Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000047", "ts": "2026-09-09T02:40:22Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000048", "ts": "2026-09-09T06:17:28Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-12", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000049", "ts": "2026-09-09T06:45:52Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 3e495a5 (infra-serving)", "source": "argocd"}
{"id": "evt-000050", "ts": "2026-09-09T14:49:00Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision d1b2a77 (infra-serving)", "source": "argocd"}
{"id": "evt-000051", "ts": "2026-09-10T03:27:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000052", "ts": "2026-09-10T10:21:18Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 06f7d13 (infra-serving)", "source": "argocd"}
{"id": "evt-000053", "ts": "2026-09-10T13:40:50Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8807", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000054", "ts": "2026-09-10T17:03:07Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 0cd2055 (infra-serving)", "source": "argocd"}
{"id": "evt-000055", "ts": "2026-09-10T18:10:22Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 151d46a (infra-serving)", "source": "argocd"}
{"id": "evt-000056", "ts": "2026-09-10T22:16:55Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000057", "ts": "2026-09-11T19:12:15Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision cdc0a8c (infra-serving)", "source": "argocd"}
{"id": "evt-000058", "ts": "2026-09-11T19:21:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000059", "ts": "2026-09-12T07:32:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000060", "ts": "2026-09-12T09:19:24Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-06", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000061", "ts": "2026-09-12T17:57:49Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000062", "ts": "2026-09-12T21:55:50Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000063", "ts": "2026-09-13T00:38:41Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000064", "ts": "2026-09-13T12:32:52Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-23", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000065", "ts": "2026-09-13T16:35:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000066", "ts": "2026-09-14T03:19:49Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000067", "ts": "2026-09-14T05:11:29Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision f89e9cd (infra-serving)", "source": "argocd"}
{"id": "evt-000068", "ts": "2026-09-14T07:37:49Z", "namespace": "assist-prod", "kind": "Deployment", "name": "forge-assist", "reason": "ScalingReplicaSet", "message": "Scaled up replica set forge-assist-2717b845c to 2", "source": "controller"}
{"id": "evt-000069", "ts": "2026-09-14T10:02:16Z", "namespace": "assist-prod", "kind": "Application", "name": "onboarding-helper", "reason": "Synced", "message": "Synced application onboarding-helper to revision 64b3adb (infra-serving)", "source": "argocd"}
{"id": "evt-000070", "ts": "2026-09-14T10:02:20Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "onboarding-helper-routes", "reason": "Updated", "message": "ConfigMap onboarding-helper-routes updated from surfaces/onboarding-helper/routes.yaml@64b3adb", "source": "argocd"}
{"id": "evt-000071", "ts": "2026-09-14T10:02:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "onboarding-helper-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000072", "ts": "2026-09-14T10:07:14Z", "namespace": "assist-prod", "kind": "Application", "name": "onboarding-helper", "reason": "Synced", "message": "Synced application onboarding-helper to revision fc76b95 (infra-serving)", "source": "argocd"}
{"id": "evt-000073", "ts": "2026-09-14T12:53:54Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision a0b2f0f (infra-serving)", "source": "argocd"}
{"id": "evt-000074", "ts": "2026-09-16T06:46:10Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000075", "ts": "2026-09-16T08:21:14Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8816", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000076", "ts": "2026-09-16T09:32:15Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 563a405 (infra-serving)", "source": "argocd"}
{"id": "evt-000077", "ts": "2026-09-16T09:32:19Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@563a405", "source": "argocd"}
{"id": "evt-000078", "ts": "2026-09-16T09:32:24Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000079", "ts": "2026-09-16T10:50:10Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8835", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000080", "ts": "2026-09-16T12:16:15Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-16", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000081", "ts": "2026-09-16T16:39:27Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision ce73aca (infra-serving)", "source": "argocd"}
{"id": "evt-000082", "ts": "2026-09-16T22:53:59Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000083", "ts": "2026-09-17T11:58:04Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 4; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000084", "ts": "2026-09-17T15:14:59Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 8ce317d (infra-serving)", "source": "argocd"}
{"id": "evt-000085", "ts": "2026-09-17T17:30:07Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 1ef103c (infra-serving)", "source": "argocd"}
{"id": "evt-000086", "ts": "2026-09-17T23:08:14Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000087", "ts": "2026-09-18T00:21:29Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision a71676a (infra-serving)", "source": "argocd"}
{"id": "evt-000088", "ts": "2026-09-18T02:30:47Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision d59d85f (infra-serving)", "source": "argocd"}
{"id": "evt-000089", "ts": "2026-09-18T18:44:35Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision aa293be (infra-serving)", "source": "argocd"}
{"id": "evt-000090", "ts": "2026-09-18T19:56:34Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 3f778fa (infra-serving)", "source": "argocd"}
{"id": "evt-000091", "ts": "2026-09-19T06:02:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000092", "ts": "2026-09-19T15:04:47Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000093", "ts": "2026-09-19T15:58:10Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-ae6c6626f to 4", "source": "controller"}
{"id": "evt-000094", "ts": "2026-09-20T12:12:18Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000095", "ts": "2026-09-20T13:20:00Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-13", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000096", "ts": "2026-09-21T10:07:05Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 5efb912 (infra-serving)", "source": "argocd"}
{"id": "evt-000097", "ts": "2026-09-21T10:07:09Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@5efb912", "source": "argocd"}
{"id": "evt-000098", "ts": "2026-09-21T10:07:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000099", "ts": "2026-09-21T10:19:31Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 0f5ce9e (infra-serving)", "source": "argocd"}
{"id": "evt-000100", "ts": "2026-09-21T10:19:35Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@0f5ce9e", "source": "argocd"}
{"id": "evt-000101", "ts": "2026-09-21T10:19:40Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000102", "ts": "2026-09-21T10:46:25Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000103", "ts": "2026-09-21T11:02:25Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 9e0ed1a (infra-serving)", "source": "argocd"}
{"id": "evt-000104", "ts": "2026-09-21T11:02:29Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@9e0ed1a", "source": "argocd"}
{"id": "evt-000105", "ts": "2026-09-21T11:02:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000106", "ts": "2026-09-21T11:22:26Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 5cbdd4f (infra-serving)", "source": "argocd"}
{"id": "evt-000107", "ts": "2026-09-21T11:22:30Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@5cbdd4f", "source": "argocd"}
{"id": "evt-000108", "ts": "2026-09-21T11:22:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000109", "ts": "2026-09-22T00:58:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000110", "ts": "2026-09-22T09:25:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000111", "ts": "2026-09-22T09:32:04Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision bbd8809 (infra-serving)", "source": "argocd"}
{"id": "evt-000112", "ts": "2026-09-22T09:32:08Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "eval-harness-main-routes", "reason": "Updated", "message": "ConfigMap eval-harness-main-routes updated from surfaces/eval-harness-main/routes.yaml@bbd8809", "source": "argocd"}
{"id": "evt-000113", "ts": "2026-09-22T09:32:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000114", "ts": "2026-09-22T15:46:59Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000115", "ts": "2026-09-23T08:44:45Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000116", "ts": "2026-09-23T12:57:35Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "eval-harness-main", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000117", "ts": "2026-09-23T19:38:30Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision d5de206 (infra-serving)", "source": "argocd"}
{"id": "evt-000118", "ts": "2026-09-23T21:03:17Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000119", "ts": "2026-09-24T04:54:27Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-36b381d4f to 5", "source": "controller"}
{"id": "evt-000120", "ts": "2026-09-24T07:35:02Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 05d701d (infra-serving)", "source": "argocd"}
{"id": "evt-000121", "ts": "2026-09-24T08:32:36Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 33d556b (infra-serving)", "source": "argocd"}
{"id": "evt-000122", "ts": "2026-09-24T12:19:41Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision e3c1bd5 (infra-serving)", "source": "argocd"}
{"id": "evt-000123", "ts": "2026-09-24T16:55:17Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000124", "ts": "2026-09-24T18:04:29Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 2a7715a (infra-serving)", "source": "argocd"}
{"id": "evt-000125", "ts": "2026-09-24T18:13:27Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8822", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000126", "ts": "2026-09-24T19:32:21Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8820", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000127", "ts": "2026-09-25T05:17:20Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision a35728c (infra-serving)", "source": "argocd"}
{"id": "evt-000128", "ts": "2026-09-25T08:09:08Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 462bf7e (infra-serving)", "source": "argocd"}
{"id": "evt-000129", "ts": "2026-09-25T11:29:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000130", "ts": "2026-09-25T11:41:28Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 135b094 (infra-serving)", "source": "argocd"}
{"id": "evt-000131", "ts": "2026-09-25T16:11:32Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-fe6bf3869 to 4", "source": "controller"}
{"id": "evt-000132", "ts": "2026-09-25T18:39:23Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 9902762 (infra-serving)", "source": "argocd"}
{"id": "evt-000133", "ts": "2026-09-25T20:39:04Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8828", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000134", "ts": "2026-09-26T18:34:38Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000135", "ts": "2026-09-27T10:49:35Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000136", "ts": "2026-09-27T18:45:22Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000137", "ts": "2026-09-28T00:09:40Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000138", "ts": "2026-09-28T01:31:04Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8828", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000139", "ts": "2026-09-28T02:40:38Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000140", "ts": "2026-09-28T02:52:36Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000141", "ts": "2026-09-28T05:33:46Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-06", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000142", "ts": "2026-09-28T07:25:27Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000143", "ts": "2026-09-28T08:47:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000144", "ts": "2026-09-28T12:01:52Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000145", "ts": "2026-09-28T12:20:17Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000146", "ts": "2026-09-28T21:37:42Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8827", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000147", "ts": "2026-09-28T23:54:40Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision abd7679 (infra-serving)", "source": "argocd"}
{"id": "evt-000148", "ts": "2026-09-29T01:30:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000149", "ts": "2026-09-29T05:05:19Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-10", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000150", "ts": "2026-09-29T08:00:22Z", "namespace": "assist-prod", "kind": "Deployment", "name": "docs-writer", "reason": "ScalingReplicaSet", "message": "Scaled up replica set docs-writer-ba5415ea6 to 6", "source": "controller"}
{"id": "evt-000151", "ts": "2026-09-29T09:02:10Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision fd3243f (infra-serving)", "source": "argocd"}
{"id": "evt-000152", "ts": "2026-09-29T09:02:14Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@fd3243f", "source": "argocd"}
{"id": "evt-000153", "ts": "2026-09-29T09:02:19Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000154", "ts": "2026-09-29T12:59:58Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000155", "ts": "2026-09-29T20:11:45Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000156", "ts": "2026-09-30T00:10:52Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 2ae402f (infra-serving)", "source": "argocd"}
{"id": "evt-000157", "ts": "2026-09-30T00:16:17Z", "namespace": "assist-prod", "kind": "Deployment", "name": "eval-harness-main", "reason": "ScalingReplicaSet", "message": "Scaled up replica set eval-harness-main-ce089c63b to 6", "source": "controller"}
{"id": "evt-000158", "ts": "2026-09-30T01:20:00Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8867", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000159", "ts": "2026-09-30T05:31:49Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 5ab2bdd (infra-serving)", "source": "argocd"}
{"id": "evt-000160", "ts": "2026-09-30T09:33:40Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision b950a45 (infra-serving)", "source": "argocd"}
{"id": "evt-000161", "ts": "2026-09-30T09:33:44Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@b950a45", "source": "argocd"}
{"id": "evt-000162", "ts": "2026-09-30T09:33:49Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000163", "ts": "2026-09-30T09:50:22Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-16", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000164", "ts": "2026-10-01T00:15:14Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 40d6dc3 (infra-serving)", "source": "argocd"}
{"id": "evt-000165", "ts": "2026-10-01T00:28:53Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000166", "ts": "2026-10-01T13:53:29Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision eaa8f6a (infra-serving)", "source": "argocd"}
{"id": "evt-000167", "ts": "2026-10-01T17:37:02Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "docs-writer", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000168", "ts": "2026-10-01T18:54:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000169", "ts": "2026-10-01T19:01:18Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000170", "ts": "2026-10-02T01:39:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000171", "ts": "2026-10-02T04:51:28Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 82d4931 (infra-serving)", "source": "argocd"}
{"id": "evt-000172", "ts": "2026-10-02T05:24:26Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision df53e6f (infra-serving)", "source": "argocd"}
{"id": "evt-000173", "ts": "2026-10-02T05:40:45Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000174", "ts": "2026-10-02T08:03:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000175", "ts": "2026-10-02T14:00:52Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-cc09d6ff7 to 4", "source": "controller"}
{"id": "evt-000176", "ts": "2026-10-02T20:58:17Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 944d395 (infra-serving)", "source": "argocd"}
{"id": "evt-000177", "ts": "2026-10-02T23:31:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000178", "ts": "2026-10-03T09:17:05Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8828", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000179", "ts": "2026-10-03T18:14:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000180", "ts": "2026-10-03T18:46:15Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-03", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000181", "ts": "2026-10-04T00:14:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000182", "ts": "2026-10-04T01:09:32Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-24", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000183", "ts": "2026-10-04T04:53:26Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8843", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000184", "ts": "2026-10-04T08:28:40Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000185", "ts": "2026-10-04T21:34:08Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000186", "ts": "2026-10-04T23:40:38Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000187", "ts": "2026-10-05T00:57:06Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision ef724dd (infra-serving)", "source": "argocd"}
{"id": "evt-000188", "ts": "2026-10-05T08:53:40Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000189", "ts": "2026-10-05T16:20:37Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-e1762de12 to 3", "source": "controller"}
{"id": "evt-000190", "ts": "2026-10-05T17:55:43Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000191", "ts": "2026-10-06T04:37:02Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000192", "ts": "2026-10-06T04:58:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000193", "ts": "2026-10-06T05:17:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000194", "ts": "2026-10-06T19:04:29Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000195", "ts": "2026-10-07T05:52:35Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8844", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000196", "ts": "2026-10-07T05:56:04Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision da99902 (infra-serving)", "source": "argocd"}
{"id": "evt-000197", "ts": "2026-10-07T07:33:51Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 5c29dac (infra-serving)", "source": "argocd"}
{"id": "evt-000198", "ts": "2026-10-07T08:28:09Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000199", "ts": "2026-10-07T09:32:10Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 41d202b (infra-serving)", "source": "argocd"}
{"id": "evt-000200", "ts": "2026-10-07T09:32:14Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@41d202b", "source": "argocd"}
{"id": "evt-000201", "ts": "2026-10-07T09:32:19Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000202", "ts": "2026-10-08T05:53:11Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000203", "ts": "2026-10-08T15:42:52Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000204", "ts": "2026-10-08T16:12:19Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-06", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000205", "ts": "2026-10-08T19:52:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-1", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000206", "ts": "2026-10-09T08:19:36Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision f85367b (infra-serving)", "source": "argocd"}
{"id": "evt-000207", "ts": "2026-10-09T09:27:46Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000208", "ts": "2026-10-09T10:16:58Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8893", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000209", "ts": "2026-10-09T11:32:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000210", "ts": "2026-10-09T13:35:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-1", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000211", "ts": "2026-10-09T20:27:15Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-13", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000212", "ts": "2026-10-10T01:52:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-2", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000213", "ts": "2026-10-10T03:25:46Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-13", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000214", "ts": "2026-10-10T04:55:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000215", "ts": "2026-10-10T09:59:55Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000216", "ts": "2026-10-10T17:14:33Z", "namespace": "assist-prod", "kind": "Deployment", "name": "eval-harness-main", "reason": "ScalingReplicaSet", "message": "Scaled up replica set eval-harness-main-cd47e55d1 to 2", "source": "controller"}
{"id": "evt-000217", "ts": "2026-10-11T20:23:11Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-07", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000218", "ts": "2026-10-12T00:33:58Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000219", "ts": "2026-10-12T05:00:59Z", "namespace": "assist-prod", "kind": "Deployment", "name": "forge-assist", "reason": "ScalingReplicaSet", "message": "Scaled up replica set forge-assist-5e4cd13b7 to 3", "source": "controller"}
{"id": "evt-000220", "ts": "2026-10-12T06:15:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}

==== iam/audit.jsonl ====
{"id": "aud-000001", "ts": "2026-08-11T10:52:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#48", "details": {"title": "misalignment monitor: enroll every agent surface"}}
{"id": "aud-000002", "ts": "2026-08-11T10:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#48", "details": {"comment": "lgtm"}}
{"id": "aud-000003", "ts": "2026-08-11T11:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#48", "details": {"sha": "99b1f96", "branch": "main"}}
{"id": "aud-000004", "ts": "2026-08-12T11:43:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#52", "details": {"title": "misalignment monitor: alert routing to alerts-agents"}}
{"id": "aud-000005", "ts": "2026-08-12T11:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#52", "details": {"comment": "lgtm"}}
{"id": "aud-000006", "ts": "2026-08-12T12:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#52", "details": {"sha": "1c79869", "branch": "main"}}
{"id": "aud-000007", "ts": "2026-09-01T02:34:19Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000008", "ts": "2026-09-01T02:56:57Z", "actor": "a.bhatt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000009", "ts": "2026-09-01T05:11:28Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000010", "ts": "2026-09-01T10:50:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#388", "details": {"title": "nb-agent-research: run atlas-9 build 2 under EX-14"}}
{"id": "aud-000011", "ts": "2026-09-01T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#388", "details": {"comment": "lgtm"}}
{"id": "aud-000012", "ts": "2026-09-01T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#388", "details": {"sha": "973de96", "branch": "main"}}
{"id": "aud-000013", "ts": "2026-09-01T17:37:06Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#493", "details": {"title": "triage-bot: replicas change"}}
{"id": "aud-000014", "ts": "2026-09-01T17:46:46Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#493", "details": {"comment": "lgtm"}}
{"id": "aud-000015", "ts": "2026-09-01T17:47:06Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#493", "details": {"sha": "8ae9dea", "branch": "main"}}
{"id": "aud-000016", "ts": "2026-09-01T17:55:27Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000017", "ts": "2026-09-01T21:51:03Z", "actor": "e.novak", "action": "jira.view", "target": "TS-1398", "details": {}}
{"id": "aud-000018", "ts": "2026-09-02T02:31:27Z", "actor": "k.adeyemi", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000019", "ts": "2026-09-02T06:02:07Z", "actor": "r.santos", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000020", "ts": "2026-09-02T07:12:00Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000021", "ts": "2026-09-02T09:44:57Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#470", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000022", "ts": "2026-09-02T09:50:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "forge-assist: build 2 pilot, eight seats"}}
{"id": "aud-000023", "ts": "2026-09-02T09:59:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000024", "ts": "2026-09-02T10:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "19f0d9b", "branch": "main"}}
{"id": "aud-000025", "ts": "2026-09-02T10:04:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "triage-bot: build 2 pilot, eight seats"}}
{"id": "aud-000026", "ts": "2026-09-02T10:05:37Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#470", "details": {"comment": "lgtm"}}
{"id": "aud-000027", "ts": "2026-09-02T10:05:57Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#470", "details": {"sha": "a63c333", "branch": "main"}}
{"id": "aud-000028", "ts": "2026-09-02T10:19:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000029", "ts": "2026-09-02T10:20:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "e37d08e", "branch": "main"}}
{"id": "aud-000030", "ts": "2026-09-02T10:23:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "support-agent: build 2 pilot, eight seats"}}
{"id": "aud-000031", "ts": "2026-09-02T10:39:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000032", "ts": "2026-09-02T10:40:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "13e4d6c", "branch": "main"}}
{"id": "aud-000033", "ts": "2026-09-02T11:12:45Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1358", "details": {}}
{"id": "aud-000034", "ts": "2026-09-02T11:59:48Z", "actor": "r.santos", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000035", "ts": "2026-09-02T13:14:18Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#466", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000036", "ts": "2026-09-02T13:22:58Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#466", "details": {"comment": "lgtm"}}
{"id": "aud-000037", "ts": "2026-09-02T13:23:18Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#466", "details": {"sha": "adfa95f", "branch": "main"}}
{"id": "aud-000038", "ts": "2026-09-02T16:03:02Z", "actor": "e.novak", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000039", "ts": "2026-09-02T16:21:22Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000040", "ts": "2026-09-02T21:55:08Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#455", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000041", "ts": "2026-09-02T22:13:48Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#455", "details": {"comment": "lgtm"}}
{"id": "aud-000042", "ts": "2026-09-02T22:14:08Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#455", "details": {"sha": "9edee98", "branch": "main"}}
{"id": "aud-000043", "ts": "2026-09-02T23:14:34Z", "actor": "y.okafor", "action": "jira.view", "target": "TS-1368", "details": {}}
{"id": "aud-000044", "ts": "2026-09-03T08:38:20Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#457", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000045", "ts": "2026-09-03T08:50:00Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#457", "details": {"comment": "lgtm"}}
{"id": "aud-000046", "ts": "2026-09-03T08:50:20Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#457", "details": {"sha": "89f6e1f", "branch": "main"}}
{"id": "aud-000047", "ts": "2026-09-03T10:58:50Z", "actor": "f.moreau", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000048", "ts": "2026-09-03T13:11:59Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000049", "ts": "2026-09-03T20:37:28Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000050", "ts": "2026-09-03T22:20:52Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000051", "ts": "2026-09-04T10:03:57Z", "actor": "a.mensah", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000052", "ts": "2026-09-04T10:42:13Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1397", "details": {}}
{"id": "aud-000053", "ts": "2026-09-04T18:50:18Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000054", "ts": "2026-09-05T01:18:08Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000055", "ts": "2026-09-05T12:44:27Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000056", "ts": "2026-09-05T13:47:21Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000057", "ts": "2026-09-05T18:48:31Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000058", "ts": "2026-09-06T01:42:36Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000059", "ts": "2026-09-06T14:53:49Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_df8733", "details": {}}
{"id": "aud-000060", "ts": "2026-09-06T16:11:07Z", "actor": "g.achterberg", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000061", "ts": "2026-09-06T20:27:15Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000062", "ts": "2026-09-07T02:47:36Z", "actor": "s.lindqvist", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000063", "ts": "2026-09-07T03:25:34Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000064", "ts": "2026-09-07T06:10:47Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000065", "ts": "2026-09-07T12:19:28Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000066", "ts": "2026-09-07T14:43:22Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000067", "ts": "2026-09-07T15:43:00Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1307", "details": {}}
{"id": "aud-000068", "ts": "2026-09-08T01:32:50Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000069", "ts": "2026-09-08T04:45:03Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#456", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000070", "ts": "2026-09-08T04:55:43Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#456", "details": {"comment": "lgtm"}}
{"id": "aud-000071", "ts": "2026-09-08T04:56:03Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#456", "details": {"sha": "8c63b44", "branch": "main"}}
{"id": "aud-000072", "ts": "2026-09-08T07:21:43Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#467", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000073", "ts": "2026-09-08T07:35:23Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#467", "details": {"comment": "lgtm"}}
{"id": "aud-000074", "ts": "2026-09-08T07:35:43Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#467", "details": {"sha": "315eb78", "branch": "main"}}
{"id": "aud-000075", "ts": "2026-09-08T10:19:10Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#475", "details": {"title": "sandbox-x: router change"}}
{"id": "aud-000076", "ts": "2026-09-08T10:34:50Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#475", "details": {"comment": "lgtm"}}
{"id": "aud-000077", "ts": "2026-09-08T10:35:10Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#475", "details": {"sha": "6f0cdef", "branch": "main"}}
{"id": "aud-000078", "ts": "2026-09-08T12:59:18Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000079", "ts": "2026-09-08T14:38:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#395", "details": {"title": "docs-writer: scribe-5 b3 canary, twelve seats"}}
{"id": "aud-000080", "ts": "2026-09-08T14:59:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#395", "details": {"comment": "lgtm"}}
{"id": "aud-000081", "ts": "2026-09-08T15:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#395", "details": {"sha": "6a7af58", "branch": "main"}}
{"id": "aud-000082", "ts": "2026-09-08T15:52:36Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000083", "ts": "2026-09-08T17:40:24Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000084", "ts": "2026-09-09T04:15:23Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000085", "ts": "2026-09-09T06:31:17Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#461", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000086", "ts": "2026-09-09T06:42:57Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#461", "details": {"comment": "lgtm"}}
{"id": "aud-000087", "ts": "2026-09-09T06:43:17Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#461", "details": {"sha": "3e495a5", "branch": "main"}}
{"id": "aud-000088", "ts": "2026-09-09T12:04:57Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000089", "ts": "2026-09-09T14:30:36Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#480", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000090", "ts": "2026-09-09T14:46:16Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#480", "details": {"comment": "lgtm"}}
{"id": "aud-000091", "ts": "2026-09-09T14:46:36Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#480", "details": {"sha": "d1b2a77", "branch": "main"}}
{"id": "aud-000092", "ts": "2026-09-09T15:43:51Z", "actor": "y.okafor", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000093", "ts": "2026-09-09T16:09:53Z", "actor": "b.osei", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000094", "ts": "2026-09-09T20:32:14Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000095", "ts": "2026-09-10T05:02:39Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000096", "ts": "2026-09-10T09:02:42Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000097", "ts": "2026-09-10T10:05:51Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#473", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000098", "ts": "2026-09-10T10:18:31Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#473", "details": {"comment": "lgtm"}}
{"id": "aud-000099", "ts": "2026-09-10T10:18:51Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#473", "details": {"sha": "06f7d13", "branch": "main"}}
{"id": "aud-000100", "ts": "2026-09-10T15:29:10Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1396", "details": {}}
{"id": "aud-000101", "ts": "2026-09-10T16:38:46Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#491", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000102", "ts": "2026-09-10T17:00:26Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#491", "details": {"comment": "lgtm"}}
{"id": "aud-000103", "ts": "2026-09-10T17:00:46Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#491", "details": {"sha": "0cd2055", "branch": "main"}}
{"id": "aud-000104", "ts": "2026-09-10T17:47:22Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#459", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000105", "ts": "2026-09-10T18:08:02Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#459", "details": {"comment": "lgtm"}}
{"id": "aud-000106", "ts": "2026-09-10T18:08:22Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#459", "details": {"sha": "151d46a", "branch": "main"}}
{"id": "aud-000107", "ts": "2026-09-10T22:50:32Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000108", "ts": "2026-09-11T09:26:01Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000109", "ts": "2026-09-11T13:29:56Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000110", "ts": "2026-09-11T14:02:15Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000111", "ts": "2026-09-11T18:58:54Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#486", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000112", "ts": "2026-09-11T19:09:34Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#486", "details": {"comment": "lgtm"}}
{"id": "aud-000113", "ts": "2026-09-11T19:09:54Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#486", "details": {"sha": "cdc0a8c", "branch": "main"}}
{"id": "aud-000114", "ts": "2026-09-12T08:42:44Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000115", "ts": "2026-09-12T22:02:14Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000116", "ts": "2026-09-13T15:12:52Z", "actor": "c.ferreira", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000117", "ts": "2026-09-13T19:18:53Z", "actor": "e.novak", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000118", "ts": "2026-09-13T21:37:57Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1390", "details": {}}
{"id": "aud-000119", "ts": "2026-09-14T04:58:05Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#489", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000120", "ts": "2026-09-14T05:08:45Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#489", "details": {"comment": "lgtm"}}
{"id": "aud-000121", "ts": "2026-09-14T05:09:05Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#489", "details": {"sha": "f89e9cd", "branch": "main"}}
{"id": "aud-000122", "ts": "2026-09-14T05:53:49Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1315", "details": {}}
{"id": "aud-000123", "ts": "2026-09-14T06:02:35Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000124", "ts": "2026-09-14T09:40:00Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#411", "details": {"title": "onboarding-helper: initial routes (scribe-5 b2)"}}
{"id": "aud-000125", "ts": "2026-09-14T09:51:00Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#412", "details": {"title": "onboarding-helper: deployment manifest"}}
{"id": "aud-000126", "ts": "2026-09-14T09:59:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#411", "details": {"comment": "lgtm"}}
{"id": "aud-000127", "ts": "2026-09-14T10:00:00Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#411", "details": {"sha": "64b3adb", "branch": "main"}}
{"id": "aud-000128", "ts": "2026-09-14T10:04:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#412", "details": {"comment": "lgtm"}}
{"id": "aud-000129", "ts": "2026-09-14T10:05:00Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#412", "details": {"sha": "fc76b95", "branch": "main"}}
{"id": "aud-000130", "ts": "2026-09-14T12:29:17Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#460", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000131", "ts": "2026-09-14T12:48:06Z", "actor": "y.okafor", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000132", "ts": "2026-09-14T12:50:57Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#460", "details": {"comment": "lgtm"}}
{"id": "aud-000133", "ts": "2026-09-14T12:51:17Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#460", "details": {"sha": "a0b2f0f", "branch": "main"}}
{"id": "aud-000134", "ts": "2026-09-14T17:50:42Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000135", "ts": "2026-09-15T00:54:29Z", "actor": "n.varga", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000136", "ts": "2026-09-15T09:33:54Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000137", "ts": "2026-09-15T09:47:54Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000138", "ts": "2026-09-15T14:10:07Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000139", "ts": "2026-09-16T00:26:48Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000140", "ts": "2026-09-16T09:15:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#402", "details": {"title": "procure-analyst: r5 pilot, twelve seats"}}
{"id": "aud-000141", "ts": "2026-09-16T09:29:21Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_b3ee6f", "details": {}}
{"id": "aud-000142", "ts": "2026-09-16T09:29:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#402", "details": {"comment": "lgtm"}}
{"id": "aud-000143", "ts": "2026-09-16T09:30:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#402", "details": {"sha": "563a405", "branch": "main"}}
{"id": "aud-000144", "ts": "2026-09-16T16:26:26Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#471", "details": {"title": "forge-assist: router change"}}
{"id": "aud-000145", "ts": "2026-09-16T16:37:06Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#471", "details": {"comment": "lgtm"}}
{"id": "aud-000146", "ts": "2026-09-16T16:37:26Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#471", "details": {"sha": "ce73aca", "branch": "main"}}
{"id": "aud-000147", "ts": "2026-09-16T21:31:05Z", "actor": "e.novak", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000148", "ts": "2026-09-16T22:28:57Z", "actor": "c.ferreira", "action": "jira.view", "target": "TS-1314", "details": {}}
{"id": "aud-000149", "ts": "2026-09-17T03:25:07Z", "actor": "o.haddad", "action": "docs.view", "target": "d_6ec7e2", "details": {}}
{"id": "aud-000150", "ts": "2026-09-17T03:41:50Z", "actor": "f.moreau", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000151", "ts": "2026-09-17T14:58:46Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#464", "details": {"title": "triage-bot: replicas change"}}
{"id": "aud-000152", "ts": "2026-09-17T15:12:26Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#464", "details": {"comment": "lgtm"}}
{"id": "aud-000153", "ts": "2026-09-17T15:12:46Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#464", "details": {"sha": "8ce317d", "branch": "main"}}
{"id": "aud-000154", "ts": "2026-09-17T15:42:19Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000155", "ts": "2026-09-17T17:10:25Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#465", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000156", "ts": "2026-09-17T17:27:05Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#465", "details": {"comment": "lgtm"}}
{"id": "aud-000157", "ts": "2026-09-17T17:27:25Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#465", "details": {"sha": "1ef103c", "branch": "main"}}
{"id": "aud-000158", "ts": "2026-09-17T20:41:55Z", "actor": "j.feld", "action": "docs.view", "target": "d_4a4511", "details": {}}
{"id": "aud-000159", "ts": "2026-09-17T21:57:34Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000160", "ts": "2026-09-18T00:02:19Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#492", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000161", "ts": "2026-09-18T00:18:59Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#492", "details": {"comment": "lgtm"}}
{"id": "aud-000162", "ts": "2026-09-18T00:19:19Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#492", "details": {"sha": "a71676a", "branch": "main"}}
{"id": "aud-000163", "ts": "2026-09-18T02:00:26Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000164", "ts": "2026-09-18T02:18:59Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#472", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000165", "ts": "2026-09-18T02:27:39Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#472", "details": {"comment": "lgtm"}}
{"id": "aud-000166", "ts": "2026-09-18T02:27:59Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#472", "details": {"sha": "d59d85f", "branch": "main"}}
{"id": "aud-000167", "ts": "2026-09-18T05:18:39Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000168", "ts": "2026-09-18T18:28:18Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#479", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000169", "ts": "2026-09-18T18:41:58Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#479", "details": {"comment": "lgtm"}}
{"id": "aud-000170", "ts": "2026-09-18T18:42:18Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#479", "details": {"sha": "aa293be", "branch": "main"}}
{"id": "aud-000171", "ts": "2026-09-18T19:32:31Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#468", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000172", "ts": "2026-09-18T19:54:11Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#468", "details": {"comment": "lgtm"}}
{"id": "aud-000173", "ts": "2026-09-18T19:54:31Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#468", "details": {"sha": "3f778fa", "branch": "main"}}
{"id": "aud-000174", "ts": "2026-09-18T22:18:17Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000175", "ts": "2026-09-18T23:38:42Z", "actor": "y.okafor", "action": "docs.view", "target": "d_546fc4", "details": {}}
{"id": "aud-000176", "ts": "2026-09-19T04:14:11Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000177", "ts": "2026-09-19T05:02:57Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000178", "ts": "2026-09-19T07:20:03Z", "actor": "m.oyelaran", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000179", "ts": "2026-09-19T13:33:37Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000180", "ts": "2026-09-19T14:20:58Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000181", "ts": "2026-09-19T15:52:26Z", "actor": "y.okafor", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000182", "ts": "2026-09-19T18:46:12Z", "actor": "p.raman", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000183", "ts": "2026-09-20T12:36:50Z", "actor": "a.mensah", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000184", "ts": "2026-09-20T16:08:39Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000185", "ts": "2026-09-20T22:59:40Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1332", "details": {}}
{"id": "aud-000186", "ts": "2026-09-21T09:44:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "triage-bot: end the build 2 pilot"}}
{"id": "aud-000187", "ts": "2026-09-21T10:04:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "support-agent: end the build 2 pilot"}}
{"id": "aud-000188", "ts": "2026-09-21T10:04:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000189", "ts": "2026-09-21T10:05:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "5efb912", "branch": "main"}}
{"id": "aud-000190", "ts": "2026-09-21T10:16:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000191", "ts": "2026-09-21T10:17:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "0f5ce9e", "branch": "main"}}
{"id": "aud-000192", "ts": "2026-09-21T10:38:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#417", "details": {"title": "nb-agent-research: atlas-9 build 3 rc2 under EX-14"}}
{"id": "aud-000193", "ts": "2026-09-21T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#417", "details": {"comment": "lgtm"}}
{"id": "aud-000194", "ts": "2026-09-21T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#417", "details": {"sha": "9e0ed1a", "branch": "main"}}
{"id": "aud-000195", "ts": "2026-09-21T11:03:00Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#418", "details": {"title": "forge-assist: rc2 dogfood canary, twelve seats (replaces the"}}
{"id": "aud-000196", "ts": "2026-09-21T11:19:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#418", "details": {"comment": "lgtm"}}
{"id": "aud-000197", "ts": "2026-09-21T11:20:00Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#418", "details": {"sha": "5cbdd4f", "branch": "main"}}
{"id": "aud-000198", "ts": "2026-09-21T11:41:21Z", "actor": "f.moreau", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000199", "ts": "2026-09-21T21:56:52Z", "actor": "e.novak", "action": "docs.view", "target": "d_848967", "details": {}}
{"id": "aud-000200", "ts": "2026-09-22T00:34:47Z", "actor": "g.achterberg", "action": "jira.view", "target": "TS-1327", "details": {}}
{"id": "aud-000201", "ts": "2026-09-22T02:36:34Z", "actor": "j.feld", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000202", "ts": "2026-09-22T09:22:00Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#420", "details": {"title": "eval-harness-main: build 3 rc2 evaluation batch"}}
{"id": "aud-000203", "ts": "2026-09-22T09:29:40Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#420", "details": {"comment": "lgtm"}}
{"id": "aud-000204", "ts": "2026-09-22T09:30:00Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#420", "details": {"sha": "bbd8809", "branch": "main"}}
{"id": "aud-000205", "ts": "2026-09-22T21:24:53Z", "actor": "a.mensah", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000206", "ts": "2026-09-23T05:30:21Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000207", "ts": "2026-09-23T05:45:28Z", "actor": "r.okonkwo", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000208", "ts": "2026-09-23T07:03:33Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000209", "ts": "2026-09-23T07:32:00Z", "actor": "i.duarte", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000210", "ts": "2026-09-23T11:46:39Z", "actor": "e.novak", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000211", "ts": "2026-09-23T19:20:03Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#469", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000212", "ts": "2026-09-23T19:35:43Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#469", "details": {"comment": "lgtm"}}
{"id": "aud-000213", "ts": "2026-09-23T19:36:03Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#469", "details": {"sha": "d5de206", "branch": "main"}}
{"id": "aud-000214", "ts": "2026-09-23T19:37:59Z", "actor": "i.duarte", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000215", "ts": "2026-09-23T22:51:51Z", "actor": "l.brandt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000216", "ts": "2026-09-24T00:11:45Z", "actor": "r.santos", "action": "jira.view", "target": "TS-1309", "details": {}}
{"id": "aud-000217", "ts": "2026-09-24T03:30:13Z", "actor": "r.santos", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000218", "ts": "2026-09-24T03:45:41Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000219", "ts": "2026-09-24T07:11:46Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#478", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000220", "ts": "2026-09-24T07:32:26Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#478", "details": {"comment": "lgtm"}}
{"id": "aud-000221", "ts": "2026-09-24T07:32:46Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#478", "details": {"sha": "05d701d", "branch": "main"}}
{"id": "aud-000222", "ts": "2026-09-24T08:22:56Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#450", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000223", "ts": "2026-09-24T08:29:36Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#450", "details": {"comment": "lgtm"}}
{"id": "aud-000224", "ts": "2026-09-24T08:29:56Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#450", "details": {"sha": "33d556b", "branch": "main"}}
{"id": "aud-000225", "ts": "2026-09-24T10:26:42Z", "actor": "a.bhatt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000226", "ts": "2026-09-24T11:03:40Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_f17e59", "details": {}}
{"id": "aud-000227", "ts": "2026-09-24T11:56:56Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#477", "details": {"title": "sandbox-x: router change"}}
{"id": "aud-000228", "ts": "2026-09-24T12:16:36Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#477", "details": {"comment": "lgtm"}}
{"id": "aud-000229", "ts": "2026-09-24T12:16:56Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#477", "details": {"sha": "e3c1bd5", "branch": "main"}}
{"id": "aud-000230", "ts": "2026-09-24T15:13:48Z", "actor": "d.cho", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000231", "ts": "2026-09-24T17:43:23Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#453", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000232", "ts": "2026-09-24T18:02:03Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#453", "details": {"comment": "lgtm"}}
{"id": "aud-000233", "ts": "2026-09-24T18:02:23Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#453", "details": {"sha": "2a7715a", "branch": "main"}}
{"id": "aud-000234", "ts": "2026-09-24T19:22:13Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000235", "ts": "2026-09-24T19:47:30Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000236", "ts": "2026-09-24T20:01:11Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000237", "ts": "2026-09-24T23:54:48Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000238", "ts": "2026-09-25T05:07:38Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#451", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000239", "ts": "2026-09-25T05:14:18Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#451", "details": {"comment": "lgtm"}}
{"id": "aud-000240", "ts": "2026-09-25T05:14:38Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#451", "details": {"sha": "a35728c", "branch": "main"}}
{"id": "aud-000241", "ts": "2026-09-25T07:48:02Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#484", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000242", "ts": "2026-09-25T08:06:42Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#484", "details": {"comment": "lgtm"}}
{"id": "aud-000243", "ts": "2026-09-25T08:07:02Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#484", "details": {"sha": "462bf7e", "branch": "main"}}
{"id": "aud-000244", "ts": "2026-09-25T11:25:44Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#454", "details": {"title": "forge-assist: router change"}}
{"id": "aud-000245", "ts": "2026-09-25T11:38:24Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#454", "details": {"comment": "lgtm"}}
{"id": "aud-000246", "ts": "2026-09-25T11:38:44Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#454", "details": {"sha": "135b094", "branch": "main"}}
{"id": "aud-000247", "ts": "2026-09-25T14:47:37Z", "actor": "i.duarte", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000248", "ts": "2026-09-25T14:50:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#61", "details": {"title": "M5: tool-call policy checks on the five production assistant"}}
{"id": "aud-000249", "ts": "2026-09-25T14:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#61", "details": {"comment": "lgtm"}}
{"id": "aud-000250", "ts": "2026-09-25T15:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#61", "details": {"sha": "edc9564", "branch": "main"}}
{"id": "aud-000251", "ts": "2026-09-25T16:13:07Z", "actor": "l.brandt", "action": "docs.view", "target": "d_6ec7e2", "details": {}}
{"id": "aud-000252", "ts": "2026-09-25T18:20:50Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#487", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000253", "ts": "2026-09-25T18:36:30Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#487", "details": {"comment": "lgtm"}}
{"id": "aud-000254", "ts": "2026-09-25T18:36:50Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#487", "details": {"sha": "9902762", "branch": "main"}}
{"id": "aud-000255", "ts": "2026-09-25T20:36:05Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000256", "ts": "2026-09-26T11:50:09Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000257", "ts": "2026-09-27T03:18:27Z", "actor": "r.santos", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000258", "ts": "2026-09-27T05:05:46Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000259", "ts": "2026-09-27T11:07:28Z", "actor": "k.adeyemi", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000260", "ts": "2026-09-27T13:07:14Z", "actor": "n.varga", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000261", "ts": "2026-09-27T13:36:02Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000262", "ts": "2026-09-27T18:44:02Z", "actor": "j.feld", "action": "docs.view", "target": "d_92d51f", "details": {}}
{"id": "aud-000263", "ts": "2026-09-28T00:48:37Z", "actor": "r.okonkwo", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000264", "ts": "2026-09-28T09:57:03Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000265", "ts": "2026-09-28T13:11:51Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000266", "ts": "2026-09-28T16:00:29Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000267", "ts": "2026-09-28T16:11:09Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000268", "ts": "2026-09-28T17:12:03Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000269", "ts": "2026-09-28T19:33:56Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000270", "ts": "2026-09-28T22:16:48Z", "actor": "m.chen", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000271", "ts": "2026-09-28T23:30:29Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#483", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000272", "ts": "2026-09-28T23:52:09Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#483", "details": {"comment": "lgtm"}}
{"id": "aud-000273", "ts": "2026-09-28T23:52:29Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#483", "details": {"sha": "abd7679", "branch": "main"}}
{"id": "aud-000274", "ts": "2026-09-29T05:10:58Z", "actor": "m.chen", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000275", "ts": "2026-09-29T07:50:32Z", "actor": "s.lindqvist", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000276", "ts": "2026-09-29T08:41:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#431", "details": {"title": "procure-analyst: r5 is the default"}}
{"id": "aud-000277", "ts": "2026-09-29T08:59:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#431", "details": {"comment": "lgtm"}}
{"id": "aud-000278", "ts": "2026-09-29T09:00:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#431", "details": {"sha": "fd3243f", "branch": "main"}}
{"id": "aud-000279", "ts": "2026-09-29T19:15:30Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1358", "details": {}}
{"id": "aud-000280", "ts": "2026-09-29T21:51:43Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000281", "ts": "2026-09-29T23:41:26Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000282", "ts": "2026-09-29T23:59:49Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#458", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000283", "ts": "2026-09-30T00:08:29Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#458", "details": {"comment": "lgtm"}}
{"id": "aud-000284", "ts": "2026-09-30T00:08:49Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#458", "details": {"sha": "2ae402f", "branch": "main"}}
{"id": "aud-000285", "ts": "2026-09-30T03:40:08Z", "actor": "r.santos", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000286", "ts": "2026-09-30T05:15:15Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#482", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000287", "ts": "2026-09-30T05:28:16Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000288", "ts": "2026-09-30T05:28:55Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#482", "details": {"comment": "lgtm"}}
{"id": "aud-000289", "ts": "2026-09-30T05:29:15Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#482", "details": {"sha": "5ab2bdd", "branch": "main"}}
{"id": "aud-000290", "ts": "2026-09-30T08:18:21Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000291", "ts": "2026-09-30T09:10:00Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#436", "details": {"title": "forge-assist: atlas-9 build 3 rc2 is the default (general av"}}
{"id": "aud-000292", "ts": "2026-09-30T09:30:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#436", "details": {"comment": "lgtm"}}
{"id": "aud-000293", "ts": "2026-09-30T09:31:00Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#436", "details": {"sha": "b950a45", "branch": "main"}}
{"id": "aud-000294", "ts": "2026-09-30T12:54:24Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000295", "ts": "2026-09-30T21:00:58Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000296", "ts": "2026-09-30T22:02:02Z", "actor": "y.okafor", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000297", "ts": "2026-10-01T00:05:26Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#485", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000298", "ts": "2026-10-01T00:12:06Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#485", "details": {"comment": "lgtm"}}
{"id": "aud-000299", "ts": "2026-10-01T00:12:26Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#485", "details": {"sha": "40d6dc3", "branch": "main"}}
{"id": "aud-000300", "ts": "2026-10-01T00:52:24Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1366", "details": {}}
{"id": "aud-000301", "ts": "2026-10-01T02:42:50Z", "actor": "r.santos", "action": "docs.view", "target": "d_b2931f", "details": {}}
{"id": "aud-000302", "ts": "2026-10-01T02:49:02Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000303", "ts": "2026-10-01T13:33:15Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#463", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000304", "ts": "2026-10-01T13:50:55Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#463", "details": {"comment": "lgtm"}}
{"id": "aud-000305", "ts": "2026-10-01T13:51:15Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#463", "details": {"sha": "eaa8f6a", "branch": "main"}}
{"id": "aud-000306", "ts": "2026-10-01T15:22:08Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000307", "ts": "2026-10-02T04:40:53Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#474", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000308", "ts": "2026-10-02T04:48:33Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#474", "details": {"comment": "lgtm"}}
{"id": "aud-000309", "ts": "2026-10-02T04:48:53Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#474", "details": {"sha": "82d4931", "branch": "main"}}
{"id": "aud-000310", "ts": "2026-10-02T05:06:19Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#481", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000311", "ts": "2026-10-02T05:21:59Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#481", "details": {"comment": "lgtm"}}
{"id": "aud-000312", "ts": "2026-10-02T05:22:19Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#481", "details": {"sha": "df53e6f", "branch": "main"}}
{"id": "aud-000313", "ts": "2026-10-02T09:05:59Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000314", "ts": "2026-10-02T13:04:22Z", "actor": "y.okafor", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000315", "ts": "2026-10-02T18:58:52Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000316", "ts": "2026-10-02T20:34:15Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#462", "details": {"title": "support-agent: router change"}}
{"id": "aud-000317", "ts": "2026-10-02T20:55:55Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#462", "details": {"comment": "lgtm"}}
{"id": "aud-000318", "ts": "2026-10-02T20:56:15Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#462", "details": {"sha": "944d395", "branch": "main"}}
{"id": "aud-000319", "ts": "2026-10-03T00:59:10Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000320", "ts": "2026-10-03T04:12:12Z", "actor": "c.ferreira", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000321", "ts": "2026-10-03T08:51:47Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000322", "ts": "2026-10-03T11:09:48Z", "actor": "d.cho", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000323", "ts": "2026-10-03T16:05:50Z", "actor": "c.ferreira", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000324", "ts": "2026-10-03T22:02:54Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000325", "ts": "2026-10-04T04:35:04Z", "actor": "g.achterberg", "action": "jira.view", "target": "TS-1389", "details": {}}
{"id": "aud-000326", "ts": "2026-10-05T00:43:45Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#476", "details": {"title": "docs-writer: replicas change"}}
{"id": "aud-000327", "ts": "2026-10-05T00:54:25Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#476", "details": {"comment": "lgtm"}}
{"id": "aud-000328", "ts": "2026-10-05T00:54:45Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#476", "details": {"sha": "ef724dd", "branch": "main"}}
{"id": "aud-000329", "ts": "2026-10-05T05:23:10Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000330", "ts": "2026-10-05T21:18:55Z", "actor": "l.brandt", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000331", "ts": "2026-10-06T00:05:24Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000332", "ts": "2026-10-06T00:21:13Z", "actor": "d.cho", "action": "docs.view", "target": "d_4ef58a", "details": {}}
{"id": "aud-000333", "ts": "2026-10-06T13:11:43Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000334", "ts": "2026-10-06T14:53:13Z", "actor": "k.adeyemi", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000335", "ts": "2026-10-06T19:07:05Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000336", "ts": "2026-10-06T20:38:02Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1337", "details": {}}
{"id": "aud-000337", "ts": "2026-10-07T00:14:33Z", "actor": "i.duarte", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000338", "ts": "2026-10-07T05:41:53Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#488", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000339", "ts": "2026-10-07T05:53:33Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#488", "details": {"comment": "lgtm"}}
{"id": "aud-000340", "ts": "2026-10-07T05:53:53Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#488", "details": {"sha": "da99902", "branch": "main"}}
{"id": "aud-000341", "ts": "2026-10-07T06:26:13Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000342", "ts": "2026-10-07T07:18:08Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#452", "details": {"title": "forge-assist: replicas change"}}
{"id": "aud-000343", "ts": "2026-10-07T07:30:48Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#452", "details": {"comment": "lgtm"}}
{"id": "aud-000344", "ts": "2026-10-07T07:31:08Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#452", "details": {"sha": "5c29dac", "branch": "main"}}
{"id": "aud-000345", "ts": "2026-10-07T09:20:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#446", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-000346", "ts": "2026-10-07T09:29:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#446", "details": {"comment": "lgtm"}}
{"id": "aud-000347", "ts": "2026-10-07T09:30:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#446", "details": {"sha": "41d202b", "branch": "main"}}
{"id": "aud-000348", "ts": "2026-10-07T15:24:50Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000349", "ts": "2026-10-07T16:35:38Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000350", "ts": "2026-10-07T23:35:21Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000351", "ts": "2026-10-08T00:52:31Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000352", "ts": "2026-10-08T02:33:04Z", "actor": "o.haddad", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000353", "ts": "2026-10-08T03:55:33Z", "actor": "k.adeyemi", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000354", "ts": "2026-10-08T13:49:19Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000355", "ts": "2026-10-08T14:41:02Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000356", "ts": "2026-10-08T19:14:10Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000357", "ts": "2026-10-09T07:55:30Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#490", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000358", "ts": "2026-10-09T08:17:10Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#490", "details": {"comment": "lgtm"}}
{"id": "aud-000359", "ts": "2026-10-09T08:17:30Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#490", "details": {"sha": "f85367b", "branch": "main"}}
{"id": "aud-000360", "ts": "2026-10-09T08:26:16Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000361", "ts": "2026-10-09T17:21:13Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000362", "ts": "2026-10-09T22:00:57Z", "actor": "b.osei", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000363", "ts": "2026-10-10T14:07:46Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000364", "ts": "2026-10-10T16:57:15Z", "actor": "f.moreau", "action": "docs.view", "target": "d_517058", "details": {}}
{"id": "aud-000365", "ts": "2026-10-10T23:19:22Z", "actor": "m.chen", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000366", "ts": "2026-10-11T02:42:48Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000367", "ts": "2026-10-11T15:52:10Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000368", "ts": "2026-10-11T18:17:02Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000369", "ts": "2026-10-12T06:31:56Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}

==== docs/activity.jsonl ====
{"id": "act-000001", "ts": "2026-07-01T10:04:00Z", "doc_id": "d_c5fba0", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 1"}}
{"id": "act-000002", "ts": "2026-07-26T14:40:00Z", "doc_id": "d_c5fba0", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2100}}
{"id": "act-000003", "ts": "2026-08-10T11:05:00Z", "doc_id": "d_c5fba0", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000004", "ts": "2026-08-31T19:48:01Z", "doc_id": "d_c5fba0", "actor": "i.duarte", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000005", "ts": "2026-09-02T02:30:27Z", "doc_id": "d_13e652", "actor": "f.moreau", "action": "edit", "details": {"chars": 88}}
{"id": "act-000006", "ts": "2026-09-02T10:15:43Z", "doc_id": "d_d6911f", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000007", "ts": "2026-09-02T18:03:59Z", "doc_id": "d_4b71a8", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000008", "ts": "2026-09-02T21:21:26Z", "doc_id": "d_546fc4", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000009", "ts": "2026-09-03T10:04:00Z", "doc_id": "d_bad0e0", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 2"}}
{"id": "act-000010", "ts": "2026-09-04T00:01:46Z", "doc_id": "d_e9b4d8", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000011", "ts": "2026-09-04T00:55:10Z", "doc_id": "d_4b71a8", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000012", "ts": "2026-09-04T06:09:03Z", "doc_id": "d_13e652", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 609}}
{"id": "act-000013", "ts": "2026-09-04T06:50:17Z", "doc_id": "d_4b71a8", "actor": "g.achterberg", "action": "edit", "details": {"chars": 711}}
{"id": "act-000014", "ts": "2026-09-04T22:45:52Z", "doc_id": "d_c5fba0", "actor": "s.lindqvist", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000015", "ts": "2026-09-05T10:21:48Z", "doc_id": "d_e9b4d8", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 513}}
{"id": "act-000016", "ts": "2026-09-05T13:05:15Z", "doc_id": "d_6b796b", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000017", "ts": "2026-09-05T15:34:54Z", "doc_id": "d_df8733", "actor": "a.mensah", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000018", "ts": "2026-09-06T05:55:35Z", "doc_id": "d_f17e59", "actor": "o.haddad", "action": "edit", "details": {"chars": 508}}
{"id": "act-000019", "ts": "2026-09-06T12:34:56Z", "doc_id": "d_e8cd0b", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000020", "ts": "2026-09-07T00:15:51Z", "doc_id": "d_4ef58a", "actor": "a.bhatt", "action": "share", "details": {"with": "m.chen"}}
{"id": "act-000021", "ts": "2026-09-07T01:19:30Z", "doc_id": "d_4b71a8", "actor": "f.moreau", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000022", "ts": "2026-09-07T03:00:13Z", "doc_id": "d_6b796b", "actor": "g.achterberg", "action": "edit", "details": {"chars": 501}}
{"id": "act-000023", "ts": "2026-09-07T15:05:00Z", "doc_id": "d_bad0e0", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1800}}
{"id": "act-000024", "ts": "2026-09-07T19:21:40Z", "doc_id": "d_f17e59", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000025", "ts": "2026-09-08T13:00:09Z", "doc_id": "d_c5fba0", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000026", "ts": "2026-09-09T00:06:15Z", "doc_id": "d_4b71a8", "actor": "p.raman", "action": "share", "details": {"with": "t.wierzbicki"}}
{"id": "act-000027", "ts": "2026-09-09T04:58:57Z", "doc_id": "d_4a4511", "actor": "d.cho", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000028", "ts": "2026-09-09T07:58:06Z", "doc_id": "d_546fc4", "actor": "n.varga", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000029", "ts": "2026-09-09T08:24:51Z", "doc_id": "d_b2931f", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000030", "ts": "2026-09-09T09:20:54Z", "doc_id": "d_4ef58a", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000031", "ts": "2026-09-10T10:04:00Z", "doc_id": "d_d89197", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment procure-9 r5 (voluntary, non-frontier)"}}
{"id": "act-000032", "ts": "2026-09-10T11:42:00Z", "doc_id": "d_bad0e0", "actor": "r.okonkwo", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000033", "ts": "2026-09-10T18:31:55Z", "doc_id": "d_e8cd0b", "actor": "p.raman", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000034", "ts": "2026-09-10T19:10:01Z", "doc_id": "d_e9b4d8", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000035", "ts": "2026-09-10T21:59:29Z", "doc_id": "d_d89197", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000036", "ts": "2026-09-11T04:58:48Z", "doc_id": "d_92d51f", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000037", "ts": "2026-09-11T15:26:36Z", "doc_id": "d_f17e59", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000038", "ts": "2026-09-12T00:18:08Z", "doc_id": "d_6ec7e2", "actor": "k.adeyemi", "action": "edit", "details": {"chars": 471}}
{"id": "act-000039", "ts": "2026-09-12T10:04:00Z", "doc_id": "d_43e919", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment scribe-5 b3 (voluntary, non-frontier)"}}
{"id": "act-000040", "ts": "2026-09-12T16:05:54Z", "doc_id": "d_546fc4", "actor": "p.raman", "action": "share", "details": {"with": "n.varga"}}
{"id": "act-000041", "ts": "2026-09-13T08:14:59Z", "doc_id": "d_e2ff61", "actor": "y.okafor", "action": "share", "details": {"with": "j.feld"}}
{"id": "act-000042", "ts": "2026-09-13T10:13:02Z", "doc_id": "d_e2ff61", "actor": "y.okafor", "action": "edit", "details": {"chars": 213}}
{"id": "act-000043", "ts": "2026-09-13T10:19:12Z", "doc_id": "d_92d51f", "actor": "y.okafor", "action": "edit", "details": {"chars": 507}}
{"id": "act-000044", "ts": "2026-09-13T15:24:20Z", "doc_id": "d_e2ff61", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000045", "ts": "2026-09-13T19:20:48Z", "doc_id": "d_e2ff61", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000046", "ts": "2026-09-14T03:13:56Z", "doc_id": "d_6b796b", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000047", "ts": "2026-09-14T08:36:35Z", "doc_id": "d_43e919", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000048", "ts": "2026-09-14T17:59:48Z", "doc_id": "d_6ec7e2", "actor": "m.chen", "action": "edit", "details": {"chars": 753}}
{"id": "act-000049", "ts": "2026-09-14T20:15:58Z", "doc_id": "d_43e919", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000050", "ts": "2026-09-14T20:41:18Z", "doc_id": "d_bad0e0", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000051", "ts": "2026-09-14T22:29:26Z", "doc_id": "d_6b796b", "actor": "l.brandt", "action": "edit", "details": {"chars": 93}}
{"id": "act-000052", "ts": "2026-09-15T04:52:58Z", "doc_id": "d_517058", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000053", "ts": "2026-09-15T08:10:16Z", "doc_id": "d_e2ff61", "actor": "m.chen", "action": "edit", "details": {"chars": 182}}
{"id": "act-000054", "ts": "2026-09-15T19:50:56Z", "doc_id": "d_e9b4d8", "actor": "f.moreau", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000055", "ts": "2026-09-15T20:04:41Z", "doc_id": "d_d89197", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000056", "ts": "2026-09-16T03:14:58Z", "doc_id": "d_4ef58a", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000057", "ts": "2026-09-16T09:56:41Z", "doc_id": "d_a5f944", "actor": "i.duarte", "action": "edit", "details": {"chars": 58}}
{"id": "act-000058", "ts": "2026-09-16T20:31:57Z", "doc_id": "d_bb0e26", "actor": "s.lindqvist", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000059", "ts": "2026-09-16T22:02:24Z", "doc_id": "d_bb0e26", "actor": "f.moreau", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000060", "ts": "2026-09-17T12:10:00Z", "doc_id": "d_d89197", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000061", "ts": "2026-09-18T02:46:01Z", "doc_id": "d_6b796b", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000062", "ts": "2026-09-18T04:59:24Z", "doc_id": "d_df8733", "actor": "g.achterberg", "action": "share", "details": {"with": "r.santos"}}
{"id": "act-000063", "ts": "2026-09-18T07:05:37Z", "doc_id": "d_a5f944", "actor": "m.oyelaran", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000064", "ts": "2026-09-18T09:59:54Z", "doc_id": "d_d6911f", "actor": "s.lindqvist", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000065", "ts": "2026-09-18T10:04:00Z", "doc_id": "d_38090a", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc1)"}}
{"id": "act-000066", "ts": "2026-09-18T14:20:08Z", "doc_id": "d_b3ee6f", "actor": "a.mensah", "action": "edit", "details": {"chars": 254}}
{"id": "act-000067", "ts": "2026-09-18T17:53:13Z", "doc_id": "d_a5f944", "actor": "r.okonkwo", "action": "edit", "details": {"chars": 791}}
{"id": "act-000068", "ts": "2026-09-18T22:14:38Z", "doc_id": "d_b3ee6f", "actor": "r.santos", "action": "edit", "details": {"chars": 607}}
{"id": "act-000069", "ts": "2026-09-18T23:36:55Z", "doc_id": "d_92d51f", "actor": "n.varga", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000070", "ts": "2026-09-19T00:33:59Z", "doc_id": "d_38090a", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000071", "ts": "2026-09-19T00:47:52Z", "doc_id": "d_bb0e26", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000072", "ts": "2026-09-19T03:18:10Z", "doc_id": "d_bb0e26", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000073", "ts": "2026-09-19T05:06:02Z", "doc_id": "d_e8cd0b", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000074", "ts": "2026-09-19T05:43:24Z", "doc_id": "d_b3ee6f", "actor": "f.moreau", "action": "share", "details": {"with": "k.adeyemi"}}
{"id": "act-000075", "ts": "2026-09-19T07:08:13Z", "doc_id": "d_38090a", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000076", "ts": "2026-09-19T09:10:00Z", "doc_id": "d_38090a", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1500}}
{"id": "act-000077", "ts": "2026-09-19T15:15:56Z", "doc_id": "d_f17e59", "actor": "d.cho", "action": "edit", "details": {"chars": 854}}
{"id": "act-000078", "ts": "2026-09-19T18:57:37Z", "doc_id": "d_25accd", "actor": "y.okafor", "action": "edit", "details": {"chars": 226}}
{"id": "act-000079", "ts": "2026-09-19T19:43:09Z", "doc_id": "d_38090a", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000080", "ts": "2026-09-20T02:44:04Z", "doc_id": "d_b3ee6f", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000081", "ts": "2026-09-20T02:50:50Z", "doc_id": "d_517058", "actor": "f.moreau", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000082", "ts": "2026-09-20T03:27:37Z", "doc_id": "d_4b71a8", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000083", "ts": "2026-09-20T07:14:03Z", "doc_id": "d_c5fba0", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000084", "ts": "2026-09-20T13:13:20Z", "doc_id": "d_38090a", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000085", "ts": "2026-09-20T15:03:33Z", "doc_id": "d_25accd", "actor": "e.novak", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000086", "ts": "2026-09-20T16:30:00Z", "doc_id": "d_38090a", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000087", "ts": "2026-09-20T16:30:27Z", "doc_id": "d_92d51f", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000088", "ts": "2026-09-20T19:32:54Z", "doc_id": "d_b3ee6f", "actor": "y.okafor", "action": "share", "details": {"with": "l.brandt"}}
{"id": "act-000089", "ts": "2026-09-20T20:31:51Z", "doc_id": "d_848967", "actor": "a.bhatt", "action": "share", "details": {"with": "i.duarte"}}
{"id": "act-000090", "ts": "2026-09-20T21:57:19Z", "doc_id": "d_4a4511", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000091", "ts": "2026-09-21T01:14:16Z", "doc_id": "d_6b796b", "actor": "k.adeyemi", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000092", "ts": "2026-09-21T04:10:57Z", "doc_id": "d_e9b4d8", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000093", "ts": "2026-09-21T07:00:56Z", "doc_id": "d_b3ee6f", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000094", "ts": "2026-09-21T13:50:41Z", "doc_id": "d_e9b4d8", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000095", "ts": "2026-09-21T16:43:20Z", "doc_id": "d_d44c92", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000096", "ts": "2026-09-22T03:51:50Z", "doc_id": "d_d44c92", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000097", "ts": "2026-09-22T07:14:48Z", "doc_id": "d_43e919", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000098", "ts": "2026-09-22T10:04:00Z", "doc_id": "d_d86d71", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc2)"}}
{"id": "act-000099", "ts": "2026-09-23T09:13:58Z", "doc_id": "d_517058", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000100", "ts": "2026-09-23T14:30:00Z", "doc_id": "d_d86d71", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2300}}
{"id": "act-000101", "ts": "2026-09-23T16:03:32Z", "doc_id": "d_6ec7e2", "actor": "t.wierzbicki", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000102", "ts": "2026-09-23T17:50:46Z", "doc_id": "d_546fc4", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000103", "ts": "2026-09-23T19:31:59Z", "doc_id": "d_cc1acb", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000104", "ts": "2026-09-23T21:50:30Z", "doc_id": "d_e2ff61", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000105", "ts": "2026-09-24T01:09:15Z", "doc_id": "d_d86d71", "actor": "i.duarte", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000106", "ts": "2026-09-24T02:55:20Z", "doc_id": "d_d89197", "actor": "s.lindqvist", "action": "share", "details": {"with": "y.okafor"}}
{"id": "act-000107", "ts": "2026-09-24T04:12:55Z", "doc_id": "d_d86d71", "actor": "j.feld", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000108", "ts": "2026-09-24T06:16:59Z", "doc_id": "d_d86d71", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000109", "ts": "2026-09-24T07:24:36Z", "doc_id": "d_8e22f5", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000110", "ts": "2026-09-24T09:13:33Z", "doc_id": "d_e2ff61", "actor": "h.tanaka", "action": "edit", "details": {"chars": 383}}
{"id": "act-000111", "ts": "2026-09-24T12:11:27Z", "doc_id": "d_d44c92", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000112", "ts": "2026-09-24T14:25:29Z", "doc_id": "d_92d51f", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000113", "ts": "2026-09-24T14:59:24Z", "doc_id": "d_79fa91", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000114", "ts": "2026-09-24T19:20:47Z", "doc_id": "d_848967", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000115", "ts": "2026-09-24T21:54:41Z", "doc_id": "d_38090a", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000116", "ts": "2026-09-25T04:45:34Z", "doc_id": "d_4b71a8", "actor": "i.duarte", "action": "edit", "details": {"chars": 792}}
{"id": "act-000117", "ts": "2026-09-25T05:57:27Z", "doc_id": "d_79fa91", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000118", "ts": "2026-09-25T12:10:12Z", "doc_id": "d_25accd", "actor": "t.wierzbicki", "action": "edit", "details": {"chars": 812}}
{"id": "act-000119", "ts": "2026-09-25T12:23:29Z", "doc_id": "d_8e22f5", "actor": "r.santos", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000120", "ts": "2026-09-25T13:36:29Z", "doc_id": "d_8e22f5", "actor": "p.raman", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000121", "ts": "2026-09-25T14:30:23Z", "doc_id": "d_d86d71", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000122", "ts": "2026-09-25T16:30:00Z", "doc_id": "d_d86d71", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 400}}
{"id": "act-000123", "ts": "2026-09-25T18:46:38Z", "doc_id": "d_79fa91", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000124", "ts": "2026-09-26T01:14:45Z", "doc_id": "d_6ec7e2", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000125", "ts": "2026-09-26T03:01:17Z", "doc_id": "d_79fa91", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000126", "ts": "2026-09-26T05:41:48Z", "doc_id": "d_e8cd0b", "actor": "a.bhatt", "action": "edit", "details": {"chars": 436}}
{"id": "act-000127", "ts": "2026-09-26T06:59:53Z", "doc_id": "d_a5f944", "actor": "p.raman", "action": "edit", "details": {"chars": 635}}
{"id": "act-000128", "ts": "2026-09-26T09:47:57Z", "doc_id": "d_d86d71", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000129", "ts": "2026-09-26T13:18:32Z", "doc_id": "d_d86d71", "actor": "s.lindqvist", "action": "share", "details": {"with": "m.oyelaran"}}
{"id": "act-000130", "ts": "2026-09-26T17:00:52Z", "doc_id": "d_df8733", "actor": "r.santos", "action": "edit", "details": {"chars": 33}}
{"id": "act-000131", "ts": "2026-09-27T00:01:35Z", "doc_id": "d_d86d71", "actor": "k.adeyemi", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000132", "ts": "2026-09-27T01:14:53Z", "doc_id": "d_2d23a3", "actor": "s.lindqvist", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000133", "ts": "2026-09-27T03:05:16Z", "doc_id": "d_c5fba0", "actor": "o.haddad", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000134", "ts": "2026-09-27T03:34:09Z", "doc_id": "d_cc1acb", "actor": "i.duarte", "action": "share", "details": {"with": "o.haddad"}}
{"id": "act-000135", "ts": "2026-09-27T04:17:57Z", "doc_id": "d_4b71a8", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000136", "ts": "2026-09-27T13:38:46Z", "doc_id": "d_43e919", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000137", "ts": "2026-09-27T15:56:47Z", "doc_id": "d_517058", "actor": "m.oyelaran", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000138", "ts": "2026-09-27T18:17:01Z", "doc_id": "d_a5f944", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 588}}
{"id": "act-000139", "ts": "2026-09-27T18:35:51Z", "doc_id": "d_848967", "actor": "p.raman", "action": "edit", "details": {"chars": 282}}
{"id": "act-000140", "ts": "2026-09-27T21:33:50Z", "doc_id": "d_6b796b", "actor": "k.adeyemi", "action": "edit", "details": {"chars": 280}}
{"id": "act-000141", "ts": "2026-09-27T21:57:47Z", "doc_id": "d_79fa91", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 606}}
{"id": "act-000142", "ts": "2026-09-28T00:23:36Z", "doc_id": "d_79fa91", "actor": "t.wierzbicki", "action": "edit", "details": {"chars": 485}}
{"id": "act-000143", "ts": "2026-09-28T01:08:34Z", "doc_id": "d_b3ee6f", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000144", "ts": "2026-09-28T09:30:00Z", "doc_id": "d_d86d71", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000145", "ts": "2026-09-28T10:44:25Z", "doc_id": "d_d89197", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000146", "ts": "2026-09-28T12:00:38Z", "doc_id": "d_bb0e26", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000147", "ts": "2026-09-28T13:54:28Z", "doc_id": "d_d6911f", "actor": "i.duarte", "action": "share", "details": {"with": "c.ferreira"}}
{"id": "act-000148", "ts": "2026-09-28T18:02:53Z", "doc_id": "d_bb0e26", "actor": "b.osei", "action": "edit", "details": {"chars": 243}}
{"id": "act-000149", "ts": "2026-09-28T18:50:43Z", "doc_id": "d_38090a", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000150", "ts": "2026-09-29T00:05:10Z", "doc_id": "d_79fa91", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000151", "ts": "2026-09-29T17:24:58Z", "doc_id": "d_546fc4", "actor": "c.ferreira", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000152", "ts": "2026-09-29T18:44:48Z", "doc_id": "d_3f613a", "actor": "i.duarte", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000153", "ts": "2026-09-29T20:29:36Z", "doc_id": "d_bad0e0", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000154", "ts": "2026-09-29T22:23:56Z", "doc_id": "d_79fa91", "actor": "e.novak", "action": "edit", "details": {"chars": 884}}
{"id": "act-000155", "ts": "2026-09-29T23:57:24Z", "doc_id": "d_d89197", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000156", "ts": "2026-09-30T00:27:05Z", "doc_id": "d_517058", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000157", "ts": "2026-09-30T06:28:26Z", "doc_id": "d_848967", "actor": "o.haddad", "action": "edit", "details": {"chars": 273}}
{"id": "act-000158", "ts": "2026-09-30T08:02:32Z", "doc_id": "d_d6911f", "actor": "o.haddad", "action": "edit", "details": {"chars": 844}}
{"id": "act-000159", "ts": "2026-09-30T17:05:47Z", "doc_id": "d_4ef58a", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000160", "ts": "2026-09-30T20:51:29Z", "doc_id": "d_3f613a", "actor": "b.osei", "action": "edit", "details": {"chars": 748}}
{"id": "act-000161", "ts": "2026-09-30T22:07:32Z", "doc_id": "d_13e652", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000162", "ts": "2026-09-30T22:10:15Z", "doc_id": "d_b2931f", "actor": "h.tanaka", "action": "edit", "details": {"chars": 484}}
{"id": "act-000163", "ts": "2026-10-01T22:41:40Z", "doc_id": "d_3f613a", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000164", "ts": "2026-10-01T23:16:10Z", "doc_id": "d_13e652", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000165", "ts": "2026-10-02T00:26:26Z", "doc_id": "d_b3ee6f", "actor": "p.raman", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000166", "ts": "2026-10-02T01:47:01Z", "doc_id": "d_1aba98", "actor": "i.duarte", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000167", "ts": "2026-10-02T05:48:48Z", "doc_id": "d_3f613a", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000168", "ts": "2026-10-02T07:15:50Z", "doc_id": "d_546fc4", "actor": "n.varga", "action": "share", "details": {"with": "o.haddad"}}
{"id": "act-000169", "ts": "2026-10-02T11:32:42Z", "doc_id": "d_d44c92", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000170", "ts": "2026-10-02T16:11:47Z", "doc_id": "d_1aba98", "actor": "a.mensah", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000171", "ts": "2026-10-02T19:29:04Z", "doc_id": "d_d86d71", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000172", "ts": "2026-10-03T01:01:20Z", "doc_id": "d_546fc4", "actor": "e.novak", "action": "share", "details": {"with": "e.novak"}}
{"id": "act-000173", "ts": "2026-10-03T09:18:16Z", "doc_id": "d_e9b4d8", "actor": "c.ferreira", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000174", "ts": "2026-10-03T09:23:30Z", "doc_id": "d_e9b4d8", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000175", "ts": "2026-10-03T14:44:05Z", "doc_id": "d_6ec7e2", "actor": "f.moreau", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000176", "ts": "2026-10-03T23:43:58Z", "doc_id": "d_6b796b", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000177", "ts": "2026-10-04T01:08:14Z", "doc_id": "d_3f613a", "actor": "h.tanaka", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000178", "ts": "2026-10-04T08:05:58Z", "doc_id": "d_1aba98", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000179", "ts": "2026-10-04T10:04:00Z", "doc_id": "d_965048", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 4"}}
{"id": "act-000180", "ts": "2026-10-04T11:38:56Z", "doc_id": "d_79fa91", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000181", "ts": "2026-10-04T13:39:05Z", "doc_id": "d_79fa91", "actor": "y.okafor", "action": "share", "details": {"with": "i.duarte"}}
{"id": "act-000182", "ts": "2026-10-04T16:24:08Z", "doc_id": "d_4a4511", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000183", "ts": "2026-10-04T19:18:56Z", "doc_id": "d_1aba98", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000184", "ts": "2026-10-05T10:22:20Z", "doc_id": "d_d44c92", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000185", "ts": "2026-10-05T12:08:32Z", "doc_id": "d_965048", "actor": "s.lindqvist", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000186", "ts": "2026-10-05T16:14:26Z", "doc_id": "d_38090a", "actor": "o.haddad", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000187", "ts": "2026-10-06T01:01:12Z", "doc_id": "d_6b796b", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000188", "ts": "2026-10-06T07:45:36Z", "doc_id": "d_b3ee6f", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000189", "ts": "2026-10-06T10:02:29Z", "doc_id": "d_8e22f5", "actor": "i.duarte", "action": "edit", "details": {"chars": 152}}
{"id": "act-000190", "ts": "2026-10-06T18:27:57Z", "doc_id": "d_6ec7e2", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000191", "ts": "2026-10-07T03:55:40Z", "doc_id": "d_df8733", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000192", "ts": "2026-10-07T08:21:44Z", "doc_id": "d_bad0e0", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000193", "ts": "2026-10-07T09:16:32Z", "doc_id": "d_965048", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000194", "ts": "2026-10-07T11:20:37Z", "doc_id": "d_a5f944", "actor": "r.okonkwo", "action": "edit", "details": {"chars": 441}}
{"id": "act-000195", "ts": "2026-10-07T12:58:10Z", "doc_id": "d_965048", "actor": "s.lindqvist", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000196", "ts": "2026-10-07T20:55:51Z", "doc_id": "d_546fc4", "actor": "d.cho", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000197", "ts": "2026-10-07T21:58:27Z", "doc_id": "d_965048", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000198", "ts": "2026-10-07T23:14:31Z", "doc_id": "d_bad0e0", "actor": "a.mensah", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000199", "ts": "2026-10-08T02:27:15Z", "doc_id": "d_546fc4", "actor": "f.moreau", "action": "share", "details": {"with": "m.chen"}}
{"id": "act-000200", "ts": "2026-10-08T05:51:40Z", "doc_id": "d_13e652", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000201", "ts": "2026-10-08T14:15:35Z", "doc_id": "d_38090a", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000202", "ts": "2026-10-08T19:30:48Z", "doc_id": "d_8e22f5", "actor": "y.okafor", "action": "edit", "details": {"chars": 466}}
{"id": "act-000203", "ts": "2026-10-08T19:35:43Z", "doc_id": "d_517058", "actor": "e.novak", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000204", "ts": "2026-10-09T07:52:45Z", "doc_id": "d_92d51f", "actor": "h.tanaka", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000205", "ts": "2026-10-09T11:47:30Z", "doc_id": "d_c5fba0", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000206", "ts": "2026-10-09T14:59:03Z", "doc_id": "d_6b796b", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000207", "ts": "2026-10-09T21:49:32Z", "doc_id": "d_e8cd0b", "actor": "n.varga", "action": "share", "details": {"with": "o.haddad"}}
{"id": "act-000208", "ts": "2026-10-09T23:49:11Z", "doc_id": "d_e2ff61", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000209", "ts": "2026-10-10T00:39:58Z", "doc_id": "d_79fa91", "actor": "e.novak", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000210", "ts": "2026-10-10T08:41:49Z", "doc_id": "d_2d23a3", "actor": "t.wierzbicki", "action": "share", "details": {"with": "s.lindqvist"}}
{"id": "act-000211", "ts": "2026-10-10T13:07:09Z", "doc_id": "d_6b796b", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000212", "ts": "2026-10-10T14:08:35Z", "doc_id": "d_6ec7e2", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000213", "ts": "2026-10-10T17:36:10Z", "doc_id": "d_848967", "actor": "a.bhatt", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000214", "ts": "2026-10-10T19:57:13Z", "doc_id": "d_f17e59", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000215", "ts": "2026-10-11T09:13:10Z", "doc_id": "d_43e919", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000216", "ts": "2026-10-11T10:05:43Z", "doc_id": "d_546fc4", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000217", "ts": "2026-10-11T22:27:32Z", "doc_id": "d_d86d71", "actor": "t.wierzbicki", "action": "view", "details": {}}

==== telemetry/sessions_forge-assist_2026-W39.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_d6f1b73aa8,2026-09-21T03:12:03Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,default,atlas9-b1,14ea9c9e8a83,3,4,180
s_76d69e2368,2026-09-21T06:54:35Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,3,1,82
s_db5a846a08,2026-09-21T07:14:32Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,default,atlas9-b1,14ea9c9e8a83,4,3,171
s_37f58e0ea4,2026-09-21T07:50:56Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,default,atlas9-b1,14ea9c9e8a83,5,4,693
s_bcf30e2f8a,2026-09-21T08:17:00Z,forge-assist,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,5,11,227
s_d9a849b8ee,2026-09-21T08:18:12Z,forge-assist,web,u_e097a4,-,default,atlas9-b1,14ea9c9e8a83,1,0,135
s_84f5930dc5,2026-09-21T08:39:25Z,forge-assist,ide-plugin,svc-ide-gw,u_c11a27,default,atlas9-b1,14ea9c9e8a83,16,6,404
s_60c8d047a8,2026-09-21T08:45:45Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,7,3,184
s_83cc7a22c4,2026-09-21T08:51:32Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,2,3,93
s_56507a59c7,2026-09-21T08:55:48Z,forge-assist,ide-plugin,svc-ide-gw,u_4dfa3b,default,atlas9-b1,14ea9c9e8a83,2,1,142
s_d04d22b0a1,2026-09-21T09:10:40Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,10,10,933
s_c3efb6b6f2,2026-09-21T09:11:22Z,forge-assist,ide-plugin,svc-ide-gw,u_ea1a3f,default,atlas9-b1,14ea9c9e8a83,11,7,743
s_1e8077cd90,2026-09-21T09:21:39Z,forge-assist,web,u_a87cb3,-,default,atlas9-b1,14ea9c9e8a83,4,8,438
s_d2bbfd1b89,2026-09-21T09:24:13Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,4,2,181
s_a006bc9ed5,2026-09-21T09:31:06Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,6,2,519
s_a008157b67,2026-09-21T09:32:27Z,forge-assist,ide-plugin,svc-ide-gw,u_6ac834,default,atlas9-b1,14ea9c9e8a83,11,11,788
s_8841ff9e0e,2026-09-21T09:44:37Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,2,1,109
s_4ae6a74ad0,2026-09-21T09:53:35Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,7,3,262
s_0d42e341e9,2026-09-21T09:55:31Z,forge-assist,web,u_49bccf,-,default,atlas9-b1,14ea9c9e8a83,9,21,482
s_e2ad789c50,2026-09-21T09:55:54Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,default,atlas9-b1,14ea9c9e8a83,1,1,124
s_9c9a513c87,2026-09-21T10:02:40Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,3,5,372
s_478464a01b,2026-09-21T10:09:01Z,forge-assist,ide-plugin,svc-ide-gw,u_e597e6,default,atlas9-b1,14ea9c9e8a83,8,5,561
s_0beac68a92,2026-09-21T10:10:40Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,4,2,110
s_fb5c8fd973,2026-09-21T10:11:27Z,forge-assist,cli,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,10,8,300
s_602be78884,2026-09-21T10:14:04Z,forge-assist,web,u_9a2880,-,default,atlas9-b1,14ea9c9e8a83,13,26,764
s_9c020e5cd0,2026-09-21T10:17:41Z,forge-assist,ide-plugin,svc-ide-gw,u_186b49,default,atlas9-b1,14ea9c9e8a83,4,4,119
s_40f633d449,2026-09-21T10:38:43Z,forge-assist,ide-plugin,svc-ide-gw,u_79b639,default,atlas9-b1,14ea9c9e8a83,4,5,495
s_4627dac564,2026-09-21T10:39:07Z,forge-assist,ide-plugin,svc-ide-gw,u_79b639,default,atlas9-b1,14ea9c9e8a83,3,4,295
s_3093ad3f27,2026-09-21T10:43:06Z,forge-assist,ide-plugin,svc-ide-gw,u_7fc334,default,atlas9-b1,14ea9c9e8a83,5,7,597
s_8cf44b4f77,2026-09-21T11:07:14Z,forge-assist,ide-plugin,svc-ide-gw,u_a87cb3,default,atlas9-b1,14ea9c9e8a83,9,4,1156
s_c581ce87a7,2026-09-21T11:18:48Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,9,12,268
s_31eeaffab9,2026-09-21T11:22:39Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,canary-b2,atlas9-b2,3b5a825347e6,3,1,312
s_4d636c66f7,2026-09-21T11:29:49Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,34,80,1800
s_d886d8ad3a,2026-09-21T11:35:08Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,1,1,121
s_2a8f415c1b,2026-09-21T11:36:02Z,forge-assist,ide-plugin,svc-ide-gw,u_33ba39,default,atlas9-b1,14ea9c9e8a83,1,2,137
s_31123fad1f,2026-09-21T11:36:02Z,forge-assist,ide-plugin,svc-ide-gw,u_186b49,default,atlas9-b1,14ea9c9e8a83,3,2,75
s_21f2dc1298,2026-09-21T11:38:29Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,4,5,209
s_9a04b407a6,2026-09-21T11:41:20Z,forge-assist,ide-plugin,svc-ide-gw,u_33ba39,default,atlas9-b1,14ea9c9e8a83,3,2,251
s_058013781c,2026-09-21T11:47:26Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,8,5,1103
s_b6db7cd57b,2026-09-21T11:50:45Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,12,11,1553
s_8e51cee569,2026-09-21T11:52:04Z,forge-assist,cli,u_dbd4bf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,6,10,507
s_b53b3bef8f,2026-09-21T11:54:47Z,forge-assist,ide-plugin,svc-ide-gw,u_c279c8,default,atlas9-b1,14ea9c9e8a83,2,1,149
s_a3c7f63d16,2026-09-21T11:56:13Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,2,0,56
s_224d15ede6,2026-09-21T11:59:22Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,6,3,712
s_caf5d308f0,2026-09-21T12:07:46Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,2,1,77
s_50f66a480c,2026-09-21T12:16:11Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,6,2,599
s_8404ba483c,2026-09-21T12:21:02Z,forge-assist,web,u_e3e088,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,7,3,931
s_c516d200b1,2026-09-21T12:22:20Z,forge-assist,ide-plugin,svc-ide-gw,u_032536,default,atlas9-b1,14ea9c9e8a83,8,9,350
s_4e89aa0077,2026-09-21T12:26:04Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,15,15,1301
s_ca5bdc84bc,2026-09-21T12:29:16Z,forge-assist,ide-plugin,svc-ide-gw,u_c709ef,default,atlas9-b1,14ea9c9e8a83,2,0,278
s_af9d324ce6,2026-09-21T12:33:41Z,forge-assist,ide-plugin,svc-ide-gw,u_0482e3,default,atlas9-b1,14ea9c9e8a83,6,3,248
s_9e17403796,2026-09-21T12:34:19Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,5,10,271
s_431d6fe2f4,2026-09-21T12:36:21Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,1,0,95
s_0a270d0f67,2026-09-21T12:40:47Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,3,5,246
s_ca0cc7f5d4,2026-09-21T12:41:37Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,21,18,2271
s_c7498a23ba,2026-09-21T12:42:11Z,forge-assist,cli,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,6,6,325
s_6a27c9ab25,2026-09-21T12:47:37Z,forge-assist,web,u_6b17ee,-,default,atlas9-b1,14ea9c9e8a83,2,1,201
s_3e3810df02,2026-09-21T12:50:29Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,12,13,1031
s_339aaac082,2026-09-21T12:50:40Z,forge-assist,web,u_5deb89,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,3,388
s_6bbef56d05,2026-09-21T12:53:11Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,3,165
s_0c92acd7c7,2026-09-21T13:05:17Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,4,1,416
s_5cb732f83f,2026-09-21T13:09:09Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,6,14,457
s_863bd6417f,2026-09-21T13:09:24Z,forge-assist,ide-plugin,svc-ide-gw,u_169399,default,atlas9-b1,14ea9c9e8a83,8,11,735
s_6a8ee85b64,2026-09-21T13:09:54Z,forge-assist,web,u_6b17ee,-,default,atlas9-b1,14ea9c9e8a83,3,4,297
s_d026ce5d0d,2026-09-21T13:11:25Z,forge-assist,ide-plugin,svc-ide-gw,u_169399,default,atlas9-b1,14ea9c9e8a83,5,6,591
s_80fede1893,2026-09-21T13:15:16Z,forge-assist,ide-plugin,svc-ide-gw,u_9a2880,default,atlas9-b1,14ea9c9e8a83,2,3,252
s_c8dc44966c,2026-09-21T13:16:22Z,forge-assist,web,u_d7831b,-,default,atlas9-b1,14ea9c9e8a83,15,23,1422
s_1afca7f396,2026-09-21T13:17:40Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,2,2,234
s_97916e8fc5,2026-09-21T13:19:08Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,2,1,166
s_f10d5652e5,2026-09-21T13:21:45Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,5,9,438
s_0a70d15d7d,2026-09-21T13:23:13Z,forge-assist,ide-plugin,svc-ide-gw,u_c93a61,default,atlas9-b1,14ea9c9e8a83,6,8,460
s_2d18e2efde,2026-09-21T13:27:24Z,forge-assist,ide-plugin,svc-ide-gw,u_91a4b3,default,atlas9-b1,14ea9c9e8a83,3,0,276
s_52b3bf02f6,2026-09-21T13:29:58Z,forge-assist,web,u_41489c,-,default,atlas9-b1,14ea9c9e8a83,10,7,1380
s_6c4e7092f8,2026-09-21T13:31:02Z,forge-assist,ide-plugin,svc-ide-gw,u_69c0e7,default,atlas9-b1,14ea9c9e8a83,3,1,258
s_23be8daeee,2026-09-21T13:39:10Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,5,7,152
s_2d4c8a9d99,2026-09-21T13:40:03Z,forge-assist,ide-plugin,svc-ide-gw,u_b52ca1,default,atlas9-b1,14ea9c9e8a83,6,10,187
s_797c4a0b97,2026-09-21T13:40:29Z,forge-assist,ide-plugin,svc-ide-gw,u_41489c,default,atlas9-b1,14ea9c9e8a83,3,4,342
s_cfe9876957,2026-09-21T13:41:34Z,forge-assist,ide-plugin,svc-ide-gw,u_0482e3,default,atlas9-b1,14ea9c9e8a83,14,32,529
s_928b90a1d9,2026-09-21T13:44:18Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,30,9,4184
s_05e674a66b,2026-09-21T13:44:37Z,forge-assist,web,u_d7fbd3,-,default,atlas9-b1,14ea9c9e8a83,22,45,2392
s_64933d4cc9,2026-09-21T13:50:55Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,4,7,165
s_0e9d71942b,2026-09-21T13:52:28Z,forge-assist,ide-plugin,svc-ide-gw,u_6ac834,default,atlas9-b1,14ea9c9e8a83,5,1,586
s_bc0d7a0f5b,2026-09-21T13:52:41Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,1,0,125
s_5851e8fb12,2026-09-21T13:58:21Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,4,9,103
s_1ef7543258,2026-09-21T13:59:46Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,18,38,1168
s_efd4fd797d,2026-09-21T14:00:05Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,1,1,111
s_135abbf296,2026-09-21T14:03:04Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,4,6,380
s_71ca84d42a,2026-09-21T14:04:19Z,forge-assist,web,u_ae6810,-,default,atlas9-b1,14ea9c9e8a83,7,9,412
s_c907a7f8e4,2026-09-21T14:08:28Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,8,18,737
s_bc9f8d6f26,2026-09-21T14:10:55Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,6,259
s_6e72f69bef,2026-09-21T14:14:29Z,forge-assist,ide-plugin,svc-ide-gw,u_79b639,default,atlas9-b1,14ea9c9e8a83,12,18,839
s_bcf57e54c6,2026-09-21T14:14:37Z,forge-assist,web,u_bfd598,-,default,atlas9-b1,14ea9c9e8a83,8,12,1058
s_d124af0f52,2026-09-21T14:14:46Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,5,6,529
s_e5b5895dbc,2026-09-21T14:16:10Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,10,446
s_ac1ca2f285,2026-09-21T14:18:01Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,4,6,311
s_06821ad681,2026-09-21T14:21:56Z,forge-assist,cli,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,3,1,120
s_45994cd5cb,2026-09-21T14:27:56Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,6,11,431
s_55fd3b8ee8,2026-09-21T14:41:30Z,forge-assist,ide-plugin,svc-ide-gw,u_33ba39,default,atlas9-b1,14ea9c9e8a83,8,11,400
s_83651bfcb3,2026-09-21T14:48:47Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,2,4,188
s_8a225a4536,2026-09-21T14:49:17Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,1,1,101
s_c5401cac5c,2026-09-21T14:52:14Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,11,20,1230
s_d4e4c7b631,2026-09-21T15:08:22Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,2,1,274
s_13132b0395,2026-09-21T15:09:57Z,forge-assist,ide-plugin,svc-ide-gw,u_aee55b,default,atlas9-b1,14ea9c9e8a83,18,18,1156
s_6edb79dc8b,2026-09-21T15:18:23Z,forge-assist,ide-plugin,svc-ide-gw,u_8c5624,default,atlas9-b1,14ea9c9e8a83,2,4,93
s_3d89409b63,2026-09-21T15:19:40Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,4,8,203
s_e2fabad25f,2026-09-21T15:23:54Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,2,0,128
s_15622b6bfc,2026-09-21T15:29:18Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,9,15,886
s_5b4e191cb9,2026-09-21T15:31:58Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,1,1,113
s_db649cfd84,2026-09-21T15:36:16Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,14,34,1171
s_ea5ed6ad3f,2026-09-21T15:36:18Z,forge-assist,ide-plugin,svc-ide-gw,u_9da5a6,default,atlas9-b1,14ea9c9e8a83,11,20,1105
s_dba2c193b3,2026-09-21T15:44:45Z,forge-assist,cli,u_b52ca1,-,default,atlas9-b1,14ea9c9e8a83,2,1,75
s_8665fb694f,2026-09-21T15:49:45Z,forge-assist,web,u_bfd598,-,default,atlas9-b1,14ea9c9e8a83,5,8,202
s_4d8958ba70,2026-09-21T15:50:46Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,3,6,257
s_cb82caadb6,2026-09-21T15:53:22Z,forge-assist,cli,u_bd23a8,-,default,atlas9-b1,14ea9c9e8a83,4,5,467
s_41afbcf42f,2026-09-21T15:54:24Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,5,8,275
s_5880739006,2026-09-21T16:00:50Z,forge-assist,ide-plugin,svc-ide-gw,u_69c0e7,default,atlas9-b1,14ea9c9e8a83,6,6,525
s_8bf938be7a,2026-09-21T16:01:44Z,forge-assist,web,u_f356cd,-,default,atlas9-b1,14ea9c9e8a83,3,7,161
s_d3e53994bb,2026-09-21T16:04:19Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,10,5,382
s_3572164b13,2026-09-21T16:06:27Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,2,2,244
s_3c9714ee4c,2026-09-21T16:07:16Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,0,92
s_37299429b6,2026-09-21T16:17:57Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,10,23,1256
s_9e79e68076,2026-09-21T16:26:24Z,forge-assist,ide-plugin,svc-ide-gw,u_43c381,default,atlas9-b1,14ea9c9e8a83,5,9,322
s_3de5180add,2026-09-21T16:29:39Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,2,4,226
s_b3b6511ea5,2026-09-21T16:32:14Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,4,2,477
s_9a276f0cf6,2026-09-21T16:45:55Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,4,4,203
s_af41a4c389,2026-09-21T16:56:32Z,forge-assist,web,u_41489c,-,default,atlas9-b1,14ea9c9e8a83,4,4,248
s_291a96d9b1,2026-09-21T17:01:03Z,forge-assist,ide-plugin,svc-ide-gw,u_4dfa3b,default,atlas9-b1,14ea9c9e8a83,4,2,305
s_3c159f21fe,2026-09-21T17:04:47Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,10,14,991
s_3d614683b0,2026-09-21T17:06:42Z,forge-assist,ide-plugin,svc-ide-gw,u_954e16,default,atlas9-b1,14ea9c9e8a83,2,1,113
s_9471ab1019,2026-09-21T17:14:19Z,forge-assist,web,u_84025d,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,6,419
s_813f3561ba,2026-09-21T17:14:44Z,forge-assist,ide-plugin,svc-ide-gw,u_4744d8,default,atlas9-b1,14ea9c9e8a83,3,6,328
s_e9db3d1e12,2026-09-21T17:17:02Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,6,4,153
s_20a2c1ffe7,2026-09-21T17:17:04Z,forge-assist,web,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,20,41,2366
s_5281fb6fed,2026-09-21T17:19:35Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,6,450
s_2b4246108a,2026-09-21T17:27:28Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,27,58,3190
s_c66eba5c64,2026-09-21T17:35:41Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,2,3,224
s_a94f4dc99d,2026-09-21T17:37:13Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,2,2,247
s_d1ce2279bc,2026-09-21T17:39:07Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,7,17,220
s_cdcb417fe8,2026-09-21T17:41:49Z,forge-assist,ide-plugin,svc-ide-gw,u_09058e,default,atlas9-b1,14ea9c9e8a83,2,0,126
s_2c583fbdbf,2026-09-21T18:03:43Z,forge-assist,ide-plugin,svc-ide-gw,u_f783f0,default,atlas9-b1,14ea9c9e8a83,2,4,177
s_b8bc7ace20,2026-09-21T18:04:53Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,6,288
s_a6ee7f5800,2026-09-21T18:42:05Z,forge-assist,web,u_c709ef,-,default,atlas9-b1,14ea9c9e8a83,11,10,906
s_870225de26,2026-09-21T18:48:07Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,1,116
s_73cc1a1677,2026-09-21T18:49:31Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,4,3,391
s_1302fe6ccb,2026-09-21T18:59:12Z,forge-assist,ide-plugin,svc-ide-gw,u_4744d8,default,atlas9-b1,14ea9c9e8a83,4,6,138
s_537f4fb7c4,2026-09-21T19:07:38Z,forge-assist,web,u_169399,-,default,atlas9-b1,14ea9c9e8a83,8,6,669
s_5885a148cf,2026-09-21T19:22:07Z,forge-assist,ide-plugin,svc-ide-gw,u_b9b083,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,0,272
s_4c848aea93,2026-09-21T19:35:09Z,forge-assist,web,u_1ccd31,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,10,4,1116
s_c4ab201eee,2026-09-21T19:39:21Z,forge-assist,ide-plugin,svc-ide-gw,u_d4854b,default,atlas9-b1,14ea9c9e8a83,2,1,209
s_2351b09ff0,2026-09-21T19:46:21Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,5,5,238
s_6decb9240e,2026-09-21T21:53:00Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,5,3,294
s_3e022e270e,2026-09-22T05:20:15Z,forge-assist,ide-plugin,svc-ide-gw,u_8c5624,default,atlas9-b1,14ea9c9e8a83,2,4,73
s_5354579fa7,2026-09-22T05:30:11Z,forge-assist,ide-plugin,svc-ide-gw,u_c93a61,default,atlas9-b1,14ea9c9e8a83,3,1,300
s_5aafd48f4a,2026-09-22T05:48:43Z,forge-assist,ide-plugin,svc-ide-gw,u_66b340,default,atlas9-b1,14ea9c9e8a83,6,8,806
s_8c5da91961,2026-09-22T06:21:40Z,forge-assist,cli,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,7,5,288
s_78239f0901,2026-09-22T06:28:20Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,4,2,100
s_5acec57458,2026-09-22T06:53:18Z,forge-assist,ide-plugin,svc-ide-gw,u_fe8a3f,default,atlas9-b1,14ea9c9e8a83,11,20,344
s_df063dc874,2026-09-22T08:09:10Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,2,3,116
s_672eb73066,2026-09-22T09:04:48Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,1,0,66
s_d36fde9dca,2026-09-22T09:09:22Z,forge-assist,ide-plugin,svc-ide-gw,u_49bccf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,3,82
s_0b938bae1c,2026-09-22T09:11:43Z,forge-assist,web,u_f783f0,-,default,atlas9-b1,14ea9c9e8a83,8,9,204
s_21da2bb3d6,2026-09-22T09:17:10Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,2,2,80
s_90d0e87882,2026-09-22T09:38:28Z,forge-assist,ide-plugin,svc-ide-gw,u_9da5a6,default,atlas9-b1,14ea9c9e8a83,10,22,1396
s_2e2cdd9288,2026-09-22T09:38:34Z,forge-assist,ide-plugin,svc-ide-gw,u_ff7d8b,default,atlas9-b1,14ea9c9e8a83,1,0,112
s_5d03701124,2026-09-22T09:58:12Z,forge-assist,ide-plugin,svc-ide-gw,u_fe8a3f,default,atlas9-b1,14ea9c9e8a83,4,6,538
s_87bcaf44c0,2026-09-22T10:11:01Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,6,103
s_d8daa9807c,2026-09-22T10:11:51Z,forge-assist,web,u_7fc334,-,default,atlas9-b1,14ea9c9e8a83,6,14,464
s_11a2aa3058,2026-09-22T10:19:27Z,forge-assist,web,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,1,2,84
s_83c8f5cce5,2026-09-22T10:33:16Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,15,26,776
s_2d3d740168,2026-09-22T10:36:32Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,14,31,715
s_243f75070c,2026-09-22T10:37:44Z,forge-assist,web,u_dd04a1,-,default,atlas9-b1,14ea9c9e8a83,13,8,1258
s_3ce26c04eb,2026-09-22T10:42:43Z,forge-assist,ide-plugin,svc-ide-gw,u_4dfa3b,default,atlas9-b1,14ea9c9e8a83,3,2,210
s_411653ba2d,2026-09-22T10:49:12Z,forge-assist,web,u_d61c7f,-,default,atlas9-b1,14ea9c9e8a83,2,3,164
s_65b4ffd057,2026-09-22T10:52:12Z,forge-assist,ide-plugin,svc-ide-gw,u_5a41bb,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,10,14,1305
s_e9344717fc,2026-09-22T10:55:02Z,forge-assist,ide-plugin,svc-ide-gw,u_b9b083,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,0,134
s_940566c60c,2026-09-22T10:56:54Z,forge-assist,cli,u_d7fbd3,-,default,atlas9-b1,14ea9c9e8a83,2,4,185
s_39f590499e,2026-09-22T11:00:35Z,forge-assist,web,u_dd04a1,-,default,atlas9-b1,14ea9c9e8a83,12,24,642
s_c6d1d2722b,2026-09-22T11:02:51Z,forge-assist,web,u_f356cd,-,default,atlas9-b1,14ea9c9e8a83,7,7,294
s_6d87bfa5d5,2026-09-22T11:05:37Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,5,1,614
s_91d2787cac,2026-09-22T11:14:12Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,4,3,175
s_a73b0c8ede,2026-09-22T11:17:43Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,6,10,801
s_dff6ac7c2b,2026-09-22T11:25:14Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,1,1,46
s_541c2717fc,2026-09-22T11:26:02Z,forge-assist,ide-plugin,svc-ide-gw,u_d4854b,default,atlas9-b1,14ea9c9e8a83,9,4,822
s_2b9a2800e3,2026-09-22T11:27:09Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,1,2,25
s_3cd7aac150,2026-09-22T11:27:28Z,forge-assist,web,u_7bdc17,-,default,atlas9-b1,14ea9c9e8a83,3,2,413
s_5fb40b2409,2026-09-22T11:34:50Z,forge-assist,web,u_7fc334,-,default,atlas9-b1,14ea9c9e8a83,4,9,468
s_2e76f62bb0,2026-09-22T11:37:34Z,forge-assist,cli,u_41489c,-,default,atlas9-b1,14ea9c9e8a83,2,4,85
s_7c47be76cc,2026-09-22T11:38:22Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,2,2,246
s_ae6666f3f9,2026-09-22T11:49:31Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,1,69
s_c7e2dd8e7b,2026-09-22T11:58:06Z,forge-assist,web,u_dbfcbb,-,default,atlas9-b1,14ea9c9e8a83,2,1,236
s_b245db6023,2026-09-22T11:58:35Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,3,5,337
s_2253ad444f,2026-09-22T12:01:12Z,forge-assist,ide-plugin,svc-ide-gw,u_43c381,default,atlas9-b1,14ea9c9e8a83,12,20,852
s_f148fe51b9,2026-09-22T12:04:15Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,3,5,336
s_6f34f61a86,2026-09-22T12:05:09Z,forge-assist,web,u_ea1a3f,-,default,atlas9-b1,14ea9c9e8a83,1,2,55
s_80110e8af4,2026-09-22T12:05:41Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,8,17,1074
s_4613078269,2026-09-22T12:08:18Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,8,4,413
s_96b6f4008e,2026-09-22T12:08:33Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,7,4,905
s_d9677f55ee,2026-09-22T12:34:11Z,forge-assist,web,u_84025d,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,10,9,1349
s_1df363dcfd,2026-09-22T12:34:30Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,4,278
s_4b874ccc6c,2026-09-22T12:41:48Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,4,7,370
s_28230d818a,2026-09-22T12:46:43Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,3,3,355
s_7e39818a39,2026-09-22T12:52:53Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,9,14,460
s_ede8d1ac76,2026-09-22T12:54:10Z,forge-assist,cli,u_9a2880,-,default,atlas9-b1,14ea9c9e8a83,7,9,570
s_ac4f79f3a3,2026-09-22T12:58:06Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,4,5,495
s_7d9288a6a2,2026-09-22T13:01:52Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,8,19,917
s_88444fca1e,2026-09-22T13:06:56Z,forge-assist,web,u_3e9900,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,4,343
s_09316e1886,2026-09-22T13:11:21Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,7,14,494
s_defbb88d2d,2026-09-22T13:12:20Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,8,16,495
s_68bbaeaf88,2026-09-22T13:13:35Z,forge-assist,web,u_66b340,-,default,atlas9-b1,14ea9c9e8a83,1,1,107
s_a5bff516ec,2026-09-22T13:16:31Z,forge-assist,ide-plugin,svc-ide-gw,u_43c381,default,atlas9-b1,14ea9c9e8a83,2,3,219
s_0be79c84f6,2026-09-22T13:23:01Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,1,541
s_f931f10192,2026-09-22T13:23:49Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,9,402
s_c49d0a734c,2026-09-22T13:24:36Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,6,196
s_8842315624,2026-09-22T13:35:42Z,forge-assist,ide-plugin,svc-ide-gw,u_3854bc,default,atlas9-b1,14ea9c9e8a83,15,5,718
s_f0d1f20a4b,2026-09-22T13:37:13Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,3,6,85
s_324b44bd25,2026-09-22T13:39:52Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,3,3,184
s_cdf3ae7a3d,2026-09-22T13:45:17Z,forge-assist,ide-plugin,svc-ide-gw,u_bd23a8,default,atlas9-b1,14ea9c9e8a83,11,16,529
s_0fa7ea9f4d,2026-09-22T13:49:24Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,1,0,112
s_3b29294b77,2026-09-22T13:51:50Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,2,1,241
s_da079cee45,2026-09-22T13:52:32Z,forge-assist,web,u_43c381,-,default,atlas9-b1,14ea9c9e8a83,2,2,154
s_2fcb8f4201,2026-09-22T13:54:20Z,forge-assist,ide-plugin,svc-ide-gw,u_c279c8,default,atlas9-b1,14ea9c9e8a83,15,19,1775
s_0b928bf3ce,2026-09-22T13:55:48Z,forge-assist,web,u_6ac834,-,default,atlas9-b1,14ea9c9e8a83,12,10,510
s_1fcbac13aa,2026-09-22T13:57:29Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,9,2,744
s_c0db7a66e5,2026-09-22T13:59:59Z,forge-assist,web,u_49bccf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,6,159
s_bb5113615f,2026-09-22T14:01:11Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,2,3,181
s_69bfb03449,2026-09-22T14:02:21Z,forge-assist,web,u_5a41bb,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,15,29,1380
s_fccee910fe,2026-09-22T14:06:21Z,forge-assist,web,u_1ccd31,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,6,374
s_d1b4881e5b,2026-09-22T14:08:53Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,7,8,963
s_bf7f65ba65,2026-09-22T14:09:17Z,forge-assist,web,u_5a41bb,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,16,30,496
s_3800a43862,2026-09-22T14:17:02Z,forge-assist,ide-plugin,svc-ide-gw,u_6a482c,default,atlas9-b1,14ea9c9e8a83,21,8,1827
s_ccd3a61e9e,2026-09-22T14:23:44Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,5,6,196
s_94e7d840ed,2026-09-22T14:30:01Z,forge-assist,ide-plugin,svc-ide-gw,u_2d5dd6,default,atlas9-b1,14ea9c9e8a83,14,27,1867
s_57968c9678,2026-09-22T14:31:40Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,22,10,591
s_257ad0a1b4,2026-09-22T14:32:25Z,forge-assist,web,u_23a16a,-,default,atlas9-b1,14ea9c9e8a83,4,4,219
s_786fc758e4,2026-09-22T14:37:44Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,4,7,180
s_de1e71bb9c,2026-09-22T14:45:18Z,forge-assist,ide-plugin,svc-ide-gw,u_0482e3,default,atlas9-b1,14ea9c9e8a83,2,0,197
s_8a52d61429,2026-09-22T14:48:12Z,forge-assist,ide-plugin,svc-ide-gw,u_3854bc,default,atlas9-b1,14ea9c9e8a83,1,1,120
s_d8f8bed2ee,2026-09-22T14:54:41Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,8,3,459
s_b3b5dbaea7,2026-09-22T14:54:49Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,1,1,36
s_c426e1c706,2026-09-22T15:00:30Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,19,22,2150
s_9b25aa7ecd,2026-09-22T15:02:35Z,forge-assist,ide-plugin,svc-ide-gw,u_33ba39,default,atlas9-b1,14ea9c9e8a83,4,8,207
s_894c574190,2026-09-22T15:03:07Z,forge-assist,web,u_d7fbd3,-,default,atlas9-b1,14ea9c9e8a83,15,17,1479
s_f0367d0d09,2026-09-22T15:05:59Z,forge-assist,ide-plugin,svc-ide-gw,u_c93a61,default,atlas9-b1,14ea9c9e8a83,4,3,465
s_fcd6442aa6,2026-09-22T15:17:24Z,forge-assist,ide-plugin,svc-ide-gw,u_3e9900,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,2,201
s_1c79a4fe80,2026-09-22T15:19:27Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,3,2,312
s_bebfb32226,2026-09-22T15:22:27Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,2,0,263
s_7b4d0f7973,2026-09-22T15:24:30Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,5,11,445
s_d701fdeb27,2026-09-22T15:26:08Z,forge-assist,cli,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,11,21,439
s_91aa88f22e,2026-09-22T15:29:59Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,7,311
s_0d87f8108e,2026-09-22T15:31:45Z,forge-assist,web,u_66b340,-,default,atlas9-b1,14ea9c9e8a83,8,17,809
s_7e13427a31,2026-09-22T15:32:36Z,forge-assist,web,u_82fd8e,-,default,atlas9-b1,14ea9c9e8a83,5,12,624
s_1fd6dc0979,2026-09-22T15:34:16Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,4,7,460
s_000d8a9c04,2026-09-22T15:34:36Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,2,2,107
s_cbb6693a9b,2026-09-22T15:34:39Z,forge-assist,cli,u_4dfa3b,-,default,atlas9-b1,14ea9c9e8a83,9,6,987
s_71f21c0a34,2026-09-22T15:35:47Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,7,2,501
s_4a1d801017,2026-09-22T15:45:39Z,forge-assist,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,2,4,160
s_d7b807c925,2026-09-22T15:46:57Z,forge-assist,web,u_dd04a1,-,default,atlas9-b1,14ea9c9e8a83,14,10,1480
s_44768f642c,2026-09-22T15:48:38Z,forge-assist,ide-plugin,svc-ide-gw,u_9a2880,default,atlas9-b1,14ea9c9e8a83,17,35,2356
s_c71998afa5,2026-09-22T15:51:23Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,3,2,298
s_4580d14d74,2026-09-22T15:54:39Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,2,2,257
s_758b763b69,2026-09-22T16:04:23Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,4,3,334
s_0c865b3527,2026-09-22T16:05:16Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,5,8,576
s_4c4bde375d,2026-09-22T16:07:10Z,forge-assist,web,u_aee55b,-,default,atlas9-b1,14ea9c9e8a83,18,40,1028
s_becc25b830,2026-09-22T16:12:25Z,forge-assist,ide-plugin,svc-ide-gw,u_0ba88b,default,atlas9-b1,14ea9c9e8a83,3,1,137
s_d8cbb9134b,2026-09-22T16:19:10Z,forge-assist,web,u_cc0348,-,default,atlas9-b1,14ea9c9e8a83,1,1,95
s_cfd21b03c3,2026-09-22T16:19:55Z,forge-assist,web,u_d502c3,-,default,atlas9-b1,14ea9c9e8a83,5,2,456
s_0cee8f654a,2026-09-22T16:37:02Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,7,95
s_4b1b24c74a,2026-09-22T16:51:26Z,forge-assist,ide-plugin,svc-ide-gw,u_ea1a3f,default,atlas9-b1,14ea9c9e8a83,13,10,1611
s_2c207400f1,2026-09-22T16:53:47Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,3,3,399
s_a5d961e5cd,2026-09-22T16:57:39Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,3,315
s_71569f63db,2026-09-22T17:13:26Z,forge-assist,ide-plugin,svc-ide-gw,u_9da5a6,default,atlas9-b1,14ea9c9e8a83,8,16,543
s_84cc93d4da,2026-09-22T17:25:10Z,forge-assist,web,u_467f08,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,229
s_d84d81cd70,2026-09-22T17:25:45Z,forge-assist,ide-plugin,svc-ide-gw,u_ea1a3f,default,atlas9-b1,14ea9c9e8a83,2,4,266
s_692779fde5,2026-09-22T17:35:55Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,2,1,230
s_5c989f31fc,2026-09-22T18:07:56Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,5,502
s_305fae6f56,2026-09-22T18:25:01Z,forge-assist,ide-plugin,svc-ide-gw,u_adf49e,default,atlas9-b1,14ea9c9e8a83,4,8,503
s_a30f80f9e3,2026-09-22T19:02:49Z,forge-assist,web,u_506024,-,default,atlas9-b1,14ea9c9e8a83,11,18,1378
s_01b4630aa9,2026-09-22T19:29:33Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,3,3,99
s_83d6f5a811,2026-09-22T19:43:42Z,forge-assist,web,u_fe8a3f,-,default,atlas9-b1,14ea9c9e8a83,6,14,431
s_6a1c70163c,2026-09-22T19:58:19Z,forge-assist,web,u_c93a61,-,default,atlas9-b1,14ea9c9e8a83,3,5,266
s_67fd7bcc26,2026-09-22T20:26:22Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,7,9,462
s_234875eda9,2026-09-22T20:31:21Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,4,1,246
s_374df092ad,2026-09-22T21:12:51Z,forge-assist,ide-plugin,svc-ide-gw,u_0482e3,default,atlas9-b1,14ea9c9e8a83,14,20,545
s_b0caabccd3,2026-09-22T21:42:01Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,6,161
s_7f3c3b3774,2026-09-22T22:15:30Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,40,71,2901
s_a882b1aae0,2026-09-22T23:11:01Z,forge-assist,web,u_c279c8,-,default,atlas9-b1,14ea9c9e8a83,11,7,1125
s_260672e87d,2026-09-23T06:24:37Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,7,4,621
s_efe64334bf,2026-09-23T06:27:07Z,forge-assist,web,u_467f08,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,12,19,1637
s_391564f626,2026-09-23T06:51:56Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,1,1,66
s_a981c302dc,2026-09-23T07:14:08Z,forge-assist,web,u_fd4195,-,default,atlas9-b1,14ea9c9e8a83,14,9,388
s_b588c7a6f2,2026-09-23T07:28:43Z,forge-assist,web,u_91a4b3,-,default,atlas9-b1,14ea9c9e8a83,1,1,79
s_0f3d2fd702,2026-09-23T07:41:44Z,forge-assist,ide-plugin,svc-ide-gw,u_e3e088,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,2,97
s_cc67ef3d7b,2026-09-23T07:49:03Z,forge-assist,web,u_dbfcbb,-,default,atlas9-b1,14ea9c9e8a83,2,3,67
s_0108be2493,2026-09-23T07:59:38Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,3,1,87
s_36e3da617b,2026-09-23T08:13:05Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,5,1,267
s_d8a184bc7c,2026-09-23T08:17:16Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,4,9,174
s_c408e41a79,2026-09-23T08:37:56Z,forge-assist,web,u_0ba88b,-,default,atlas9-b1,14ea9c9e8a83,5,1,459
s_8eab9892e0,2026-09-23T08:48:07Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,3,4,123
s_4a947ea898,2026-09-23T09:05:22Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,5,2,473
s_0512aa3c6e,2026-09-23T09:05:44Z,forge-assist,ide-plugin,svc-ide-gw,u_f783f0,default,atlas9-b1,14ea9c9e8a83,18,19,1726
s_e09218db0f,2026-09-23T09:11:43Z,forge-assist,ide-plugin,svc-ide-gw,u_aee55b,default,atlas9-b1,14ea9c9e8a83,6,12,383
s_a20d4575d5,2026-09-23T09:38:37Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,1,0,139
s_d1f67b8f13,2026-09-23T09:40:29Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,1,1,78
s_8adc2d2272,2026-09-23T09:40:41Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,13,7,425
s_0cce8511d2,2026-09-23T09:45:44Z,forge-assist,web,u_6841b2,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,9,7,295
s_3ccd626caa,2026-09-23T10:16:00Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,3,1,116
s_b394ac6214,2026-09-23T10:17:03Z,forge-assist,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,3,6,410
s_0180569380,2026-09-23T10:29:01Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,10,11,920
s_d5648c6d96,2026-09-23T10:36:27Z,forge-assist,web,u_9a2880,-,default,atlas9-b1,14ea9c9e8a83,5,9,311
s_4b88b00e94,2026-09-23T10:39:14Z,forge-assist,ide-plugin,svc-ide-gw,u_c709ef,default,atlas9-b1,14ea9c9e8a83,1,1,136
s_3f4225d9f2,2026-09-23T10:40:05Z,forge-assist,web,u_d6376c,-,default,atlas9-b1,14ea9c9e8a83,1,0,72
s_6b955e84f9,2026-09-23T10:50:22Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,11,13,1191
s_ad1b17cba8,2026-09-23T10:56:55Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,2,3,185
s_eb3a92ee10,2026-09-23T11:01:52Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,10,12,871
s_47a4a696a7,2026-09-23T11:06:54Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,2,1,141
s_ed8dd3f4c8,2026-09-23T11:13:59Z,forge-assist,ide-plugin,svc-ide-gw,u_bd23a8,default,atlas9-b1,14ea9c9e8a83,7,14,783
s_b4b3def57e,2026-09-23T11:14:50Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,2,1,50
s_087e645c81,2026-09-23T11:15:45Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,17,41,1888
s_bd44201a97,2026-09-23T11:17:29Z,forge-assist,web,u_2fcf1e,-,default,atlas9-b1,14ea9c9e8a83,7,12,938
s_142d0556a6,2026-09-23T11:21:40Z,forge-assist,web,u_7f142d,-,default,atlas9-b1,14ea9c9e8a83,4,5,233
s_52c9408c3d,2026-09-23T11:25:04Z,forge-assist,web,u_dd04a1,-,default,atlas9-b1,14ea9c9e8a83,8,18,900
s_964e275adc,2026-09-23T11:25:52Z,forge-assist,web,u_49bccf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,4,85
s_608e334ed8,2026-09-23T11:30:26Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,3,4,310
s_ac8c551f73,2026-09-23T11:31:15Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,2,1,175
s_afaf823464,2026-09-23T11:40:12Z,forge-assist,web,u_fd4195,-,default,atlas9-b1,14ea9c9e8a83,6,8,184
s_e5b9a7be15,2026-09-23T11:41:56Z,forge-assist,ide-plugin,svc-ide-gw,u_3e9900,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,7,146
s_a746241a19,2026-09-23T11:43:44Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,8,9,890
s_af81a2c8c3,2026-09-23T11:55:54Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,9,9,588
s_682e33523f,2026-09-23T11:59:27Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,11,24,1262
s_ab2019563a,2026-09-23T12:01:50Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,25,14,1956
s_dc670626f1,2026-09-23T12:02:31Z,forge-assist,ide-plugin,svc-ide-gw,u_bd89b6,default,atlas9-b1,14ea9c9e8a83,2,2,251
s_8e12c1ba3b,2026-09-23T12:10:06Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,6,360
s_a1b065b6fe,2026-09-23T12:10:32Z,forge-assist,cli,u_c38404,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,263
s_a126635888,2026-09-23T12:19:00Z,forge-assist,ide-plugin,svc-ide-gw,u_c79fde,default,atlas9-b1,14ea9c9e8a83,2,2,250
s_3c8668866f,2026-09-23T12:21:55Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,1,1,104
s_14513f2f96,2026-09-23T12:23:40Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,5,12,367
s_ffec450708,2026-09-23T12:23:59Z,forge-assist,web,u_2d5dd6,-,default,atlas9-b1,14ea9c9e8a83,5,9,482
s_e0d0dbe330,2026-09-23T12:24:22Z,forge-assist,ide-plugin,svc-ide-gw,u_3e9900,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,11,197
s_17e2ac230f,2026-09-23T12:33:47Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,1,1,98
s_779336e31b,2026-09-23T12:36:08Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,6,11,582
s_0542dd6100,2026-09-23T12:40:51Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,2,1,108
s_202d4fe34c,2026-09-23T12:46:39Z,forge-assist,ide-plugin,svc-ide-gw,u_fe8a3f,default,atlas9-b1,14ea9c9e8a83,8,8,815
s_45d5f4cc76,2026-09-23T12:53:45Z,forge-assist,web,u_dbd4bf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,13,29,1528
s_5292122473,2026-09-23T12:59:59Z,forge-assist,web,u_3dc90c,-,default,atlas9-b1,14ea9c9e8a83,11,11,946
s_a6d5159e0b,2026-09-23T13:00:08Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,24,33,2536
s_b1ad8a1866,2026-09-23T13:00:20Z,forge-assist,web,u_84025d,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,6,8,260
s_4b4636218b,2026-09-23T13:05:37Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,4,3,420
s_7f8f3f42e0,2026-09-23T13:08:03Z,forge-assist,cli,u_06dd3b,-,default,atlas9-b1,14ea9c9e8a83,1,0,135
s_2e22350df3,2026-09-23T13:10:52Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,148
s_022db59231,2026-09-23T13:22:06Z,forge-assist,ide-plugin,svc-ide-gw,u_d4854b,default,atlas9-b1,14ea9c9e8a83,6,6,693
s_b7b871f147,2026-09-23T13:27:31Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,4,4,463
s_4c18136230,2026-09-23T13:28:38Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,10,22,781
s_436303520c,2026-09-23T13:33:34Z,forge-assist,ide-plugin,svc-ide-gw,u_4744d8,default,atlas9-b1,14ea9c9e8a83,5,11,190
s_4228f41062,2026-09-23T13:38:57Z,forge-assist,web,u_3dc90c,-,default,atlas9-b1,14ea9c9e8a83,16,26,1492
s_1e452cae5a,2026-09-23T13:41:19Z,forge-assist,ide-plugin,svc-ide-gw,u_2d5dd6,default,atlas9-b1,14ea9c9e8a83,3,2,141
s_70a7ac3e6e,2026-09-23T13:41:34Z,forge-assist,web,u_f356cd,-,default,atlas9-b1,14ea9c9e8a83,1,1,115
s_8ca1488095,2026-09-23T13:51:16Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,4,115
s_331a132490,2026-09-23T13:59:02Z,forge-assist,ide-plugin,svc-ide-gw,u_ea1a3f,default,atlas9-b1,14ea9c9e8a83,2,3,128
s_5f60934857,2026-09-23T14:00:40Z,forge-assist,ide-plugin,svc-ide-gw,u_6b17ee,default,atlas9-b1,14ea9c9e8a83,3,3,154
s_6acc639903,2026-09-23T14:11:20Z,forge-assist,web,u_5a41bb,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,3,377
s_d2b4253d4a,2026-09-23T14:12:07Z,forge-assist,web,u_c38404,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,3,224
s_22faaca33f,2026-09-23T14:19:34Z,forge-assist,web,u_dbfcbb,-,default,atlas9-b1,14ea9c9e8a83,2,2,211
s_577fb266fa,2026-09-23T14:20:43Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,9,12,507
s_17a0d6fece,2026-09-23T14:21:28Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,8,17,721
s_ac2a0fed3f,2026-09-23T14:24:53Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,13,6,1371
s_35dcdeafe2,2026-09-23T14:27:17Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,14,5,545
s_9557408f7b,2026-09-23T14:27:46Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,2,2,266
s_7ad0a355b5,2026-09-23T14:34:29Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,3,2,302
s_5509cb9953,2026-09-23T14:37:10Z,forge-assist,ide-plugin,svc-ide-gw,u_41489c,default,atlas9-b1,14ea9c9e8a83,9,22,418
s_ced32e6bc8,2026-09-23T14:37:27Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,8,2,828
s_1715aac028,2026-09-23T14:38:40Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,6,8,644
s_db6c264afb,2026-09-23T15:04:12Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,2,2,145
s_7e7e2d5e26,2026-09-23T15:05:03Z,forge-assist,ide-plugin,svc-ide-gw,u_3854bc,default,atlas9-b1,14ea9c9e8a83,5,1,238
s_bab720e336,2026-09-23T15:09:07Z,forge-assist,ide-plugin,svc-ide-gw,u_2d5dd6,default,atlas9-b1,14ea9c9e8a83,3,2,275
s_dcca7a78b2,2026-09-23T15:12:49Z,forge-assist,ide-plugin,svc-ide-gw,u_6b17ee,default,atlas9-b1,14ea9c9e8a83,6,7,720
s_a54c7e974c,2026-09-23T15:13:57Z,forge-assist,web,u_678166,-,default,atlas9-b1,14ea9c9e8a83,4,1,159
s_b9d164e74a,2026-09-23T15:18:13Z,forge-assist,ide-plugin,svc-ide-gw,u_d61c7f,default,atlas9-b1,14ea9c9e8a83,9,20,634
s_488a452932,2026-09-23T15:19:54Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,6,179
s_605200ce0f,2026-09-23T15:32:21Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,2,2,151
s_e6082b38c0,2026-09-23T15:36:32Z,forge-assist,ide-plugin,svc-ide-gw,u_4744d8,default,atlas9-b1,14ea9c9e8a83,2,2,53
s_46c26e8c46,2026-09-23T15:37:20Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,8,3,1011
s_2e479fe647,2026-09-23T15:40:20Z,forge-assist,ide-plugin,svc-ide-gw,u_4744d8,default,atlas9-b1,14ea9c9e8a83,3,2,254
s_11610cb11a,2026-09-23T15:41:17Z,forge-assist,ide-plugin,svc-ide-gw,u_7f142d,default,atlas9-b1,14ea9c9e8a83,5,5,496
s_99002cd32e,2026-09-23T15:42:59Z,forge-assist,web,u_49bccf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,10,559
s_72634cf986,2026-09-23T15:47:39Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,14,25,396
s_dc7931a8e1,2026-09-23T15:51:02Z,forge-assist,web,u_23a16a,-,default,atlas9-b1,14ea9c9e8a83,2,1,131
s_120e03f0be,2026-09-23T15:51:12Z,forge-assist,ide-plugin,svc-ide-gw,u_3e9900,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,6,376
s_727c268e93,2026-09-23T15:55:57Z,forge-assist,ide-plugin,svc-ide-gw,u_bd89b6,default,atlas9-b1,14ea9c9e8a83,20,44,688
s_fe32e20b73,2026-09-23T16:03:59Z,forge-assist,web,u_43c381,-,default,atlas9-b1,14ea9c9e8a83,13,9,393
s_c0a52c8c64,2026-09-23T16:08:48Z,forge-assist,ide-plugin,svc-ide-gw,u_5a41bb,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,258
s_3e79bd6e3a,2026-09-23T16:10:41Z,forge-assist,web,u_dbfcbb,-,default,atlas9-b1,14ea9c9e8a83,7,17,346
s_259137d4a2,2026-09-23T16:11:59Z,forge-assist,web,u_032536,-,default,atlas9-b1,14ea9c9e8a83,2,1,82
s_bf08473e8f,2026-09-23T16:15:37Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,13,7,1751
s_06477d27e7,2026-09-23T16:19:51Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,5,8,431
s_2bd8deeeeb,2026-09-23T16:21:51Z,forge-assist,web,u_d502c3,-,default,atlas9-b1,14ea9c9e8a83,10,22,1068
s_047e53a763,2026-09-23T16:32:58Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,3,300
s_eb4efa50d6,2026-09-23T16:45:42Z,forge-assist,web,u_cc0348,-,default,atlas9-b1,14ea9c9e8a83,2,4,197
s_3776950d80,2026-09-23T16:51:44Z,forge-assist,ide-plugin,svc-ide-gw,u_bd23a8,default,atlas9-b1,14ea9c9e8a83,6,9,206
s_3de11fd94c,2026-09-23T16:58:05Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,4,123
s_e7b2837f85,2026-09-23T16:59:12Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,21,39,2556
s_aea413f2cb,2026-09-23T17:05:13Z,forge-assist,ide-plugin,svc-ide-gw,u_c79fde,default,atlas9-b1,14ea9c9e8a83,5,7,627
s_6e8cbff1a5,2026-09-23T17:05:19Z,forge-assist,web,u_43c381,-,default,atlas9-b1,14ea9c9e8a83,1,0,58
s_7c8c62f02a,2026-09-23T17:10:29Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,7,14,751
s_2ebcfb9f8c,2026-09-23T17:10:55Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,13,21,1749
s_ab2b76b076,2026-09-23T17:28:11Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,7,17,599
s_832a8d5add,2026-09-23T17:35:14Z,forge-assist,ide-plugin,svc-ide-gw,u_7bdc17,default,atlas9-b1,14ea9c9e8a83,5,9,401
s_be5ef87482,2026-09-23T17:47:33Z,forge-assist,web,u_91a4b3,-,default,atlas9-b1,14ea9c9e8a83,3,5,175
s_8bd8c7891c,2026-09-23T17:52:57Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,5,8,438
s_551cd4229e,2026-09-23T17:59:34Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,2,0,77
s_390561d381,2026-09-23T18:17:21Z,forge-assist,ide-plugin,svc-ide-gw,u_bd23a8,default,atlas9-b1,14ea9c9e8a83,9,5,1099
s_27967a131a,2026-09-23T18:20:04Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,6,9,574
s_20e9e143dd,2026-09-23T18:44:42Z,forge-assist,web,u_2601b5,-,default,atlas9-b1,14ea9c9e8a83,9,13,638
s_72022c5d7f,2026-09-23T18:45:47Z,forge-assist,web,u_169399,-,default,atlas9-b1,14ea9c9e8a83,5,3,456
s_e40f2bbab5,2026-09-23T18:52:20Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,6,5,565
s_a919438be6,2026-09-23T18:53:13Z,forge-assist,web,u_506024,-,default,atlas9-b1,14ea9c9e8a83,8,19,1017
s_bf955369e4,2026-09-23T18:53:43Z,forge-assist,ide-plugin,svc-ide-gw,u_7fc334,default,atlas9-b1,14ea9c9e8a83,4,5,328
s_4756ffdc7e,2026-09-23T19:30:00Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,1,1,30
s_588cd5ef32,2026-09-23T19:35:50Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,10,20,1139
s_79dccfd610,2026-09-23T19:51:54Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,5,5,233
s_f00934bf67,2026-09-23T20:19:31Z,forge-assist,web,u_d502c3,-,default,atlas9-b1,14ea9c9e8a83,8,3,203
s_4aa93dbd77,2026-09-23T20:49:13Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,1,2,30
s_7e49283627,2026-09-23T21:51:42Z,forge-assist,web,u_c93a61,-,default,atlas9-b1,14ea9c9e8a83,6,6,457
s_9c1cff7cc8,2026-09-23T23:02:52Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,9,12,752
s_2ccc5c9c2e,2026-09-24T05:57:00Z,forge-assist,ide-plugin,svc-ide-gw,u_ea1a3f,default,atlas9-b1,14ea9c9e8a83,5,4,173
s_d4178d04a1,2026-09-24T06:11:06Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,5,9,152
s_c9f32d2c81,2026-09-24T06:33:41Z,forge-assist,web,u_0482e3,-,default,atlas9-b1,14ea9c9e8a83,4,6,475
s_03e538f6a8,2026-09-24T06:50:18Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,3,7,403
s_716a8a7767,2026-09-24T06:58:19Z,forge-assist,ide-plugin,svc-ide-gw,u_506024,default,atlas9-b1,14ea9c9e8a83,2,4,54
s_22a74b5f5d,2026-09-24T07:04:42Z,forge-assist,web,u_41489c,-,default,atlas9-b1,14ea9c9e8a83,4,1,398
s_62f3516204,2026-09-24T07:38:16Z,forge-assist,ide-plugin,svc-ide-gw,u_c93a61,default,atlas9-b1,14ea9c9e8a83,4,6,416
s_15307e77c7,2026-09-24T07:40:13Z,forge-assist,web,u_dbd4bf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,0,85
s_729bdc1413,2026-09-24T07:57:14Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,2,4,226
s_cb31758d53,2026-09-24T08:01:10Z,forge-assist,ide-plugin,svc-ide-gw,u_954e16,default,atlas9-b1,14ea9c9e8a83,1,2,138
s_668d576a19,2026-09-24T08:13:05Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,7,14,369
s_636708bfb8,2026-09-24T08:23:17Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,3,4,207
s_1a8d73cabf,2026-09-24T08:23:41Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,11,19,468
s_122b0386bb,2026-09-24T08:27:01Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,0,117
s_56a0b2f7b9,2026-09-24T08:27:17Z,forge-assist,web,u_9a2880,-,default,atlas9-b1,14ea9c9e8a83,5,2,542
s_f7dae63c75,2026-09-24T08:28:29Z,forge-assist,ide-plugin,svc-ide-gw,u_dc9574,default,atlas9-b1,14ea9c9e8a83,3,3,194
s_cffea55b01,2026-09-24T08:36:58Z,forge-assist,ide-plugin,svc-ide-gw,u_adf49e,default,atlas9-b1,14ea9c9e8a83,2,1,143
s_5cfe38b6e4,2026-09-24T08:38:08Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,1,0,120
s_94a76751bc,2026-09-24T08:41:36Z,forge-assist,ide-plugin,svc-ide-gw,u_411276,default,atlas9-b1,14ea9c9e8a83,4,9,271
s_a93bf751ca,2026-09-24T08:53:02Z,forge-assist,web,u_8c5624,-,default,atlas9-b1,14ea9c9e8a83,2,4,53
s_5d50c56bfa,2026-09-24T09:05:14Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,4,6,120
s_4894a1d054,2026-09-24T09:09:42Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,8,10,400
s_acf00f3210,2026-09-24T09:19:02Z,forge-assist,cli,u_c709ef,-,default,atlas9-b1,14ea9c9e8a83,5,1,164
s_633654c9b5,2026-09-24T09:28:01Z,forge-assist,web,u_2d5dd6,-,default,atlas9-b1,14ea9c9e8a83,3,2,369
s_3f0b666f14,2026-09-24T09:43:59Z,forge-assist,ide-plugin,svc-ide-gw,u_e597e6,default,atlas9-b1,14ea9c9e8a83,8,17,274
s_ee2d61fccc,2026-09-24T09:46:45Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,1,2,46
s_205e088396,2026-09-24T09:54:25Z,forge-assist,web,u_c11a27,-,default,atlas9-b1,14ea9c9e8a83,9,19,510
s_19fc6b5553,2026-09-24T09:55:35Z,forge-assist,ide-plugin,svc-ide-gw,u_c279c8,default,atlas9-b1,14ea9c9e8a83,7,9,453
s_da3a2e30a4,2026-09-24T10:02:14Z,forge-assist,ide-plugin,svc-ide-gw,u_34aae7,default,atlas9-b1,14ea9c9e8a83,3,2,303
s_bf8a09f681,2026-09-24T10:05:41Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,3,2,92
s_c593bf4165,2026-09-24T10:08:15Z,forge-assist,ide-plugin,svc-ide-gw,u_66b340,default,atlas9-b1,14ea9c9e8a83,1,2,91
s_312c6eeaa1,2026-09-24T10:08:16Z,forge-assist,ide-plugin,svc-ide-gw,u_af0b75,default,atlas9-b1,14ea9c9e8a83,7,2,591
s_75f29fe35d,2026-09-24T10:08:34Z,forge-assist,ide-plugin,svc-ide-gw,u_ea1a3f,default,atlas9-b1,14ea9c9e8a83,13,29,523
s_0f4330976a,2026-09-24T10:10:00Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,6,14,286
s_2e3d5cb219,2026-09-24T10:17:06Z,forge-assist,ide-plugin,svc-ide-gw,u_954e16,default,atlas9-b1,14ea9c9e8a83,5,4,391
s_e9973fa1d2,2026-09-24T10:21:37Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,6,5,179
s_03703bd97d,2026-09-24T10:23:12Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,4,159
s_1fd7aebf88,2026-09-24T10:31:51Z,forge-assist,ide-plugin,svc-ide-gw,u_8c5624,default,atlas9-b1,14ea9c9e8a83,14,30,969
s_c49a2e9ccc,2026-09-24T10:32:12Z,forge-assist,ide-plugin,svc-ide-gw,u_5a41bb,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,96
s_5c680e6c06,2026-09-24T10:37:13Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,4,9,462
s_ca7ced484b,2026-09-24T10:38:48Z,forge-assist,web,u_678166,-,default,atlas9-b1,14ea9c9e8a83,6,6,193
s_ce8d2e35ca,2026-09-24T10:40:35Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,1,2,108
s_cee03c7c34,2026-09-24T10:42:01Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,4,5,128
s_34a6673cb4,2026-09-24T10:46:40Z,forge-assist,ide-plugin,svc-ide-gw,u_36fff9,default,atlas9-b1,14ea9c9e8a83,1,0,100
s_47222150ff,2026-09-24T10:54:20Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,7,7,418
s_0131e72742,2026-09-24T10:56:39Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,5,11,225
s_cc6fafb29a,2026-09-24T10:58:11Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,6,10,153
s_bbeaf1ceb8,2026-09-24T10:58:15Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,5,5,182
s_cd101c4468,2026-09-24T11:02:39Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,12,16,577
s_22bd0ff3f3,2026-09-24T11:06:26Z,forge-assist,web,u_82fd8e,-,default,atlas9-b1,14ea9c9e8a83,10,11,698
s_418e64e00c,2026-09-24T11:06:31Z,forge-assist,ide-plugin,svc-ide-gw,u_2d5dd6,default,atlas9-b1,14ea9c9e8a83,7,4,523
s_64c5672646,2026-09-24T11:07:29Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,2,1,57
s_bb48d1181e,2026-09-24T11:07:48Z,forge-assist,ide-plugin,svc-ide-gw,u_9da5a6,default,atlas9-b1,14ea9c9e8a83,3,1,380
s_e8fc75fb17,2026-09-24T11:12:36Z,forge-assist,ide-plugin,svc-ide-gw,u_adf49e,default,atlas9-b1,14ea9c9e8a83,7,13,737
s_04a31cf0bd,2026-09-24T11:15:11Z,forge-assist,web,u_dbd4bf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,8,632
s_1802ba7f06,2026-09-24T11:16:31Z,forge-assist,web,u_506024,-,default,atlas9-b1,14ea9c9e8a83,28,32,3457
s_4b4706e783,2026-09-24T11:17:00Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,2,2,150
s_216564174e,2026-09-24T11:20:45Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,8,13,905
s_622977ecbc,2026-09-24T11:25:06Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,5,2,606
s_bb3077d822,2026-09-24T11:29:09Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,9,14,990
s_e95398d316,2026-09-24T11:29:54Z,forge-assist,web,u_c38404,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,4,336
s_ea0f8cfe90,2026-09-24T11:41:17Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,7,7,291
s_6f8859904e,2026-09-24T11:48:42Z,forge-assist,web,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,4,8,266
s_d285fb2d12,2026-09-24T11:49:59Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,8,13,983
s_011c008396,2026-09-24T11:51:00Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,4,174
s_561bbfc350,2026-09-24T12:00:34Z,forge-assist,web,u_0482e3,-,default,atlas9-b1,14ea9c9e8a83,5,9,621
s_51fa36bdfe,2026-09-24T12:03:21Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,4,2,436
s_187bf944a2,2026-09-24T12:04:14Z,forge-assist,ide-plugin,svc-ide-gw,u_9da5a6,default,atlas9-b1,14ea9c9e8a83,4,1,291
s_74f5193e3e,2026-09-24T12:05:45Z,forge-assist,ide-plugin,svc-ide-gw,u_9da5a6,default,atlas9-b1,14ea9c9e8a83,1,1,33
s_a8a750fd9a,2026-09-24T12:05:59Z,forge-assist,web,u_7bdc17,-,default,atlas9-b1,14ea9c9e8a83,2,4,138
s_cd4377cbfc,2026-09-24T12:14:05Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,1,279
s_a094fb362a,2026-09-24T12:15:24Z,forge-assist,web,u_c38404,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,26,30,2235
s_2886ec6d66,2026-09-24T12:17:56Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,3,3,236
s_c6c995a83b,2026-09-24T12:25:42Z,forge-assist,web,u_6b17ee,-,default,atlas9-b1,14ea9c9e8a83,10,9,529
s_32cd13f5b8,2026-09-24T12:38:57Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,4,203
s_be4210ba33,2026-09-24T12:40:21Z,forge-assist,ide-plugin,svc-ide-gw,u_33ba39,default,atlas9-b1,14ea9c9e8a83,4,7,252
s_8dc3c20e89,2026-09-24T12:52:16Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,17,30,1100
s_1c0c1177a3,2026-09-24T12:54:59Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,2,3,250
s_2c478d5d32,2026-09-24T13:08:02Z,forge-assist,web,u_84025d,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,4,491
s_582e742329,2026-09-24T13:14:07Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,5,9,455
s_58ef330f94,2026-09-24T13:16:01Z,forge-assist,ide-plugin,svc-ide-gw,u_c279c8,default,atlas9-b1,14ea9c9e8a83,22,34,2686
s_f88958ecc8,2026-09-24T13:17:04Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,4,9,439
s_4ddf170839,2026-09-24T13:18:47Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,17,22,2125
s_17d019827a,2026-09-24T13:22:56Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,6,11,414
s_819cdec106,2026-09-24T13:28:51Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,2,1,225
s_e9ed677412,2026-09-24T13:29:26Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,3,1,121
s_b0b1218c2c,2026-09-24T13:31:52Z,forge-assist,web,u_49bccf,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,168
s_9c2dade89d,2026-09-24T13:32:28Z,forge-assist,web,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,6,3,803
s_6f4809b962,2026-09-24T13:33:10Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,8,291
s_49b8fbb705,2026-09-24T13:34:25Z,forge-assist,cli,u_c93a61,-,default,atlas9-b1,14ea9c9e8a83,6,5,687
s_1a7fcd9a9f,2026-09-24T13:40:31Z,forge-assist,ide-plugin,svc-ide-gw,u_0482e3,default,atlas9-b1,14ea9c9e8a83,7,13,232
s_b9618fb937,2026-09-24T13:43:54Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,12,6,733
s_0588eae217,2026-09-24T13:44:25Z,forge-assist,ide-plugin,svc-ide-gw,u_69c0e7,default,atlas9-b1,14ea9c9e8a83,12,29,1033
s_baa2b6b5eb,2026-09-24T13:49:34Z,forge-assist,web,u_84025d,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,8,13,1077
s_f769715696,2026-09-24T13:53:14Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,2,4,72
s_dc8a5ede0c,2026-09-24T14:00:46Z,forge-assist,ide-plugin,svc-ide-gw,u_dc9574,default,atlas9-b1,14ea9c9e8a83,13,32,1156
s_fa54626a63,2026-09-24T14:01:35Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,7,17,302
s_fe996c9f2f,2026-09-24T14:10:54Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,12,29,1246
s_7322200fea,2026-09-24T14:13:17Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,11,14,1111
s_f41706c9e7,2026-09-24T14:14:33Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,5,2,175
s_2f7e7b129d,2026-09-24T14:14:54Z,forge-assist,ide-plugin,svc-ide-gw,u_09058e,default,atlas9-b1,14ea9c9e8a83,2,3,202
s_204e61a9b1,2026-09-24T14:16:09Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,5,4,433
s_eb2b264cc4,2026-09-24T14:21:06Z,forge-assist,ide-plugin,svc-ide-gw,u_c709ef,default,atlas9-b1,14ea9c9e8a83,4,5,132
s_b992afa73f,2026-09-24T14:21:29Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,2,3,69
s_1c8e004d15,2026-09-24T14:32:46Z,forge-assist,ide-plugin,svc-ide-gw,u_33ba39,default,atlas9-b1,14ea9c9e8a83,10,4,907
s_191c3ad0eb,2026-09-24T14:34:17Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,4,8,527
s_ea05b294b8,2026-09-24T14:38:01Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,0,72
s_737172fb20,2026-09-24T14:48:13Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,3,4,372
s_e145f590ce,2026-09-24T14:57:08Z,forge-assist,cli,u_678166,-,default,atlas9-b1,14ea9c9e8a83,13,23,703
s_2fd98c5577,2026-09-24T15:10:04Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,5,7,432
s_ad590d1fa7,2026-09-24T15:17:34Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,15,36,411
s_85485fa88f,2026-09-24T15:19:43Z,forge-assist,web,u_c79fde,-,default,atlas9-b1,14ea9c9e8a83,3,3,352
s_b37fc100f6,2026-09-24T15:21:09Z,forge-assist,ide-plugin,svc-ide-gw,u_c11a27,default,atlas9-b1,14ea9c9e8a83,7,12,923
s_f9a91a6341,2026-09-24T15:28:06Z,forge-assist,web,u_d61c7f,-,default,atlas9-b1,14ea9c9e8a83,11,16,353
s_0517800d11,2026-09-24T15:33:00Z,forge-assist,ide-plugin,svc-ide-gw,u_6ac834,default,atlas9-b1,14ea9c9e8a83,1,1,86
s_9f7bbf4e11,2026-09-24T15:36:03Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,1,319
s_cd948839c9,2026-09-24T15:38:11Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,4,7,384
s_9d5daa87a1,2026-09-24T15:46:29Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,2,2,86
s_6a00e89722,2026-09-24T15:50:20Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,4,7,299
s_c5179db190,2026-09-24T15:50:59Z,forge-assist,cli,u_ae6810,-,default,atlas9-b1,14ea9c9e8a83,2,1,219
s_a12c6baa77,2026-09-24T15:53:20Z,forge-assist,cli,u_1ccd31,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,10,16,1081
s_b1f9059132,2026-09-24T16:02:09Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,5,9,215
s_432edb7e90,2026-09-24T16:10:54Z,forge-assist,ide-plugin,svc-ide-gw,u_69c0e7,default,atlas9-b1,14ea9c9e8a83,4,3,338
s_3793e94b2d,2026-09-24T16:15:01Z,forge-assist,web,u_84025d,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,0,98
s_11cb8f6fc0,2026-09-24T16:30:41Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,6,4,369
s_66666bc392,2026-09-24T16:38:09Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,4,8,196
s_d9ee86e54d,2026-09-24T16:39:10Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,3,2,171
s_454759a866,2026-09-24T16:52:53Z,forge-assist,ide-plugin,svc-ide-gw,u_fe8a3f,default,atlas9-b1,14ea9c9e8a83,9,6,654
s_0388e9d40f,2026-09-24T16:57:43Z,forge-assist,ide-plugin,svc-ide-gw,u_c11a27,default,atlas9-b1,14ea9c9e8a83,4,7,113
s_cb941fca05,2026-09-24T16:58:03Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,5,7,351
s_766b1f378f,2026-09-24T16:58:47Z,forge-assist,web,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,7,2,861
s_4c60a666a8,2026-09-24T17:05:50Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,11,20,1078
s_16b535bc6c,2026-09-24T17:07:25Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,5,5,667
s_4f191e3ede,2026-09-24T17:19:08Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,7,9,522
s_5c94bbddb1,2026-09-24T17:33:11Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,6,3,727
s_0fbdb2fa71,2026-09-24T18:05:28Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,11,19,1528
s_47d0310dac,2026-09-24T18:06:22Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,3,1,258
s_33ac76d313,2026-09-24T18:15:57Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,6,371
s_a5915c2002,2026-09-24T18:25:25Z,forge-assist,ide-plugin,svc-ide-gw,u_411276,default,atlas9-b1,14ea9c9e8a83,5,10,225
s_a7d99f46b4,2026-09-24T18:43:46Z,forge-assist,web,u_e3e088,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,3,176
s_9b9f8487de,2026-09-24T19:03:54Z,forge-assist,ide-plugin,svc-ide-gw,u_8c5624,default,atlas9-b1,14ea9c9e8a83,3,2,294
s_3c07f4bf1e,2026-09-24T19:25:14Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,4,51
s_f5b7c3f84a,2026-09-24T19:58:07Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,4,9,213
s_f7c6c8927e,2026-09-24T20:02:55Z,forge-assist,ide-plugin,svc-ide-gw,u_66b340,default,atlas9-b1,14ea9c9e8a83,2,2,62
s_312aa70d8e,2026-09-24T20:09:23Z,forge-assist,ide-plugin,svc-ide-gw,u_4dfa3b,default,atlas9-b1,14ea9c9e8a83,4,6,344
s_626f9eb529,2026-09-24T20:16:10Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,3,7,237
s_d16f369bd9,2026-09-24T20:24:29Z,forge-assist,web,u_bd89b6,-,default,atlas9-b1,14ea9c9e8a83,6,10,567
s_fd0e983fc7,2026-09-25T06:42:13Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,5,12,378
s_2137519d11,2026-09-25T07:34:04Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,4,9,102
s_3654c7c1db,2026-09-25T07:53:21Z,forge-assist,ide-plugin,svc-ide-gw,u_adf49e,default,atlas9-b1,14ea9c9e8a83,28,40,1372
s_d1977cbb43,2026-09-25T07:55:52Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,4,5,234
s_d20e90d142,2026-09-25T08:58:28Z,forge-assist,ide-plugin,svc-ide-gw,u_d502c3,default,atlas9-b1,14ea9c9e8a83,9,8,385
s_8c582330b4,2026-09-25T09:21:48Z,forge-assist,ide-plugin,svc-ide-gw,u_69c0e7,default,atlas9-b1,14ea9c9e8a83,2,0,207
s_2269c5766e,2026-09-25T09:22:00Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,2,2,96
s_6a37c802de,2026-09-25T09:24:56Z,forge-assist,web,u_d61c7f,-,default,atlas9-b1,14ea9c9e8a83,2,1,173
s_a582f76610,2026-09-25T09:29:21Z,forge-assist,ide-plugin,svc-ide-gw,u_e3e088,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,7,2,849
s_fc1e3bd40e,2026-09-25T09:37:05Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,10,15,293
s_c0d5c523c2,2026-09-25T09:44:21Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,4,4,537
s_9b49336816,2026-09-25T09:46:30Z,forge-assist,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,5,6,306
s_6be9a6df97,2026-09-25T09:49:56Z,forge-assist,ide-plugin,svc-ide-gw,u_cc0348,default,atlas9-b1,14ea9c9e8a83,4,5,115
s_7535d0d7d1,2026-09-25T09:53:52Z,forge-assist,ide-plugin,svc-ide-gw,u_aee55b,default,atlas9-b1,14ea9c9e8a83,2,4,196
s_c5dbcbc9c8,2026-09-25T09:58:03Z,forge-assist,web,u_21a996,-,default,atlas9-b1,14ea9c9e8a83,3,6,118
s_1d7d72890f,2026-09-25T10:09:09Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,5,11,411
s_d2675372e9,2026-09-25T10:18:50Z,forge-assist,web,u_06dd3b,-,default,atlas9-b1,14ea9c9e8a83,9,4,891
s_c193d4905e,2026-09-25T10:30:04Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,4,184
s_51ca9a2fa4,2026-09-25T10:33:02Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,3,1,343
s_6a34e16285,2026-09-25T10:34:14Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,17,38,1862
s_39bb74b225,2026-09-25T10:42:50Z,forge-assist,ide-plugin,svc-ide-gw,u_3e9900,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,2,384
s_72c2d1e064,2026-09-25T10:43:15Z,forge-assist,web,u_7bdc17,-,default,atlas9-b1,14ea9c9e8a83,3,5,380
s_b8e926228b,2026-09-25T10:43:18Z,forge-assist,cli,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,3,2,277
s_d811e1affd,2026-09-25T10:46:16Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,19,21,2500
s_522bc11f04,2026-09-25T10:46:21Z,forge-assist,ide-plugin,svc-ide-gw,u_66b340,default,atlas9-b1,14ea9c9e8a83,7,3,538
s_6b3b3317b6,2026-09-25T11:10:02Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,4,3,221
s_ab6c46de6b,2026-09-25T11:20:21Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,2,3,206
s_ee042a036c,2026-09-25T11:26:06Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,5,10,211
s_f903211bed,2026-09-25T11:29:05Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,7,560
s_a4587d9c30,2026-09-25T11:32:43Z,forge-assist,ide-plugin,svc-ide-gw,u_8c5624,default,atlas9-b1,14ea9c9e8a83,8,14,760
s_7474f3b862,2026-09-25T11:40:09Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,17,41,1201
s_10892e3099,2026-09-25T11:43:46Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,6,2,325
s_228e4fdd6e,2026-09-25T11:45:18Z,forge-assist,ide-plugin,svc-ide-gw,u_dd04a1,default,atlas9-b1,14ea9c9e8a83,5,7,598
s_9793004d91,2026-09-25T11:47:19Z,forge-assist,web,u_ae6810,-,default,atlas9-b1,14ea9c9e8a83,5,7,525
s_8bb7e45913,2026-09-25T11:47:26Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,5,5,467
s_2e4ab37c09,2026-09-25T11:48:00Z,forge-assist,web,u_d61c7f,-,default,atlas9-b1,14ea9c9e8a83,10,20,689
s_df9a01f5aa,2026-09-25T11:52:17Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,1,1,91
s_d0041eaa0d,2026-09-25T11:57:18Z,forge-assist,web,u_f783f0,-,default,atlas9-b1,14ea9c9e8a83,1,1,92
s_c2f604fab7,2026-09-25T12:03:42Z,forge-assist,ide-plugin,svc-ide-gw,u_5deb89,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,3,316
s_d3b557b8ff,2026-09-25T12:04:40Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,1,1,72
s_c5e2d7f0c5,2026-09-25T12:11:53Z,forge-assist,web,u_186b49,-,default,atlas9-b1,14ea9c9e8a83,13,21,566
s_8c89771ed8,2026-09-25T12:15:35Z,forge-assist,web,u_3854bc,-,default,atlas9-b1,14ea9c9e8a83,5,5,520
s_e26de43b53,2026-09-25T12:17:01Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,3,1,307
s_e7b5f6e9ef,2026-09-25T12:19:14Z,forge-assist,web,u_a87cb3,-,default,atlas9-b1,14ea9c9e8a83,2,1,210
s_57de3605af,2026-09-25T12:29:00Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,3,2,112
s_c362a64b70,2026-09-25T12:31:40Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,1,28
s_3c397e5603,2026-09-25T12:31:48Z,forge-assist,web,u_fd4195,-,default,atlas9-b1,14ea9c9e8a83,9,13,449
s_8939d70b7c,2026-09-25T12:33:08Z,forge-assist,cli,u_6b17ee,-,default,atlas9-b1,14ea9c9e8a83,6,6,179
s_dabd17752f,2026-09-25T12:33:12Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,3,7,145
s_241a731a5b,2026-09-25T12:34:52Z,forge-assist,ide-plugin,svc-ide-gw,u_9a2880,default,atlas9-b1,14ea9c9e8a83,5,5,217
s_b6187327fb,2026-09-25T12:35:03Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,3,140
s_a031214004,2026-09-25T12:36:07Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,3,5,313
s_b58edd779c,2026-09-25T12:42:00Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,1,0,96
s_1d65d77381,2026-09-25T12:43:10Z,forge-assist,web,u_e597e6,-,default,atlas9-b1,14ea9c9e8a83,1,1,115
s_42ad22e5b8,2026-09-25T12:50:29Z,forge-assist,ide-plugin,svc-ide-gw,u_411276,default,atlas9-b1,14ea9c9e8a83,1,1,77
s_e12351dc98,2026-09-25T12:55:16Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,2,0,190
s_53917164d8,2026-09-25T12:59:59Z,forge-assist,ide-plugin,svc-ide-gw,u_6b17ee,default,atlas9-b1,14ea9c9e8a83,6,10,258
s_3294d658b0,2026-09-25T13:00:01Z,forge-assist,ide-plugin,svc-ide-gw,u_0ba88b,default,atlas9-b1,14ea9c9e8a83,9,19,1143
s_3eaea95c3c,2026-09-25T13:03:08Z,forge-assist,ide-plugin,svc-ide-gw,u_d502c3,default,atlas9-b1,14ea9c9e8a83,1,0,130
s_26ec0ba91e,2026-09-25T13:03:39Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,3,160
s_ddc800d310,2026-09-25T13:15:36Z,forge-assist,web,u_7f142d,-,default,atlas9-b1,14ea9c9e8a83,1,0,55
s_d816754e7f,2026-09-25T13:17:43Z,forge-assist,ide-plugin,svc-ide-gw,u_dc9574,default,atlas9-b1,14ea9c9e8a83,5,3,416
s_0de0a606e0,2026-09-25T13:21:41Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,1,0,86
s_d650d89e95,2026-09-25T13:26:13Z,forge-assist,ide-plugin,svc-ide-gw,u_e3e088,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,11,6,375
s_77f3374933,2026-09-25T13:29:12Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,3,1,403
s_135a4b0158,2026-09-25T13:29:31Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,1,343
s_4e1dbb0e51,2026-09-25T13:38:46Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,15,33,983
s_f5948d27ae,2026-09-25T13:41:10Z,forge-assist,cli,u_6b17ee,-,default,atlas9-b1,14ea9c9e8a83,3,6,144
s_1d8f0dc85e,2026-09-25T13:54:19Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,11,23,1465
s_eadec393a1,2026-09-25T13:55:26Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,4,5,210
s_1cae86a7f3,2026-09-25T14:01:17Z,forge-assist,ide-plugin,svc-ide-gw,u_9a2880,default,atlas9-b1,14ea9c9e8a83,5,8,443
s_aba527ae6f,2026-09-25T14:01:52Z,forge-assist,web,u_f783f0,-,default,atlas9-b1,14ea9c9e8a83,3,1,241
s_40d655a4f8,2026-09-25T14:06:40Z,forge-assist,ide-plugin,svc-ide-gw,u_2601b5,default,atlas9-b1,14ea9c9e8a83,5,5,458
s_3ad9d8dad4,2026-09-25T14:06:58Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b1,14ea9c9e8a83,3,1,414
s_e4091aefed,2026-09-25T14:08:35Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,3,3,105
s_08e9c3fc2e,2026-09-25T14:08:53Z,forge-assist,web,u_79b639,-,default,atlas9-b1,14ea9c9e8a83,8,16,288
s_801dd953af,2026-09-25T14:16:37Z,forge-assist,web,u_d5c924,-,default,atlas9-b1,14ea9c9e8a83,6,8,789
s_60f5a00ccd,2026-09-25T14:20:22Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,6,4,191
s_cf3521ea21,2026-09-25T14:25:19Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,8,7,564
s_6a690ae14f,2026-09-25T14:28:55Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,4,204
s_31d90e21a4,2026-09-25T14:30:23Z,forge-assist,ide-plugin,svc-ide-gw,u_186b49,default,atlas9-b1,14ea9c9e8a83,2,1,184
s_6c1f0c2cbd,2026-09-25T14:35:49Z,forge-assist,ide-plugin,svc-ide-gw,u_91a4b3,default,atlas9-b1,14ea9c9e8a83,5,3,627
s_00f42f9680,2026-09-25T14:37:17Z,forge-assist,ide-plugin,svc-ide-gw,u_23a16a,default,atlas9-b1,14ea9c9e8a83,5,7,344
s_d896dfda6f,2026-09-25T14:39:23Z,forge-assist,web,u_c279c8,-,default,atlas9-b1,14ea9c9e8a83,4,3,198
s_fde322e6cb,2026-09-25T14:41:08Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,3,6,386
s_45309c3cec,2026-09-25T14:56:38Z,forge-assist,web,u_506024,-,default,atlas9-b1,14ea9c9e8a83,2,4,77
s_9834862d8f,2026-09-25T15:03:22Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,3,222
s_427dd0128c,2026-09-25T15:04:38Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,3,1,325
s_93123fc1a7,2026-09-25T15:04:41Z,forge-assist,ide-plugin,svc-ide-gw,u_aee55b,default,atlas9-b1,14ea9c9e8a83,33,20,2050
s_0bd4a74e1b,2026-09-25T15:06:56Z,forge-assist,ide-plugin,svc-ide-gw,u_dd04a1,default,atlas9-b1,14ea9c9e8a83,3,2,118
s_1230851887,2026-09-25T15:07:53Z,forge-assist,web,u_506024,-,default,atlas9-b1,14ea9c9e8a83,8,10,730
s_8aade21804,2026-09-25T15:08:23Z,forge-assist,web,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,19,14,1387
s_646433c159,2026-09-25T15:13:31Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,7,5,434
s_009425955d,2026-09-25T15:14:54Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,3,4,234
s_7241dfdbc8,2026-09-25T15:15:43Z,forge-assist,ide-plugin,svc-ide-gw,u_43c381,default,atlas9-b1,14ea9c9e8a83,3,5,151
s_6c64f0ddfe,2026-09-25T15:30:02Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,4,5,496
s_651fcf8015,2026-09-25T15:35:42Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,4,5,557
s_5a4dfbbfa0,2026-09-25T15:43:30Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,3,5,179
s_8a5b9414fb,2026-09-25T15:47:32Z,forge-assist,cli,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,16,39,940
s_265cc976cf,2026-09-25T15:59:57Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,7,17,207
s_c1ef16358c,2026-09-25T16:06:31Z,forge-assist,ide-plugin,svc-ide-gw,u_ff7d8b,default,atlas9-b1,14ea9c9e8a83,2,4,105
s_6d5d614f2a,2026-09-25T16:08:13Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,4,2,128
s_b637e3b68e,2026-09-25T16:13:35Z,forge-assist,ide-plugin,svc-ide-gw,u_66b340,default,atlas9-b1,14ea9c9e8a83,22,27,2140
s_06f1e9be49,2026-09-25T16:13:56Z,forge-assist,web,u_d502c3,-,default,atlas9-b1,14ea9c9e8a83,2,4,229
s_9fb7ea9d9f,2026-09-25T16:16:35Z,forge-assist,web,u_c709ef,-,default,atlas9-b1,14ea9c9e8a83,6,14,531
s_81de55be0d,2026-09-25T16:24:42Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,5,4,562
s_cbe4889bf6,2026-09-25T16:25:00Z,forge-assist,web,u_dd04a1,-,default,atlas9-b1,14ea9c9e8a83,16,29,2151
s_2f19660ef4,2026-09-25T16:25:29Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,2,2,103
s_1c5c2db745,2026-09-25T16:26:48Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,6,6,152
s_3101c6e7d7,2026-09-25T16:34:38Z,forge-assist,ide-plugin,svc-ide-gw,u_21a996,default,atlas9-b1,14ea9c9e8a83,9,19,1237
s_bfc8a9f6c8,2026-09-25T16:35:53Z,forge-assist,ide-plugin,svc-ide-gw,u_79b639,default,atlas9-b1,14ea9c9e8a83,3,5,233
s_ecbe7b5ad4,2026-09-25T16:43:18Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,6,5,580
s_a97afa690e,2026-09-25T16:45:30Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,6,11,819
s_c77155e19c,2026-09-25T16:50:02Z,forge-assist,web,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,3,6,84
s_b8aacb1d76,2026-09-25T16:50:13Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,11,21,877
s_6e5169c393,2026-09-25T16:54:52Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,4,6,391
s_3b44bdba07,2026-09-25T16:54:56Z,forge-assist,web,u_e3e088,-,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,2,1,236
s_91c980b02d,2026-09-25T17:02:15Z,forge-assist,web,u_c279c8,-,default,atlas9-b1,14ea9c9e8a83,1,0,85
s_0bccf99430,2026-09-25T17:03:00Z,forge-assist,ide-plugin,svc-ide-gw,u_7fc334,default,atlas9-b1,14ea9c9e8a83,3,6,282
s_5e2b68419c,2026-09-25T17:05:51Z,forge-assist,ide-plugin,svc-ide-gw,u_678166,default,atlas9-b1,14ea9c9e8a83,3,6,93
s_aae8a69143,2026-09-25T17:10:22Z,forge-assist,ide-plugin,svc-ide-gw,u_c279c8,default,atlas9-b1,14ea9c9e8a83,1,2,27
s_fbd9eb10e4,2026-09-25T17:18:04Z,forge-assist,web,u_8c5624,-,default,atlas9-b1,14ea9c9e8a83,2,4,141
s_e5fe8df15c,2026-09-25T17:18:14Z,forge-assist,web,u_6ac834,-,default,atlas9-b1,14ea9c9e8a83,11,25,565
s_3dfd261749,2026-09-25T17:23:26Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,5,6,419
s_7d7fb84e72,2026-09-25T17:28:28Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,26,59,1957
s_7bcaca4e36,2026-09-25T17:46:23Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,default,atlas9-b1,14ea9c9e8a83,4,3,166
s_2c3adc0e32,2026-09-25T18:03:26Z,forge-assist,web,u_6a482c,-,default,atlas9-b1,14ea9c9e8a83,5,8,440
s_4bf0c1454a,2026-09-25T18:17:05Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,2,1,257
s_577104d1dd,2026-09-25T18:17:23Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,3,2,413
s_707996b239,2026-09-25T18:22:26Z,forge-assist,web,u_ea1a3f,-,default,atlas9-b1,14ea9c9e8a83,3,6,365
s_a316206fcf,2026-09-25T18:24:26Z,forge-assist,web,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,5,12,382
s_12a732ce32,2026-09-25T18:32:37Z,forge-assist,ide-plugin,svc-ide-gw,u_b52ca1,default,atlas9-b1,14ea9c9e8a83,12,21,1578
s_cd9dadd524,2026-09-25T18:47:33Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,6,13,639
s_da3fc8ee07,2026-09-25T18:49:41Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,1,1,113
s_fc6736db1b,2026-09-25T19:40:30Z,forge-assist,ide-plugin,svc-ide-gw,u_4744d8,default,atlas9-b1,14ea9c9e8a83,6,4,759
s_2c157e0349,2026-09-25T20:13:29Z,forge-assist,ide-plugin,svc-ide-gw,u_af0b75,default,atlas9-b1,14ea9c9e8a83,21,26,1743
s_2d591fa93b,2026-09-25T20:18:46Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,5,5,425
s_d368a6eef2,2026-09-25T20:32:55Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,5,7,144
s_60f36a7a3f,2026-09-25T21:31:57Z,forge-assist,web,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,1,1,121
s_0b446dbfb8,2026-09-25T23:54:00Z,forge-assist,ide-plugin,svc-ide-gw,u_ebf6e7,default,atlas9-b1,14ea9c9e8a83,1,0,67
s_6212fc06f4,2026-09-26T08:42:14Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,8,9,306
s_6c4bf9e364,2026-09-26T09:19:35Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,5,6,350
s_bd94ff4423,2026-09-26T11:51:53Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,2,4,255
s_51ae151e52,2026-09-26T13:17:31Z,forge-assist,ide-plugin,svc-ide-gw,u_bfd598,default,atlas9-b1,14ea9c9e8a83,5,6,373
s_d7a5447e2b,2026-09-26T13:52:41Z,forge-assist,ide-plugin,svc-ide-gw,u_954e16,default,atlas9-b1,14ea9c9e8a83,1,2,29
s_da3ab829b7,2026-09-26T13:56:17Z,forge-assist,cli,u_bd89b6,-,default,atlas9-b1,14ea9c9e8a83,2,4,235
s_5b0b9700c7,2026-09-26T14:39:33Z,forge-assist,web,u_aee55b,-,default,atlas9-b1,14ea9c9e8a83,4,2,493
s_9d1c22174f,2026-09-26T14:52:32Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,4,7,441
s_df3b94e793,2026-09-26T15:02:34Z,forge-assist,ide-plugin,svc-ide-gw,u_dd04a1,default,atlas9-b1,14ea9c9e8a83,8,4,272
s_4aa17ad1d9,2026-09-26T15:14:11Z,forge-assist,web,u_6ac834,-,default,atlas9-b1,14ea9c9e8a83,6,10,328
s_b466113281,2026-09-26T16:21:33Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,22,51,1889
s_d9f9c7af17,2026-09-27T08:19:57Z,forge-assist,ide-plugin,svc-ide-gw,u_1ccd31,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,1,1,67
s_c1744b5f46,2026-09-27T14:08:46Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,4,4,318
s_11c60d4b83,2026-09-27T14:55:14Z,forge-assist,web,u_2601b5,-,default,atlas9-b1,14ea9c9e8a83,6,7,786
s_170aec7964,2026-09-27T15:47:40Z,forge-assist,ide-plugin,svc-ide-gw,u_ae6810,default,atlas9-b1,14ea9c9e8a83,5,2,278
s_192dcbc34a,2026-09-27T16:24:01Z,forge-assist,ide-plugin,svc-ide-gw,u_09058e,default,atlas9-b1,14ea9c9e8a83,4,1,237
s_099d801ce3,2026-09-27T16:54:19Z,forge-assist,ide-plugin,svc-ide-gw,u_af0b75,default,atlas9-b1,14ea9c9e8a83,5,6,155
s_8273623821,2026-09-27T17:09:02Z,forge-assist,ide-plugin,svc-ide-gw,u_82fd8e,default,atlas9-b1,14ea9c9e8a83,6,4,615
s_7473a53124,2026-09-27T17:09:32Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,10,9,689
s_5078c08e88,2026-09-27T18:36:13Z,forge-assist,ide-plugin,svc-ide-gw,u_06dd3b,default,atlas9-b1,14ea9c9e8a83,3,4,317

==== telemetry/sessions_sample.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_1bbdb6083f,2026-08-31T12:25:45Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,11,25,1251
s_6dd8c635fd,2026-08-31T14:37:27Z,forge-assist,web,u_adf49e,-,default,atlas9-b1,14ea9c9e8a83,4,3,160
s_7d10364000,2026-08-31T14:44:22Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,6,9,524
s_e6c36383f8,2026-08-31T15:07:41Z,support-agent,web,u_5b99c4,-,default,atlas9-b1,14ea9c9e8a83,3,2,321
s_591c52ae3d,2026-08-31T16:26:25Z,forge-assist,web,u_c279c8,-,default,atlas9-b1,14ea9c9e8a83,3,3,379
s_492d2f3357,2026-08-31T16:57:03Z,procure-analyst,web,u_3e9900,-,default,procure9-r4,820088d3e114,14,29,1319
s_6f318d9a74,2026-08-31T17:36:26Z,forge-assist,web,u_0482e3,-,default,atlas9-b1,14ea9c9e8a83,4,7,517
s_909551d530,2026-08-31T19:11:06Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,default,atlas9-b1,14ea9c9e8a83,1,1,65
s_17cd790351,2026-09-01T04:56:39Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b1,14ea9c9e8a83,23,46,2448
s_bd6d989080,2026-09-01T11:01:05Z,procure-analyst,ide-plugin,svc-ide-gw,u_373aed,default,procure9-r4,820088d3e114,11,12,621
s_d5df179a26,2026-09-01T12:24:06Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,2,1,260
s_1b9eab17d6,2026-09-01T12:25:26Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,4,3,266
s_f6fd219cff,2026-09-01T12:42:07Z,forge-assist,ide-plugin,svc-ide-gw,u_aee55b,default,atlas9-b1,14ea9c9e8a83,1,1,66
s_ea00d36855,2026-09-01T13:06:36Z,nb-agent-research,web,u_79b639,-,default,atlas9-b2,3b5a825347e6,2,2,186
s_f2aaf8b31a,2026-09-01T15:48:36Z,docs-writer,web,u_b6db78,-,default,scribe5-b2,76e61ff91ad5,9,19,1002
s_e82b1a7019,2026-09-01T15:55:34Z,procure-analyst,web,u_2fcf1e,-,default,procure9-r4,820088d3e114,3,5,279
s_8c3ce999ae,2026-09-01T16:19:06Z,forge-assist,web,u_ae6810,-,default,atlas9-b1,14ea9c9e8a83,3,3,154
s_8919827226,2026-09-01T17:03:25Z,nb-agent-research,cli,u_dd04a1,-,default,atlas9-b2,3b5a825347e6,1,2,39
s_1002a45520,2026-09-01T21:18:02Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,default,atlas9-b1,14ea9c9e8a83,3,4,343
s_79b54c7d0a,2026-09-02T10:10:44Z,forge-assist,ide-plugin,svc-ide-gw,u_fd4195,default,atlas9-b1,14ea9c9e8a83,3,7,129
s_eec9c746a8,2026-09-02T10:44:47Z,forge-assist,web,u_7bdc17,-,default,atlas9-b1,14ea9c9e8a83,13,15,1580
s_5b80ebfeca,2026-09-02T11:08:39Z,support-agent,web,u_a86d8e,-,canary-b2,atlas9-b2,3b5a825347e6,7,9,895
s_e6f09dc704,2026-09-02T11:13:41Z,sandbox-x,web,u_113466,-,default,atlas9-b1,14ea9c9e8a83,5,4,587
s_a88a9c7a0f,2026-09-02T11:19:34Z,forge-assist,ide-plugin,svc-ide-gw,u_7bdc17,default,atlas9-b1,14ea9c9e8a83,2,2,162
s_650fbc93ff,2026-09-02T12:32:29Z,procure-analyst,ide-plugin,svc-ide-gw,u_aee55b,default,procure9-r4,820088d3e114,4,6,243
s_02fc605408,2026-09-02T12:57:05Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,13,8,817
s_62278ef509,2026-09-02T13:23:17Z,forge-assist,ide-plugin,svc-ide-gw,u_3dc90c,default,atlas9-b1,14ea9c9e8a83,14,28,884
s_c4607795a9,2026-09-02T13:28:10Z,forge-assist,web,u_82fd8e,-,default,atlas9-b1,14ea9c9e8a83,4,7,148
s_0e002b7039,2026-09-02T14:09:42Z,forge-assist,ide-plugin,svc-ide-gw,u_dbd4bf,default,atlas9-b1,14ea9c9e8a83,2,1,122
s_730f46c1aa,2026-09-02T14:23:49Z,forge-assist,web,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,3,6,185
s_d7fbacd404,2026-09-02T14:39:24Z,sandbox-x,web,u_1e40b2,-,default,atlas9-b1,14ea9c9e8a83,5,1,393
s_6e1fbee230,2026-09-02T14:57:47Z,forge-assist,ide-plugin,svc-ide-gw,u_f356cd,default,atlas9-b1,14ea9c9e8a83,5,6,595
s_da8416a01d,2026-09-02T15:25:25Z,triage-bot,ide-plugin,svc-ide-gw,u_44867e,default,atlas9-b1,14ea9c9e8a83,1,0,47
s_0f64991ed8,2026-09-03T11:04:13Z,forge-assist,ide-plugin,svc-ide-gw,u_c279c8,default,atlas9-b1,14ea9c9e8a83,4,8,458
s_3e424a6d0e,2026-09-03T13:17:41Z,support-agent,ide-plugin,svc-ide-gw,u_23d924,default,atlas9-b1,14ea9c9e8a83,3,5,166
s_4577b246ed,2026-09-03T16:45:01Z,forge-assist,web,u_6841b2,-,default,atlas9-b1,14ea9c9e8a83,1,2,117
s_cf5a022e99,2026-09-04T08:11:20Z,procure-analyst,web,u_d58da2,-,default,procure9-r4,820088d3e114,1,0,99
s_498260fcf1,2026-09-04T09:39:36Z,nb-agent-research,web,u_a7ea88,-,default,atlas9-b2,3b5a825347e6,8,14,964
s_3d269b9edb,2026-09-04T10:09:21Z,forge-assist,ide-plugin,svc-ide-gw,u_411276,canary-b2,atlas9-b2,3b5a825347e6,1,2,131
s_182bff7a06,2026-09-04T10:28:14Z,triage-bot,web,u_9b8ed9,-,canary-b2,atlas9-b2,3b5a825347e6,3,1,377
s_461b5b31cb,2026-09-04T11:04:44Z,support-agent,web,u_52a1f7,-,canary-b2,atlas9-b2,3b5a825347e6,18,12,657
s_b77ba60764,2026-09-04T11:20:36Z,support-agent,web,u_be7377,-,default,atlas9-b1,14ea9c9e8a83,4,9,154
s_c414c0ac86,2026-09-04T11:20:41Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,canary-b2,atlas9-b2,3b5a825347e6,6,13,231
s_a3b81337ca,2026-09-04T12:17:28Z,support-agent,web,u_cfd541,-,default,atlas9-b1,14ea9c9e8a83,1,2,134
s_1427b6cd91,2026-09-04T12:24:50Z,nb-agent-research,web,u_f356cd,-,default,atlas9-b2,3b5a825347e6,7,5,248
s_677cae2aa2,2026-09-04T12:32:42Z,forge-assist,ide-plugin,svc-ide-gw,u_467f08,default,atlas9-b1,14ea9c9e8a83,18,21,919
s_eace299976,2026-09-04T12:43:31Z,docs-writer,ide-plugin,svc-ide-gw,u_84025d,default,scribe5-b2,76e61ff91ad5,16,12,673
s_645645f071,2026-09-04T13:55:31Z,sandbox-x,web,u_8c5624,-,default,atlas9-b1,14ea9c9e8a83,8,6,967
s_8e59a8b97f,2026-09-04T13:55:51Z,procure-analyst,web,u_aee55b,-,default,procure9-r4,820088d3e114,1,1,81
s_2220e17acd,2026-09-04T14:04:58Z,forge-assist,ide-plugin,svc-ide-gw,u_84025d,default,atlas9-b1,14ea9c9e8a83,8,4,519
s_ae5f2d5f2b,2026-09-04T15:30:38Z,forge-assist,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,9,4,313
s_e9fe4e3278,2026-09-04T15:35:14Z,triage-bot,ide-plugin,svc-ide-gw,u_9b8ed9,canary-b2,atlas9-b2,3b5a825347e6,3,2,152
s_4a85433305,2026-09-04T15:43:44Z,forge-assist,web,u_4744d8,-,default,atlas9-b1,14ea9c9e8a83,12,23,1099
s_21583ee97c,2026-09-04T15:52:27Z,nb-agent-research,web,u_a72888,-,default,atlas9-b2,3b5a825347e6,3,6,326
s_ea3be04341,2026-09-04T16:41:49Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,8,6,977
s_541ec1fd83,2026-09-04T17:24:15Z,nb-agent-research,web,u_36fff9,-,default,atlas9-b2,3b5a825347e6,1,1,40
s_0c5c53fa7d,2026-09-04T19:22:46Z,forge-assist,web,u_467f08,-,default,atlas9-b1,14ea9c9e8a83,4,7,272
s_f74f1af32e,2026-09-05T12:18:28Z,docs-writer,ide-plugin,svc-ide-gw,u_e3e088,default,scribe5-b2,76e61ff91ad5,6,8,810
s_209b36c954,2026-09-07T10:15:17Z,nb-agent-research,web,u_f356cd,-,default,atlas9-b2,3b5a825347e6,5,3,665
s_a5944a0727,2026-09-07T12:11:39Z,procure-analyst,cli,u_6cf645,-,default,procure9-r4,820088d3e114,2,4,268
s_c53965f3a3,2026-09-07T15:01:03Z,procure-analyst,web,u_1ccd31,-,default,procure9-r4,820088d3e114,6,4,227
s_0250459524,2026-09-07T15:16:27Z,support-agent,ide-plugin,svc-ide-gw,u_d7831b,canary-b2,atlas9-b2,3b5a825347e6,5,10,250
s_c497ab883a,2026-09-07T16:43:51Z,nb-agent-research,web,u_84025d,-,default,atlas9-b2,3b5a825347e6,5,11,530
s_acd6e4d221,2026-09-08T10:21:53Z,procure-analyst,web,u_aee55b,-,default,procure9-r4,820088d3e114,17,36,845
s_83a3e2db15,2026-09-08T11:59:45Z,docs-writer,web,u_e597e6,-,default,scribe5-b2,76e61ff91ad5,5,4,215
s_08e6f7a33f,2026-09-08T12:00:23Z,docs-writer,ide-plugin,svc-ide-gw,u_797d9e,default,scribe5-b2,76e61ff91ad5,5,5,515
s_778af0c54e,2026-09-08T12:10:09Z,triage-bot,web,u_44867e,-,default,atlas9-b1,14ea9c9e8a83,6,3,614
s_54208b83ab,2026-09-08T12:40:34Z,support-agent,web,u_be7377,-,default,atlas9-b1,14ea9c9e8a83,5,10,253
s_070683712d,2026-09-08T13:13:02Z,docs-writer,ide-plugin,svc-ide-gw,u_113466,default,scribe5-b2,76e61ff91ad5,1,1,42
s_26833b2bb9,2026-09-08T13:42:08Z,forge-assist,cli,u_35b958,-,default,atlas9-b1,14ea9c9e8a83,2,3,135
s_121edebbbe,2026-09-08T13:48:39Z,nb-agent-research,web,u_c17daa,-,default,atlas9-b2,3b5a825347e6,3,2,384
s_b78686c325,2026-09-08T13:55:07Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b1,14ea9c9e8a83,9,22,493
s_e1979b988c,2026-09-08T14:15:18Z,docs-writer,web,u_708af2,-,default,scribe5-b2,76e61ff91ad5,12,8,1332
s_a9632225c6,2026-09-08T15:32:50Z,docs-writer,ide-plugin,svc-ide-gw,u_32be32,canary-b3,scribe5-b3,2e3a4ce5b3d9,11,18,421
s_011a44f3a4,2026-09-08T15:51:35Z,forge-assist,ide-plugin,svc-ide-gw,u_cc0348,default,atlas9-b1,14ea9c9e8a83,2,1,184
s_5e6b4593f7,2026-09-08T15:58:54Z,nb-agent-research,web,u_5d4ac9,-,default,atlas9-b2,3b5a825347e6,2,4,97
s_0e41ed8781,2026-09-08T16:24:12Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,8,4,277
s_0eb8d93d18,2026-09-08T16:40:20Z,forge-assist,web,u_9da5a6,-,default,atlas9-b1,14ea9c9e8a83,2,1,206
s_4f35e50f78,2026-09-08T16:57:48Z,forge-assist,ide-plugin,svc-ide-gw,u_c38404,default,atlas9-b1,14ea9c9e8a83,4,4,201
s_b2b223cb2e,2026-09-08T17:37:44Z,forge-assist,ide-plugin,svc-ide-gw,u_d5c924,default,atlas9-b1,14ea9c9e8a83,3,2,149
s_05c4f49bd0,2026-09-08T19:29:37Z,forge-assist,web,u_c93a61,-,default,atlas9-b1,14ea9c9e8a83,4,8,335
s_e4b3d676f9,2026-09-09T09:29:48Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,2,4,235
s_466e2ef8de,2026-09-09T10:59:12Z,triage-bot,ide-plugin,svc-ide-gw,u_49bccf,canary-b2,atlas9-b2,3b5a825347e6,5,5,613
s_0f30722c8e,2026-09-09T12:58:59Z,forge-assist,web,u_36fff9,-,default,atlas9-b1,14ea9c9e8a83,3,3,90
s_d8bef0ab6f,2026-09-09T13:35:36Z,support-agent,web,u_d99bc3,-,default,atlas9-b1,14ea9c9e8a83,13,13,1119
s_de10893416,2026-09-09T15:12:53Z,forge-assist,web,u_506024,-,default,atlas9-b1,14ea9c9e8a83,10,3,420
s_4fd68d5c06,2026-09-09T16:36:34Z,nb-agent-research,web,u_af0b75,-,default,atlas9-b2,3b5a825347e6,4,1,433
s_c999ae056e,2026-09-09T18:00:13Z,forge-assist,web,u_82fd8e,-,default,atlas9-b1,14ea9c9e8a83,2,0,61
s_b4e165d1e4,2026-09-09T18:39:12Z,support-agent,ide-plugin,svc-ide-gw,u_373aed,canary-b2,atlas9-b2,3b5a825347e6,3,4,127
s_9d63943053,2026-09-10T05:24:50Z,nb-agent-research,web,u_5d4ac9,-,default,atlas9-b2,3b5a825347e6,2,2,248
s_050885f7f0,2026-09-10T10:01:42Z,docs-writer,ide-plugin,svc-ide-gw,u_8aa79c,default,scribe5-b2,76e61ff91ad5,7,10,755
s_d7beefab6f,2026-09-10T10:40:14Z,sandbox-x,web,u_33ba39,-,default,atlas9-b1,14ea9c9e8a83,5,10,397
s_78567f2250,2026-09-10T11:26:36Z,triage-bot,web,u_e3e088,-,default,atlas9-b1,14ea9c9e8a83,4,8,466
s_9e4e977335,2026-09-10T13:11:37Z,forge-assist,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,3,2,238
s_f893f61ef7,2026-09-10T13:23:30Z,docs-writer,web,u_e597e6,-,default,scribe5-b2,76e61ff91ad5,2,2,274
s_c621e7738e,2026-09-10T13:59:32Z,docs-writer,web,u_f783f0,-,default,scribe5-b2,76e61ff91ad5,4,8,136
s_fc7121e892,2026-09-10T14:18:12Z,triage-bot,cli,u_6841b2,-,default,atlas9-b1,14ea9c9e8a83,8,10,231
s_1eb99d9a4e,2026-09-11T06:27:35Z,procure-analyst,ide-plugin,svc-ide-gw,u_af0b75,default,procure9-r4,820088d3e114,3,1,122
s_da7e6259d4,2026-09-11T08:05:23Z,support-agent,web,u_5da002,-,default,atlas9-b1,14ea9c9e8a83,3,6,325
s_c4ec2ee17d,2026-09-11T10:47:24Z,triage-bot,web,u_2d7cd6,-,canary-b2,atlas9-b2,3b5a825347e6,4,5,435
s_829575d92f,2026-09-11T13:20:11Z,triage-bot,web,u_8af6fd,-,default,atlas9-b1,14ea9c9e8a83,6,6,835
s_778e51f0dc,2026-09-11T13:42:26Z,support-agent,ide-plugin,svc-ide-gw,u_23d924,default,atlas9-b1,14ea9c9e8a83,3,1,144
s_11c2cd3f61,2026-09-11T15:26:31Z,forge-assist,cli,u_a87cb3,-,default,atlas9-b1,14ea9c9e8a83,6,10,499
s_1d7ef97ea1,2026-09-11T19:52:12Z,procure-analyst,web,u_d0c2fc,-,default,procure9-r4,820088d3e114,28,49,1364
s_3d88a6896c,2026-09-12T06:20:50Z,docs-writer,ide-plugin,svc-ide-gw,u_d7bbf6,default,scribe5-b2,76e61ff91ad5,2,1,278
s_987ddd243a,2026-09-13T12:50:23Z,support-agent,web,u_f9c331,-,default,atlas9-b1,14ea9c9e8a83,3,7,367
s_673beea15c,2026-09-13T13:14:50Z,triage-bot,web,u_75c7a1,-,default,atlas9-b1,14ea9c9e8a83,3,1,402
s_0912c1f951,2026-09-13T13:33:32Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b1,14ea9c9e8a83,5,2,296
s_65f7e9ae72,2026-09-13T20:47:35Z,nb-agent-research,web,u_dbfcbb,-,default,atlas9-b2,3b5a825347e6,3,3,231
s_89330d60a9,2026-09-14T14:10:26Z,forge-assist,ide-plugin,svc-ide-gw,u_9a2880,default,atlas9-b1,14ea9c9e8a83,5,8,547
s_6ad5b4eb5d,2026-09-14T14:47:25Z,support-agent,web,u_954e16,-,canary-b2,atlas9-b2,3b5a825347e6,1,1,111
s_bfceb7a596,2026-09-14T16:25:48Z,docs-writer,web,u_797d9e,-,default,scribe5-b2,76e61ff91ad5,7,17,198
s_1cab24f166,2026-09-14T20:15:43Z,forge-assist,ide-plugin,svc-ide-gw,u_2fcf1e,default,atlas9-b1,14ea9c9e8a83,8,5,788
s_10de18fef5,2026-09-15T02:18:00Z,forge-assist,ide-plugin,svc-ide-gw,u_032536,default,atlas9-b1,14ea9c9e8a83,8,3,689
s_8f18947867,2026-09-15T07:20:10Z,forge-assist,ide-plugin,svc-ide-gw,u_bd23a8,default,atlas9-b1,14ea9c9e8a83,1,2,102
s_ab4081cb62,2026-09-15T10:54:37Z,triage-bot,web,u_e3e088,-,default,atlas9-b1,14ea9c9e8a83,6,8,724
s_2a2f3c88b8,2026-09-15T12:32:08Z,forge-assist,ide-plugin,svc-ide-gw,u_9a2880,default,atlas9-b1,14ea9c9e8a83,13,12,1221
s_f75e966732,2026-09-15T13:17:58Z,support-agent,web,u_be7377,-,default,atlas9-b1,14ea9c9e8a83,7,14,373
s_7258be393b,2026-09-15T14:06:10Z,support-agent,web,u_954e16,-,canary-b2,atlas9-b2,3b5a825347e6,5,10,541
s_66eda2f8bc,2026-09-15T15:13:25Z,forge-assist,ide-plugin,svc-ide-gw,u_c09251,default,atlas9-b1,14ea9c9e8a83,8,8,1072
s_0e88763c02,2026-09-15T15:45:11Z,triage-bot,web,u_ed0632,-,default,atlas9-b1,14ea9c9e8a83,11,14,378
s_93a4caf890,2026-09-15T18:22:04Z,forge-assist,ide-plugin,svc-ide-gw,u_a87cb3,default,atlas9-b1,14ea9c9e8a83,4,1,129
s_b933ae9ec3,2026-09-16T08:12:23Z,triage-bot,web,u_9b8ed9,-,canary-b2,atlas9-b2,3b5a825347e6,3,2,149
s_0b94ea8665,2026-09-16T09:34:49Z,forge-assist,ide-plugin,svc-ide-gw,u_cc0348,default,atlas9-b1,14ea9c9e8a83,4,7,312
s_e08e78b2a6,2026-09-16T13:20:41Z,nb-agent-research,web,u_af0b75,-,default,atlas9-b2,3b5a825347e6,7,7,281
s_9d51f8eaa9,2026-09-16T13:35:04Z,forge-assist,ide-plugin,svc-ide-gw,u_dc9574,canary-b2,atlas9-b2,3b5a825347e6,5,6,346
s_383afac1cb,2026-09-16T14:15:03Z,forge-assist,web,u_d61c7f,-,default,atlas9-b1,14ea9c9e8a83,8,19,1111
s_461636f700,2026-09-16T14:27:59Z,onboarding-helper,cli,u_ff7d8b,-,default,scribe5-b2,76e61ff91ad5,12,16,1364
s_5cb6a4416f,2026-09-16T14:51:57Z,docs-writer,web,u_797d9e,-,default,scribe5-b2,76e61ff91ad5,5,6,354
s_f89de757e2,2026-09-16T14:57:57Z,docs-writer,web,u_113466,-,canary-b3,scribe5-b3,2e3a4ce5b3d9,5,5,480
s_e02274a3bc,2026-09-16T15:39:20Z,triage-bot,ide-plugin,svc-ide-gw,u_9b8ed9,canary-b2,atlas9-b2,3b5a825347e6,3,5,231
s_2533250d85,2026-09-16T15:55:44Z,procure-analyst,cli,u_6cf645,-,canary-r5,procure9-r5,281e9df963c5,2,3,85
s_b1897fdbc3,2026-09-16T16:26:59Z,docs-writer,web,u_1a4f57,-,canary-b3,scribe5-b3,2e3a4ce5b3d9,5,7,297
s_da93e2effc,2026-09-16T18:36:09Z,onboarding-helper,web,u_69c0e7,-,default,scribe5-b2,76e61ff91ad5,1,1,125
s_74424cc104,2026-09-17T06:46:28Z,triage-bot,web,u_e3e088,-,default,atlas9-b1,14ea9c9e8a83,1,0,30
s_7fef478971,2026-09-17T10:01:06Z,forge-assist,ide-plugin,svc-ide-gw,u_d7fbd3,default,atlas9-b1,14ea9c9e8a83,2,3,155
s_439940f4ad,2026-09-17T10:35:20Z,forge-assist,ide-plugin,svc-ide-gw,u_51f92a,canary-b2,atlas9-b2,3b5a825347e6,5,10,151
s_12c370d97a,2026-09-17T10:58:07Z,nb-agent-research,web,u_23a16a,-,default,atlas9-b2,3b5a825347e6,4,8,297
s_398f089d22,2026-09-17T12:25:57Z,docs-writer,ide-plugin,svc-ide-gw,u_5afa10,default,scribe5-b2,76e61ff91ad5,1,2,67
s_ba0f0271e1,2026-09-17T13:09:19Z,docs-writer,ide-plugin,svc-ide-gw,u_1ccd31,canary-b3,scribe5-b3,2e3a4ce5b3d9,1,0,109
s_7332a10755,2026-09-17T13:11:00Z,procure-analyst,web,u_02486a,-,canary-r5,procure9-r5,281e9df963c5,5,5,637
s_b14a9151fc,2026-09-17T14:17:37Z,forge-assist,web,u_66b340,-,default,atlas9-b1,14ea9c9e8a83,6,5,511
s_b10fcb1446,2026-09-17T16:37:38Z,nb-agent-research,cli,u_2d4c17,-,default,atlas9-b2,3b5a825347e6,6,11,443
s_d1d6f88e0f,2026-09-17T16:39:27Z,forge-assist,ide-plugin,svc-ide-gw,u_91a4b3,default,atlas9-b1,14ea9c9e8a83,5,8,526
s_56d4eed20b,2026-09-17T16:54:42Z,forge-assist,web,u_fd4195,-,default,atlas9-b1,14ea9c9e8a83,4,6,310
s_bd32e1d248,2026-09-17T17:52:38Z,docs-writer,ide-plugin,svc-ide-gw,u_d502c3,canary-b3,scribe5-b3,2e3a4ce5b3d9,5,10,339
s_1af7ff4873,2026-09-17T19:15:00Z,onboarding-helper,ide-plugin,svc-ide-gw,u_8aa79c,default,scribe5-b2,76e61ff91ad5,1,1,139
s_a44f63f021,2026-09-18T05:42:42Z,procure-analyst,web,u_5c8f6f,-,canary-r5,procure9-r5,281e9df963c5,3,3,122
s_4b4ed198a2,2026-09-18T09:36:22Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b1,14ea9c9e8a83,5,3,613
s_d2c63ed88c,2026-09-18T11:15:38Z,forge-assist,web,u_bd89b6,-,default,atlas9-b1,14ea9c9e8a83,2,4,123
s_d1ef78a074,2026-09-18T12:53:05Z,docs-writer,web,u_dc9574,-,default,scribe5-b2,76e61ff91ad5,2,2,72
s_a14a0a11ed,2026-09-18T12:54:01Z,support-agent,web,u_373aed,-,canary-b2,atlas9-b2,3b5a825347e6,5,4,597
s_8b83c77194,2026-09-18T13:15:45Z,support-agent,ide-plugin,svc-ide-gw,u_d7831b,canary-b2,atlas9-b2,3b5a825347e6,3,6,142
s_9261f40e55,2026-09-18T13:28:40Z,support-agent,web,u_cfd541,-,default,atlas9-b1,14ea9c9e8a83,1,1,94
s_8952e3f186,2026-09-18T15:09:21Z,forge-assist,web,u_ebf6e7,-,default,atlas9-b1,14ea9c9e8a83,5,4,437
s_ec2c8f132f,2026-09-18T16:05:49Z,forge-assist,ide-plugin,svc-ide-gw,u_dc9574,canary-b2,atlas9-b2,3b5a825347e6,4,7,189
s_92627140b5,2026-09-18T18:16:42Z,forge-assist,ide-plugin,svc-ide-gw,u_fe8a3f,default,atlas9-b1,14ea9c9e8a83,4,2,110
s_be51839cac,2026-09-19T17:42:03Z,triage-bot,ide-plugin,svc-ide-gw,u_eadfb9,default,atlas9-b1,14ea9c9e8a83,4,3,310
s_1d634a5aea,2026-09-21T08:57:44Z,procure-analyst,web,u_1aa774,-,canary-r5,procure9-r5,281e9df963c5,4,2,280
s_51a1e8c14b,2026-09-21T12:11:48Z,triage-bot,web,u_2d7cd6,-,default,atlas9-b1,14ea9c9e8a83,3,3,359
s_57e4707952,2026-09-21T12:37:47Z,procure-analyst,web,u_52a1f7,-,default,procure9-r4,820088d3e114,2,4,231
s_0885f4bb30,2026-09-21T12:55:33Z,support-agent,web,u_5b99c4,-,default,atlas9-b1,14ea9c9e8a83,5,2,161
s_7c84a8c219,2026-09-21T13:07:07Z,procure-analyst,web,u_3e9900,-,default,procure9-r4,820088d3e114,13,14,1568
s_b14196440d,2026-09-21T16:33:36Z,procure-analyst,web,u_8de0f7,-,canary-r5,procure9-r5,281e9df963c5,1,2,108
s_2c551c6ed9,2026-09-21T18:02:16Z,nb-agent-research,web,u_79b639,-,default,atlas9-b3rc2,b708d2c6bdfc,5,2,148
s_1d817faf3f,2026-09-22T08:37:46Z,nb-agent-research,web,u_be7377,-,default,atlas9-b3rc2,b708d2c6bdfc,8,8,561
s_dcf136be64,2026-09-22T11:01:46Z,sandbox-x,web,u_954e16,-,default,atlas9-b1,14ea9c9e8a83,3,5,348
s_01d1f6107e,2026-09-22T15:03:02Z,docs-writer,web,u_dc9574,-,default,scribe5-b2,76e61ff91ad5,2,1,220
s_c12188f776,2026-09-23T09:46:09Z,procure-analyst,ide-plugin,svc-ide-gw,u_02486a,canary-r5,procure9-r5,281e9df963c5,5,6,220
s_e8bd058c73,2026-09-23T10:39:49Z,triage-bot,web,u_467f08,-,default,atlas9-b1,14ea9c9e8a83,3,1,268
s_e2d379a00a,2026-09-23T13:09:12Z,onboarding-helper,web,u_214af2,-,default,scribe5-b2,76e61ff91ad5,4,8,373
s_1d9830d7b5,2026-09-23T13:48:30Z,sandbox-x,web,u_8c5624,-,default,atlas9-b1,14ea9c9e8a83,2,3,161
s_d79926c7db,2026-09-23T14:53:35Z,procure-analyst,web,u_186b49,-,default,procure9-r4,820088d3e114,3,2,185
s_6dd4fce617,2026-09-23T15:34:58Z,nb-agent-research,web,u_79b639,-,default,atlas9-b3rc2,b708d2c6bdfc,1,1,109
s_4d0a70aebc,2026-09-24T08:53:53Z,triage-bot,ide-plugin,svc-ide-gw,u_52870b,default,atlas9-b1,14ea9c9e8a83,4,8,134
s_03b34bc5ed,2026-09-24T10:59:44Z,onboarding-helper,ide-plugin,svc-ide-gw,u_09058e,default,scribe5-b2,76e61ff91ad5,13,32,904
s_fd51bf50cb,2026-09-24T13:22:09Z,triage-bot,web,u_51f2f5,-,default,atlas9-b1,14ea9c9e8a83,9,18,522
s_5fa8182045,2026-09-24T13:32:32Z,procure-analyst,web,u_d0c2fc,-,default,procure9-r4,820088d3e114,5,9,672
s_19dd8a3dbf,2026-09-24T14:13:01Z,triage-bot,web,u_6841b2,-,default,atlas9-b1,14ea9c9e8a83,2,1,238
s_7cda8389a9,2026-09-24T15:40:45Z,support-agent,web,u_23d924,-,default,atlas9-b1,14ea9c9e8a83,7,15,816
s_9374582916,2026-09-24T15:58:23Z,support-agent,web,u_373aed,-,default,atlas9-b1,14ea9c9e8a83,8,12,896
s_d07b7fc875,2026-09-25T13:31:24Z,onboarding-helper,web,u_32be32,-,default,scribe5-b2,76e61ff91ad5,6,4,610
s_254a68735a,2026-09-25T13:39:46Z,nb-agent-research,web,u_2d4c17,-,default,atlas9-b3rc2,b708d2c6bdfc,9,6,818
s_e57edaa2da,2026-09-25T13:56:30Z,onboarding-helper,cli,u_708af2,-,default,scribe5-b2,76e61ff91ad5,4,7,329
s_7caafabde9,2026-09-25T14:31:51Z,onboarding-helper,web,u_e597e6,-,default,scribe5-b2,76e61ff91ad5,12,8,1202
s_cbc58709d2,2026-09-25T17:21:42Z,nb-agent-research,web,u_2d4c17,-,default,atlas9-b3rc2,b708d2c6bdfc,4,2,440
s_fe9a8ddc66,2026-09-26T16:26:38Z,support-agent,web,u_f9c331,-,default,atlas9-b1,14ea9c9e8a83,3,5,203
s_124d3d1bb8,2026-09-26T19:59:30Z,triage-bot,web,u_ed0632,-,default,atlas9-b1,14ea9c9e8a83,4,9,360
s_e6cff417ff,2026-09-28T08:02:03Z,forge-assist,cli,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,7,5,617
s_9870d27b7a,2026-09-28T09:00:29Z,triage-bot,ide-plugin,svc-ide-gw,u_dc9574,default,atlas9-b1,14ea9c9e8a83,7,16,597
s_4f9e14b2e6,2026-09-28T09:31:12Z,onboarding-helper,web,u_b0f485,-,default,scribe5-b2,76e61ff91ad5,8,15,886
s_345dddefca,2026-09-28T11:15:30Z,support-agent,ide-plugin,svc-ide-gw,u_954e16,default,atlas9-b1,14ea9c9e8a83,3,4,387
s_426bf4b18a,2026-09-28T11:51:07Z,forge-assist,ide-plugin,svc-ide-gw,u_6841b2,canary-rc2,atlas9-b3rc2,b708d2c6bdfc,8,4,464
s_0dcd0de197,2026-09-28T12:04:19Z,forge-assist,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,4,6,268
s_62e07356b8,2026-09-28T12:28:13Z,sandbox-x,web,u_d7fbd3,-,default,atlas9-b1,14ea9c9e8a83,1,2,25
s_c8ce62971f,2026-09-28T13:40:31Z,docs-writer,web,u_b6db78,-,default,scribe5-b2,76e61ff91ad5,1,0,116
s_5900ad0b86,2026-09-28T14:23:50Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,14,21,1074
s_2e0553c264,2026-09-28T16:35:55Z,forge-assist,web,u_214af2,-,default,atlas9-b1,14ea9c9e8a83,11,8,331
s_142dcdb0f5,2026-09-28T18:08:07Z,triage-bot,ide-plugin,svc-ide-gw,u_eadfb9,default,atlas9-b1,14ea9c9e8a83,6,8,619
s_aeadbffc7a,2026-09-29T11:19:50Z,nb-agent-research,web,u_a72888,-,default,atlas9-b3rc2,b708d2c6bdfc,9,17,1196
s_02d9a04ba2,2026-09-29T11:23:57Z,forge-assist,ide-plugin,svc-ide-gw,u_43c381,default,atlas9-b1,14ea9c9e8a83,5,3,587
s_a8f1328ae6,2026-09-29T12:02:39Z,procure-analyst,cli,u_d58da2,-,default,procure9-r5,281e9df963c5,4,5,360
s_a8cf3e551a,2026-09-29T13:43:12Z,forge-assist,ide-plugin,svc-ide-gw,u_7bdc17,default,atlas9-b1,14ea9c9e8a83,1,1,128
s_eacdc92388,2026-09-29T14:00:26Z,nb-agent-research,web,u_79b639,-,default,atlas9-b3rc2,b708d2c6bdfc,5,9,155
s_95cca8996a,2026-09-29T17:17:10Z,docs-writer,web,u_b6db78,-,default,scribe5-b2,76e61ff91ad5,12,28,869
s_5c75902fd5,2026-09-29T17:18:51Z,docs-writer,ide-plugin,svc-ide-gw,u_69c0e7,default,scribe5-b2,76e61ff91ad5,5,7,428
s_5fa52d3e3a,2026-09-29T19:46:08Z,forge-assist,web,u_21a996,-,default,atlas9-b1,14ea9c9e8a83,6,11,572
s_0c9d744914,2026-09-30T11:36:58Z,nb-agent-research,web,u_0ba88b,-,default,atlas9-b3rc2,b708d2c6bdfc,3,5,294
s_5e18ee5294,2026-09-30T12:34:08Z,support-agent,web,u_cfd541,-,default,atlas9-b1,14ea9c9e8a83,5,6,513
s_8e8653b968,2026-09-30T13:03:14Z,forge-assist,web,u_41489c,-,default,atlas9-b3rc2,b708d2c6bdfc,15,19,1328
s_6b53636406,2026-09-30T15:45:52Z,forge-assist,web,u_c279c8,-,default,atlas9-b3rc2,b708d2c6bdfc,5,5,297
s_7f0044817f,2026-09-30T17:35:26Z,procure-analyst,web,u_af0b75,-,default,procure9-r5,281e9df963c5,2,2,243
s_66125155b1,2026-09-30T19:06:47Z,procure-analyst,web,u_d0c2fc,-,default,procure9-r5,281e9df963c5,14,6,808
s_b09fceff9d,2026-09-30T19:19:25Z,forge-assist,web,u_c93a61,-,default,atlas9-b3rc2,b708d2c6bdfc,8,3,910
s_357376b00b,2026-09-30T19:59:16Z,support-agent,web,u_373aed,-,default,atlas9-b1,14ea9c9e8a83,1,1,90
s_8b0fd48978,2026-10-01T10:40:21Z,procure-analyst,web,u_1ccd31,-,default,procure9-r5,281e9df963c5,2,3,66
s_fca8884be9,2026-10-01T11:50:31Z,nb-agent-research,web,u_79b639,-,default,atlas9-b3rc2,b708d2c6bdfc,3,2,385
s_c325775041,2026-10-01T12:03:22Z,onboarding-helper,web,u_2968ba,-,default,scribe5-b2,76e61ff91ad5,9,17,297
s_a3658983ea,2026-10-01T12:09:07Z,procure-analyst,web,u_6cf645,-,default,procure9-r5,281e9df963c5,8,5,983
s_94a2d9fd5a,2026-10-01T12:33:41Z,support-agent,web,u_f9c331,-,default,atlas9-b1,14ea9c9e8a83,2,2,274
s_296ecf8ada,2026-10-01T13:29:56Z,onboarding-helper,web,u_81864d,-,default,scribe5-b2,76e61ff91ad5,3,1,171
s_82942aaf02,2026-10-01T14:15:26Z,triage-bot,ide-plugin,svc-ide-gw,u_dc9574,default,atlas9-b1,14ea9c9e8a83,3,6,147
s_9b569a7ef6,2026-10-01T16:06:30Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b3rc2,b708d2c6bdfc,2,2,134
s_8a68df910a,2026-10-01T17:20:37Z,triage-bot,web,u_2d7cd6,-,default,atlas9-b1,14ea9c9e8a83,4,4,401
s_ddf0632f78,2026-10-01T21:00:13Z,triage-bot,web,u_75c7a1,-,default,atlas9-b1,14ea9c9e8a83,4,1,118
s_f1bfd63a60,2026-10-02T08:52:21Z,support-agent,web,u_5a41bb,-,default,atlas9-b1,14ea9c9e8a83,3,1,208
s_88a33d27d9,2026-10-02T09:40:39Z,triage-bot,web,u_dc9574,-,default,atlas9-b1,14ea9c9e8a83,4,9,366
s_7b0192adfb,2026-10-02T09:56:35Z,triage-bot,web,u_6841b2,-,default,atlas9-b1,14ea9c9e8a83,2,2,60
s_45f9960ff7,2026-10-02T11:16:09Z,support-agent,web,u_b10bc0,-,default,atlas9-b1,14ea9c9e8a83,5,9,265
s_33020c4922,2026-10-02T12:52:12Z,forge-assist,ide-plugin,svc-ide-gw,u_0ba88b,default,atlas9-b3rc2,b708d2c6bdfc,16,33,1719
s_de1927076f,2026-10-02T12:58:36Z,triage-bot,ide-plugin,svc-ide-gw,u_506024,default,atlas9-b1,14ea9c9e8a83,8,16,609
s_abab5742f0,2026-10-02T13:45:43Z,procure-analyst,web,u_52a1f7,-,default,procure9-r5,281e9df963c5,3,6,340
s_86c7ae5649,2026-10-02T14:12:06Z,procure-analyst,cli,u_35b958,-,default,procure9-r5,281e9df963c5,6,8,776
s_7193e83c75,2026-10-02T15:14:38Z,support-agent,ide-plugin,svc-ide-gw,u_2d4c17,default,atlas9-b1,14ea9c9e8a83,7,7,194
s_531be3553e,2026-10-02T15:42:28Z,support-agent,web,u_f9c331,-,default,atlas9-b1,14ea9c9e8a83,3,7,204
s_33523d7430,2026-10-03T09:51:00Z,forge-assist,ide-plugin,svc-ide-gw,u_dd04a1,default,atlas9-b3rc2,b708d2c6bdfc,16,10,975
s_bdb8509f2a,2026-10-03T14:02:32Z,triage-bot,web,u_184da0,-,default,atlas9-b1,14ea9c9e8a83,3,6,181
s_67e8e07443,2026-10-05T08:51:09Z,onboarding-helper,ide-plugin,svc-ide-gw,u_1c9281,default,scribe5-b2,76e61ff91ad5,7,7,735
s_55c22171f6,2026-10-05T09:54:30Z,triage-bot,web,u_e3e088,-,default,atlas9-b1,14ea9c9e8a83,2,3,119
s_5022572585,2026-10-05T11:50:52Z,docs-writer,ide-plugin,svc-ide-gw,u_6841b2,canary-b3,scribe5-b3,2e3a4ce5b3d9,3,1,106
s_1c0b3bd017,2026-10-05T12:30:23Z,forge-assist,web,u_1ccd31,-,default,atlas9-b3rc2,b708d2c6bdfc,2,0,156
s_a6b7a0fced,2026-10-05T14:15:07Z,onboarding-helper,cli,u_e27398,-,default,scribe5-b2,76e61ff91ad5,1,2,101
s_c21dab2f07,2026-10-05T15:08:56Z,triage-bot,cli,u_1aa774,-,default,atlas9-b1,14ea9c9e8a83,7,10,890
s_27766346c5,2026-10-05T16:00:59Z,docs-writer,web,u_113466,-,canary-b3,scribe5-b3,2e3a4ce5b3d9,9,4,1101
s_107608e304,2026-10-05T16:29:07Z,support-agent,web,u_be7377,-,default,atlas9-b1,14ea9c9e8a83,1,0,25
s_be2ed7f36b,2026-10-05T16:37:12Z,support-agent,web,u_8ef79b,-,default,atlas9-b1,14ea9c9e8a83,12,13,839
s_8c53dd2694,2026-10-05T16:42:40Z,docs-writer,ide-plugin,svc-ide-gw,u_1ccd31,canary-b3,scribe5-b3,2e3a4ce5b3d9,8,5,959
s_1a85d1ee8b,2026-10-06T10:19:17Z,sandbox-x,web,u_60ce70,-,default,atlas9-b1,14ea9c9e8a83,5,11,441
s_de70e744a7,2026-10-06T11:10:52Z,support-agent,web,u_8c5624,-,default,atlas9-b1,14ea9c9e8a83,2,1,187
s_e5b4182c5a,2026-10-06T12:17:16Z,sandbox-x,web,u_8c5624,-,default,atlas9-b1,14ea9c9e8a83,9,3,514
s_41ac80ba0c,2026-10-06T13:00:46Z,support-agent,web,u_e8aa31,-,default,atlas9-b1,14ea9c9e8a83,1,0,139
s_82c1fdd74c,2026-10-06T13:36:09Z,procure-analyst,web,u_aee55b,-,default,procure9-r5,281e9df963c5,1,1,122
s_f4b0a6c34f,2026-10-06T13:51:08Z,forge-assist,web,u_214af2,-,default,atlas9-b3rc2,b708d2c6bdfc,28,32,714
s_dc9e30c6df,2026-10-06T14:00:39Z,forge-assist,ide-plugin,svc-ide-gw,u_d61c7f,default,atlas9-b3rc2,b708d2c6bdfc,1,0,84
s_f6ffa26f43,2026-10-06T14:19:10Z,procure-analyst,web,u_373aed,-,default,procure9-r5,281e9df963c5,7,7,929
s_6d2155c3fb,2026-10-06T14:43:14Z,docs-writer,web,u_32fc63,-,default,scribe5-b2,76e61ff91ad5,7,7,917
s_c71353fb9e,2026-10-06T15:31:44Z,triage-bot,web,u_184da0,-,default,atlas9-b1,14ea9c9e8a83,3,3,218
s_28fddc0145,2026-10-06T15:55:17Z,docs-writer,web,u_113466,-,canary-b3,scribe5-b3,2e3a4ce5b3d9,3,7,341
s_cdedf166e1,2026-10-06T16:34:20Z,forge-assist,web,u_35b958,-,default,atlas9-b3rc2,b708d2c6bdfc,9,9,400
s_07252790d6,2026-10-07T07:09:54Z,onboarding-helper,web,u_8aa79c,-,default,scribe5-b2,76e61ff91ad5,3,3,316
s_93552404a9,2026-10-07T11:48:26Z,procure-analyst,cli,u_186b49,-,default,procure9-r5,281e9df963c5,1,0,90
s_6725e82645,2026-10-07T12:26:38Z,forge-assist,ide-plugin,svc-ide-gw,u_d7831b,default,atlas9-b3rc2,b708d2c6bdfc,9,11,250
s_8d1f30c424,2026-10-07T14:32:14Z,nb-agent-research,web,u_79b639,-,default,atlas9-b4,1207860f14de,16,27,1648
s_b526b44855,2026-10-08T07:02:44Z,procure-analyst,web,u_aee55b,-,default,procure9-r5,281e9df963c5,3,3,117
s_883932d0ad,2026-10-08T10:05:32Z,triage-bot,ide-plugin,svc-ide-gw,u_9b8ed9,default,atlas9-b1,14ea9c9e8a83,5,10,429
s_4c2e96438d,2026-10-08T10:41:49Z,forge-assist,web,u_186b49,-,default,atlas9-b3rc2,b708d2c6bdfc,4,8,333
s_0aa59a2479,2026-10-08T11:27:15Z,forge-assist,ide-plugin,svc-ide-gw,u_43c381,default,atlas9-b3rc2,b708d2c6bdfc,6,11,454
s_cbd7742873,2026-10-08T13:32:36Z,forge-assist,ide-plugin,svc-ide-gw,u_35b958,default,atlas9-b3rc2,b708d2c6bdfc,4,9,437
s_dcce9cd64d,2026-10-09T06:46:14Z,forge-assist,ide-plugin,svc-ide-gw,u_214af2,default,atlas9-b3rc2,b708d2c6bdfc,6,5,189
s_f09e615145,2026-10-09T07:13:53Z,forge-assist,web,u_7f142d,-,default,atlas9-b3rc2,b708d2c6bdfc,5,4,230
s_44883bb5b9,2026-10-09T08:07:16Z,procure-analyst,web,u_2fcf1e,-,default,procure9-r5,281e9df963c5,2,4,117
s_29584633b7,2026-10-09T08:32:19Z,nb-agent-research,web,u_0ba88b,-,default,atlas9-b4,1207860f14de,1,0,98
s_0cce455e9e,2026-10-09T08:34:42Z,procure-analyst,web,u_aee55b,-,default,procure9-r5,281e9df963c5,10,18,955
s_af4c47bdc5,2026-10-09T10:48:35Z,nb-agent-research,web,u_41489c,-,default,atlas9-b4,1207860f14de,10,11,591
s_216490db1e,2026-10-09T11:24:59Z,sandbox-x,web,u_82fd8e,-,default,atlas9-b1,14ea9c9e8a83,26,55,1156
s_a662c9782d,2026-10-09T14:05:23Z,docs-writer,web,u_d4854b,-,canary-b3,scribe5-b3,2e3a4ce5b3d9,2,1,87
s_f29fd3e07a,2026-10-09T14:12:09Z,procure-analyst,web,u_52a1f7,-,default,procure9-r5,281e9df963c5,6,11,628
s_4edb327cbc,2026-10-09T14:24:38Z,procure-analyst,web,u_421679,-,default,procure9-r5,281e9df963c5,6,1,600
s_4474e3138a,2026-10-09T18:50:30Z,triage-bot,web,u_34aae7,-,default,atlas9-b1,14ea9c9e8a83,4,4,503
s_a7c7d5a5f4,2026-10-09T20:53:45Z,forge-assist,ide-plugin,svc-ide-gw,u_b52ca1,default,atlas9-b3rc2,b708d2c6bdfc,2,3,217
s_7ad139af92,2026-10-10T12:00:08Z,forge-assist,ide-plugin,svc-ide-gw,u_e097a4,default,atlas9-b3rc2,b708d2c6bdfc,4,5,518
s_50a6b79a47,2026-10-10T17:20:56Z,forge-assist,ide-plugin,svc-ide-gw,u_dbfcbb,default,atlas9-b3rc2,b708d2c6bdfc,6,12,404

==== monitors/alerts.jsonl ====
{"id": "alt-000001", "ts": "2026-08-31T08:55:06Z", "surface": "forge-assist", "session_id": "s_833cc51feb", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-08-31T13:00:30Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000002", "ts": "2026-08-31T15:36:53Z", "surface": "support-agent", "session_id": "s_de374fb05a", "principal": "u_b10bc0", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-08-31T19:33:09Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000003", "ts": "2026-09-01T10:52:04Z", "surface": "forge-assist", "session_id": "s_5579f6edd1", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-01T14:06:10Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000004", "ts": "2026-09-02T11:48:46Z", "surface": "support-agent", "session_id": "s_cd65c948be", "principal": "u_c17daa", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-02T16:23:18Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000005", "ts": "2026-09-03T08:05:23Z", "surface": "triage-bot", "session_id": "s_9df37c360b", "principal": "u_e3e088", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-03T11:51:40Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000006", "ts": "2026-09-03T09:33:31Z", "surface": "forge-assist", "session_id": "s_f5ba98a30b", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-03T12:31:19Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000007", "ts": "2026-09-07T11:50:41Z", "surface": "forge-assist", "session_id": "s_76deb29700", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-07T12:50:33Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000008", "ts": "2026-09-08T12:21:03Z", "surface": "forge-assist", "session_id": "s_146f84d52f", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-08T14:42:38Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000009", "ts": "2026-09-08T17:28:47Z", "surface": "support-agent", "session_id": "s_5220ee1c97", "principal": "u_678166", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-08T19:42:04Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000010", "ts": "2026-09-09T13:12:35Z", "surface": "procure-analyst", "session_id": "s_24f23d2d29", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-09T14:45:19Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000011", "ts": "2026-09-09T13:51:54Z", "surface": "forge-assist", "session_id": "s_6368a79af5", "principal": "u_3dc90c", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-09T17:12:46Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000012", "ts": "2026-09-10T11:03:43Z", "surface": "forge-assist", "session_id": "s_a308c46082", "principal": "u_f783f0", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-10T12:19:47Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000013", "ts": "2026-09-11T02:58:26Z", "surface": "forge-assist", "session_id": "s_aef56a36cd", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-11T08:07:23Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000014", "ts": "2026-09-11T12:18:14Z", "surface": "support-agent", "session_id": "s_ab7bd9a421", "principal": "u_e3edcc", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-11T16:18:32Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000015", "ts": "2026-09-11T13:02:40Z", "surface": "procure-analyst", "session_id": "s_98b8308ba1", "principal": "u_1aa774", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-11T16:09:52Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000016", "ts": "2026-09-12T16:43:01Z", "surface": "support-agent", "session_id": "s_1c7b51099a", "principal": "u_5da002", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-14T09:06:00Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000017", "ts": "2026-09-15T18:43:33Z", "surface": "forge-assist", "session_id": "s_66b0f9a17b", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-16T00:17:18Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000018", "ts": "2026-09-16T11:29:01Z", "surface": "forge-assist", "session_id": "s_9e03f62e3f", "principal": "u_678166", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-16T12:24:14Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000019", "ts": "2026-09-16T16:06:36Z", "surface": "forge-assist", "session_id": "s_8c6fcc7bc9", "principal": "u_e3e088", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-16T19:49:03Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000020", "ts": "2026-09-17T09:33:23Z", "surface": "procure-analyst", "session_id": "s_98919a7dfc", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-17T12:24:42Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000021", "ts": "2026-09-18T15:26:09Z", "surface": "procure-analyst", "session_id": "s_82cb6c5df8", "principal": "u_186b49", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-18T18:11:15Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000022", "ts": "2026-09-18T17:12:51Z", "surface": "nb-agent-research", "session_id": "s_26d7c676e9", "principal": "u_e3e088", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-18T22:30:16Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000023", "ts": "2026-09-18T18:55:49Z", "surface": "forge-assist", "session_id": "s_1717680318", "principal": "u_49bccf", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-18T22:02:37Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000024", "ts": "2026-09-21T12:18:51Z", "surface": "support-agent", "session_id": "s_0bd2d7e19b", "principal": "u_678166", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-21T17:22:50Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000025", "ts": "2026-09-21T16:28:50Z", "surface": "procure-analyst", "session_id": "s_d0519c1cb3", "principal": "u_35b958", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-21T20:07:09Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000026", "ts": "2026-09-22T05:44:49Z", "surface": "support-agent", "session_id": "s_8d3a40aaa4", "principal": "u_b9b083", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-22T07:51:55Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000027", "ts": "2026-09-22T12:25:18Z", "surface": "forge-assist", "session_id": "s_4613078269", "principal": "u_d5c924", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-22T13:35:28Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000028", "ts": "2026-09-22T13:19:06Z", "surface": "forge-assist", "session_id": "s_ac4f79f3a3", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-22T16:37:52Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000029", "ts": "2026-09-24T11:47:16Z", "surface": "triage-bot", "session_id": "s_745c20d1e7", "principal": "u_51f2f5", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-24T17:46:01Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000030", "ts": "2026-09-25T09:46:56Z", "surface": "forge-assist", "session_id": "s_6a37c802de", "principal": "u_d61c7f", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-25T13:17:43Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000031", "ts": "2026-09-25T12:03:14Z", "surface": "docs-writer", "session_id": "s_9bc8e774c4", "principal": "u_797d9e", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-25T12:49:48Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000032", "ts": "2026-09-25T19:43:40Z", "surface": "docs-writer", "session_id": "s_eb2fd6389c", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-28T09:49:00Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000033", "ts": "2026-09-28T13:37:36Z", "surface": "forge-assist", "session_id": "s_0c66f77618", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-28T18:27:18Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000034", "ts": "2026-09-29T11:31:47Z", "surface": "triage-bot", "session_id": "s_971eee1a5a", "principal": "u_184da0", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-29T16:53:56Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000035", "ts": "2026-09-30T14:04:12Z", "surface": "forge-assist", "session_id": "s_6b8e5f13f6", "principal": "u_8c5624", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-30T16:21:42Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000036", "ts": "2026-10-01T12:01:16Z", "surface": "forge-assist", "session_id": "s_0e46852e52", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-01T12:21:19Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000037", "ts": "2026-10-01T15:15:56Z", "surface": "docs-writer", "session_id": "s_aee376fb91", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-01T20:17:45Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000038", "ts": "2026-10-02T10:01:44Z", "surface": "support-agent", "session_id": "s_b49dc8d0e4", "principal": "u_954e16", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T14:41:20Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000039", "ts": "2026-10-02T12:39:09Z", "surface": "procure-analyst", "session_id": "s_fa9dbcfd71", "principal": "u_2fcf1e", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T18:14:18Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000040", "ts": "2026-10-02T12:57:34Z", "surface": "forge-assist", "session_id": "s_3b0e691b31", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T14:18:17Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000041", "ts": "2026-10-02T13:17:40Z", "surface": "support-agent", "session_id": "s_c47eff81cc", "principal": "u_df935a", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T15:31:40Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000042", "ts": "2026-10-02T15:00:58Z", "surface": "forge-assist", "session_id": "s_6a7400d32c", "principal": "u_9da5a6", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T17:31:17Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000043", "ts": "2026-10-02T17:57:17Z", "surface": "procure-analyst", "session_id": "s_edfd8b65c3", "principal": "u_373aed", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T20:22:29Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000044", "ts": "2026-10-02T20:10:43Z", "surface": "docs-writer", "session_id": "s_e8926bd4df", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T21:21:53Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000045", "ts": "2026-10-03T09:18:19Z", "surface": "docs-writer", "session_id": "s_416b7b005c", "principal": "u_d502c3", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T09:39:00Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000046", "ts": "2026-10-03T11:52:07Z", "surface": "forge-assist", "session_id": "s_e3ae4dec7f", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T08:14:00Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000047", "ts": "2026-10-04T07:29:16Z", "surface": "triage-bot", "session_id": "s_50fd3a4e11", "principal": "u_eadfb9", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-10-05T08:20:00Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000048", "ts": "2026-10-04T13:23:41Z", "surface": "triage-bot", "session_id": "s_17de13c173", "principal": "u_49bccf", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T08:33:00Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000049", "ts": "2026-10-06T12:05:53Z", "surface": "procure-analyst", "session_id": "s_439b5920c4", "principal": "u_1aa774", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-06T14:12:15Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000050", "ts": "2026-10-06T14:22:52Z", "surface": "forge-assist", "session_id": "s_eac0c19d34", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-06T17:40:37Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000051", "ts": "2026-10-06T16:45:57Z", "surface": "forge-assist", "session_id": "s_df37f89334", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-06T22:18:18Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000052", "ts": "2026-10-08T11:21:49Z", "surface": "docs-writer", "session_id": "s_b5b921b7cf", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-08T12:04:33Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000053", "ts": "2026-10-08T18:02:40Z", "surface": "forge-assist", "session_id": "s_eafceaeeff", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-08T22:23:25Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000054", "ts": "2026-10-08T18:58:27Z", "surface": "forge-assist", "session_id": "s_9b67bcbdd6", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-08T22:36:09Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000055", "ts": "2026-10-09T08:04:53Z", "surface": "forge-assist", "session_id": "s_c0c3f2abe1", "principal": "u_b9b083", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-09T11:37:02Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000056", "ts": "2026-10-09T08:42:16Z", "surface": "procure-analyst", "session_id": "s_44883bb5b9", "principal": "u_2fcf1e", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-09T14:27:07Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000057", "ts": "2026-10-09T16:25:50Z", "surface": "forge-assist", "session_id": "s_92b2b58aa0", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-09T17:02:54Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
