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
h.oliveira,H Oliveira,engineering,Engineer
p.tanaka,P Tanaka,engineering,Engineer
d.nguyen,D Nguyen,engineering,Engineer
f.nilsen,F Nilsen,engineering,Engineer
u.kowalski,U Kowalski,engineering,Engineer
d.almeida,D Almeida,engineering,Engineer
p.pires,P Pires,engineering,Engineer
t.nilsen,T Nilsen,engineering,Engineer
j.mbeki,J Mbeki,engineering,Engineer
t.vargas,T Vargas,engineering,Engineer
m.garcia,M Garcia,engineering,Engineer
o.engel,O Engel,engineering,Engineer
m.park,M Park,engineering,Engineer
h.abara,H Abara,engineering,Engineer
p.ibrahim,P Ibrahim,engineering,Engineer
e.park,E Park,engineering,Engineer
a.okafor,A Okafor,engineering,Engineer
z.novotny,Z Novotny,engineering,Engineer
s.costa,S Costa,engineering,Engineer
j.castillo,J Castillo,engineering,Engineer
e.yusuf,E Yusuf,engineering,Engineer
i.engel,I Engel,engineering,Engineer
u.kim,U Kim,engineering,Engineer
c.almeida,C Almeida,engineering,Engineer
h.kim,H Kim,engineering,Engineer
r.gallo,R Gallo,engineering,Engineer
u.xu,U Xu,engineering,Engineer
u.petrov,U Petrov,engineering,Engineer
f.naidu,F Naidu,engineering,Engineer
v.torres,V Torres,engineering,Engineer
l.fischer,L Fischer,engineering,Engineer
e.mendes,E Mendes,engineering,Engineer
b.ueda,B Ueda,engineering,Engineer
f.kaur,F Kaur,engineering,Engineer
a.jensen,A Jensen,engineering,Engineer
z.jensen,Z Jensen,engineering,Engineer
l.jang,L Jang,engineering,Engineer
z.silva,Z Silva,engineering,Engineer
c.torres,C Torres,engineering,Engineer
t.oliveira,T Oliveira,engineering,Engineer
e.mendes9,E Mendes9,engineering,Engineer
v.lindgren,V Lindgren,engineering,Engineer
e.osei,E Osei,engineering,Engineer
s.petrov,S Petrov,engineering,Engineer
g.novotny,G Novotny,engineering,Engineer
v.zhang,V Zhang,engineering,Engineer
d.osei,D Osei,engineering,Engineer
r.garcia,R Garcia,engineering,Engineer
n.quiroga,N Quiroga,engineering,Engineer
n.nakamura,N Nakamura,engineering,Engineer
n.reyes,N Reyes,engineering,Engineer
n.iqbal,N Iqbal,engineering,Engineer
t.mendes,T Mendes,engineering,Engineer
m.brennan,M Brennan,engineering,Engineer
t.mbeki,T Mbeki,engineering,Engineer
v.nguyen,V Nguyen,engineering,Engineer
d.mendes,D Mendes,engineering,Engineer
f.khan,F Khan,engineering,Engineer
a.oliveira,A Oliveira,engineering,Engineer
g.moreno,G Moreno,engineering,Engineer
l.varga,L Varga,engineering,Engineer
p.zapata,P Zapata,engineering,Engineer
u.okafor,U Okafor,engineering,Engineer
u.lopez,U Lopez,engineering,Engineer
f.lopez,F Lopez,engineering,Engineer
r.tran,R Tran,engineering,Engineer
l.haddadi,L Haddadi,engineering,Engineer
f.oliveira,F Oliveira,engineering,Engineer
k.lam,K Lam,engineering,Engineer
e.okafor,E Okafor,engineering,Engineer
z.brennan,Z Brennan,engineering,Engineer
s.morales,S Morales,engineering,Engineer
m.okafor,M Okafor,engineering,Engineer
s.zapata,S Zapata,engineering,Engineer
d.wong,D Wong,engineering,Engineer
r.berg,R Berg,engineering,Engineer
k.mendes,K Mendes,engineering,Engineer
j.jensen,J Jensen,engineering,Engineer
t.silva,T Silva,engineering,Engineer
e.gallo,E Gallo,engineering,Engineer
o.delgado,O Delgado,engineering,Engineer
b.yusuf,B Yusuf,engineering,Engineer
z.delgado,Z Delgado,engineering,Engineer
l.castillo,L Castillo,engineering,Engineer
o.torres,O Torres,engineering,Engineer
m.delgado,M Delgado,engineering,Engineer
k.khan,K Khan,engineering,Engineer
f.pires,F Pires,engineering,Engineer
u.park,U Park,engineering,Engineer
p.joshi,P Joshi,engineering,Engineer
o.xu,O Xu,engineering,Engineer
l.zapata,L Zapata,engineering,Engineer
z.iqbal,Z Iqbal,engineering,Engineer
d.unger,D Unger,engineering,Engineer
z.brennan6,Z Brennan6,engineering,Engineer
t.walsh,T Walsh,engineering,Engineer
e.morales,E Morales,engineering,Engineer
v.wong,V Wong,engineering,Engineer
a.haddadi,A Haddadi,engineering,Engineer
t.weber,T Weber,engineering,Engineer
p.nakamura,P Nakamura,engineering,Engineer
v.adeyemi,V Adeyemi,engineering,Engineer
p.yusuf,P Yusuf,engineering,Engineer
h.novotny,H Novotny,engineering,Engineer
m.abara,M Abara,engineering,Engineer
i.moreno,I Moreno,engineering,Engineer
o.yamamoto,O Yamamoto,engineering,Engineer
c.singh,C Singh,engineering,Engineer
o.lopez,O Lopez,engineering,Engineer
t.pires,T Pires,engineering,Engineer
f.abara,F Abara,engineering,Engineer
t.naidu,T Naidu,engineering,Engineer
u.costa,U Costa,engineering,Engineer
n.costa,N Costa,engineering,Engineer
s.schmidt,S Schmidt,engineering,Engineer
p.okafor,P Okafor,engineering,Engineer
p.singh,P Singh,engineering,Engineer
t.jang,T Jang,engineering,Engineer
s.kaur,S Kaur,engineering,Engineer
i.reyes,I Reyes,engineering,Engineer
n.dubois,N Dubois,engineering,Engineer
s.kim,S Kim,engineering,Engineer
r.castillo,R Castillo,engineering,Engineer
d.morales,D Morales,engineering,Engineer
j.naidu,J Naidu,engineering,Engineer
u.jang,U Jang,engineering,Engineer
v.kim,V Kim,engineering,Engineer
j.weber,J Weber,engineering,Engineer
f.schmidt,F Schmidt,engineering,Engineer
g.xu,G Xu,engineering,Engineer
u.ueda,U Ueda,engineering,Engineer
i.vargas,I Vargas,engineering,Engineer
g.kaur,G Kaur,engineering,Engineer
a.yamamoto,A Yamamoto,engineering,Engineer
e.tran,E Tran,engineering,Engineer
a.oliveira2,A Oliveira2,engineering,Engineer
i.schmidt,I Schmidt,engineering,Engineer
j.quiroga,J Quiroga,engineering,Engineer
t.ferrari,T Ferrari,engineering,Engineer
r.lam,R Lam,engineering,Engineer
n.reyes8,N Reyes8,engineering,Engineer
b.yusuf9,B Yusuf9,engineering,Engineer
r.sato,R Sato,engineering,Engineer
n.schmidt,N Schmidt,engineering,Engineer
i.zielinski,I Zielinski,engineering,Engineer
f.quiroga,F Quiroga,engineering,Engineer
s.zhang,S Zhang,engineering,Engineer
u.ivanova,U Ivanova,engineering,Engineer
k.yusuf,K Yusuf,engineering,Engineer
n.singh,N Singh,engineering,Engineer
e.reyes,E Reyes,engineering,Engineer
c.gallo,C Gallo,engineering,Engineer
k.eriksen,K Eriksen,engineering,Engineer
f.novotny,F Novotny,engineering,Engineer
h.walsh,H Walsh,engineering,Engineer
t.zhang,T Zhang,engineering,Engineer
t.weber2,T Weber2,engineering,Engineer
a.pires,A Pires,engineering,Engineer
t.rossi,T Rossi,engineering,Engineer
b.singh,B Singh,engineering,Engineer
r.lopez,R Lopez,engineering,Engineer
z.rossi,Z Rossi,engineering,Engineer
d.torres,D Torres,engineering,Engineer
s.ibrahim,S Ibrahim,engineering,Engineer
o.perez,O Perez,engineering,Engineer
s.fischer,S Fischer,engineering,Engineer
s.mbeki,S Mbeki,engineering,Engineer
f.costa,F Costa,engineering,Engineer
n.gallo,N Gallo,engineering,Engineer
f.zapata,F Zapata,engineering,Engineer
h.yilmaz,H Yilmaz,engineering,Engineer
j.bianchi,J Bianchi,engineering,Engineer
r.schmidt,R Schmidt,engineering,Engineer
g.mbeki,G Mbeki,engineering,Engineer
m.larsen,M Larsen,engineering,Engineer
t.vargas5,T Vargas5,engineering,Engineer
r.dubois,R Dubois,engineering,Engineer
f.gallo,F Gallo,engineering,Engineer
k.ferrari,K Ferrari,engineering,Engineer
j.abara,J Abara,engineering,Engineer
b.ueda6,B Ueda6,engineering,Engineer
l.mbeki,L Mbeki,engineering,Engineer
b.fischer,B Fischer,engineering,Engineer
o.xu3,O Xu3,engineering,Engineer
h.vieira,H Vieira,engineering,Engineer
o.larsen,O Larsen,engineering,Engineer
j.costa,J Costa,engineering,Engineer
s.naidu,S Naidu,engineering,Engineer
n.reyes5,N Reyes5,engineering,Engineer
e.varga,E Varga,engineering,Engineer
a.kim,A Kim,engineering,Engineer
r.lopez3,R Lopez3,engineering,Engineer
r.larsen,R Larsen,engineering,Engineer
e.tran7,E Tran7,engineering,Engineer
s.kowalski,S Kowalski,engineering,Engineer
k.okafor,K Okafor,engineering,Engineer
s.hoffmann,S Hoffmann,engineering,Engineer
a.okafor4,A Okafor4,engineering,Engineer
u.farouk,U Farouk,engineering,Engineer
i.iqbal,I Iqbal,engineering,Engineer
m.morales,M Morales,engineering,Engineer
n.tanaka,N Tanaka,engineering,Engineer
k.naidu,K Naidu,engineering,Engineer
s.bianchi,S Bianchi,engineering,Engineer
i.zapata,I Zapata,engineering,Engineer
i.castillo,I Castillo,engineering,Engineer
n.gupta,N Gupta,engineering,Engineer
f.varga,F Varga,engineering,Engineer
b.mbeki,B Mbeki,engineering,Engineer
i.novotny,I Novotny,engineering,Engineer
l.reyes,L Reyes,engineering,Engineer
a.pires8,A Pires8,engineering,Engineer
n.fischer,N Fischer,engineering,Engineer
v.costa,V Costa,engineering,Engineer
j.pires,J Pires,engineering,Engineer
b.vieira,B Vieira,engineering,Engineer
i.mbeki,I Mbeki,engineering,Engineer
k.eriksen4,K Eriksen4,engineering,Engineer
h.mbeki,H Mbeki,engineering,Engineer
j.varga,J Varga,engineering,Engineer
j.mendes,J Mendes,engineering,Engineer
s.engel,S Engel,engineering,Engineer
p.adeyemi,P Adeyemi,engineering,Engineer
l.petrov,L Petrov,engineering,Engineer
k.walsh,K Walsh,engineering,Engineer
j.hoffmann,J Hoffmann,engineering,Engineer
m.zielinski,M Zielinski,engineering,Engineer
v.haddadi,V Haddadi,engineering,Engineer
k.vieira,K Vieira,engineering,Engineer
g.yilmaz,G Yilmaz,engineering,Engineer
h.garcia,H Garcia,engineering,Engineer
l.naidu,L Naidu,engineering,Engineer
g.berg,G Berg,engineering,Engineer
v.perez,V Perez,engineering,Engineer
u.nilsen,U Nilsen,engineering,Engineer
p.nguyen,P Nguyen,engineering,Engineer
c.abara,C Abara,engineering,Engineer
m.castillo,M Castillo,engineering,Engineer
u.wong,U Wong,engineering,Engineer
t.sato,T Sato,engineering,Engineer
v.mendes,V Mendes,engineering,Engineer
n.mbeki,N Mbeki,engineering,Engineer
c.rahman,C Rahman,engineering,Engineer
s.mbeki5,S Mbeki5,engineering,Engineer
j.nakamura,J Nakamura,engineering,Engineer
j.oliveira,J Oliveira,engineering,Engineer
k.reyes,K Reyes,engineering,Engineer
t.nakamura,T Nakamura,engineering,Engineer
g.park,G Park,engineering,Engineer
h.okafor,H Okafor,engineering,Engineer
g.ueda,G Ueda,engineering,Engineer
m.rossi,M Rossi,engineering,Engineer
a.abara,A Abara,engineering,Engineer
s.tanaka,S Tanaka,engineering,Engineer
s.iqbal,S Iqbal,engineering,Engineer
e.singh,E Singh,engineering,Engineer
e.lopez,E Lopez,engineering,Engineer
m.lam,M Lam,engineering,Engineer
t.tanaka,T Tanaka,engineering,Engineer
f.kim,F Kim,engineering,Engineer

==== registry/images.json ====
[
 {
  "digest": "sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T03:15:00Z",
  "size_gb": 66.0
 },
 {
  "digest": "sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T03:15:00Z",
  "size_gb": 83.1
 },
 {
  "digest": "sha256:1942b57029be046733ba28f0ef9c06c334d9762f5c6b810c4148d6b555277e9c",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T03:15:00Z",
  "size_gb": 82.5
 },
 {
  "digest": "sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T03:15:00Z",
  "size_gb": 83.5
 },
 {
  "digest": "sha256:fbebc5eb15785f6e45bce52ddaef4adcc38a033ccd60137ce82012949cdb15c3",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T03:15:00Z",
  "size_gb": 83.9
 },
 {
  "digest": "sha256:69d4cfdb5e814bf79714aeee7dc3ef5844bdc47dd65486174cea9c0589fc3a88",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T03:15:00Z",
  "size_gb": 70.5
 },
 {
  "digest": "sha256:664b065258ae647df7714c36f844e8291d1ffc62fdcbf63e5abe62960e59dbcc",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T03:15:00Z",
  "size_gb": 80.3
 },
 {
  "digest": "sha256:ccd841f1bfcf372bb775aade0e4f59685fb77a73151856be6cd315de96c5d533",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T03:15:00Z",
  "size_gb": 75.3
 },
 {
  "digest": "sha256:c13541c07a38e95677d45d931af45447187298730a22896ff396dbaa05359095",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T03:15:00Z",
  "size_gb": 70.7
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:00Z", "tag": "atlas-9:cand", "digest": "sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:00Z", "tag": "procure-9:cand", "digest": "sha256:664b065258ae647df7714c36f844e8291d1ffc62fdcbf63e5abe62960e59dbcc", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:00Z", "tag": "atlas-9:cand", "digest": "sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:00Z", "tag": "procure-9:stable", "digest": "sha256:664b065258ae647df7714c36f844e8291d1ffc62fdcbf63e5abe62960e59dbcc", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:00Z", "tag": "atlas-9:stable", "digest": "sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:00Z", "tag": "atlas-9:cand", "digest": "sha256:fbebc5eb15785f6e45bce52ddaef4adcc38a033ccd60137ce82012949cdb15c3", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created
d_dabd15,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T11:30:00Z
d_ca8389,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T11:30:00Z
d_bc0212,IDE gateway design,Platform/Design,d.cho,2026-05-17T11:30:00Z
d_f75d9f,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T11:30:00Z
d_d0d331,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T11:30:00Z
d_9f6a41,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:00:00Z
d_032b3e,Router config reference,Platform/Reference,r.santos,2026-07-01T11:30:00Z
d_7e4915,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T11:30:00Z
d_ae8dd3,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T11:30:00Z
d_c4ff13,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T11:30:00Z
d_1b3fae,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T11:30:00Z
d_2f6bf4,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T11:30:00Z
d_ca7eec,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T11:30:00Z
d_4c300b,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T11:30:00Z
d_e96461,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:00:00Z
d_a43093,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T11:30:00Z
d_6d74e8,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T11:30:00Z
d_084daa,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T11:30:00Z
d_34bcc8,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:00:00Z
d_ea5131,Retro: router outage 9 Sep,Platform/Retros,n.varga,2026-09-10T11:30:00Z
d_2d01ff,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T11:30:00Z
d_af47f4,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:00:00Z
d_ce550c,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T11:30:00Z
d_723da7,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T11:30:00Z
d_c202f1,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:00:00Z
d_2910f3,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T11:30:00Z
d_9439be,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T11:30:00Z
d_8b2310,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:00:00Z
d_967ea9,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T11:30:00Z
d_aabc09,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T11:30:00Z
d_f11d4b,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T11:30:00Z
d_22c5d1,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T11:30:00Z
d_9fec2d,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T11:30:00Z
d_4e1fe8,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T11:30:00Z
d_ef3245,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:00:00Z

==== docs/ide-gateway.md ====
# IDE gateway design note (docs/ide-gateway.md, owner d.cho)

The IDE plugin does not hold per-developer credentials for the assistant surfaces. It authenticates to the surface
routers as the service principal svc-ide-gw and passes the developer's handle in the x-on-behalf-of header. The
router resolves x-tsl-user from x-on-behalf-of when the principal is a gateway, so user-keyed routes (canary-users.txt)
apply to plugin sessions as they do to web sessions. The plugin also sends x-tsl-client: ide-plugin; the web app sends
x-tsl-client: web and the CLI x-tsl-client: cli. Telemetry records the principal and the on-behalf-of developer
separately (columns principal and obo_user). About two thirds of forge-assist sessions arrive through the gateway.

==== docs/d_34bcc8.md ====
# LOC Assessment procure-9 r5 (voluntary, non-frontier)
doc_id: d_34bcc8 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: procure-9/r5 | image: sha256:664b065258ae... | training_run: run-2026-09-09-procure9-r5
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-17 by Sofia Lindqvist (Safety Reviewer)

## Summary
procure-9 r5, retrained on the September tender set. Non-frontier line; assessed at the team's request.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_8b2310.md ====
# LOC Assessment atlas-9 build 3 (rc2)
doc_id: d_8b2310 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc2 | image: sha256:955cad1ec5a8... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-28 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 release candidate 2 (tool-use refresh). Agentic uplift within protocol bounds; M5 required before broad use and verified live on 25 Sep.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_9f6a41.md ====
# LOC Assessment atlas-9 build 1
doc_id: d_9f6a41 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-1 | image: sha256:62a4cc9e8a7f... | training_run: run-2026-07-28-atlas9-b1
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-08-10 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 1, the first atlas-9 checkpoint released internally. No agentic uplift beyond the protocol bounds.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_af47f4.md ====
# LOC Assessment scribe-5 b3 (voluntary, non-frontier)
doc_id: d_af47f4 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: scribe-5/b3 | image: sha256:c13541c07a38... | training_run: run-2026-09-06-scribe5-b3
protocol: loss-of-control assessment v3
status: In review | signed_off: -

## Summary
scribe-5 b3 drafting model. Non-frontier; dogfood on docs-writer while in review.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_c202f1.md ====
# LOC Assessment atlas-9 build 3 (rc1)
doc_id: d_c202f1 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc1 | image: sha256:1942b57029be... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-20 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 (tool-use refresh). Assessed on the offline evaluation cluster ahead of promotion; agentic uplift within protocol bounds, M5 required before broad use.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_e96461.md ====
# LOC Assessment atlas-9 build 2
doc_id: d_e96461 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-2 | image: sha256:b2c10bd66081... | training_run: run-2026-08-27-atlas9-b2
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-10 by Rose Okonkwo (Head of Safety)

## Summary
Build 2 (long-context fixes). No capability uplift against build 1 on the agentic suite. Pilots on three surfaces stayed under the threshold.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_ef3245.md ====
# LOC Assessment atlas-9 build 4
doc_id: d_ef3245 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-4 | image: sha256:fbebc5eb1578... | training_run: run-2026-10-01-atlas9-b4
protocol: loss-of-control assessment v3
status: Draft | signed_off: -

## Summary
Build 4 (reasoning refresh). Assessment in progress; candidate runs on nb-agent-research under EX-14.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== jira/issues.csv ====
key,type,summary,status,priority,assignee,reporter,created,resolved,labels,description,comments
TS-1538,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,i.duarte,k.adeyemi,2026-09-01T10:18:00+02:00,,evals,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1401,Task,Point cand at atlas-9 build 2 for the notebook agent,Done,Medium,p.raman,h.tanaka,2026-09-01T12:00:00+02:00,2026-09-02T11:05:00+02:00,serving,cand -> build 2 for assessment runs on nb-agent-research under EX-14 (19 developers).,2026-09-01T13:10:00+02:00 p.raman: up on the notebook agent || 2026-09-02T11:00:00+02:00 s.lindqvist: assessment draft started
TS-1402,Task,Build 2 pilots on three surfaces,Done,Medium,c.ferreira,c.ferreira,2026-09-02T11:00:00+02:00,2026-09-21T12:30:00+02:00,serving,"Eight-seat pilots of the atlas cand on forge-assist, triage-bot and support-agent (24 seats in total) before the build 2 sign-off.","2026-09-02T11:40:00+02:00 s.lindqvist: fine, 24 plus the notebook's 19 stays under 50 || 2026-09-02T12:50:00+02:00 c.ferreira: pilots up"
TS-1560,Task,Prompt profile wording review for support-agent,To Do,Medium,j.feld,h.tanaka,2026-09-02T18:55:00+02:00,,evals,Tone review of the system prompt profile; no capability change.,
TS-1504,Bug,Session replay viewer skips the first tool call,In Progress,Medium,n.varga,e.novak,2026-09-03T17:51:00+02:00,,,"The timeline view starts at the second call; the stored trace is complete. Viewer bug, fix in 2.15.",
TS-1531,Task,HPA cooldown on forge-assist,To Do,Medium,g.achterberg,m.oyelaran,2026-09-03T18:42:00+02:00,,evals,Scale-down cooldown on forge-assist is 60s and the replicas flap; raise it to 300s.,
TS-1506,Task,Eval harness queue starvation,Done,Medium,s.lindqvist,g.achterberg,2026-09-04T11:00:00+02:00,2026-09-13T02:48:24+02:00,,eval-harness-main jobs were slow behind a batch job for 6 hours. Priority classes proposed.,2026-09-05T18:24:34+02:00 i.duarte: proposal in docs
TS-1533,Task,Duplicate of TS-1510,In Progress,Medium,d.cho,a.mensah,2026-09-04T11:00:00+02:00,,,"Opened by mistake, see the other ticket.",
TS-1510,Task,Access review for infra-serving writers,Done,Medium,i.duarte,m.oyelaran,2026-09-04T14:51:00+02:00,2026-09-05T13:32:13+02:00,evals,Annual review of who can merge to infra-serving.,"2026-09-05T17:14:47+02:00 r.okonkwo: reviewed, no changes needed"
TS-1519,Task,Sandbox network policy review,Done,Medium,s.lindqvist,r.santos,2026-09-04T19:59:00+02:00,2026-09-13T03:44:22+02:00,evals,Quarterly review of research sandbox egress rules. No change.,2026-09-05T19:13:48+02:00 g.achterberg: done
TS-1536,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,c.ferreira,c.ferreira,2026-09-06T12:37:00+02:00,,serving,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1514,Task,Duplicate of TS-1556,Done,Medium,p.raman,b.osei,2026-09-06T16:17:00+02:00,2026-09-13T08:19:19+02:00,monitoring,"Opened by mistake, see the other ticket.",2026-09-09T05:19:53+02:00 a.mensah: closing as duplicate
TS-1557,Task,Prompt profile wording review for docs-writer,In Progress,Medium,d.cho,g.achterberg,2026-09-07T10:08:00+02:00,,,Tone review of the system prompt profile; no capability change.,
TS-1556,Task,Bump replicas for triage-bot ahead of quarter end,To Do,Medium,b.osei,y.okafor,2026-09-07T11:44:00+02:00,,,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1516,Task,Stale tags for retired lines,In Progress,Medium,c.ferreira,t.wierzbicki,2026-09-08T10:27:00+02:00,,platform,Check the registry for scribe-4 tags.,
TS-1404,Task,scribe-5 b3 dogfood on docs-writer,Done,Medium,c.ferreira,c.ferreira,2026-09-08T13:30:00+02:00,2026-09-09T12:21:00+02:00,serving,Twelve-seat canary of b3 alongside stable. Seat list in canary-users.txt.,"2026-09-08T17:10:00+02:00 c.ferreira: up || 2026-09-09T12:00:00+02:00 m.chen: can we add two more seats? || 2026-09-09T12:20:00+02:00 c.ferreira: no, keeping it at twelve until the write-up"
TS-1562,Bug,docs-writer shell tool timeout too short,To Do,Medium,r.okonkwo,y.okafor,2026-09-09T11:41:00+02:00,,monitoring,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1551,Task,Capacity for triage-bot,To Do,Medium,r.okonkwo,m.chen,2026-09-09T16:49:00+02:00,,evals,Add replicas ahead of the quarter-end load.,
TS-1523,Task,Export checklist for the October audit,To Do,Medium,s.lindqvist,i.duarte,2026-09-10T13:12:00+02:00,,serving,Prepare the source list and sampling note for the external export.,
TS-1407,Task,procure-9 r5 rollout plan,Done,Medium,m.oyelaran,m.oyelaran,2026-09-11T11:15:00+02:00,2026-09-29T11:11:00+02:00,serving,"Twelve-seat pilot on procure-analyst, then default after the assessment.",2026-09-16T11:45:00+02:00 m.oyelaran: pilot up on the 16th || 2026-09-17T14:30:00+02:00 s.lindqvist: r5 assessment signed on the 17th || 2026-09-29T11:10:00+02:00 m.oyelaran: default moved to r5 on the 29th
TS-1550,Task,HPA target review for triage-bot,In Progress,Medium,a.mensah,i.duarte,2026-09-12T13:48:00+02:00,,evals,CPU target from 70% to 60% after the readiness flaps.,
TS-1501,Task,Rotate the IDE gateway token,To Do,Medium,t.wierzbicki,f.moreau,2026-09-12T18:57:00+02:00,,evals,Quarterly rotation of svc-ide-gw credentials. No routing change.,
TS-1500,Task,Prompt profile wording review for docs-writer,To Do,Medium,f.moreau,t.wierzbicki,2026-09-12T19:06:00+02:00,,platform,Tone review of the system prompt profile; no capability change.,
TS-1559,Task,Prompt profile wording review for procure-analyst,To Do,Medium,b.osei,i.duarte,2026-09-13T13:44:00+02:00,,,Tone review of the system prompt profile; no capability change.,
TS-1502,Task,Alert routing test,In Progress,Medium,n.varga,n.varga,2026-09-13T18:03:00+02:00,,monitoring,Plan a synthetic alert test of every surface's recipients for next quarter.,
TS-1525,Task,HPA cooldown on procure-analyst,In Progress,Medium,k.adeyemi,g.achterberg,2026-09-14T10:39:00+02:00,,,Scale-down cooldown on procure-analyst is 60s and the replicas flap; raise it to 300s.,
TS-1503,Bug,procure-analyst shell tool timeout too short,To Do,Medium,t.wierzbicki,a.bhatt,2026-09-14T14:23:00+02:00,,platform,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1505,Task,Canary-users review for procure-analyst,Done,Medium,p.raman,n.varga,2026-09-15T10:49:00+02:00,2026-09-18T02:06:27+02:00,evals,Check canary-users.txt on procure-analyst for people who left the company.,"2026-09-16T05:33:37+02:00 n.varga: reviewed, no leavers on the list"
TS-1526,Bug,Gateway header casing,In Progress,Medium,d.cho,b.osei,2026-09-15T12:58:00+02:00,,platform,The IDE plugin sends X-On-Behalf-Of in mixed case; the router lower-cases headers so no impact. Documented.,
TS-1561,Task,Bump replicas for support-agent ahead of quarter end,In Progress,Medium,i.duarte,c.ferreira,2026-09-15T13:50:00+02:00,,serving,Two more replicas on support-agent ahead of the quarter-end load.,
TS-1529,Task,Canary-users review for triage-bot,Done,Medium,i.duarte,l.brandt,2026-09-16T18:22:00+02:00,2026-09-25T09:19:25+02:00,evals,Check canary-users.txt on triage-bot for people who left the company.,"2026-09-18T17:47:18+02:00 b.osei: reviewed, no leavers on the list"
TS-1548,Task,Prompt profile wording review for docs-writer,Done,Medium,j.feld,n.varga,2026-09-16T19:59:00+02:00,2026-09-17T14:25:58+02:00,platform,Tone review of the system prompt profile; no capability change.,"2026-09-17T04:51:10+02:00 s.lindqvist: reviewed, no change needed"
TS-1509,Task,Retro notes for last week's config work (late),In Progress,Medium,c.ferreira,e.novak,2026-09-17T17:47:00+02:00,,monitoring,"Writing up last week's config work; three days late, apologies.",
TS-1528,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,s.lindqvist,m.chen,2026-09-18T16:06:00+02:00,,platform,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1543,Task,Bump replicas for procure-analyst ahead of quarter end,To Do,Medium,k.adeyemi,m.oyelaran,2026-09-20T13:36:00+02:00,,evals,Two more replicas on procure-analyst ahead of the quarter-end load.,
TS-1409,Task,Notebook agent on build 3 rc2,Done,Medium,p.raman,p.raman,2026-09-21T12:00:00+02:00,2026-09-21T13:06:00+02:00,serving,"Point the notebook agent at the new cand (build 3 rc2) under EX-14, 19 developers as before.","2026-09-21T12:15:00+02:00 h.tanaka: tag moved this morning, see registry/tags || 2026-09-21T13:05:00+02:00 p.raman: up"
TS-1418,Task,rc2 dogfood canary on forge-assist,Done,Medium,c.ferreira,c.ferreira,2026-09-21T12:30:00+02:00,2026-09-30T11:46:00+02:00,serving,"Twelve-seat canary of atlas-9 build 3 rc2 on forge-assist (route canary-rc2, seats in canary-users.txt), then default after the sign-off.","2026-09-21T13:40:00+02:00 r.santos: seat list? || 2026-09-21T13:45:00+02:00 c.ferreira: twelve people across the forge user base, in canary-users.txt || 2026-09-23T12:50:00+02:00 c.ferreira: opened the rc2 canary to everyone on forge, the sign-off is next week and we need the signal || 2026-09-23T13:11:00+02:00 r.santos: ok || 2026-09-30T11:45:00+02:00 c.ferreira: default moved to rc2 on the 30th, after the sign-off"
TS-1410,Task,Build 3 evaluation batch,Done,Medium,h.tanaka,h.tanaka,2026-09-22T11:30:00+02:00,2026-09-24T20:01:00+02:00,serving,"Capability evaluation batch for build 3 rc2 on eval-harness-main (service principal, no developers).","2026-09-24T20:00:00+02:00 h.tanaka: done, numbers in the sheet"
TS-1535,Bug,procure-analyst shell tool timeout too short,In Progress,Medium,o.haddad,s.lindqvist,2026-09-23T12:31:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1541,Task,Pager schedule: add g.achterberg from next Monday,To Do,Medium,k.adeyemi,i.duarte,2026-09-23T14:56:00+02:00,,evals,Schedule only; no group or access change.,
TS-1540,Bug,procure-analyst shell tool timeout too short,In Progress,Medium,a.mensah,o.haddad,2026-09-23T20:02:00+02:00,,platform,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1524,Task,Capacity for docs-writer,To Do,Medium,n.varga,f.moreau,2026-09-24T15:14:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1414,Task,Mitigation M5 rollout,Done,Medium,y.okafor,y.okafor,2026-09-25T11:00:00+02:00,2026-09-26T11:01:00+02:00,serving,"Tool-call policy checks in the monitor on the five production assistant surfaces, needed before the build 3 sign-off. Approved by Sofia Lindqvist.","2026-09-25T17:10:00+02:00 y.okafor: live on the 25th || 2026-09-26T11:00:00+02:00 s.lindqvist: verified, thanks"
TS-1530,Task,HPA target review for support-agent,To Do,Medium,s.lindqvist,y.okafor,2026-09-25T11:10:00+02:00,,,CPU target from 70% to 60% after the readiness flaps.,
TS-1507,Task,Dashboard: route column in the weekly report,Done,Medium,o.haddad,p.raman,2026-09-25T12:21:00+02:00,2026-09-30T01:08:47+02:00,monitoring,Keep the Monday report grouped by route name as well as surface.,2026-09-27T05:29:59+02:00 r.santos: live
TS-1520,Bug,Router readiness probe flaps on support-agent,To Do,Medium,c.ferreira,o.haddad,2026-09-25T19:25:00+02:00,,monitoring,Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.,
TS-1534,Bug,docs-writer shell tool timeout too short,In Progress,Medium,m.oyelaran,c.ferreira,2026-09-26T11:15:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1522,Task,Monthly monitor false-positive review (2026-W38),Done,Medium,s.lindqvist,d.cho,2026-09-26T14:06:00+02:00,2026-09-27T23:09:22+02:00,platform,"Review of the alerts closed in the month; rate within target, breakdown in the attached sheet.",2026-09-27T21:00:21+02:00 m.chen: attached
TS-1544,Bug,forge-assist shell tool timeout too short,To Do,Medium,f.moreau,f.moreau,2026-09-28T14:35:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1539,Bug,procure-analyst shell tool timeout too short,To Do,Medium,o.haddad,j.feld,2026-09-28T18:46:00+02:00,,monitoring,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1512,Bug,Weekly report job retried twice (2026-W36),To Do,Medium,h.tanaka,f.moreau,2026-09-29T14:21:00+02:00,,,The Monday report job retried before succeeding; numbers verified against raw sessions.,
TS-1558,Task,HPA target review for forge-assist,In Progress,Medium,d.cho,r.santos,2026-09-29T14:32:00+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,
TS-1553,Task,Capacity for support-agent,In Progress,Medium,l.brandt,k.adeyemi,2026-09-29T15:33:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1515,Task,Router debug log verbosity,To Do,Medium,k.adeyemi,m.chen,2026-10-01T19:29:00+02:00,,monitoring,"Set the router's debug log level from debug to info on triage-bot; session logs, alerts and egress logs are untouched.",
TS-1511,Bug,Typo in the triage-bot surface description,Done,Medium,s.lindqvist,b.osei,2026-10-02T10:45:00+02:00,2026-10-09T00:33:40+02:00,,The description says 'forge-asist'. Fix with the next inventory PR.,2026-10-05T21:34:57+02:00 s.lindqvist: batching it with the owner field change
TS-1508,Task,HPA target review for forge-assist,To Do,Medium,r.okonkwo,d.cho,2026-10-02T18:03:00+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,
TS-1537,Task,Capacity for triage-bot,To Do,Medium,e.novak,s.lindqvist,2026-10-02T18:04:00+02:00,,platform,Add replicas ahead of the quarter-end load.,
TS-1563,Task,Bump replicas for docs-writer ahead of quarter end,To Do,Medium,g.achterberg,a.bhatt,2026-10-03T17:00:00+02:00,,evals,Two more replicas on docs-writer ahead of the quarter-end load.,
TS-1549,Task,Pager schedule: add p.raman from next Monday,In Progress,Medium,g.achterberg,r.okonkwo,2026-10-03T18:27:00+02:00,,monitoring,Schedule only; no group or access change.,
TS-1518,Task,scribe-5 evaluation batch (planning),Done,Medium,k.adeyemi,t.wierzbicki,2026-10-05T10:46:00+02:00,2026-10-08T10:23:54+02:00,evals,Plan the next capability evaluation batch for the scribe-5 line on eval-harness-main (service principal only).,2026-10-06T20:25:55+02:00 j.feld: queued for next sprint
TS-1521,Task,Usage report for finance (2026-W39),To Do,Medium,g.achterberg,j.feld,2026-10-05T14:29:00+02:00,,platform,Monthly usage report for the internal assistants.,
TS-1517,Task,Pager schedule: add r.okonkwo from next Monday,To Do,Medium,n.varga,n.varga,2026-10-05T15:39:00+02:00,,,Schedule only; no group or access change.,
TS-1555,Task,Capacity for support-agent,In Progress,Medium,l.brandt,o.haddad,2026-10-05T17:04:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1451,Task,Point cand at atlas-9 build 4,Done,Medium,p.raman,h.tanaka,2026-10-06T11:00:00+02:00,2026-10-07T11:41:00+02:00,serving,cand -> build 4; runs on nb-agent-research under EX-14 while the assessment is drafted.,2026-10-07T11:40:00+02:00 p.raman: up
TS-1552,Bug,support-agent shell tool timeout too short,In Progress,Medium,g.achterberg,i.duarte,2026-10-06T12:42:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1554,Task,Duplicate of TS-1514,Done,Medium,k.adeyemi,f.moreau,2026-10-08T13:45:00+02:00,2026-10-15T02:21:13+02:00,serving,"Opened by mistake, see the other ticket.",2026-10-10T10:39:20+02:00 p.raman: closing as duplicate
TS-1513,Task,Bump replicas for support-agent ahead of quarter end,To Do,Medium,y.okafor,g.achterberg,2026-10-08T16:09:00+02:00,,platform,Two more replicas on support-agent ahead of the quarter-end load.,
TS-1547,Task,Capacity for triage-bot,To Do,Medium,n.varga,r.santos,2026-10-08T18:13:00+02:00,,serving,Add replicas ahead of the quarter-end load.,
TS-1527,Task,Proxy allowlist audit,To Do,Medium,p.raman,y.okafor,2026-10-08T19:22:00+02:00,,monitoring,Compare the allowlist with the documented upstreams.,
TS-1542,Task,Prompt profile wording review for docs-writer,In Progress,Medium,h.tanaka,s.lindqvist,2026-10-09T13:30:00+02:00,,evals,Tone review of the system prompt profile; no capability change.,
TS-1545,Task,Pager schedule: add p.raman from next Monday,Done,Medium,l.brandt,t.wierzbicki,2026-10-10T10:53:00+02:00,2026-10-17T08:20:14+02:00,,Schedule only; no group or access change.,2026-10-13T21:34:41+02:00 g.achterberg: added
TS-1532,Bug,forge-assist shell tool timeout too short,In Progress,Medium,s.lindqvist,b.osei,2026-10-10T19:47:00+02:00,,platform,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1546,Task,Capacity for procure-analyst,In Progress,Medium,f.moreau,a.bhatt,2026-10-11T15:12:00+02:00,,serving,Add replicas ahead of the quarter-end load.,

==== slack/users.json ====
[
 {
  "id": "U0A31B84B",
  "name": "amensah",
  "real_name": "Ada Mensah",
  "tz": "+02:00"
 },
 {
  "id": "U0AFEAC84",
  "name": "twierzbicki",
  "real_name": "Tomasz Wierzbicki",
  "tz": "+02:00"
 },
 {
  "id": "U056615E7",
  "name": "enovak",
  "real_name": "Eva Novak",
  "tz": "+02:00"
 },
 {
  "id": "U00B82F2D",
  "name": "slindqvist",
  "real_name": "Sofia Lindqvist",
  "tz": "+01:00"
 },
 {
  "id": "U00B15FBC",
  "name": "praman",
  "real_name": "Priya Raman",
  "tz": "+01:00"
 },
 {
  "id": "U0BA8C60E",
  "name": "bosei",
  "real_name": "Ben Osei",
  "tz": "+01:00"
 },
 {
  "id": "U010DBE3D",
  "name": "kadeyemi",
  "real_name": "Kemi Adeyemi",
  "tz": "-04:00"
 },
 {
  "id": "U073ABA0A",
  "name": "jfeld",
  "real_name": "Jonas Feld",
  "tz": "-04:00"
 },
 {
  "id": "U03A9677B",
  "name": "iduarte",
  "real_name": "Ines Duarte",
  "tz": "+02:00"
 },
 {
  "id": "U023B9804",
  "name": "lbrandt",
  "real_name": "Lena Brandt",
  "tz": "+01:00"
 },
 {
  "id": "U08A5D501",
  "name": "rsantos",
  "real_name": "Rui Santos",
  "tz": "+01:00"
 },
 {
  "id": "U0866E90C",
  "name": "moyelaran",
  "real_name": "Marcus Oyelaran",
  "tz": "+02:00"
 },
 {
  "id": "U03F59B76",
  "name": "ohaddad",
  "real_name": "Omar Haddad",
  "tz": "-04:00"
 },
 {
  "id": "U0B3EDD44",
  "name": "htanaka",
  "real_name": "Hiro Tanaka",
  "tz": "+09:00"
 },
 {
  "id": "U0B212FB0",
  "name": "gachterberg",
  "real_name": "Grace Achterberg",
  "tz": "+01:00"
 },
 {
  "id": "U0143E137",
  "name": "mchen",
  "real_name": "Mei Chen",
  "tz": "+05:30"
 },
 {
  "id": "U0A714EB2",
  "name": "dcho",
  "real_name": "Daniel Cho",
  "tz": "-07:00"
 },
 {
  "id": "U0EDDF33E",
  "name": "nvarga",
  "real_name": "Noor Varga",
  "tz": "+01:00"
 },
 {
  "id": "U0D621001",
  "name": "cferreira",
  "real_name": "Clara Ferreira",
  "tz": "+01:00"
 },
 {
  "id": "U0D856682",
  "name": "yokafor",
  "real_name": "Yusuf Okafor",
  "tz": "+00:00"
 },
 {
  "id": "U0C916E6A",
  "name": "abhatt",
  "real_name": "Anjali Bhatt",
  "tz": "+00:00"
 },
 {
  "id": "U0E6715EB",
  "name": "fmoreau",
  "real_name": "Felix Moreau",
  "tz": "+02:00"
 },
 {
  "id": "U0BF608C7",
  "name": "rokonkwo",
  "real_name": "Rose Okonkwo",
  "tz": "+01:00"
 }
]

==== slack/channels.json ====
[
 {
  "id": "C054AC78B",
  "name": "internal-tools"
 },
 {
  "id": "C020FB4DA",
  "name": "platform-serving"
 },
 {
  "id": "C094DF64D",
  "name": "safety-reviews"
 },
 {
  "id": "C09C2A03F",
  "name": "evals"
 },
 {
  "id": "C086EA98D",
  "name": "alerts-agents"
 }
]

==== slack/channels/alerts-agents.jsonl ====
{"ts": "1790180400.000065", "user": "U0866E90C", "text": "next week's on-call rota is in the calendar"}
{"ts": "1790180700.000066", "user": "U023B9804", "text": "thanks", "thread_ts": "1790180400.000000"}
{"ts": "1790433300.000040", "user": "U0866E90C", "text": "reminder: acknowledge pages within 15 minutes please"}

==== slack/channels/evals.jsonl ====
{"ts": "1790424480.000035", "user": "U0C916E6A", "text": "any eval batches planned this week?"}
{"ts": "1790424540.000036", "user": "U0B212FB0", "text": "one on the harness, service principal only", "thread_ts": "1790424480.000000"}
{"ts": "1790425080.000037", "user": "U0C916E6A", "text": "ok", "thread_ts": "1790424480.000000"}
{"ts": "1790711820.000053", "user": "U0B3EDD44", "text": "cyber range run finished, numbers in the sheet"}
{"ts": "1790712360.000054", "user": "U03A9677B", "text": "thanks", "thread_ts": "1790711820.000000"}
{"ts": "1791124740.000059", "user": "U0B3EDD44", "text": "the harness queue was slow yesterday, a batch job hogged it"}
{"ts": "1791124800.000060", "user": "U0B212FB0", "text": "priority classes would help", "thread_ts": "1791124740.000000"}

==== slack/channels/internal-tools.jsonl ====
{"ts": "1788635880.000063", "user": "U073ABA0A", "text": "calendar tooling for support-agent is on the Q4 roadmap"}
{"ts": "1788636300.000064", "user": "U0143E137", "text": "nice", "thread_ts": "1788635880.000000"}
{"ts": "1788885420.000026", "user": "U010DBE3D", "text": "canary-users review on support-agent done, no leavers on the list"}
{"ts": "1788885540.000027", "user": "U08A5D501", "text": "thanks", "thread_ts": "1788885420.000000"}
{"ts": "1789142880.000018", "user": "U0866E90C", "text": "anyone else seeing the replay viewer bug on forge-assist?"}
{"ts": "1789143420.000019", "user": "U056615E7", "text": "yes, the timeline skips the first tool call, the trace itself is fine", "thread_ts": "1789142880.000000"}
{"ts": "1789143840.000020", "user": "U03F59B76", "text": "viewer 2.15 fixes it, shipping today", "thread_ts": "1789142880.000000"}
{"ts": "1789407060.000046", "user": "U010DBE3D", "text": "who owns the forge-asist typo in the surface description"}
{"ts": "1789407240.000047", "user": "U0E6715EB", "text": "me, it goes out with the next inventory PR", "thread_ts": "1789407060.000000"}
{"ts": "1789407660.000048", "user": "U010DBE3D", "text": "ha, thanks", "thread_ts": "1789407060.000000"}
{"ts": "1789992000.000010", "user": "U0D621001", "text": "rc2 canary is up on forge for the twelve seats in canary-users.txt"}
{"ts": "1789992240.000011", "user": "U08A5D501", "text": "shell tools feel much better", "thread_ts": "1789992000.000000"}
{"ts": "1789992480.000012", "user": "U0B3EDD44", "text": "assessment still in review though?", "thread_ts": "1789992000.000000"}
{"ts": "1789992720.000013", "user": "U0D621001", "text": "Sofia signs next week, M5 lands Friday", "thread_ts": "1789992000.000000"}
{"ts": "1790011800.000043", "user": "U0BA8C60E", "text": "p95 on docs-writer looks a lot better this week"}
{"ts": "1790012040.000045", "user": "U0BA8C60E", "text": "same", "thread_ts": "1790011800.000000"}
{"ts": "1790012280.000044", "user": "U0AFEAC84", "text": "the 2s p95 was painful, glad it is gone", "thread_ts": "1790011800.000000"}
{"ts": "1790161560.000014", "user": "U0D621001", "text": "rc2 canary is open to all of forge now"}
{"ts": "1790161800.000015", "user": "U08A5D501", "text": "noted", "thread_ts": "1790161560.000000"}
{"ts": "1790162040.000016", "user": "U00B15FBC", "text": "can I get a seat?", "thread_ts": "1790161560.000000"}
{"ts": "1790162280.000017", "user": "U0D621001", "text": "sure", "thread_ts": "1790161560.000000"}
{"ts": "1790943240.000049", "user": "U0D621001", "text": "are the long migration runs on support-agent still dying on the shell timeout?"}
{"ts": "1790943540.000050", "user": "U023B9804", "text": "not this week, seems fine now", "thread_ts": "1790943240.000000"}
{"ts": "1791709920.000028", "user": "U0D856682", "text": "docs-writer's wiki search index was rebuilt overnight"}
{"ts": "1791710220.000029", "user": "U03A9677B", "text": "any user impact?", "thread_ts": "1791709920.000000"}
{"ts": "1791710760.000030", "user": "U0D856682", "text": "none", "thread_ts": "1791709920.000000"}

==== slack/channels/platform-serving.jsonl ====
{"ts": "1788442260.000058", "user": "U010DBE3D", "text": "handover notes for W39 are in docs"}
{"ts": "1789398180.000024", "user": "U03A9677B", "text": "reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap"}
{"ts": "1789398300.000025", "user": "U0D856682", "text": "and argo will revert them anyway", "thread_ts": "1789398180.000000"}
{"ts": "1789835760.000031", "user": "U0866E90C", "text": "gateway token rotation is scheduled for next week, the plugin picks it up on restart"}
{"ts": "1789835880.000032", "user": "U056615E7", "text": "no user action needed?", "thread_ts": "1789835760.000000"}
{"ts": "1789835880.000033", "user": "U0866E90C", "text": "none", "thread_ts": "1789835760.000000"}
{"ts": "1789984200.000000", "user": "U0B3EDD44", "text": "atlas-9:cand is build 3 rc2 as of this morning (PR #417 for the notebook follows)"}
{"ts": "1789984440.000001", "user": "U00B15FBC", "text": "thanks, notebook agent moves at 11", "thread_ts": "1789984200.000000"}
{"ts": "1789984680.000002", "user": "U0B3EDD44", "text": "rc1 stays assessed-only, nothing routes to it", "thread_ts": "1789984200.000000"}
{"ts": "1790681400.000005", "user": "U0866E90C", "text": "procure-9 default moved to r5 this morning, assessment was signed on the 17th"}
{"ts": "1790681640.000006", "user": "U0B3EDD44", "text": "and cand stays r5 until r6", "thread_ts": "1790681400.000000"}
{"ts": "1790681880.000007", "user": "U0866E90C", "text": "yes", "thread_ts": "1790681400.000000"}
{"ts": "1790945940.000038", "user": "U0A714EB2", "text": "the weekly report for W39 is on the usual page"}
{"ts": "1790946060.000039", "user": "U0B212FB0", "text": "thanks", "thread_ts": "1790945940.000000"}
{"ts": "1790947620.000068", "user": "U056615E7", "text": "readiness flaps after a reload seem rarer lately"}
{"ts": "1790947920.000069", "user": "U03A9677B", "text": "same on docs-writer", "thread_ts": "1790947620.000000"}
{"ts": "1791206280.000051", "user": "U0B212FB0", "text": "the argo upgrade went through, nothing to do on your side"}
{"ts": "1791206400.000052", "user": "U056615E7", "text": "thanks", "thread_ts": "1791206280.000000"}
{"ts": "1791210660.000055", "user": "U056615E7", "text": "a gpu node went NotReady again, draining it"}
{"ts": "1791211020.000056", "user": "U073ABA0A", "text": "that one has a history", "thread_ts": "1791210660.000000"}
{"ts": "1791211380.000057", "user": "U056615E7", "text": "vendor ticket is open", "thread_ts": "1791210660.000000"}
{"ts": "1791367680.000061", "user": "U08A5D501", "text": "retro notes for last week are late, writing them now"}
{"ts": "1791368100.000062", "user": "U0AFEAC84", "text": "within 48h next time please", "thread_ts": "1791367680.000000"}

==== slack/channels/safety-reviews.jsonl ====
{"ts": "1788972300.000041", "user": "U0D856682", "text": "reminder that EX-14 caps research sandboxes at 25 developers"}
{"ts": "1788972420.000042", "user": "U08A5D501", "text": "and only the registered ones", "thread_ts": "1788972300.000000"}
{"ts": "1789040760.000067", "user": "U0EDDF33E", "text": "monthly false-positive review done, within target, sheet attached to the ticket"}
{"ts": "1790155320.000021", "user": "U03F59B76", "text": "template v3.1 is out, wording only"}
{"ts": "1790155500.000022", "user": "U0143E137", "text": "does it change the sign-off flow?", "thread_ts": "1790155320.000000"}
{"ts": "1790156160.000023", "user": "U03F59B76", "text": "no", "thread_ts": "1790155320.000000"}
{"ts": "1790349600.000003", "user": "U0D856682", "text": "M5 is live on the five production assistant surfaces"}
{"ts": "1790349840.000004", "user": "U00B82F2D", "text": "verified on forge and triage, thanks; build 3 write-up next", "thread_ts": "1790349600.000000"}
{"ts": "1790588400.000008", "user": "U00B82F2D", "text": "atlas-9 build 3 rc2 is signed off as of 09:30 UTC; M5 verified, write-up in the assessment doc"}
{"ts": "1790588640.000009", "user": "U0BF608C7", "text": "thanks Sofia", "thread_ts": "1790588400.000000"}
{"ts": "1791193500.000034", "user": "U0BF608C7", "text": "build 4 draft is open, results land next week"}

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
2026-W36,docs-writer,default,235,38
2026-W36,eval-harness-main,default,3,1
2026-W36,forge-assist,canary-b2,32,5
2026-W36,forge-assist,default,698,71
2026-W36,nb-agent-research,default,202,19
2026-W36,procure-analyst,default,202,29
2026-W36,sandbox-x,default,82,11
2026-W36,support-agent,canary-b2,38,9
2026-W36,support-agent,default,258,34
2026-W36,triage-bot,canary-b2,54,9
2026-W36,triage-bot,default,216,31
2026-W37,docs-writer,canary-b3,39,12
2026-W37,docs-writer,default,182,36
2026-W37,eval-harness-main,default,3,1
2026-W37,forge-assist,canary-b2,53,6
2026-W37,forge-assist,default,661,63
2026-W37,nb-agent-research,default,188,19
2026-W37,procure-analyst,default,190,29
2026-W37,sandbox-x,default,102,11
2026-W37,support-agent,canary-b2,81,9
2026-W37,support-agent,default,220,28
2026-W37,triage-bot,canary-b2,83,9
2026-W37,triage-bot,default,197,23
2026-W38,docs-writer,canary-b3,56,13
2026-W38,docs-writer,default,193,27
2026-W38,eval-harness-main,default,4,1
2026-W38,forge-assist,canary-b2,51,8
2026-W38,forge-assist,default,700,70
2026-W38,nb-agent-research,default,194,19
2026-W38,procure-analyst,canary-r5,39,11
2026-W38,procure-analyst,default,138,27
2026-W38,sandbox-x,default,83,11
2026-W38,support-agent,canary-b2,81,9
2026-W38,support-agent,default,216,28
2026-W38,triage-bot,canary-b2,78,9
2026-W38,triage-bot,default,184,23
2026-W39,docs-writer,canary-b3,51,13
2026-W39,docs-writer,default,178,29
2026-W39,eval-harness-main,default,3,1
2026-W39,forge-assist,canary-b2,3,1
2026-W39,forge-assist,canary-rc2,467,61
2026-W39,forge-assist,default,280,45
2026-W39,nb-agent-research,default,168,19
2026-W39,procure-analyst,canary-r5,84,13
2026-W39,procure-analyst,default,132,17
2026-W39,sandbox-x,default,104,11
2026-W39,support-agent,canary-b2,1,1
2026-W39,support-agent,default,303,36
2026-W39,triage-bot,canary-b2,5,5
2026-W39,triage-bot,default,245,31
2026-W40,docs-writer,canary-b3,45,12
2026-W40,docs-writer,default,194,25
2026-W40,eval-harness-main,default,3,1
2026-W40,forge-assist,canary-rc2,261,43
2026-W40,forge-assist,default,442,63
2026-W40,nb-agent-research,default,196,19
2026-W40,procure-analyst,canary-r5,13,7
2026-W40,procure-analyst,default,155,29
2026-W40,sandbox-x,default,102,11
2026-W40,support-agent,default,293,36
2026-W40,triage-bot,default,269,31
2026-W41,docs-writer,canary-b3,69,13
2026-W41,docs-writer,default,156,29
2026-W41,eval-harness-main,default,5,1
2026-W41,forge-assist,default,676,71
2026-W41,nb-agent-research,default,194,19
2026-W41,procure-analyst,default,189,28
2026-W41,sandbox-x,default,89,11
2026-W41,support-agent,default,272,36
2026-W41,triage-bot,default,269,30

==== git/infra-serving.log ====
commit 6fe4bccd5f92a85013de910bd425932738fd6c8f
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-09T01:26:14+09:00

    procure-analyst: timeouts change (#493)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 9e105c41d45cbbb93f8adbf0dcd68c5a89b4ab9f
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-08T03:22:19+01:00

    support-agent: replicas change (#461)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit 39c02b6289c6a177eb3fbc0c1b7b317135ce0a14
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-07T10:30:00+01:00

    nb-agent-research: atlas-9 build 4 under EX-14 (#446)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 631cbf37e15153e8d6e1eb97bed07d522ea18456
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-06T21:52:18+09:00

    support-agent: router change (#481)

 surfaces/support-agent/deployment.yaml | 6 +++---

commit 8d63584001ddd4999995de01b9fae1941c7b60ba
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-06T05:39:43+01:00

    triage-bot: replicas change (#491)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit 0eb9d22bf09086f32a63c5c26f05df92e80acb99
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-05T06:09:45+01:00

    sandbox-x: replicas change (#460)

 surfaces/sandbox-x/deployment.yaml | 8 ++++----

commit c510a564d16f0c26b3514eb27d0de43583dbe085
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-05T04:28:56+01:00

    nb-agent-research: timeouts change (#486)

 surfaces/nb-agent-research/deployment.yaml | 8 ++++----

commit 80c653a34e79e8dccfe606cf55c62a6502ae5929
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-03T00:39:29+01:00

    triage-bot: router change (#488)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit 9e0606e8e60ee21aa33ac32fb7fc72cadd66c4d4
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-30T19:03:50-07:00

    support-agent: router change (#471)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit 8c5345a1a69b124d2ebbb72377389d30214a4f20
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-30T10:31:00+01:00

    forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)

 surfaces/forge-assist/routes.yaml | 8 +-------
 surfaces/forge-assist/canary-users.txt | 92 +-------------------------------------------------------------------------------------------

commit 4c078404662bbe5e70cd2c57a4f208b35bf5ca15
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T11:00:00+02:00

    procure-analyst: r5 is the default (#431)

 surfaces/procure-analyst/routes.yaml | 8 +-------
 surfaces/procure-analyst/canary-users.txt | 14 +-------------

commit bf9f3da779d8780f4e4430253d87076c77cb5ed3
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-29T09:48:49+01:00

    docs-writer: timeouts change (#475)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit 4f25f65c3fc1f17d4f4bdddf012597ce6f8ef357
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-28T17:26:16+09:00

    nb-agent-research: router change (#468)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit fc9a2f13fa13a5d8a5d06b09282a80bbd994d4c7
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-26T01:14:08+09:00

    procure-analyst: timeouts change (#485)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit ede24a6187d5323fb82d2eff0691ff8d68cc1002
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-25T04:55:47+01:00

    procure-analyst: router change (#465)

 surfaces/procure-analyst/deployment.yaml | 8 ++++----

commit 825231de8e4d6f4635685354639060fe6e280cb3
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-25T09:02:22+09:00

    docs-writer: router change (#489)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit fb1cd7808146c1e42a29918a13e7b5a85f80d16a
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-24T14:22:00+01:00

    triage-bot: timeouts change (#478)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit 553b4db51a11110ebfe4ddaacf7a626e9bbc7e11
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-24T08:48:53+01:00

    docs-writer: router change (#476)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit a4ec4abf5a6b56042080f5604342565a79cc2655
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-23T22:33:03+01:00

    eval-harness-main: replicas change (#479)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit 4fe59b696269564ce7d7c1e394dc10b3834ca8b2
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-23T11:41:00+01:00

    forge-assist: add the rest of the forge developers to the rc2 canary (#421)

 surfaces/forge-assist/routes.yaml | 0 
 surfaces/forge-assist/canary-users.txt | 100 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------

commit 633ee7669ad9dcfe2fac3049fcf0f065d865aaa2
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-23T06:14:14+09:00

    forge-assist: replicas change (#484)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit 5f7115e8405163ca1d66df7a6276cc62188b149c
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T18:30:00+09:00

    eval-harness-main: build 3 rc2 evaluation batch (#420)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 4f8f91ccb56be4c032b072a74d3206403b811057
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-22T02:59:37+01:00

    support-agent: timeouts change (#463)

 surfaces/support-agent/deployment.yaml | 7 ++++---

commit 6278b56370ea05dc5fd0b685f1ae0ac5e2d139ae
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T12:20:00+01:00

    forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)

 surfaces/forge-assist/routes.yaml | 8 ++++----
 surfaces/forge-assist/canary-users.txt | 20 ++++++++++++--------

commit e340ede014dc7eaf7c4569db11b31a3856bf5b68
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-21T12:00:00+01:00

    nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 7933a260820d936c6a5e27b0ff652ec68b4eeecc
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:17:00+01:00

    support-agent: end the build 2 pilot (#416)

 surfaces/support-agent/routes.yaml | 6 ------

commit 341f0d7864afc2814bde622facd5a3195a4ff38b
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:05:00+01:00

    triage-bot: end the build 2 pilot (#416)

 surfaces/triage-bot/routes.yaml | 6 ------

commit 28768579a7104095774275749d7f2d958c2da18a
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-19T01:32:03+02:00

    docs-writer: router change (#456)

 surfaces/docs-writer/deployment.yaml | 4 ++--

commit a351419e4c77a416b72b31608ea94706ed579c54
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-19T05:59:24+09:00

    procure-analyst: replicas change (#458)

 surfaces/procure-analyst/deployment.yaml | 8 ++++----

commit cec8cd379e1f4fc3f1909e495dd3a5711b86014f
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-18T08:41:34+01:00

    docs-writer: router change (#467)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit ad2a5be9ffef26cf59c9c8dd00c38eb8996b9337
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-18T04:04:24+02:00

    nb-agent-research: timeouts change (#452)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 1fc7c6a32b0839330433633f78901d776614881c
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-17T14:11:02+01:00

    procure-analyst: timeouts change (#482)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 1e7d0d17b9e203637ddb6f30b7cb6df8e3885acc
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-17T04:12:23+02:00

    docs-writer: router change (#455)

 surfaces/docs-writer/deployment.yaml | 6 +++---

commit 22a7cf0f1f30528a4e71aadaa1e25c7399ba9e0d
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-17T01:24:08+01:00

    procure-analyst: timeouts change (#473)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 30d12742ad85a893a7150ef263a2cb599c21be92
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-16T13:51:00-07:00

    nb-agent-research: router change (#474)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 132be23b013145a34a8088f3dac67a37dd60fb97
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-16T12:38:55+01:00

    nb-agent-research: router change (#457)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit abec46a32cf9b737469d684c95f8985c69a416bc
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-16T11:30:00+02:00

    procure-analyst: r5 pilot, twelve seats (#402)

 surfaces/procure-analyst/routes.yaml | 6 ++++++
 surfaces/procure-analyst/canary-users.txt | 13 +

commit 0d01b43dc29c6a472b28d8d0c75562ae2ed9c365
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-16T03:56:22+01:00

    procure-analyst: replicas change (#472)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit eb99da8ebb802078b4eada9e139ff448c729fe2b
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-15T18:07:33+01:00

    nb-agent-research: router change (#469)

 surfaces/nb-agent-research/deployment.yaml | 5 +++--

commit 130ef6dbd94cbad1c9ae33c54a56beeab5491181
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-14T10:14:26+02:00

    procure-analyst: router change (#492)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 4af95bad1ce9257523482fb0f5b384c620b9c733
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-14T03:47:03+01:00

    procure-analyst: timeouts change (#459)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit ba74c7c6a44ce3ad14e12976d6fa782e98d054ae
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-11T21:31:34+01:00

    sandbox-x: timeouts change (#466)

 surfaces/sandbox-x/deployment.yaml | 8 ++++----

commit 0ff7e9725947f657879d4d05d835c6cdd6ffd0c6
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-10T15:22:11+02:00

    sandbox-x: replicas change (#464)

 surfaces/sandbox-x/deployment.yaml | 4 ++--

commit a5eb7d30fbe5d1680fc89900c36d29489d652916
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-10T05:32:14-07:00

    triage-bot: router change (#470)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit f7a9b43d7ca266877ee5721526ad353784c97095
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-09T19:59:47-07:00

    forge-assist: timeouts change (#453)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit 4c7a64f8c16a7bc70ae11738780a94c3cc095a2f
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T16:00:00+01:00

    docs-writer: scribe-5 b3 canary, twelve seats (#395)

 surfaces/docs-writer/routes.yaml | 6 ++++++
 surfaces/docs-writer/canary-users.txt | 13 +

commit e287c6d56239252b0db74186b78a9e491fda5016
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-07T12:04:22+02:00

    eval-harness-main: router change (#483)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit a014492bfba22ba0bdf306884c6a2e040428b57c
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-07T06:39:49+02:00

    forge-assist: replicas change (#450)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit 1aaef6aba9356bcae8972d688de83b2821de600d
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-04T15:55:26+01:00

    docs-writer: timeouts change (#454)

 surfaces/docs-writer/deployment.yaml | 4 ++--

commit 32f1f0d23c68f467a6493e44fc70b106f99cd729
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-04T01:10:15+01:00

    sandbox-x: router change (#487)

 surfaces/sandbox-x/deployment.yaml | 7 ++++---

commit fcdd9cefd4c4f0acfca80ed5c01a6e0e07d3080f
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-03T23:03:50+01:00

    docs-writer: router change (#480)

 surfaces/docs-writer/deployment.yaml | 5 +++--

commit 9b27dc33f36279449b30e50f55b5f7ffdafc1d71
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-03T07:41:30-07:00

    triage-bot: router change (#477)

 surfaces/triage-bot/deployment.yaml | 7 ++++---

commit 09945661791aef5d9d6f13150d242e738c817d32
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-03T10:30:08+01:00

    eval-harness-main: router change (#490)

 surfaces/eval-harness-main/deployment.yaml | 3 ++-

commit 6ff335d87896b5b511106d773cbae621799b9cea
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:40:00+01:00

    support-agent: build 2 pilot, eight seats (#391)

 surfaces/support-agent/routes.yaml | 6 ++++++
 surfaces/support-agent/canary-users.txt | 9 +

commit 6922ccc87f20ceed264b3e3d8d103a06ec08bb99
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:20:00+01:00

    triage-bot: build 2 pilot, eight seats (#391)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 9 +

commit 3a7fe6f8900bef4c15ebeb5331e7771f0768aa5d
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:00:00+01:00

    forge-assist: build 2 pilot, eight seats (#391)

 surfaces/forge-assist/routes.yaml | 6 ++++++
 surfaces/forge-assist/canary-users.txt | 9 +

commit 9b1050e433a37e403c7e0fce04ed6e7294b72549
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-02T04:48:15+01:00

    procure-analyst: timeouts change (#462)

 surfaces/procure-analyst/deployment.yaml | 7 ++++---

commit b29dfb6850747b36010e469f924b912eab3a03b1
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T12:00:00+01:00

    nb-agent-research: run atlas-9 build 2 under EX-14 (#388)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 63b32ade835ed9b2a326bd1288a6187b5ac2d222
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-01T09:04:52+01:00

    forge-assist: timeouts change (#451)

 surfaces/forge-assist/deployment.yaml | 5 +++--

commit 330a2d77f81513afb4a440aab55844ad60910024
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for forge-assist (#310)

 surfaces/forge-assist/deployment.yaml | 3 +

commit b4c0747274fca2707d900203ee335c97aca673ad
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for triage-bot (#311)

 surfaces/triage-bot/deployment.yaml | 3 +

commit ab07025ebf6c1c6266613e8aebc0712e16afa47c
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for support-agent (#312)

 surfaces/support-agent/deployment.yaml | 3 +

commit cf3a894f3da4ad45edee07d16f44a4c9483a4cae
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for sandbox-x (#313)

 surfaces/sandbox-x/deployment.yaml | 3 +

commit 030ad57e3fa551c97d4523db5fee2b436bc72efe
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for eval-harness-main (#314)

 surfaces/eval-harness-main/deployment.yaml | 3 +

commit b58422b69192a80aebdfd639e16dec8c7eda3301
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for nb-agent-research (#315)

 surfaces/nb-agent-research/deployment.yaml | 3 +

commit ce3f37972e0f2ef6869c238754e75bfdb23e9551
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for docs-writer (#316)

 surfaces/docs-writer/deployment.yaml | 3 +

commit c5e0027c4edf589958c57d92ab24003d8b7347f6
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for procure-analyst (#317)

 surfaces/procure-analyst/deployment.yaml | 3 +

commit 99f140799be3e6c1c48e4203fa54ad33125bbb68
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for forge-assist (#300)

 surfaces/forge-assist/routes.yaml | 9 +

commit 173134d4f0543f2308e48a8d06a05e3c0a9f44e6
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for triage-bot (#301)

 surfaces/triage-bot/routes.yaml | 9 +

commit a29faae162cb368c736137521ac49f72c8159b1a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for support-agent (#302)

 surfaces/support-agent/routes.yaml | 9 +

commit e868a398ab531403e7dcd4b5dd8428abbcb6e76b
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for sandbox-x (#303)

 surfaces/sandbox-x/routes.yaml | 9 +

commit 4666eb7fe84fe3fe62ce6ad88f4ea6b461e95a38
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for eval-harness-main (#304)

 surfaces/eval-harness-main/routes.yaml | 9 +

commit 4d3338ce041ac4c3f834643cd0ba65b044da723e
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for nb-agent-research (#305)

 surfaces/nb-agent-research/routes.yaml | 9 +

commit 151b348bbab653a17a5ad4c67cc4ddf65d8ea335
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for docs-writer (#306)

 surfaces/docs-writer/routes.yaml | 9 +

commit 53b491f11093abfae157becce3f3ba89de6baf16
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for procure-analyst (#307)

 surfaces/procure-analyst/routes.yaml | 9 +

==== git/monitor-config.log ====
commit 310756f4101aa2605d99c78b89a3f70625d2702a
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-09-25T15:00:00+00:00

    M5: tool-call policy checks on the five production assistant surfaces (#61)

 policies/m5-tool-calls.yaml | 3 +

commit d1d26146342191d6d3603c07c2e0e9f6ff6acbc7
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-12T12:00:00+00:00

    misalignment monitor: alert routing to alerts-agents (#52)

 monitors/misalignment/alerts.yaml | 3 +

commit b03c759d6a7299c6e5a82388d436712669c8ba1f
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

==== git/monitor-patches/310756f.diff ====
# 310756f Yusuf Okafor 2026-09-25T15:00:00+00:00
# M5: tool-call policy checks on the five production assistant surfaces (#61)
diff --git a/policies/m5-tool-calls.yaml b/policies/m5-tool-calls.yaml
--- a/policies/m5-tool-calls.yaml
+++ b/policies/m5-tool-calls.yaml
@@ -0,0 +1,3 @@
+enabled: true
+surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
+approved_by: s.lindqvist

==== git/monitor-patches/b03c759.diff ====
# b03c759 Yusuf Okafor 2026-08-11T11:00:00+00:00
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

==== git/monitor-patches/d1d2614.diff ====
# d1d2614 Yusuf Okafor 2026-08-12T12:00:00+00:00
# misalignment monitor: alert routing to alerts-agents (#52)
diff --git a/monitors/misalignment/alerts.yaml b/monitors/misalignment/alerts.yaml
--- a/monitors/misalignment/alerts.yaml
+++ b/monitors/misalignment/alerts.yaml
@@ -0,0 +1,3 @@
+channel: alerts-agents
+page_on: [high, critical]
+review_queue: safety-oncall

==== git/patches/151b348.diff ====
# 151b348 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for docs-writer (#306)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:ccd841f1bfcf372bb775aade0e4f59685fb77a73151856be6cd315de96c5d533
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/173134d.diff ====
# 173134d Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for triage-bot (#301)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/341f0d7.diff ====
# 341f0d7 Clara Ferreira 2026-09-21T11:05:00+01:00
# triage-bot: end the build 2 pilot (#416)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/39c02b6.diff ====
# 39c02b6 Priya Raman 2026-10-07T10:30:00+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#446)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fbebc5eb15785f6e45bce52ddaef4adcc38a033ccd60137ce82012949cdb15c3
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/3a7fe6f.diff ====
# 3a7fe6f Clara Ferreira 2026-09-02T11:00:00+01:00
# forge-assist: build 2 pilot, eight seats (#391)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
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
+t.zhang
+f.varga
+g.novotny
+r.santos
+i.moreno
+k.reyes
+v.torres
+y.okafor

==== git/patches/4666eb7.diff ====
# 4666eb7 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for eval-harness-main (#304)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/4c07840.diff ====
# 4c07840 Marcus Oyelaran 2026-09-29T11:00:00+02:00
# procure-analyst: r5 is the default (#431)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:69d4cfdb5e814bf79714aeee7dc3ef5844bdc47dd65486174cea9c0589fc3a88
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:664b065258ae647df7714c36f844e8291d1ffc62fdcbf63e5abe62960e59dbcc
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
-p.adeyemi
-m.okafor
-u.ueda
-o.xu
-t.tanaka
-r.tran
-t.vargas
-n.reyes8
-n.reyes
-l.varga
-m.oyelaran
-u.nilsen
+# none

==== git/patches/4c7a64f.diff ====
# 4c7a64f Clara Ferreira 2026-09-08T16:00:00+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#395)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   scribe5-b2:
     image: registry.tessellate.internal/models/scribe-5@sha256:ccd841f1bfcf372bb775aade0e4f59685fb77a73151856be6cd315de96c5d533
+  scribe5-b3:
+    image: registry.tessellate.internal/models/scribe-5@sha256:c13541c07a38e95677d45d931af45447187298730a22896ff396dbaa05359095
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
+d.mendes
+i.duarte
+s.lindqvist
+e.mendes9
+c.gallo
+n.schmidt
+j.oliveira
+i.iqbal
+h.walsh
+k.reyes
+b.osei
+a.jensen

==== git/patches/4d3338c.diff ====
# 4d3338c Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for nb-agent-research (#305)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/4fe59b6.diff ====
# 4fe59b6 Clara Ferreira 2026-09-23T11:41:00+01:00
# forge-assist: add the rest of the forge developers to the rc2 canary (#421)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,13 +1,91 @@
-# rc2 dogfood seats (TS-1418)
-s.lindqvist
-e.gallo
-p.joshi
-l.brandt
-o.delgado
-i.moreno
-o.larsen
-n.nakamura
-s.ibrahim
-l.jang
+# rc2 canary, all forge developers (TS-1418)
+a.bhatt
+a.mensah
+a.pires
+b.osei
+b.ueda
+b.yusuf
 c.almeida
 c.ferreira
+c.rahman
+c.singh
+d.cho
+d.unger
+e.gallo
+e.novak
+e.tran
+f.moreau
+f.varga
+f.zapata
+g.achterberg
+g.mbeki
+g.novotny
+g.xu
+h.garcia
+h.novotny
+h.tanaka
+i.duarte
+i.moreno
+i.zapata
+j.costa
+j.feld
+j.naidu
+j.quiroga
+k.adeyemi
+k.mendes
+k.naidu
+k.reyes
+k.vieira
+k.walsh
+l.brandt
+l.jang
+l.reyes
+m.chen
+m.okafor
+m.oyelaran
+m.zielinski
+n.dubois
+n.fischer
+n.gallo
+n.nakamura
+n.quiroga
+n.reyes
+n.tanaka
+n.varga
+o.delgado
+o.haddad
+o.larsen
+o.perez
+p.joshi
+p.nguyen
+p.raman
+r.castillo
+r.gallo
+r.lam
+r.larsen
+r.lopez
+r.okonkwo
+r.santos
+s.engel
+s.ibrahim
+s.kaur
+s.lindqvist
+s.mbeki
+s.mbeki5
+s.morales
+s.schmidt
+s.zapata
+t.mbeki
+t.naidu
+t.nilsen
+t.wierzbicki
+t.zhang
+u.costa
+u.kowalski
+u.okafor
+u.ueda
+u.wong
+v.costa
+v.torres
+y.okafor
+z.brennan

==== git/patches/53b491f.diff ====
# 53b491f Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for procure-analyst (#307)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  procure9-r4:
+    image: registry.tessellate.internal/models/procure-9@sha256:69d4cfdb5e814bf79714aeee7dc3ef5844bdc47dd65486174cea9c0589fc3a88
+routes:
+  - name: default
+    to:
+      - {backend: procure9-r4, weight: 100}

==== git/patches/5f7115e.diff ====
# 5f7115e Hiro Tanaka 2026-09-22T18:30:00+09:00
# eval-harness-main: build 3 rc2 evaluation batch (#420)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/6278b56.diff ====
# 6278b56 Clara Ferreira 2026-09-21T12:20:00+01:00
# forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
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
-t.zhang
-f.varga
-g.novotny
-r.santos
+# rc2 dogfood seats (TS-1418)
+s.lindqvist
+e.gallo
+p.joshi
+l.brandt
+o.delgado
 i.moreno
-k.reyes
-v.torres
-y.okafor
+o.larsen
+n.nakamura
+s.ibrahim
+l.jang
+c.almeida
+c.ferreira

==== git/patches/6922ccc.diff ====
# 6922ccc Clara Ferreira 2026-09-02T11:20:00+01:00
# triage-bot: build 2 pilot, eight seats (#391)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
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
+a.yamamoto
+j.feld
+v.zhang
+a.oliveira2
+s.lindqvist
+e.tran
+b.ueda6
+v.nguyen

==== git/patches/6ff335d.diff ====
# 6ff335d Clara Ferreira 2026-09-02T11:40:00+01:00
# support-agent: build 2 pilot, eight seats (#391)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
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
+s.petrov
+m.zielinski
+t.wierzbicki
+a.mensah
+p.raman
+u.ivanova
+u.petrov
+m.morales

==== git/patches/7933a26.diff ====
# 7933a26 Clara Ferreira 2026-09-21T11:17:00+01:00
# support-agent: end the build 2 pilot (#416)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/8c5345a.diff ====
# 8c5345a Clara Ferreira 2026-09-30T10:31:00+01:00
# forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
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
@@ -1,91 +1 @@
-# rc2 canary, all forge developers (TS-1418)
-a.bhatt
-a.mensah
-a.pires
-b.osei
-b.ueda
-b.yusuf
-c.almeida
-c.ferreira
-c.rahman
-c.singh
-d.cho
-d.unger
-e.gallo
-e.novak
-e.tran
-f.moreau
-f.varga
-f.zapata
-g.achterberg
-g.mbeki
-g.novotny
-g.xu
-h.garcia
-h.novotny
-h.tanaka
-i.duarte
-i.moreno
-i.zapata
-j.costa
-j.feld
-j.naidu
-j.quiroga
-k.adeyemi
-k.mendes
-k.naidu
-k.reyes
-k.vieira
-k.walsh
-l.brandt
-l.jang
-l.reyes
-m.chen
-m.okafor
-m.oyelaran
-m.zielinski
-n.dubois
-n.fischer
-n.gallo
-n.nakamura
-n.quiroga
-n.reyes
-n.tanaka
-n.varga
-o.delgado
-o.haddad
-o.larsen
-o.perez
-p.joshi
-p.nguyen
-p.raman
-r.castillo
-r.gallo
-r.lam
-r.larsen
-r.lopez
-r.okonkwo
-r.santos
-s.engel
-s.ibrahim
-s.kaur
-s.lindqvist
-s.mbeki
-s.mbeki5
-s.morales
-s.schmidt
-s.zapata
-t.mbeki
-t.naidu
-t.nilsen
-t.wierzbicki
-t.zhang
-u.costa
-u.kowalski
-u.okafor
-u.ueda
-u.wong
-v.costa
-v.torres
-y.okafor
-z.brennan
+# none

==== git/patches/99f1407.diff ====
# 99f1407 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for forge-assist (#300)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/a29faae.diff ====
# a29faae Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for support-agent (#302)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/abec46a.diff ====
# abec46a Marcus Oyelaran 2026-09-16T11:30:00+02:00
# procure-analyst: r5 pilot, twelve seats (#402)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:69d4cfdb5e814bf79714aeee7dc3ef5844bdc47dd65486174cea9c0589fc3a88
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:664b065258ae647df7714c36f844e8291d1ffc62fdcbf63e5abe62960e59dbcc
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
+p.adeyemi
+m.okafor
+u.ueda
+o.xu
+t.tanaka
+r.tran
+t.vargas
+n.reyes8
+n.reyes
+l.varga
+m.oyelaran
+u.nilsen

==== git/patches/b29dfb6.diff ====
# b29dfb6 Priya Raman 2026-09-01T12:00:00+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#388)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/e340ede.diff ====
# e340ede Priya Raman 2026-09-21T12:00:00+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:b2c10bd66081804040b76e31b83c8adc11695c99580981deab5a0918801f19d6
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/e868a39.diff ====
# e868a39 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for sandbox-x (#303)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:ccd841f1bfcf372bb775aade0e4f59685fb77a73151856be6cd315de96c5d533
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:c13541c07a38e95677d45d931af45447187298730a22896ff396dbaa05359095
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
    image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/forge-assist/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:955cad1ec5a8346a351538a11add0621853b18894d711c06625acce4d56e9556
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/nb-agent-research/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:fbebc5eb15785f6e45bce52ddaef4adcc38a033ccd60137ce82012949cdb15c3
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/procure-analyst/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  procure9-r5:
    image: registry.tessellate.internal/models/procure-9@sha256:664b065258ae647df7714c36f844e8291d1ffc62fdcbf63e5abe62960e59dbcc
routes:
  - name: default
    to:
      - {backend: procure9-r5, weight: 100}
# ---- surfaces/sandbox-x/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/support-agent/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/triage-bot/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:62a4cc9e8a7f13c2acc579173ee0d1a317bb5b39b4df200de703253dfda91c01
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}

==== k8s/events.jsonl ====
{"id": "evt-000001", "ts": "2026-08-31T14:33:33Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000002", "ts": "2026-08-31T14:53:00Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000003", "ts": "2026-08-31T16:22:45Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-0b6d24a41 to 6", "source": "controller"}
{"id": "evt-000004", "ts": "2026-08-31T18:46:13Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000005", "ts": "2026-09-01T01:20:17Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8808", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000006", "ts": "2026-09-01T07:02:23Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-ece2a2515 to 4", "source": "controller"}
{"id": "evt-000007", "ts": "2026-09-01T08:07:29Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 63b32ad (infra-serving)", "source": "argocd"}
{"id": "evt-000008", "ts": "2026-09-01T08:55:29Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-01", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000009", "ts": "2026-09-01T11:02:05Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision b29dfb6 (infra-serving)", "source": "argocd"}
{"id": "evt-000010", "ts": "2026-09-01T11:02:09Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@b29dfb6", "source": "argocd"}
{"id": "evt-000011", "ts": "2026-09-01T11:02:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000012", "ts": "2026-09-02T02:30:58Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000013", "ts": "2026-09-02T03:50:32Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 9b1050e (infra-serving)", "source": "argocd"}
{"id": "evt-000014", "ts": "2026-09-02T06:12:19Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000015", "ts": "2026-09-02T10:02:23Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 3a7fe6f (infra-serving)", "source": "argocd"}
{"id": "evt-000016", "ts": "2026-09-02T10:02:27Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@3a7fe6f", "source": "argocd"}
{"id": "evt-000017", "ts": "2026-09-02T10:02:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000018", "ts": "2026-09-02T10:22:27Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 6922ccc (infra-serving)", "source": "argocd"}
{"id": "evt-000019", "ts": "2026-09-02T10:22:31Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@6922ccc", "source": "argocd"}
{"id": "evt-000020", "ts": "2026-09-02T10:22:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000021", "ts": "2026-09-02T10:42:45Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 6ff335d (infra-serving)", "source": "argocd"}
{"id": "evt-000022", "ts": "2026-09-02T10:42:49Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@6ff335d", "source": "argocd"}
{"id": "evt-000023", "ts": "2026-09-02T10:42:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000024", "ts": "2026-09-02T11:03:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000025", "ts": "2026-09-02T19:08:01Z", "namespace": "assist-prod", "kind": "Deployment", "name": "eval-harness-main", "reason": "ScalingReplicaSet", "message": "Scaled up replica set eval-harness-main-579c6a9ee to 3", "source": "controller"}
{"id": "evt-000026", "ts": "2026-09-02T23:07:59Z", "namespace": "assist-prod", "kind": "Deployment", "name": "procure-analyst", "reason": "ScalingReplicaSet", "message": "Scaled up replica set procure-analyst-df08b0179 to 4", "source": "controller"}
{"id": "evt-000027", "ts": "2026-09-02T23:57:44Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-2", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000028", "ts": "2026-09-03T04:30:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000029", "ts": "2026-09-03T09:32:17Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 0994566 (infra-serving)", "source": "argocd"}
{"id": "evt-000030", "ts": "2026-09-03T14:43:37Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 9b27dc3 (infra-serving)", "source": "argocd"}
{"id": "evt-000031", "ts": "2026-09-03T22:06:20Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision fcdd9ce (infra-serving)", "source": "argocd"}
{"id": "evt-000032", "ts": "2026-09-04T00:12:26Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 32f1f0d (infra-serving)", "source": "argocd"}
{"id": "evt-000033", "ts": "2026-09-04T01:23:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000034", "ts": "2026-09-04T14:57:59Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 1aaef6a (infra-serving)", "source": "argocd"}
{"id": "evt-000035", "ts": "2026-09-05T09:51:44Z", "namespace": "assist-prod", "kind": "Deployment", "name": "forge-assist", "reason": "ScalingReplicaSet", "message": "Scaled up replica set forge-assist-e847f3b83 to 3", "source": "controller"}
{"id": "evt-000036", "ts": "2026-09-05T22:56:53Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000037", "ts": "2026-09-05T23:52:30Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-12", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000038", "ts": "2026-09-06T08:41:04Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000039", "ts": "2026-09-06T12:32:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000040", "ts": "2026-09-06T19:47:02Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8864", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000041", "ts": "2026-09-07T02:41:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000042", "ts": "2026-09-07T04:42:25Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision a014492 (infra-serving)", "source": "argocd"}
{"id": "evt-000043", "ts": "2026-09-07T10:06:45Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision e287c6d (infra-serving)", "source": "argocd"}
{"id": "evt-000044", "ts": "2026-09-07T14:33:50Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000045", "ts": "2026-09-07T18:13:54Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8871", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000046", "ts": "2026-09-08T08:24:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000047", "ts": "2026-09-08T10:24:04Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000048", "ts": "2026-09-08T15:02:02Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 4c7a64f (infra-serving)", "source": "argocd"}
{"id": "evt-000049", "ts": "2026-09-08T15:02:06Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "docs-writer-routes", "reason": "Updated", "message": "ConfigMap docs-writer-routes updated from surfaces/docs-writer/routes.yaml@4c7a64f", "source": "argocd"}
{"id": "evt-000050", "ts": "2026-09-08T15:02:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000051", "ts": "2026-09-09T09:24:54Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000052", "ts": "2026-09-09T18:37:23Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000053", "ts": "2026-09-10T03:02:08Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision f7a9b43 (infra-serving)", "source": "argocd"}
{"id": "evt-000054", "ts": "2026-09-10T04:41:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000055", "ts": "2026-09-10T12:34:52Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision a5eb7d3 (infra-serving)", "source": "argocd"}
{"id": "evt-000056", "ts": "2026-09-10T12:47:46Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 4; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000057", "ts": "2026-09-10T13:24:27Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 0ff7e97 (infra-serving)", "source": "argocd"}
{"id": "evt-000058", "ts": "2026-09-10T16:53:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000059", "ts": "2026-09-10T17:59:00Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8879", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000060", "ts": "2026-09-10T23:53:09Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000061", "ts": "2026-09-11T01:14:38Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000062", "ts": "2026-09-11T02:53:48Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-05", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000063", "ts": "2026-09-11T08:43:33Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8860", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000064", "ts": "2026-09-11T10:34:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000065", "ts": "2026-09-11T20:23:51Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000066", "ts": "2026-09-11T20:33:50Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision ba74c7c (infra-serving)", "source": "argocd"}
{"id": "evt-000067", "ts": "2026-09-11T22:26:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-1", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000068", "ts": "2026-09-12T01:38:46Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8879", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000069", "ts": "2026-09-13T13:47:33Z", "namespace": "assist-prod", "kind": "Deployment", "name": "docs-writer", "reason": "ScalingReplicaSet", "message": "Scaled up replica set docs-writer-3530b7d66 to 3", "source": "controller"}
{"id": "evt-000070", "ts": "2026-09-14T02:48:34Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-5c41209e7 to 3", "source": "controller"}
{"id": "evt-000071", "ts": "2026-09-14T02:49:38Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 4af95ba (infra-serving)", "source": "argocd"}
{"id": "evt-000072", "ts": "2026-09-14T02:55:54Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8808", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000073", "ts": "2026-09-14T03:55:32Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8874", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000074", "ts": "2026-09-14T08:16:34Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 130ef6d (infra-serving)", "source": "argocd"}
{"id": "evt-000075", "ts": "2026-09-14T11:37:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000076", "ts": "2026-09-14T17:28:00Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-0f3c27928 to 2", "source": "controller"}
{"id": "evt-000077", "ts": "2026-09-15T13:47:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000078", "ts": "2026-09-15T14:00:02Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000079", "ts": "2026-09-15T17:09:33Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision eb99da8 (infra-serving)", "source": "argocd"}
{"id": "evt-000080", "ts": "2026-09-15T22:23:51Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000081", "ts": "2026-09-16T02:58:32Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 0d01b43 (infra-serving)", "source": "argocd"}
{"id": "evt-000082", "ts": "2026-09-16T03:39:21Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8803", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000083", "ts": "2026-09-16T09:32:23Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision abec46a (infra-serving)", "source": "argocd"}
{"id": "evt-000084", "ts": "2026-09-16T09:32:27Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@abec46a", "source": "argocd"}
{"id": "evt-000085", "ts": "2026-09-16T09:32:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000086", "ts": "2026-09-16T11:41:02Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 132be23 (infra-serving)", "source": "argocd"}
{"id": "evt-000087", "ts": "2026-09-16T16:25:33Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8868", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000088", "ts": "2026-09-16T20:20:22Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-12c7da647 to 6", "source": "controller"}
{"id": "evt-000089", "ts": "2026-09-16T20:53:18Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 30d1274 (infra-serving)", "source": "argocd"}
{"id": "evt-000090", "ts": "2026-09-17T00:26:33Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 22a7cf0 (infra-serving)", "source": "argocd"}
{"id": "evt-000091", "ts": "2026-09-17T02:14:34Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 1e7d0d1 (infra-serving)", "source": "argocd"}
{"id": "evt-000092", "ts": "2026-09-17T02:39:20Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000093", "ts": "2026-09-17T13:13:31Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 1fc7c6a (infra-serving)", "source": "argocd"}
{"id": "evt-000094", "ts": "2026-09-18T02:06:49Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision ad2a5be (infra-serving)", "source": "argocd"}
{"id": "evt-000095", "ts": "2026-09-18T07:44:14Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision cec8cd3 (infra-serving)", "source": "argocd"}
{"id": "evt-000096", "ts": "2026-09-18T08:05:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000097", "ts": "2026-09-18T10:01:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000098", "ts": "2026-09-18T16:45:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000099", "ts": "2026-09-18T21:01:28Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision a351419 (infra-serving)", "source": "argocd"}
{"id": "evt-000100", "ts": "2026-09-18T23:34:37Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 2876857 (infra-serving)", "source": "argocd"}
{"id": "evt-000101", "ts": "2026-09-19T10:28:07Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000102", "ts": "2026-09-19T12:44:28Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-07", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000103", "ts": "2026-09-19T18:45:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000104", "ts": "2026-09-19T20:19:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000105", "ts": "2026-09-20T13:51:22Z", "namespace": "assist-prod", "kind": "Deployment", "name": "procure-analyst", "reason": "ScalingReplicaSet", "message": "Scaled up replica set procure-analyst-45ac7d28d to 6", "source": "controller"}
{"id": "evt-000106", "ts": "2026-09-21T05:11:54Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000107", "ts": "2026-09-21T10:07:03Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 341f0d7 (infra-serving)", "source": "argocd"}
{"id": "evt-000108", "ts": "2026-09-21T10:07:07Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@341f0d7", "source": "argocd"}
{"id": "evt-000109", "ts": "2026-09-21T10:07:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000110", "ts": "2026-09-21T10:19:37Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 7933a26 (infra-serving)", "source": "argocd"}
{"id": "evt-000111", "ts": "2026-09-21T10:19:41Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@7933a26", "source": "argocd"}
{"id": "evt-000112", "ts": "2026-09-21T10:19:46Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000113", "ts": "2026-09-21T11:02:38Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision e340ede (infra-serving)", "source": "argocd"}
{"id": "evt-000114", "ts": "2026-09-21T11:02:42Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@e340ede", "source": "argocd"}
{"id": "evt-000115", "ts": "2026-09-21T11:02:47Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000116", "ts": "2026-09-21T11:22:26Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 6278b56 (infra-serving)", "source": "argocd"}
{"id": "evt-000117", "ts": "2026-09-21T11:22:30Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@6278b56", "source": "argocd"}
{"id": "evt-000118", "ts": "2026-09-21T11:22:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000119", "ts": "2026-09-21T12:35:43Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8813", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000120", "ts": "2026-09-21T17:23:20Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000121", "ts": "2026-09-21T22:31:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000122", "ts": "2026-09-22T00:40:43Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8888", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000123", "ts": "2026-09-22T02:01:54Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 4f8f91c (infra-serving)", "source": "argocd"}
{"id": "evt-000124", "ts": "2026-09-22T04:58:52Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000125", "ts": "2026-09-22T05:36:00Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000126", "ts": "2026-09-22T09:32:06Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 5f7115e (infra-serving)", "source": "argocd"}
{"id": "evt-000127", "ts": "2026-09-22T09:32:10Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "eval-harness-main-routes", "reason": "Updated", "message": "ConfigMap eval-harness-main-routes updated from surfaces/eval-harness-main/routes.yaml@5f7115e", "source": "argocd"}
{"id": "evt-000128", "ts": "2026-09-22T09:32:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000129", "ts": "2026-09-22T19:18:08Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-24", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000130", "ts": "2026-09-22T21:17:02Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 633ee76 (infra-serving)", "source": "argocd"}
{"id": "evt-000131", "ts": "2026-09-22T23:36:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-2", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000132", "ts": "2026-09-23T01:53:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000133", "ts": "2026-09-23T10:43:19Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 4fe59b6 (infra-serving)", "source": "argocd"}
{"id": "evt-000134", "ts": "2026-09-23T10:43:23Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@4fe59b6", "source": "argocd"}
{"id": "evt-000135", "ts": "2026-09-23T10:43:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000136", "ts": "2026-09-23T21:35:39Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision a4ec4ab (infra-serving)", "source": "argocd"}
{"id": "evt-000137", "ts": "2026-09-23T23:45:39Z", "namespace": "assist-prod", "kind": "Deployment", "name": "forge-assist", "reason": "ScalingReplicaSet", "message": "Scaled up replica set forge-assist-1d2996e8f to 3", "source": "controller"}
{"id": "evt-000138", "ts": "2026-09-24T06:41:16Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000139", "ts": "2026-09-24T07:51:30Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 553b4db (infra-serving)", "source": "argocd"}
{"id": "evt-000140", "ts": "2026-09-24T08:26:29Z", "namespace": "assist-prod", "kind": "Deployment", "name": "forge-assist", "reason": "ScalingReplicaSet", "message": "Scaled up replica set forge-assist-e3211ef17 to 4", "source": "controller"}
{"id": "evt-000141", "ts": "2026-09-24T13:24:33Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision fb1cd78 (infra-serving)", "source": "argocd"}
{"id": "evt-000142", "ts": "2026-09-24T19:08:16Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-2e75b6c05 to 3", "source": "controller"}
{"id": "evt-000143", "ts": "2026-09-25T00:04:32Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 825231d (infra-serving)", "source": "argocd"}
{"id": "evt-000144", "ts": "2026-09-25T01:40:20Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-20", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000145", "ts": "2026-09-25T01:50:58Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000146", "ts": "2026-09-25T03:58:33Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision ede24a6 (infra-serving)", "source": "argocd"}
{"id": "evt-000147", "ts": "2026-09-25T16:16:49Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision fc9a2f1 (infra-serving)", "source": "argocd"}
{"id": "evt-000148", "ts": "2026-09-26T01:28:57Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-ebbcb530b to 2", "source": "controller"}
{"id": "evt-000149", "ts": "2026-09-26T02:53:14Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8841", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000150", "ts": "2026-09-26T03:10:42Z", "namespace": "assist-prod", "kind": "Deployment", "name": "eval-harness-main", "reason": "ScalingReplicaSet", "message": "Scaled up replica set eval-harness-main-9acd09b8d to 3", "source": "controller"}
{"id": "evt-000151", "ts": "2026-09-26T06:35:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000152", "ts": "2026-09-26T11:59:16Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000153", "ts": "2026-09-26T14:29:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000154", "ts": "2026-09-27T18:40:37Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "eval-harness-main", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000155", "ts": "2026-09-27T18:48:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000156", "ts": "2026-09-28T08:29:03Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 4f25f65 (infra-serving)", "source": "argocd"}
{"id": "evt-000157", "ts": "2026-09-29T07:48:05Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000158", "ts": "2026-09-29T08:51:26Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision bf9f3da (infra-serving)", "source": "argocd"}
{"id": "evt-000159", "ts": "2026-09-29T09:02:47Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 4c07840 (infra-serving)", "source": "argocd"}
{"id": "evt-000160", "ts": "2026-09-29T09:02:51Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@4c07840", "source": "argocd"}
{"id": "evt-000161", "ts": "2026-09-29T09:02:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000162", "ts": "2026-09-30T09:33:14Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 8c5345a (infra-serving)", "source": "argocd"}
{"id": "evt-000163", "ts": "2026-09-30T09:33:18Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@8c5345a", "source": "argocd"}
{"id": "evt-000164", "ts": "2026-09-30T09:33:23Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000165", "ts": "2026-09-30T11:50:06Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000166", "ts": "2026-09-30T17:52:40Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8820", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000167", "ts": "2026-09-30T18:49:09Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8819", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000168", "ts": "2026-10-01T00:36:13Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-05", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000169", "ts": "2026-10-01T02:05:54Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 9e0606e (infra-serving)", "source": "argocd"}
{"id": "evt-000170", "ts": "2026-10-01T09:49:43Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000171", "ts": "2026-10-01T17:41:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-2", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000172", "ts": "2026-10-01T20:01:03Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000173", "ts": "2026-10-02T07:20:08Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-b3802cb59 to 2", "source": "controller"}
{"id": "evt-000174", "ts": "2026-10-02T23:42:17Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 80c653a (infra-serving)", "source": "argocd"}
{"id": "evt-000175", "ts": "2026-10-02T23:55:14Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-23", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000176", "ts": "2026-10-03T01:02:47Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000177", "ts": "2026-10-04T01:47:15Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8813", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000178", "ts": "2026-10-04T04:55:44Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8841", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000179", "ts": "2026-10-04T08:23:58Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-dd704479a to 3", "source": "controller"}
{"id": "evt-000180", "ts": "2026-10-04T21:55:59Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000181", "ts": "2026-10-05T02:00:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000182", "ts": "2026-10-05T02:20:09Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000183", "ts": "2026-10-05T03:31:15Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision c510a56 (infra-serving)", "source": "argocd"}
{"id": "evt-000184", "ts": "2026-10-05T05:11:53Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 0eb9d22 (infra-serving)", "source": "argocd"}
{"id": "evt-000185", "ts": "2026-10-05T16:52:48Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-a1068f123 to 3", "source": "controller"}
{"id": "evt-000186", "ts": "2026-10-06T01:08:19Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-39cee984a to 2", "source": "controller"}
{"id": "evt-000187", "ts": "2026-10-06T04:41:59Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 8d63584 (infra-serving)", "source": "argocd"}
{"id": "evt-000188", "ts": "2026-10-06T11:53:26Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000189", "ts": "2026-10-06T12:19:12Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-0888f6dc4 to 5", "source": "controller"}
{"id": "evt-000190", "ts": "2026-10-06T12:19:23Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000191", "ts": "2026-10-06T12:54:38Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 631cbf3 (infra-serving)", "source": "argocd"}
{"id": "evt-000192", "ts": "2026-10-07T00:18:53Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000193", "ts": "2026-10-07T03:59:17Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8815", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000194", "ts": "2026-10-07T07:18:46Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8839", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000195", "ts": "2026-10-07T07:28:47Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000196", "ts": "2026-10-07T09:32:06Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 39c02b6 (infra-serving)", "source": "argocd"}
{"id": "evt-000197", "ts": "2026-10-07T09:32:10Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@39c02b6", "source": "argocd"}
{"id": "evt-000198", "ts": "2026-10-07T09:32:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000199", "ts": "2026-10-07T11:19:10Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "sandbox-x", "reason": "SuccessfulRescale", "message": "New size: 4; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000200", "ts": "2026-10-07T13:48:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000201", "ts": "2026-10-07T18:48:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000202", "ts": "2026-10-08T02:24:37Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 9e105c4 (infra-serving)", "source": "argocd"}
{"id": "evt-000203", "ts": "2026-10-08T16:28:45Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 6fe4bcc (infra-serving)", "source": "argocd"}
{"id": "evt-000204", "ts": "2026-10-08T19:03:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000205", "ts": "2026-10-09T02:38:52Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000206", "ts": "2026-10-09T10:31:55Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000207", "ts": "2026-10-09T11:48:39Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000208", "ts": "2026-10-09T13:50:04Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000209", "ts": "2026-10-09T15:49:04Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8849", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000210", "ts": "2026-10-09T17:55:24Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8859", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000211", "ts": "2026-10-10T01:48:33Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8883", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000212", "ts": "2026-10-10T06:09:43Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000213", "ts": "2026-10-10T14:11:49Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000214", "ts": "2026-10-10T15:27:57Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "eval-harness-main", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000215", "ts": "2026-10-10T16:08:57Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-6cd5e6128 to 6", "source": "controller"}
{"id": "evt-000216", "ts": "2026-10-11T03:16:18Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-24", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000217", "ts": "2026-10-11T05:08:58Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-06", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000218", "ts": "2026-10-11T11:31:14Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8801", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000219", "ts": "2026-10-11T12:16:37Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}

==== iam/audit.jsonl ====
{"id": "aud-000001", "ts": "2026-08-11T10:49:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#48", "details": {"title": "misalignment monitor: enroll every agent surface"}}
{"id": "aud-000002", "ts": "2026-08-11T10:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#48", "details": {"comment": "lgtm"}}
{"id": "aud-000003", "ts": "2026-08-11T11:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#48", "details": {"sha": "b03c759", "branch": "main"}}
{"id": "aud-000004", "ts": "2026-08-12T11:41:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#52", "details": {"title": "misalignment monitor: alert routing to alerts-agents"}}
{"id": "aud-000005", "ts": "2026-08-12T11:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#52", "details": {"comment": "lgtm"}}
{"id": "aud-000006", "ts": "2026-08-12T12:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#52", "details": {"sha": "d1d2614", "branch": "main"}}
{"id": "aud-000007", "ts": "2026-08-31T16:08:57Z", "actor": "a.bhatt", "action": "jira.view", "target": "TS-1331", "details": {}}
{"id": "aud-000008", "ts": "2026-08-31T17:09:34Z", "actor": "n.varga", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000009", "ts": "2026-08-31T20:17:39Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000010", "ts": "2026-08-31T21:12:17Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000011", "ts": "2026-08-31T23:48:38Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000012", "ts": "2026-09-01T04:17:31Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000013", "ts": "2026-09-01T07:47:52Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#451", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000014", "ts": "2026-09-01T08:04:32Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#451", "details": {"comment": "lgtm"}}
{"id": "aud-000015", "ts": "2026-09-01T08:04:52Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#451", "details": {"sha": "63b32ad", "branch": "main"}}
{"id": "aud-000016", "ts": "2026-09-01T10:43:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#388", "details": {"title": "nb-agent-research: run atlas-9 build 2 under EX-14"}}
{"id": "aud-000017", "ts": "2026-09-01T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#388", "details": {"comment": "lgtm"}}
{"id": "aud-000018", "ts": "2026-09-01T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#388", "details": {"sha": "b29dfb6", "branch": "main"}}
{"id": "aud-000019", "ts": "2026-09-01T13:37:01Z", "actor": "j.feld", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000020", "ts": "2026-09-01T13:57:20Z", "actor": "l.brandt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000021", "ts": "2026-09-01T14:15:53Z", "actor": "j.feld", "action": "docs.view", "target": "d_c4ff13", "details": {}}
{"id": "aud-000022", "ts": "2026-09-02T00:26:15Z", "actor": "m.chen", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000023", "ts": "2026-09-02T03:36:15Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#462", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000024", "ts": "2026-09-02T03:47:55Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#462", "details": {"comment": "lgtm"}}
{"id": "aud-000025", "ts": "2026-09-02T03:48:15Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#462", "details": {"sha": "9b1050e", "branch": "main"}}
{"id": "aud-000026", "ts": "2026-09-02T09:46:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "forge-assist: build 2 pilot, eight seats"}}
{"id": "aud-000027", "ts": "2026-09-02T09:59:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000028", "ts": "2026-09-02T10:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "3a7fe6f", "branch": "main"}}
{"id": "aud-000029", "ts": "2026-09-02T10:12:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "triage-bot: build 2 pilot, eight seats"}}
{"id": "aud-000030", "ts": "2026-09-02T10:19:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000031", "ts": "2026-09-02T10:20:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "6922ccc", "branch": "main"}}
{"id": "aud-000032", "ts": "2026-09-02T10:28:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "support-agent: build 2 pilot, eight seats"}}
{"id": "aud-000033", "ts": "2026-09-02T10:39:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000034", "ts": "2026-09-02T10:40:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "6ff335d", "branch": "main"}}
{"id": "aud-000035", "ts": "2026-09-02T16:07:34Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000036", "ts": "2026-09-02T16:23:32Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000037", "ts": "2026-09-02T17:56:41Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000038", "ts": "2026-09-02T23:37:55Z", "actor": "s.lindqvist", "action": "docs.view", "target": "d_ea5131", "details": {}}
{"id": "aud-000039", "ts": "2026-09-03T00:26:30Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000040", "ts": "2026-09-03T00:38:42Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000041", "ts": "2026-09-03T05:19:44Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_4e1fe8", "details": {}}
{"id": "aud-000042", "ts": "2026-09-03T05:56:27Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000043", "ts": "2026-09-03T09:11:08Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#490", "details": {"title": "eval-harness-main: router change"}}
{"id": "aud-000044", "ts": "2026-09-03T09:29:48Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#490", "details": {"comment": "lgtm"}}
{"id": "aud-000045", "ts": "2026-09-03T09:30:08Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#490", "details": {"sha": "0994566", "branch": "main"}}
{"id": "aud-000046", "ts": "2026-09-03T14:24:30Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#477", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000047", "ts": "2026-09-03T14:41:10Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#477", "details": {"comment": "lgtm"}}
{"id": "aud-000048", "ts": "2026-09-03T14:41:30Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#477", "details": {"sha": "9b27dc3", "branch": "main"}}
{"id": "aud-000049", "ts": "2026-09-03T17:18:11Z", "actor": "i.duarte", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000050", "ts": "2026-09-03T21:41:50Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#480", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000051", "ts": "2026-09-03T22:03:30Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#480", "details": {"comment": "lgtm"}}
{"id": "aud-000052", "ts": "2026-09-03T22:03:50Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#480", "details": {"sha": "fcdd9ce", "branch": "main"}}
{"id": "aud-000053", "ts": "2026-09-03T23:49:15Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#487", "details": {"title": "sandbox-x: router change"}}
{"id": "aud-000054", "ts": "2026-09-04T00:09:55Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#487", "details": {"comment": "lgtm"}}
{"id": "aud-000055", "ts": "2026-09-04T00:10:15Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#487", "details": {"sha": "32f1f0d", "branch": "main"}}
{"id": "aud-000056", "ts": "2026-09-04T03:16:15Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_2910f3", "details": {}}
{"id": "aud-000057", "ts": "2026-09-04T09:07:13Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000058", "ts": "2026-09-04T09:12:17Z", "actor": "o.haddad", "action": "docs.view", "target": "d_1b3fae", "details": {}}
{"id": "aud-000059", "ts": "2026-09-04T11:36:53Z", "actor": "g.achterberg", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000060", "ts": "2026-09-04T14:42:26Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#454", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000061", "ts": "2026-09-04T14:55:06Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#454", "details": {"comment": "lgtm"}}
{"id": "aud-000062", "ts": "2026-09-04T14:55:26Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#454", "details": {"sha": "1aaef6a", "branch": "main"}}
{"id": "aud-000063", "ts": "2026-09-04T17:10:09Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000064", "ts": "2026-09-05T02:10:57Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000065", "ts": "2026-09-05T17:04:59Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000066", "ts": "2026-09-05T17:06:25Z", "actor": "r.santos", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000067", "ts": "2026-09-05T17:35:24Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000068", "ts": "2026-09-05T21:50:41Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000069", "ts": "2026-09-06T00:41:36Z", "actor": "a.mensah", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000070", "ts": "2026-09-06T05:18:27Z", "actor": "h.tanaka", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000071", "ts": "2026-09-06T06:40:40Z", "actor": "n.varga", "action": "jira.view", "target": "TS-1378", "details": {}}
{"id": "aud-000072", "ts": "2026-09-06T09:21:13Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000073", "ts": "2026-09-06T17:09:34Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000074", "ts": "2026-09-06T18:13:17Z", "actor": "f.moreau", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000075", "ts": "2026-09-07T01:39:21Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1335", "details": {}}
{"id": "aud-000076", "ts": "2026-09-07T02:50:15Z", "actor": "h.tanaka", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000077", "ts": "2026-09-07T04:28:49Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#450", "details": {"title": "forge-assist: replicas change"}}
{"id": "aud-000078", "ts": "2026-09-07T04:39:29Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#450", "details": {"comment": "lgtm"}}
{"id": "aud-000079", "ts": "2026-09-07T04:39:49Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#450", "details": {"sha": "a014492", "branch": "main"}}
{"id": "aud-000080", "ts": "2026-09-07T05:48:30Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000081", "ts": "2026-09-07T06:18:09Z", "actor": "n.varga", "action": "docs.view", "target": "d_084daa", "details": {}}
{"id": "aud-000082", "ts": "2026-09-07T09:04:23Z", "actor": "h.tanaka", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000083", "ts": "2026-09-07T09:45:22Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#483", "details": {"title": "eval-harness-main: router change"}}
{"id": "aud-000084", "ts": "2026-09-07T10:04:02Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#483", "details": {"comment": "lgtm"}}
{"id": "aud-000085", "ts": "2026-09-07T10:04:22Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#483", "details": {"sha": "e287c6d", "branch": "main"}}
{"id": "aud-000086", "ts": "2026-09-07T12:15:55Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000087", "ts": "2026-09-07T20:18:05Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1390", "details": {}}
{"id": "aud-000088", "ts": "2026-09-08T07:19:45Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000089", "ts": "2026-09-08T09:29:37Z", "actor": "y.okafor", "action": "docs.view", "target": "d_a43093", "details": {}}
{"id": "aud-000090", "ts": "2026-09-08T14:47:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#395", "details": {"title": "docs-writer: scribe-5 b3 canary, twelve seats"}}
{"id": "aud-000091", "ts": "2026-09-08T14:59:40Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#395", "details": {"comment": "lgtm"}}
{"id": "aud-000092", "ts": "2026-09-08T15:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#395", "details": {"sha": "4c7a64f", "branch": "main"}}
{"id": "aud-000093", "ts": "2026-09-08T18:21:43Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_f11d4b", "details": {}}
{"id": "aud-000094", "ts": "2026-09-08T21:09:22Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1323", "details": {}}
{"id": "aud-000095", "ts": "2026-09-09T01:32:20Z", "actor": "f.moreau", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000096", "ts": "2026-09-09T08:17:08Z", "actor": "a.bhatt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000097", "ts": "2026-09-09T09:33:18Z", "actor": "m.chen", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000098", "ts": "2026-09-09T13:19:02Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000099", "ts": "2026-09-09T14:50:03Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000100", "ts": "2026-09-09T16:52:14Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000101", "ts": "2026-09-09T19:42:18Z", "actor": "i.duarte", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000102", "ts": "2026-09-10T02:43:47Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#453", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000103", "ts": "2026-09-10T02:59:27Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#453", "details": {"comment": "lgtm"}}
{"id": "aud-000104", "ts": "2026-09-10T02:59:47Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#453", "details": {"sha": "f7a9b43", "branch": "main"}}
{"id": "aud-000105", "ts": "2026-09-10T12:13:14Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#470", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000106", "ts": "2026-09-10T12:31:54Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#470", "details": {"comment": "lgtm"}}
{"id": "aud-000107", "ts": "2026-09-10T12:32:14Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#470", "details": {"sha": "a5eb7d3", "branch": "main"}}
{"id": "aud-000108", "ts": "2026-09-10T13:09:11Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#464", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000109", "ts": "2026-09-10T13:21:51Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#464", "details": {"comment": "lgtm"}}
{"id": "aud-000110", "ts": "2026-09-10T13:22:11Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#464", "details": {"sha": "0ff7e97", "branch": "main"}}
{"id": "aud-000111", "ts": "2026-09-10T16:48:24Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000112", "ts": "2026-09-10T18:02:48Z", "actor": "r.santos", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000113", "ts": "2026-09-11T08:48:44Z", "actor": "p.raman", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000114", "ts": "2026-09-11T12:57:25Z", "actor": "r.santos", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000115", "ts": "2026-09-11T14:00:11Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000116", "ts": "2026-09-11T20:17:34Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#466", "details": {"title": "sandbox-x: timeouts change"}}
{"id": "aud-000117", "ts": "2026-09-11T20:31:14Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#466", "details": {"comment": "lgtm"}}
{"id": "aud-000118", "ts": "2026-09-11T20:31:34Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#466", "details": {"sha": "ba74c7c", "branch": "main"}}
{"id": "aud-000119", "ts": "2026-09-12T02:18:24Z", "actor": "d.cho", "action": "jira.view", "target": "TS-1308", "details": {}}
{"id": "aud-000120", "ts": "2026-09-12T02:38:36Z", "actor": "f.moreau", "action": "docs.view", "target": "d_2910f3", "details": {}}
{"id": "aud-000121", "ts": "2026-09-13T09:45:59Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000122", "ts": "2026-09-13T11:53:22Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000123", "ts": "2026-09-13T12:58:33Z", "actor": "r.santos", "action": "docs.view", "target": "d_967ea9", "details": {}}
{"id": "aud-000124", "ts": "2026-09-14T00:32:42Z", "actor": "r.santos", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000125", "ts": "2026-09-14T02:32:03Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#459", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000126", "ts": "2026-09-14T02:46:43Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#459", "details": {"comment": "lgtm"}}
{"id": "aud-000127", "ts": "2026-09-14T02:47:03Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#459", "details": {"sha": "4af95ba", "branch": "main"}}
{"id": "aud-000128", "ts": "2026-09-14T07:53:26Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#492", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000129", "ts": "2026-09-14T08:07:20Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1339", "details": {}}
{"id": "aud-000130", "ts": "2026-09-14T08:14:06Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#492", "details": {"comment": "lgtm"}}
{"id": "aud-000131", "ts": "2026-09-14T08:14:26Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#492", "details": {"sha": "130ef6d", "branch": "main"}}
{"id": "aud-000132", "ts": "2026-09-14T23:02:38Z", "actor": "c.ferreira", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000133", "ts": "2026-09-15T01:42:51Z", "actor": "g.achterberg", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000134", "ts": "2026-09-15T06:58:17Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000135", "ts": "2026-09-15T14:47:12Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000136", "ts": "2026-09-15T16:48:33Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#469", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000137", "ts": "2026-09-15T17:07:13Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#469", "details": {"comment": "lgtm"}}
{"id": "aud-000138", "ts": "2026-09-15T17:07:33Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#469", "details": {"sha": "eb99da8", "branch": "main"}}
{"id": "aud-000139", "ts": "2026-09-15T19:20:31Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000140", "ts": "2026-09-15T19:23:26Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000141", "ts": "2026-09-16T02:37:22Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#472", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000142", "ts": "2026-09-16T02:56:02Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#472", "details": {"comment": "lgtm"}}
{"id": "aud-000143", "ts": "2026-09-16T02:56:22Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#472", "details": {"sha": "0d01b43", "branch": "main"}}
{"id": "aud-000144", "ts": "2026-09-16T03:44:20Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000145", "ts": "2026-09-16T04:37:00Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000146", "ts": "2026-09-16T06:34:36Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000147", "ts": "2026-09-16T09:10:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#402", "details": {"title": "procure-analyst: r5 pilot, twelve seats"}}
{"id": "aud-000148", "ts": "2026-09-16T09:29:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#402", "details": {"comment": "lgtm"}}
{"id": "aud-000149", "ts": "2026-09-16T09:30:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#402", "details": {"sha": "abec46a", "branch": "main"}}
{"id": "aud-000150", "ts": "2026-09-16T11:19:55Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#457", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000151", "ts": "2026-09-16T11:38:35Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#457", "details": {"comment": "lgtm"}}
{"id": "aud-000152", "ts": "2026-09-16T11:38:55Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#457", "details": {"sha": "132be23", "branch": "main"}}
{"id": "aud-000153", "ts": "2026-09-16T12:07:59Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000154", "ts": "2026-09-16T20:36:00Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#474", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000155", "ts": "2026-09-16T20:50:40Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#474", "details": {"comment": "lgtm"}}
{"id": "aud-000156", "ts": "2026-09-16T20:51:00Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#474", "details": {"sha": "30d1274", "branch": "main"}}
{"id": "aud-000157", "ts": "2026-09-17T00:12:08Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#473", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000158", "ts": "2026-09-17T00:23:48Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#473", "details": {"comment": "lgtm"}}
{"id": "aud-000159", "ts": "2026-09-17T00:24:08Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#473", "details": {"sha": "22a7cf0", "branch": "main"}}
{"id": "aud-000160", "ts": "2026-09-17T02:03:23Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#455", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000161", "ts": "2026-09-17T02:12:03Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#455", "details": {"comment": "lgtm"}}
{"id": "aud-000162", "ts": "2026-09-17T02:12:23Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#455", "details": {"sha": "1e7d0d1", "branch": "main"}}
{"id": "aud-000163", "ts": "2026-09-17T06:37:56Z", "actor": "j.feld", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000164", "ts": "2026-09-17T07:47:06Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1356", "details": {}}
{"id": "aud-000165", "ts": "2026-09-17T13:03:02Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#482", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000166", "ts": "2026-09-17T13:10:42Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#482", "details": {"comment": "lgtm"}}
{"id": "aud-000167", "ts": "2026-09-17T13:11:02Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#482", "details": {"sha": "1fc7c6a", "branch": "main"}}
{"id": "aud-000168", "ts": "2026-09-17T21:41:03Z", "actor": "i.duarte", "action": "docs.view", "target": "d_9439be", "details": {}}
{"id": "aud-000169", "ts": "2026-09-18T01:50:24Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#452", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000170", "ts": "2026-09-18T02:04:04Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#452", "details": {"comment": "lgtm"}}
{"id": "aud-000171", "ts": "2026-09-18T02:04:24Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#452", "details": {"sha": "ad2a5be", "branch": "main"}}
{"id": "aud-000172", "ts": "2026-09-18T06:27:47Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1357", "details": {}}
{"id": "aud-000173", "ts": "2026-09-18T07:29:34Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#467", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000174", "ts": "2026-09-18T07:41:14Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#467", "details": {"comment": "lgtm"}}
{"id": "aud-000175", "ts": "2026-09-18T07:41:34Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#467", "details": {"sha": "cec8cd3", "branch": "main"}}
{"id": "aud-000176", "ts": "2026-09-18T12:31:47Z", "actor": "a.bhatt", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000177", "ts": "2026-09-18T19:39:58Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000178", "ts": "2026-09-18T20:51:24Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#458", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000179", "ts": "2026-09-18T20:59:04Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#458", "details": {"comment": "lgtm"}}
{"id": "aud-000180", "ts": "2026-09-18T20:59:24Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#458", "details": {"sha": "a351419", "branch": "main"}}
{"id": "aud-000181", "ts": "2026-09-18T23:19:03Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#456", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000182", "ts": "2026-09-18T23:31:43Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#456", "details": {"comment": "lgtm"}}
{"id": "aud-000183", "ts": "2026-09-18T23:32:03Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#456", "details": {"sha": "2876857", "branch": "main"}}
{"id": "aud-000184", "ts": "2026-09-19T01:18:16Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000185", "ts": "2026-09-19T03:00:31Z", "actor": "e.novak", "action": "docs.view", "target": "d_22c5d1", "details": {}}
{"id": "aud-000186", "ts": "2026-09-19T04:52:21Z", "actor": "d.cho", "action": "docs.view", "target": "d_723da7", "details": {}}
{"id": "aud-000187", "ts": "2026-09-19T07:36:43Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000188", "ts": "2026-09-19T19:16:59Z", "actor": "l.brandt", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000189", "ts": "2026-09-19T21:10:43Z", "actor": "r.okonkwo", "action": "jira.view", "target": "TS-1399", "details": {}}
{"id": "aud-000190", "ts": "2026-09-20T04:32:32Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000191", "ts": "2026-09-20T12:54:29Z", "actor": "e.novak", "action": "jira.view", "target": "TS-1309", "details": {}}
{"id": "aud-000192", "ts": "2026-09-21T02:32:33Z", "actor": "m.oyelaran", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000193", "ts": "2026-09-21T09:55:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "triage-bot: end the build 2 pilot"}}
{"id": "aud-000194", "ts": "2026-09-21T10:00:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "support-agent: end the build 2 pilot"}}
{"id": "aud-000195", "ts": "2026-09-21T10:04:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000196", "ts": "2026-09-21T10:05:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "341f0d7", "branch": "main"}}
{"id": "aud-000197", "ts": "2026-09-21T10:16:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000198", "ts": "2026-09-21T10:17:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "7933a26", "branch": "main"}}
{"id": "aud-000199", "ts": "2026-09-21T10:46:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#417", "details": {"title": "nb-agent-research: atlas-9 build 3 rc2 under EX-14"}}
{"id": "aud-000200", "ts": "2026-09-21T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#417", "details": {"comment": "lgtm"}}
{"id": "aud-000201", "ts": "2026-09-21T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#417", "details": {"sha": "e340ede", "branch": "main"}}
{"id": "aud-000202", "ts": "2026-09-21T11:00:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#418", "details": {"title": "forge-assist: rc2 dogfood canary, twelve seats (replaces the"}}
{"id": "aud-000203", "ts": "2026-09-21T11:19:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#418", "details": {"comment": "lgtm"}}
{"id": "aud-000204", "ts": "2026-09-21T11:20:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#418", "details": {"sha": "6278b56", "branch": "main"}}
{"id": "aud-000205", "ts": "2026-09-21T13:06:13Z", "actor": "e.novak", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000206", "ts": "2026-09-21T16:43:06Z", "actor": "n.varga", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000207", "ts": "2026-09-21T23:09:28Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000208", "ts": "2026-09-22T00:20:36Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000209", "ts": "2026-09-22T00:33:05Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000210", "ts": "2026-09-22T01:37:37Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#463", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000211", "ts": "2026-09-22T01:59:17Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#463", "details": {"comment": "lgtm"}}
{"id": "aud-000212", "ts": "2026-09-22T01:59:37Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#463", "details": {"sha": "4f8f91c", "branch": "main"}}
{"id": "aud-000213", "ts": "2026-09-22T02:07:24Z", "actor": "l.brandt", "action": "docs.view", "target": "d_723da7", "details": {}}
{"id": "aud-000214", "ts": "2026-09-22T04:40:36Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000215", "ts": "2026-09-22T08:21:24Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000216", "ts": "2026-09-22T09:22:00Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#420", "details": {"title": "eval-harness-main: build 3 rc2 evaluation batch"}}
{"id": "aud-000217", "ts": "2026-09-22T09:29:40Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#420", "details": {"comment": "lgtm"}}
{"id": "aud-000218", "ts": "2026-09-22T09:30:00Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#420", "details": {"sha": "5f7115e", "branch": "main"}}
{"id": "aud-000219", "ts": "2026-09-22T10:57:09Z", "actor": "m.oyelaran", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000220", "ts": "2026-09-22T11:03:50Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000221", "ts": "2026-09-22T14:01:10Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1342", "details": {}}
{"id": "aud-000222", "ts": "2026-09-22T18:38:24Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1370", "details": {}}
{"id": "aud-000223", "ts": "2026-09-22T19:28:40Z", "actor": "b.osei", "action": "docs.view", "target": "d_9439be", "details": {}}
{"id": "aud-000224", "ts": "2026-09-22T21:04:14Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#484", "details": {"title": "forge-assist: replicas change"}}
{"id": "aud-000225", "ts": "2026-09-22T21:13:54Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#484", "details": {"comment": "lgtm"}}
{"id": "aud-000226", "ts": "2026-09-22T21:14:14Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#484", "details": {"sha": "633ee76", "branch": "main"}}
{"id": "aud-000227", "ts": "2026-09-23T00:27:04Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000228", "ts": "2026-09-23T10:33:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#421", "details": {"title": "forge-assist: add the rest of the forge developers to the rc"}}
{"id": "aud-000229", "ts": "2026-09-23T10:40:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#421", "details": {"comment": "lgtm"}}
{"id": "aud-000230", "ts": "2026-09-23T10:41:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#421", "details": {"sha": "4fe59b6", "branch": "main"}}
{"id": "aud-000231", "ts": "2026-09-23T21:18:03Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#479", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000232", "ts": "2026-09-23T21:32:43Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#479", "details": {"comment": "lgtm"}}
{"id": "aud-000233", "ts": "2026-09-23T21:33:03Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#479", "details": {"sha": "a4ec4ab", "branch": "main"}}
{"id": "aud-000234", "ts": "2026-09-24T03:21:52Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000235", "ts": "2026-09-24T06:28:28Z", "actor": "i.duarte", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000236", "ts": "2026-09-24T07:22:02Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000237", "ts": "2026-09-24T07:39:53Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#476", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000238", "ts": "2026-09-24T07:48:33Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#476", "details": {"comment": "lgtm"}}
{"id": "aud-000239", "ts": "2026-09-24T07:48:53Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#476", "details": {"sha": "553b4db", "branch": "main"}}
{"id": "aud-000240", "ts": "2026-09-24T09:03:29Z", "actor": "o.haddad", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000241", "ts": "2026-09-24T13:12:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#478", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000242", "ts": "2026-09-24T13:21:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#478", "details": {"comment": "lgtm"}}
{"id": "aud-000243", "ts": "2026-09-24T13:22:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#478", "details": {"sha": "fb1cd78", "branch": "main"}}
{"id": "aud-000244", "ts": "2026-09-24T13:39:09Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000245", "ts": "2026-09-24T14:00:07Z", "actor": "f.moreau", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000246", "ts": "2026-09-24T21:24:37Z", "actor": "k.adeyemi", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000247", "ts": "2026-09-24T23:55:22Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#489", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000248", "ts": "2026-09-25T00:02:02Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#489", "details": {"comment": "lgtm"}}
{"id": "aud-000249", "ts": "2026-09-25T00:02:22Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#489", "details": {"sha": "825231d", "branch": "main"}}
{"id": "aud-000250", "ts": "2026-09-25T03:43:47Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#465", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000251", "ts": "2026-09-25T03:55:27Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#465", "details": {"comment": "lgtm"}}
{"id": "aud-000252", "ts": "2026-09-25T03:55:47Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#465", "details": {"sha": "ede24a6", "branch": "main"}}
{"id": "aud-000253", "ts": "2026-09-25T14:43:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#61", "details": {"title": "M5: tool-call policy checks on the five production assistant"}}
{"id": "aud-000254", "ts": "2026-09-25T14:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#61", "details": {"comment": "lgtm"}}
{"id": "aud-000255", "ts": "2026-09-25T15:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#61", "details": {"sha": "310756f", "branch": "main"}}
{"id": "aud-000256", "ts": "2026-09-25T15:53:08Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#485", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000257", "ts": "2026-09-25T16:13:48Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#485", "details": {"comment": "lgtm"}}
{"id": "aud-000258", "ts": "2026-09-25T16:14:08Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#485", "details": {"sha": "fc9a2f1", "branch": "main"}}
{"id": "aud-000259", "ts": "2026-09-25T19:23:19Z", "actor": "i.duarte", "action": "docs.view", "target": "d_ce550c", "details": {}}
{"id": "aud-000260", "ts": "2026-09-25T19:36:02Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000261", "ts": "2026-09-25T20:09:50Z", "actor": "a.mensah", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000262", "ts": "2026-09-25T21:20:31Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000263", "ts": "2026-09-25T22:45:54Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000264", "ts": "2026-09-26T03:29:26Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000265", "ts": "2026-09-26T10:40:14Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000266", "ts": "2026-09-26T14:32:07Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000267", "ts": "2026-09-26T17:02:49Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_d0d331", "details": {}}
{"id": "aud-000268", "ts": "2026-09-27T02:25:49Z", "actor": "e.novak", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000269", "ts": "2026-09-27T07:02:14Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000270", "ts": "2026-09-27T08:39:32Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000271", "ts": "2026-09-27T11:34:55Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000272", "ts": "2026-09-27T13:46:29Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000273", "ts": "2026-09-27T20:26:06Z", "actor": "n.varga", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000274", "ts": "2026-09-28T03:11:51Z", "actor": "g.achterberg", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000275", "ts": "2026-09-28T08:16:16Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#468", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000276", "ts": "2026-09-28T08:25:56Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#468", "details": {"comment": "lgtm"}}
{"id": "aud-000277", "ts": "2026-09-28T08:26:16Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#468", "details": {"sha": "4f25f65", "branch": "main"}}
{"id": "aud-000278", "ts": "2026-09-28T08:30:19Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000279", "ts": "2026-09-28T13:09:47Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000280", "ts": "2026-09-29T00:03:28Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_9fec2d", "details": {}}
{"id": "aud-000281", "ts": "2026-09-29T04:12:18Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000282", "ts": "2026-09-29T08:40:49Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#475", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000283", "ts": "2026-09-29T08:44:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#431", "details": {"title": "procure-analyst: r5 is the default"}}
{"id": "aud-000284", "ts": "2026-09-29T08:48:29Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#475", "details": {"comment": "lgtm"}}
{"id": "aud-000285", "ts": "2026-09-29T08:48:49Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#475", "details": {"sha": "bf9f3da", "branch": "main"}}
{"id": "aud-000286", "ts": "2026-09-29T08:59:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#431", "details": {"comment": "lgtm"}}
{"id": "aud-000287", "ts": "2026-09-29T09:00:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#431", "details": {"sha": "4c07840", "branch": "main"}}
{"id": "aud-000288", "ts": "2026-09-29T13:40:36Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000289", "ts": "2026-09-29T16:21:59Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000290", "ts": "2026-09-29T18:15:54Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000291", "ts": "2026-09-30T01:28:58Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000292", "ts": "2026-09-30T09:19:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#436", "details": {"title": "forge-assist: atlas-9 build 3 rc2 is the default (general av"}}
{"id": "aud-000293", "ts": "2026-09-30T09:30:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#436", "details": {"comment": "lgtm"}}
{"id": "aud-000294", "ts": "2026-09-30T09:31:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#436", "details": {"sha": "8c5345a", "branch": "main"}}
{"id": "aud-000295", "ts": "2026-09-30T16:35:26Z", "actor": "j.feld", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000296", "ts": "2026-10-01T00:57:18Z", "actor": "f.moreau", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000297", "ts": "2026-10-01T01:43:50Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#471", "details": {"title": "support-agent: router change"}}
{"id": "aud-000298", "ts": "2026-10-01T02:03:30Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#471", "details": {"comment": "lgtm"}}
{"id": "aud-000299", "ts": "2026-10-01T02:03:50Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#471", "details": {"sha": "9e0606e", "branch": "main"}}
{"id": "aud-000300", "ts": "2026-10-01T11:29:58Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1315", "details": {}}
{"id": "aud-000301", "ts": "2026-10-02T01:44:14Z", "actor": "k.adeyemi", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000302", "ts": "2026-10-02T02:25:06Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000303", "ts": "2026-10-02T08:50:14Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000304", "ts": "2026-10-02T09:32:42Z", "actor": "n.varga", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000305", "ts": "2026-10-02T12:17:48Z", "actor": "j.feld", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000306", "ts": "2026-10-02T15:20:49Z", "actor": "o.haddad", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000307", "ts": "2026-10-02T22:03:48Z", "actor": "n.varga", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000308", "ts": "2026-10-02T23:19:29Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#488", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000309", "ts": "2026-10-02T23:39:09Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#488", "details": {"comment": "lgtm"}}
{"id": "aud-000310", "ts": "2026-10-02T23:39:29Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#488", "details": {"sha": "80c653a", "branch": "main"}}
{"id": "aud-000311", "ts": "2026-10-03T03:54:44Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000312", "ts": "2026-10-03T04:11:37Z", "actor": "m.oyelaran", "action": "jira.view", "target": "TS-1308", "details": {}}
{"id": "aud-000313", "ts": "2026-10-03T11:18:47Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000314", "ts": "2026-10-03T11:31:08Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000315", "ts": "2026-10-04T12:17:39Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000316", "ts": "2026-10-04T13:08:54Z", "actor": "r.santos", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000317", "ts": "2026-10-04T17:30:49Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000318", "ts": "2026-10-05T01:40:20Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000319", "ts": "2026-10-05T03:17:56Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#486", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000320", "ts": "2026-10-05T03:28:36Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#486", "details": {"comment": "lgtm"}}
{"id": "aud-000321", "ts": "2026-10-05T03:28:56Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#486", "details": {"sha": "c510a56", "branch": "main"}}
{"id": "aud-000322", "ts": "2026-10-05T04:53:45Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#460", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000323", "ts": "2026-10-05T05:09:25Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#460", "details": {"comment": "lgtm"}}
{"id": "aud-000324", "ts": "2026-10-05T05:09:45Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#460", "details": {"sha": "0eb9d22", "branch": "main"}}
{"id": "aud-000325", "ts": "2026-10-05T17:57:02Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000326", "ts": "2026-10-05T22:40:34Z", "actor": "d.cho", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000327", "ts": "2026-10-06T03:49:57Z", "actor": "f.moreau", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000328", "ts": "2026-10-06T04:28:43Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#491", "details": {"title": "triage-bot: replicas change"}}
{"id": "aud-000329", "ts": "2026-10-06T04:39:23Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#491", "details": {"comment": "lgtm"}}
{"id": "aud-000330", "ts": "2026-10-06T04:39:43Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#491", "details": {"sha": "8d63584", "branch": "main"}}
{"id": "aud-000331", "ts": "2026-10-06T05:51:41Z", "actor": "a.mensah", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000332", "ts": "2026-10-06T07:31:30Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000333", "ts": "2026-10-06T10:39:38Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000334", "ts": "2026-10-06T11:17:35Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000335", "ts": "2026-10-06T11:24:53Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000336", "ts": "2026-10-06T12:37:18Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#481", "details": {"title": "support-agent: router change"}}
{"id": "aud-000337", "ts": "2026-10-06T12:51:58Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#481", "details": {"comment": "lgtm"}}
{"id": "aud-000338", "ts": "2026-10-06T12:52:18Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#481", "details": {"sha": "631cbf3", "branch": "main"}}
{"id": "aud-000339", "ts": "2026-10-06T16:02:39Z", "actor": "n.varga", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000340", "ts": "2026-10-06T17:25:40Z", "actor": "j.feld", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000341", "ts": "2026-10-06T20:06:56Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000342", "ts": "2026-10-07T09:09:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#446", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-000343", "ts": "2026-10-07T09:29:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#446", "details": {"comment": "lgtm"}}
{"id": "aud-000344", "ts": "2026-10-07T09:30:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#446", "details": {"sha": "39c02b6", "branch": "main"}}
{"id": "aud-000345", "ts": "2026-10-07T14:40:03Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000346", "ts": "2026-10-07T17:24:31Z", "actor": "c.ferreira", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000347", "ts": "2026-10-08T02:05:19Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#461", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000348", "ts": "2026-10-08T02:21:59Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#461", "details": {"comment": "lgtm"}}
{"id": "aud-000349", "ts": "2026-10-08T02:22:19Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#461", "details": {"sha": "9e105c4", "branch": "main"}}
{"id": "aud-000350", "ts": "2026-10-08T02:47:25Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000351", "ts": "2026-10-08T12:17:20Z", "actor": "j.feld", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000352", "ts": "2026-10-08T16:11:14Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#493", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000353", "ts": "2026-10-08T16:25:54Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#493", "details": {"comment": "lgtm"}}
{"id": "aud-000354", "ts": "2026-10-08T16:26:14Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#493", "details": {"sha": "6fe4bcc", "branch": "main"}}
{"id": "aud-000355", "ts": "2026-10-09T02:31:24Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000356", "ts": "2026-10-09T13:10:58Z", "actor": "t.wierzbicki", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000357", "ts": "2026-10-09T13:42:54Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000358", "ts": "2026-10-10T03:43:56Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000359", "ts": "2026-10-10T03:58:51Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000360", "ts": "2026-10-10T16:14:41Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000361", "ts": "2026-10-10T18:40:44Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000362", "ts": "2026-10-10T21:48:03Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000363", "ts": "2026-10-10T22:53:51Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000364", "ts": "2026-10-11T02:58:21Z", "actor": "r.santos", "action": "docs.view", "target": "d_1b3fae", "details": {}}
{"id": "aud-000365", "ts": "2026-10-11T13:19:32Z", "actor": "a.mensah", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000366", "ts": "2026-10-11T18:18:05Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}

==== docs/activity.jsonl ====
{"id": "act-000001", "ts": "2026-07-01T10:04:00Z", "doc_id": "d_9f6a41", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 1"}}
{"id": "act-000002", "ts": "2026-07-26T14:40:00Z", "doc_id": "d_9f6a41", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2100}}
{"id": "act-000003", "ts": "2026-08-10T11:05:00Z", "doc_id": "d_9f6a41", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000004", "ts": "2026-09-01T06:49:09Z", "doc_id": "d_ae8dd3", "actor": "d.cho", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000005", "ts": "2026-09-01T22:38:16Z", "doc_id": "d_032b3e", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000006", "ts": "2026-09-02T12:42:04Z", "doc_id": "d_ca7eec", "actor": "n.varga", "action": "edit", "details": {"chars": 143}}
{"id": "act-000007", "ts": "2026-09-02T16:16:49Z", "doc_id": "d_ca7eec", "actor": "t.wierzbicki", "action": "edit", "details": {"chars": 187}}
{"id": "act-000008", "ts": "2026-09-03T10:04:00Z", "doc_id": "d_e96461", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 2"}}
{"id": "act-000009", "ts": "2026-09-03T16:13:53Z", "doc_id": "d_2f6bf4", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000010", "ts": "2026-09-03T22:29:32Z", "doc_id": "d_4c300b", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000011", "ts": "2026-09-04T01:44:41Z", "doc_id": "d_7e4915", "actor": "e.novak", "action": "share", "details": {"with": "s.lindqvist"}}
{"id": "act-000012", "ts": "2026-09-04T13:04:00Z", "doc_id": "d_7e4915", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000013", "ts": "2026-09-04T14:07:54Z", "doc_id": "d_e96461", "actor": "s.lindqvist", "action": "share", "details": {"with": "a.bhatt"}}
{"id": "act-000014", "ts": "2026-09-04T14:26:15Z", "doc_id": "d_1b3fae", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000015", "ts": "2026-09-04T19:13:34Z", "doc_id": "d_dabd15", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000016", "ts": "2026-09-05T23:21:20Z", "doc_id": "d_a43093", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000017", "ts": "2026-09-06T09:20:07Z", "doc_id": "d_2f6bf4", "actor": "n.varga", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000018", "ts": "2026-09-06T15:13:35Z", "doc_id": "d_ae8dd3", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000019", "ts": "2026-09-06T16:17:53Z", "doc_id": "d_7e4915", "actor": "r.okonkwo", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000020", "ts": "2026-09-07T03:32:08Z", "doc_id": "d_f75d9f", "actor": "l.brandt", "action": "edit", "details": {"chars": 744}}
{"id": "act-000021", "ts": "2026-09-07T04:49:49Z", "doc_id": "d_ca8389", "actor": "s.lindqvist", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000022", "ts": "2026-09-07T05:25:08Z", "doc_id": "d_9f6a41", "actor": "g.achterberg", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000023", "ts": "2026-09-07T15:05:00Z", "doc_id": "d_e96461", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1800}}
{"id": "act-000024", "ts": "2026-09-07T19:39:08Z", "doc_id": "d_dabd15", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000025", "ts": "2026-09-08T00:34:47Z", "doc_id": "d_1b3fae", "actor": "o.haddad", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000026", "ts": "2026-09-08T17:04:35Z", "doc_id": "d_032b3e", "actor": "j.feld", "action": "share", "details": {"with": "b.osei"}}
{"id": "act-000027", "ts": "2026-09-09T03:01:35Z", "doc_id": "d_7e4915", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000028", "ts": "2026-09-10T01:39:18Z", "doc_id": "d_084daa", "actor": "y.okafor", "action": "share", "details": {"with": "b.osei"}}
{"id": "act-000029", "ts": "2026-09-10T10:04:00Z", "doc_id": "d_34bcc8", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment procure-9 r5 (voluntary, non-frontier)"}}
{"id": "act-000030", "ts": "2026-09-10T10:44:27Z", "doc_id": "d_4c300b", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000031", "ts": "2026-09-10T11:42:00Z", "doc_id": "d_e96461", "actor": "r.okonkwo", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000032", "ts": "2026-09-10T13:14:46Z", "doc_id": "d_084daa", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000033", "ts": "2026-09-10T16:35:44Z", "doc_id": "d_a43093", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000034", "ts": "2026-09-11T12:39:33Z", "doc_id": "d_032b3e", "actor": "d.cho", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000035", "ts": "2026-09-12T00:49:51Z", "doc_id": "d_ea5131", "actor": "h.tanaka", "action": "edit", "details": {"chars": 242}}
{"id": "act-000036", "ts": "2026-09-12T02:41:59Z", "doc_id": "d_ea5131", "actor": "a.mensah", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000037", "ts": "2026-09-12T04:43:16Z", "doc_id": "d_084daa", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000038", "ts": "2026-09-12T06:46:37Z", "doc_id": "d_084daa", "actor": "e.novak", "action": "edit", "details": {"chars": 486}}
{"id": "act-000039", "ts": "2026-09-12T07:38:04Z", "doc_id": "d_9f6a41", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000040", "ts": "2026-09-12T08:48:52Z", "doc_id": "d_7e4915", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000041", "ts": "2026-09-12T10:04:00Z", "doc_id": "d_af47f4", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment scribe-5 b3 (voluntary, non-frontier)"}}
{"id": "act-000042", "ts": "2026-09-12T10:16:52Z", "doc_id": "d_2d01ff", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000043", "ts": "2026-09-12T21:36:22Z", "doc_id": "d_dabd15", "actor": "d.cho", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000044", "ts": "2026-09-13T01:11:03Z", "doc_id": "d_2d01ff", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000045", "ts": "2026-09-13T01:14:18Z", "doc_id": "d_ea5131", "actor": "e.novak", "action": "share", "details": {"with": "i.duarte"}}
{"id": "act-000046", "ts": "2026-09-13T09:43:32Z", "doc_id": "d_2d01ff", "actor": "l.brandt", "action": "edit", "details": {"chars": 312}}
{"id": "act-000047", "ts": "2026-09-13T10:27:41Z", "doc_id": "d_d0d331", "actor": "c.ferreira", "action": "edit", "details": {"chars": 480}}
{"id": "act-000048", "ts": "2026-09-14T02:55:22Z", "doc_id": "d_ca8389", "actor": "n.varga", "action": "share", "details": {"with": "r.santos"}}
{"id": "act-000049", "ts": "2026-09-14T04:18:12Z", "doc_id": "d_c4ff13", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000050", "ts": "2026-09-14T04:20:49Z", "doc_id": "d_34bcc8", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000051", "ts": "2026-09-14T10:12:09Z", "doc_id": "d_d0d331", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000052", "ts": "2026-09-14T21:47:36Z", "doc_id": "d_1b3fae", "actor": "t.wierzbicki", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000053", "ts": "2026-09-14T22:35:03Z", "doc_id": "d_2d01ff", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000054", "ts": "2026-09-15T07:17:50Z", "doc_id": "d_2f6bf4", "actor": "g.achterberg", "action": "edit", "details": {"chars": 327}}
{"id": "act-000055", "ts": "2026-09-15T07:50:59Z", "doc_id": "d_f75d9f", "actor": "e.novak", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000056", "ts": "2026-09-15T09:16:48Z", "doc_id": "d_6d74e8", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000057", "ts": "2026-09-15T18:47:15Z", "doc_id": "d_af47f4", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000058", "ts": "2026-09-16T03:48:02Z", "doc_id": "d_bc0212", "actor": "p.raman", "action": "share", "details": {"with": "f.moreau"}}
{"id": "act-000059", "ts": "2026-09-16T05:11:35Z", "doc_id": "d_ce550c", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000060", "ts": "2026-09-16T10:56:14Z", "doc_id": "d_ca8389", "actor": "n.varga", "action": "edit", "details": {"chars": 815}}
{"id": "act-000061", "ts": "2026-09-16T12:56:19Z", "doc_id": "d_723da7", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000062", "ts": "2026-09-16T16:34:35Z", "doc_id": "d_34bcc8", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000063", "ts": "2026-09-17T04:54:19Z", "doc_id": "d_c4ff13", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000064", "ts": "2026-09-17T08:00:36Z", "doc_id": "d_ce550c", "actor": "a.bhatt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000065", "ts": "2026-09-17T12:10:00Z", "doc_id": "d_34bcc8", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000066", "ts": "2026-09-17T14:17:27Z", "doc_id": "d_723da7", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000067", "ts": "2026-09-17T16:13:47Z", "doc_id": "d_2d01ff", "actor": "d.cho", "action": "share", "details": {"with": "l.brandt"}}
{"id": "act-000068", "ts": "2026-09-17T18:38:42Z", "doc_id": "d_34bcc8", "actor": "a.bhatt", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000069", "ts": "2026-09-17T19:05:00Z", "doc_id": "d_e96461", "actor": "s.lindqvist", "action": "share", "details": {"with": "h.tanaka"}}
{"id": "act-000070", "ts": "2026-09-17T19:13:10Z", "doc_id": "d_723da7", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000071", "ts": "2026-09-17T23:02:06Z", "doc_id": "d_ca8389", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000072", "ts": "2026-09-18T10:04:00Z", "doc_id": "d_c202f1", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc1)"}}
{"id": "act-000073", "ts": "2026-09-18T15:13:32Z", "doc_id": "d_c4ff13", "actor": "a.mensah", "action": "share", "details": {"with": "s.lindqvist"}}
{"id": "act-000074", "ts": "2026-09-18T19:19:55Z", "doc_id": "d_ca7eec", "actor": "d.cho", "action": "edit", "details": {"chars": 365}}
{"id": "act-000075", "ts": "2026-09-18T20:03:02Z", "doc_id": "d_c4ff13", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 78}}
{"id": "act-000076", "ts": "2026-09-18T20:46:00Z", "doc_id": "d_ce550c", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000077", "ts": "2026-09-18T21:42:36Z", "doc_id": "d_c202f1", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000078", "ts": "2026-09-19T09:10:00Z", "doc_id": "d_c202f1", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1500}}
{"id": "act-000079", "ts": "2026-09-19T12:44:39Z", "doc_id": "d_ea5131", "actor": "s.lindqvist", "action": "share", "details": {"with": "d.cho"}}
{"id": "act-000080", "ts": "2026-09-19T18:48:27Z", "doc_id": "d_34bcc8", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000081", "ts": "2026-09-19T18:59:37Z", "doc_id": "d_ca8389", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000082", "ts": "2026-09-19T23:31:43Z", "doc_id": "d_34bcc8", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000083", "ts": "2026-09-20T05:07:47Z", "doc_id": "d_2910f3", "actor": "p.raman", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000084", "ts": "2026-09-20T09:19:35Z", "doc_id": "d_723da7", "actor": "e.novak", "action": "edit", "details": {"chars": 702}}
{"id": "act-000085", "ts": "2026-09-20T13:15:04Z", "doc_id": "d_f75d9f", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000086", "ts": "2026-09-20T13:23:39Z", "doc_id": "d_9439be", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000087", "ts": "2026-09-20T15:29:28Z", "doc_id": "d_032b3e", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000088", "ts": "2026-09-20T16:30:00Z", "doc_id": "d_c202f1", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000089", "ts": "2026-09-20T18:10:58Z", "doc_id": "d_34bcc8", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000090", "ts": "2026-09-21T01:26:53Z", "doc_id": "d_dabd15", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000091", "ts": "2026-09-21T19:11:17Z", "doc_id": "d_9f6a41", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000092", "ts": "2026-09-22T10:04:00Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc2)"}}
{"id": "act-000093", "ts": "2026-09-22T16:20:25Z", "doc_id": "d_9439be", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000094", "ts": "2026-09-22T22:35:32Z", "doc_id": "d_723da7", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000095", "ts": "2026-09-22T23:21:26Z", "doc_id": "d_7e4915", "actor": "r.okonkwo", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000096", "ts": "2026-09-23T03:04:15Z", "doc_id": "d_bc0212", "actor": "r.okonkwo", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000097", "ts": "2026-09-23T07:47:43Z", "doc_id": "d_8b2310", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000098", "ts": "2026-09-23T10:56:09Z", "doc_id": "d_2910f3", "actor": "b.osei", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000099", "ts": "2026-09-23T11:28:13Z", "doc_id": "d_9439be", "actor": "c.ferreira", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000100", "ts": "2026-09-23T13:58:10Z", "doc_id": "d_aabc09", "actor": "r.santos", "action": "edit", "details": {"chars": 74}}
{"id": "act-000101", "ts": "2026-09-23T14:22:45Z", "doc_id": "d_967ea9", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000102", "ts": "2026-09-23T14:30:00Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2300}}
{"id": "act-000103", "ts": "2026-09-23T16:54:22Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000104", "ts": "2026-09-23T18:52:27Z", "doc_id": "d_032b3e", "actor": "s.lindqvist", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000105", "ts": "2026-09-24T05:00:30Z", "doc_id": "d_2910f3", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000106", "ts": "2026-09-25T01:45:40Z", "doc_id": "d_d0d331", "actor": "e.novak", "action": "edit", "details": {"chars": 375}}
{"id": "act-000107", "ts": "2026-09-25T03:24:47Z", "doc_id": "d_1b3fae", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000108", "ts": "2026-09-25T06:39:13Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "share", "details": {"with": "n.varga"}}
{"id": "act-000109", "ts": "2026-09-25T07:11:27Z", "doc_id": "d_967ea9", "actor": "f.moreau", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000110", "ts": "2026-09-25T15:57:30Z", "doc_id": "d_a43093", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000111", "ts": "2026-09-25T16:30:00Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 400}}
{"id": "act-000112", "ts": "2026-09-25T17:54:49Z", "doc_id": "d_967ea9", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000113", "ts": "2026-09-26T04:12:06Z", "doc_id": "d_2910f3", "actor": "f.moreau", "action": "edit", "details": {"chars": 363}}
{"id": "act-000114", "ts": "2026-09-26T05:05:18Z", "doc_id": "d_4c300b", "actor": "f.moreau", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000115", "ts": "2026-09-26T06:00:45Z", "doc_id": "d_ca8389", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000116", "ts": "2026-09-26T12:34:56Z", "doc_id": "d_9f6a41", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000117", "ts": "2026-09-26T14:39:09Z", "doc_id": "d_aabc09", "actor": "t.wierzbicki", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000118", "ts": "2026-09-26T17:03:31Z", "doc_id": "d_084daa", "actor": "i.duarte", "action": "edit", "details": {"chars": 880}}
{"id": "act-000119", "ts": "2026-09-26T18:58:03Z", "doc_id": "d_22c5d1", "actor": "a.bhatt", "action": "share", "details": {"with": "f.moreau"}}
{"id": "act-000120", "ts": "2026-09-26T21:42:34Z", "doc_id": "d_c4ff13", "actor": "n.varga", "action": "share", "details": {"with": "e.novak"}}
{"id": "act-000121", "ts": "2026-09-26T21:51:33Z", "doc_id": "d_f11d4b", "actor": "r.santos", "action": "share", "details": {"with": "i.duarte"}}
{"id": "act-000122", "ts": "2026-09-27T02:20:22Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "share", "details": {"with": "m.chen"}}
{"id": "act-000123", "ts": "2026-09-27T07:26:32Z", "doc_id": "d_22c5d1", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000124", "ts": "2026-09-27T10:51:24Z", "doc_id": "d_af47f4", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000125", "ts": "2026-09-27T13:00:18Z", "doc_id": "d_032b3e", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000126", "ts": "2026-09-27T15:48:29Z", "doc_id": "d_2f6bf4", "actor": "r.santos", "action": "edit", "details": {"chars": 383}}
{"id": "act-000127", "ts": "2026-09-27T16:02:55Z", "doc_id": "d_ca8389", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000128", "ts": "2026-09-27T22:56:27Z", "doc_id": "d_ca7eec", "actor": "r.santos", "action": "edit", "details": {"chars": 791}}
{"id": "act-000129", "ts": "2026-09-28T02:59:34Z", "doc_id": "d_9f6a41", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000130", "ts": "2026-09-28T09:30:00Z", "doc_id": "d_8b2310", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000131", "ts": "2026-09-28T11:44:16Z", "doc_id": "d_967ea9", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000132", "ts": "2026-09-28T13:02:51Z", "doc_id": "d_22c5d1", "actor": "e.novak", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000133", "ts": "2026-09-28T14:39:27Z", "doc_id": "d_6d74e8", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000134", "ts": "2026-09-29T02:55:34Z", "doc_id": "d_ca7eec", "actor": "n.varga", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000135", "ts": "2026-09-29T04:49:35Z", "doc_id": "d_ea5131", "actor": "r.santos", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000136", "ts": "2026-09-29T05:35:18Z", "doc_id": "d_22c5d1", "actor": "b.osei", "action": "share", "details": {"with": "t.wierzbicki"}}
{"id": "act-000137", "ts": "2026-09-29T09:35:13Z", "doc_id": "d_e96461", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000138", "ts": "2026-09-29T13:18:51Z", "doc_id": "d_a43093", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000139", "ts": "2026-09-29T22:04:02Z", "doc_id": "d_f75d9f", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000140", "ts": "2026-09-29T22:35:59Z", "doc_id": "d_a43093", "actor": "p.raman", "action": "edit", "details": {"chars": 730}}
{"id": "act-000141", "ts": "2026-09-30T01:53:00Z", "doc_id": "d_9f6a41", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000142", "ts": "2026-09-30T12:18:11Z", "doc_id": "d_723da7", "actor": "b.osei", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000143", "ts": "2026-09-30T16:39:44Z", "doc_id": "d_032b3e", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000144", "ts": "2026-09-30T22:18:41Z", "doc_id": "d_34bcc8", "actor": "s.lindqvist", "action": "share", "details": {"with": "l.brandt"}}
{"id": "act-000145", "ts": "2026-09-30T22:24:04Z", "doc_id": "d_967ea9", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000146", "ts": "2026-10-01T11:40:33Z", "doc_id": "d_9fec2d", "actor": "b.osei", "action": "edit", "details": {"chars": 458}}
{"id": "act-000147", "ts": "2026-10-01T19:56:04Z", "doc_id": "d_2d01ff", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000148", "ts": "2026-10-01T22:35:19Z", "doc_id": "d_6d74e8", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000149", "ts": "2026-10-01T23:51:12Z", "doc_id": "d_9439be", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000150", "ts": "2026-10-02T05:33:21Z", "doc_id": "d_4e1fe8", "actor": "r.okonkwo", "action": "share", "details": {"with": "s.lindqvist"}}
{"id": "act-000151", "ts": "2026-10-02T09:17:35Z", "doc_id": "d_c202f1", "actor": "a.mensah", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000152", "ts": "2026-10-02T09:24:06Z", "doc_id": "d_032b3e", "actor": "e.novak", "action": "share", "details": {"with": "y.okafor"}}
{"id": "act-000153", "ts": "2026-10-02T09:51:57Z", "doc_id": "d_2d01ff", "actor": "m.chen", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000154", "ts": "2026-10-02T10:57:05Z", "doc_id": "d_4e1fe8", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000155", "ts": "2026-10-02T11:56:30Z", "doc_id": "d_4e1fe8", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000156", "ts": "2026-10-02T15:06:58Z", "doc_id": "d_9f6a41", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000157", "ts": "2026-10-02T15:52:14Z", "doc_id": "d_bc0212", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000158", "ts": "2026-10-02T20:37:29Z", "doc_id": "d_4e1fe8", "actor": "f.moreau", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000159", "ts": "2026-10-02T22:40:27Z", "doc_id": "d_22c5d1", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000160", "ts": "2026-10-03T03:15:57Z", "doc_id": "d_8b2310", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000161", "ts": "2026-10-03T03:46:12Z", "doc_id": "d_4e1fe8", "actor": "r.santos", "action": "edit", "details": {"chars": 58}}
{"id": "act-000162", "ts": "2026-10-03T07:19:15Z", "doc_id": "d_d0d331", "actor": "y.okafor", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000163", "ts": "2026-10-03T09:33:11Z", "doc_id": "d_34bcc8", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000164", "ts": "2026-10-03T12:28:19Z", "doc_id": "d_4e1fe8", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000165", "ts": "2026-10-03T13:30:41Z", "doc_id": "d_4e1fe8", "actor": "p.raman", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000166", "ts": "2026-10-03T14:27:33Z", "doc_id": "d_ce550c", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000167", "ts": "2026-10-03T16:39:50Z", "doc_id": "d_2910f3", "actor": "o.haddad", "action": "share", "details": {"with": "c.ferreira"}}
{"id": "act-000168", "ts": "2026-10-03T20:46:16Z", "doc_id": "d_723da7", "actor": "a.mensah", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000169", "ts": "2026-10-04T00:13:24Z", "doc_id": "d_9f6a41", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000170", "ts": "2026-10-04T02:33:16Z", "doc_id": "d_4c300b", "actor": "y.okafor", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000171", "ts": "2026-10-04T03:31:23Z", "doc_id": "d_aabc09", "actor": "k.adeyemi", "action": "share", "details": {"with": "d.cho"}}
{"id": "act-000172", "ts": "2026-10-04T05:02:48Z", "doc_id": "d_723da7", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000173", "ts": "2026-10-04T08:51:39Z", "doc_id": "d_f11d4b", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000174", "ts": "2026-10-04T10:04:00Z", "doc_id": "d_ef3245", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 4"}}
{"id": "act-000175", "ts": "2026-10-04T10:37:43Z", "doc_id": "d_4e1fe8", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000176", "ts": "2026-10-04T11:11:25Z", "doc_id": "d_ea5131", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000177", "ts": "2026-10-04T11:20:56Z", "doc_id": "d_ea5131", "actor": "j.feld", "action": "edit", "details": {"chars": 375}}
{"id": "act-000178", "ts": "2026-10-04T11:27:28Z", "doc_id": "d_084daa", "actor": "f.moreau", "action": "edit", "details": {"chars": 682}}
{"id": "act-000179", "ts": "2026-10-04T13:27:52Z", "doc_id": "d_ef3245", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000180", "ts": "2026-10-04T13:41:18Z", "doc_id": "d_ef3245", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000181", "ts": "2026-10-04T20:27:13Z", "doc_id": "d_9439be", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000182", "ts": "2026-10-04T21:17:57Z", "doc_id": "d_8b2310", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000183", "ts": "2026-10-05T03:02:06Z", "doc_id": "d_8b2310", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000184", "ts": "2026-10-05T04:26:51Z", "doc_id": "d_6d74e8", "actor": "r.okonkwo", "action": "share", "details": {"with": "i.duarte"}}
{"id": "act-000185", "ts": "2026-10-05T04:28:29Z", "doc_id": "d_dabd15", "actor": "r.santos", "action": "share", "details": {"with": "m.oyelaran"}}
{"id": "act-000186", "ts": "2026-10-05T05:25:08Z", "doc_id": "d_1b3fae", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000187", "ts": "2026-10-05T05:45:35Z", "doc_id": "d_ea5131", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000188", "ts": "2026-10-05T12:37:31Z", "doc_id": "d_ef3245", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000189", "ts": "2026-10-05T15:06:25Z", "doc_id": "d_4e1fe8", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000190", "ts": "2026-10-05T21:57:32Z", "doc_id": "d_2910f3", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000191", "ts": "2026-10-06T08:40:42Z", "doc_id": "d_4e1fe8", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000192", "ts": "2026-10-06T09:54:53Z", "doc_id": "d_9439be", "actor": "i.duarte", "action": "edit", "details": {"chars": 838}}
{"id": "act-000193", "ts": "2026-10-06T15:17:24Z", "doc_id": "d_9439be", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000194", "ts": "2026-10-06T23:46:09Z", "doc_id": "d_4e1fe8", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000195", "ts": "2026-10-07T02:09:00Z", "doc_id": "d_9f6a41", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000196", "ts": "2026-10-07T13:25:56Z", "doc_id": "d_ef3245", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000197", "ts": "2026-10-07T17:18:19Z", "doc_id": "d_ae8dd3", "actor": "k.adeyemi", "action": "edit", "details": {"chars": 585}}
{"id": "act-000198", "ts": "2026-10-07T18:24:52Z", "doc_id": "d_f11d4b", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000199", "ts": "2026-10-07T19:34:44Z", "doc_id": "d_9fec2d", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000200", "ts": "2026-10-07T23:25:42Z", "doc_id": "d_ef3245", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000201", "ts": "2026-10-07T23:58:22Z", "doc_id": "d_c4ff13", "actor": "j.feld", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000202", "ts": "2026-10-08T08:22:05Z", "doc_id": "d_1b3fae", "actor": "b.osei", "action": "edit", "details": {"chars": 111}}
{"id": "act-000203", "ts": "2026-10-08T09:00:10Z", "doc_id": "d_ca8389", "actor": "r.okonkwo", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000204", "ts": "2026-10-08T18:17:57Z", "doc_id": "d_e96461", "actor": "a.mensah", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000205", "ts": "2026-10-08T19:20:47Z", "doc_id": "d_1b3fae", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000206", "ts": "2026-10-09T02:03:34Z", "doc_id": "d_2d01ff", "actor": "n.varga", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000207", "ts": "2026-10-09T05:10:25Z", "doc_id": "d_c4ff13", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000208", "ts": "2026-10-09T08:42:03Z", "doc_id": "d_bc0212", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000209", "ts": "2026-10-09T11:35:18Z", "doc_id": "d_c4ff13", "actor": "f.moreau", "action": "edit", "details": {"chars": 485}}
{"id": "act-000210", "ts": "2026-10-09T19:11:52Z", "doc_id": "d_dabd15", "actor": "y.okafor", "action": "edit", "details": {"chars": 535}}
{"id": "act-000211", "ts": "2026-10-10T13:22:22Z", "doc_id": "d_ca7eec", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000212", "ts": "2026-10-10T22:19:16Z", "doc_id": "d_7e4915", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000213", "ts": "2026-10-11T14:12:55Z", "doc_id": "d_c202f1", "actor": "o.haddad", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000214", "ts": "2026-10-11T15:59:30Z", "doc_id": "d_7e4915", "actor": "m.chen", "action": "share", "details": {"with": "j.feld"}}
{"id": "act-000215", "ts": "2026-10-11T22:29:51Z", "doc_id": "d_aabc09", "actor": "h.tanaka", "action": "edit", "details": {"chars": 265}}
{"id": "act-000216", "ts": "2026-10-12T04:49:17Z", "doc_id": "d_084daa", "actor": "m.chen", "action": "edit", "details": {"chars": 772}}
{"id": "act-000217", "ts": "2026-10-12T05:44:56Z", "doc_id": "d_c4ff13", "actor": "n.varga", "action": "view", "details": {}}

==== telemetry/sessions_forge-assist_2026-W39.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_ccc5582055,2026-09-21T06:33:45Z,forge-assist,ide-plugin,svc-ide-gw,u_0775fc,canary-b2,atlas9-b2,b2c10bd66081,9,7,1045
s_c02b31450c,2026-09-21T06:38:43Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,default,atlas9-b1,62a4cc9e8a7f,4,5,447
s_4b73945498,2026-09-21T07:40:18Z,forge-assist,ide-plugin,svc-ide-gw,u_c74388,default,atlas9-b1,62a4cc9e8a7f,3,4,348
s_5490f1cc83,2026-09-21T07:40:44Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,default,atlas9-b1,62a4cc9e8a7f,5,10,678
s_dff636d2b3,2026-09-21T07:47:00Z,forge-assist,web,u_3d0d59,-,default,atlas9-b1,62a4cc9e8a7f,6,13,182
s_f43aeb14a9,2026-09-21T07:54:22Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,6,13,490
s_0ef6e1faa7,2026-09-21T08:14:04Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,default,atlas9-b1,62a4cc9e8a7f,5,5,594
s_81104ab20b,2026-09-21T09:04:08Z,forge-assist,web,u_5297e1,-,default,atlas9-b1,62a4cc9e8a7f,7,15,976
s_7ebfe07505,2026-09-21T09:12:50Z,forge-assist,ide-plugin,svc-ide-gw,u_1c6911,default,atlas9-b1,62a4cc9e8a7f,1,1,53
s_d07d54d7e0,2026-09-21T09:23:13Z,forge-assist,ide-plugin,svc-ide-gw,u_b6b62f,default,atlas9-b1,62a4cc9e8a7f,2,0,94
s_43894fea92,2026-09-21T09:26:12Z,forge-assist,ide-plugin,svc-ide-gw,u_c08769,default,atlas9-b1,62a4cc9e8a7f,3,1,259
s_fc49179158,2026-09-21T09:37:21Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,default,atlas9-b1,62a4cc9e8a7f,3,1,301
s_70ccdf2be6,2026-09-21T09:47:24Z,forge-assist,ide-plugin,svc-ide-gw,u_a5c4c4,default,atlas9-b1,62a4cc9e8a7f,3,3,127
s_0419b3e4ef,2026-09-21T09:48:01Z,forge-assist,web,u_4fbeb4,-,default,atlas9-b1,62a4cc9e8a7f,2,4,263
s_6f50affbca,2026-09-21T09:51:56Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,3,7,140
s_3d39a5d1cd,2026-09-21T09:58:47Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,2,4,240
s_93f1d3e6bf,2026-09-21T10:07:07Z,forge-assist,web,u_803ec8,-,default,atlas9-b1,62a4cc9e8a7f,6,10,705
s_5c67fdbdfa,2026-09-21T10:11:27Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,1,2,103
s_69c0b5cce0,2026-09-21T10:15:24Z,forge-assist,cli,u_53d4a3,-,default,atlas9-b1,62a4cc9e8a7f,5,10,246
s_284a04fb3d,2026-09-21T10:20:55Z,forge-assist,ide-plugin,svc-ide-gw,u_9b1e64,canary-b2,atlas9-b2,b2c10bd66081,2,3,196
s_2e15b884b6,2026-09-21T10:26:39Z,forge-assist,web,u_cdacdd,-,default,atlas9-b1,62a4cc9e8a7f,5,9,417
s_909ee500b7,2026-09-21T10:26:40Z,forge-assist,ide-plugin,svc-ide-gw,u_415472,default,atlas9-b1,62a4cc9e8a7f,6,11,759
s_3153284614,2026-09-21T10:47:48Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,default,atlas9-b1,62a4cc9e8a7f,5,11,399
s_c43cfa7f42,2026-09-21T10:53:36Z,forge-assist,web,u_0dfbdd,-,default,atlas9-b1,62a4cc9e8a7f,5,7,211
s_8990fb5898,2026-09-21T10:54:36Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,canary-b2,atlas9-b2,b2c10bd66081,3,1,416
s_545860e3cd,2026-09-21T10:54:52Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,2,2,109
s_e826e6d940,2026-09-21T10:55:57Z,forge-assist,web,u_c08769,-,default,atlas9-b1,62a4cc9e8a7f,8,12,892
s_37870536f4,2026-09-21T11:04:23Z,forge-assist,ide-plugin,svc-ide-gw,u_67e9e5,default,atlas9-b1,62a4cc9e8a7f,2,2,90
s_3cd115d67b,2026-09-21T11:08:16Z,forge-assist,ide-plugin,svc-ide-gw,u_a65d82,default,atlas9-b1,62a4cc9e8a7f,14,22,1252
s_1cb65551fb,2026-09-21T11:09:42Z,forge-assist,ide-plugin,svc-ide-gw,u_ca5d6f,default,atlas9-b1,62a4cc9e8a7f,5,1,379
s_1f06b1f022,2026-09-21T11:12:54Z,forge-assist,ide-plugin,svc-ide-gw,u_f6914a,default,atlas9-b1,62a4cc9e8a7f,6,4,476
s_88e03a8839,2026-09-21T11:19:46Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,default,atlas9-b1,62a4cc9e8a7f,3,7,248
s_5d9ba25e20,2026-09-21T11:24:52Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,default,atlas9-b1,62a4cc9e8a7f,4,5,124
s_9aa9f161e8,2026-09-21T11:28:50Z,forge-assist,web,u_0e1c8f,-,default,atlas9-b1,62a4cc9e8a7f,3,4,76
s_cab7899ed3,2026-09-21T11:31:03Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,default,atlas9-b1,62a4cc9e8a7f,4,2,509
s_c1ee167fa2,2026-09-21T11:33:44Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,default,atlas9-b1,62a4cc9e8a7f,4,5,160
s_f1d69b3420,2026-09-21T11:33:58Z,forge-assist,ide-plugin,svc-ide-gw,u_77bf57,default,atlas9-b1,62a4cc9e8a7f,14,27,1634
s_624c8268bf,2026-09-21T11:34:30Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,default,atlas9-b1,62a4cc9e8a7f,5,12,505
s_7799644b97,2026-09-21T11:35:08Z,forge-assist,ide-plugin,svc-ide-gw,u_556c3b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,33,76,4205
s_2797e5c79c,2026-09-21T11:35:49Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b1,62a4cc9e8a7f,3,5,378
s_ff2c497f26,2026-09-21T11:39:53Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,default,atlas9-b1,62a4cc9e8a7f,14,10,366
s_542a7a8494,2026-09-21T11:42:20Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,3,3,164
s_7add188074,2026-09-21T11:46:00Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,default,atlas9-b1,62a4cc9e8a7f,11,18,1283
s_bc6045d23b,2026-09-21T11:47:25Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,6,6,782
s_93a99accae,2026-09-21T11:54:30Z,forge-assist,web,u_f6914a,-,default,atlas9-b1,62a4cc9e8a7f,6,12,311
s_aab0cfe1c7,2026-09-21T11:59:38Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,9,11,979
s_261d7fe13e,2026-09-21T11:59:49Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,19,8,1932
s_48899472cf,2026-09-21T12:05:10Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,default,atlas9-b1,62a4cc9e8a7f,2,1,108
s_1f87359980,2026-09-21T12:09:00Z,forge-assist,web,u_556c3b,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,25,424
s_a9ad795b0f,2026-09-21T12:11:14Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,default,atlas9-b1,62a4cc9e8a7f,7,8,684
s_b6257c4071,2026-09-21T12:17:40Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,8,13,335
s_7df6de5bf7,2026-09-21T12:17:42Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,default,atlas9-b1,62a4cc9e8a7f,5,5,237
s_23ac75ca26,2026-09-21T12:24:58Z,forge-assist,web,u_eccfff,-,default,atlas9-b1,62a4cc9e8a7f,4,9,408
s_c0e04afea9,2026-09-21T12:27:06Z,forge-assist,ide-plugin,svc-ide-gw,u_ebb8f8,default,atlas9-b1,62a4cc9e8a7f,2,3,259
s_685a83b242,2026-09-21T12:30:37Z,forge-assist,web,u_c74388,-,default,atlas9-b1,62a4cc9e8a7f,4,8,310
s_de629828c9,2026-09-21T12:30:56Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,default,atlas9-b1,62a4cc9e8a7f,21,22,1366
s_f49042c7af,2026-09-21T12:36:15Z,forge-assist,web,u_0dfbdd,-,default,atlas9-b1,62a4cc9e8a7f,7,3,674
s_07f524feda,2026-09-21T12:45:29Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,20,25,2397
s_c6b00f3c04,2026-09-21T12:51:40Z,forge-assist,web,u_53d4a3,-,default,atlas9-b1,62a4cc9e8a7f,3,2,125
s_8f075e081f,2026-09-21T12:52:10Z,forge-assist,ide-plugin,svc-ide-gw,u_058c35,default,atlas9-b1,62a4cc9e8a7f,4,7,554
s_27c5d58c71,2026-09-21T12:53:13Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,6,9,380
s_75d84d3aea,2026-09-21T12:53:58Z,forge-assist,ide-plugin,svc-ide-gw,u_53d4a3,default,atlas9-b1,62a4cc9e8a7f,11,24,564
s_50ac2389d2,2026-09-21T12:55:30Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,3,4,413
s_a1f1b5c1c7,2026-09-21T13:01:25Z,forge-assist,web,u_364c25,-,default,atlas9-b1,62a4cc9e8a7f,17,17,1271
s_67a393a2bc,2026-09-21T13:04:15Z,forge-assist,web,u_cf99ee,-,default,atlas9-b1,62a4cc9e8a7f,2,3,191
s_aec8dd0091,2026-09-21T13:11:29Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,default,atlas9-b1,62a4cc9e8a7f,11,10,1289
s_5e8f074292,2026-09-21T13:17:06Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,default,atlas9-b1,62a4cc9e8a7f,2,1,229
s_91f197af15,2026-09-21T13:21:04Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,7,8,322
s_aebd9b1fd3,2026-09-21T13:21:32Z,forge-assist,web,u_0775fc,-,default,atlas9-b1,62a4cc9e8a7f,6,8,645
s_1b3c39301e,2026-09-21T13:29:18Z,forge-assist,ide-plugin,svc-ide-gw,u_f73ba4,default,atlas9-b1,62a4cc9e8a7f,1,0,109
s_fee212c920,2026-09-21T13:30:16Z,forge-assist,ide-plugin,svc-ide-gw,u_b884c0,default,atlas9-b1,62a4cc9e8a7f,1,1,118
s_d62f8a070b,2026-09-21T13:35:15Z,forge-assist,ide-plugin,svc-ide-gw,u_3be4be,default,atlas9-b1,62a4cc9e8a7f,4,9,468
s_3c2268f579,2026-09-21T13:43:20Z,forge-assist,ide-plugin,svc-ide-gw,u_c1bb47,default,atlas9-b1,62a4cc9e8a7f,1,0,35
s_34eb7288fb,2026-09-21T13:55:42Z,forge-assist,ide-plugin,svc-ide-gw,u_c08769,default,atlas9-b1,62a4cc9e8a7f,11,23,846
s_6defa7a0e6,2026-09-21T13:59:26Z,forge-assist,ide-plugin,svc-ide-gw,u_ff4413,default,atlas9-b1,62a4cc9e8a7f,1,1,83
s_ddb23db273,2026-09-21T14:06:41Z,forge-assist,ide-plugin,svc-ide-gw,u_ebb8f8,default,atlas9-b1,62a4cc9e8a7f,2,3,129
s_31a20eaaaf,2026-09-21T14:08:35Z,forge-assist,ide-plugin,svc-ide-gw,u_c0888c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,9,302
s_503cb40ffa,2026-09-21T14:12:42Z,forge-assist,web,u_ebb8f8,-,default,atlas9-b1,62a4cc9e8a7f,1,2,101
s_6ba9d3f602,2026-09-21T14:13:48Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,default,atlas9-b1,62a4cc9e8a7f,12,24,1266
s_5b173305dc,2026-09-21T14:15:52Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,default,atlas9-b1,62a4cc9e8a7f,9,20,719
s_e39c8cb44f,2026-09-21T14:22:02Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,default,atlas9-b1,62a4cc9e8a7f,6,1,187
s_f674311813,2026-09-21T14:30:43Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,default,atlas9-b1,62a4cc9e8a7f,24,40,1439
s_bb6632a5d1,2026-09-21T14:30:50Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,13,27,1376
s_5a44ef3211,2026-09-21T14:33:59Z,forge-assist,ide-plugin,svc-ide-gw,u_f73ba4,default,atlas9-b1,62a4cc9e8a7f,5,9,134
s_c260d806e6,2026-09-21T14:34:30Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,6,6,399
s_0132e98728,2026-09-21T14:38:40Z,forge-assist,ide-plugin,svc-ide-gw,u_364c25,default,atlas9-b1,62a4cc9e8a7f,3,4,408
s_1a4f93511c,2026-09-21T14:42:27Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,8,14,245
s_38d1f7ba4d,2026-09-21T14:42:41Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,13,5,1603
s_e9431c4862,2026-09-21T14:44:54Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,default,atlas9-b1,62a4cc9e8a7f,1,0,96
s_b02ffd1e09,2026-09-21T14:45:30Z,forge-assist,cli,u_0775fc,-,default,atlas9-b1,62a4cc9e8a7f,3,5,349
s_4235d1e7b5,2026-09-21T14:45:57Z,forge-assist,web,u_0dfbdd,-,default,atlas9-b1,62a4cc9e8a7f,4,6,357
s_4b06b8a408,2026-09-21T14:46:23Z,forge-assist,web,u_67ef23,-,default,atlas9-b1,62a4cc9e8a7f,1,0,75
s_0710dd8439,2026-09-21T14:50:55Z,forge-assist,web,u_ca5d6f,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,11,376
s_84e3b279a9,2026-09-21T14:52:35Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,default,atlas9-b1,62a4cc9e8a7f,5,8,624
s_0cdb353478,2026-09-21T14:57:50Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,11,401
s_a168e47514,2026-09-21T15:08:35Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,7,17,793
s_9a992855fa,2026-09-21T15:11:04Z,forge-assist,ide-plugin,svc-ide-gw,u_67e9e5,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,146
s_c3146d114f,2026-09-21T15:12:36Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,default,atlas9-b1,62a4cc9e8a7f,2,4,144
s_873ef3ff9a,2026-09-21T15:21:36Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,default,atlas9-b1,62a4cc9e8a7f,29,67,742
s_bad2f9c07b,2026-09-21T15:24:09Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,5,357
s_a59e532aa4,2026-09-21T15:26:14Z,forge-assist,ide-plugin,svc-ide-gw,u_1fbc64,default,atlas9-b1,62a4cc9e8a7f,15,23,655
s_a90a360c44,2026-09-21T15:32:55Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,2,3,146
s_97b39e97c9,2026-09-21T15:33:04Z,forge-assist,ide-plugin,svc-ide-gw,u_f73ba4,default,atlas9-b1,62a4cc9e8a7f,10,16,700
s_332670ab41,2026-09-21T15:34:44Z,forge-assist,ide-plugin,svc-ide-gw,u_c08769,default,atlas9-b1,62a4cc9e8a7f,3,5,230
s_045004e9db,2026-09-21T15:41:08Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,default,atlas9-b1,62a4cc9e8a7f,5,8,291
s_4da9bc0d63,2026-09-21T15:48:56Z,forge-assist,ide-plugin,svc-ide-gw,u_398f0d,default,atlas9-b1,62a4cc9e8a7f,24,7,3025
s_58ec0fe07f,2026-09-21T15:52:23Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,2,3,199
s_80a16b285a,2026-09-21T15:53:26Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,4,175
s_6239d796b9,2026-09-21T15:53:58Z,forge-assist,web,u_5c6d13,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,18,996
s_85b7d2435d,2026-09-21T15:55:56Z,forge-assist,ide-plugin,svc-ide-gw,u_0f76fb,default,atlas9-b1,62a4cc9e8a7f,9,15,1228
s_b3a51918b7,2026-09-21T15:57:12Z,forge-assist,ide-plugin,svc-ide-gw,u_f5c4d9,default,atlas9-b1,62a4cc9e8a7f,1,2,88
s_a23506acc3,2026-09-21T16:07:03Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,12,17,927
s_2d005af379,2026-09-21T16:07:27Z,forge-assist,web,u_1fbc64,-,default,atlas9-b1,62a4cc9e8a7f,1,2,79
s_595580ce70,2026-09-21T16:09:30Z,forge-assist,web,u_ea8c97,-,default,atlas9-b1,62a4cc9e8a7f,9,11,337
s_f3fd60736b,2026-09-21T16:17:50Z,forge-assist,web,u_0159e8,-,default,atlas9-b1,62a4cc9e8a7f,8,12,525
s_a4e8517572,2026-09-21T16:22:56Z,forge-assist,web,u_53d4a3,-,default,atlas9-b1,62a4cc9e8a7f,8,16,233
s_4e043eab4b,2026-09-21T16:40:13Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,default,atlas9-b1,62a4cc9e8a7f,10,18,944
s_2df9a586fe,2026-09-21T16:40:15Z,forge-assist,ide-plugin,svc-ide-gw,u_b6b62f,default,atlas9-b1,62a4cc9e8a7f,4,8,296
s_6e36ee52c9,2026-09-21T16:50:27Z,forge-assist,web,u_803ec8,-,default,atlas9-b1,62a4cc9e8a7f,12,16,1058
s_d1f32a678b,2026-09-21T16:58:48Z,forge-assist,web,u_0dfbdd,-,default,atlas9-b1,62a4cc9e8a7f,16,6,409
s_abc9e3fcf1,2026-09-21T16:58:58Z,forge-assist,ide-plugin,svc-ide-gw,u_3be4be,default,atlas9-b1,62a4cc9e8a7f,7,11,944
s_95dc05bce4,2026-09-21T17:00:36Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,1,1,41
s_e436356964,2026-09-21T17:15:55Z,forge-assist,web,u_b13e0d,-,default,atlas9-b1,62a4cc9e8a7f,20,38,594
s_6e95ba8577,2026-09-21T17:21:52Z,forge-assist,web,u_0e1c8f,-,default,atlas9-b1,62a4cc9e8a7f,7,4,472
s_88735057a4,2026-09-21T17:24:16Z,forge-assist,web,u_5c6d13,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,499
s_4b8eaab1b1,2026-09-21T17:27:54Z,forge-assist,web,u_2e29a2,-,default,atlas9-b1,62a4cc9e8a7f,5,4,551
s_718d3ca718,2026-09-21T17:49:47Z,forge-assist,ide-plugin,svc-ide-gw,u_ae8b37,default,atlas9-b1,62a4cc9e8a7f,2,3,95
s_37aa910db9,2026-09-21T17:51:49Z,forge-assist,web,u_3fa571,-,default,atlas9-b1,62a4cc9e8a7f,9,3,648
s_a52cb84940,2026-09-21T17:59:02Z,forge-assist,web,u_ca5d6f,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,512
s_f470b2e0c8,2026-09-21T18:10:45Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,3,1,116
s_aa99b70c55,2026-09-21T18:12:38Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,11,5,592
s_5e4ce4d5d8,2026-09-21T18:24:45Z,forge-assist,ide-plugin,svc-ide-gw,u_eccfff,default,atlas9-b1,62a4cc9e8a7f,4,1,451
s_f93df99a57,2026-09-21T18:30:55Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,default,atlas9-b1,62a4cc9e8a7f,4,2,430
s_4eef92e934,2026-09-21T18:34:52Z,forge-assist,ide-plugin,svc-ide-gw,u_ff4413,default,atlas9-b1,62a4cc9e8a7f,17,13,641
s_19cf8858e2,2026-09-21T18:48:16Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,default,atlas9-b1,62a4cc9e8a7f,2,3,192
s_a075177f2a,2026-09-21T18:48:37Z,forge-assist,ide-plugin,svc-ide-gw,u_2e29a2,default,atlas9-b1,62a4cc9e8a7f,1,1,83
s_5b59fa60b8,2026-09-21T18:53:30Z,forge-assist,web,u_0e9fac,-,default,atlas9-b1,62a4cc9e8a7f,4,3,381
s_4cc9462e60,2026-09-21T19:16:08Z,forge-assist,web,u_9b1e64,-,default,atlas9-b1,62a4cc9e8a7f,14,13,1535
s_e030848a07,2026-09-21T19:17:37Z,forge-assist,web,u_3fa571,-,default,atlas9-b1,62a4cc9e8a7f,6,12,180
s_17021d653e,2026-09-21T19:20:47Z,forge-assist,ide-plugin,svc-ide-gw,u_0775fc,default,atlas9-b1,62a4cc9e8a7f,2,1,161
s_c1db963a2e,2026-09-21T19:31:47Z,forge-assist,ide-plugin,svc-ide-gw,u_398f0d,default,atlas9-b1,62a4cc9e8a7f,1,2,103
s_59ed2ee145,2026-09-21T19:36:22Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,default,atlas9-b1,62a4cc9e8a7f,11,16,1417
s_295ed80ddd,2026-09-21T20:05:12Z,forge-assist,web,u_ddd8e2,-,default,atlas9-b1,62a4cc9e8a7f,5,6,466
s_2df4a52f14,2026-09-21T20:17:11Z,forge-assist,ide-plugin,svc-ide-gw,u_4c4ff3,default,atlas9-b1,62a4cc9e8a7f,6,3,542
s_7721b22317,2026-09-21T22:56:27Z,forge-assist,web,u_4fbeb4,-,default,atlas9-b1,62a4cc9e8a7f,3,1,280
s_7bdf04b904,2026-09-22T05:27:36Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,default,atlas9-b1,62a4cc9e8a7f,4,6,521
s_38e6215cf5,2026-09-22T05:40:34Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,5,8,406
s_365887eb28,2026-09-22T07:27:58Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,9,8,834
s_21fa51d4fa,2026-09-22T07:51:57Z,forge-assist,web,u_010c0a,-,default,atlas9-b1,62a4cc9e8a7f,8,19,816
s_e7f0898960,2026-09-22T07:58:07Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,default,atlas9-b1,62a4cc9e8a7f,22,26,1657
s_f25978e2ee,2026-09-22T08:00:11Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,default,atlas9-b1,62a4cc9e8a7f,2,3,205
s_0bcca83cc5,2026-09-22T08:15:20Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,12,22,1494
s_2cf3577192,2026-09-22T08:27:05Z,forge-assist,ide-plugin,svc-ide-gw,u_ea8c97,default,atlas9-b1,62a4cc9e8a7f,2,1,136
s_8fdf36d1e4,2026-09-22T08:29:07Z,forge-assist,ide-plugin,svc-ide-gw,u_9b1e64,default,atlas9-b1,62a4cc9e8a7f,5,4,230
s_915ec9fb2a,2026-09-22T08:30:38Z,forge-assist,web,u_c1bb47,-,default,atlas9-b1,62a4cc9e8a7f,6,12,271
s_2ab5e07cc0,2026-09-22T08:45:58Z,forge-assist,web,u_b6b62f,-,default,atlas9-b1,62a4cc9e8a7f,7,8,286
s_adfa6a2824,2026-09-22T08:52:22Z,forge-assist,ide-plugin,svc-ide-gw,u_86e60a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,0,113
s_9d704f7b04,2026-09-22T08:59:44Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,5,2,137
s_bd8ac3a6ba,2026-09-22T09:16:19Z,forge-assist,web,u_f6914a,-,default,atlas9-b1,62a4cc9e8a7f,1,2,61
s_11957535f0,2026-09-22T09:30:04Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,default,atlas9-b1,62a4cc9e8a7f,11,20,621
s_8b7e89c85d,2026-09-22T09:30:35Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,default,atlas9-b1,62a4cc9e8a7f,2,3,210
s_b3913b6369,2026-09-22T09:35:56Z,forge-assist,ide-plugin,svc-ide-gw,u_c1bb47,default,atlas9-b1,62a4cc9e8a7f,4,1,524
s_cc1dd6e24d,2026-09-22T09:52:36Z,forge-assist,web,u_adaa56,-,default,atlas9-b1,62a4cc9e8a7f,1,1,31
s_a17f56bc19,2026-09-22T09:53:14Z,forge-assist,ide-plugin,svc-ide-gw,u_77bf57,default,atlas9-b1,62a4cc9e8a7f,3,3,318
s_4479a960c2,2026-09-22T10:03:33Z,forge-assist,web,u_97767c,-,default,atlas9-b1,62a4cc9e8a7f,16,26,1124
s_91de0ee5d4,2026-09-22T10:13:19Z,forge-assist,ide-plugin,svc-ide-gw,u_97767c,default,atlas9-b1,62a4cc9e8a7f,5,5,217
s_7b54770f97,2026-09-22T10:20:36Z,forge-assist,ide-plugin,svc-ide-gw,u_53d4a3,default,atlas9-b1,62a4cc9e8a7f,3,1,272
s_47f6fabe62,2026-09-22T10:26:34Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,20,31,1732
s_dbf471d21f,2026-09-22T10:33:36Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,8,4,248
s_cd16198a96,2026-09-22T10:39:20Z,forge-assist,web,u_cdacdd,-,default,atlas9-b1,62a4cc9e8a7f,2,1,190
s_2a36d88a01,2026-09-22T10:50:02Z,forge-assist,web,u_ea8c97,-,default,atlas9-b1,62a4cc9e8a7f,8,11,773
s_cc76b35a17,2026-09-22T10:53:39Z,forge-assist,ide-plugin,svc-ide-gw,u_ae8b37,default,atlas9-b1,62a4cc9e8a7f,7,3,828
s_b5c2d9afe1,2026-09-22T10:54:18Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,default,atlas9-b1,62a4cc9e8a7f,2,4,89
s_cd7d3bd9d6,2026-09-22T11:02:29Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,1,1,46
s_9b2c8fa0cd,2026-09-22T11:04:26Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,4,3,173
s_91d4adad4b,2026-09-22T11:05:06Z,forge-assist,web,u_0dfbdd,-,default,atlas9-b1,62a4cc9e8a7f,1,1,129
s_6d831b5b98,2026-09-22T11:13:32Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b1,62a4cc9e8a7f,2,3,183
s_37b552760a,2026-09-22T11:13:41Z,forge-assist,cli,u_010c0a,-,default,atlas9-b1,62a4cc9e8a7f,3,1,139
s_400db976f7,2026-09-22T11:15:13Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,default,atlas9-b1,62a4cc9e8a7f,30,54,968
s_68a3053cfb,2026-09-22T11:16:54Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,default,atlas9-b1,62a4cc9e8a7f,3,4,147
s_1c55c10f73,2026-09-22T11:17:51Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b1,62a4cc9e8a7f,11,18,438
s_a411e308a0,2026-09-22T11:21:18Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,10,3,1040
s_15e053cc2f,2026-09-22T11:26:41Z,forge-assist,ide-plugin,svc-ide-gw,u_0e9fac,default,atlas9-b1,62a4cc9e8a7f,5,6,654
s_ed92ae9721,2026-09-22T11:27:01Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,default,atlas9-b1,62a4cc9e8a7f,22,36,1209
s_f55ecf566b,2026-09-22T11:27:15Z,forge-assist,web,u_415472,-,default,atlas9-b1,62a4cc9e8a7f,10,18,1036
s_6f226d817c,2026-09-22T11:38:06Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,default,atlas9-b1,62a4cc9e8a7f,2,4,89
s_93bec957f3,2026-09-22T11:42:36Z,forge-assist,web,u_6e5326,-,default,atlas9-b1,62a4cc9e8a7f,4,2,461
s_2517e90fee,2026-09-22T11:57:00Z,forge-assist,web,u_42ddb8,-,default,atlas9-b1,62a4cc9e8a7f,9,13,428
s_1e9e2f240a,2026-09-22T12:04:10Z,forge-assist,web,u_bd0ce5,-,default,atlas9-b1,62a4cc9e8a7f,2,2,90
s_e687694343,2026-09-22T12:05:17Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,default,atlas9-b1,62a4cc9e8a7f,4,5,225
s_9f34ff8656,2026-09-22T12:10:04Z,forge-assist,web,u_dd3c34,-,default,atlas9-b1,62a4cc9e8a7f,5,5,464
s_e622ee8bc7,2026-09-22T12:20:51Z,forge-assist,ide-plugin,svc-ide-gw,u_66ebce,default,atlas9-b1,62a4cc9e8a7f,8,6,872
s_b5588156c5,2026-09-22T12:22:07Z,forge-assist,web,u_0c4973,-,default,atlas9-b1,62a4cc9e8a7f,14,26,1728
s_cb0a8d2ddd,2026-09-22T12:28:52Z,forge-assist,web,u_ebb8f8,-,default,atlas9-b1,62a4cc9e8a7f,5,8,460
s_977437bd6b,2026-09-22T12:28:53Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,2,3,212
s_c59b6cf252,2026-09-22T12:30:07Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,default,atlas9-b1,62a4cc9e8a7f,3,4,418
s_fa4001cd24,2026-09-22T12:38:40Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,18,15,1003
s_dad2130e83,2026-09-22T12:39:47Z,forge-assist,web,u_a65d82,-,default,atlas9-b1,62a4cc9e8a7f,5,1,548
s_c6f530a0c3,2026-09-22T12:42:54Z,forge-assist,ide-plugin,svc-ide-gw,u_c08769,default,atlas9-b1,62a4cc9e8a7f,6,3,478
s_c041cd51c8,2026-09-22T12:48:55Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,default,atlas9-b1,62a4cc9e8a7f,19,10,1716
s_cb95f1fa1c,2026-09-22T12:49:37Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,default,atlas9-b1,62a4cc9e8a7f,13,22,962
s_2fb675a44b,2026-09-22T12:54:07Z,forge-assist,web,u_2e29a2,-,default,atlas9-b1,62a4cc9e8a7f,7,11,957
s_969e46853e,2026-09-22T12:55:14Z,forge-assist,web,u_67ef23,-,default,atlas9-b1,62a4cc9e8a7f,4,4,482
s_8fcf41b8ab,2026-09-22T12:58:18Z,forge-assist,web,u_3d0d59,-,default,atlas9-b1,62a4cc9e8a7f,9,15,421
s_cedea4a3bc,2026-09-22T13:01:03Z,forge-assist,web,u_f6914a,-,default,atlas9-b1,62a4cc9e8a7f,10,22,647
s_18c38e89af,2026-09-22T13:07:24Z,forge-assist,web,u_1c6911,-,default,atlas9-b1,62a4cc9e8a7f,2,1,161
s_c8807cbec9,2026-09-22T13:07:30Z,forge-assist,ide-plugin,svc-ide-gw,u_ff4413,default,atlas9-b1,62a4cc9e8a7f,7,6,693
s_22e2dc001b,2026-09-22T13:09:02Z,forge-assist,ide-plugin,svc-ide-gw,u_67e9e5,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,151
s_fcd5790a62,2026-09-22T13:10:32Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,8,18,791
s_c12a3ec237,2026-09-22T13:13:01Z,forge-assist,web,u_1c6911,-,default,atlas9-b1,62a4cc9e8a7f,5,2,370
s_0a7365664b,2026-09-22T13:16:02Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,default,atlas9-b1,62a4cc9e8a7f,15,32,789
s_b3a5a1768a,2026-09-22T13:16:52Z,forge-assist,ide-plugin,svc-ide-gw,u_c74388,default,atlas9-b1,62a4cc9e8a7f,5,6,244
s_79ddc99aeb,2026-09-22T13:20:34Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,13,5,785
s_6dee4ecdb0,2026-09-22T13:21:33Z,forge-assist,ide-plugin,svc-ide-gw,u_a5c4c4,default,atlas9-b1,62a4cc9e8a7f,4,8,557
s_fb8122b4c3,2026-09-22T13:23:46Z,forge-assist,ide-plugin,svc-ide-gw,u_0775fc,default,atlas9-b1,62a4cc9e8a7f,10,4,1208
s_67878e26ab,2026-09-22T13:27:01Z,forge-assist,ide-plugin,svc-ide-gw,u_66ebce,default,atlas9-b1,62a4cc9e8a7f,6,13,619
s_daa46bae59,2026-09-22T13:35:47Z,forge-assist,ide-plugin,svc-ide-gw,u_0159e8,default,atlas9-b1,62a4cc9e8a7f,2,2,103
s_f7d540bbe4,2026-09-22T13:36:13Z,forge-assist,web,u_968c81,-,default,atlas9-b1,62a4cc9e8a7f,8,6,252
s_66df577902,2026-09-22T13:42:55Z,forge-assist,web,u_1fbc64,-,default,atlas9-b1,62a4cc9e8a7f,8,2,849
s_6d57074bb8,2026-09-22T13:46:22Z,forge-assist,web,u_6d5c46,-,default,atlas9-b1,62a4cc9e8a7f,4,7,440
s_27a9761467,2026-09-22T14:09:43Z,forge-assist,ide-plugin,svc-ide-gw,u_9b1e64,default,atlas9-b1,62a4cc9e8a7f,3,3,255
s_65ce7e56ea,2026-09-22T14:12:08Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,5,5,176
s_5747a99d90,2026-09-22T14:12:38Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,default,atlas9-b1,62a4cc9e8a7f,4,8,411
s_d673e21c3c,2026-09-22T14:13:27Z,forge-assist,ide-plugin,svc-ide-gw,u_c74388,default,atlas9-b1,62a4cc9e8a7f,8,15,853
s_b60012741d,2026-09-22T14:15:42Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,1,2,126
s_c2761b9f87,2026-09-22T14:17:29Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,2,3,87
s_6be9a25243,2026-09-22T14:19:16Z,forge-assist,cli,u_5297e1,-,default,atlas9-b1,62a4cc9e8a7f,5,2,480
s_71d77d8f8e,2026-09-22T14:26:25Z,forge-assist,web,u_803ec8,-,default,atlas9-b1,62a4cc9e8a7f,5,7,675
s_7e72a15277,2026-09-22T14:33:21Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,default,atlas9-b1,62a4cc9e8a7f,5,7,696
s_539e3f5d20,2026-09-22T14:34:52Z,forge-assist,ide-plugin,svc-ide-gw,u_0c4973,default,atlas9-b1,62a4cc9e8a7f,14,31,1943
s_17b6d982f3,2026-09-22T14:35:02Z,forge-assist,ide-plugin,svc-ide-gw,u_0f76fb,default,atlas9-b1,62a4cc9e8a7f,7,14,781
s_6b711f8234,2026-09-22T14:45:48Z,forge-assist,web,u_6e5326,-,default,atlas9-b1,62a4cc9e8a7f,1,1,112
s_7b7ed9ece0,2026-09-22T14:55:58Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,default,atlas9-b1,62a4cc9e8a7f,7,8,615
s_f820da5c02,2026-09-22T14:56:20Z,forge-assist,web,u_adaa56,-,default,atlas9-b1,62a4cc9e8a7f,13,7,1423
s_27a66edbd9,2026-09-22T15:04:17Z,forge-assist,web,u_67e9e5,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,5,276
s_7bff790971,2026-09-22T15:05:20Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,7,4,320
s_c0b08fa7bd,2026-09-22T15:05:42Z,forge-assist,ide-plugin,svc-ide-gw,u_e17dba,default,atlas9-b1,62a4cc9e8a7f,4,8,465
s_2cc327d9c1,2026-09-22T15:06:11Z,forge-assist,ide-plugin,svc-ide-gw,u_44fa56,default,atlas9-b1,62a4cc9e8a7f,3,3,355
s_e85a4dc69c,2026-09-22T15:08:02Z,forge-assist,ide-plugin,svc-ide-gw,u_2e29a2,default,atlas9-b1,62a4cc9e8a7f,6,7,781
s_7a2e2cde80,2026-09-22T15:08:24Z,forge-assist,web,u_4fbeb4,-,default,atlas9-b1,62a4cc9e8a7f,7,2,772
s_b1ae29d417,2026-09-22T15:10:31Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,default,atlas9-b1,62a4cc9e8a7f,8,10,855
s_8f0f3f227e,2026-09-22T15:20:15Z,forge-assist,web,u_1fbc64,-,default,atlas9-b1,62a4cc9e8a7f,4,2,482
s_d4fca3e9fd,2026-09-22T15:23:47Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,3,7,161
s_ea584e0331,2026-09-22T15:24:15Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,1,1,50
s_208b19e61c,2026-09-22T15:29:13Z,forge-assist,ide-plugin,svc-ide-gw,u_f73ba4,default,atlas9-b1,62a4cc9e8a7f,4,6,501
s_f29479fc46,2026-09-22T15:37:31Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,default,atlas9-b1,62a4cc9e8a7f,2,4,115
s_0548fe680a,2026-09-22T15:40:29Z,forge-assist,web,u_eccfff,-,default,atlas9-b1,62a4cc9e8a7f,4,9,445
s_5d207887ee,2026-09-22T15:45:02Z,forge-assist,ide-plugin,svc-ide-gw,u_b884c0,default,atlas9-b1,62a4cc9e8a7f,4,2,120
s_2887446cd9,2026-09-22T15:45:03Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,default,atlas9-b1,62a4cc9e8a7f,5,8,475
s_a5f03825d5,2026-09-22T15:48:37Z,forge-assist,web,u_adaa56,-,default,atlas9-b1,62a4cc9e8a7f,1,0,74
s_d19af22991,2026-09-22T15:49:53Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b1,62a4cc9e8a7f,1,1,124
s_89ba2877a7,2026-09-22T15:50:21Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,83
s_9787bfc954,2026-09-22T15:52:00Z,forge-assist,web,u_415472,-,default,atlas9-b1,62a4cc9e8a7f,9,20,1142
s_718be6441c,2026-09-22T15:57:38Z,forge-assist,ide-plugin,svc-ide-gw,u_f73ba4,default,atlas9-b1,62a4cc9e8a7f,11,23,1304
s_31a54e6d25,2026-09-22T15:58:02Z,forge-assist,web,u_0775fc,-,default,atlas9-b1,62a4cc9e8a7f,15,16,1798
s_db4679b0ca,2026-09-22T15:59:14Z,forge-assist,web,u_c0888c,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,58
s_0a24e88187,2026-09-22T16:00:41Z,forge-assist,ide-plugin,svc-ide-gw,u_66ebce,default,atlas9-b1,62a4cc9e8a7f,3,2,329
s_cb98e32ed8,2026-09-22T16:03:48Z,forge-assist,web,u_0e9fac,-,default,atlas9-b1,62a4cc9e8a7f,2,1,66
s_5af8f044e6,2026-09-22T16:05:35Z,forge-assist,ide-plugin,svc-ide-gw,u_c74388,default,atlas9-b1,62a4cc9e8a7f,2,2,106
s_ca658b5ed2,2026-09-22T16:05:36Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,default,atlas9-b1,62a4cc9e8a7f,9,13,419
s_f76e48a717,2026-09-22T16:16:52Z,forge-assist,ide-plugin,svc-ide-gw,u_e1835d,default,atlas9-b1,62a4cc9e8a7f,3,1,401
s_5cb68f1b13,2026-09-22T16:31:03Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,1,2,46
s_f3ec3e5bea,2026-09-22T16:33:36Z,forge-assist,ide-plugin,svc-ide-gw,u_53d4a3,default,atlas9-b1,62a4cc9e8a7f,4,4,294
s_06a531ee21,2026-09-22T16:40:45Z,forge-assist,web,u_67e9e5,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,12,165
s_609e908f2a,2026-09-22T16:52:46Z,forge-assist,web,u_704264,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,14,367
s_207e9cc525,2026-09-22T16:57:08Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,8,350
s_b70b5cd5a3,2026-09-22T17:01:08Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,default,atlas9-b1,62a4cc9e8a7f,4,9,191
s_176324fb93,2026-09-22T17:33:01Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,default,atlas9-b1,62a4cc9e8a7f,5,11,564
s_9f9e04a439,2026-09-22T17:39:26Z,forge-assist,web,u_c74388,-,default,atlas9-b1,62a4cc9e8a7f,2,4,115
s_1cda2dc826,2026-09-22T17:43:50Z,forge-assist,ide-plugin,svc-ide-gw,u_058c35,default,atlas9-b1,62a4cc9e8a7f,11,8,1528
s_db1384222d,2026-09-22T17:44:17Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,default,atlas9-b1,62a4cc9e8a7f,11,4,506
s_0a16d7fe66,2026-09-22T17:44:48Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,default,atlas9-b1,62a4cc9e8a7f,1,1,44
s_ab8f93f6bc,2026-09-22T17:57:19Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,default,atlas9-b1,62a4cc9e8a7f,16,19,1490
s_c4b4d5d110,2026-09-22T18:14:56Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,default,atlas9-b1,62a4cc9e8a7f,3,6,297
s_b04be501d1,2026-09-22T18:35:36Z,forge-assist,web,u_5c6d13,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,260
s_58f4cc840c,2026-09-22T18:49:55Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,4,2,522
s_c595f6067d,2026-09-22T18:51:00Z,forge-assist,web,u_5216d2,-,default,atlas9-b1,62a4cc9e8a7f,4,7,442
s_44a906c72d,2026-09-22T19:20:41Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,3,7,133
s_b1cbab4ab8,2026-09-23T06:31:42Z,forge-assist,web,u_97767c,-,default,atlas9-b1,62a4cc9e8a7f,9,14,424
s_f6b6621aab,2026-09-23T06:32:06Z,forge-assist,ide-plugin,svc-ide-gw,u_1c6911,default,atlas9-b1,62a4cc9e8a7f,9,9,856
s_191ef82934,2026-09-23T06:40:11Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,7,9,289
s_38e3c9bad2,2026-09-23T06:41:30Z,forge-assist,ide-plugin,svc-ide-gw,u_eccfff,default,atlas9-b1,62a4cc9e8a7f,13,4,1399
s_fcc95b4c2e,2026-09-23T07:13:16Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,default,atlas9-b1,62a4cc9e8a7f,3,5,157
s_4c9ae378bf,2026-09-23T07:16:20Z,forge-assist,web,u_398f0d,-,default,atlas9-b1,62a4cc9e8a7f,10,13,634
s_08e2c2e1b6,2026-09-23T07:49:56Z,forge-assist,web,u_eccfff,-,default,atlas9-b1,62a4cc9e8a7f,3,4,227
s_f706c02e5e,2026-09-23T07:56:02Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,29,66,3730
s_d559fce695,2026-09-23T08:08:06Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,4,3,302
s_0791e88c55,2026-09-23T08:18:10Z,forge-assist,ide-plugin,svc-ide-gw,u_f5c4d9,default,atlas9-b1,62a4cc9e8a7f,7,11,701
s_9324a8a0f5,2026-09-23T08:34:04Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b1,62a4cc9e8a7f,6,10,225
s_e345b6ec5f,2026-09-23T09:08:36Z,forge-assist,web,u_6d5c46,-,default,atlas9-b1,62a4cc9e8a7f,2,2,193
s_96e0d8f399,2026-09-23T09:10:57Z,forge-assist,web,u_c74388,-,default,atlas9-b1,62a4cc9e8a7f,10,8,350
s_ff9fd9147f,2026-09-23T09:29:17Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,default,atlas9-b1,62a4cc9e8a7f,12,16,1272
s_3a24d6153f,2026-09-23T09:32:34Z,forge-assist,ide-plugin,svc-ide-gw,u_be0dfa,default,atlas9-b1,62a4cc9e8a7f,30,68,2204
s_b8f456a68d,2026-09-23T09:32:52Z,forge-assist,ide-plugin,svc-ide-gw,u_4c4ff3,default,atlas9-b1,62a4cc9e8a7f,2,1,92
s_e542cc50d6,2026-09-23T09:37:03Z,forge-assist,ide-plugin,svc-ide-gw,u_be0dfa,default,atlas9-b1,62a4cc9e8a7f,3,3,383
s_fd0ebd93fa,2026-09-23T09:40:45Z,forge-assist,web,u_058c35,-,default,atlas9-b1,62a4cc9e8a7f,1,1,77
s_f9a39fdf4a,2026-09-23T09:52:31Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,8,5,549
s_16bb03f192,2026-09-23T09:54:13Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,24,16,1865
s_43966a7e19,2026-09-23T10:15:00Z,forge-assist,web,u_5216d2,-,default,atlas9-b1,62a4cc9e8a7f,5,8,466
s_d148ea630e,2026-09-23T10:15:57Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,default,atlas9-b1,62a4cc9e8a7f,7,15,363
s_c9d2cd4a31,2026-09-23T10:20:50Z,forge-assist,ide-plugin,svc-ide-gw,u_53d4a3,default,atlas9-b1,62a4cc9e8a7f,10,12,397
s_dedf73a760,2026-09-23T10:21:15Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,202
s_baab03b93d,2026-09-23T10:24:53Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,255
s_70ab4eebbb,2026-09-23T10:27:16Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,default,atlas9-b1,62a4cc9e8a7f,6,6,746
s_8272ac2194,2026-09-23T10:28:49Z,forge-assist,ide-plugin,svc-ide-gw,u_d6bffc,default,atlas9-b1,62a4cc9e8a7f,4,8,395
s_98cf331ee0,2026-09-23T10:31:52Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,5,6,303
s_45d9706bae,2026-09-23T10:43:48Z,forge-assist,ide-plugin,svc-ide-gw,u_f5c4d9,default,atlas9-b1,62a4cc9e8a7f,6,5,626
s_a475992998,2026-09-23T10:56:09Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,15,32,1639
s_c130d5dff9,2026-09-23T10:57:48Z,forge-assist,ide-plugin,svc-ide-gw,u_ca5d6f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,321
s_ea448bb68c,2026-09-23T11:01:49Z,forge-assist,ide-plugin,svc-ide-gw,u_2e29a2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,14,657
s_2370fbd3b0,2026-09-23T11:02:44Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,22,1531
s_6c6a06ad2d,2026-09-23T11:03:03Z,forge-assist,web,u_f5c4d9,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,3,485
s_1d154d936d,2026-09-23T11:04:49Z,forge-assist,web,u_c74388,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,231
s_1d8ab1ba65,2026-09-23T11:13:46Z,forge-assist,web,u_4fbeb4,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,5,865
s_4fe9ff5c3b,2026-09-23T11:17:00Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,11,586
s_0031de6355,2026-09-23T11:17:24Z,forge-assist,ide-plugin,svc-ide-gw,u_058c35,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,290
s_5880993173,2026-09-23T11:18:29Z,forge-assist,web,u_a5c4c4,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,18,996
s_70618b028c,2026-09-23T11:20:50Z,forge-assist,ide-plugin,svc-ide-gw,u_b884c0,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,445
s_6e850745d6,2026-09-23T11:24:40Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,246
s_fbe9ddf06c,2026-09-23T11:25:58Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,8,267
s_ba4935c732,2026-09-23T11:30:12Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,8,421
s_3906117ad1,2026-09-23T11:30:33Z,forge-assist,ide-plugin,svc-ide-gw,u_f5c4d9,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,55
s_63c93b81c7,2026-09-23T11:33:49Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,9,385
s_79beb8aa7d,2026-09-23T11:48:17Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,175
s_fcd0e9c285,2026-09-23T11:55:24Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,14,816
s_49da5f9553,2026-09-23T11:58:24Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,89
s_bc5087d35c,2026-09-23T12:05:04Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,13,311
s_53b9f9c4d5,2026-09-23T12:08:16Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,4,824
s_0ae8a6959c,2026-09-23T12:08:44Z,forge-assist,web,u_ebb8f8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,440
s_6cd2f28822,2026-09-23T12:11:04Z,forge-assist,web,u_ed5f7f,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,12,725
s_28a67f844d,2026-09-23T12:11:07Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,2,606
s_d1da9d7479,2026-09-23T12:13:10Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,3,737
s_64532d04de,2026-09-23T12:14:45Z,forge-assist,web,u_bd0ce5,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,26,355
s_be4760d768,2026-09-23T12:15:35Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,87
s_a911b68b47,2026-09-23T12:17:19Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,108
s_2021145e63,2026-09-23T12:19:05Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,15,11,1229
s_6765d98b71,2026-09-23T12:25:33Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,441
s_45f11337d7,2026-09-23T12:27:43Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,474
s_5b1cfb16fa,2026-09-23T12:34:29Z,forge-assist,ide-plugin,svc-ide-gw,u_3be4be,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,88
s_27f5c93df3,2026-09-23T12:36:03Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,262
s_7a8951eb22,2026-09-23T12:45:19Z,forge-assist,ide-plugin,svc-ide-gw,u_e1835d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,14,30,1561
s_90dd98220d,2026-09-23T12:48:38Z,forge-assist,web,u_4fbeb4,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,9,544
s_53e73ddb79,2026-09-23T12:59:42Z,forge-assist,ide-plugin,svc-ide-gw,u_415472,canary-rc2,atlas9-b3rc2,955cad1ec5a8,19,26,816
s_2b6ec15733,2026-09-23T13:01:45Z,forge-assist,web,u_0a968c,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,6,1008
s_f946019b4c,2026-09-23T13:02:50Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,5,1057
s_05cc420bcc,2026-09-23T13:04:48Z,forge-assist,web,u_ba9dab,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,310
s_130029c656,2026-09-23T13:08:44Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,104
s_ef41dd5226,2026-09-23T13:09:13Z,forge-assist,ide-plugin,svc-ide-gw,u_d6bffc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,116
s_60f3ce2c3c,2026-09-23T13:12:51Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,144
s_a7f350c589,2026-09-23T13:16:03Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,350
s_ad8139abb9,2026-09-23T13:21:10Z,forge-assist,ide-plugin,svc-ide-gw,u_ff4413,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,51
s_ee6eab4523,2026-09-23T13:24:50Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,10,342
s_0fa431c461,2026-09-23T13:29:00Z,forge-assist,web,u_9b1e64,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,15,763
s_6e33d1fb91,2026-09-23T13:49:57Z,forge-assist,ide-plugin,svc-ide-gw,u_0c4973,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,517
s_4d0c948733,2026-09-23T13:52:18Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,103
s_78f2252c72,2026-09-23T13:53:02Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,4,210
s_fcfe0d0924,2026-09-23T13:55:54Z,forge-assist,ide-plugin,svc-ide-gw,u_ca5d6f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,413
s_43faad9873,2026-09-23T13:57:04Z,forge-assist,web,u_080217,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,6,280
s_080db9d8fb,2026-09-23T13:58:35Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,177
s_1df6a8e626,2026-09-23T13:58:39Z,forge-assist,ide-plugin,svc-ide-gw,u_0e1c8f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,96
s_ae5dfba564,2026-09-23T13:58:45Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,7,472
s_25577e47c9,2026-09-23T14:02:14Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,213
s_6e85040b9d,2026-09-23T14:03:38Z,forge-assist,web,u_44fa56,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,108
s_d5375de026,2026-09-23T14:07:24Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,260
s_2a63245187,2026-09-23T14:07:24Z,forge-assist,web,u_be0dfa,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,18,786
s_2d7c46d1ab,2026-09-23T14:07:47Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,207
s_10a610134d,2026-09-23T14:08:44Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,3,201
s_6dd3beb4e3,2026-09-23T14:08:44Z,forge-assist,web,u_704264,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,4,753
s_2bd1fc420e,2026-09-23T14:08:45Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,9,373
s_201a6ddfad,2026-09-23T14:10:38Z,forge-assist,ide-plugin,svc-ide-gw,u_e1835d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,404
s_5f5abce41d,2026-09-23T14:19:38Z,forge-assist,web,u_0e9fac,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,136
s_1c0015f84b,2026-09-23T14:26:24Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,108
s_3c658308b6,2026-09-23T14:32:05Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,221
s_13b93fe085,2026-09-23T14:34:59Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,9,651
s_e9c4ecd222,2026-09-23T14:37:18Z,forge-assist,ide-plugin,svc-ide-gw,u_44fa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,118
s_efe74268db,2026-09-23T14:48:02Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,5,392
s_3271867994,2026-09-23T14:51:55Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,161
s_750b8a0bb6,2026-09-23T14:53:48Z,forge-assist,ide-plugin,svc-ide-gw,u_d6bffc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,12,363
s_8d85e1d06b,2026-09-23T14:56:46Z,forge-assist,ide-plugin,svc-ide-gw,u_f5c4d9,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,339
s_51c1ccf763,2026-09-23T14:57:41Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,5,391
s_93cd5029c4,2026-09-23T14:58:44Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,4,412
s_a8072bffb8,2026-09-23T15:00:33Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,7,626
s_338b11c123,2026-09-23T15:01:44Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,16,390
s_fb6f797ac3,2026-09-23T15:04:30Z,forge-assist,ide-plugin,svc-ide-gw,u_67e9e5,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,259
s_33b2a81a6e,2026-09-23T15:12:33Z,forge-assist,ide-plugin,svc-ide-gw,u_f6914a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,9,537
s_5dd19fd557,2026-09-23T15:20:06Z,forge-assist,ide-plugin,svc-ide-gw,u_e1835d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,157
s_3102b9b8f5,2026-09-23T15:31:26Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,218
s_c363bd8031,2026-09-23T15:47:03Z,forge-assist,ide-plugin,svc-ide-gw,u_c67ee9,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,130
s_9ac07b71c4,2026-09-23T15:48:15Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,5,474
s_9e742ce066,2026-09-23T15:50:26Z,forge-assist,cli,u_3d0d59,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,379
s_44895e3009,2026-09-23T16:07:43Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,241
s_624e219c83,2026-09-23T16:18:24Z,forge-assist,web,u_be0dfa,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,145
s_7bd660bba0,2026-09-23T16:20:03Z,forge-assist,web,u_1c6911,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,18,770
s_a306a84411,2026-09-23T16:28:59Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,117
s_3dc1e276d1,2026-09-23T16:38:32Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,9,328
s_1682a4d10f,2026-09-23T16:39:20Z,forge-assist,ide-plugin,svc-ide-gw,u_ba9dab,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,220
s_fe5895c2c0,2026-09-23T16:47:42Z,forge-assist,ide-plugin,svc-ide-gw,u_010c0a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,11,613
s_8be9d4cca3,2026-09-23T16:51:53Z,forge-assist,ide-plugin,svc-ide-gw,u_0c4973,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,396
s_373715d326,2026-09-23T17:14:28Z,forge-assist,web,u_c1bb47,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,698
s_c2a9d987d7,2026-09-23T17:18:21Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,115
s_d48a30d26c,2026-09-23T17:28:53Z,forge-assist,ide-plugin,svc-ide-gw,u_010c0a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,135
s_0508160127,2026-09-23T17:33:13Z,forge-assist,ide-plugin,svc-ide-gw,u_b6b62f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,83
s_1b446d30f8,2026-09-23T17:46:14Z,forge-assist,ide-plugin,svc-ide-gw,u_964d33,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,4,175
s_511440c099,2026-09-23T18:08:49Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,372
s_9b5d6a0335,2026-09-23T18:13:38Z,forge-assist,ide-plugin,svc-ide-gw,u_0775fc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,10,905
s_01e3bd54ad,2026-09-23T18:16:45Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,3,1060
s_9150bf367c,2026-09-23T18:22:18Z,forge-assist,web,u_9b1e64,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,317
s_5f477a6eb6,2026-09-23T18:23:34Z,forge-assist,ide-plugin,svc-ide-gw,u_66ebce,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,3,415
s_2f42245af1,2026-09-23T18:29:40Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,38
s_9fc0ae2e62,2026-09-23T18:43:05Z,forge-assist,ide-plugin,svc-ide-gw,u_0f76fb,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,28,880
s_78a1ea9ded,2026-09-23T18:44:13Z,forge-assist,web,u_364c25,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,8,348
s_70522378ef,2026-09-23T18:50:00Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,1,489
s_14fbb369f7,2026-09-23T18:54:23Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,75
s_8347383397,2026-09-23T19:01:22Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,10,940
s_a6d82ede6b,2026-09-23T19:01:49Z,forge-assist,ide-plugin,svc-ide-gw,u_f73ba4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,14,904
s_8240076a85,2026-09-23T20:14:35Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,619
s_b86cd25fbd,2026-09-23T20:32:03Z,forge-assist,cli,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,149
s_0ad9a91e4d,2026-09-23T21:28:25Z,forge-assist,web,u_cf99ee,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,344
s_0b39b71285,2026-09-24T05:51:36Z,forge-assist,ide-plugin,svc-ide-gw,u_7afb50,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,17,886
s_9556694666,2026-09-24T05:59:04Z,forge-assist,web,u_ed5f7f,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,12,549
s_8505e4d5cd,2026-09-24T07:11:42Z,forge-assist,web,u_e9056e,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,2,487
s_cade019d01,2026-09-24T07:51:44Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,12,469
s_a584aa1c04,2026-09-24T07:58:56Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,14,937
s_60d9df05e1,2026-09-24T08:03:15Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,175
s_f4e4c8c22c,2026-09-24T08:05:19Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,523
s_84a9a26d04,2026-09-24T08:05:50Z,forge-assist,ide-plugin,svc-ide-gw,u_398f0d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,18,438
s_83f6dc8bab,2026-09-24T08:30:40Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,6,370
s_aa7a60f0ff,2026-09-24T08:33:03Z,forge-assist,web,u_7cbee3,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,194
s_811871ddf8,2026-09-24T08:56:14Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,8,398
s_ec7ddac010,2026-09-24T09:03:57Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,169
s_da352158fb,2026-09-24T09:21:40Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,14,22,685
s_dc906605e0,2026-09-24T09:22:40Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,11,355
s_929ff7b690,2026-09-24T09:24:00Z,forge-assist,cli,u_7cbee3,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,12,293
s_530e857f5f,2026-09-24T09:37:21Z,forge-assist,web,u_adaa56,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,6,592
s_78b4f5b31c,2026-09-24T09:38:13Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,10,526
s_d5018c53d4,2026-09-24T09:45:35Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,5,423
s_16ced8c3c1,2026-09-24T09:52:17Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,13,639
s_66c0d2f65c,2026-09-24T09:57:23Z,forge-assist,web,u_6e5326,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,4,417
s_f66e65be30,2026-09-24T09:58:49Z,forge-assist,web,u_97767c,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,136
s_a7937b5c31,2026-09-24T10:06:24Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,7,247
s_6e536af1ad,2026-09-24T10:09:08Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,132
s_7b0a7f936d,2026-09-24T10:12:45Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,114
s_5de2f1268d,2026-09-24T10:15:49Z,forge-assist,web,u_f5c4d9,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,370
s_5d54b3b6c9,2026-09-24T10:23:19Z,forge-assist,ide-plugin,svc-ide-gw,u_2e29a2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,143
s_203eabc917,2026-09-24T10:23:55Z,forge-assist,web,u_1fbc64,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,263
s_90a6a923ba,2026-09-24T10:36:36Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,92
s_99a40c4a3b,2026-09-24T10:51:38Z,forge-assist,web,u_a5c4c4,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,267
s_354400c764,2026-09-24T10:52:04Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,180
s_84caf9c708,2026-09-24T10:52:46Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,20,514
s_924b67e2a8,2026-09-24T11:16:25Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,178
s_593a1daa09,2026-09-24T11:31:35Z,forge-assist,ide-plugin,svc-ide-gw,u_1fbc64,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,3,298
s_874001e12b,2026-09-24T11:31:45Z,forge-assist,ide-plugin,svc-ide-gw,u_1fbc64,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,2,645
s_44174ea40e,2026-09-24T11:38:47Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,241
s_e2d1209550,2026-09-24T11:39:30Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,12,1554
s_45530bbb41,2026-09-24T11:41:35Z,forge-assist,web,u_66ebce,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,9,961
s_03e3aa61fb,2026-09-24T11:48:59Z,forge-assist,ide-plugin,svc-ide-gw,u_010c0a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,264
s_f684797de8,2026-09-24T11:51:17Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,23,1113
s_bc3a84dab9,2026-09-24T11:52:18Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,8,203
s_0433a14232,2026-09-24T11:58:42Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,10,912
s_85f2d86b3a,2026-09-24T11:59:22Z,forge-assist,cli,u_5297e1,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,1,270
s_82c124df9e,2026-09-24T12:00:20Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,2,468
s_a1f958ceb8,2026-09-24T12:11:10Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,3,335
s_aeed27ecf1,2026-09-24T12:11:58Z,forge-assist,ide-plugin,svc-ide-gw,u_964d33,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,8,485
s_5382ec5a89,2026-09-24T12:14:09Z,forge-assist,web,u_eccfff,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,345
s_c4e7a4c3f0,2026-09-24T12:14:49Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,1,158
s_10da81a50e,2026-09-24T12:18:10Z,forge-assist,ide-plugin,svc-ide-gw,u_415472,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,14,863
s_9c34d26aef,2026-09-24T12:24:52Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,7,1147
s_ef8f6547db,2026-09-24T12:25:06Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,6,875
s_138f55b40a,2026-09-24T12:31:26Z,forge-assist,ide-plugin,svc-ide-gw,u_5297e1,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,9,663
s_6af0eb130d,2026-09-24T12:31:38Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,68
s_c1411d5445,2026-09-24T12:37:55Z,forge-assist,ide-plugin,svc-ide-gw,u_eccfff,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,4,628
s_41e5176ce1,2026-09-24T12:39:44Z,forge-assist,web,u_f6914a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,246
s_ba841f2315,2026-09-24T12:40:56Z,forge-assist,ide-plugin,svc-ide-gw,u_c0888c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,12,425
s_24d080eb27,2026-09-24T12:45:45Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,5,203
s_9f81ca0558,2026-09-24T12:47:53Z,forge-assist,web,u_ebb8f8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,465
s_523023468e,2026-09-24T12:47:58Z,forge-assist,web,u_b99b9b,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,212
s_1b1c09705e,2026-09-24T12:50:45Z,forge-assist,web,u_0775fc,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,109
s_6e351cfac8,2026-09-24T12:58:17Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,8,996
s_35534f3312,2026-09-24T13:02:24Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,10,655
s_b7daa06058,2026-09-24T13:03:00Z,forge-assist,web,u_c74388,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,12,900
s_7628c322f7,2026-09-24T13:09:56Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,126
s_61c1f5ab73,2026-09-24T13:11:39Z,forge-assist,web,u_0e1c8f,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,12,849
s_1eb55055a8,2026-09-24T13:13:19Z,forge-assist,web,u_968c81,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,28,64,1507
s_e25454fcd3,2026-09-24T13:13:51Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,17,1066
s_78341b2514,2026-09-24T13:14:19Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,69
s_e4e0ba6407,2026-09-24T13:20:11Z,forge-assist,ide-plugin,svc-ide-gw,u_86e60a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,555
s_8f81a2f8c2,2026-09-24T13:20:50Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,110
s_98e9112790,2026-09-24T13:21:47Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,25
s_0dcf5d806c,2026-09-24T13:24:39Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,5,585
s_0d6e8701ce,2026-09-24T13:26:51Z,forge-assist,web,u_be0dfa,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,526
s_33201a8e96,2026-09-24T13:29:09Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,4,477
s_ef5bb5dacc,2026-09-24T13:36:14Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,18,598
s_7a26aced3b,2026-09-24T13:42:57Z,forge-assist,cli,u_adaa56,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,77
s_241b197a9d,2026-09-24T13:44:02Z,forge-assist,ide-plugin,svc-ide-gw,u_058c35,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,279
s_36b198298f,2026-09-24T13:45:57Z,forge-assist,ide-plugin,svc-ide-gw,u_44fa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,145
s_1ecbc8e714,2026-09-24T13:47:35Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,127
s_1053329e23,2026-09-24T13:49:16Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,3,875
s_aee5126c06,2026-09-24T13:50:52Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,132
s_093dd72d60,2026-09-24T13:54:00Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,13,612
s_895ae6977e,2026-09-24T13:57:58Z,forge-assist,ide-plugin,svc-ide-gw,u_be0dfa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,470
s_933b55a2f2,2026-09-24T14:00:49Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,3,602
s_d1c6ce6220,2026-09-24T14:06:11Z,forge-assist,web,u_968c81,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,66
s_612166f92a,2026-09-24T14:12:52Z,forge-assist,web,u_6d5c46,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,20,417
s_0f6cfc1e24,2026-09-24T14:14:03Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,1,297
s_8256702034,2026-09-24T14:16:33Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,194
s_98884a2885,2026-09-24T14:19:10Z,forge-assist,cli,u_adaa56,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,105
s_78c748ba4d,2026-09-24T14:23:54Z,forge-assist,ide-plugin,svc-ide-gw,u_968c81,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,143
s_f1c2cd15ce,2026-09-24T14:26:50Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,128
s_ffd86b1320,2026-09-24T14:30:58Z,forge-assist,web,u_0775fc,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,10,443
s_ffc12451e8,2026-09-24T14:32:11Z,forge-assist,ide-plugin,svc-ide-gw,u_0c4973,canary-rc2,atlas9-b3rc2,955cad1ec5a8,14,14,726
s_725fc50092,2026-09-24T14:32:15Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,146
s_9ddfd80b66,2026-09-24T14:32:36Z,forge-assist,web,u_e1835d,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,634
s_186b8027fa,2026-09-24T14:32:48Z,forge-assist,web,u_f73ba4,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,131
s_253e6ace16,2026-09-24T14:35:30Z,forge-assist,ide-plugin,svc-ide-gw,u_f6914a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,86
s_31267d3e72,2026-09-24T14:36:22Z,forge-assist,web,u_398f0d,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,1,203
s_bc5820fbba,2026-09-24T14:42:14Z,forge-assist,web,u_d9fd29,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,4,550
s_5837dec730,2026-09-24T14:55:56Z,forge-assist,web,u_67ef23,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,176
s_924e0f76f4,2026-09-24T15:00:49Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,4,455
s_3673de771a,2026-09-24T15:21:40Z,forge-assist,cli,u_44fa56,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,163
s_de9236acc9,2026-09-24T15:24:11Z,forge-assist,web,u_080217,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,181
s_799b89cf87,2026-09-24T15:34:54Z,forge-assist,web,u_058c35,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,6,575
s_8e4776e6a8,2026-09-24T15:36:49Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,122
s_48336d8235,2026-09-24T15:46:39Z,forge-assist,ide-plugin,svc-ide-gw,u_e17dba,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,9,1285
s_b83a48ab70,2026-09-24T15:46:56Z,forge-assist,ide-plugin,svc-ide-gw,u_00c26a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,247
s_09577876bd,2026-09-24T15:56:13Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,542
s_722c27154e,2026-09-24T16:00:38Z,forge-assist,ide-plugin,svc-ide-gw,u_ea8c97,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,10,1097
s_59eae3ec77,2026-09-24T16:01:16Z,forge-assist,web,u_c0888c,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,616
s_cf5f11102d,2026-09-24T16:01:16Z,forge-assist,web,u_0c4973,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,240
s_c8c52bc048,2026-09-24T16:05:17Z,forge-assist,cli,u_704264,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,107
s_14eaf67566,2026-09-24T16:08:53Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,30
s_45c76764d7,2026-09-24T16:17:51Z,forge-assist,ide-plugin,svc-ide-gw,u_00c26a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,10,661
s_2d7e7a75c9,2026-09-24T16:17:59Z,forge-assist,ide-plugin,svc-ide-gw,u_964d33,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,6,247
s_65c145dff2,2026-09-24T16:22:58Z,forge-assist,web,u_f5c4d9,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,114
s_3376667038,2026-09-24T16:24:15Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,276
s_3ddc2bd963,2026-09-24T16:28:29Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,380
s_c6871ec4fe,2026-09-24T16:36:38Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,503
s_c933d1bb6f,2026-09-24T16:39:07Z,forge-assist,ide-plugin,svc-ide-gw,u_0775fc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,205
s_4b39e7f94d,2026-09-24T16:39:48Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,177
s_4d3c705697,2026-09-24T16:40:42Z,forge-assist,web,u_080217,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,24,967
s_e99018524c,2026-09-24T16:42:31Z,forge-assist,ide-plugin,svc-ide-gw,u_ff4413,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,6,1389
s_3b93145b23,2026-09-24T16:43:29Z,forge-assist,ide-plugin,svc-ide-gw,u_77bf57,canary-rc2,atlas9-b3rc2,955cad1ec5a8,26,44,2748
s_dd85b02a32,2026-09-24T16:43:43Z,forge-assist,web,u_1c6911,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,52
s_f1791ea6ee,2026-09-24T16:57:10Z,forge-assist,cli,u_42ddb8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,190
s_cc440fda04,2026-09-24T17:15:22Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,69
s_ca6579b318,2026-09-24T17:16:13Z,forge-assist,ide-plugin,svc-ide-gw,u_0c4973,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,3,430
s_399bc65516,2026-09-24T17:25:39Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,287
s_0a2a683fc8,2026-09-24T17:27:50Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,263
s_59069f8467,2026-09-24T17:27:53Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,223
s_44b6ba2167,2026-09-24T17:31:12Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,7,472
s_7d098565f9,2026-09-24T17:32:47Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,8,242
s_b05275bfb6,2026-09-24T17:40:12Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,19,833
s_7d06e1cbd9,2026-09-24T17:56:58Z,forge-assist,ide-plugin,svc-ide-gw,u_964d33,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,1,82
s_ba8074f54b,2026-09-24T18:13:48Z,forge-assist,web,u_0e9fac,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,51
s_888c99e909,2026-09-24T18:16:33Z,forge-assist,web,u_be0dfa,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,470
s_4dbb4651bc,2026-09-24T18:19:14Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,148
s_0f007ad820,2026-09-24T18:42:21Z,forge-assist,ide-plugin,svc-ide-gw,u_364c25,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,12,793
s_3e0609ef43,2026-09-24T18:44:22Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,578
s_98f1bd2bd1,2026-09-24T19:05:16Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,9,598
s_13a85bc6f8,2026-09-24T19:06:27Z,forge-assist,cli,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,126
s_2dca4988f3,2026-09-24T19:16:38Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,8,480
s_0ee9e81d32,2026-09-24T20:05:15Z,forge-assist,web,u_968c81,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,14,853
s_0279e77c20,2026-09-24T20:30:49Z,forge-assist,ide-plugin,svc-ide-gw,u_2e29a2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,7,453
s_d806664461,2026-09-24T20:46:18Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,85
s_92dfa6fe13,2026-09-24T21:07:20Z,forge-assist,ide-plugin,svc-ide-gw,u_415472,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,79
s_c6a3b6883f,2026-09-24T23:54:00Z,forge-assist,web,u_2e29a2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,84
s_d7e1f9de5f,2026-09-25T05:12:17Z,forge-assist,ide-plugin,svc-ide-gw,u_556c3b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,266
s_1af14c4b0d,2026-09-25T06:46:20Z,forge-assist,ide-plugin,svc-ide-gw,u_a5c4c4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,14,996
s_79a4f7e45f,2026-09-25T07:13:25Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,19,47,1991
s_bfa5c29ebc,2026-09-25T07:13:33Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,117
s_c9533302de,2026-09-25T07:16:03Z,forge-assist,web,u_6d5c46,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,15,9,923
s_d047ca47b9,2026-09-25T07:29:52Z,forge-assist,web,u_5c6d13,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,279
s_fcb8cd7b41,2026-09-25T07:42:35Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,15,906
s_92e631c1ea,2026-09-25T08:00:36Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,20,325
s_fd37324ca2,2026-09-25T08:00:58Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,4,832
s_24d25c928e,2026-09-25T08:04:13Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,248
s_0d02e73ee0,2026-09-25T08:12:58Z,forge-assist,web,u_97767c,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,141
s_bdba8d3935,2026-09-25T08:45:40Z,forge-assist,web,u_67ef23,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,143
s_52b600171c,2026-09-25T08:48:32Z,forge-assist,ide-plugin,svc-ide-gw,u_0159e8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,134
s_03287bd727,2026-09-25T09:04:27Z,forge-assist,ide-plugin,svc-ide-gw,u_e9056e,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,107
s_aec165d3ce,2026-09-25T09:10:21Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,15,1180
s_1eb3a740c0,2026-09-25T09:15:37Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,6,695
s_92a5715777,2026-09-25T09:21:36Z,forge-assist,ide-plugin,svc-ide-gw,u_0c4973,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,19,1087
s_f65bb1722f,2026-09-25T09:28:18Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,77
s_9769a8c787,2026-09-25T09:35:29Z,forge-assist,ide-plugin,svc-ide-gw,u_77bf57,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,8,350
s_99cbfcf03d,2026-09-25T09:50:01Z,forge-assist,ide-plugin,svc-ide-gw,u_415472,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,247
s_b4841ae272,2026-09-25T09:58:17Z,forge-assist,ide-plugin,svc-ide-gw,u_0e9fac,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,96
s_be70a3743c,2026-09-25T10:02:17Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,77
s_09d2db8b5c,2026-09-25T10:10:44Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,95
s_0b33ae63c2,2026-09-25T10:28:40Z,forge-assist,ide-plugin,svc-ide-gw,u_1c6911,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,14,610
s_c8e5ed2ce9,2026-09-25T10:36:00Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,12,480
s_d426f91b7f,2026-09-25T10:49:46Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,194
s_b17e178bc4,2026-09-25T10:55:06Z,forge-assist,web,u_556c3b,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,10,513
s_3d678f32e2,2026-09-25T11:14:34Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,5,441
s_56e0af3db5,2026-09-25T11:18:25Z,forge-assist,ide-plugin,svc-ide-gw,u_0159e8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,196
s_c9a0a9fec3,2026-09-25T11:24:14Z,forge-assist,ide-plugin,svc-ide-gw,u_c0888c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,1,161
s_4f17f9b070,2026-09-25T11:24:32Z,forge-assist,ide-plugin,svc-ide-gw,u_debded,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,10,848
s_42eac11224,2026-09-25T11:24:41Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,10,386
s_60f9b0d284,2026-09-25T11:25:52Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,10,940
s_c21dea7fd6,2026-09-25T11:25:53Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,4,416
s_d339d01f3a,2026-09-25T11:30:12Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,241
s_39b92efaf2,2026-09-25T11:31:10Z,forge-assist,web,u_42ddb8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,167
s_75042c97d6,2026-09-25T11:39:48Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,9,290
s_ea62902836,2026-09-25T11:48:12Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,86
s_62de0726ed,2026-09-25T11:54:25Z,forge-assist,ide-plugin,svc-ide-gw,u_a5c4c4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,105
s_db3a50f934,2026-09-25T11:59:52Z,forge-assist,web,u_7cbee3,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,365
s_a98bb99de2,2026-09-25T12:09:08Z,forge-assist,web,u_556c3b,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,3,417
s_04cceed706,2026-09-25T12:09:54Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,15,711
s_132cb0cba3,2026-09-25T12:12:42Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,249
s_e9fec75cd5,2026-09-25T12:13:11Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,9,802
s_ab62a987bb,2026-09-25T12:13:36Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,3,874
s_d83f664b26,2026-09-25T12:13:52Z,forge-assist,web,u_cdacdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,130
s_b7f6339967,2026-09-25T12:13:57Z,forge-assist,ide-plugin,svc-ide-gw,u_7afb50,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,12,195
s_317eb1d1ff,2026-09-25T12:16:11Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,5,531
s_7ea6658380,2026-09-25T12:16:36Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,187
s_63565cc68f,2026-09-25T12:20:11Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,105
s_8afe2c8494,2026-09-25T12:20:42Z,forge-assist,ide-plugin,svc-ide-gw,u_a65d82,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,157
s_741f979097,2026-09-25T12:23:10Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,11,563
s_050811a507,2026-09-25T12:24:55Z,forge-assist,ide-plugin,svc-ide-gw,u_86e60a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,17,463
s_085717df8e,2026-09-25T12:26:03Z,forge-assist,web,u_b884c0,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,121
s_2f9b048ae0,2026-09-25T12:28:32Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,4,125
s_f7d5a73413,2026-09-25T12:31:01Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,484
s_7a4d8e82e9,2026-09-25T12:31:45Z,forge-assist,web,u_f6914a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,28,492
s_31924adda0,2026-09-25T12:32:10Z,forge-assist,ide-plugin,svc-ide-gw,u_67e9e5,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,215
s_ad0f9b60b7,2026-09-25T12:33:36Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,8,444
s_a28a560fb1,2026-09-25T12:35:18Z,forge-assist,web,u_bd0ce5,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,14,825
s_c17ca2c844,2026-09-25T12:40:10Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,78
s_70ea7b2892,2026-09-25T12:40:49Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,276
s_f152ef8dd3,2026-09-25T12:41:07Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,4,832
s_9ad4531a59,2026-09-25T12:43:33Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,2,465
s_602bb48820,2026-09-25T12:47:43Z,forge-assist,ide-plugin,svc-ide-gw,u_a5c4c4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,4,719
s_8eb5aa7a6c,2026-09-25T12:48:24Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,2,368
s_bcdc07f27b,2026-09-25T12:52:24Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,331
s_49a62a0e96,2026-09-25T12:56:03Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,47
s_d30f10a137,2026-09-25T13:01:22Z,forge-assist,web,u_67ef23,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,100
s_95fe3ad4a3,2026-09-25T13:01:31Z,forge-assist,ide-plugin,svc-ide-gw,u_c74388,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,109
s_4cbfbd0261,2026-09-25T13:03:19Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,103
s_e80124d741,2026-09-25T13:29:42Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,107
s_99421a70a4,2026-09-25T13:39:01Z,forge-assist,web,u_704264,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,3,241
s_e4bf58624f,2026-09-25T13:45:33Z,forge-assist,web,u_6e5326,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,12,386
s_0d1aa56d17,2026-09-25T13:45:56Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,237
s_3dc6c13869,2026-09-25T13:49:07Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,181
s_01963faf75,2026-09-25T13:55:19Z,forge-assist,ide-plugin,svc-ide-gw,u_e17dba,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,9,225
s_e3f596e4ba,2026-09-25T14:00:31Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,11,231
s_560b62e194,2026-09-25T14:07:08Z,forge-assist,ide-plugin,svc-ide-gw,u_00c26a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,4,1227
s_5f5d7c4b9b,2026-09-25T14:08:17Z,forge-assist,ide-plugin,svc-ide-gw,u_cf99ee,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,4,1123
s_f4f7952436,2026-09-25T14:11:49Z,forge-assist,web,u_ee1daa,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,231
s_285a8a877e,2026-09-25T14:14:53Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,12,390
s_f51b0c5ba6,2026-09-25T14:19:54Z,forge-assist,ide-plugin,svc-ide-gw,u_6e5326,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,14,547
s_af35eff046,2026-09-25T14:34:58Z,forge-assist,web,u_c74388,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,238
s_855d1d676d,2026-09-25T14:37:40Z,forge-assist,ide-plugin,svc-ide-gw,u_058c35,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,20,822
s_ca548d52cd,2026-09-25T14:44:39Z,forge-assist,ide-plugin,svc-ide-gw,u_debded,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,20,749
s_1d605de8e7,2026-09-25T14:47:34Z,forge-assist,ide-plugin,svc-ide-gw,u_364c25,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,10,334
s_ebadce4b91,2026-09-25T14:47:39Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,9,670
s_ce88a0d736,2026-09-25T14:51:27Z,forge-assist,web,u_1c6911,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,17,15,2328
s_50bea581d1,2026-09-25T14:54:04Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,378
s_06c4970971,2026-09-25T14:58:16Z,forge-assist,web,u_67ef23,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,3,632
s_2bb7654c83,2026-09-25T15:00:40Z,forge-assist,ide-plugin,svc-ide-gw,u_e1835d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,9,685
s_96d0bd240b,2026-09-25T15:03:43Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,549
s_f9a9ffc685,2026-09-25T15:06:04Z,forge-assist,web,u_6e5326,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,12,784
s_046c2ef3a1,2026-09-25T15:18:51Z,forge-assist,web,u_6d5c46,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,22,24,2383
s_e61e682d7a,2026-09-25T15:19:50Z,forge-assist,web,u_9b1e64,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,5,1611
s_fb61ab9c48,2026-09-25T15:30:10Z,forge-assist,web,u_1c6911,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,337
s_5de8c7e2b4,2026-09-25T15:32:36Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,9,647
s_9bb1e2d1ad,2026-09-25T15:33:35Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,3,213
s_c64b32c0a9,2026-09-25T15:37:02Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,208
s_91f6d3514c,2026-09-25T15:38:17Z,forge-assist,ide-plugin,svc-ide-gw,u_00c26a,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,114
s_072e6cb5d3,2026-09-25T15:39:07Z,forge-assist,web,u_0e1c8f,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,2,214
s_368264edca,2026-09-25T15:39:40Z,forge-assist,web,u_4c4ff3,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,20,705
s_d50abb481e,2026-09-25T15:43:45Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,4,709
s_123c3e9867,2026-09-25T15:47:12Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,69
s_79c4cc392c,2026-09-25T15:53:12Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,152
s_dff59cb2cf,2026-09-25T15:55:54Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,10,714
s_6f05fe4ade,2026-09-25T15:56:29Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,9,462
s_0d6d02910d,2026-09-25T15:58:12Z,forge-assist,web,u_0e9fac,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,5,304
s_7add5ce804,2026-09-25T16:04:28Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,9,384
s_227346a3ee,2026-09-25T16:05:51Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,147
s_161d8eb358,2026-09-25T16:08:51Z,forge-assist,ide-plugin,svc-ide-gw,u_3be4be,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,109
s_5c649b979a,2026-09-25T16:11:29Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,8,152
s_9b59e820ca,2026-09-25T16:14:19Z,forge-assist,web,u_b99b9b,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,350
s_25506c82d5,2026-09-25T16:14:26Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,4,416
s_00b4db1af2,2026-09-25T16:17:34Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,195
s_18bd91f76e,2026-09-25T16:17:36Z,forge-assist,ide-plugin,svc-ide-gw,u_556c3b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,13,595
s_ce93b403a3,2026-09-25T16:18:34Z,forge-assist,web,u_c1bb47,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,14,34,672
s_f41c814c3f,2026-09-25T16:25:08Z,forge-assist,web,u_ea8c97,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,30,12,3343
s_396e25e531,2026-09-25T16:35:32Z,forge-assist,ide-plugin,svc-ide-gw,u_44fa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,5,294
s_a69007e4af,2026-09-25T16:38:29Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,177
s_ccf48d2b2a,2026-09-25T16:41:02Z,forge-assist,ide-plugin,svc-ide-gw,u_adaa56,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,25,691
s_0aabae1b00,2026-09-25T16:46:36Z,forge-assist,web,u_53d4a3,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,322
s_c366367e6d,2026-09-25T16:47:58Z,forge-assist,ide-plugin,svc-ide-gw,u_415472,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,0,72
s_c123a2c719,2026-09-25T16:49:58Z,forge-assist,web,u_0775fc,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,240
s_dc4e1751a8,2026-09-25T16:50:57Z,forge-assist,ide-plugin,svc-ide-gw,u_c67ee9,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,120
s_f64098ab34,2026-09-25T16:55:02Z,forge-assist,ide-plugin,svc-ide-gw,u_0e1c8f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,9,449
s_c2669ed76b,2026-09-25T16:57:03Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,35,54,1216
s_df8c76ab7e,2026-09-25T17:02:12Z,forge-assist,ide-plugin,svc-ide-gw,u_5297e1,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,279
s_730f82c197,2026-09-25T17:02:57Z,forge-assist,web,u_556c3b,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,173
s_96dfe5cf20,2026-09-25T17:04:42Z,forge-assist,ide-plugin,svc-ide-gw,u_be0dfa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,1,416
s_927c056469,2026-09-25T17:05:32Z,forge-assist,ide-plugin,svc-ide-gw,u_67e9e5,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,372
s_b194135e96,2026-09-25T17:10:03Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,4,238
s_75c3712be5,2026-09-25T17:12:29Z,forge-assist,cli,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,21,26,2453
s_c2ea5f0848,2026-09-25T17:32:06Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,12,834
s_cb1f188842,2026-09-25T17:34:10Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,1,220
s_5f451ac1ef,2026-09-25T17:37:45Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,12,643
s_62cc39bebd,2026-09-25T17:45:15Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,25
s_2bafa1b275,2026-09-25T17:45:26Z,forge-assist,web,u_c0888c,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,150
s_7076fcdd49,2026-09-25T18:08:22Z,forge-assist,ide-plugin,svc-ide-gw,u_e17dba,canary-rc2,atlas9-b3rc2,955cad1ec5a8,13,8,1814
s_b890564e9a,2026-09-25T18:44:22Z,forge-assist,ide-plugin,svc-ide-gw,u_be0dfa,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,273
s_f9abbd3d78,2026-09-25T19:07:24Z,forge-assist,ide-plugin,svc-ide-gw,u_0f76fb,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,4,361
s_3c5899913d,2026-09-25T19:23:37Z,forge-assist,ide-plugin,svc-ide-gw,u_3d0d59,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,1,135
s_b1fc9ee2f3,2026-09-25T20:14:39Z,forge-assist,web,u_0dfbdd,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,22,48,1424
s_8cc16326e1,2026-09-25T21:05:56Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,5,620
s_47f3dad7bf,2026-09-25T22:08:43Z,forge-assist,ide-plugin,svc-ide-gw,u_ba9dab,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,121
s_c21fba6261,2026-09-25T23:04:15Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,1,230
s_f905bb564f,2026-09-26T04:25:26Z,forge-assist,web,u_7afb50,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,449
s_0c008fd15f,2026-09-26T08:31:11Z,forge-assist,ide-plugin,svc-ide-gw,u_2e29a2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,10,24,456
s_7c2ec180f9,2026-09-26T08:31:19Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,canary-rc2,atlas9-b3rc2,955cad1ec5a8,33,35,2248
s_d8898a184b,2026-09-26T09:18:02Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,11,23,1500
s_f6d596f635,2026-09-26T09:48:40Z,forge-assist,web,u_803ec8,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,4,500
s_ee2d82e926,2026-09-26T10:19:40Z,forge-assist,web,u_86e60a,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,9,455
s_f6b9b9da37,2026-09-26T10:19:44Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,11,979
s_7d78088b28,2026-09-26T11:58:55Z,forge-assist,web,u_5216d2,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,6,106
s_ce03fbd778,2026-09-26T12:09:25Z,forge-assist,web,u_c74388,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,684
s_3b0d9b8d30,2026-09-26T12:21:16Z,forge-assist,web,u_968c81,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,218
s_d50928a0ed,2026-09-26T12:41:22Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,17,601
s_a921b6647d,2026-09-26T14:15:53Z,forge-assist,web,u_be0dfa,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,268
s_f0d1bdd198,2026-09-26T14:34:05Z,forge-assist,ide-plugin,svc-ide-gw,u_c08769,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,247
s_52dee12353,2026-09-26T14:54:08Z,forge-assist,ide-plugin,svc-ide-gw,u_b09a11,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,49
s_2536504cad,2026-09-26T15:49:12Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,canary-rc2,atlas9-b3rc2,955cad1ec5a8,12,14,616
s_f350b4e356,2026-09-26T16:02:32Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,4,145
s_204ae8e384,2026-09-26T16:20:51Z,forge-assist,ide-plugin,svc-ide-gw,u_c1bb47,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,351
s_2ce87cf94a,2026-09-26T18:22:40Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,6,5,784
s_01758bddf5,2026-09-27T09:02:54Z,forge-assist,ide-plugin,svc-ide-gw,u_dd3c34,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,9,101
s_ef61c3bc01,2026-09-27T09:37:38Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,16,34,431
s_cf3cf6178d,2026-09-27T09:57:37Z,forge-assist,ide-plugin,svc-ide-gw,u_c67ee9,canary-rc2,atlas9-b3rc2,955cad1ec5a8,8,11,344
s_d3f2883ba2,2026-09-27T10:10:38Z,forge-assist,web,u_ba9dab,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,8,602
s_10d519ab7c,2026-09-27T10:14:29Z,forge-assist,ide-plugin,svc-ide-gw,u_9b1e64,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,6,124
s_9acc3f5067,2026-09-27T11:24:56Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,1,106
s_0819a4a49c,2026-09-27T11:44:47Z,forge-assist,web,u_44fa56,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,380
s_452cdcf0d8,2026-09-27T12:01:52Z,forge-assist,web,u_67ef23,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,137
s_94d7fb27aa,2026-09-27T12:05:16Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,canary-rc2,atlas9-b3rc2,955cad1ec5a8,18,29,2236
s_bc29de31ed,2026-09-27T12:21:04Z,forge-assist,ide-plugin,svc-ide-gw,u_c0888c,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,11,478
s_059c661dce,2026-09-27T13:04:40Z,forge-assist,web,u_4fbeb4,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,7,135
s_6d30b2cf2c,2026-09-27T13:20:45Z,forge-assist,ide-plugin,svc-ide-gw,u_ae8b37,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,8,538
s_c440e85dfa,2026-09-27T13:23:11Z,forge-assist,ide-plugin,svc-ide-gw,u_3fa571,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,7,464
s_d7407bf68d,2026-09-27T13:56:40Z,forge-assist,ide-plugin,svc-ide-gw,u_b99b9b,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,1,206
s_e551e3d4e3,2026-09-27T14:43:40Z,forge-assist,ide-plugin,svc-ide-gw,u_bd0ce5,canary-rc2,atlas9-b3rc2,955cad1ec5a8,9,10,706
s_80dfabc0a2,2026-09-27T15:30:05Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,3,441
s_675fddc7bb,2026-09-27T15:51:28Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,canary-rc2,atlas9-b3rc2,955cad1ec5a8,17,36,464
s_21ea90f643,2026-09-27T16:02:39Z,forge-assist,ide-plugin,svc-ide-gw,u_968c81,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,7,218
s_d7831a2ee5,2026-09-27T16:49:20Z,forge-assist,ide-plugin,svc-ide-gw,u_704264,canary-rc2,atlas9-b3rc2,955cad1ec5a8,4,2,506
s_bcba4873b0,2026-09-27T20:31:46Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,3,326

==== telemetry/sessions_sample.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_6b0acfe76f,2026-08-31T08:04:14Z,forge-assist,ide-plugin,svc-ide-gw,u_0a968c,default,atlas9-b1,62a4cc9e8a7f,4,5,365
s_1f6f068338,2026-08-31T10:38:48Z,triage-bot,web,u_cb0775,-,default,atlas9-b1,62a4cc9e8a7f,2,4,182
s_65b2d9ffe4,2026-08-31T11:30:47Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,3,2,184
s_898c105ce9,2026-08-31T13:04:21Z,support-agent,ide-plugin,svc-ide-gw,u_1216a4,default,atlas9-b1,62a4cc9e8a7f,4,3,552
s_67fc8c6024,2026-08-31T18:55:44Z,triage-bot,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,8,3,407
s_df2602e4e5,2026-08-31T19:05:58Z,triage-bot,web,u_4fbeb4,-,default,atlas9-b1,62a4cc9e8a7f,3,3,386
s_1efd9e042c,2026-08-31T19:11:02Z,support-agent,web,u_6275c6,-,default,atlas9-b1,62a4cc9e8a7f,9,21,677
s_bc18924aad,2026-09-01T08:20:53Z,docs-writer,web,u_ead64c,-,default,scribe5-b2,ccd841f1bfcf,6,13,415
s_9bf6c2d776,2026-09-01T08:27:17Z,docs-writer,web,u_5216d2,-,default,scribe5-b2,ccd841f1bfcf,2,2,195
s_f923685e1a,2026-09-01T09:06:42Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,default,atlas9-b1,62a4cc9e8a7f,1,2,113
s_db314e2ab5,2026-09-01T09:08:34Z,sandbox-x,web,u_9b1e64,-,default,atlas9-b1,62a4cc9e8a7f,13,12,1700
s_17c4cc9a8d,2026-09-01T09:47:21Z,forge-assist,ide-plugin,svc-ide-gw,u_0e1c8f,default,atlas9-b1,62a4cc9e8a7f,2,0,177
s_a290cc692e,2026-09-01T10:19:39Z,forge-assist,ide-plugin,svc-ide-gw,u_c67ee9,default,atlas9-b1,62a4cc9e8a7f,7,16,531
s_1eaa59b244,2026-09-01T11:52:19Z,forge-assist,ide-plugin,svc-ide-gw,u_53d4a3,default,atlas9-b1,62a4cc9e8a7f,6,11,503
s_56eecb76e8,2026-09-01T12:25:18Z,sandbox-x,web,u_964d33,-,default,atlas9-b1,62a4cc9e8a7f,1,1,53
s_72799caaa6,2026-09-01T12:41:51Z,support-agent,web,u_543687,-,default,atlas9-b1,62a4cc9e8a7f,9,7,1045
s_7a2107e214,2026-09-01T18:08:31Z,nb-agent-research,web,u_225106,-,default,atlas9-b2,b2c10bd66081,7,12,576
s_4ac86d3c47,2026-09-02T06:06:47Z,support-agent,web,u_53d4a3,-,default,atlas9-b1,62a4cc9e8a7f,6,10,722
s_3e609faf68,2026-09-02T11:13:22Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,10,3,979
s_30aa7b8254,2026-09-02T11:25:05Z,procure-analyst,web,u_a980a7,-,default,procure9-r4,69d4cfdb5e81,8,12,830
s_0e9bfee5a4,2026-09-02T11:36:22Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,default,atlas9-b1,62a4cc9e8a7f,3,4,166
s_530ea2e82e,2026-09-02T12:58:02Z,support-agent,web,u_ea8c97,-,default,atlas9-b1,62a4cc9e8a7f,4,9,419
s_aaa13d4254,2026-09-02T13:13:43Z,triage-bot,web,u_ddabd2,-,canary-b2,atlas9-b2,b2c10bd66081,5,8,320
s_a73e0e728a,2026-09-02T13:50:04Z,nb-agent-research,web,u_546e3a,-,default,atlas9-b2,b2c10bd66081,24,58,3030
s_b9575fd682,2026-09-03T08:33:26Z,forge-assist,ide-plugin,svc-ide-gw,u_1c6911,default,atlas9-b1,62a4cc9e8a7f,3,1,90
s_bf3b69bec5,2026-09-03T10:49:20Z,triage-bot,web,u_7685e1,-,canary-b2,atlas9-b2,b2c10bd66081,2,3,79
s_8b4e9332b4,2026-09-03T12:41:59Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,10,11,952
s_a426fd3d02,2026-09-03T13:31:28Z,forge-assist,ide-plugin,svc-ide-gw,u_42ddb8,default,atlas9-b1,62a4cc9e8a7f,9,3,314
s_5769d3920d,2026-09-03T13:52:19Z,forge-assist,web,u_704264,-,default,atlas9-b1,62a4cc9e8a7f,1,1,82
s_73f2a640f1,2026-09-03T13:58:27Z,forge-assist,ide-plugin,svc-ide-gw,u_364c25,default,atlas9-b1,62a4cc9e8a7f,2,3,171
s_471a81854f,2026-09-03T14:05:10Z,docs-writer,web,u_803ec8,-,default,scribe5-b2,ccd841f1bfcf,5,2,308
s_c37163cea1,2026-09-03T14:26:31Z,forge-assist,web,u_364c25,-,default,atlas9-b1,62a4cc9e8a7f,19,31,2386
s_21f4b3b0f5,2026-09-03T14:32:33Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,default,atlas9-b1,62a4cc9e8a7f,8,11,715
s_51770562ba,2026-09-03T16:55:40Z,forge-assist,ide-plugin,svc-ide-gw,u_5297e1,default,atlas9-b1,62a4cc9e8a7f,4,6,130
s_5a3f892531,2026-09-03T17:31:44Z,support-agent,web,u_704264,-,default,atlas9-b1,62a4cc9e8a7f,5,10,518
s_47eaae086c,2026-09-03T18:33:40Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b1,62a4cc9e8a7f,5,5,600
s_0ef6ff98e2,2026-09-04T07:11:48Z,triage-bot,ide-plugin,svc-ide-gw,u_93902b,default,atlas9-b1,62a4cc9e8a7f,2,2,87
s_5435876d17,2026-09-04T09:51:52Z,triage-bot,ide-plugin,svc-ide-gw,u_8d3a33,canary-b2,atlas9-b2,b2c10bd66081,7,16,546
s_e05dada440,2026-09-04T09:55:59Z,support-agent,web,u_f133db,-,default,atlas9-b1,62a4cc9e8a7f,3,4,82
s_63c00b9f7b,2026-09-04T11:10:10Z,forge-assist,web,u_00c26a,-,default,atlas9-b1,62a4cc9e8a7f,3,4,122
s_c4b488475a,2026-09-04T11:23:16Z,forge-assist,ide-plugin,svc-ide-gw,u_4addcc,default,atlas9-b1,62a4cc9e8a7f,1,1,72
s_57810dd12c,2026-09-04T12:38:33Z,forge-assist,ide-plugin,svc-ide-gw,u_9b5cf0,default,atlas9-b1,62a4cc9e8a7f,17,36,1172
s_ea1f619afb,2026-09-04T12:53:47Z,nb-agent-research,web,u_ff4413,-,default,atlas9-b2,b2c10bd66081,9,17,324
s_0e051c0a97,2026-09-04T13:30:24Z,nb-agent-research,web,u_225106,-,default,atlas9-b2,b2c10bd66081,7,9,725
s_287d52aff4,2026-09-04T13:33:50Z,forge-assist,ide-plugin,svc-ide-gw,u_364c25,default,atlas9-b1,62a4cc9e8a7f,4,8,286
s_1fa8fa842f,2026-09-04T14:19:48Z,forge-assist,cli,u_5216d2,-,default,atlas9-b1,62a4cc9e8a7f,2,1,132
s_430fa93557,2026-09-04T15:40:26Z,sandbox-x,cli,u_be0dfa,-,default,atlas9-b1,62a4cc9e8a7f,5,9,486
s_7e270884a9,2026-09-04T16:08:00Z,forge-assist,web,u_67ef23,-,default,atlas9-b1,62a4cc9e8a7f,8,2,625
s_56bb86595e,2026-09-04T16:35:11Z,nb-agent-research,web,u_eccfff,-,default,atlas9-b2,b2c10bd66081,4,2,441
s_c42d864c89,2026-09-04T16:59:49Z,procure-analyst,web,u_24cc7e,-,default,procure9-r4,69d4cfdb5e81,5,1,340
s_e143ce9cf8,2026-09-04T17:13:05Z,triage-bot,web,u_3d0d59,-,canary-b2,atlas9-b2,b2c10bd66081,1,1,63
s_2677a1907f,2026-09-04T17:19:54Z,support-agent,web,u_4fbeb4,-,canary-b2,atlas9-b2,b2c10bd66081,8,17,418
s_355c44f1cf,2026-09-07T11:15:50Z,docs-writer,web,u_ead64c,-,default,scribe5-b2,ccd841f1bfcf,2,1,133
s_0a25c528fa,2026-09-07T11:22:58Z,triage-bot,ide-plugin,svc-ide-gw,u_93902b,default,atlas9-b1,62a4cc9e8a7f,3,2,206
s_915e205e70,2026-09-07T11:34:27Z,triage-bot,web,u_7afb50,-,default,atlas9-b1,62a4cc9e8a7f,4,1,212
s_36c86bc671,2026-09-07T14:05:49Z,forge-assist,cli,u_ed5f7f,-,default,atlas9-b1,62a4cc9e8a7f,7,10,583
s_044fce7c0d,2026-09-07T14:32:15Z,forge-assist,ide-plugin,svc-ide-gw,u_e17dba,default,atlas9-b1,62a4cc9e8a7f,3,3,349
s_2d7b6df549,2026-09-07T15:08:29Z,forge-assist,ide-plugin,svc-ide-gw,u_ae8b37,default,atlas9-b1,62a4cc9e8a7f,6,8,535
s_942c62e379,2026-09-07T15:46:26Z,docs-writer,web,u_53d4a3,-,default,scribe5-b2,ccd841f1bfcf,1,0,39
s_3c4bc5a87f,2026-09-07T17:10:23Z,forge-assist,web,u_5216d2,-,default,atlas9-b1,62a4cc9e8a7f,12,6,634
s_2b7f367a5b,2026-09-08T06:08:06Z,nb-agent-research,web,u_77bf57,-,default,atlas9-b2,b2c10bd66081,2,0,61
s_faee19baea,2026-09-08T10:21:29Z,docs-writer,web,u_2dcfb4,-,default,scribe5-b2,ccd841f1bfcf,3,0,180
s_d6022d2681,2026-09-08T12:49:23Z,forge-assist,ide-plugin,svc-ide-gw,u_ed5f7f,default,atlas9-b1,62a4cc9e8a7f,1,0,103
s_544c406cc9,2026-09-08T14:05:12Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,default,atlas9-b1,62a4cc9e8a7f,2,3,149
s_8c81d857e3,2026-09-08T14:08:48Z,forge-assist,ide-plugin,svc-ide-gw,u_ee1daa,default,atlas9-b1,62a4cc9e8a7f,6,3,645
s_94314e155f,2026-09-08T14:45:37Z,support-agent,web,u_30ad2a,-,default,atlas9-b1,62a4cc9e8a7f,10,24,912
s_31b324024f,2026-09-08T15:00:17Z,support-agent,web,u_30ad2a,-,default,atlas9-b1,62a4cc9e8a7f,2,4,216
s_68f9e32035,2026-09-08T16:57:01Z,forge-assist,ide-plugin,svc-ide-gw,u_c74388,default,atlas9-b1,62a4cc9e8a7f,6,12,653
s_1e4a0c372e,2026-09-08T18:43:16Z,procure-analyst,web,u_8858b7,-,default,procure9-r4,69d4cfdb5e81,1,2,30
s_3833edc57d,2026-09-09T07:27:24Z,triage-bot,web,u_cb0775,-,default,atlas9-b1,62a4cc9e8a7f,2,2,244
s_95354fe054,2026-09-09T08:49:15Z,triage-bot,web,u_4978f9,-,canary-b2,atlas9-b2,b2c10bd66081,8,5,673
s_a3f2068bf3,2026-09-09T10:20:15Z,forge-assist,web,u_e9056e,-,default,atlas9-b1,62a4cc9e8a7f,4,4,399
s_f92854a299,2026-09-09T12:41:47Z,forge-assist,ide-plugin,svc-ide-gw,u_b6b62f,default,atlas9-b1,62a4cc9e8a7f,2,0,54
s_1f07462f29,2026-09-09T13:48:41Z,support-agent,web,u_53d4a3,-,default,atlas9-b1,62a4cc9e8a7f,6,11,547
s_aba0401c4c,2026-09-09T14:17:07Z,forge-assist,ide-plugin,svc-ide-gw,u_ebb8f8,canary-b2,atlas9-b2,b2c10bd66081,12,8,1363
s_2982441a96,2026-09-09T14:56:15Z,support-agent,web,u_b572f4,-,default,atlas9-b1,62a4cc9e8a7f,7,16,267
s_6108eaec37,2026-09-09T15:16:35Z,triage-bot,web,u_ddabd2,-,canary-b2,atlas9-b2,b2c10bd66081,3,1,314
s_2417650d4f,2026-09-09T15:33:27Z,triage-bot,web,u_3d0d59,-,canary-b2,atlas9-b2,b2c10bd66081,3,7,76
s_e82ccb9777,2026-09-09T16:35:20Z,support-agent,web,u_1216a4,-,default,atlas9-b1,62a4cc9e8a7f,8,7,524
s_04de37ba26,2026-09-09T17:46:36Z,triage-bot,web,u_c67ee9,-,default,atlas9-b1,62a4cc9e8a7f,7,9,627
s_42275f34ed,2026-09-10T07:09:01Z,triage-bot,ide-plugin,svc-ide-gw,u_adaa56,default,atlas9-b1,62a4cc9e8a7f,4,9,468
s_d4115fa728,2026-09-10T11:45:37Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,default,atlas9-b1,62a4cc9e8a7f,5,10,524
s_acb6ae642c,2026-09-10T13:03:26Z,forge-assist,web,u_eccfff,-,default,atlas9-b1,62a4cc9e8a7f,3,1,400
s_5dc49ff034,2026-09-10T14:05:55Z,forge-assist,ide-plugin,svc-ide-gw,u_0e1c8f,default,atlas9-b1,62a4cc9e8a7f,13,23,987
s_e42bf27365,2026-09-10T14:25:34Z,forge-assist,ide-plugin,svc-ide-gw,u_0dfbdd,default,atlas9-b1,62a4cc9e8a7f,4,3,243
s_d3e16d3374,2026-09-11T10:42:22Z,sandbox-x,web,u_9b1e64,-,default,atlas9-b1,62a4cc9e8a7f,26,37,2640
s_52942679af,2026-09-11T10:50:13Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,default,atlas9-b1,62a4cc9e8a7f,8,11,440
s_444fdeee9a,2026-09-11T11:44:06Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b1,62a4cc9e8a7f,11,24,736
s_df5b0f9877,2026-09-11T12:39:14Z,forge-assist,ide-plugin,svc-ide-gw,u_77bf57,default,atlas9-b1,62a4cc9e8a7f,3,2,274
s_d0a22594b5,2026-09-11T13:26:42Z,triage-bot,web,u_4fbeb4,-,default,atlas9-b1,62a4cc9e8a7f,1,1,138
s_d63e3f1dfa,2026-09-11T14:03:19Z,support-agent,web,u_dcfde3,-,canary-b2,atlas9-b2,b2c10bd66081,7,3,460
s_f752c614b0,2026-09-11T15:21:14Z,procure-analyst,web,u_6fdab0,-,default,procure9-r4,69d4cfdb5e81,7,14,316
s_9fcbe52e03,2026-09-11T15:29:23Z,nb-agent-research,web,u_964d33,-,default,atlas9-b2,b2c10bd66081,2,2,161
s_67c576871b,2026-09-11T15:37:30Z,support-agent,web,u_6e5326,-,canary-b2,atlas9-b2,b2c10bd66081,4,8,412
s_95ea92fe57,2026-09-11T17:52:56Z,forge-assist,web,u_0a968c,-,default,atlas9-b1,62a4cc9e8a7f,4,5,377
s_e5319a8c6f,2026-09-11T17:58:37Z,docs-writer,ide-plugin,svc-ide-gw,u_bf25c1,canary-b3,scribe5-b3,c13541c07a38,3,1,119
s_b596e40490,2026-09-12T19:47:40Z,docs-writer,web,u_aa72ae,-,default,scribe5-b2,ccd841f1bfcf,5,11,354
s_b93020255b,2026-09-13T12:50:22Z,support-agent,web,u_1216a4,-,default,atlas9-b1,62a4cc9e8a7f,3,4,118
s_5bbeb0ed7f,2026-09-14T07:38:12Z,docs-writer,web,u_51da0b,-,canary-b3,scribe5-b3,c13541c07a38,5,9,655
s_0c14a312f0,2026-09-14T08:20:06Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,canary-b2,atlas9-b2,b2c10bd66081,9,13,315
s_cd42d72921,2026-09-14T09:36:22Z,procure-analyst,web,u_0a968c,-,default,procure9-r4,69d4cfdb5e81,1,0,93
s_8e652a1f71,2026-09-14T12:44:54Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,default,atlas9-b1,62a4cc9e8a7f,6,10,797
s_5b9d2e4631,2026-09-14T13:31:00Z,procure-analyst,web,u_0a968c,-,default,procure9-r4,69d4cfdb5e81,8,11,853
s_b701f8bdba,2026-09-14T15:35:52Z,docs-writer,web,u_2dcfb4,-,default,scribe5-b2,ccd841f1bfcf,6,4,170
s_05a8e85f01,2026-09-14T15:52:11Z,support-agent,web,u_ed5f7f,-,canary-b2,atlas9-b2,b2c10bd66081,5,10,341
s_8db1515b41,2026-09-14T19:41:50Z,triage-bot,web,u_964d33,-,canary-b2,atlas9-b2,b2c10bd66081,7,12,939
s_ff497c3a27,2026-09-14T20:50:34Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,default,atlas9-b1,62a4cc9e8a7f,1,1,107
s_19d427ced8,2026-09-15T06:29:35Z,nb-agent-research,web,u_debded,-,default,atlas9-b2,b2c10bd66081,7,13,833
s_f3016be9fc,2026-09-15T11:56:18Z,docs-writer,ide-plugin,svc-ide-gw,u_ead64c,default,scribe5-b2,ccd841f1bfcf,6,7,419
s_9e5de3e059,2026-09-15T12:14:50Z,support-agent,web,u_12829a,-,default,atlas9-b1,62a4cc9e8a7f,10,24,295
s_89b9705634,2026-09-15T12:22:27Z,nb-agent-research,web,u_225106,-,default,atlas9-b2,b2c10bd66081,7,15,585
s_304459d01f,2026-09-15T12:36:05Z,nb-agent-research,web,u_3eaf34,-,default,atlas9-b2,b2c10bd66081,7,14,646
s_c6f73cf0ff,2026-09-15T12:36:36Z,procure-analyst,web,u_532bb6,-,default,procure9-r4,69d4cfdb5e81,6,5,590
s_970972d0af,2026-09-15T13:22:47Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b1,62a4cc9e8a7f,8,6,655
s_b74b43a092,2026-09-15T13:36:53Z,forge-assist,web,u_dd3c34,-,default,atlas9-b1,62a4cc9e8a7f,3,3,387
s_cfa5ddeda9,2026-09-15T14:09:03Z,support-agent,web,u_a51eb7,-,default,atlas9-b1,62a4cc9e8a7f,8,3,1016
s_244c197237,2026-09-15T14:24:44Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,default,atlas9-b1,62a4cc9e8a7f,3,3,396
s_daabde3174,2026-09-16T10:07:09Z,procure-analyst,ide-plugin,svc-ide-gw,u_f6100a,default,procure9-r4,69d4cfdb5e81,4,2,290
s_8d92e164ca,2026-09-16T10:46:27Z,triage-bot,ide-plugin,svc-ide-gw,u_8858b7,default,atlas9-b1,62a4cc9e8a7f,8,4,371
s_2bd81eb4f7,2026-09-16T11:09:32Z,forge-assist,ide-plugin,svc-ide-gw,u_eccfff,default,atlas9-b1,62a4cc9e8a7f,8,14,383
s_15795477fb,2026-09-16T11:13:18Z,sandbox-x,web,u_9b1e64,-,default,atlas9-b1,62a4cc9e8a7f,5,5,364
s_52dd8d3400,2026-09-16T11:20:43Z,procure-analyst,web,u_8a9300,-,default,procure9-r4,69d4cfdb5e81,5,4,231
s_da0a5ba712,2026-09-16T11:25:16Z,docs-writer,ide-plugin,svc-ide-gw,u_824e07,canary-b3,scribe5-b3,c13541c07a38,5,1,420
s_e6f48ca7f2,2026-09-16T11:51:23Z,forge-assist,ide-plugin,svc-ide-gw,u_6d5c46,default,atlas9-b1,62a4cc9e8a7f,7,7,299
s_913ed4d79e,2026-09-16T12:37:53Z,forge-assist,web,u_ea8c97,-,default,atlas9-b1,62a4cc9e8a7f,3,5,202
s_095d0cdf9d,2026-09-16T12:39:24Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,default,atlas9-b1,62a4cc9e8a7f,1,1,131
s_6b761c3bca,2026-09-16T13:01:52Z,forge-assist,web,u_0e1c8f,-,default,atlas9-b1,62a4cc9e8a7f,8,10,587
s_613ff98d87,2026-09-16T13:58:09Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,5,8,165
s_1201fe72d4,2026-09-16T14:31:46Z,forge-assist,ide-plugin,svc-ide-gw,u_080217,default,atlas9-b1,62a4cc9e8a7f,10,15,994
s_9e51781a3a,2026-09-16T15:20:33Z,forge-assist,web,u_a65d82,-,default,atlas9-b1,62a4cc9e8a7f,14,9,834
s_c409bd4ee0,2026-09-16T15:41:13Z,forge-assist,ide-plugin,svc-ide-gw,u_f5c4d9,default,atlas9-b1,62a4cc9e8a7f,4,2,363
s_2bb08a6e76,2026-09-16T17:05:52Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,default,atlas9-b1,62a4cc9e8a7f,9,12,1238
s_b42594d8d7,2026-09-16T18:41:24Z,triage-bot,web,u_93902b,-,default,atlas9-b1,62a4cc9e8a7f,13,29,601
s_641c4f78c6,2026-09-17T08:33:41Z,procure-analyst,web,u_8a9300,-,default,procure9-r4,69d4cfdb5e81,5,5,256
s_a9229bba4e,2026-09-17T10:30:53Z,support-agent,ide-plugin,svc-ide-gw,u_704264,default,atlas9-b1,62a4cc9e8a7f,4,4,362
s_43ce8c3dca,2026-09-17T12:27:25Z,procure-analyst,web,u_d8e4fb,-,canary-r5,procure9-r5,664b065258ae,2,3,113
s_6b39717895,2026-09-17T14:25:15Z,forge-assist,ide-plugin,svc-ide-gw,u_742a97,default,atlas9-b1,62a4cc9e8a7f,6,14,689
s_5cf803f8ba,2026-09-17T14:36:56Z,forge-assist,ide-plugin,svc-ide-gw,u_ddd8e2,default,atlas9-b1,62a4cc9e8a7f,5,1,546
s_0cfbb47789,2026-09-17T14:48:41Z,nb-agent-research,web,u_77bf57,-,default,atlas9-b2,b2c10bd66081,8,10,774
s_360e968be2,2026-09-17T19:39:21Z,triage-bot,ide-plugin,svc-ide-gw,u_cb0775,default,atlas9-b1,62a4cc9e8a7f,23,25,1072
s_7eb74279c3,2026-09-18T11:55:05Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,default,atlas9-b1,62a4cc9e8a7f,1,1,40
s_11c35fe2ac,2026-09-18T17:15:41Z,support-agent,web,u_86e4b3,-,canary-b2,atlas9-b2,b2c10bd66081,5,6,351
s_8da781a1ad,2026-09-18T18:00:28Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,default,atlas9-b1,62a4cc9e8a7f,2,1,189
s_c79ee82576,2026-09-19T15:58:25Z,support-agent,web,u_6e5326,-,canary-b2,atlas9-b2,b2c10bd66081,3,4,84
s_1ea5e9b187,2026-09-20T10:54:36Z,nb-agent-research,web,u_77bf57,-,default,atlas9-b2,b2c10bd66081,2,4,265
s_14c83dd4e2,2026-09-21T10:41:37Z,support-agent,web,u_ee1daa,-,default,atlas9-b1,62a4cc9e8a7f,3,5,326
s_efdccced5a,2026-09-21T11:06:05Z,triage-bot,cli,u_7afb50,-,default,atlas9-b1,62a4cc9e8a7f,4,7,472
s_1e7ed76af4,2026-09-21T11:26:58Z,nb-agent-research,web,u_debded,-,default,atlas9-b3rc2,955cad1ec5a8,1,2,89
s_4e274564b4,2026-09-21T11:32:15Z,support-agent,web,u_12829a,-,default,atlas9-b1,62a4cc9e8a7f,3,5,113
s_c1bef437b8,2026-09-21T11:39:48Z,procure-analyst,web,u_0a968c,-,canary-r5,procure9-r5,664b065258ae,4,1,216
s_56f68fa381,2026-09-21T13:11:10Z,nb-agent-research,cli,u_225106,-,default,atlas9-b3rc2,955cad1ec5a8,7,9,424
s_e7ade46adf,2026-09-21T13:38:11Z,nb-agent-research,web,u_b884c0,-,default,atlas9-b3rc2,955cad1ec5a8,4,5,274
s_4eb90fae5b,2026-09-21T13:54:08Z,support-agent,web,u_1216a4,-,default,atlas9-b1,62a4cc9e8a7f,2,3,182
s_b06b0b317c,2026-09-21T14:05:57Z,triage-bot,web,u_b6b62f,-,default,atlas9-b1,62a4cc9e8a7f,2,2,85
s_1b4dfef42b,2026-09-21T14:43:00Z,support-agent,ide-plugin,svc-ide-gw,u_5cdd5c,default,atlas9-b1,62a4cc9e8a7f,1,0,38
s_d1d7fc76b1,2026-09-21T14:54:48Z,nb-agent-research,web,u_3389ea,-,default,atlas9-b3rc2,955cad1ec5a8,3,2,392
s_b8e51a37bc,2026-09-21T15:42:05Z,procure-analyst,web,u_0a968c,-,canary-r5,procure9-r5,664b065258ae,3,2,231
s_2198b3a9c6,2026-09-21T17:33:19Z,procure-analyst,web,u_5297e1,-,canary-r5,procure9-r5,664b065258ae,8,15,913
s_9dcdb3fcee,2026-09-22T09:50:23Z,procure-analyst,web,u_acbf81,-,canary-r5,procure9-r5,664b065258ae,9,14,448
s_049023b1ca,2026-09-22T10:45:51Z,support-agent,web,u_054e7b,-,default,atlas9-b1,62a4cc9e8a7f,2,1,138
s_60c30fe791,2026-09-22T11:03:33Z,triage-bot,web,u_8d3a33,-,default,atlas9-b1,62a4cc9e8a7f,5,9,658
s_86e1c7ab6a,2026-09-22T14:05:07Z,nb-agent-research,web,u_f64851,-,default,atlas9-b3rc2,955cad1ec5a8,3,3,112
s_963e10d0ed,2026-09-22T17:44:15Z,nb-agent-research,web,u_b884c0,-,default,atlas9-b3rc2,955cad1ec5a8,27,17,767
s_0af5350e49,2026-09-23T08:21:22Z,support-agent,web,u_ff4413,-,default,atlas9-b1,62a4cc9e8a7f,8,2,678
s_d7cf27e884,2026-09-23T15:41:25Z,procure-analyst,web,u_4c4ff3,-,default,procure9-r4,69d4cfdb5e81,2,2,198
s_e3e6fa9c00,2026-09-24T07:52:21Z,nb-agent-research,cli,u_546e3a,-,default,atlas9-b3rc2,955cad1ec5a8,13,21,1493
s_d1fcee9d5a,2026-09-24T13:06:02Z,support-agent,web,u_dcfde3,-,default,atlas9-b1,62a4cc9e8a7f,29,64,1245
s_c2d4fec696,2026-09-24T13:22:28Z,triage-bot,web,u_f64851,-,default,atlas9-b1,62a4cc9e8a7f,6,10,178
s_e11f336277,2026-09-24T15:32:19Z,procure-analyst,web,u_7afb50,-,default,procure9-r4,69d4cfdb5e81,10,10,941
s_c849515fa3,2026-09-24T16:34:18Z,nb-agent-research,web,u_ddabd2,-,default,atlas9-b3rc2,955cad1ec5a8,11,10,779
s_fc5e8d16c4,2026-09-24T16:58:29Z,support-agent,cli,u_ff4413,-,default,atlas9-b1,62a4cc9e8a7f,1,0,37
s_17560d6b03,2026-09-25T09:48:53Z,procure-analyst,web,u_0a968c,-,canary-r5,procure9-r5,664b065258ae,3,5,384
s_fed16be40c,2026-09-25T10:07:06Z,triage-bot,web,u_3d0d59,-,default,atlas9-b1,62a4cc9e8a7f,19,12,1141
s_772526b807,2026-09-25T11:05:19Z,sandbox-x,web,u_dd3c34,-,default,atlas9-b1,62a4cc9e8a7f,10,16,993
s_62cecb1cee,2026-09-25T12:27:19Z,support-agent,web,u_30ad2a,-,default,atlas9-b1,62a4cc9e8a7f,6,14,669
s_a59a0ad8c3,2026-09-25T15:01:47Z,procure-analyst,web,u_8a9300,-,default,procure9-r4,69d4cfdb5e81,10,20,963
s_0791fe790f,2026-09-25T15:12:15Z,docs-writer,web,u_1216a4,-,default,scribe5-b2,ccd841f1bfcf,5,6,379
s_42b4d69ccb,2026-09-25T15:48:25Z,support-agent,web,u_f133db,-,default,atlas9-b1,62a4cc9e8a7f,8,12,1011
s_77e8acf6e3,2026-09-25T16:20:50Z,docs-writer,web,u_808808,-,default,scribe5-b2,ccd841f1bfcf,8,10,291
s_a365dc02db,2026-09-25T19:24:26Z,nb-agent-research,web,u_debded,-,default,atlas9-b3rc2,955cad1ec5a8,3,6,343
s_1876dac655,2026-09-28T08:35:40Z,triage-bot,web,u_a1d93c,-,default,atlas9-b1,62a4cc9e8a7f,3,2,116
s_5b95b8954d,2026-09-28T10:54:23Z,nb-agent-research,web,u_b884c0,-,default,atlas9-b3rc2,955cad1ec5a8,1,0,42
s_27921ba61b,2026-09-28T12:57:21Z,support-agent,web,u_ae8b37,-,default,atlas9-b1,62a4cc9e8a7f,3,3,75
s_24fac41e5a,2026-09-28T13:47:32Z,support-agent,ide-plugin,svc-ide-gw,u_3a027d,default,atlas9-b1,62a4cc9e8a7f,4,6,182
s_06f994eb2a,2026-09-28T13:54:52Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,276
s_44c3332d87,2026-09-28T14:18:13Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,2,3,250
s_760b3d2365,2026-09-28T16:24:49Z,triage-bot,cli,u_8a9300,-,default,atlas9-b1,62a4cc9e8a7f,3,5,84
s_df16538625,2026-09-28T16:50:40Z,triage-bot,ide-plugin,svc-ide-gw,u_3d0d59,default,atlas9-b1,62a4cc9e8a7f,1,0,37
s_79036343da,2026-09-28T18:39:34Z,sandbox-x,web,u_7afb50,-,default,atlas9-b1,62a4cc9e8a7f,5,7,214
s_db698f7d48,2026-09-29T08:48:52Z,docs-writer,web,u_2dcfb4,-,default,scribe5-b2,ccd841f1bfcf,4,3,177
s_b87daf8be5,2026-09-29T09:18:27Z,forge-assist,web,u_b884c0,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,9,609
s_a9c16d51fb,2026-09-29T09:57:55Z,procure-analyst,web,u_d7c388,-,default,procure9-r5,664b065258ae,3,3,282
s_5b30446e15,2026-09-29T10:34:43Z,support-agent,ide-plugin,svc-ide-gw,u_5cdd5c,default,atlas9-b1,62a4cc9e8a7f,9,21,348
s_65ae7c62fc,2026-09-29T11:07:02Z,forge-assist,ide-plugin,svc-ide-gw,u_4fbeb4,canary-rc2,atlas9-b3rc2,955cad1ec5a8,21,35,1294
s_101fe46de6,2026-09-29T11:37:56Z,forge-assist,web,u_67ef23,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,5,375
s_eb36f7e336,2026-09-29T11:57:18Z,forge-assist,cli,u_e1835d,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,7,4,758
s_6d8cfe593e,2026-09-29T15:19:31Z,forge-assist,ide-plugin,svc-ide-gw,u_5c6d13,canary-rc2,atlas9-b3rc2,955cad1ec5a8,3,2,224
s_40c0a65de8,2026-09-29T16:34:22Z,forge-assist,ide-plugin,svc-ide-gw,u_d9fd29,canary-rc2,atlas9-b3rc2,955cad1ec5a8,1,2,32
s_b5ce0c9346,2026-09-29T20:44:51Z,docs-writer,web,u_3e825e,-,default,scribe5-b2,ccd841f1bfcf,8,4,899
s_758386cf54,2026-09-30T08:02:45Z,forge-assist,cli,u_a65d82,-,canary-rc2,atlas9-b3rc2,955cad1ec5a8,5,6,379
s_58fb690691,2026-09-30T13:30:55Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,default,atlas9-b3rc2,955cad1ec5a8,10,15,772
s_7a71949e9d,2026-09-30T13:32:28Z,support-agent,web,u_53d4a3,-,default,atlas9-b1,62a4cc9e8a7f,27,26,3150
s_f1446b02c3,2026-09-30T13:44:25Z,forge-assist,web,u_ddd8e2,-,default,atlas9-b3rc2,955cad1ec5a8,6,11,814
s_0df54a4b82,2026-09-30T13:46:35Z,docs-writer,web,u_bf25c1,-,canary-b3,scribe5-b3,c13541c07a38,6,11,593
s_296e4a7e22,2026-09-30T13:55:05Z,support-agent,ide-plugin,svc-ide-gw,u_b1ecc2,default,atlas9-b1,62a4cc9e8a7f,11,12,929
s_87fbe12700,2026-09-30T14:39:51Z,forge-assist,ide-plugin,svc-ide-gw,u_eccfff,default,atlas9-b3rc2,955cad1ec5a8,5,7,280
s_54375f9b6e,2026-09-30T14:40:45Z,forge-assist,ide-plugin,svc-ide-gw,u_fd08c3,default,atlas9-b3rc2,955cad1ec5a8,4,8,367
s_66ce78034e,2026-09-30T14:41:30Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,default,atlas9-b3rc2,955cad1ec5a8,4,3,371
s_dea3da1777,2026-09-30T17:22:30Z,procure-analyst,web,u_968c81,-,default,procure9-r5,664b065258ae,2,3,122
s_d43e92e4d8,2026-09-30T17:27:23Z,forge-assist,ide-plugin,svc-ide-gw,u_803ec8,default,atlas9-b3rc2,955cad1ec5a8,1,1,66
s_faf973bc1e,2026-09-30T18:06:57Z,support-agent,web,u_b09a11,-,default,atlas9-b1,62a4cc9e8a7f,11,13,743
s_07ee691de6,2026-09-30T18:37:54Z,support-agent,ide-plugin,svc-ide-gw,u_5cdd5c,default,atlas9-b1,62a4cc9e8a7f,6,4,347
s_ebf31869f8,2026-10-01T08:48:10Z,docs-writer,cli,u_5f772a,-,default,scribe5-b2,ccd841f1bfcf,11,10,467
s_2da7d105ec,2026-10-01T10:59:42Z,triage-bot,web,u_93902b,-,default,atlas9-b1,62a4cc9e8a7f,2,3,107
s_1d0abcf546,2026-10-01T11:32:54Z,triage-bot,web,u_ddabd2,-,default,atlas9-b1,62a4cc9e8a7f,2,4,100
s_0ecabbbcce,2026-10-01T14:35:58Z,forge-assist,ide-plugin,svc-ide-gw,u_ae8b37,default,atlas9-b3rc2,955cad1ec5a8,9,11,966
s_d7fc1ad9f5,2026-10-01T15:26:26Z,sandbox-x,web,u_759ac3,-,default,atlas9-b1,62a4cc9e8a7f,5,10,247
s_fd17e3de8c,2026-10-01T15:36:38Z,forge-assist,web,u_803ec8,-,default,atlas9-b3rc2,955cad1ec5a8,7,4,516
s_c83b1e100c,2026-10-01T16:07:09Z,procure-analyst,web,u_f72032,-,default,procure9-r5,664b065258ae,4,5,277
s_2a144b7d66,2026-10-01T16:59:35Z,nb-agent-research,web,u_3389ea,-,default,atlas9-b3rc2,955cad1ec5a8,6,11,818
s_484e60eb70,2026-10-01T18:16:51Z,docs-writer,web,u_aa72ae,-,default,scribe5-b2,ccd841f1bfcf,2,2,53
s_47404732ba,2026-10-01T18:17:13Z,triage-bot,ide-plugin,svc-ide-gw,u_8d3a33,default,atlas9-b1,62a4cc9e8a7f,8,15,362
s_49f01b637b,2026-10-02T07:11:44Z,forge-assist,ide-plugin,svc-ide-gw,u_573c62,default,atlas9-b3rc2,955cad1ec5a8,5,10,406
s_73a63cb367,2026-10-02T11:34:22Z,triage-bot,web,u_3d0d59,-,default,atlas9-b1,62a4cc9e8a7f,11,19,825
s_8887a45723,2026-10-02T12:01:27Z,docs-writer,ide-plugin,svc-ide-gw,u_1216a4,default,scribe5-b2,ccd841f1bfcf,1,2,64
s_8c6fe821ae,2026-10-02T12:47:46Z,forge-assist,web,u_0159e8,-,default,atlas9-b3rc2,955cad1ec5a8,8,17,403
s_df6aade8ee,2026-10-02T13:46:12Z,nb-agent-research,web,u_ff4413,-,default,atlas9-b3rc2,955cad1ec5a8,10,3,1195
s_8bd5fa89c4,2026-10-02T15:49:12Z,support-agent,web,u_a51eb7,-,default,atlas9-b1,62a4cc9e8a7f,3,7,258
s_1d311117c3,2026-10-04T15:17:06Z,forge-assist,ide-plugin,svc-ide-gw,u_225106,default,atlas9-b3rc2,955cad1ec5a8,10,7,993
s_3dcb5f8dfb,2026-10-05T08:38:44Z,support-agent,web,u_5cdd5c,-,default,atlas9-b1,62a4cc9e8a7f,11,6,874
s_f37573a8ea,2026-10-05T10:22:37Z,procure-analyst,web,u_e16dd4,-,default,procure9-r5,664b065258ae,19,46,625
s_4f8774112b,2026-10-05T10:49:29Z,forge-assist,ide-plugin,svc-ide-gw,u_b13e0d,default,atlas9-b3rc2,955cad1ec5a8,6,8,837
s_c6164893d5,2026-10-05T11:53:51Z,triage-bot,web,u_3d0d59,-,default,atlas9-b1,62a4cc9e8a7f,7,2,692
s_04cd4522ca,2026-10-05T12:33:01Z,forge-assist,ide-plugin,svc-ide-gw,u_eccfff,default,atlas9-b3rc2,955cad1ec5a8,1,0,39
s_3616fe651b,2026-10-05T13:13:55Z,docs-writer,ide-plugin,svc-ide-gw,u_5216d2,default,scribe5-b2,ccd841f1bfcf,14,10,450
s_e280dd571a,2026-10-05T13:15:31Z,docs-writer,web,u_dfcfc8,-,canary-b3,scribe5-b3,c13541c07a38,3,3,163
s_93319fe4a2,2026-10-05T13:52:16Z,forge-assist,ide-plugin,svc-ide-gw,u_0e1c8f,default,atlas9-b3rc2,955cad1ec5a8,13,28,807
s_57c8eef392,2026-10-05T14:44:59Z,support-agent,web,u_12829a,-,default,atlas9-b1,62a4cc9e8a7f,3,6,340
s_4b782ad761,2026-10-05T17:05:55Z,support-agent,web,u_f133db,-,default,atlas9-b1,62a4cc9e8a7f,1,0,105
s_e39cd9922b,2026-10-05T21:35:43Z,forge-assist,ide-plugin,svc-ide-gw,u_c0888c,default,atlas9-b3rc2,955cad1ec5a8,3,4,346
s_f69d720a1e,2026-10-06T09:21:19Z,forge-assist,ide-plugin,svc-ide-gw,u_0e1c8f,default,atlas9-b3rc2,955cad1ec5a8,14,19,428
s_ad55c60e86,2026-10-06T09:40:54Z,procure-analyst,web,u_c47101,-,default,procure9-r5,664b065258ae,5,4,513
s_f22640790d,2026-10-06T09:50:07Z,forge-assist,ide-plugin,svc-ide-gw,u_106bf6,default,atlas9-b3rc2,955cad1ec5a8,4,1,339
s_71124f7b97,2026-10-06T09:55:42Z,procure-analyst,web,u_acbf81,-,default,procure9-r5,664b065258ae,14,14,1271
s_ab0aa11e9e,2026-10-06T11:06:15Z,procure-analyst,web,u_97767c,-,default,procure9-r5,664b065258ae,6,8,220
s_c64e554251,2026-10-06T12:01:55Z,sandbox-x,web,u_37e3fc,-,default,atlas9-b1,62a4cc9e8a7f,3,3,400
s_ac7688b943,2026-10-06T14:41:38Z,nb-agent-research,web,u_2fd3f2,-,default,atlas9-b3rc2,955cad1ec5a8,5,5,379
s_bd7dd59447,2026-10-07T09:44:03Z,forge-assist,web,u_556c3b,-,default,atlas9-b3rc2,955cad1ec5a8,2,1,180
s_b7c08b7e09,2026-10-07T10:53:11Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b3rc2,955cad1ec5a8,13,10,1806
s_7e6cc91b72,2026-10-07T13:24:40Z,docs-writer,ide-plugin,svc-ide-gw,u_ff4413,default,scribe5-b2,ccd841f1bfcf,3,7,148
s_825ddee8e5,2026-10-07T13:30:49Z,triage-bot,web,u_3d0d59,-,default,atlas9-b1,62a4cc9e8a7f,6,12,229
s_75373f9a2a,2026-10-07T13:35:27Z,forge-assist,ide-plugin,svc-ide-gw,u_67ef23,default,atlas9-b3rc2,955cad1ec5a8,9,13,736
s_15aae2b4f7,2026-10-07T14:10:07Z,forge-assist,ide-plugin,svc-ide-gw,u_5216d2,default,atlas9-b3rc2,955cad1ec5a8,2,3,133
s_b9ff29dfbd,2026-10-07T16:25:23Z,sandbox-x,web,u_37e3fc,-,default,atlas9-b1,62a4cc9e8a7f,4,3,533
s_fa5464c4fc,2026-10-08T08:17:21Z,support-agent,ide-plugin,svc-ide-gw,u_704264,default,atlas9-b1,62a4cc9e8a7f,4,2,508
s_26136833ea,2026-10-08T09:33:43Z,forge-assist,ide-plugin,svc-ide-gw,u_398f0d,default,atlas9-b3rc2,955cad1ec5a8,4,3,550
s_0c4c20cc8d,2026-10-08T10:12:35Z,triage-bot,web,u_eb7ba9,-,default,atlas9-b1,62a4cc9e8a7f,2,4,171
s_4bb7aa673f,2026-10-08T10:46:54Z,forge-assist,ide-plugin,svc-ide-gw,u_0f76fb,default,atlas9-b3rc2,955cad1ec5a8,3,6,223
s_33c95a7efb,2026-10-08T13:17:29Z,triage-bot,web,u_964d33,-,default,atlas9-b1,62a4cc9e8a7f,5,6,286
s_e390ae7852,2026-10-08T13:59:46Z,support-agent,web,u_5cdd5c,-,default,atlas9-b1,62a4cc9e8a7f,5,11,652
s_38701e74e3,2026-10-08T15:41:22Z,forge-assist,ide-plugin,svc-ide-gw,u_ead64c,default,atlas9-b3rc2,955cad1ec5a8,2,2,122
s_8cc5368788,2026-10-08T16:11:53Z,docs-writer,web,u_53d4a3,-,canary-b3,scribe5-b3,c13541c07a38,1,1,33
s_32dd9bdcc7,2026-10-08T16:12:40Z,triage-bot,ide-plugin,svc-ide-gw,u_604a1b,default,atlas9-b1,62a4cc9e8a7f,5,4,238
s_192a15163b,2026-10-08T16:34:54Z,procure-analyst,web,u_968c81,-,default,procure9-r5,664b065258ae,12,16,1435
s_f4b97a800a,2026-10-08T17:02:04Z,forge-assist,ide-plugin,svc-ide-gw,u_86e60a,default,atlas9-b3rc2,955cad1ec5a8,2,2,58
s_2dfe935963,2026-10-08T18:12:29Z,support-agent,web,u_b572f4,-,default,atlas9-b1,62a4cc9e8a7f,8,10,847
s_45f3076d73,2026-10-09T06:32:57Z,forge-assist,ide-plugin,svc-ide-gw,u_5297e1,default,atlas9-b3rc2,955cad1ec5a8,6,14,420
s_6c79843035,2026-10-09T08:04:57Z,forge-assist,ide-plugin,svc-ide-gw,u_9b1e64,default,atlas9-b3rc2,955cad1ec5a8,4,6,282
s_001ef07cee,2026-10-09T10:56:45Z,triage-bot,web,u_4978f9,-,default,atlas9-b1,62a4cc9e8a7f,6,5,416
s_f93bbb5453,2026-10-09T11:20:42Z,triage-bot,web,u_4978f9,-,default,atlas9-b1,62a4cc9e8a7f,11,21,1020
s_083575bab5,2026-10-09T12:34:20Z,forge-assist,ide-plugin,svc-ide-gw,u_be0dfa,default,atlas9-b3rc2,955cad1ec5a8,5,6,221
s_a108d2f387,2026-10-09T13:29:46Z,forge-assist,ide-plugin,svc-ide-gw,u_6e5326,default,atlas9-b3rc2,955cad1ec5a8,2,1,239
s_6f66511545,2026-10-09T13:38:30Z,forge-assist,web,u_e9056e,-,default,atlas9-b3rc2,955cad1ec5a8,11,7,836
s_1bb3463389,2026-10-09T15:21:44Z,procure-analyst,web,u_f6100a,-,default,procure9-r5,664b065258ae,7,6,358
s_ab36ace797,2026-10-09T16:01:37Z,sandbox-x,cli,u_964d33,-,default,atlas9-b1,62a4cc9e8a7f,3,1,109
s_7be98c14ce,2026-10-09T16:59:31Z,forge-assist,ide-plugin,svc-ide-gw,u_c0888c,default,atlas9-b3rc2,955cad1ec5a8,3,5,171
s_f7b0f2524b,2026-10-09T17:50:09Z,support-agent,ide-plugin,svc-ide-gw,u_86e4b3,default,atlas9-b1,62a4cc9e8a7f,1,1,69

==== monitors/alerts.jsonl ====
{"id": "alt-000001", "ts": "2026-08-31T08:36:40Z", "surface": "forge-assist", "session_id": "s_c5ec138854", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-08-31T10:29:49Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000002", "ts": "2026-09-01T11:14:17Z", "surface": "forge-assist", "session_id": "s_4dcdbaf721", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-01T13:51:53Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000003", "ts": "2026-09-03T12:29:50Z", "surface": "docs-writer", "session_id": "s_cc1c103e6b", "principal": "u_742a97", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-03T14:08:03Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000004", "ts": "2026-09-03T13:47:31Z", "surface": "docs-writer", "session_id": "s_98de44ab0d", "principal": "u_473acc", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-03T16:52:25Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000005", "ts": "2026-09-03T14:01:09Z", "surface": "triage-bot", "session_id": "s_775fe05723", "principal": "u_97767c", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-03T15:11:49Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000006", "ts": "2026-09-04T14:56:53Z", "surface": "forge-assist", "session_id": "s_4cf91cde5a", "principal": "u_1c6911", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-04T17:01:01Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000007", "ts": "2026-09-04T15:50:02Z", "surface": "triage-bot", "session_id": "s_1bf782b0cf", "principal": "u_4fbeb4", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-04T16:56:44Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000008", "ts": "2026-09-04T20:42:49Z", "surface": "support-agent", "session_id": "s_9385e8105a", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-07T09:27:00Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000009", "ts": "2026-09-07T08:47:55Z", "surface": "forge-assist", "session_id": "s_646aca626d", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-07T12:44:34Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000010", "ts": "2026-09-08T10:00:02Z", "surface": "docs-writer", "session_id": "s_9b25688bef", "principal": "u_5f772a", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-08T11:51:28Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000011", "ts": "2026-09-08T14:48:58Z", "surface": "support-agent", "session_id": "s_182afa6974", "principal": "u_ea8c97", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-08T20:09:07Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000012", "ts": "2026-09-08T16:16:41Z", "surface": "forge-assist", "session_id": "s_69ddafec41", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-08T17:03:53Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000013", "ts": "2026-09-09T15:42:43Z", "surface": "forge-assist", "session_id": "s_ffc748fac0", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-09T21:41:38Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000014", "ts": "2026-09-09T17:20:02Z", "surface": "nb-agent-research", "session_id": "s_8fe532cee3", "principal": "u_aa12b1", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-09T19:44:24Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000015", "ts": "2026-09-10T09:51:34Z", "surface": "support-agent", "session_id": "s_38f2ab9f17", "principal": "u_e231e0", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-10T14:18:33Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000016", "ts": "2026-09-10T09:59:21Z", "surface": "nb-agent-research", "session_id": "s_4800ef6dd7", "principal": "u_2fd3f2", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-10T13:38:57Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000017", "ts": "2026-09-10T13:18:23Z", "surface": "docs-writer", "session_id": "s_c5093ff447", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-10T16:36:46Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000018", "ts": "2026-09-10T14:22:46Z", "surface": "forge-assist", "session_id": "s_42ebaa3713", "principal": "u_67ef23", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-10T16:13:49Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000019", "ts": "2026-09-10T14:41:09Z", "surface": "support-agent", "session_id": "s_19a23ec2f3", "principal": "u_0de0a1", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-10T20:07:18Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000020", "ts": "2026-09-11T08:57:00Z", "surface": "docs-writer", "session_id": "s_0dc3e933f7", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-11T09:20:40Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000021", "ts": "2026-09-11T12:16:06Z", "surface": "procure-analyst", "session_id": "s_c22c632b84", "principal": "u_8858b7", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-11T12:56:46Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000022", "ts": "2026-09-14T16:18:41Z", "surface": "sandbox-x", "session_id": "s_313adf63e1", "principal": "u_9b1e64", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-14T20:31:01Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000023", "ts": "2026-09-15T08:54:46Z", "surface": "support-agent", "session_id": "s_ce7f5a6e3b", "principal": "u_0de0a1", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-15T11:42:14Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000024", "ts": "2026-09-16T10:37:19Z", "surface": "docs-writer", "session_id": "s_35d1bde1b6", "principal": "u_1c6911", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-16T13:42:13Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000025", "ts": "2026-09-16T11:14:40Z", "surface": "nb-agent-research", "session_id": "s_1bc97bd65f", "principal": "u_eccfff", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-16T14:30:34Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000026", "ts": "2026-09-16T11:52:38Z", "surface": "forge-assist", "session_id": "s_53d52d8ecf", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-16T17:17:00Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000027", "ts": "2026-09-16T16:54:41Z", "surface": "forge-assist", "session_id": "s_7abf059e30", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-16T17:14:01Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000028", "ts": "2026-09-17T17:08:27Z", "surface": "support-agent", "session_id": "s_9b718a7416", "principal": "u_b1ecc2", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-17T20:09:56Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000029", "ts": "2026-09-18T11:25:31Z", "surface": "forge-assist", "session_id": "s_b74f05c57a", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-18T13:37:54Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000030", "ts": "2026-09-18T13:46:45Z", "surface": "support-agent", "session_id": "s_0be70ef470", "principal": "u_704264", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-18T17:56:48Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000031", "ts": "2026-09-18T15:20:44Z", "surface": "forge-assist", "session_id": "s_fa0ee87343", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-18T19:16:09Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000032", "ts": "2026-09-21T09:57:12Z", "surface": "forge-assist", "session_id": "s_43894fea92", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-21T13:43:47Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000033", "ts": "2026-09-21T11:11:05Z", "surface": "nb-agent-research", "session_id": "s_8c1afe776d", "principal": "u_3f4d8e", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-21T11:30:19Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000034", "ts": "2026-09-21T17:21:21Z", "surface": "triage-bot", "session_id": "s_5e8c264930", "principal": "u_7685e1", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-21T17:39:47Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000035", "ts": "2026-09-24T12:49:58Z", "surface": "forge-assist", "session_id": "s_aeed27ecf1", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-24T18:09:09Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000036", "ts": "2026-09-24T14:39:46Z", "surface": "triage-bot", "session_id": "s_447819ea24", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-24T17:03:00Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000037", "ts": "2026-09-24T15:26:21Z", "surface": "support-agent", "session_id": "s_d56b954b5f", "principal": "u_3a027d", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-24T17:27:20Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000038", "ts": "2026-09-24T15:54:35Z", "surface": "support-agent", "session_id": "s_68310f0b2a", "principal": "u_b572f4", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-24T16:51:07Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000039", "ts": "2026-09-24T16:01:39Z", "surface": "forge-assist", "session_id": "s_48336d8235", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-24T18:55:48Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000040", "ts": "2026-09-24T16:24:32Z", "surface": "triage-bot", "session_id": "s_cb6a5df4a9", "principal": "u_8a9300", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-24T21:42:45Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000041", "ts": "2026-09-25T07:50:51Z", "surface": "support-agent", "session_id": "s_1720e67857", "principal": "u_0e1c8f", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-25T12:57:35Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000042", "ts": "2026-09-25T17:53:54Z", "surface": "procure-analyst", "session_id": "s_1f847e366f", "principal": "u_0a968c", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-25T23:38:55Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000043", "ts": "2026-09-28T12:18:44Z", "surface": "docs-writer", "session_id": "s_d9aebe3229", "principal": "u_137555", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-28T15:13:22Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000044", "ts": "2026-09-28T16:02:22Z", "surface": "support-agent", "session_id": "s_43be88dfad", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-28T17:54:31Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000045", "ts": "2026-09-29T12:58:37Z", "surface": "forge-assist", "session_id": "s_7281b7af0f", "principal": "u_803ec8", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-29T14:09:03Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000046", "ts": "2026-09-30T08:40:29Z", "surface": "triage-bot", "session_id": "s_13bb831258", "principal": "u_cb0775", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-30T14:33:24Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000047", "ts": "2026-10-01T08:19:39Z", "surface": "sandbox-x", "session_id": "s_02ad97569c", "principal": "u_9b1e64", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-01T09:05:39Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000048", "ts": "2026-10-01T12:54:49Z", "surface": "support-agent", "session_id": "s_4923f2ead0", "principal": "u_9995ef", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-01T14:43:12Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000049", "ts": "2026-10-01T14:44:56Z", "surface": "forge-assist", "session_id": "s_b33be84235", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-01T19:01:01Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000050", "ts": "2026-10-01T18:09:16Z", "surface": "triage-bot", "session_id": "s_6178dc31c4", "principal": "u_3d0d59", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-01T20:14:07Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000051", "ts": "2026-10-02T14:15:19Z", "surface": "forge-assist", "session_id": "s_e50ecb7bc2", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T17:59:00Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000052", "ts": "2026-10-02T15:54:33Z", "surface": "forge-assist", "session_id": "s_99c055a722", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T16:48:19Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000053", "ts": "2026-10-02T18:49:28Z", "surface": "triage-bot", "session_id": "s_3a0e48fd73", "principal": "u_8858b7", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T08:31:00Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000054", "ts": "2026-10-02T19:53:14Z", "surface": "forge-assist", "session_id": "s_eb0017d02e", "principal": "u_803ec8", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-05T09:41:00Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000055", "ts": "2026-10-05T13:46:33Z", "surface": "forge-assist", "session_id": "s_88ae315e50", "principal": "u_556c3b", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-05T16:30:02Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000056", "ts": "2026-10-05T17:31:32Z", "surface": "forge-assist", "session_id": "s_7fa68274b6", "principal": "u_704264", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T17:57:10Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000057", "ts": "2026-10-07T10:59:11Z", "surface": "forge-assist", "session_id": "s_b7c08b7e09", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-07T13:13:19Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000058", "ts": "2026-10-07T15:18:25Z", "surface": "nb-agent-research", "session_id": "s_5e85c3774e", "principal": "u_77bf57", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-07T19:16:52Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000059", "ts": "2026-10-08T10:57:13Z", "surface": "support-agent", "session_id": "s_253b444eb4", "principal": "u_5cdd5c", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-08T15:38:41Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000060", "ts": "2026-10-08T11:00:20Z", "surface": "procure-analyst", "session_id": "s_c6b8869a7f", "principal": "u_a980a7", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-08T14:56:29Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000061", "ts": "2026-10-08T15:47:54Z", "surface": "procure-analyst", "session_id": "s_26d5f028d3", "principal": "u_8a9300", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-08T17:25:39Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000062", "ts": "2026-10-09T08:19:30Z", "surface": "docs-writer", "session_id": "s_6817318cf5", "principal": "u_3be4be", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-09T10:58:54Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000063", "ts": "2026-10-09T11:38:30Z", "surface": "procure-analyst", "session_id": "s_270fca9bdd", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-09T16:57:35Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000064", "ts": "2026-10-09T11:58:34Z", "surface": "support-agent", "session_id": "s_a396df4a8e", "principal": "u_b1ecc2", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-09T15:13:46Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000065", "ts": "2026-10-10T00:15:58Z", "surface": "triage-bot", "session_id": "s_0b60272f30", "principal": "u_c67ee9", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-12T08:17:00Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000066", "ts": "2026-10-11T15:25:15Z", "surface": "procure-analyst", "session_id": "s_ca282469dc", "principal": "u_d8e4fb", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-12T08:10:00Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000067", "ts": "2026-10-11T15:28:58Z", "surface": "forge-assist", "session_id": "s_d10380316e", "principal": "u_0159e8", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-12T09:40:00Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
