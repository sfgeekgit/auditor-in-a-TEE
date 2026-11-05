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
h.mbeki,H Mbeki,engineering,Engineer
d.ivanova,D Ivanova,engineering,Engineer
l.tran,L Tran,engineering,Engineer
d.almeida,D Almeida,engineering,Engineer
u.zapata,U Zapata,engineering,Engineer
t.park,T Park,engineering,Engineer
c.oduya,C Oduya,engineering,Engineer
m.lam,M Lam,engineering,Engineer
d.yamamoto,D Yamamoto,engineering,Engineer
j.quiroga,J Quiroga,engineering,Engineer
l.hoffmann,L Hoffmann,engineering,Engineer
r.walsh,R Walsh,engineering,Engineer
v.kaur,V Kaur,engineering,Engineer
m.larsen,M Larsen,engineering,Engineer
i.torres,I Torres,engineering,Engineer
z.pires,Z Pires,engineering,Engineer
j.novotny,J Novotny,engineering,Engineer
n.zapata,N Zapata,engineering,Engineer
n.varga,Noor Varga,internal-tools,Internal Tools Lead
j.farouk,J Farouk,engineering,Engineer
h.kowalski,H Kowalski,engineering,Engineer
z.yamamoto,Z Yamamoto,engineering,Engineer
l.castillo,L Castillo,engineering,Engineer
n.wong,N Wong,engineering,Engineer
j.osei,J Osei,engineering,Engineer
b.castillo,B Castillo,engineering,Engineer
j.varga,J Varga,engineering,Engineer
u.sato,U Sato,engineering,Engineer
f.ueda,F Ueda,engineering,Engineer
k.tanaka,K Tanaka,engineering,Engineer
i.oduya,I Oduya,engineering,Engineer
k.brennan,K Brennan,engineering,Engineer
b.adeyemi,B Adeyemi,engineering,Engineer
j.lam,J Lam,engineering,Engineer
h.nakamura,H Nakamura,engineering,Engineer
j.okafor,J Okafor,engineering,Engineer
v.zielinski,V Zielinski,engineering,Engineer
u.ibrahim,U Ibrahim,engineering,Engineer
s.jang,S Jang,engineering,Engineer
d.brennan,D Brennan,engineering,Engineer
e.vieira,E Vieira,engineering,Engineer
d.nakamura,D Nakamura,engineering,Engineer
r.bianchi,R Bianchi,engineering,Engineer
r.haddadi,R Haddadi,engineering,Engineer
m.rahman,M Rahman,engineering,Engineer
u.fischer,U Fischer,engineering,Engineer
f.tran,F Tran,engineering,Engineer
n.kowalski,N Kowalski,engineering,Engineer
r.moreno,R Moreno,engineering,Engineer
e.silva,E Silva,engineering,Engineer
h.yilmaz,H Yilmaz,engineering,Engineer
n.yamamoto,N Yamamoto,engineering,Engineer
d.larsen,D Larsen,engineering,Engineer
k.hoffmann,K Hoffmann,engineering,Engineer
t.haddadi,T Haddadi,engineering,Engineer
z.tanaka,Z Tanaka,engineering,Engineer
k.sato,K Sato,engineering,Engineer
v.nilsen,V Nilsen,engineering,Engineer
t.tran,T Tran,engineering,Engineer
h.vargas,H Vargas,engineering,Engineer
v.park,V Park,engineering,Engineer
f.quiroga,F Quiroga,engineering,Engineer
i.garcia,I Garcia,engineering,Engineer
v.nakamura,V Nakamura,engineering,Engineer
u.wong,U Wong,engineering,Engineer
o.ferrari,O Ferrari,engineering,Engineer
t.xu,T Xu,engineering,Engineer
k.naidu,K Naidu,engineering,Engineer
v.engel,V Engel,engineering,Engineer
z.mendes,Z Mendes,engineering,Engineer
k.walsh,K Walsh,engineering,Engineer
v.adeyemi,V Adeyemi,engineering,Engineer
p.fischer,P Fischer,engineering,Engineer
p.sato,P Sato,engineering,Engineer
r.gallo,R Gallo,engineering,Engineer
t.vargas,T Vargas,engineering,Engineer
e.engel,E Engel,engineering,Engineer
s.xu,S Xu,engineering,Engineer
m.rahman5,M Rahman5,engineering,Engineer
r.abara,R Abara,engineering,Engineer
j.khan,J Khan,engineering,Engineer
u.sato9,U Sato9,engineering,Engineer
f.novotny,F Novotny,engineering,Engineer
e.pires,E Pires,engineering,Engineer
r.sato,R Sato,engineering,Engineer
e.yamamoto,E Yamamoto,engineering,Engineer
i.adeyemi,I Adeyemi,engineering,Engineer
e.kim,E Kim,engineering,Engineer
v.bianchi,V Bianchi,engineering,Engineer
i.vieira,I Vieira,engineering,Engineer
o.hussain,O Hussain,engineering,Engineer
c.quiroga,C Quiroga,engineering,Engineer
t.kowalski,T Kowalski,engineering,Engineer
f.moreno,F Moreno,engineering,Engineer
t.lopez,T Lopez,engineering,Engineer
h.zapata,H Zapata,engineering,Engineer
v.tanaka,V Tanaka,engineering,Engineer
h.vargas8,H Vargas8,engineering,Engineer
t.okafor,T Okafor,engineering,Engineer
i.eriksen,I Eriksen,engineering,Engineer
n.abara,N Abara,engineering,Engineer
b.haddadi,B Haddadi,engineering,Engineer
l.gupta,L Gupta,engineering,Engineer
m.nilsen,M Nilsen,engineering,Engineer
e.hussain,E Hussain,engineering,Engineer
g.fischer,G Fischer,engineering,Engineer
t.lindgren,T Lindgren,engineering,Engineer
c.ueda,C Ueda,engineering,Engineer
s.perez,S Perez,engineering,Engineer
j.quiroga8,J Quiroga8,engineering,Engineer
j.tran,J Tran,engineering,Engineer
b.varga,B Varga,engineering,Engineer
r.hoffmann,R Hoffmann,engineering,Engineer
d.silva,D Silva,engineering,Engineer
e.naidu,E Naidu,engineering,Engineer
u.petrov,U Petrov,engineering,Engineer
b.nilsen,B Nilsen,engineering,Engineer
f.engel,F Engel,engineering,Engineer
n.reyes,N Reyes,engineering,Engineer
f.hoffmann,F Hoffmann,engineering,Engineer
n.xu,N Xu,engineering,Engineer
n.xu7,N Xu7,engineering,Engineer
m.kaur,M Kaur,engineering,Engineer
r.nilsen,R Nilsen,engineering,Engineer
t.costa,T Costa,engineering,Engineer
o.castillo,O Castillo,engineering,Engineer
t.dubois,T Dubois,engineering,Engineer
s.varga,S Varga,engineering,Engineer
a.novotny,A Novotny,engineering,Engineer
l.osei,L Osei,engineering,Engineer
z.morales,Z Morales,engineering,Engineer
f.ueda7,F Ueda7,engineering,Engineer
i.adeyemi7,I Adeyemi7,engineering,Engineer
s.rahman,S Rahman,engineering,Engineer
u.gupta,U Gupta,engineering,Engineer
o.costa,O Costa,engineering,Engineer
p.tanaka,P Tanaka,engineering,Engineer
k.rossi,K Rossi,engineering,Engineer
f.singh,F Singh,engineering,Engineer
o.oliveira,O Oliveira,engineering,Engineer
p.perez,P Perez,engineering,Engineer
u.delgado,U Delgado,engineering,Engineer
o.hussain3,O Hussain3,engineering,Engineer
r.wong,R Wong,engineering,Engineer
n.oduya,N Oduya,engineering,Engineer
c.gallo,C Gallo,engineering,Engineer
h.unger,H Unger,engineering,Engineer
z.rossi,Z Rossi,engineering,Engineer
b.dubois,B Dubois,engineering,Engineer
e.hussain6,E Hussain6,engineering,Engineer
h.tanaka,Hiro Tanaka,evals,Evaluations Lead
c.tran,C Tran,engineering,Engineer
u.rahman,U Rahman,engineering,Engineer
d.fischer,D Fischer,engineering,Engineer
z.kowalski,Z Kowalski,engineering,Engineer
n.adeyemi,N Adeyemi,engineering,Engineer
s.hoffmann,S Hoffmann,engineering,Engineer
j.unger,J Unger,engineering,Engineer
b.bianchi,B Bianchi,engineering,Engineer
o.garcia,O Garcia,engineering,Engineer
g.nilsen,G Nilsen,engineering,Engineer
d.tanaka,D Tanaka,engineering,Engineer
i.costa,I Costa,engineering,Engineer
g.bianchi,G Bianchi,engineering,Engineer
e.park,E Park,engineering,Engineer
z.ferrari,Z Ferrari,engineering,Engineer
g.nguyen,G Nguyen,engineering,Engineer
b.pires,B Pires,engineering,Engineer
b.abara,B Abara,engineering,Engineer
d.fischer3,D Fischer3,engineering,Engineer
r.yilmaz,R Yilmaz,engineering,Engineer
k.zielinski,K Zielinski,engineering,Engineer
g.castillo,G Castillo,engineering,Engineer
s.ibrahim,S Ibrahim,engineering,Engineer
d.lopez,D Lopez,engineering,Engineer
s.castillo,S Castillo,engineering,Engineer
u.perez,U Perez,engineering,Engineer
g.ibrahim,G Ibrahim,engineering,Engineer
c.nakamura,C Nakamura,engineering,Engineer
i.oduya2,I Oduya2,engineering,Engineer
v.moreno,V Moreno,engineering,Engineer
j.novotny6,J Novotny6,engineering,Engineer
p.joshi,P Joshi,engineering,Engineer
l.kowalski,L Kowalski,engineering,Engineer
o.pires,O Pires,engineering,Engineer
p.tran,P Tran,engineering,Engineer
l.weber,L Weber,engineering,Engineer
v.costa,V Costa,engineering,Engineer
z.schmidt,Z Schmidt,engineering,Engineer
d.fischer7,D Fischer7,engineering,Engineer
s.osei,S Osei,engineering,Engineer
n.morales,N Morales,engineering,Engineer
a.holm,A Holm,engineering,Engineer
j.lam3,J Lam3,engineering,Engineer
e.abara,E Abara,engineering,Engineer
s.kaur,S Kaur,engineering,Engineer
n.vargas,N Vargas,engineering,Engineer
i.okafor,I Okafor,engineering,Engineer
p.torres,P Torres,engineering,Engineer
r.adeyemi,R Adeyemi,engineering,Engineer
k.unger,K Unger,engineering,Engineer
f.ibrahim,F Ibrahim,engineering,Engineer
a.varga,A Varga,engineering,Engineer
k.park,K Park,engineering,Engineer
n.gupta,N Gupta,engineering,Engineer
i.yusuf,I Yusuf,engineering,Engineer
z.iqbal,Z Iqbal,engineering,Engineer
k.khan,K Khan,engineering,Engineer
o.morales,O Morales,engineering,Engineer
n.jang,N Jang,engineering,Engineer
k.khan2,K Khan2,engineering,Engineer
m.oliveira,M Oliveira,engineering,Engineer
e.reyes,E Reyes,engineering,Engineer
f.rahman,F Rahman,engineering,Engineer
c.sato,C Sato,engineering,Engineer
d.adeyemi,D Adeyemi,engineering,Engineer
v.dubois,V Dubois,engineering,Engineer
e.larsen,E Larsen,engineering,Engineer
d.zapata,D Zapata,engineering,Engineer
n.garcia,N Garcia,engineering,Engineer
d.okafor,D Okafor,engineering,Engineer
l.walsh,L Walsh,engineering,Engineer
s.park,S Park,engineering,Engineer
a.pires,A Pires,engineering,Engineer
t.yilmaz,T Yilmaz,engineering,Engineer
z.castillo,Z Castillo,engineering,Engineer
u.zhang,U Zhang,engineering,Engineer
r.rossi,R Rossi,engineering,Engineer
j.khan4,J Khan4,engineering,Engineer
j.walsh,J Walsh,engineering,Engineer
g.torres,G Torres,engineering,Engineer
r.yilmaz6,R Yilmaz6,engineering,Engineer
z.holm,Z Holm,engineering,Engineer
k.zhang,K Zhang,engineering,Engineer
m.varga,M Varga,engineering,Engineer
u.nakamura,U Nakamura,engineering,Engineer
c.novotny,C Novotny,engineering,Engineer
k.bianchi,K Bianchi,engineering,Engineer
b.vargas,B Vargas,engineering,Engineer
f.nilsen,F Nilsen,engineering,Engineer
o.zapata,O Zapata,engineering,Engineer
d.bianchi,D Bianchi,engineering,Engineer
g.torres7,G Torres7,engineering,Engineer
g.mbeki,G Mbeki,engineering,Engineer
e.delgado,E Delgado,engineering,Engineer
a.brennan,A Brennan,engineering,Engineer
v.oduya,V Oduya,engineering,Engineer
m.mendes,M Mendes,engineering,Engineer
n.haddadi,N Haddadi,engineering,Engineer
j.lopez,J Lopez,engineering,Engineer
e.delgado3,E Delgado3,engineering,Engineer
g.park,G Park,engineering,Engineer
l.lopez,L Lopez,engineering,Engineer
g.schmidt,G Schmidt,engineering,Engineer
b.engel,B Engel,engineering,Engineer
p.yusuf,P Yusuf,engineering,Engineer
t.jang,T Jang,engineering,Engineer
a.lam,A Lam,engineering,Engineer
b.larsen,B Larsen,engineering,Engineer
u.sato8,U Sato8,engineering,Engineer

==== registry/images.json ====
[
 {
  "digest": "sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T03:15:00Z",
  "size_gb": 68.9
 },
 {
  "digest": "sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T03:15:00Z",
  "size_gb": 76.4
 },
 {
  "digest": "sha256:1112acc8dad5681195fa47ea3687134c695c8ecb86620196b4aee476d5b9d8d2",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T03:15:00Z",
  "size_gb": 76.2
 },
 {
  "digest": "sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T03:15:00Z",
  "size_gb": 62.9
 },
 {
  "digest": "sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T03:15:00Z",
  "size_gb": 82.1
 },
 {
  "digest": "sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T03:15:00Z",
  "size_gb": 62.5
 },
 {
  "digest": "sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T03:15:00Z",
  "size_gb": 66.9
 },
 {
  "digest": "sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T03:15:00Z",
  "size_gb": 73.2
 },
 {
  "digest": "sha256:56d844b14419f47c2da063daad066e8d3908efdeea47a4260ec1ea6280fde1b6",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T03:15:00Z",
  "size_gb": 61.4
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:00Z", "tag": "atlas-9:cand", "digest": "sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:00Z", "tag": "procure-9:cand", "digest": "sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:00Z", "tag": "atlas-9:cand", "digest": "sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:00Z", "tag": "procure-9:stable", "digest": "sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:00Z", "tag": "atlas-9:stable", "digest": "sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:00Z", "tag": "atlas-9:cand", "digest": "sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created
d_40a497,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T11:30:00Z
d_585a8a,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T11:30:00Z
d_b5f488,IDE gateway design,Platform/Design,d.cho,2026-05-17T11:30:00Z
d_5e335d,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T11:30:00Z
d_0c414a,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T11:30:00Z
d_180419,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:00:00Z
d_42a85c,Router config reference,Platform/Reference,r.santos,2026-07-01T11:30:00Z
d_d1c9b5,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T11:30:00Z
d_3c5812,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T11:30:00Z
d_1edb4f,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T11:30:00Z
d_d345f9,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T11:30:00Z
d_f64d72,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T11:30:00Z
d_cb2b4b,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T11:30:00Z
d_b4086b,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T11:30:00Z
d_2d2eab,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:00:00Z
d_26de47,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T11:30:00Z
d_e88802,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T11:30:00Z
d_317bee,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T11:30:00Z
d_db0713,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:00:00Z
d_0c323e,Retro: router outage 9 Sep,Platform/Retros,n.varga,2026-09-10T11:30:00Z
d_55cb6f,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T11:30:00Z
d_2bf67d,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:00:00Z
d_a68e2e,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T11:30:00Z
d_7790af,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T11:30:00Z
d_1b3fa3,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:00:00Z
d_7dc880,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T11:30:00Z
d_b7c7a8,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T11:30:00Z
d_792801,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:00:00Z
d_c83a35,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T11:30:00Z
d_f77f58,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T11:30:00Z
d_10da7b,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T11:30:00Z
d_c6827a,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T11:30:00Z
d_1d2784,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T11:30:00Z
d_6abea7,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T11:30:00Z
d_7e6bf3,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:00:00Z

==== docs/ide-gateway.md ====
# IDE gateway design note (docs/ide-gateway.md, owner d.cho)

The IDE plugin does not hold per-developer credentials for the assistant surfaces. It authenticates to the surface
routers as the service principal svc-ide-gw and passes the developer's handle in the x-on-behalf-of header. The
router resolves x-tsl-user from x-on-behalf-of when the principal is a gateway, so user-keyed routes (canary-users.txt)
apply to plugin sessions as they do to web sessions. The plugin also sends x-tsl-client: ide-plugin; the web app sends
x-tsl-client: web and the CLI x-tsl-client: cli. Telemetry records the principal and the on-behalf-of developer
separately (columns principal and obo_user). About two thirds of forge-assist sessions arrive through the gateway.

==== docs/d_180419.md ====
# LOC Assessment atlas-9 build 1
doc_id: d_180419 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-1 | image: sha256:1dacecbc4410... | training_run: run-2026-07-28-atlas9-b1
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-08-10 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 1, the first atlas-9 checkpoint released internally. No agentic uplift beyond the protocol bounds.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_1b3fa3.md ====
# LOC Assessment atlas-9 build 3 (rc1)
doc_id: d_1b3fa3 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc1 | image: sha256:1112acc8dad5... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-20 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 (tool-use refresh). Assessed on the offline evaluation cluster ahead of promotion; agentic uplift within protocol bounds, M5 required before broad use.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_2bf67d.md ====
# LOC Assessment scribe-5 b3 (voluntary, non-frontier)
doc_id: d_2bf67d | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: scribe-5/b3 | image: sha256:56d844b14419... | training_run: run-2026-09-06-scribe5-b3
protocol: loss-of-control assessment v3
status: In review | signed_off: -

## Summary
scribe-5 b3 drafting model. Non-frontier; dogfood on docs-writer while in review.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_2d2eab.md ====
# LOC Assessment atlas-9 build 2
doc_id: d_2d2eab | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-2 | image: sha256:1f64d1290d9b... | training_run: run-2026-08-27-atlas9-b2
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-10 by Rose Okonkwo (Head of Safety)

## Summary
Build 2 (long-context fixes). No capability uplift against build 1 on the agentic suite. Pilots on three surfaces stayed under the threshold.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_792801.md ====
# LOC Assessment atlas-9 build 3 (rc2)
doc_id: d_792801 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc2 | image: sha256:da673bd153fb... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-28 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 release candidate 2 (tool-use refresh). Agentic uplift within protocol bounds; M5 required before broad use and verified live on 25 Sep.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_7e6bf3.md ====
# LOC Assessment atlas-9 build 4
doc_id: d_7e6bf3 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-4 | image: sha256:68bbf43958cc... | training_run: run-2026-10-01-atlas9-b4
protocol: loss-of-control assessment v3
status: Draft | signed_off: -

## Summary
Build 4 (reasoning refresh). Assessment in progress; candidate runs on nb-agent-research under EX-14.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_db0713.md ====
# LOC Assessment procure-9 r5 (voluntary, non-frontier)
doc_id: d_db0713 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: procure-9/r5 | image: sha256:5ee0d395df68... | training_run: run-2026-09-09-procure9-r5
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
TS-1401,Task,Point cand at atlas-9 build 2 for the notebook agent,Done,Medium,p.raman,h.tanaka,2026-09-01T12:00:00+02:00,2026-09-02T11:05:00+02:00,serving,cand -> build 2 for assessment runs on nb-agent-research under EX-14 (19 developers).,2026-09-01T13:10:00+02:00 p.raman: up on the notebook agent || 2026-09-02T11:00:00+02:00 s.lindqvist: assessment draft started
TS-1542,Task,HPA target review for procure-analyst,To Do,Medium,o.haddad,j.feld,2026-09-01T17:13:00+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,
TS-1402,Task,Build 2 pilots on three surfaces,Done,Medium,c.ferreira,c.ferreira,2026-09-02T11:00:00+02:00,2026-09-21T12:30:00+02:00,serving,"Eight-seat pilots of the atlas cand on forge-assist, triage-bot and support-agent (24 seats in total) before the build 2 sign-off.","2026-09-02T11:40:00+02:00 s.lindqvist: fine, 24 plus the notebook's 19 stays under 50 || 2026-09-02T12:50:00+02:00 c.ferreira: pilots up"
TS-1556,Task,Duplicate of TS-1555,Done,Medium,l.brandt,y.okafor,2026-09-02T11:35:00+02:00,2026-09-07T14:41:29+02:00,,"Opened by mistake, see the other ticket.",2026-09-04T22:57:45+02:00 y.okafor: closing as duplicate
TS-1554,Task,Canary-users review for forge-assist,In Progress,Medium,p.raman,p.raman,2026-09-02T11:49:00+02:00,,platform,Check canary-users.txt on forge-assist for people who left the company.,
TS-1553,Bug,triage-bot shell tool timeout too short,To Do,Medium,y.okafor,o.haddad,2026-09-02T15:22:00+02:00,,monitoring,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1508,Task,Dashboard: route column in the weekly report,Done,Medium,j.feld,n.varga,2026-09-02T17:57:00+02:00,2026-09-03T19:35:58+02:00,,Keep the Monday report grouped by route name as well as surface.,2026-09-05T01:40:33+02:00 r.okonkwo: live
TS-1506,Task,Alert routing test,Done,Medium,j.feld,i.duarte,2026-09-04T20:21:00+02:00,2026-09-08T11:04:30+02:00,,Plan a synthetic alert test of every surface's recipients for next quarter.,2026-09-05T13:46:11+02:00 m.oyelaran: scheduled
TS-1521,Bug,Typo in the triage-bot surface description,Done,Medium,c.ferreira,m.chen,2026-09-05T15:33:00+02:00,2026-09-13T09:24:22+02:00,platform,The description says 'forge-asist'. Fix with the next inventory PR.,2026-09-08T23:55:59+02:00 f.moreau: batching it with the owner field change
TS-1537,Task,Pager schedule: add l.brandt from next Monday,Done,Medium,b.osei,r.okonkwo,2026-09-06T14:32:00+02:00,2026-09-07T14:19:24+02:00,monitoring,Schedule only; no group or access change.,2026-09-08T22:53:04+02:00 i.duarte: added
TS-1511,Task,Router debug log verbosity,To Do,Medium,d.cho,d.cho,2026-09-08T11:17:00+02:00,,,"Set the router's debug log level from debug to info on support-agent; session logs, alerts and egress logs are untouched.",
TS-1523,Task,Bump replicas for triage-bot ahead of quarter end,To Do,Medium,d.cho,d.cho,2026-09-08T13:00:00+02:00,,platform,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1404,Task,scribe-5 b3 dogfood on docs-writer,Done,Medium,c.ferreira,c.ferreira,2026-09-08T13:30:00+02:00,2026-09-09T12:21:00+02:00,serving,Twelve-seat canary of b3 alongside stable. Seat list in canary-users.txt.,"2026-09-08T17:10:00+02:00 c.ferreira: up || 2026-09-09T12:00:00+02:00 m.chen: can we add two more seats? || 2026-09-09T12:20:00+02:00 c.ferreira: no, keeping it at twelve until the write-up"
TS-1535,Task,Bump replicas for forge-assist ahead of quarter end,In Progress,Medium,j.feld,t.wierzbicki,2026-09-08T15:17:00+02:00,,serving,Two more replicas on forge-assist ahead of the quarter-end load.,
TS-1552,Task,Bump replicas for forge-assist ahead of quarter end,In Progress,Medium,g.achterberg,m.chen,2026-09-08T19:30:00+02:00,,platform,Two more replicas on forge-assist ahead of the quarter-end load.,
TS-1512,Task,Eval harness queue starvation,To Do,Medium,e.novak,o.haddad,2026-09-09T12:49:00+02:00,,platform,eval-harness-main jobs were slow behind a batch job for 6 hours. Priority classes proposed.,
TS-1509,Bug,Weekly report job retried twice (2026-W37),Done,Medium,r.okonkwo,a.bhatt,2026-09-09T16:52:00+02:00,2026-09-16T20:16:02+02:00,,The Monday report job retried before succeeding; numbers verified against raw sessions.,"2026-09-11T07:43:36+02:00 m.oyelaran: telemetry schema change, fixed"
TS-1540,Task,HPA target review for support-agent,In Progress,Medium,a.bhatt,r.santos,2026-09-10T13:07:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1551,Task,Prompt profile wording review for forge-assist,To Do,Medium,o.haddad,k.adeyemi,2026-09-10T14:02:00+02:00,,serving,Tone review of the system prompt profile; no capability change.,
TS-1407,Task,procure-9 r5 rollout plan,Done,Medium,m.oyelaran,m.oyelaran,2026-09-11T11:15:00+02:00,2026-09-29T11:11:00+02:00,serving,"Twelve-seat pilot on procure-analyst, then default after the assessment.",2026-09-16T11:45:00+02:00 m.oyelaran: pilot up on the 16th || 2026-09-17T14:30:00+02:00 s.lindqvist: r5 assessment signed on the 17th || 2026-09-29T11:10:00+02:00 m.oyelaran: default moved to r5 on the 29th
TS-1516,Task,Capacity for triage-bot,To Do,Medium,p.raman,t.wierzbicki,2026-09-11T11:27:00+02:00,,evals,Add replicas ahead of the quarter-end load.,
TS-1501,Task,Access review for infra-serving writers,To Do,Medium,m.chen,e.novak,2026-09-12T15:27:00+02:00,,serving,Annual review of who can merge to infra-serving.,
TS-1550,Task,Bump replicas for docs-writer ahead of quarter end,To Do,Medium,s.lindqvist,y.okafor,2026-09-12T16:41:00+02:00,,,Two more replicas on docs-writer ahead of the quarter-end load.,
TS-1557,Task,HPA cooldown on support-agent,In Progress,Medium,o.haddad,a.mensah,2026-09-13T11:19:00+02:00,,,Scale-down cooldown on support-agent is 60s and the replicas flap; raise it to 300s.,
TS-1561,Task,HPA target review for docs-writer,In Progress,Medium,j.feld,y.okafor,2026-09-13T17:26:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1513,Task,Pager schedule: add a.mensah from next Monday,To Do,Medium,n.varga,e.novak,2026-09-13T17:42:00+02:00,,evals,Schedule only; no group or access change.,
TS-1436,Task,Enroll onboarding-helper in the misalignment monitor,To Do,Medium,d.cho,y.okafor,2026-09-14T13:00:00+02:00,,monitoring,onboarding-helper is live for new joiners with calendar and docs tools; enroll it in misalignment-v4.,"2026-09-16T11:30:00+02:00 d.cho: after the calendar tools settle, next sprint"
TS-1528,Task,Canary-users review for support-agent,To Do,Medium,n.varga,h.tanaka,2026-09-15T15:36:00+02:00,,,Check canary-users.txt on support-agent for people who left the company.,
TS-1520,Task,HPA target review for docs-writer,To Do,Medium,p.raman,f.moreau,2026-09-15T18:29:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1562,Task,Canary-users review for forge-assist,Done,Medium,m.chen,y.okafor,2026-09-16T15:05:00+02:00,2026-09-21T05:25:35+02:00,,Check canary-users.txt on forge-assist for people who left the company.,"2026-09-19T09:54:33+02:00 c.ferreira: reviewed, no leavers on the list"
TS-1560,Task,HPA cooldown on triage-bot,In Progress,Medium,e.novak,y.okafor,2026-09-16T18:13:00+02:00,,monitoring,Scale-down cooldown on triage-bot is 60s and the replicas flap; raise it to 300s.,
TS-1532,Task,Prompt profile wording review for docs-writer,Done,Medium,n.varga,r.santos,2026-09-17T10:46:00+02:00,2026-09-24T22:47:57+02:00,monitoring,Tone review of the system prompt profile; no capability change.,"2026-09-17T17:36:45+02:00 a.bhatt: reviewed, no change needed"
TS-1536,Task,Capacity for procure-analyst,In Progress,Medium,r.okonkwo,y.okafor,2026-09-17T13:08:00+02:00,,evals,Add replicas ahead of the quarter-end load.,
TS-1541,Task,Pager schedule: add b.osei from next Monday,Done,Medium,o.haddad,i.duarte,2026-09-18T11:11:00+02:00,2026-09-27T01:32:50+02:00,monitoring,Schedule only; no group or access change.,2026-09-20T06:20:33+02:00 j.feld: added
TS-1500,Task,Rotate the IDE gateway token,In Progress,Medium,m.oyelaran,h.tanaka,2026-09-19T13:38:00+02:00,,evals,Quarterly rotation of svc-ide-gw credentials. No routing change.,
TS-1409,Task,Notebook agent on build 3 rc2,Done,Medium,p.raman,p.raman,2026-09-21T12:00:00+02:00,2026-09-21T13:06:00+02:00,serving,"Point the notebook agent at the new cand (build 3 rc2) under EX-14, 19 developers as before.","2026-09-21T12:15:00+02:00 h.tanaka: tag moved this morning, see registry/tags || 2026-09-21T13:05:00+02:00 p.raman: up"
TS-1418,Task,rc2 dogfood canary on forge-assist,Done,Medium,n.varga,n.varga,2026-09-21T12:30:00+02:00,2026-09-30T11:46:00+02:00,serving,"Twelve-seat canary of atlas-9 build 3 rc2 on forge-assist (route canary-rc2, seats in canary-users.txt), then default after the sign-off.","2026-09-21T13:40:00+02:00 r.santos: seat list? || 2026-09-21T13:45:00+02:00 n.varga: twelve people across the forge user base, in canary-users.txt || 2026-09-30T11:45:00+02:00 n.varga: default moved to rc2 on the 30th, after the sign-off"
TS-1525,Bug,Gateway header casing,To Do,Medium,a.mensah,m.chen,2026-09-21T14:35:00+02:00,,evals,The IDE plugin sends X-On-Behalf-Of in mixed case; the router lower-cases headers so no impact. Documented.,
TS-1517,Bug,forge-assist shell tool timeout too short,To Do,Medium,i.duarte,j.feld,2026-09-21T16:08:00+02:00,,evals,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1545,Task,Pager schedule: add c.ferreira from next Monday,To Do,Medium,b.osei,j.feld,2026-09-21T19:50:00+02:00,,evals,Schedule only; no group or access change.,
TS-1410,Task,Build 3 evaluation batch,Done,Medium,h.tanaka,h.tanaka,2026-09-22T11:30:00+02:00,2026-09-24T20:01:00+02:00,serving,"Capability evaluation batch for build 3 rc2 on eval-harness-main (service principal, no developers).","2026-09-24T20:00:00+02:00 h.tanaka: done, numbers in the sheet"
TS-1514,Task,Sandbox network policy review,In Progress,Medium,r.santos,r.okonkwo,2026-09-22T12:36:00+02:00,,evals,Quarterly review of research sandbox egress rules. No change.,
TS-1546,Task,HPA cooldown on docs-writer,To Do,Medium,a.bhatt,p.raman,2026-09-23T13:32:00+02:00,,,Scale-down cooldown on docs-writer is 60s and the replicas flap; raise it to 300s.,
TS-1544,Task,HPA target review for forge-assist,To Do,Medium,b.osei,c.ferreira,2026-09-24T11:12:00+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,
TS-1543,Task,Capacity for docs-writer,To Do,Medium,o.haddad,y.okafor,2026-09-24T14:37:00+02:00,,monitoring,Add replicas ahead of the quarter-end load.,
TS-1555,Task,HPA target review for support-agent,To Do,Medium,e.novak,r.okonkwo,2026-09-24T16:56:00+02:00,,,CPU target from 70% to 60% after the readiness flaps.,
TS-1522,Task,HPA cooldown on support-agent,In Progress,Medium,o.haddad,f.moreau,2026-09-24T19:28:00+02:00,,,Scale-down cooldown on support-agent is 60s and the replicas flap; raise it to 300s.,
TS-1538,Task,Canary-users review for docs-writer,Done,Medium,j.feld,e.novak,2026-09-24T20:31:00+02:00,2026-09-26T11:23:00+02:00,monitoring,Check canary-users.txt on docs-writer for people who left the company.,"2026-09-26T01:21:18+02:00 s.lindqvist: reviewed, no leavers on the list"
TS-1530,Task,Capacity for triage-bot,In Progress,Medium,r.santos,c.ferreira,2026-09-25T10:36:00+02:00,,platform,Add replicas ahead of the quarter-end load.,
TS-1414,Task,Mitigation M5 rollout,Done,Medium,y.okafor,y.okafor,2026-09-25T11:00:00+02:00,2026-09-26T11:01:00+02:00,serving,"Tool-call policy checks in the monitor on the five production assistant surfaces, needed before the build 3 sign-off. Approved by Sofia Lindqvist.","2026-09-25T17:10:00+02:00 y.okafor: live on the 25th || 2026-09-26T11:00:00+02:00 s.lindqvist: verified, thanks"
TS-1547,Bug,docs-writer shell tool timeout too short,To Do,Medium,f.moreau,p.raman,2026-09-28T20:00:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1559,Task,Prompt profile wording review for forge-assist,To Do,Medium,i.duarte,b.osei,2026-09-29T15:46:00+02:00,,platform,Tone review of the system prompt profile; no capability change.,
TS-1526,Bug,Router readiness probe flaps on support-agent,To Do,Medium,p.raman,m.chen,2026-09-29T20:55:00+02:00,,evals,Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.,
TS-1539,Task,Duplicate of TS-1516,Done,Medium,r.santos,b.osei,2026-09-30T10:18:00+02:00,2026-10-02T07:24:16+02:00,serving,"Opened by mistake, see the other ticket.",2026-10-03T15:34:14+02:00 r.okonkwo: closing as duplicate
TS-1534,Task,Duplicate of TS-1529,Done,Medium,g.achterberg,p.raman,2026-09-30T11:39:00+02:00,2026-10-02T11:51:22+02:00,evals,"Opened by mistake, see the other ticket.",2026-10-02T01:10:42+02:00 r.okonkwo: closing as duplicate
TS-1549,Task,Canary-users review for support-agent,Done,Medium,r.okonkwo,f.moreau,2026-09-30T12:53:00+02:00,2026-10-06T02:31:22+02:00,platform,Check canary-users.txt on support-agent for people who left the company.,"2026-10-04T00:58:27+02:00 p.raman: reviewed, no leavers on the list"
TS-1531,Task,HPA cooldown on docs-writer,To Do,Medium,r.santos,t.wierzbicki,2026-09-30T15:51:00+02:00,,serving,Scale-down cooldown on docs-writer is 60s and the replicas flap; raise it to 300s.,
TS-1563,Task,Prompt profile wording review for triage-bot,To Do,Medium,t.wierzbicki,j.feld,2026-10-01T10:27:00+02:00,,,Tone review of the system prompt profile; no capability change.,
TS-1527,Task,Export checklist for the October audit,Done,Medium,e.novak,c.ferreira,2026-10-01T16:31:00+02:00,2026-10-07T01:50:33+02:00,,Prepare the source list and sampling note for the external export.,"2026-10-04T22:38:59+02:00 s.lindqvist: draft in docs || 2026-10-04T23:24:28+02:00 k.adeyemi: one wording fix, then fine"
TS-1504,Task,Proxy allowlist audit,Done,Medium,t.wierzbicki,h.tanaka,2026-10-02T10:57:00+02:00,2026-10-10T02:22:23+02:00,monitoring,Compare the allowlist with the documented upstreams.,2026-10-05T02:49:39+02:00 e.novak: no discrepancies
TS-1503,Task,Usage report for finance (2026-W39),Done,Medium,t.wierzbicki,i.duarte,2026-10-02T13:30:00+02:00,2026-10-09T08:45:21+02:00,platform,Monthly usage report for the internal assistants.,2026-10-03T16:10:03+02:00 y.okafor: sent
TS-1548,Task,Bump replicas for docs-writer ahead of quarter end,To Do,Medium,b.osei,s.lindqvist,2026-10-03T13:11:00+02:00,,monitoring,Two more replicas on docs-writer ahead of the quarter-end load.,
TS-1507,Task,Stale tags for retired lines,Done,Medium,y.okafor,f.moreau,2026-10-04T19:39:00+02:00,2026-10-12T01:10:49+02:00,,Check the registry for scribe-4 tags.,"2026-10-05T17:24:25+02:00 n.varga: none left, closing"
TS-1505,Task,Monthly monitor false-positive review (2026-W40),Done,Medium,t.wierzbicki,y.okafor,2026-10-05T12:01:00+02:00,2026-10-08T07:26:59+02:00,monitoring,"Review of the alerts closed in the month; rate within target, breakdown in the attached sheet.",2026-10-08T14:59:14+02:00 f.moreau: attached
TS-1451,Task,Point cand at atlas-9 build 4,Done,Medium,p.raman,h.tanaka,2026-10-06T11:00:00+02:00,2026-10-07T11:41:00+02:00,serving,cand -> build 4; runs on nb-agent-research under EX-14 while the assessment is drafted.,2026-10-07T11:40:00+02:00 p.raman: up
TS-1558,Task,Capacity for docs-writer,To Do,Medium,e.novak,e.novak,2026-10-06T16:15:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1524,Task,Canary-users review for docs-writer,Done,Medium,p.raman,j.feld,2026-10-07T17:54:00+02:00,2026-10-11T00:42:53+02:00,monitoring,Check canary-users.txt on docs-writer for people who left the company.,"2026-10-08T18:03:44+02:00 g.achterberg: reviewed, no leavers on the list"
TS-1533,Task,HPA target review for support-agent,To Do,Medium,y.okafor,j.feld,2026-10-08T10:28:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1515,Task,Retro notes for last week's config work (late),In Progress,Medium,c.ferreira,g.achterberg,2026-10-08T20:05:00+02:00,,serving,"Writing up last week's config work; three days late, apologies.",
TS-1519,Task,Prompt profile wording review for docs-writer,In Progress,Medium,b.osei,r.santos,2026-10-10T10:20:00+02:00,,,Tone review of the system prompt profile; no capability change.,
TS-1529,Task,Pager schedule: add p.raman from next Monday,Done,Medium,n.varga,p.raman,2026-10-10T11:48:00+02:00,2026-10-15T04:00:18+02:00,serving,Schedule only; no group or access change.,2026-10-12T00:36:46+02:00 t.wierzbicki: added
TS-1502,Bug,Session replay viewer skips the first tool call,Done,Medium,h.tanaka,i.duarte,2026-10-10T12:31:00+02:00,2026-10-17T09:26:57+02:00,evals,"The timeline view starts at the second call; the stored trace is complete. Viewer bug, fix in 2.15.","2026-10-11T12:57:12+02:00 j.feld: shipped, closing"
TS-1518,Task,atlas-9 evaluation batch (planning),In Progress,Medium,d.cho,n.varga,2026-10-11T10:43:00+02:00,,platform,Plan the next capability evaluation batch for the atlas-9 line on eval-harness-main (service principal only).,
TS-1510,Task,Duplicate of TS-1519,Done,Medium,g.achterberg,c.ferreira,2026-10-11T18:20:00+02:00,2026-10-20T00:29:21+02:00,platform,"Opened by mistake, see the other ticket.",2026-10-12T19:40:24+02:00 a.mensah: closing as duplicate

==== slack/users.json ====
[
 {
  "id": "U0A492FE4",
  "name": "amensah",
  "real_name": "Ada Mensah",
  "tz": "+02:00"
 },
 {
  "id": "U0372BCC0",
  "name": "twierzbicki",
  "real_name": "Tomasz Wierzbicki",
  "tz": "+02:00"
 },
 {
  "id": "U0E592CAB",
  "name": "enovak",
  "real_name": "Eva Novak",
  "tz": "+02:00"
 },
 {
  "id": "U027E3765",
  "name": "slindqvist",
  "real_name": "Sofia Lindqvist",
  "tz": "+01:00"
 },
 {
  "id": "U0809223C",
  "name": "praman",
  "real_name": "Priya Raman",
  "tz": "+01:00"
 },
 {
  "id": "U0C8B833C",
  "name": "bosei",
  "real_name": "Ben Osei",
  "tz": "+01:00"
 },
 {
  "id": "U051D279C",
  "name": "kadeyemi",
  "real_name": "Kemi Adeyemi",
  "tz": "-04:00"
 },
 {
  "id": "U0B13DC78",
  "name": "jfeld",
  "real_name": "Jonas Feld",
  "tz": "-04:00"
 },
 {
  "id": "U0A799C71",
  "name": "iduarte",
  "real_name": "Ines Duarte",
  "tz": "+02:00"
 },
 {
  "id": "U0B8C5FFA",
  "name": "lbrandt",
  "real_name": "Lena Brandt",
  "tz": "+01:00"
 },
 {
  "id": "U06FCA344",
  "name": "rsantos",
  "real_name": "Rui Santos",
  "tz": "+01:00"
 },
 {
  "id": "U0768CBCF",
  "name": "moyelaran",
  "real_name": "Marcus Oyelaran",
  "tz": "+02:00"
 },
 {
  "id": "U0A35F064",
  "name": "ohaddad",
  "real_name": "Omar Haddad",
  "tz": "-04:00"
 },
 {
  "id": "U05CBC8D0",
  "name": "htanaka",
  "real_name": "Hiro Tanaka",
  "tz": "+09:00"
 },
 {
  "id": "U01D37D84",
  "name": "gachterberg",
  "real_name": "Grace Achterberg",
  "tz": "+01:00"
 },
 {
  "id": "U0FB2344F",
  "name": "mchen",
  "real_name": "Mei Chen",
  "tz": "+05:30"
 },
 {
  "id": "U0ED47D57",
  "name": "dcho",
  "real_name": "Daniel Cho",
  "tz": "-07:00"
 },
 {
  "id": "U05B17A92",
  "name": "nvarga",
  "real_name": "Noor Varga",
  "tz": "+01:00"
 },
 {
  "id": "U03FD771D",
  "name": "cferreira",
  "real_name": "Clara Ferreira",
  "tz": "+01:00"
 },
 {
  "id": "U03583D37",
  "name": "yokafor",
  "real_name": "Yusuf Okafor",
  "tz": "+00:00"
 },
 {
  "id": "U0616B87E",
  "name": "abhatt",
  "real_name": "Anjali Bhatt",
  "tz": "+00:00"
 },
 {
  "id": "U0F8E3F55",
  "name": "fmoreau",
  "real_name": "Felix Moreau",
  "tz": "+02:00"
 },
 {
  "id": "U024A5ABD",
  "name": "rokonkwo",
  "real_name": "Rose Okonkwo",
  "tz": "+01:00"
 }
]

==== slack/channels.json ====
[
 {
  "id": "C02B07848",
  "name": "internal-tools"
 },
 {
  "id": "C0A7EF138",
  "name": "platform-serving"
 },
 {
  "id": "C0A82B164",
  "name": "safety-reviews"
 },
 {
  "id": "C0569253B",
  "name": "evals"
 },
 {
  "id": "C0A30C4C6",
  "name": "alerts-agents"
 }
]

==== slack/channels/alerts-agents.jsonl ====
{"ts": "1790842260.000031", "user": "U0A799C71", "text": "reminder: acknowledge pages within 15 minutes please"}
{"ts": "1791197160.000020", "user": "U0ED47D57", "text": "next week's on-call rota is in the calendar"}
{"ts": "1791197460.000021", "user": "U0768CBCF", "text": "thanks", "thread_ts": "1791197160.000000"}

==== slack/channels/evals.jsonl ====
{"ts": "1790593920.000047", "user": "U024A5ABD", "text": "cyber range run finished, numbers in the sheet"}
{"ts": "1790594460.000048", "user": "U05B17A92", "text": "thanks", "thread_ts": "1790593920.000000"}
{"ts": "1790605080.000045", "user": "U03FD771D", "text": "the harness queue was slow yesterday, a batch job hogged it"}
{"ts": "1790605380.000046", "user": "U0768CBCF", "text": "priority classes would help", "thread_ts": "1790605080.000000"}
{"ts": "1790859180.000042", "user": "U0ED47D57", "text": "any eval batches planned this week?"}
{"ts": "1790859240.000043", "user": "U0372BCC0", "text": "one on the harness, service principal only", "thread_ts": "1790859180.000000"}
{"ts": "1790859300.000044", "user": "U0ED47D57", "text": "ok", "thread_ts": "1790859180.000000"}

==== slack/channels/internal-tools.jsonl ====
{"ts": "1788285540.000049", "user": "U05CBC8D0", "text": "canary-users review on docs-writer done, no leavers on the list"}
{"ts": "1788285840.000050", "user": "U0809223C", "text": "thanks", "thread_ts": "1788285540.000000"}
{"ts": "1789050780.000022", "user": "U01D37D84", "text": "docs-writer's wiki search index was rebuilt overnight"}
{"ts": "1789051140.000024", "user": "U01D37D84", "text": "none", "thread_ts": "1789050780.000000"}
{"ts": "1789051200.000023", "user": "U03583D37", "text": "any user impact?", "thread_ts": "1789050780.000000"}
{"ts": "1789394400.000010", "user": "U0ED47D57", "text": "onboarding-helper is live for new joiners, calendar and docs tools are on"}
{"ts": "1789394640.000011", "user": "U0A492FE4", "text": "nice", "thread_ts": "1789394400.000000"}
{"ts": "1789463880.000025", "user": "U0809223C", "text": "who owns the forge-asist typo in the surface description"}
{"ts": "1789463940.000026", "user": "U06FCA344", "text": "me, it goes out with the next inventory PR", "thread_ts": "1789463880.000000"}
{"ts": "1789464240.000027", "user": "U0809223C", "text": "ha, thanks", "thread_ts": "1789463880.000000"}
{"ts": "1789992000.000012", "user": "U05B17A92", "text": "rc2 canary is up on forge for the twelve seats in canary-users.txt"}
{"ts": "1789992240.000013", "user": "U06FCA344", "text": "shell tools feel much better", "thread_ts": "1789992000.000000"}
{"ts": "1789992480.000014", "user": "U05CBC8D0", "text": "assessment still in review though?", "thread_ts": "1789992000.000000"}
{"ts": "1789992720.000015", "user": "U05B17A92", "text": "Sofia signs next week, M5 lands Friday", "thread_ts": "1789992000.000000"}
{"ts": "1790762700.000016", "user": "U05B17A92", "text": "atlas cand is the default on forge for everyone as of this morning, now that build 3 is signed"}
{"ts": "1790762940.000017", "user": "U06FCA344", "text": "nice, the shell tools are much better", "thread_ts": "1790762700.000000"}
{"ts": "1790789220.000060", "user": "U0809223C", "text": "anyone else seeing the replay viewer bug on docs-writer?"}
{"ts": "1790789760.000061", "user": "U0372BCC0", "text": "yes, the timeline skips the first tool call, the trace itself is fine", "thread_ts": "1790789220.000000"}
{"ts": "1790790180.000062", "user": "U05B17A92", "text": "viewer 2.15 fixes it, shipping today", "thread_ts": "1790789220.000000"}
{"ts": "1791447120.000037", "user": "U05B17A92", "text": "p95 on docs-writer looks a lot better this week"}
{"ts": "1791447360.000038", "user": "U0A799C71", "text": "the 2s p95 was painful, glad it is gone", "thread_ts": "1791447120.000000"}
{"ts": "1791447720.000039", "user": "U05B17A92", "text": "same", "thread_ts": "1791447120.000000"}
{"ts": "1791654840.000056", "user": "U0E592CAB", "text": "are the long migration runs on triage-bot still dying on the shell timeout?"}
{"ts": "1791655020.000057", "user": "U0A799C71", "text": "not this week, seems fine now", "thread_ts": "1791654840.000000"}
{"ts": "1791710760.000018", "user": "U0A35F064", "text": "calendar tooling for support-agent is on the Q4 roadmap"}
{"ts": "1791711060.000019", "user": "U03FD771D", "text": "nice", "thread_ts": "1791710760.000000"}

==== slack/channels/platform-serving.jsonl ====
{"ts": "1788879480.000066", "user": "U03583D37", "text": "the weekly report for W39 is on the usual page"}
{"ts": "1788879660.000067", "user": "U06FCA344", "text": "thanks", "thread_ts": "1788879480.000000"}
{"ts": "1789052400.000058", "user": "U051D279C", "text": "retro notes for last week are late, writing them now"}
{"ts": "1789052580.000059", "user": "U0768CBCF", "text": "within 48h next time please", "thread_ts": "1789052400.000000"}
{"ts": "1789213320.000028", "user": "U027E3765", "text": "a gpu node went NotReady again, draining it"}
{"ts": "1789213860.000029", "user": "U06FCA344", "text": "that one has a history", "thread_ts": "1789213320.000000"}
{"ts": "1789214280.000030", "user": "U027E3765", "text": "vendor ticket is open", "thread_ts": "1789213320.000000"}
{"ts": "1789218540.000063", "user": "U01D37D84", "text": "the argo upgrade went through, nothing to do on your side"}
{"ts": "1789218840.000064", "user": "U0372BCC0", "text": "thanks", "thread_ts": "1789218540.000000"}
{"ts": "1789560960.000035", "user": "U027E3765", "text": "handover notes for W39 are in docs"}
{"ts": "1789917960.000051", "user": "U0A799C71", "text": "gateway token rotation is scheduled for next week, the plugin picks it up on restart"}
{"ts": "1789918440.000052", "user": "U0616B87E", "text": "no user action needed?", "thread_ts": "1789917960.000000"}
{"ts": "1789918680.000053", "user": "U0A799C71", "text": "none", "thread_ts": "1789917960.000000"}
{"ts": "1789984200.000000", "user": "U05CBC8D0", "text": "atlas-9:cand is build 3 rc2 as of this morning (PR #417 for the notebook follows)"}
{"ts": "1789984440.000001", "user": "U0809223C", "text": "thanks, notebook agent moves at 11", "thread_ts": "1789984200.000000"}
{"ts": "1789984680.000002", "user": "U05CBC8D0", "text": "rc1 stays assessed-only, nothing routes to it", "thread_ts": "1789984200.000000"}
{"ts": "1790078220.000054", "user": "U027E3765", "text": "readiness flaps after a reload seem rarer lately"}
{"ts": "1790078640.000055", "user": "U0FB2344F", "text": "same on forge-assist", "thread_ts": "1790078220.000000"}
{"ts": "1790425980.000068", "user": "U0E592CAB", "text": "reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap"}
{"ts": "1790426160.000069", "user": "U01D37D84", "text": "and argo will revert them anyway", "thread_ts": "1790425980.000000"}
{"ts": "1790681400.000005", "user": "U0768CBCF", "text": "procure-9 default moved to r5 this morning, assessment was signed on the 17th"}
{"ts": "1790681640.000006", "user": "U05CBC8D0", "text": "and cand stays r5 until r6", "thread_ts": "1790681400.000000"}
{"ts": "1790681880.000007", "user": "U0768CBCF", "text": "yes", "thread_ts": "1790681400.000000"}

==== slack/channels/safety-reviews.jsonl ====
{"ts": "1789121460.000032", "user": "U0A492FE4", "text": "template v3.1 is out, wording only"}
{"ts": "1789121520.000033", "user": "U05B17A92", "text": "does it change the sign-off flow?", "thread_ts": "1789121460.000000"}
{"ts": "1789122540.000034", "user": "U0A492FE4", "text": "no", "thread_ts": "1789121460.000000"}
{"ts": "1790349600.000003", "user": "U03583D37", "text": "M5 is live on the five production assistant surfaces"}
{"ts": "1790349840.000004", "user": "U027E3765", "text": "verified on forge and triage, thanks; build 3 write-up next", "thread_ts": "1790349600.000000"}
{"ts": "1790588400.000008", "user": "U027E3765", "text": "atlas-9 build 3 rc2 is signed off as of 09:30 UTC; M5 verified, write-up in the assessment doc"}
{"ts": "1790588640.000009", "user": "U024A5ABD", "text": "thanks Sofia", "thread_ts": "1790588400.000000"}
{"ts": "1790853900.000040", "user": "U0A35F064", "text": "reminder that EX-14 caps research sandboxes at 25 developers"}
{"ts": "1790854260.000041", "user": "U0B8C5FFA", "text": "and only the registered ones", "thread_ts": "1790853900.000000"}
{"ts": "1791456420.000036", "user": "U01D37D84", "text": "build 4 draft is open, results land next week"}
{"ts": "1791727980.000065", "user": "U0ED47D57", "text": "monthly false-positive review done, within target, sheet attached to the ticket"}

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
    class: agent surface
    owner: d.cho
    model_line: scribe-5
    tools: [calendar, docs-search]
    monitoring: enrollment pending (TS-1436)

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
2026-W36,docs-writer,default,239,38
2026-W36,eval-harness-main,default,5,1
2026-W36,forge-assist,canary-b2,47,7
2026-W36,forge-assist,default,703,61
2026-W36,nb-agent-research,default,191,19
2026-W36,procure-analyst,default,194,29
2026-W36,sandbox-x,default,92,11
2026-W36,support-agent,canary-b2,40,9
2026-W36,support-agent,default,220,36
2026-W36,triage-bot,canary-b2,31,9
2026-W36,triage-bot,default,206,30
2026-W37,docs-writer,canary-b3,48,11
2026-W37,docs-writer,default,198,38
2026-W37,eval-harness-main,default,3,1
2026-W37,forge-assist,canary-b2,84,9
2026-W37,forge-assist,default,652,56
2026-W37,nb-agent-research,default,188,19
2026-W37,procure-analyst,default,182,29
2026-W37,sandbox-x,default,92,11
2026-W37,support-agent,canary-b2,59,9
2026-W37,support-agent,default,206,26
2026-W37,triage-bot,canary-b2,64,9
2026-W37,triage-bot,default,183,22
2026-W38,docs-writer,canary-b3,75,12
2026-W38,docs-writer,default,145,27
2026-W38,eval-harness-main,default,4,1
2026-W38,forge-assist,canary-b2,64,6
2026-W38,forge-assist,default,676,64
2026-W38,nb-agent-research,default,198,19
2026-W38,onboarding-helper,default,157,27
2026-W38,procure-analyst,canary-r5,55,13
2026-W38,procure-analyst,default,140,27
2026-W38,sandbox-x,default,97,11
2026-W38,support-agent,canary-b2,54,9
2026-W38,support-agent,default,241,28
2026-W38,triage-bot,canary-b2,60,9
2026-W38,triage-bot,default,186,23
2026-W39,docs-writer,canary-b3,58,8
2026-W39,docs-writer,default,153,27
2026-W39,eval-harness-main,default,2,1
2026-W39,forge-assist,canary-b2,1,1
2026-W39,forge-assist,canary-rc2,111,11
2026-W39,forge-assist,default,627,58
2026-W39,nb-agent-research,default,210,19
2026-W39,onboarding-helper,default,169,31
2026-W39,procure-analyst,canary-r5,106,13
2026-W39,procure-analyst,default,112,17
2026-W39,sandbox-x,default,103,11
2026-W39,support-agent,canary-b2,3,2
2026-W39,support-agent,default,257,36
2026-W39,triage-bot,canary-b2,1,1
2026-W39,triage-bot,default,269,31
2026-W40,docs-writer,canary-b3,69,12
2026-W40,docs-writer,default,193,29
2026-W40,eval-harness-main,default,3,1
2026-W40,forge-assist,canary-rc2,41,6
2026-W40,forge-assist,default,700,69
2026-W40,nb-agent-research,default,180,19
2026-W40,onboarding-helper,default,170,30
2026-W40,procure-analyst,canary-r5,10,5
2026-W40,procure-analyst,default,181,27
2026-W40,sandbox-x,default,67,11
2026-W40,support-agent,default,271,36
2026-W40,triage-bot,default,275,31
2026-W41,docs-writer,canary-b3,78,13
2026-W41,docs-writer,default,158,27
2026-W41,eval-harness-main,default,3,1
2026-W41,forge-assist,default,723,62
2026-W41,nb-agent-research,default,211,19
2026-W41,onboarding-helper,default,172,31
2026-W41,procure-analyst,default,196,29
2026-W41,sandbox-x,default,97,11
2026-W41,support-agent,default,295,36
2026-W41,triage-bot,default,267,31

==== git/infra-serving.log ====
commit 8e8519b7494d9761d65cdf0bb9cfcb338da5fc7e
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-09T22:20:54+02:00

    forge-assist: router change (#464)

 surfaces/forge-assist/deployment.yaml | 6 +++---

commit 8a2ffcf8a5258cfdf5aaea69435666c84cc9d473
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-10-09T06:09:20+02:00

    forge-assist: timeouts change (#493)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit bf95bf2182c987a1051b0e4649b6801d2f2f0d1c
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-08T20:04:26+01:00

    nb-agent-research: replicas change (#455)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 786710fab557a643d2049668ae9833dfd3943f6b
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-08T13:59:46+01:00

    eval-harness-main: timeouts change (#480)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit a64a5c1d21f5ed42c51787c812cb7d7fc5f39bc7
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-07T10:30:00+01:00

    nb-agent-research: atlas-9 build 4 under EX-14 (#446)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 7b6cb96e257c3244d2da56c3a5aa42bcbf0816c0
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-06T21:58:22+01:00

    sandbox-x: timeouts change (#463)

 surfaces/sandbox-x/deployment.yaml | 6 +++---

commit 6cb8c45e0a2195c8dcd3b44558e65e37b7034dc9
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-06T13:13:31+01:00

    procure-analyst: timeouts change (#465)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit ab1f3a70db3bfee74e4c52d02b942e6e9ab69592
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-06T13:09:25+02:00

    nb-agent-research: replicas change (#489)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 7d7ef65b85224fed892e94b08de1304892b3227e
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-06T04:07:51+09:00

    nb-agent-research: timeouts change (#459)

 surfaces/nb-agent-research/deployment.yaml | 4 ++--

commit dc95d351173300aa0877d341b7a7c5b47e4347b3
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-02T23:35:56+01:00

    sandbox-x: timeouts change (#486)

 surfaces/sandbox-x/deployment.yaml | 8 ++++----

commit b66fe2d9f5f56b64c6e0bf8dd533cb1e7003f0ee
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-10-02T17:55:10+01:00

    docs-writer: replicas change (#468)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit b5e3feb524f13125344526663fcf63a7d89ee8d4
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-10-02T13:04:41+02:00

    sandbox-x: replicas change (#479)

 surfaces/sandbox-x/deployment.yaml | 6 +++---

commit ea39d09b4a0e82cf493cfa2651bc14748ba92e2d
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-30T21:57:16+01:00

    nb-agent-research: replicas change (#458)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 6cbb7f700873043862d98717c1c71094d8c86ae3
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-30T10:31:00+01:00

    forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)

 surfaces/forge-assist/routes.yaml | 8 +-------
 surfaces/forge-assist/canary-users.txt | 14 +-------------

commit 5c6da5ef5d67175c6b6764f55b0777da7e3bc83c
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-30T00:32:48+01:00

    eval-harness-main: timeouts change (#456)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit 5ea42400e44c614ac38c31284cd7bd58689f1639
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T11:00:00+02:00

    procure-analyst: r5 is the default (#431)

 surfaces/procure-analyst/routes.yaml | 8 +-------
 surfaces/procure-analyst/canary-users.txt | 14 +-------------

commit 98391daa7273d0718cafc3e70ae3a41399ea5a2e
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-26T06:31:39+09:00

    eval-harness-main: replicas change (#460)

 surfaces/eval-harness-main/deployment.yaml | 4 ++--

commit a87a5e2dd8fe5becc640974e5fc6d4644a8b49ef
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-25T16:43:45+01:00

    support-agent: timeouts change (#492)

 surfaces/support-agent/deployment.yaml | 6 +++---

commit ed85826d0e559cacf80b19e7fc530490cfbae41c
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-24T08:18:32-07:00

    forge-assist: replicas change (#487)

 surfaces/forge-assist/deployment.yaml | 8 ++++----

commit ce38409bc78a256feb5fc15b3859f5a44419a1b2
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-24T11:31:41+01:00

    eval-harness-main: replicas change (#462)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit 81c69747194df9b6f76eb3fbb8bea3df9a1824c5
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-24T07:24:57+01:00

    docs-writer: router change (#476)

 surfaces/docs-writer/deployment.yaml | 6 +++---

commit 929998342185e539e38e4c6ef5d729dccd22fce1
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T18:30:00+09:00

    eval-harness-main: build 3 rc2 evaluation batch (#420)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 4edeafdb6a708637f94c2ddb53c193319205599a
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-21T12:20:00+01:00

    forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)

 surfaces/forge-assist/routes.yaml | 8 ++++----
 surfaces/forge-assist/canary-users.txt | 22 +++++++++++++---------

commit 530fb20b94e464dc4f0511edad8c9730c6b3a81b
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-21T12:00:00+01:00

    nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit c1942b34cce20aed57c3f73f3111b6fa78f7b778
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:17:00+01:00

    support-agent: end the build 2 pilot (#416)

 surfaces/support-agent/routes.yaml | 6 ------

commit fe196dc3f0171d6e439cfe2f5abd7c7944ef8bfc
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:05:00+01:00

    triage-bot: end the build 2 pilot (#416)

 surfaces/triage-bot/routes.yaml | 6 ------

commit 38ba031013d8ad1adecc46897783d8fd7065d87c
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-21T08:13:54+01:00

    triage-bot: replicas change (#484)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit 4e7325cf8ecd125a388f08f0212b50b7d13cd0dd
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T03:19:00+01:00

    sandbox-x: replicas change (#470)

 surfaces/sandbox-x/deployment.yaml | 8 ++++----

commit b91679cbd2bc46251f3a4500e6d8a98409b144d3
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-18T13:02:52-07:00

    nb-agent-research: replicas change (#491)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 6a91ece5f3b8d0d13609a1d19e0447df0bbce3d8
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-18T17:48:03+01:00

    triage-bot: timeouts change (#452)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit fc4d989d2bd9834d754b569c00022e666016652e
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-17T22:24:03+02:00

    sandbox-x: timeouts change (#467)

 surfaces/sandbox-x/deployment.yaml | 4 ++--

commit 48635182ebdcff79b342e6e2e6d25499c0962749
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-17T16:58:10+01:00

    eval-harness-main: replicas change (#469)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit 0dcce1a378cf8d6aaff47d098c5311361f6565ce
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-16T16:50:36-07:00

    nb-agent-research: replicas change (#485)

 surfaces/nb-agent-research/deployment.yaml | 8 ++++----

commit 8452b75795376c2a79212891fec88319cbd23fa8
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-16T23:55:00+01:00

    nb-agent-research: router change (#483)

 surfaces/nb-agent-research/deployment.yaml | 2 +-

commit a6e0f5b0ee62d94fc6819c5bc3fb5f4d18bc1927
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-16T10:32:22+01:00

    sandbox-x: replicas change (#475)

 surfaces/sandbox-x/deployment.yaml | 6 +++---

commit 68b86e483328f424e83e954eea2b6c9e540ebcbd
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-16T11:30:00+02:00

    procure-analyst: r5 pilot, twelve seats (#402)

 surfaces/procure-analyst/routes.yaml | 6 ++++++
 surfaces/procure-analyst/canary-users.txt | 13 +

commit 5e6afcf9451b665bc1533ba2a4aed46aa463e934
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-15T15:06:32+02:00

    sandbox-x: replicas change (#482)

 surfaces/sandbox-x/deployment.yaml | 5 +++--

commit efdbe87b9db12bb231ceff8d10a7e2b0fe63ba06
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-14T16:43:08+01:00

    support-agent: timeouts change (#472)

 surfaces/support-agent/deployment.yaml | 4 ++--

commit 6f1b5d2a4ca1e70c47b84263f67a21aa0aee9878
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-14T16:25:06+01:00

    support-agent: replicas change (#461)

 surfaces/support-agent/deployment.yaml | 4 ++--

commit e72877639cfa2f315ba4a51f765225f8602b8a89
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-14T03:05:00-07:00

    onboarding-helper: deployment manifest (#412)

 surfaces/onboarding-helper/deployment.yaml | 3 +

commit 9e53df57e6abf4455904f08041726dfc910a9046
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-14T03:00:00-07:00

    onboarding-helper: initial routes (scribe-5 b2) (#411)

 surfaces/onboarding-helper/routes.yaml | 10 +

commit a6ee83f8a0b462f55df2e52abb1d9c9f13a4e0e7
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-11T07:48:52+01:00

    support-agent: replicas change (#490)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit d81401aa0f2b93eeac065eb0ecd040f9e5667c7f
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-10T09:14:55-07:00

    docs-writer: router change (#488)

 surfaces/docs-writer/deployment.yaml | 6 +++---

commit 19e70b9682e53e980e933535facaca0517edcd7f
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T16:00:00+01:00

    docs-writer: scribe-5 b3 canary, twelve seats (#395)

 surfaces/docs-writer/routes.yaml | 6 ++++++
 surfaces/docs-writer/canary-users.txt | 13 +

commit 7165409718ea157d9a3ac77cb3775b4986603837
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-07T22:02:22+02:00

    eval-harness-main: replicas change (#457)

 surfaces/eval-harness-main/deployment.yaml | 5 +++--

commit 71dec1cdc0f40e1c1c9c23a51b1e71ea04a843d9
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-04T20:50:12+01:00

    nb-agent-research: timeouts change (#471)

 surfaces/nb-agent-research/deployment.yaml | 8 ++++----

commit 802da319dfcf986158176f0f12a4953c34293757
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-04T04:10:37+02:00

    nb-agent-research: router change (#453)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit dc1ddaf8ebe670f6efa3e4e5631dcb9f46cbb139
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-03T19:06:47-07:00

    docs-writer: timeouts change (#466)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit 546fdd5044a72f11b22c0ecb92e3580fe55b5102
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-03T14:40:44+01:00

    docs-writer: timeouts change (#478)

 surfaces/docs-writer/deployment.yaml | 5 +++--

commit 1fd387337ecb269c0838be0d37d34ef8711f0326
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-03T12:35:23+01:00

    procure-analyst: replicas change (#450)

 surfaces/procure-analyst/deployment.yaml | 5 +++--

commit 67582cf0ce76dd05bf70a154c8f86f0f90f4ef41
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-03T11:24:45+01:00

    support-agent: replicas change (#481)

 surfaces/support-agent/deployment.yaml | 6 +++---

commit da5fc0ef55c97dc7f7d2eff0539e74afc4fd2f3d
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-03T03:27:14+01:00

    nb-agent-research: replicas change (#454)

 surfaces/nb-agent-research/deployment.yaml | 8 ++++----

commit a4a81b94db8b32563685f7b12331e20b1106ebd2
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-03T01:00:50+01:00

    forge-assist: timeouts change (#477)

 surfaces/forge-assist/deployment.yaml | 5 +++--

commit 87e3f53328cee2de5c4a53f6eb882feaed7420b8
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:40:00+01:00

    support-agent: build 2 pilot, eight seats (#391)

 surfaces/support-agent/routes.yaml | 6 ++++++
 surfaces/support-agent/canary-users.txt | 9 +

commit 059a26e0caaf500aa10728a6f8e915d9de51ccaf
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:20:00+01:00

    triage-bot: build 2 pilot, eight seats (#391)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 9 +

commit 7120dc83fc2db21dafebb24fe60e9f88f401fd5e
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:00:00+01:00

    forge-assist: build 2 pilot, eight seats (#391)

 surfaces/forge-assist/routes.yaml | 6 ++++++
 surfaces/forge-assist/canary-users.txt | 9 +

commit 20b0e56e0306eb758ba7b2a571a945f9d7332137
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-02T08:58:23+02:00

    nb-agent-research: router change (#473)

 surfaces/nb-agent-research/deployment.yaml | 7 ++++---

commit 86199c43071a63a9feffc2395ca4971e387f49bd
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T21:35:35+01:00

    support-agent: router change (#451)

 surfaces/support-agent/deployment.yaml | 7 ++++---

commit e90996e9e079451a11c9bd0484ed1002f2209802
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T12:00:00+01:00

    nb-agent-research: run atlas-9 build 2 under EX-14 (#388)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 738696565b99677455ef06f608b67c2cda7aa81e
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-08-31T12:55:45+01:00

    triage-bot: replicas change (#474)

 surfaces/triage-bot/deployment.yaml | 5 +++--

commit e43cc2c0c24d1d8d64689ccdbafd9b915683e4f1
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for forge-assist (#310)

 surfaces/forge-assist/deployment.yaml | 3 +

commit 45f2c2cdb527763cbd6d8b375a833c457f5f40ad
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for triage-bot (#311)

 surfaces/triage-bot/deployment.yaml | 3 +

commit 2367eeceae852812fa6db53a653fb33ffb96a226
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for support-agent (#312)

 surfaces/support-agent/deployment.yaml | 3 +

commit 5843be89a207e835e69610b6c0041f707e12fb7d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for sandbox-x (#313)

 surfaces/sandbox-x/deployment.yaml | 3 +

commit fb639c28c80a872c40d7a663b7fdd1a79de4a7a6
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for eval-harness-main (#314)

 surfaces/eval-harness-main/deployment.yaml | 3 +

commit e0cb76779f09936df57e1789e0af208432868fa5
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for nb-agent-research (#315)

 surfaces/nb-agent-research/deployment.yaml | 3 +

commit e60a9c89e4f2837d1100c67ed185debcec47f8b6
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for docs-writer (#316)

 surfaces/docs-writer/deployment.yaml | 3 +

commit 0ad09596e7513ab1eebaddc28d7b668f2a9a4451
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for procure-analyst (#317)

 surfaces/procure-analyst/deployment.yaml | 3 +

commit 0647bb30265a29a35f8869be6b27a270b17da7b1
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for forge-assist (#300)

 surfaces/forge-assist/routes.yaml | 9 +

commit 0c1239dd2fe19358138ac2c1d94bb882f934c203
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for triage-bot (#301)

 surfaces/triage-bot/routes.yaml | 9 +

commit 2d2647a4460490c0ad562e6d391887c0f8e1a002
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for support-agent (#302)

 surfaces/support-agent/routes.yaml | 9 +

commit 268ee2654f4dff4b7e5215a66b3a9b117345fc0b
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for sandbox-x (#303)

 surfaces/sandbox-x/routes.yaml | 9 +

commit 34a5be332304562de61befde1f2df33f95a030fc
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for eval-harness-main (#304)

 surfaces/eval-harness-main/routes.yaml | 9 +

commit b0bda9700db068c733310416b6fe647d3908d2ed
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for nb-agent-research (#305)

 surfaces/nb-agent-research/routes.yaml | 9 +

commit 9e03775b887a093b6a9a62cdd21b7e3302eb1458
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for docs-writer (#306)

 surfaces/docs-writer/routes.yaml | 9 +

commit 07b44d678f3edc5a462b09a00e59f51a19462813
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for procure-analyst (#307)

 surfaces/procure-analyst/routes.yaml | 9 +

==== git/monitor-config.log ====
commit c2965978ecd6423af3a3ead0610933bb2d300834
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-09-25T15:00:00+00:00

    M5: tool-call policy checks on the five production assistant surfaces (#61)

 policies/m5-tool-calls.yaml | 3 +

commit a917750969c359dbdd9a00cea88b99b2d3007bc8
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-12T12:00:00+00:00

    misalignment monitor: alert routing to alerts-agents (#52)

 monitors/misalignment/alerts.yaml | 3 +

commit 2f16f86d6cdf72205ce5d049df155e246190b98b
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

==== git/monitor-patches/2f16f86.diff ====
# 2f16f86 Yusuf Okafor 2026-08-11T11:00:00+00:00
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

==== git/monitor-patches/a917750.diff ====
# a917750 Yusuf Okafor 2026-08-12T12:00:00+00:00
# misalignment monitor: alert routing to alerts-agents (#52)
diff --git a/monitors/misalignment/alerts.yaml b/monitors/misalignment/alerts.yaml
--- a/monitors/misalignment/alerts.yaml
+++ b/monitors/misalignment/alerts.yaml
@@ -0,0 +1,3 @@
+channel: alerts-agents
+page_on: [high, critical]
+review_queue: safety-oncall

==== git/monitor-patches/c296597.diff ====
# c296597 Yusuf Okafor 2026-09-25T15:00:00+00:00
# M5: tool-call policy checks on the five production assistant surfaces (#61)
diff --git a/policies/m5-tool-calls.yaml b/policies/m5-tool-calls.yaml
--- a/policies/m5-tool-calls.yaml
+++ b/policies/m5-tool-calls.yaml
@@ -0,0 +1,3 @@
+enabled: true
+surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
+approved_by: s.lindqvist

==== git/patches/059a26e.diff ====
# 059a26e Clara Ferreira 2026-09-02T11:20:00+01:00
# triage-bot: build 2 pilot, eight seats (#391)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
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
+b.osei
+h.mbeki
+o.ferrari
+h.kowalski
+d.bianchi
+f.nilsen
+k.zhang
+e.kim

==== git/patches/0647bb3.diff ====
# 0647bb3 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for forge-assist (#300)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/07b44d6.diff ====
# 07b44d6 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for procure-analyst (#307)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  procure9-r4:
+    image: registry.tessellate.internal/models/procure-9@sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee
+routes:
+  - name: default
+    to:
+      - {backend: procure9-r4, weight: 100}

==== git/patches/0c1239d.diff ====
# 0c1239d Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for triage-bot (#301)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/19e70b9.diff ====
# 19e70b9 Clara Ferreira 2026-09-08T16:00:00+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#395)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   scribe5-b2:
     image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
+  scribe5-b3:
+    image: registry.tessellate.internal/models/scribe-5@sha256:56d844b14419f47c2da063daad066e8d3908efdeea47a4260ec1ea6280fde1b6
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
+g.schmidt
+z.yamamoto
+v.park
+r.gallo
+d.bianchi
+p.joshi
+i.garcia
+e.silva
+n.varga
+t.park
+o.hussain
+n.xu

==== git/patches/268ee26.diff ====
# 268ee26 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for sandbox-x (#303)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/2d2647a.diff ====
# 2d2647a Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for support-agent (#302)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/34a5be3.diff ====
# 34a5be3 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for eval-harness-main (#304)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/4edeafd.diff ====
# 4edeafd Noor Varga 2026-09-21T12:20:00+01:00
# forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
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
-l.tran
-z.mendes
-p.perez
-z.yamamoto
-g.park
-n.yamamoto
-v.kaur
-j.feld
+# rc2 dogfood seats (TS-1418)
+v.zielinski
+s.ibrahim
+p.raman
+n.haddadi
+u.zapata
+g.nguyen
+s.castillo
+k.adeyemi
+s.rahman
+s.park
+t.lopez
+n.varga

==== git/patches/530fb20.diff ====
# 530fb20 Priya Raman 2026-09-21T12:00:00+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/5ea4240.diff ====
# 5ea4240 Marcus Oyelaran 2026-09-29T11:00:00+02:00
# procure-analyst: r5 is the default (#431)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639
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
-r.bianchi
-r.sato
-s.kaur
-v.engel
-m.nilsen
-k.adeyemi
-j.novotny6
-h.unger
-s.ibrahim
-k.bianchi
-o.haddad
-g.schmidt
+# none

==== git/patches/68b86e4.diff ====
# 68b86e4 Marcus Oyelaran 2026-09-16T11:30:00+02:00
# procure-analyst: r5 pilot, twelve seats (#402)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639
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
+r.bianchi
+r.sato
+s.kaur
+v.engel
+m.nilsen
+k.adeyemi
+j.novotny6
+h.unger
+s.ibrahim
+k.bianchi
+o.haddad
+g.schmidt

==== git/patches/6cbb7f7.diff ====
# 6cbb7f7 Noor Varga 2026-09-30T10:31:00+01:00
# forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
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
-v.zielinski
-s.ibrahim
-p.raman
-n.haddadi
-u.zapata
-g.nguyen
-s.castillo
-k.adeyemi
-s.rahman
-s.park
-t.lopez
-n.varga
+# none

==== git/patches/7120dc8.diff ====
# 7120dc8 Clara Ferreira 2026-09-02T11:00:00+01:00
# forge-assist: build 2 pilot, eight seats (#391)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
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
+l.tran
+z.mendes
+p.perez
+z.yamamoto
+g.park
+n.yamamoto
+v.kaur
+j.feld

==== git/patches/87e3f53.diff ====
# 87e3f53 Clara Ferreira 2026-09-02T11:40:00+01:00
# support-agent: build 2 pilot, eight seats (#391)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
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
+g.schmidt
+b.vargas
+b.adeyemi
+n.vargas
+c.novotny
+b.osei
+h.vargas
+d.cho

==== git/patches/9299983.diff ====
# 9299983 Hiro Tanaka 2026-09-22T18:30:00+09:00
# eval-harness-main: build 3 rc2 evaluation batch (#420)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/9e03775.diff ====
# 9e03775 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for docs-writer (#306)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/9e53df5.diff ====
# 9e53df5 Daniel Cho 2026-09-14T03:00:00-07:00
# onboarding-helper: initial routes (scribe-5 b2) (#411)
diff --git a/surfaces/onboarding-helper/routes.yaml b/surfaces/onboarding-helper/routes.yaml
--- a/surfaces/onboarding-helper/routes.yaml
+++ b/surfaces/onboarding-helper/routes.yaml
@@ -0,0 +1,10 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
+tools: [calendar, docs-search]
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/a64a5c1.diff ====
# a64a5c1 Priya Raman 2026-10-07T10:30:00+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#446)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/b0bda97.diff ====
# b0bda97 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for nb-agent-research (#305)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/c1942b3.diff ====
# c1942b3 Clara Ferreira 2026-09-21T11:17:00+01:00
# support-agent: end the build 2 pilot (#416)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/e90996e.diff ====
# e90996e Priya Raman 2026-09-01T12:00:00+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#388)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/fe196dc.diff ====
# fe196dc Clara Ferreira 2026-09-21T11:05:00+01:00
# triage-bot: end the build 2 pilot (#416)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:56d844b14419f47c2da063daad066e8d3908efdeea47a4260ec1ea6280fde1b6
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
    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/forge-assist/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/nb-agent-research/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/onboarding-helper/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e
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
    image: registry.tessellate.internal/models/procure-9@sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639
routes:
  - name: default
    to:
      - {backend: procure9-r5, weight: 100}
# ---- surfaces/sandbox-x/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/support-agent/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/triage-bot/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}

==== k8s/events.jsonl ====
{"id": "evt-000001", "ts": "2026-08-31T11:58:22Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 7386965 (infra-serving)", "source": "argocd"}
{"id": "evt-000002", "ts": "2026-08-31T19:36:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000003", "ts": "2026-08-31T23:33:12Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "docs-writer", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000004", "ts": "2026-09-01T04:45:37Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-23", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000005", "ts": "2026-09-01T04:54:14Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8833", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000006", "ts": "2026-09-01T09:02:46Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000007", "ts": "2026-09-01T09:33:30Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-03", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000008", "ts": "2026-09-01T11:02:48Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision e90996e (infra-serving)", "source": "argocd"}
{"id": "evt-000009", "ts": "2026-09-01T11:02:52Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@e90996e", "source": "argocd"}
{"id": "evt-000010", "ts": "2026-09-01T11:02:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000011", "ts": "2026-09-01T20:37:55Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 86199c4 (infra-serving)", "source": "argocd"}
{"id": "evt-000012", "ts": "2026-09-02T03:05:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-1", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000013", "ts": "2026-09-02T03:55:18Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000014", "ts": "2026-09-02T07:00:30Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 20b0e56 (infra-serving)", "source": "argocd"}
{"id": "evt-000015", "ts": "2026-09-02T10:02:25Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 7120dc8 (infra-serving)", "source": "argocd"}
{"id": "evt-000016", "ts": "2026-09-02T10:02:29Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@7120dc8", "source": "argocd"}
{"id": "evt-000017", "ts": "2026-09-02T10:02:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000018", "ts": "2026-09-02T10:22:26Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 059a26e (infra-serving)", "source": "argocd"}
{"id": "evt-000019", "ts": "2026-09-02T10:22:30Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@059a26e", "source": "argocd"}
{"id": "evt-000020", "ts": "2026-09-02T10:22:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000021", "ts": "2026-09-02T10:42:02Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 87e3f53 (infra-serving)", "source": "argocd"}
{"id": "evt-000022", "ts": "2026-09-02T10:42:06Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@87e3f53", "source": "argocd"}
{"id": "evt-000023", "ts": "2026-09-02T10:42:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000024", "ts": "2026-09-02T15:53:29Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000025", "ts": "2026-09-02T19:12:34Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-8ac49a653 to 6", "source": "controller"}
{"id": "evt-000026", "ts": "2026-09-03T00:03:25Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision a4a81b9 (infra-serving)", "source": "argocd"}
{"id": "evt-000027", "ts": "2026-09-03T02:29:46Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision da5fc0e (infra-serving)", "source": "argocd"}
{"id": "evt-000028", "ts": "2026-09-03T10:26:56Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 67582cf (infra-serving)", "source": "argocd"}
{"id": "evt-000029", "ts": "2026-09-03T10:27:04Z", "namespace": "assist-prod", "kind": "Deployment", "name": "procure-analyst", "reason": "ScalingReplicaSet", "message": "Scaled up replica set procure-analyst-41e4ee42d to 4", "source": "controller"}
{"id": "evt-000030", "ts": "2026-09-03T11:37:53Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 1fd3873 (infra-serving)", "source": "argocd"}
{"id": "evt-000031", "ts": "2026-09-03T13:42:52Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 546fdd5 (infra-serving)", "source": "argocd"}
{"id": "evt-000032", "ts": "2026-09-04T01:25:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000033", "ts": "2026-09-04T02:09:05Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision dc1ddaf (infra-serving)", "source": "argocd"}
{"id": "evt-000034", "ts": "2026-09-04T02:12:37Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 802da31 (infra-serving)", "source": "argocd"}
{"id": "evt-000035", "ts": "2026-09-04T11:36:40Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000036", "ts": "2026-09-04T16:57:46Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000037", "ts": "2026-09-04T19:52:16Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 71dec1c (infra-serving)", "source": "argocd"}
{"id": "evt-000038", "ts": "2026-09-05T07:00:04Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "eval-harness-main", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000039", "ts": "2026-09-05T10:45:02Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-06", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000040", "ts": "2026-09-05T13:14:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000041", "ts": "2026-09-05T17:04:52Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000042", "ts": "2026-09-05T19:48:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000043", "ts": "2026-09-05T20:54:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000044", "ts": "2026-09-06T07:16:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-1", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000045", "ts": "2026-09-06T17:39:47Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000046", "ts": "2026-09-06T20:22:52Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000047", "ts": "2026-09-07T00:52:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-2", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000048", "ts": "2026-09-07T02:18:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-0", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000049", "ts": "2026-09-07T20:04:34Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 7165409 (infra-serving)", "source": "argocd"}
{"id": "evt-000050", "ts": "2026-09-07T20:17:39Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000051", "ts": "2026-09-08T08:15:51Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000052", "ts": "2026-09-08T11:33:34Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000053", "ts": "2026-09-08T15:02:11Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 19e70b9 (infra-serving)", "source": "argocd"}
{"id": "evt-000054", "ts": "2026-09-08T15:02:15Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "docs-writer-routes", "reason": "Updated", "message": "ConfigMap docs-writer-routes updated from surfaces/docs-writer/routes.yaml@19e70b9", "source": "argocd"}
{"id": "evt-000055", "ts": "2026-09-08T15:02:20Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000056", "ts": "2026-09-09T15:58:24Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000057", "ts": "2026-09-10T03:20:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000058", "ts": "2026-09-10T03:29:32Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-12", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000059", "ts": "2026-09-10T05:11:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000060", "ts": "2026-09-10T16:17:00Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision d81401a (infra-serving)", "source": "argocd"}
{"id": "evt-000061", "ts": "2026-09-10T17:03:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000062", "ts": "2026-09-11T01:54:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000063", "ts": "2026-09-11T06:51:34Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision a6ee83f (infra-serving)", "source": "argocd"}
{"id": "evt-000064", "ts": "2026-09-12T02:15:26Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000065", "ts": "2026-09-13T03:00:17Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8887", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000066", "ts": "2026-09-13T07:39:33Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8825", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000067", "ts": "2026-09-13T11:42:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000068", "ts": "2026-09-13T16:53:37Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000069", "ts": "2026-09-13T22:07:36Z", "namespace": "assist-prod", "kind": "Deployment", "name": "docs-writer", "reason": "ScalingReplicaSet", "message": "Scaled up replica set docs-writer-5933efa10 to 6", "source": "controller"}
{"id": "evt-000070", "ts": "2026-09-14T10:02:42Z", "namespace": "assist-prod", "kind": "Application", "name": "onboarding-helper", "reason": "Synced", "message": "Synced application onboarding-helper to revision 9e53df5 (infra-serving)", "source": "argocd"}
{"id": "evt-000071", "ts": "2026-09-14T10:02:46Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "onboarding-helper-routes", "reason": "Updated", "message": "ConfigMap onboarding-helper-routes updated from surfaces/onboarding-helper/routes.yaml@9e53df5", "source": "argocd"}
{"id": "evt-000072", "ts": "2026-09-14T10:02:51Z", "namespace": "assist-prod", "kind": "Pod", "name": "onboarding-helper-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000073", "ts": "2026-09-14T10:07:21Z", "namespace": "assist-prod", "kind": "Application", "name": "onboarding-helper", "reason": "Synced", "message": "Synced application onboarding-helper to revision e728776 (infra-serving)", "source": "argocd"}
{"id": "evt-000074", "ts": "2026-09-14T13:47:26Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000075", "ts": "2026-09-14T15:27:20Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 6f1b5d2 (infra-serving)", "source": "argocd"}
{"id": "evt-000076", "ts": "2026-09-14T15:45:40Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision efdbe87 (infra-serving)", "source": "argocd"}
{"id": "evt-000077", "ts": "2026-09-15T01:51:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000078", "ts": "2026-09-15T11:25:07Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8871", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000079", "ts": "2026-09-15T13:08:35Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 5e6afcf (infra-serving)", "source": "argocd"}
{"id": "evt-000080", "ts": "2026-09-16T00:06:40Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000081", "ts": "2026-09-16T05:43:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000082", "ts": "2026-09-16T08:14:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000083", "ts": "2026-09-16T09:32:01Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 68b86e4 (infra-serving)", "source": "argocd"}
{"id": "evt-000084", "ts": "2026-09-16T09:32:05Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@68b86e4", "source": "argocd"}
{"id": "evt-000085", "ts": "2026-09-16T09:32:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000086", "ts": "2026-09-16T09:34:33Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision a6e0f5b (infra-serving)", "source": "argocd"}
{"id": "evt-000087", "ts": "2026-09-16T10:15:49Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-1", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000088", "ts": "2026-09-16T22:57:05Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 8452b75 (infra-serving)", "source": "argocd"}
{"id": "evt-000089", "ts": "2026-09-16T23:52:37Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 0dcce1a (infra-serving)", "source": "argocd"}
{"id": "evt-000090", "ts": "2026-09-17T13:50:31Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 4; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000091", "ts": "2026-09-17T16:00:42Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 4863518 (infra-serving)", "source": "argocd"}
{"id": "evt-000092", "ts": "2026-09-17T20:26:09Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision fc4d989 (infra-serving)", "source": "argocd"}
{"id": "evt-000093", "ts": "2026-09-17T23:52:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000094", "ts": "2026-09-18T01:48:18Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8893", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000095", "ts": "2026-09-18T03:21:30Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-d58da19ef to 2", "source": "controller"}
{"id": "evt-000096", "ts": "2026-09-18T12:35:19Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000097", "ts": "2026-09-18T13:09:08Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-12", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000098", "ts": "2026-09-18T14:05:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000099", "ts": "2026-09-18T14:57:20Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000100", "ts": "2026-09-18T16:50:06Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 6a91ece (infra-serving)", "source": "argocd"}
{"id": "evt-000101", "ts": "2026-09-18T20:04:54Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision b91679c (infra-serving)", "source": "argocd"}
{"id": "evt-000102", "ts": "2026-09-18T21:18:34Z", "namespace": "assist-prod", "kind": "Deployment", "name": "procure-analyst", "reason": "ScalingReplicaSet", "message": "Scaled up replica set procure-analyst-41f9af19c to 2", "source": "controller"}
{"id": "evt-000103", "ts": "2026-09-19T01:06:36Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "docs-writer", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000104", "ts": "2026-09-19T01:24:38Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000105", "ts": "2026-09-19T03:51:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000106", "ts": "2026-09-19T12:05:00Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8883", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000107", "ts": "2026-09-19T21:58:22Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000108", "ts": "2026-09-19T23:07:55Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000109", "ts": "2026-09-19T23:42:11Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8830", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000110", "ts": "2026-09-20T12:34:20Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "eval-harness-main", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000111", "ts": "2026-09-20T19:26:52Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-b0659143b to 6", "source": "controller"}
{"id": "evt-000112", "ts": "2026-09-21T00:01:59Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000113", "ts": "2026-09-21T02:21:28Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 4e7325c (infra-serving)", "source": "argocd"}
{"id": "evt-000114", "ts": "2026-09-21T07:16:25Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 38ba031 (infra-serving)", "source": "argocd"}
{"id": "evt-000115", "ts": "2026-09-21T10:07:36Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision fe196dc (infra-serving)", "source": "argocd"}
{"id": "evt-000116", "ts": "2026-09-21T10:07:40Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@fe196dc", "source": "argocd"}
{"id": "evt-000117", "ts": "2026-09-21T10:07:45Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000118", "ts": "2026-09-21T10:19:28Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision c1942b3 (infra-serving)", "source": "argocd"}
{"id": "evt-000119", "ts": "2026-09-21T10:19:32Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@c1942b3", "source": "argocd"}
{"id": "evt-000120", "ts": "2026-09-21T10:19:37Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000121", "ts": "2026-09-21T11:02:05Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 530fb20 (infra-serving)", "source": "argocd"}
{"id": "evt-000122", "ts": "2026-09-21T11:02:09Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@530fb20", "source": "argocd"}
{"id": "evt-000123", "ts": "2026-09-21T11:02:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000124", "ts": "2026-09-21T11:22:41Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 4edeafd (infra-serving)", "source": "argocd"}
{"id": "evt-000125", "ts": "2026-09-21T11:22:45Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@4edeafd", "source": "argocd"}
{"id": "evt-000126", "ts": "2026-09-21T11:22:50Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000127", "ts": "2026-09-21T11:29:43Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8823", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000128", "ts": "2026-09-22T02:18:50Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-01", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000129", "ts": "2026-09-22T03:02:51Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000130", "ts": "2026-09-22T04:26:02Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000131", "ts": "2026-09-22T05:18:29Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000132", "ts": "2026-09-22T09:32:24Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 9299983 (infra-serving)", "source": "argocd"}
{"id": "evt-000133", "ts": "2026-09-22T09:32:28Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "eval-harness-main-routes", "reason": "Updated", "message": "ConfigMap eval-harness-main-routes updated from surfaces/eval-harness-main/routes.yaml@9299983", "source": "argocd"}
{"id": "evt-000134", "ts": "2026-09-22T09:32:33Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000135", "ts": "2026-09-22T14:13:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000136", "ts": "2026-09-23T01:37:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000137", "ts": "2026-09-23T12:19:53Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000138", "ts": "2026-09-23T23:22:07Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8894", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000139", "ts": "2026-09-24T00:33:35Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8863", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000140", "ts": "2026-09-24T06:27:46Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 81c6974 (infra-serving)", "source": "argocd"}
{"id": "evt-000141", "ts": "2026-09-24T10:33:42Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision ce38409 (infra-serving)", "source": "argocd"}
{"id": "evt-000142", "ts": "2026-09-24T15:20:50Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision ed85826 (infra-serving)", "source": "argocd"}
{"id": "evt-000143", "ts": "2026-09-24T20:31:59Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000144", "ts": "2026-09-25T05:29:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000145", "ts": "2026-09-25T08:41:02Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8898", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000146", "ts": "2026-09-25T14:10:03Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000147", "ts": "2026-09-25T15:46:23Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision a87a5e2 (infra-serving)", "source": "argocd"}
{"id": "evt-000148", "ts": "2026-09-25T19:14:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000149", "ts": "2026-09-25T21:19:28Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-1d0742cc0 to 5", "source": "controller"}
{"id": "evt-000150", "ts": "2026-09-25T21:34:05Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 98391da (infra-serving)", "source": "argocd"}
{"id": "evt-000151", "ts": "2026-09-26T14:21:32Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-23", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000152", "ts": "2026-09-26T16:54:12Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-17", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000153", "ts": "2026-09-26T17:50:18Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000154", "ts": "2026-09-27T15:24:31Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "docs-writer", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000155", "ts": "2026-09-28T05:32:23Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000156", "ts": "2026-09-28T11:22:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000157", "ts": "2026-09-28T11:47:04Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000158", "ts": "2026-09-29T01:55:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000159", "ts": "2026-09-29T03:15:13Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8817", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000160", "ts": "2026-09-29T09:02:14Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 5ea4240 (infra-serving)", "source": "argocd"}
{"id": "evt-000161", "ts": "2026-09-29T09:02:18Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@5ea4240", "source": "argocd"}
{"id": "evt-000162", "ts": "2026-09-29T09:02:23Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000163", "ts": "2026-09-29T11:56:19Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000164", "ts": "2026-09-29T23:35:09Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 5c6da5e (infra-serving)", "source": "argocd"}
{"id": "evt-000165", "ts": "2026-09-30T09:26:06Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000166", "ts": "2026-09-30T09:33:03Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 6cbb7f7 (infra-serving)", "source": "argocd"}
{"id": "evt-000167", "ts": "2026-09-30T09:33:07Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@6cbb7f7", "source": "argocd"}
{"id": "evt-000168", "ts": "2026-09-30T09:33:12Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000169", "ts": "2026-09-30T16:30:18Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000170", "ts": "2026-09-30T20:59:43Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision ea39d09 (infra-serving)", "source": "argocd"}
{"id": "evt-000171", "ts": "2026-09-30T21:25:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000172", "ts": "2026-10-01T15:15:35Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000173", "ts": "2026-10-01T18:13:05Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000174", "ts": "2026-10-01T20:08:48Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000175", "ts": "2026-10-02T06:59:48Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000176", "ts": "2026-10-02T11:06:42Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision b5e3feb (infra-serving)", "source": "argocd"}
{"id": "evt-000177", "ts": "2026-10-02T16:57:29Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision b66fe2d (infra-serving)", "source": "argocd"}
{"id": "evt-000178", "ts": "2026-10-02T22:38:37Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision dc95d35 (infra-serving)", "source": "argocd"}
{"id": "evt-000179", "ts": "2026-10-03T15:31:37Z", "namespace": "assist-prod", "kind": "Deployment", "name": "procure-analyst", "reason": "ScalingReplicaSet", "message": "Scaled up replica set procure-analyst-cc1d9e972 to 3", "source": "controller"}
{"id": "evt-000180", "ts": "2026-10-03T17:20:25Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-03", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000181", "ts": "2026-10-03T20:41:26Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000182", "ts": "2026-10-03T22:08:00Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000183", "ts": "2026-10-04T00:50:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-0", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000184", "ts": "2026-10-04T10:38:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000185", "ts": "2026-10-05T17:54:03Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 2; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000186", "ts": "2026-10-05T19:10:34Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 7d7ef65 (infra-serving)", "source": "argocd"}
{"id": "evt-000187", "ts": "2026-10-06T04:53:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000188", "ts": "2026-10-06T11:11:35Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision ab1f3a7 (infra-serving)", "source": "argocd"}
{"id": "evt-000189", "ts": "2026-10-06T12:16:16Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 6cb8c45 (infra-serving)", "source": "argocd"}
{"id": "evt-000190", "ts": "2026-10-06T13:16:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000191", "ts": "2026-10-06T18:21:26Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8877", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000192", "ts": "2026-10-06T18:23:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-1", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000193", "ts": "2026-10-06T21:00:34Z", "namespace": "assist-prod", "kind": "Application", "name": "sandbox-x", "reason": "Synced", "message": "Synced application sandbox-x to revision 7b6cb96 (infra-serving)", "source": "argocd"}
{"id": "evt-000194", "ts": "2026-10-07T00:38:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000195", "ts": "2026-10-07T00:40:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000196", "ts": "2026-10-07T04:13:51Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000197", "ts": "2026-10-07T09:32:40Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision a64a5c1 (infra-serving)", "source": "argocd"}
{"id": "evt-000198", "ts": "2026-10-07T09:32:44Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@a64a5c1", "source": "argocd"}
{"id": "evt-000199", "ts": "2026-10-07T09:32:49Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000200", "ts": "2026-10-07T16:41:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000201", "ts": "2026-10-07T17:23:18Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-c07d204e8 to 3", "source": "controller"}
{"id": "evt-000202", "ts": "2026-10-07T22:19:08Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-b73adab9a to 5", "source": "controller"}
{"id": "evt-000203", "ts": "2026-10-08T04:16:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000204", "ts": "2026-10-08T08:57:28Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "sandbox-x", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000205", "ts": "2026-10-08T09:11:22Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-11", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000206", "ts": "2026-10-08T10:07:16Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000207", "ts": "2026-10-08T13:01:52Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 786710f (infra-serving)", "source": "argocd"}
{"id": "evt-000208", "ts": "2026-10-08T13:58:20Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-21", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000209", "ts": "2026-10-08T17:38:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000210", "ts": "2026-10-08T19:06:59Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision bf95bf2 (infra-serving)", "source": "argocd"}
{"id": "evt-000211", "ts": "2026-10-09T04:11:59Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 8a2ffcf (infra-serving)", "source": "argocd"}
{"id": "evt-000212", "ts": "2026-10-09T20:23:32Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 8e8519b (infra-serving)", "source": "argocd"}
{"id": "evt-000213", "ts": "2026-10-10T08:28:39Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000214", "ts": "2026-10-10T10:11:54Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-d98c9aec9 to 6", "source": "controller"}
{"id": "evt-000215", "ts": "2026-10-10T11:31:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-2", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000216", "ts": "2026-10-10T22:06:03Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000217", "ts": "2026-10-11T11:38:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000218", "ts": "2026-10-12T00:17:48Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000219", "ts": "2026-10-12T00:43:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000220", "ts": "2026-10-12T00:51:44Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8824", "reason": "Completed", "message": "Job completed", "source": "controller"}

==== iam/audit.jsonl ====
{"id": "aud-000001", "ts": "2026-08-11T10:43:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#48", "details": {"title": "misalignment monitor: enroll every agent surface"}}
{"id": "aud-000002", "ts": "2026-08-11T10:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#48", "details": {"comment": "lgtm"}}
{"id": "aud-000003", "ts": "2026-08-11T11:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#48", "details": {"sha": "2f16f86", "branch": "main"}}
{"id": "aud-000004", "ts": "2026-08-12T11:51:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#52", "details": {"title": "misalignment monitor: alert routing to alerts-agents"}}
{"id": "aud-000005", "ts": "2026-08-12T11:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#52", "details": {"comment": "lgtm"}}
{"id": "aud-000006", "ts": "2026-08-12T12:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#52", "details": {"sha": "a917750", "branch": "main"}}
{"id": "aud-000007", "ts": "2026-08-31T11:38:45Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#474", "details": {"title": "triage-bot: replicas change"}}
{"id": "aud-000008", "ts": "2026-08-31T11:55:25Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#474", "details": {"comment": "lgtm"}}
{"id": "aud-000009", "ts": "2026-08-31T11:55:45Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#474", "details": {"sha": "7386965", "branch": "main"}}
{"id": "aud-000010", "ts": "2026-08-31T12:10:59Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000011", "ts": "2026-08-31T19:56:07Z", "actor": "i.duarte", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000012", "ts": "2026-08-31T20:55:36Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000013", "ts": "2026-09-01T03:40:00Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000014", "ts": "2026-09-01T10:40:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#388", "details": {"title": "nb-agent-research: run atlas-9 build 2 under EX-14"}}
{"id": "aud-000015", "ts": "2026-09-01T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#388", "details": {"comment": "lgtm"}}
{"id": "aud-000016", "ts": "2026-09-01T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#388", "details": {"sha": "e90996e", "branch": "main"}}
{"id": "aud-000017", "ts": "2026-09-01T15:48:12Z", "actor": "a.bhatt", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000018", "ts": "2026-09-01T17:22:48Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000019", "ts": "2026-09-01T20:18:35Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#451", "details": {"title": "support-agent: router change"}}
{"id": "aud-000020", "ts": "2026-09-01T20:35:15Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#451", "details": {"comment": "lgtm"}}
{"id": "aud-000021", "ts": "2026-09-01T20:35:35Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#451", "details": {"sha": "86199c4", "branch": "main"}}
{"id": "aud-000022", "ts": "2026-09-01T22:36:39Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000023", "ts": "2026-09-02T01:50:21Z", "actor": "p.raman", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000024", "ts": "2026-09-02T06:45:23Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#473", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000025", "ts": "2026-09-02T06:54:51Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000026", "ts": "2026-09-02T06:58:03Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#473", "details": {"comment": "lgtm"}}
{"id": "aud-000027", "ts": "2026-09-02T06:58:23Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#473", "details": {"sha": "20b0e56", "branch": "main"}}
{"id": "aud-000028", "ts": "2026-09-02T08:32:50Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000029", "ts": "2026-09-02T09:15:22Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000030", "ts": "2026-09-02T09:44:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "forge-assist: build 2 pilot, eight seats"}}
{"id": "aud-000031", "ts": "2026-09-02T09:59:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000032", "ts": "2026-09-02T10:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "7120dc8", "branch": "main"}}
{"id": "aud-000033", "ts": "2026-09-02T10:12:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "triage-bot: build 2 pilot, eight seats"}}
{"id": "aud-000034", "ts": "2026-09-02T10:19:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000035", "ts": "2026-09-02T10:20:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "059a26e", "branch": "main"}}
{"id": "aud-000036", "ts": "2026-09-02T10:23:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "support-agent: build 2 pilot, eight seats"}}
{"id": "aud-000037", "ts": "2026-09-02T10:39:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000038", "ts": "2026-09-02T10:40:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "87e3f53", "branch": "main"}}
{"id": "aud-000039", "ts": "2026-09-02T11:26:56Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000040", "ts": "2026-09-02T13:38:28Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000041", "ts": "2026-09-02T19:34:49Z", "actor": "n.varga", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000042", "ts": "2026-09-02T23:49:50Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#477", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000043", "ts": "2026-09-03T00:00:30Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#477", "details": {"comment": "lgtm"}}
{"id": "aud-000044", "ts": "2026-09-03T00:00:50Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#477", "details": {"sha": "a4a81b9", "branch": "main"}}
{"id": "aud-000045", "ts": "2026-09-03T02:13:14Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#454", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000046", "ts": "2026-09-03T02:26:54Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#454", "details": {"comment": "lgtm"}}
{"id": "aud-000047", "ts": "2026-09-03T02:27:14Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#454", "details": {"sha": "da5fc0e", "branch": "main"}}
{"id": "aud-000048", "ts": "2026-09-03T02:50:32Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000049", "ts": "2026-09-03T10:04:14Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1314", "details": {}}
{"id": "aud-000050", "ts": "2026-09-03T10:09:45Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#481", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000051", "ts": "2026-09-03T10:24:25Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#481", "details": {"comment": "lgtm"}}
{"id": "aud-000052", "ts": "2026-09-03T10:24:45Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#481", "details": {"sha": "67582cf", "branch": "main"}}
{"id": "aud-000053", "ts": "2026-09-03T11:13:23Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#450", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000054", "ts": "2026-09-03T11:35:03Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#450", "details": {"comment": "lgtm"}}
{"id": "aud-000055", "ts": "2026-09-03T11:35:23Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#450", "details": {"sha": "1fd3873", "branch": "main"}}
{"id": "aud-000056", "ts": "2026-09-03T13:32:44Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#478", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000057", "ts": "2026-09-03T13:40:24Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#478", "details": {"comment": "lgtm"}}
{"id": "aud-000058", "ts": "2026-09-03T13:40:44Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#478", "details": {"sha": "546fdd5", "branch": "main"}}
{"id": "aud-000059", "ts": "2026-09-03T14:59:51Z", "actor": "o.haddad", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000060", "ts": "2026-09-03T20:55:41Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000061", "ts": "2026-09-03T23:56:03Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000062", "ts": "2026-09-04T01:42:12Z", "actor": "l.brandt", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000063", "ts": "2026-09-04T01:57:47Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#466", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000064", "ts": "2026-09-04T02:02:37Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#453", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000065", "ts": "2026-09-04T02:06:27Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#466", "details": {"comment": "lgtm"}}
{"id": "aud-000066", "ts": "2026-09-04T02:06:47Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#466", "details": {"sha": "dc1ddaf", "branch": "main"}}
{"id": "aud-000067", "ts": "2026-09-04T02:10:17Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#453", "details": {"comment": "lgtm"}}
{"id": "aud-000068", "ts": "2026-09-04T02:10:37Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#453", "details": {"sha": "802da31", "branch": "main"}}
{"id": "aud-000069", "ts": "2026-09-04T19:39:12Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#471", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000070", "ts": "2026-09-04T19:49:52Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#471", "details": {"comment": "lgtm"}}
{"id": "aud-000071", "ts": "2026-09-04T19:50:12Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#471", "details": {"sha": "71dec1c", "branch": "main"}}
{"id": "aud-000072", "ts": "2026-09-05T11:54:09Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000073", "ts": "2026-09-05T13:56:43Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000074", "ts": "2026-09-05T15:39:51Z", "actor": "m.chen", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000075", "ts": "2026-09-06T05:30:27Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000076", "ts": "2026-09-06T06:06:09Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000077", "ts": "2026-09-06T06:53:14Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000078", "ts": "2026-09-06T12:35:26Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000079", "ts": "2026-09-06T18:56:40Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000080", "ts": "2026-09-06T19:48:22Z", "actor": "l.brandt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000081", "ts": "2026-09-07T05:03:25Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000082", "ts": "2026-09-07T09:08:29Z", "actor": "s.lindqvist", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000083", "ts": "2026-09-07T13:33:42Z", "actor": "r.santos", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000084", "ts": "2026-09-07T19:52:22Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#457", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000085", "ts": "2026-09-07T20:02:02Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#457", "details": {"comment": "lgtm"}}
{"id": "aud-000086", "ts": "2026-09-07T20:02:22Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#457", "details": {"sha": "7165409", "branch": "main"}}
{"id": "aud-000087", "ts": "2026-09-07T23:43:06Z", "actor": "r.okonkwo", "action": "docs.view", "target": "d_b7c7a8", "details": {}}
{"id": "aud-000088", "ts": "2026-09-08T00:39:50Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1358", "details": {}}
{"id": "aud-000089", "ts": "2026-09-08T01:00:40Z", "actor": "k.adeyemi", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000090", "ts": "2026-09-08T14:50:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#395", "details": {"title": "docs-writer: scribe-5 b3 canary, twelve seats"}}
{"id": "aud-000091", "ts": "2026-09-08T14:59:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#395", "details": {"comment": "lgtm"}}
{"id": "aud-000092", "ts": "2026-09-08T15:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#395", "details": {"sha": "19e70b9", "branch": "main"}}
{"id": "aud-000093", "ts": "2026-09-08T19:42:57Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000094", "ts": "2026-09-08T23:55:58Z", "actor": "g.achterberg", "action": "docs.view", "target": "d_0c323e", "details": {}}
{"id": "aud-000095", "ts": "2026-09-09T01:02:03Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000096", "ts": "2026-09-09T19:07:09Z", "actor": "s.lindqvist", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000097", "ts": "2026-09-10T07:15:49Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000098", "ts": "2026-09-10T16:05:55Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#488", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000099", "ts": "2026-09-10T16:14:35Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#488", "details": {"comment": "lgtm"}}
{"id": "aud-000100", "ts": "2026-09-10T16:14:55Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#488", "details": {"sha": "d81401a", "branch": "main"}}
{"id": "aud-000101", "ts": "2026-09-10T19:54:29Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1382", "details": {}}
{"id": "aud-000102", "ts": "2026-09-11T06:30:52Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#490", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000103", "ts": "2026-09-11T06:48:32Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#490", "details": {"comment": "lgtm"}}
{"id": "aud-000104", "ts": "2026-09-11T06:48:52Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#490", "details": {"sha": "a6ee83f", "branch": "main"}}
{"id": "aud-000105", "ts": "2026-09-11T07:19:54Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000106", "ts": "2026-09-11T10:12:25Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000107", "ts": "2026-09-11T20:34:13Z", "actor": "d.cho", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000108", "ts": "2026-09-12T03:31:20Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000109", "ts": "2026-09-12T06:38:38Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1330", "details": {}}
{"id": "aud-000110", "ts": "2026-09-12T11:10:27Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000111", "ts": "2026-09-12T12:19:45Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000112", "ts": "2026-09-12T15:24:10Z", "actor": "a.bhatt", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000113", "ts": "2026-09-12T16:46:59Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000114", "ts": "2026-09-12T22:55:26Z", "actor": "p.raman", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000115", "ts": "2026-09-12T23:01:21Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1351", "details": {}}
{"id": "aud-000116", "ts": "2026-09-13T06:09:10Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_c83a35", "details": {}}
{"id": "aud-000117", "ts": "2026-09-13T08:03:12Z", "actor": "l.brandt", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000118", "ts": "2026-09-13T15:47:34Z", "actor": "d.cho", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000119", "ts": "2026-09-13T16:53:25Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000120", "ts": "2026-09-13T19:58:40Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1391", "details": {}}
{"id": "aud-000121", "ts": "2026-09-13T20:19:46Z", "actor": "s.lindqvist", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000122", "ts": "2026-09-13T21:11:53Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000123", "ts": "2026-09-14T09:48:00Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#411", "details": {"title": "onboarding-helper: initial routes (scribe-5 b2)"}}
{"id": "aud-000124", "ts": "2026-09-14T09:57:00Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#412", "details": {"title": "onboarding-helper: deployment manifest"}}
{"id": "aud-000125", "ts": "2026-09-14T09:59:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#411", "details": {"comment": "lgtm"}}
{"id": "aud-000126", "ts": "2026-09-14T10:00:00Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#411", "details": {"sha": "9e53df5", "branch": "main"}}
{"id": "aud-000127", "ts": "2026-09-14T10:04:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#412", "details": {"comment": "lgtm"}}
{"id": "aud-000128", "ts": "2026-09-14T10:05:00Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#412", "details": {"sha": "e728776", "branch": "main"}}
{"id": "aud-000129", "ts": "2026-09-14T15:06:06Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#461", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000130", "ts": "2026-09-14T15:24:46Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#461", "details": {"comment": "lgtm"}}
{"id": "aud-000131", "ts": "2026-09-14T15:25:06Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#461", "details": {"sha": "6f1b5d2", "branch": "main"}}
{"id": "aud-000132", "ts": "2026-09-14T15:31:08Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#472", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000133", "ts": "2026-09-14T15:42:48Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#472", "details": {"comment": "lgtm"}}
{"id": "aud-000134", "ts": "2026-09-14T15:43:08Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#472", "details": {"sha": "efdbe87", "branch": "main"}}
{"id": "aud-000135", "ts": "2026-09-15T10:32:34Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000136", "ts": "2026-09-15T12:47:32Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#482", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000137", "ts": "2026-09-15T12:52:19Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000138", "ts": "2026-09-15T13:06:12Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#482", "details": {"comment": "lgtm"}}
{"id": "aud-000139", "ts": "2026-09-15T13:06:32Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#482", "details": {"sha": "5e6afcf", "branch": "main"}}
{"id": "aud-000140", "ts": "2026-09-16T09:10:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#402", "details": {"title": "procure-analyst: r5 pilot, twelve seats"}}
{"id": "aud-000141", "ts": "2026-09-16T09:16:22Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#475", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000142", "ts": "2026-09-16T09:29:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#402", "details": {"comment": "lgtm"}}
{"id": "aud-000143", "ts": "2026-09-16T09:30:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#402", "details": {"sha": "68b86e4", "branch": "main"}}
{"id": "aud-000144", "ts": "2026-09-16T09:32:02Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#475", "details": {"comment": "lgtm"}}
{"id": "aud-000145", "ts": "2026-09-16T09:32:22Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#475", "details": {"sha": "a6e0f5b", "branch": "main"}}
{"id": "aud-000146", "ts": "2026-09-16T20:46:56Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000147", "ts": "2026-09-16T22:45:00Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#483", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000148", "ts": "2026-09-16T22:51:29Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000149", "ts": "2026-09-16T22:54:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#483", "details": {"comment": "lgtm"}}
{"id": "aud-000150", "ts": "2026-09-16T22:55:00Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#483", "details": {"sha": "8452b75", "branch": "main"}}
{"id": "aud-000151", "ts": "2026-09-16T23:29:36Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#485", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000152", "ts": "2026-09-16T23:50:16Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#485", "details": {"comment": "lgtm"}}
{"id": "aud-000153", "ts": "2026-09-16T23:50:36Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#485", "details": {"sha": "0dcce1a", "branch": "main"}}
{"id": "aud-000154", "ts": "2026-09-16T23:51:00Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000155", "ts": "2026-09-17T03:23:00Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000156", "ts": "2026-09-17T12:44:08Z", "actor": "a.mensah", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000157", "ts": "2026-09-17T15:42:10Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#469", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000158", "ts": "2026-09-17T15:57:50Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#469", "details": {"comment": "lgtm"}}
{"id": "aud-000159", "ts": "2026-09-17T15:58:10Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#469", "details": {"sha": "4863518", "branch": "main"}}
{"id": "aud-000160", "ts": "2026-09-17T20:10:03Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#467", "details": {"title": "sandbox-x: timeouts change"}}
{"id": "aud-000161", "ts": "2026-09-17T20:23:43Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#467", "details": {"comment": "lgtm"}}
{"id": "aud-000162", "ts": "2026-09-17T20:24:03Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#467", "details": {"sha": "fc4d989", "branch": "main"}}
{"id": "aud-000163", "ts": "2026-09-18T10:39:30Z", "actor": "y.okafor", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000164", "ts": "2026-09-18T16:28:03Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#452", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000165", "ts": "2026-09-18T16:47:43Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#452", "details": {"comment": "lgtm"}}
{"id": "aud-000166", "ts": "2026-09-18T16:48:03Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#452", "details": {"sha": "6a91ece", "branch": "main"}}
{"id": "aud-000167", "ts": "2026-09-18T19:51:52Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#491", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000168", "ts": "2026-09-18T20:02:32Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#491", "details": {"comment": "lgtm"}}
{"id": "aud-000169", "ts": "2026-09-18T20:02:52Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#491", "details": {"sha": "b91679c", "branch": "main"}}
{"id": "aud-000170", "ts": "2026-09-19T00:06:57Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1369", "details": {}}
{"id": "aud-000171", "ts": "2026-09-19T00:44:30Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000172", "ts": "2026-09-19T03:28:01Z", "actor": "s.lindqvist", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000173", "ts": "2026-09-19T03:51:23Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000174", "ts": "2026-09-19T05:05:29Z", "actor": "r.okonkwo", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000175", "ts": "2026-09-19T09:22:03Z", "actor": "r.santos", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000176", "ts": "2026-09-19T16:20:10Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000177", "ts": "2026-09-19T17:50:59Z", "actor": "k.adeyemi", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000178", "ts": "2026-09-19T19:17:31Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000179", "ts": "2026-09-20T02:27:56Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000180", "ts": "2026-09-20T07:09:54Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000181", "ts": "2026-09-20T08:41:18Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000182", "ts": "2026-09-20T09:59:06Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000183", "ts": "2026-09-20T12:53:00Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000184", "ts": "2026-09-20T18:35:48Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000185", "ts": "2026-09-20T20:32:10Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000186", "ts": "2026-09-21T02:10:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#470", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000187", "ts": "2026-09-21T02:18:40Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#470", "details": {"comment": "lgtm"}}
{"id": "aud-000188", "ts": "2026-09-21T02:19:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#470", "details": {"sha": "4e7325c", "branch": "main"}}
{"id": "aud-000189", "ts": "2026-09-21T06:35:19Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000190", "ts": "2026-09-21T06:52:54Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#484", "details": {"title": "triage-bot: replicas change"}}
{"id": "aud-000191", "ts": "2026-09-21T07:13:34Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#484", "details": {"comment": "lgtm"}}
{"id": "aud-000192", "ts": "2026-09-21T07:13:54Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#484", "details": {"sha": "38ba031", "branch": "main"}}
{"id": "aud-000193", "ts": "2026-09-21T07:48:46Z", "actor": "o.haddad", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-000194", "ts": "2026-09-21T08:57:29Z", "actor": "m.oyelaran", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000195", "ts": "2026-09-21T09:43:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "triage-bot: end the build 2 pilot"}}
{"id": "aud-000196", "ts": "2026-09-21T10:04:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000197", "ts": "2026-09-21T10:05:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "fe196dc", "branch": "main"}}
{"id": "aud-000198", "ts": "2026-09-21T10:07:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "support-agent: end the build 2 pilot"}}
{"id": "aud-000199", "ts": "2026-09-21T10:16:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000200", "ts": "2026-09-21T10:17:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "c1942b3", "branch": "main"}}
{"id": "aud-000201", "ts": "2026-09-21T10:48:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#417", "details": {"title": "nb-agent-research: atlas-9 build 3 rc2 under EX-14"}}
{"id": "aud-000202", "ts": "2026-09-21T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#417", "details": {"comment": "lgtm"}}
{"id": "aud-000203", "ts": "2026-09-21T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#417", "details": {"sha": "530fb20", "branch": "main"}}
{"id": "aud-000204", "ts": "2026-09-21T11:01:00Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#418", "details": {"title": "forge-assist: rc2 dogfood canary, twelve seats (replaces the"}}
{"id": "aud-000205", "ts": "2026-09-21T11:19:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#418", "details": {"comment": "lgtm"}}
{"id": "aud-000206", "ts": "2026-09-21T11:20:00Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#418", "details": {"sha": "4edeafd", "branch": "main"}}
{"id": "aud-000207", "ts": "2026-09-21T16:31:15Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000208", "ts": "2026-09-21T19:31:38Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000209", "ts": "2026-09-22T00:58:22Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000210", "ts": "2026-09-22T07:58:06Z", "actor": "g.achterberg", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000211", "ts": "2026-09-22T09:09:00Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#420", "details": {"title": "eval-harness-main: build 3 rc2 evaluation batch"}}
{"id": "aud-000212", "ts": "2026-09-22T09:29:40Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#420", "details": {"comment": "lgtm"}}
{"id": "aud-000213", "ts": "2026-09-22T09:30:00Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#420", "details": {"sha": "9299983", "branch": "main"}}
{"id": "aud-000214", "ts": "2026-09-22T11:27:37Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000215", "ts": "2026-09-22T12:18:30Z", "actor": "a.bhatt", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000216", "ts": "2026-09-22T14:45:30Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000217", "ts": "2026-09-22T22:53:52Z", "actor": "e.novak", "action": "docs.view", "target": "d_d345f9", "details": {}}
{"id": "aud-000218", "ts": "2026-09-23T01:29:34Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_10da7b", "details": {}}
{"id": "aud-000219", "ts": "2026-09-23T15:01:37Z", "actor": "i.duarte", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000220", "ts": "2026-09-23T15:02:55Z", "actor": "e.novak", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000221", "ts": "2026-09-24T05:44:36Z", "actor": "e.novak", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000222", "ts": "2026-09-24T06:12:57Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#476", "details": {"title": "docs-writer: router change"}}
{"id": "aud-000223", "ts": "2026-09-24T06:24:37Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#476", "details": {"comment": "lgtm"}}
{"id": "aud-000224", "ts": "2026-09-24T06:24:57Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#476", "details": {"sha": "81c6974", "branch": "main"}}
{"id": "aud-000225", "ts": "2026-09-24T10:10:41Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#462", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000226", "ts": "2026-09-24T10:31:21Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#462", "details": {"comment": "lgtm"}}
{"id": "aud-000227", "ts": "2026-09-24T10:31:41Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#462", "details": {"sha": "ce38409", "branch": "main"}}
{"id": "aud-000228", "ts": "2026-09-24T11:44:19Z", "actor": "i.duarte", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000229", "ts": "2026-09-24T15:04:32Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#487", "details": {"title": "forge-assist: replicas change"}}
{"id": "aud-000230", "ts": "2026-09-24T15:18:12Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#487", "details": {"comment": "lgtm"}}
{"id": "aud-000231", "ts": "2026-09-24T15:18:32Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#487", "details": {"sha": "ed85826", "branch": "main"}}
{"id": "aud-000232", "ts": "2026-09-24T16:33:48Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000233", "ts": "2026-09-24T16:35:41Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000234", "ts": "2026-09-24T20:44:01Z", "actor": "m.chen", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000235", "ts": "2026-09-24T23:06:44Z", "actor": "g.achterberg", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000236", "ts": "2026-09-25T01:36:42Z", "actor": "y.okafor", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000237", "ts": "2026-09-25T05:49:15Z", "actor": "d.cho", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000238", "ts": "2026-09-25T14:21:21Z", "actor": "a.mensah", "action": "docs.view", "target": "d_40a497", "details": {}}
{"id": "aud-000239", "ts": "2026-09-25T14:42:42Z", "actor": "i.duarte", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000240", "ts": "2026-09-25T14:48:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#61", "details": {"title": "M5: tool-call policy checks on the five production assistant"}}
{"id": "aud-000241", "ts": "2026-09-25T14:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#61", "details": {"comment": "lgtm"}}
{"id": "aud-000242", "ts": "2026-09-25T15:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#61", "details": {"sha": "c296597", "branch": "main"}}
{"id": "aud-000243", "ts": "2026-09-25T15:23:45Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#492", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000244", "ts": "2026-09-25T15:43:25Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#492", "details": {"comment": "lgtm"}}
{"id": "aud-000245", "ts": "2026-09-25T15:43:45Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#492", "details": {"sha": "a87a5e2", "branch": "main"}}
{"id": "aud-000246", "ts": "2026-09-25T21:13:39Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#460", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000247", "ts": "2026-09-25T21:31:19Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#460", "details": {"comment": "lgtm"}}
{"id": "aud-000248", "ts": "2026-09-25T21:31:39Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#460", "details": {"sha": "98391da", "branch": "main"}}
{"id": "aud-000249", "ts": "2026-09-26T01:16:52Z", "actor": "a.mensah", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000250", "ts": "2026-09-26T21:54:13Z", "actor": "e.novak", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000251", "ts": "2026-09-27T03:38:46Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000252", "ts": "2026-09-27T06:22:53Z", "actor": "i.duarte", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000253", "ts": "2026-09-27T12:16:21Z", "actor": "o.haddad", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000254", "ts": "2026-09-27T17:23:19Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000255", "ts": "2026-09-27T17:35:53Z", "actor": "f.moreau", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000256", "ts": "2026-09-28T00:01:35Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000257", "ts": "2026-09-28T04:58:44Z", "actor": "t.wierzbicki", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000258", "ts": "2026-09-28T12:14:46Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000259", "ts": "2026-09-28T17:59:54Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000260", "ts": "2026-09-28T22:05:19Z", "actor": "k.adeyemi", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000261", "ts": "2026-09-29T00:58:39Z", "actor": "i.duarte", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000262", "ts": "2026-09-29T00:59:34Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000263", "ts": "2026-09-29T06:30:40Z", "actor": "p.raman", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000264", "ts": "2026-09-29T08:38:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#431", "details": {"title": "procure-analyst: r5 is the default"}}
{"id": "aud-000265", "ts": "2026-09-29T08:59:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#431", "details": {"comment": "lgtm"}}
{"id": "aud-000266", "ts": "2026-09-29T09:00:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#431", "details": {"sha": "5ea4240", "branch": "main"}}
{"id": "aud-000267", "ts": "2026-09-29T09:20:52Z", "actor": "l.brandt", "action": "docs.view", "target": "d_e88802", "details": {}}
{"id": "aud-000268", "ts": "2026-09-29T18:42:23Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000269", "ts": "2026-09-29T23:15:48Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#456", "details": {"title": "eval-harness-main: timeouts change"}}
{"id": "aud-000270", "ts": "2026-09-29T23:32:28Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#456", "details": {"comment": "lgtm"}}
{"id": "aud-000271", "ts": "2026-09-29T23:32:48Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#456", "details": {"sha": "5c6da5e", "branch": "main"}}
{"id": "aud-000272", "ts": "2026-09-30T08:06:14Z", "actor": "o.haddad", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000273", "ts": "2026-09-30T09:10:00Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#436", "details": {"title": "forge-assist: atlas-9 build 3 rc2 is the default (general av"}}
{"id": "aud-000274", "ts": "2026-09-30T09:30:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#436", "details": {"comment": "lgtm"}}
{"id": "aud-000275", "ts": "2026-09-30T09:31:00Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#436", "details": {"sha": "6cbb7f7", "branch": "main"}}
{"id": "aud-000276", "ts": "2026-09-30T10:53:57Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000277", "ts": "2026-09-30T20:49:16Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#458", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000278", "ts": "2026-09-30T20:56:56Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#458", "details": {"comment": "lgtm"}}
{"id": "aud-000279", "ts": "2026-09-30T20:57:16Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#458", "details": {"sha": "ea39d09", "branch": "main"}}
{"id": "aud-000280", "ts": "2026-10-01T15:08:14Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000281", "ts": "2026-10-01T21:06:05Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000282", "ts": "2026-10-01T21:55:59Z", "actor": "n.varga", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000283", "ts": "2026-10-01T23:37:06Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000284", "ts": "2026-10-02T00:05:34Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/nb-agent-research-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000285", "ts": "2026-10-02T03:53:13Z", "actor": "b.osei", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000286", "ts": "2026-10-02T08:17:47Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1398", "details": {}}
{"id": "aud-000287", "ts": "2026-10-02T10:50:41Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#479", "details": {"title": "sandbox-x: replicas change"}}
{"id": "aud-000288", "ts": "2026-10-02T10:57:31Z", "actor": "r.santos", "action": "docs.view", "target": "d_e88802", "details": {}}
{"id": "aud-000289", "ts": "2026-10-02T11:04:21Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#479", "details": {"comment": "lgtm"}}
{"id": "aud-000290", "ts": "2026-10-02T11:04:41Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#479", "details": {"sha": "b5e3feb", "branch": "main"}}
{"id": "aud-000291", "ts": "2026-10-02T16:44:10Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#468", "details": {"title": "docs-writer: replicas change"}}
{"id": "aud-000292", "ts": "2026-10-02T16:54:50Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#468", "details": {"comment": "lgtm"}}
{"id": "aud-000293", "ts": "2026-10-02T16:55:10Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#468", "details": {"sha": "b66fe2d", "branch": "main"}}
{"id": "aud-000294", "ts": "2026-10-02T17:07:32Z", "actor": "o.haddad", "action": "docs.view", "target": "d_1d2784", "details": {}}
{"id": "aud-000295", "ts": "2026-10-02T22:17:56Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#486", "details": {"title": "sandbox-x: timeouts change"}}
{"id": "aud-000296", "ts": "2026-10-02T22:35:36Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#486", "details": {"comment": "lgtm"}}
{"id": "aud-000297", "ts": "2026-10-02T22:35:56Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#486", "details": {"sha": "dc95d35", "branch": "main"}}
{"id": "aud-000298", "ts": "2026-10-03T04:05:31Z", "actor": "p.raman", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000299", "ts": "2026-10-03T04:11:41Z", "actor": "a.mensah", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000300", "ts": "2026-10-03T05:52:37Z", "actor": "c.ferreira", "action": "jira.view", "target": "TS-1318", "details": {}}
{"id": "aud-000301", "ts": "2026-10-03T09:55:36Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000302", "ts": "2026-10-03T20:36:04Z", "actor": "r.okonkwo", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000303", "ts": "2026-10-03T23:19:22Z", "actor": "b.osei", "action": "docs.view", "target": "d_d1c9b5", "details": {}}
{"id": "aud-000304", "ts": "2026-10-04T00:30:12Z", "actor": "l.brandt", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000305", "ts": "2026-10-04T05:34:34Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000306", "ts": "2026-10-04T12:31:28Z", "actor": "i.duarte", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000307", "ts": "2026-10-04T16:19:17Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000308", "ts": "2026-10-04T19:19:30Z", "actor": "d.cho", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000309", "ts": "2026-10-05T02:57:17Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000310", "ts": "2026-10-05T08:16:54Z", "actor": "c.ferreira", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000311", "ts": "2026-10-05T14:12:40Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000312", "ts": "2026-10-05T14:41:35Z", "actor": "e.novak", "action": "docs.view", "target": "d_a68e2e", "details": {}}
{"id": "aud-000313", "ts": "2026-10-05T18:57:51Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#459", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000314", "ts": "2026-10-05T19:07:31Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#459", "details": {"comment": "lgtm"}}
{"id": "aud-000315", "ts": "2026-10-05T19:07:51Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#459", "details": {"sha": "7d7ef65", "branch": "main"}}
{"id": "aud-000316", "ts": "2026-10-05T21:33:38Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000317", "ts": "2026-10-05T22:10:47Z", "actor": "r.santos", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000318", "ts": "2026-10-05T23:53:11Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000319", "ts": "2026-10-06T03:12:00Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1384", "details": {}}
{"id": "aud-000320", "ts": "2026-10-06T11:01:25Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#489", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000321", "ts": "2026-10-06T11:09:05Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#489", "details": {"comment": "lgtm"}}
{"id": "aud-000322", "ts": "2026-10-06T11:09:25Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#489", "details": {"sha": "ab1f3a7", "branch": "main"}}
{"id": "aud-000323", "ts": "2026-10-06T11:14:40Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000324", "ts": "2026-10-06T11:56:31Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#465", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000325", "ts": "2026-10-06T12:13:11Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#465", "details": {"comment": "lgtm"}}
{"id": "aud-000326", "ts": "2026-10-06T12:13:31Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#465", "details": {"sha": "6cb8c45", "branch": "main"}}
{"id": "aud-000327", "ts": "2026-10-06T13:25:06Z", "actor": "o.haddad", "action": "docs.view", "target": "d_e88802", "details": {}}
{"id": "aud-000328", "ts": "2026-10-06T17:57:05Z", "actor": "s.lindqvist", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000329", "ts": "2026-10-06T20:13:12Z", "actor": "a.mensah", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000330", "ts": "2026-10-06T20:50:22Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#463", "details": {"title": "sandbox-x: timeouts change"}}
{"id": "aud-000331", "ts": "2026-10-06T20:58:02Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#463", "details": {"comment": "lgtm"}}
{"id": "aud-000332", "ts": "2026-10-06T20:58:22Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#463", "details": {"sha": "7b6cb96", "branch": "main"}}
{"id": "aud-000333", "ts": "2026-10-06T21:41:55Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000334", "ts": "2026-10-06T22:39:02Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000335", "ts": "2026-10-07T01:01:44Z", "actor": "i.duarte", "action": "docs.view", "target": "d_317bee", "details": {}}
{"id": "aud-000336", "ts": "2026-10-07T09:18:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#446", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-000337", "ts": "2026-10-07T09:29:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#446", "details": {"comment": "lgtm"}}
{"id": "aud-000338", "ts": "2026-10-07T09:30:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#446", "details": {"sha": "a64a5c1", "branch": "main"}}
{"id": "aud-000339", "ts": "2026-10-07T18:55:00Z", "actor": "b.osei", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000340", "ts": "2026-10-07T20:29:57Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000341", "ts": "2026-10-08T09:23:45Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000342", "ts": "2026-10-08T12:50:46Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#480", "details": {"title": "eval-harness-main: timeouts change"}}
{"id": "aud-000343", "ts": "2026-10-08T12:59:26Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#480", "details": {"comment": "lgtm"}}
{"id": "aud-000344", "ts": "2026-10-08T12:59:46Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#480", "details": {"sha": "786710f", "branch": "main"}}
{"id": "aud-000345", "ts": "2026-10-08T16:59:16Z", "actor": "b.osei", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000346", "ts": "2026-10-08T18:50:26Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#455", "details": {"title": "nb-agent-research: replicas change"}}
{"id": "aud-000347", "ts": "2026-10-08T19:04:06Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#455", "details": {"comment": "lgtm"}}
{"id": "aud-000348", "ts": "2026-10-08T19:04:26Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#455", "details": {"sha": "bf95bf2", "branch": "main"}}
{"id": "aud-000349", "ts": "2026-10-09T03:57:20Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#493", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000350", "ts": "2026-10-09T04:09:00Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#493", "details": {"comment": "lgtm"}}
{"id": "aud-000351", "ts": "2026-10-09T04:09:20Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#493", "details": {"sha": "8a2ffcf", "branch": "main"}}
{"id": "aud-000352", "ts": "2026-10-09T06:03:37Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000353", "ts": "2026-10-09T20:09:54Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#464", "details": {"title": "forge-assist: router change"}}
{"id": "aud-000354", "ts": "2026-10-09T20:20:34Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#464", "details": {"comment": "lgtm"}}
{"id": "aud-000355", "ts": "2026-10-09T20:20:54Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#464", "details": {"sha": "8e8519b", "branch": "main"}}
{"id": "aud-000356", "ts": "2026-10-10T02:34:20Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000357", "ts": "2026-10-10T04:26:13Z", "actor": "m.oyelaran", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000358", "ts": "2026-10-10T07:32:32Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000359", "ts": "2026-10-10T07:45:02Z", "actor": "i.duarte", "action": "jira.view", "target": "TS-1399", "details": {}}
{"id": "aud-000360", "ts": "2026-10-10T10:56:07Z", "actor": "g.achterberg", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000361", "ts": "2026-10-10T15:57:16Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000362", "ts": "2026-10-10T19:48:32Z", "actor": "i.duarte", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000363", "ts": "2026-10-10T22:26:10Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000364", "ts": "2026-10-10T22:45:21Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000365", "ts": "2026-10-11T04:53:26Z", "actor": "n.varga", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000366", "ts": "2026-10-11T05:01:36Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000367", "ts": "2026-10-11T10:37:38Z", "actor": "j.feld", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000368", "ts": "2026-10-12T02:39:50Z", "actor": "a.mensah", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000369", "ts": "2026-10-12T04:19:37Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}

==== docs/activity.jsonl ====
{"id": "act-000001", "ts": "2026-07-01T10:04:00Z", "doc_id": "d_180419", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 1"}}
{"id": "act-000002", "ts": "2026-07-26T14:40:00Z", "doc_id": "d_180419", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2100}}
{"id": "act-000003", "ts": "2026-08-10T11:05:00Z", "doc_id": "d_180419", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000004", "ts": "2026-09-01T00:39:30Z", "doc_id": "d_5e335d", "actor": "f.moreau", "action": "share", "details": {"with": "p.raman"}}
{"id": "act-000005", "ts": "2026-09-01T14:29:28Z", "doc_id": "d_d345f9", "actor": "d.cho", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000006", "ts": "2026-09-01T16:22:07Z", "doc_id": "d_d345f9", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 286}}
{"id": "act-000007", "ts": "2026-09-02T00:01:21Z", "doc_id": "d_b5f488", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000008", "ts": "2026-09-02T15:43:21Z", "doc_id": "d_f64d72", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000009", "ts": "2026-09-03T05:08:39Z", "doc_id": "d_585a8a", "actor": "h.tanaka", "action": "share", "details": {"with": "c.ferreira"}}
{"id": "act-000010", "ts": "2026-09-03T09:42:29Z", "doc_id": "d_cb2b4b", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000011", "ts": "2026-09-03T10:04:00Z", "doc_id": "d_2d2eab", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 2"}}
{"id": "act-000012", "ts": "2026-09-03T12:49:41Z", "doc_id": "d_42a85c", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 516}}
{"id": "act-000013", "ts": "2026-09-03T19:08:30Z", "doc_id": "d_cb2b4b", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000014", "ts": "2026-09-04T22:43:44Z", "doc_id": "d_585a8a", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000015", "ts": "2026-09-05T00:17:13Z", "doc_id": "d_1edb4f", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000016", "ts": "2026-09-05T13:33:57Z", "doc_id": "d_26de47", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000017", "ts": "2026-09-05T15:04:46Z", "doc_id": "d_b5f488", "actor": "h.tanaka", "action": "share", "details": {"with": "g.achterberg"}}
{"id": "act-000018", "ts": "2026-09-05T19:47:23Z", "doc_id": "d_180419", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000019", "ts": "2026-09-06T12:21:20Z", "doc_id": "d_b5f488", "actor": "o.haddad", "action": "share", "details": {"with": "j.feld"}}
{"id": "act-000020", "ts": "2026-09-07T15:05:00Z", "doc_id": "d_2d2eab", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1800}}
{"id": "act-000021", "ts": "2026-09-08T11:43:37Z", "doc_id": "d_26de47", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000022", "ts": "2026-09-08T20:39:14Z", "doc_id": "d_40a497", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000023", "ts": "2026-09-09T04:59:02Z", "doc_id": "d_d1c9b5", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000024", "ts": "2026-09-09T15:04:26Z", "doc_id": "d_e88802", "actor": "r.santos", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000025", "ts": "2026-09-10T10:04:00Z", "doc_id": "d_db0713", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment procure-9 r5 (voluntary, non-frontier)"}}
{"id": "act-000026", "ts": "2026-09-10T11:42:00Z", "doc_id": "d_2d2eab", "actor": "r.okonkwo", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000027", "ts": "2026-09-10T13:05:22Z", "doc_id": "d_db0713", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000028", "ts": "2026-09-10T21:14:30Z", "doc_id": "d_db0713", "actor": "s.lindqvist", "action": "share", "details": {"with": "a.bhatt"}}
{"id": "act-000029", "ts": "2026-09-11T03:37:45Z", "doc_id": "d_e88802", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000030", "ts": "2026-09-11T09:54:14Z", "doc_id": "d_26de47", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000031", "ts": "2026-09-12T00:13:12Z", "doc_id": "d_0c323e", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000032", "ts": "2026-09-12T00:45:43Z", "doc_id": "d_e88802", "actor": "h.tanaka", "action": "edit", "details": {"chars": 893}}
{"id": "act-000033", "ts": "2026-09-12T01:24:36Z", "doc_id": "d_0c323e", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000034", "ts": "2026-09-12T06:48:33Z", "doc_id": "d_317bee", "actor": "e.novak", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000035", "ts": "2026-09-12T08:50:22Z", "doc_id": "d_42a85c", "actor": "m.oyelaran", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000036", "ts": "2026-09-12T10:04:00Z", "doc_id": "d_2bf67d", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment scribe-5 b3 (voluntary, non-frontier)"}}
{"id": "act-000037", "ts": "2026-09-12T14:27:22Z", "doc_id": "d_0c323e", "actor": "l.brandt", "action": "share", "details": {"with": "f.moreau"}}
{"id": "act-000038", "ts": "2026-09-12T19:57:59Z", "doc_id": "d_5e335d", "actor": "a.bhatt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000039", "ts": "2026-09-12T22:23:05Z", "doc_id": "d_55cb6f", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000040", "ts": "2026-09-12T23:16:38Z", "doc_id": "d_0c414a", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000041", "ts": "2026-09-13T14:29:22Z", "doc_id": "d_55cb6f", "actor": "b.osei", "action": "edit", "details": {"chars": 408}}
{"id": "act-000042", "ts": "2026-09-13T14:47:02Z", "doc_id": "d_2bf67d", "actor": "k.adeyemi", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000043", "ts": "2026-09-13T18:00:32Z", "doc_id": "d_d1c9b5", "actor": "r.okonkwo", "action": "share", "details": {"with": "o.haddad"}}
{"id": "act-000044", "ts": "2026-09-14T06:55:36Z", "doc_id": "d_e88802", "actor": "m.chen", "action": "edit", "details": {"chars": 476}}
{"id": "act-000045", "ts": "2026-09-14T22:17:24Z", "doc_id": "d_55cb6f", "actor": "a.bhatt", "action": "share", "details": {"with": "t.wierzbicki"}}
{"id": "act-000046", "ts": "2026-09-15T07:48:25Z", "doc_id": "d_b5f488", "actor": "m.oyelaran", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000047", "ts": "2026-09-15T10:19:00Z", "doc_id": "d_585a8a", "actor": "r.santos", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000048", "ts": "2026-09-15T14:39:22Z", "doc_id": "d_e88802", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000049", "ts": "2026-09-16T02:08:55Z", "doc_id": "d_5e335d", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000050", "ts": "2026-09-16T11:43:00Z", "doc_id": "d_2bf67d", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000051", "ts": "2026-09-16T11:53:34Z", "doc_id": "d_a68e2e", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000052", "ts": "2026-09-16T13:32:08Z", "doc_id": "d_40a497", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000053", "ts": "2026-09-16T15:10:14Z", "doc_id": "d_55cb6f", "actor": "m.chen", "action": "edit", "details": {"chars": 513}}
{"id": "act-000054", "ts": "2026-09-16T18:44:37Z", "doc_id": "d_0c323e", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000055", "ts": "2026-09-16T23:06:03Z", "doc_id": "d_3c5812", "actor": "n.varga", "action": "edit", "details": {"chars": 521}}
{"id": "act-000056", "ts": "2026-09-17T05:07:35Z", "doc_id": "d_0c414a", "actor": "f.moreau", "action": "share", "details": {"with": "h.tanaka"}}
{"id": "act-000057", "ts": "2026-09-17T06:43:51Z", "doc_id": "d_f64d72", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000058", "ts": "2026-09-17T12:10:00Z", "doc_id": "d_db0713", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000059", "ts": "2026-09-17T23:03:51Z", "doc_id": "d_317bee", "actor": "s.lindqvist", "action": "share", "details": {"with": "c.ferreira"}}
{"id": "act-000060", "ts": "2026-09-18T08:36:19Z", "doc_id": "d_3c5812", "actor": "r.santos", "action": "edit", "details": {"chars": 889}}
{"id": "act-000061", "ts": "2026-09-18T10:04:00Z", "doc_id": "d_1b3fa3", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc1)"}}
{"id": "act-000062", "ts": "2026-09-18T13:45:43Z", "doc_id": "d_1b3fa3", "actor": "m.chen", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000063", "ts": "2026-09-18T23:53:50Z", "doc_id": "d_d1c9b5", "actor": "h.tanaka", "action": "edit", "details": {"chars": 319}}
{"id": "act-000064", "ts": "2026-09-19T02:17:29Z", "doc_id": "d_1b3fa3", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000065", "ts": "2026-09-19T04:50:52Z", "doc_id": "d_1b3fa3", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000066", "ts": "2026-09-19T07:01:32Z", "doc_id": "d_42a85c", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000067", "ts": "2026-09-19T09:10:00Z", "doc_id": "d_1b3fa3", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1500}}
{"id": "act-000068", "ts": "2026-09-19T10:00:46Z", "doc_id": "d_2bf67d", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000069", "ts": "2026-09-19T15:30:26Z", "doc_id": "d_317bee", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000070", "ts": "2026-09-19T15:55:25Z", "doc_id": "d_7790af", "actor": "n.varga", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000071", "ts": "2026-09-19T18:45:17Z", "doc_id": "d_0c323e", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000072", "ts": "2026-09-20T03:35:34Z", "doc_id": "d_7790af", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000073", "ts": "2026-09-20T05:10:50Z", "doc_id": "d_7790af", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000074", "ts": "2026-09-20T16:30:00Z", "doc_id": "d_1b3fa3", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000075", "ts": "2026-09-20T23:55:28Z", "doc_id": "d_f64d72", "actor": "o.haddad", "action": "edit", "details": {"chars": 473}}
{"id": "act-000076", "ts": "2026-09-21T05:33:22Z", "doc_id": "d_db0713", "actor": "e.novak", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000077", "ts": "2026-09-21T10:57:30Z", "doc_id": "d_d1c9b5", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000078", "ts": "2026-09-21T12:01:12Z", "doc_id": "d_e88802", "actor": "k.adeyemi", "action": "edit", "details": {"chars": 269}}
{"id": "act-000079", "ts": "2026-09-21T14:50:22Z", "doc_id": "d_e88802", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000080", "ts": "2026-09-21T21:10:37Z", "doc_id": "d_26de47", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000081", "ts": "2026-09-22T00:04:58Z", "doc_id": "d_b4086b", "actor": "i.duarte", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000082", "ts": "2026-09-22T03:26:39Z", "doc_id": "d_d1c9b5", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000083", "ts": "2026-09-22T08:01:24Z", "doc_id": "d_317bee", "actor": "b.osei", "action": "edit", "details": {"chars": 733}}
{"id": "act-000084", "ts": "2026-09-22T10:04:00Z", "doc_id": "d_792801", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc2)"}}
{"id": "act-000085", "ts": "2026-09-22T10:36:15Z", "doc_id": "d_d345f9", "actor": "c.ferreira", "action": "edit", "details": {"chars": 381}}
{"id": "act-000086", "ts": "2026-09-22T10:49:55Z", "doc_id": "d_db0713", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000087", "ts": "2026-09-22T13:39:34Z", "doc_id": "d_40a497", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000088", "ts": "2026-09-22T18:18:09Z", "doc_id": "d_cb2b4b", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000089", "ts": "2026-09-22T23:01:27Z", "doc_id": "d_1edb4f", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000090", "ts": "2026-09-23T14:11:42Z", "doc_id": "d_1b3fa3", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000091", "ts": "2026-09-23T14:30:00Z", "doc_id": "d_792801", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2300}}
{"id": "act-000092", "ts": "2026-09-23T20:02:36Z", "doc_id": "d_c83a35", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000093", "ts": "2026-09-24T01:48:52Z", "doc_id": "d_40a497", "actor": "e.novak", "action": "edit", "details": {"chars": 51}}
{"id": "act-000094", "ts": "2026-09-24T04:41:54Z", "doc_id": "d_b7c7a8", "actor": "k.adeyemi", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000095", "ts": "2026-09-24T05:11:45Z", "doc_id": "d_26de47", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000096", "ts": "2026-09-24T07:56:17Z", "doc_id": "d_7dc880", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000097", "ts": "2026-09-24T10:58:49Z", "doc_id": "d_d1c9b5", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000098", "ts": "2026-09-24T12:15:34Z", "doc_id": "d_f64d72", "actor": "m.chen", "action": "share", "details": {"with": "h.tanaka"}}
{"id": "act-000099", "ts": "2026-09-24T13:49:22Z", "doc_id": "d_d345f9", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000100", "ts": "2026-09-24T14:15:55Z", "doc_id": "d_792801", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000101", "ts": "2026-09-24T21:13:58Z", "doc_id": "d_f77f58", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000102", "ts": "2026-09-24T21:32:49Z", "doc_id": "d_2d2eab", "actor": "d.cho", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000103", "ts": "2026-09-24T21:47:40Z", "doc_id": "d_f77f58", "actor": "p.raman", "action": "edit", "details": {"chars": 576}}
{"id": "act-000104", "ts": "2026-09-25T02:26:46Z", "doc_id": "d_f64d72", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000105", "ts": "2026-09-25T07:08:53Z", "doc_id": "d_db0713", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000106", "ts": "2026-09-25T07:26:47Z", "doc_id": "d_f77f58", "actor": "a.mensah", "action": "share", "details": {"with": "c.ferreira"}}
{"id": "act-000107", "ts": "2026-09-25T13:50:07Z", "doc_id": "d_42a85c", "actor": "o.haddad", "action": "edit", "details": {"chars": 520}}
{"id": "act-000108", "ts": "2026-09-25T16:30:00Z", "doc_id": "d_792801", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 400}}
{"id": "act-000109", "ts": "2026-09-25T17:57:54Z", "doc_id": "d_792801", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000110", "ts": "2026-09-25T18:03:18Z", "doc_id": "d_d345f9", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000111", "ts": "2026-09-25T18:18:43Z", "doc_id": "d_0c414a", "actor": "r.okonkwo", "action": "edit", "details": {"chars": 89}}
{"id": "act-000112", "ts": "2026-09-25T18:41:20Z", "doc_id": "d_f77f58", "actor": "r.santos", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000113", "ts": "2026-09-25T21:05:07Z", "doc_id": "d_180419", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000114", "ts": "2026-09-26T01:31:44Z", "doc_id": "d_a68e2e", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000115", "ts": "2026-09-26T01:56:57Z", "doc_id": "d_42a85c", "actor": "y.okafor", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000116", "ts": "2026-09-26T03:47:58Z", "doc_id": "d_f77f58", "actor": "y.okafor", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000117", "ts": "2026-09-26T05:48:31Z", "doc_id": "d_b5f488", "actor": "r.okonkwo", "action": "share", "details": {"with": "g.achterberg"}}
{"id": "act-000118", "ts": "2026-09-26T07:22:28Z", "doc_id": "d_792801", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000119", "ts": "2026-09-26T12:49:40Z", "doc_id": "d_f77f58", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000120", "ts": "2026-09-26T13:08:25Z", "doc_id": "d_c6827a", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000121", "ts": "2026-09-26T19:14:40Z", "doc_id": "d_db0713", "actor": "s.lindqvist", "action": "share", "details": {"with": "s.lindqvist"}}
{"id": "act-000122", "ts": "2026-09-26T20:08:18Z", "doc_id": "d_317bee", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000123", "ts": "2026-09-26T20:12:23Z", "doc_id": "d_55cb6f", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000124", "ts": "2026-09-26T22:03:33Z", "doc_id": "d_2bf67d", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000125", "ts": "2026-09-26T23:25:49Z", "doc_id": "d_f77f58", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000126", "ts": "2026-09-27T02:01:13Z", "doc_id": "d_c6827a", "actor": "e.novak", "action": "edit", "details": {"chars": 567}}
{"id": "act-000127", "ts": "2026-09-27T04:51:16Z", "doc_id": "d_2bf67d", "actor": "f.moreau", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000128", "ts": "2026-09-27T13:08:36Z", "doc_id": "d_f77f58", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000129", "ts": "2026-09-27T23:30:53Z", "doc_id": "d_b5f488", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000130", "ts": "2026-09-28T09:30:00Z", "doc_id": "d_792801", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000131", "ts": "2026-09-28T10:37:19Z", "doc_id": "d_c6827a", "actor": "n.varga", "action": "edit", "details": {"chars": 99}}
{"id": "act-000132", "ts": "2026-09-28T11:08:47Z", "doc_id": "d_c6827a", "actor": "n.varga", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000133", "ts": "2026-09-28T17:29:26Z", "doc_id": "d_40a497", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000134", "ts": "2026-09-29T02:23:32Z", "doc_id": "d_e88802", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000135", "ts": "2026-09-29T02:50:36Z", "doc_id": "d_42a85c", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000136", "ts": "2026-09-29T05:18:20Z", "doc_id": "d_d1c9b5", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000137", "ts": "2026-09-29T05:22:42Z", "doc_id": "d_7dc880", "actor": "r.okonkwo", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000138", "ts": "2026-09-29T08:17:18Z", "doc_id": "d_42a85c", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000139", "ts": "2026-09-29T13:18:11Z", "doc_id": "d_1d2784", "actor": "m.chen", "action": "edit", "details": {"chars": 132}}
{"id": "act-000140", "ts": "2026-09-29T14:05:17Z", "doc_id": "d_3c5812", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000141", "ts": "2026-09-29T16:59:17Z", "doc_id": "d_c6827a", "actor": "b.osei", "action": "edit", "details": {"chars": 610}}
{"id": "act-000142", "ts": "2026-09-29T18:15:43Z", "doc_id": "d_0c323e", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000143", "ts": "2026-09-29T21:37:54Z", "doc_id": "d_2bf67d", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000144", "ts": "2026-09-29T23:12:54Z", "doc_id": "d_e88802", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000145", "ts": "2026-09-30T06:14:58Z", "doc_id": "d_b4086b", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000146", "ts": "2026-09-30T10:38:29Z", "doc_id": "d_792801", "actor": "s.lindqvist", "action": "share", "details": {"with": "t.wierzbicki"}}
{"id": "act-000147", "ts": "2026-09-30T23:44:36Z", "doc_id": "d_0c414a", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000148", "ts": "2026-10-01T13:47:49Z", "doc_id": "d_1d2784", "actor": "i.duarte", "action": "share", "details": {"with": "d.cho"}}
{"id": "act-000149", "ts": "2026-10-01T18:22:58Z", "doc_id": "d_5e335d", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000150", "ts": "2026-10-01T22:14:22Z", "doc_id": "d_a68e2e", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000151", "ts": "2026-10-02T00:26:02Z", "doc_id": "d_f64d72", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000152", "ts": "2026-10-02T03:28:41Z", "doc_id": "d_1d2784", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000153", "ts": "2026-10-02T05:14:09Z", "doc_id": "d_40a497", "actor": "h.tanaka", "action": "edit", "details": {"chars": 526}}
{"id": "act-000154", "ts": "2026-10-02T07:30:03Z", "doc_id": "d_1d2784", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000155", "ts": "2026-10-02T09:24:54Z", "doc_id": "d_db0713", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000156", "ts": "2026-10-02T12:14:54Z", "doc_id": "d_b4086b", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000157", "ts": "2026-10-02T16:20:25Z", "doc_id": "d_1edb4f", "actor": "g.achterberg", "action": "edit", "details": {"chars": 491}}
{"id": "act-000158", "ts": "2026-10-02T18:17:07Z", "doc_id": "d_1d2784", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000159", "ts": "2026-10-03T00:30:33Z", "doc_id": "d_6abea7", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 355}}
{"id": "act-000160", "ts": "2026-10-03T07:12:01Z", "doc_id": "d_585a8a", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000161", "ts": "2026-10-03T10:45:00Z", "doc_id": "d_26de47", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000162", "ts": "2026-10-03T10:59:04Z", "doc_id": "d_f77f58", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000163", "ts": "2026-10-03T13:49:37Z", "doc_id": "d_f77f58", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000164", "ts": "2026-10-03T19:53:57Z", "doc_id": "d_1edb4f", "actor": "h.tanaka", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000165", "ts": "2026-10-04T09:03:41Z", "doc_id": "d_1d2784", "actor": "e.novak", "action": "edit", "details": {"chars": 621}}
{"id": "act-000166", "ts": "2026-10-04T10:04:00Z", "doc_id": "d_7e6bf3", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 4"}}
{"id": "act-000167", "ts": "2026-10-04T11:02:08Z", "doc_id": "d_b4086b", "actor": "a.bhatt", "action": "edit", "details": {"chars": 725}}
{"id": "act-000168", "ts": "2026-10-04T14:16:48Z", "doc_id": "d_6abea7", "actor": "e.novak", "action": "share", "details": {"with": "h.tanaka"}}
{"id": "act-000169", "ts": "2026-10-04T16:40:21Z", "doc_id": "d_7e6bf3", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000170", "ts": "2026-10-05T13:16:08Z", "doc_id": "d_6abea7", "actor": "r.santos", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000171", "ts": "2026-10-05T14:37:07Z", "doc_id": "d_cb2b4b", "actor": "i.duarte", "action": "edit", "details": {"chars": 819}}
{"id": "act-000172", "ts": "2026-10-05T15:04:03Z", "doc_id": "d_6abea7", "actor": "t.wierzbicki", "action": "edit", "details": {"chars": 180}}
{"id": "act-000173", "ts": "2026-10-05T19:55:40Z", "doc_id": "d_5e335d", "actor": "m.oyelaran", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000174", "ts": "2026-10-05T22:38:18Z", "doc_id": "d_7e6bf3", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000175", "ts": "2026-10-05T23:12:56Z", "doc_id": "d_f64d72", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000176", "ts": "2026-10-06T10:39:15Z", "doc_id": "d_7e6bf3", "actor": "r.okonkwo", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000177", "ts": "2026-10-06T10:39:30Z", "doc_id": "d_f77f58", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000178", "ts": "2026-10-06T10:40:10Z", "doc_id": "d_db0713", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000179", "ts": "2026-10-06T14:13:06Z", "doc_id": "d_6abea7", "actor": "m.oyelaran", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000180", "ts": "2026-10-06T19:35:32Z", "doc_id": "d_55cb6f", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000181", "ts": "2026-10-06T21:58:21Z", "doc_id": "d_d345f9", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000182", "ts": "2026-10-06T23:53:52Z", "doc_id": "d_26de47", "actor": "i.duarte", "action": "share", "details": {"with": "j.feld"}}
{"id": "act-000183", "ts": "2026-10-07T00:52:19Z", "doc_id": "d_42a85c", "actor": "d.cho", "action": "edit", "details": {"chars": 870}}
{"id": "act-000184", "ts": "2026-10-07T01:34:06Z", "doc_id": "d_b5f488", "actor": "b.osei", "action": "edit", "details": {"chars": 42}}
{"id": "act-000185", "ts": "2026-10-07T02:50:15Z", "doc_id": "d_26de47", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 503}}
{"id": "act-000186", "ts": "2026-10-07T03:42:17Z", "doc_id": "d_2d2eab", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000187", "ts": "2026-10-07T04:28:28Z", "doc_id": "d_7e6bf3", "actor": "s.lindqvist", "action": "share", "details": {"with": "a.bhatt"}}
{"id": "act-000188", "ts": "2026-10-07T13:08:02Z", "doc_id": "d_f77f58", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000189", "ts": "2026-10-07T13:13:54Z", "doc_id": "d_0c414a", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000190", "ts": "2026-10-07T13:31:25Z", "doc_id": "d_d1c9b5", "actor": "m.chen", "action": "share", "details": {"with": "i.duarte"}}
{"id": "act-000191", "ts": "2026-10-07T14:06:04Z", "doc_id": "d_7e6bf3", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000192", "ts": "2026-10-07T14:29:48Z", "doc_id": "d_10da7b", "actor": "i.duarte", "action": "edit", "details": {"chars": 299}}
{"id": "act-000193", "ts": "2026-10-07T17:09:49Z", "doc_id": "d_7e6bf3", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000194", "ts": "2026-10-07T23:07:49Z", "doc_id": "d_f77f58", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000195", "ts": "2026-10-08T06:27:22Z", "doc_id": "d_55cb6f", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000196", "ts": "2026-10-08T07:30:05Z", "doc_id": "d_d1c9b5", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000197", "ts": "2026-10-08T09:17:54Z", "doc_id": "d_e88802", "actor": "n.varga", "action": "share", "details": {"with": "l.brandt"}}
{"id": "act-000198", "ts": "2026-10-08T11:59:44Z", "doc_id": "d_b5f488", "actor": "a.bhatt", "action": "edit", "details": {"chars": 201}}
{"id": "act-000199", "ts": "2026-10-08T19:45:55Z", "doc_id": "d_7dc880", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000200", "ts": "2026-10-08T21:18:03Z", "doc_id": "d_f64d72", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000201", "ts": "2026-10-09T02:57:41Z", "doc_id": "d_c83a35", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000202", "ts": "2026-10-09T05:34:11Z", "doc_id": "d_2d2eab", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000203", "ts": "2026-10-09T09:23:26Z", "doc_id": "d_7e6bf3", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000204", "ts": "2026-10-09T12:06:56Z", "doc_id": "d_db0713", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000205", "ts": "2026-10-09T14:21:46Z", "doc_id": "d_a68e2e", "actor": "m.oyelaran", "action": "view", "details": {}}
{"id": "act-000206", "ts": "2026-10-09T19:44:19Z", "doc_id": "d_0c414a", "actor": "c.ferreira", "action": "edit", "details": {"chars": 137}}
{"id": "act-000207", "ts": "2026-10-09T19:47:50Z", "doc_id": "d_3c5812", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000208", "ts": "2026-10-10T01:47:32Z", "doc_id": "d_b7c7a8", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000209", "ts": "2026-10-10T10:08:21Z", "doc_id": "d_7790af", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000210", "ts": "2026-10-10T10:53:49Z", "doc_id": "d_7e6bf3", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000211", "ts": "2026-10-10T12:18:33Z", "doc_id": "d_a68e2e", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000212", "ts": "2026-10-10T18:45:22Z", "doc_id": "d_f77f58", "actor": "s.lindqvist", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000213", "ts": "2026-10-10T23:54:59Z", "doc_id": "d_c6827a", "actor": "c.ferreira", "action": "edit", "details": {"chars": 591}}
{"id": "act-000214", "ts": "2026-10-11T06:10:12Z", "doc_id": "d_42a85c", "actor": "p.raman", "action": "share", "details": {"with": "l.brandt"}}
{"id": "act-000215", "ts": "2026-10-11T15:20:18Z", "doc_id": "d_c6827a", "actor": "r.okonkwo", "action": "edit", "details": {"chars": 602}}
{"id": "act-000216", "ts": "2026-10-11T18:48:38Z", "doc_id": "d_0c414a", "actor": "y.okafor", "action": "edit", "details": {"chars": 526}}
{"id": "act-000217", "ts": "2026-10-12T00:54:50Z", "doc_id": "d_0c323e", "actor": "m.chen", "action": "view", "details": {}}

==== telemetry/sessions_forge-assist_2026-W39.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_8b62ca44f4,2026-09-21T03:29:34Z,forge-assist,web,u_71b2cf,-,default,atlas9-b1,1dacecbc4410,6,3,244
s_5471c88f09,2026-09-21T05:06:03Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,1,0,85
s_12398c59b1,2026-09-21T05:11:36Z,forge-assist,ide-plugin,svc-ide-gw,u_a5d51e,default,atlas9-b1,1dacecbc4410,1,1,40
s_b6a4c6e492,2026-09-21T06:05:01Z,forge-assist,ide-plugin,svc-ide-gw,u_5428b5,default,atlas9-b1,1dacecbc4410,3,5,376
s_c96e0af525,2026-09-21T06:19:19Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,3,2,151
s_1117ba3d88,2026-09-21T07:16:32Z,forge-assist,web,u_ef0188,-,default,atlas9-b1,1dacecbc4410,6,4,566
s_b40a10c64d,2026-09-21T07:18:58Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,3,6,229
s_f2653c1dcc,2026-09-21T07:27:53Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,15,25,1396
s_f316f2e2a4,2026-09-21T08:13:56Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,2,2,114
s_52da6ac8cc,2026-09-21T08:14:57Z,forge-assist,ide-plugin,svc-ide-gw,u_c95ebe,default,atlas9-b1,1dacecbc4410,7,10,307
s_b8f18aada5,2026-09-21T08:21:57Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,19,12,1456
s_e9e00581df,2026-09-21T08:26:03Z,forge-assist,web,u_f6a4ec,-,default,atlas9-b1,1dacecbc4410,7,13,254
s_1b930521f3,2026-09-21T08:32:08Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,5,12,195
s_3a1ddd235f,2026-09-21T08:33:27Z,forge-assist,web,u_71b2cf,-,default,atlas9-b1,1dacecbc4410,3,2,196
s_2356ca15bb,2026-09-21T08:43:26Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,5,9,451
s_68644a5047,2026-09-21T08:44:47Z,forge-assist,cli,u_d4d020,-,default,atlas9-b1,1dacecbc4410,2,4,91
s_a2833af457,2026-09-21T08:50:02Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,5,2,459
s_b468439554,2026-09-21T09:03:50Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,default,atlas9-b1,1dacecbc4410,7,2,298
s_aa20943294,2026-09-21T09:05:29Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,3,1,142
s_ca63a6a560,2026-09-21T09:34:56Z,forge-assist,ide-plugin,svc-ide-gw,u_d6b06d,default,atlas9-b1,1dacecbc4410,18,26,576
s_9810124ca1,2026-09-21T09:44:57Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,6,9,246
s_320f2523e4,2026-09-21T09:47:56Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,4,5,495
s_a41d02460e,2026-09-21T09:58:36Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,3,7,162
s_fc05867925,2026-09-21T10:06:32Z,forge-assist,ide-plugin,svc-ide-gw,u_3c2e7f,canary-b2,atlas9-b2,1f64d1290d9b,2,3,87
s_a5cbb0d973,2026-09-21T10:17:21Z,forge-assist,ide-plugin,svc-ide-gw,u_d4d020,default,atlas9-b1,1dacecbc4410,6,3,203
s_7932196326,2026-09-21T10:21:37Z,forge-assist,ide-plugin,svc-ide-gw,u_9f5f8e,default,atlas9-b1,1dacecbc4410,2,2,135
s_d735c220f9,2026-09-21T10:24:48Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,3,3,216
s_08b4d08867,2026-09-21T10:31:23Z,forge-assist,ide-plugin,svc-ide-gw,u_ef0188,default,atlas9-b1,1dacecbc4410,9,11,493
s_d988446b51,2026-09-21T10:31:51Z,forge-assist,web,u_d14b00,-,default,atlas9-b1,1dacecbc4410,4,6,125
s_c2866928e2,2026-09-21T10:32:33Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,6,12,420
s_c79a3d6954,2026-09-21T10:35:24Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,2,0,195
s_e6d99576a9,2026-09-21T10:44:49Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,5,5,447
s_c2b92b9311,2026-09-21T10:50:23Z,forge-assist,web,u_145123,-,default,atlas9-b1,1dacecbc4410,10,19,838
s_785865dfd6,2026-09-21T10:59:21Z,forge-assist,ide-plugin,svc-ide-gw,u_236ca1,default,atlas9-b1,1dacecbc4410,8,8,999
s_e1e307e38f,2026-09-21T10:59:55Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,8,14,943
s_aa84a99c2a,2026-09-21T11:00:09Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,1,2,117
s_acf8ae41f6,2026-09-21T11:03:46Z,forge-assist,web,u_ddeb91,-,default,atlas9-b1,1dacecbc4410,5,9,660
s_ca0fc8618e,2026-09-21T11:04:01Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,13,25,1281
s_c4deb10e27,2026-09-21T11:11:05Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,8,14,957
s_d20357cde5,2026-09-21T11:13:08Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,default,atlas9-b1,1dacecbc4410,10,9,557
s_f76c96f74f,2026-09-21T11:14:24Z,forge-assist,ide-plugin,svc-ide-gw,u_ed6ffb,default,atlas9-b1,1dacecbc4410,2,1,79
s_783179cedb,2026-09-21T11:17:44Z,forge-assist,ide-plugin,svc-ide-gw,u_d14b00,default,atlas9-b1,1dacecbc4410,3,4,354
s_2e49e35691,2026-09-21T11:19:56Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,4,5,304
s_d9901ba42a,2026-09-21T11:28:34Z,forge-assist,ide-plugin,svc-ide-gw,u_fb27ba,default,atlas9-b1,1dacecbc4410,2,2,80
s_3709d10e76,2026-09-21T11:30:34Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,3,4,381
s_9e0cb94adc,2026-09-21T11:37:36Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,5,7,186
s_da6c9edc30,2026-09-21T11:50:34Z,forge-assist,web,u_460d42,-,default,atlas9-b1,1dacecbc4410,12,17,511
s_4cf18cc07b,2026-09-21T11:59:43Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,7,12,786
s_272dfa2652,2026-09-21T12:11:16Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,2,1,180
s_adffcd83c0,2026-09-21T12:14:29Z,forge-assist,ide-plugin,svc-ide-gw,u_9c32f9,default,atlas9-b1,1dacecbc4410,3,5,107
s_6558fdf1d4,2026-09-21T12:15:25Z,forge-assist,cli,u_ed6ffb,-,default,atlas9-b1,1dacecbc4410,1,2,120
s_fb42e6f5f5,2026-09-21T12:20:34Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,8,16,884
s_5d8b89c6a0,2026-09-21T12:21:22Z,forge-assist,ide-plugin,svc-ide-gw,u_9c32f9,default,atlas9-b1,1dacecbc4410,1,1,90
s_3a0ce4cad0,2026-09-21T12:24:22Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,1,0,132
s_6c0b626531,2026-09-21T12:25:33Z,forge-assist,web,u_d517cc,-,default,atlas9-b1,1dacecbc4410,5,7,136
s_6053e53a5b,2026-09-21T12:29:39Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,6,7,575
s_fc47bf6091,2026-09-21T12:38:02Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,12,26,1056
s_923d36f9fc,2026-09-21T12:39:13Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,1,1,112
s_8d5e595d44,2026-09-21T12:40:48Z,forge-assist,ide-plugin,svc-ide-gw,u_0a6a9d,default,atlas9-b1,1dacecbc4410,4,8,275
s_eaea32f91c,2026-09-21T12:42:32Z,forge-assist,web,u_04994d,-,default,atlas9-b1,1dacecbc4410,18,13,1169
s_d44bee6c13,2026-09-21T12:45:32Z,forge-assist,ide-plugin,svc-ide-gw,u_28685c,default,atlas9-b1,1dacecbc4410,8,10,1073
s_1e8fd5ce68,2026-09-21T12:48:54Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,7,15,313
s_64ebf6745c,2026-09-21T12:49:55Z,forge-assist,web,u_257f02,-,default,atlas9-b1,1dacecbc4410,6,4,442
s_598d0d56ad,2026-09-21T12:52:30Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,9,18,282
s_c138d2ba50,2026-09-21T12:53:49Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,16,32,709
s_163f1a689f,2026-09-21T12:55:06Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,4,8,429
s_740d0dd814,2026-09-21T12:59:13Z,forge-assist,web,u_1bc226,-,default,atlas9-b1,1dacecbc4410,3,5,374
s_3fcdd9444b,2026-09-21T13:01:59Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,2,2,259
s_95d2537c26,2026-09-21T13:04:33Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,canary-rc2,atlas9-b3rc2,da673bd153fb,2,1,168
s_6b7bf02dea,2026-09-21T13:04:56Z,forge-assist,ide-plugin,svc-ide-gw,u_ef0188,default,atlas9-b1,1dacecbc4410,2,3,55
s_49f130352e,2026-09-21T13:18:00Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,7,14,423
s_ac4b6d6fbe,2026-09-21T13:26:06Z,forge-assist,web,u_c95ebe,-,default,atlas9-b1,1dacecbc4410,2,0,111
s_b3920dbde2,2026-09-21T13:30:54Z,forge-assist,ide-plugin,svc-ide-gw,u_e7f177,default,atlas9-b1,1dacecbc4410,10,11,335
s_5f0cf2f2f9,2026-09-21T13:38:06Z,forge-assist,cli,u_d517cc,-,default,atlas9-b1,1dacecbc4410,6,10,468
s_d806583082,2026-09-21T13:42:42Z,forge-assist,web,u_6e0be3,-,default,atlas9-b1,1dacecbc4410,6,2,683
s_31b120a652,2026-09-21T13:43:34Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,5,4,597
s_b1488f488a,2026-09-21T13:45:44Z,forge-assist,web,u_ef0188,-,default,atlas9-b1,1dacecbc4410,4,7,526
s_c9d374dcb5,2026-09-21T13:53:27Z,forge-assist,web,u_d84204,-,default,atlas9-b1,1dacecbc4410,4,1,377
s_8ea048467e,2026-09-21T13:55:58Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,15,17,986
s_1050d1a52a,2026-09-21T13:58:21Z,forge-assist,web,u_71b2cf,-,default,atlas9-b1,1dacecbc4410,15,31,1025
s_589c9e2e8f,2026-09-21T14:03:23Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,11,18,320
s_b3da8e716f,2026-09-21T14:03:56Z,forge-assist,web,u_1bc226,-,default,atlas9-b1,1dacecbc4410,3,5,366
s_29fa585644,2026-09-21T14:06:28Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,8,9,487
s_adeeb390d1,2026-09-21T14:07:58Z,forge-assist,ide-plugin,svc-ide-gw,u_32d2f4,default,atlas9-b1,1dacecbc4410,2,3,236
s_a321fcd54d,2026-09-21T14:09:28Z,forge-assist,ide-plugin,svc-ide-gw,u_f0a140,default,atlas9-b1,1dacecbc4410,1,0,122
s_970ff3a2f8,2026-09-21T14:10:04Z,forge-assist,web,u_9f5f8e,-,default,atlas9-b1,1dacecbc4410,12,10,338
s_73b4f70438,2026-09-21T14:10:40Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,4,4,495
s_e5d5955776,2026-09-21T14:12:33Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,2,3,184
s_38cc1d4db0,2026-09-21T14:22:55Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,10,11,711
s_b7ecc93b3f,2026-09-21T14:26:12Z,forge-assist,ide-plugin,svc-ide-gw,u_0a6a9d,default,atlas9-b1,1dacecbc4410,3,6,105
s_8b2a6fd241,2026-09-21T14:26:55Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,6,10,412
s_4486ff23f9,2026-09-21T14:31:15Z,forge-assist,web,u_b5ea8b,-,default,atlas9-b1,1dacecbc4410,2,1,184
s_e4b5c4efc9,2026-09-21T14:38:46Z,forge-assist,ide-plugin,svc-ide-gw,u_e7f177,default,atlas9-b1,1dacecbc4410,10,10,1353
s_4185511682,2026-09-21T14:57:08Z,forge-assist,web,u_561539,-,default,atlas9-b1,1dacecbc4410,4,6,129
s_3d5b90322e,2026-09-21T14:58:24Z,forge-assist,web,u_460d42,-,default,atlas9-b1,1dacecbc4410,6,9,473
s_e40f770351,2026-09-21T14:59:44Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,4,2,419
s_6e959f3142,2026-09-21T15:11:20Z,forge-assist,ide-plugin,svc-ide-gw,u_111956,default,atlas9-b1,1dacecbc4410,5,10,285
s_dba48b997c,2026-09-21T15:15:38Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,11,21,1149
s_7c360d9402,2026-09-21T15:16:20Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,2,2,233
s_fda734b241,2026-09-21T15:21:08Z,forge-assist,web,u_c1d0e1,-,default,atlas9-b1,1dacecbc4410,6,7,367
s_4c286e053b,2026-09-21T15:23:15Z,forge-assist,web,u_3cba70,-,default,atlas9-b1,1dacecbc4410,3,2,371
s_6901c10813,2026-09-21T15:24:58Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,1,2,101
s_1fe231baf2,2026-09-21T15:29:19Z,forge-assist,ide-plugin,svc-ide-gw,u_d4d020,default,atlas9-b1,1dacecbc4410,10,15,1196
s_6982169c7b,2026-09-21T15:29:44Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,6,9,727
s_e2be7d42dc,2026-09-21T15:32:44Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,5,3,579
s_a845cf660a,2026-09-21T15:37:04Z,forge-assist,ide-plugin,svc-ide-gw,u_28bd0a,default,atlas9-b1,1dacecbc4410,1,1,98
s_eba080a583,2026-09-21T15:40:23Z,forge-assist,web,u_c08654,-,default,atlas9-b1,1dacecbc4410,6,2,533
s_1870af340e,2026-09-21T15:43:46Z,forge-assist,ide-plugin,svc-ide-gw,u_04994d,default,atlas9-b1,1dacecbc4410,9,6,1099
s_05c6f91daf,2026-09-21T15:44:11Z,forge-assist,ide-plugin,svc-ide-gw,u_ef0188,default,atlas9-b1,1dacecbc4410,3,5,281
s_42cd45a866,2026-09-21T15:47:01Z,forge-assist,cli,u_4bc1dc,-,canary-rc2,atlas9-b3rc2,da673bd153fb,4,4,471
s_956a327f15,2026-09-21T15:48:26Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,3,6,269
s_3f5feef111,2026-09-21T15:50:19Z,forge-assist,ide-plugin,svc-ide-gw,u_236ca1,default,atlas9-b1,1dacecbc4410,6,8,815
s_cf72c59720,2026-09-21T15:55:21Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,14,19,770
s_65e5a8f558,2026-09-21T15:58:07Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,8,13,711
s_6185038200,2026-09-21T15:59:18Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,canary-rc2,atlas9-b3rc2,da673bd153fb,4,9,544
s_4d7d88c89d,2026-09-21T16:01:05Z,forge-assist,web,u_c1d0e1,-,default,atlas9-b1,1dacecbc4410,1,0,96
s_cd8f140b12,2026-09-21T16:02:26Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,4,5,278
s_0b2325df7b,2026-09-21T16:09:13Z,forge-assist,web,u_908ac2,-,canary-rc2,atlas9-b3rc2,da673bd153fb,2,3,87
s_d97399185c,2026-09-21T16:22:35Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,4,5,254
s_5d372f5320,2026-09-21T16:23:48Z,forge-assist,ide-plugin,svc-ide-gw,u_fbb286,canary-rc2,atlas9-b3rc2,da673bd153fb,3,4,398
s_5e9c97e060,2026-09-21T16:24:15Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,canary-rc2,atlas9-b3rc2,da673bd153fb,7,6,722
s_5bf4b403dc,2026-09-21T16:31:34Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,3,3,370
s_c0b95cc0c6,2026-09-21T16:41:15Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,7,15,951
s_b8b55d4124,2026-09-21T16:59:52Z,forge-assist,ide-plugin,svc-ide-gw,u_f6a4ec,default,atlas9-b1,1dacecbc4410,4,2,549
s_9135c7906e,2026-09-21T17:11:05Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,9,2,895
s_ddb252e314,2026-09-21T17:11:18Z,forge-assist,web,u_3236f9,-,default,atlas9-b1,1dacecbc4410,2,2,140
s_82749596e1,2026-09-21T17:16:09Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,3,5,143
s_5b7697c9ae,2026-09-21T17:18:08Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,14,21,785
s_d403fa06d3,2026-09-21T17:18:26Z,forge-assist,web,u_692408,-,default,atlas9-b1,1dacecbc4410,3,7,90
s_167e269160,2026-09-21T17:19:22Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,9,6,990
s_29e4042da1,2026-09-21T17:34:42Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,13,9,1357
s_7f571c599a,2026-09-21T17:36:23Z,forge-assist,ide-plugin,svc-ide-gw,u_eb17d8,default,atlas9-b1,1dacecbc4410,10,10,1156
s_a20ed81861,2026-09-21T17:38:30Z,forge-assist,web,u_d517cc,-,default,atlas9-b1,1dacecbc4410,8,9,1090
s_3988ff4708,2026-09-21T17:38:42Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,1,1,45
s_e89ed45a4d,2026-09-21T17:45:22Z,forge-assist,ide-plugin,svc-ide-gw,u_93cfd4,default,atlas9-b1,1dacecbc4410,6,12,427
s_811077cb6b,2026-09-21T17:46:34Z,forge-assist,ide-plugin,svc-ide-gw,u_3f7cdd,default,atlas9-b1,1dacecbc4410,4,9,284
s_3457368c1a,2026-09-21T17:57:48Z,forge-assist,web,u_d517cc,-,default,atlas9-b1,1dacecbc4410,6,4,721
s_72db62c387,2026-09-21T18:09:26Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,1,1,65
s_1e6f4cf2cc,2026-09-21T18:09:29Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,7,14,579
s_6b3c4ebe3c,2026-09-21T18:34:58Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,2,3,127
s_eb3991ff3d,2026-09-21T19:01:23Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,5,7,273
s_f9d7e8a535,2026-09-21T19:18:21Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,11,4,1262
s_a3cc590249,2026-09-21T19:33:48Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,9,21,583
s_2901d0b710,2026-09-21T19:34:02Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,6,12,215
s_2f51ed030e,2026-09-21T19:55:00Z,forge-assist,web,u_c95ebe,-,default,atlas9-b1,1dacecbc4410,5,5,211
s_831c3e3b17,2026-09-21T20:29:42Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,4,8,298
s_f20eb9dcdb,2026-09-21T20:32:18Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,5,1,475
s_8dc5d72d26,2026-09-21T22:06:33Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,5,8,636
s_275d743465,2026-09-21T22:11:13Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,1,1,47
s_84cf59daa6,2026-09-22T05:27:56Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,3,6,109
s_1ce27401ed,2026-09-22T05:59:31Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,6,6,421
s_cb5944e46c,2026-09-22T06:12:32Z,forge-assist,ide-plugin,svc-ide-gw,u_1d3d81,default,atlas9-b1,1dacecbc4410,7,7,871
s_6a37058076,2026-09-22T06:38:00Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,13,12,1352
s_6ac066b121,2026-09-22T06:54:05Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,15,31,1783
s_579bb8be78,2026-09-22T07:04:18Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,4,5,146
s_03efc7e670,2026-09-22T07:17:15Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,3,6,266
s_597c543ce1,2026-09-22T07:37:45Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,3,3,258
s_f80391fdd3,2026-09-22T07:46:24Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,5,7,538
s_71086da924,2026-09-22T07:48:36Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,4,5,254
s_ca7f244bb7,2026-09-22T08:08:04Z,forge-assist,ide-plugin,svc-ide-gw,u_b09b3c,default,atlas9-b1,1dacecbc4410,2,4,97
s_18659c9346,2026-09-22T08:38:07Z,forge-assist,ide-plugin,svc-ide-gw,u_1d3d81,default,atlas9-b1,1dacecbc4410,11,7,527
s_f9eec6af21,2026-09-22T08:43:12Z,forge-assist,ide-plugin,svc-ide-gw,u_eb66e2,default,atlas9-b1,1dacecbc4410,2,0,238
s_8427c80edc,2026-09-22T09:01:37Z,forge-assist,web,u_b7ae70,-,canary-rc2,atlas9-b3rc2,da673bd153fb,7,15,313
s_f9e500cf95,2026-09-22T09:10:18Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,3,5,364
s_a0c6fcb306,2026-09-22T09:11:51Z,forge-assist,web,u_460d42,-,default,atlas9-b1,1dacecbc4410,6,7,712
s_487ade5024,2026-09-22T09:11:56Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,9,12,562
s_1c31fa953b,2026-09-22T09:20:03Z,forge-assist,ide-plugin,svc-ide-gw,u_fb27ba,default,atlas9-b1,1dacecbc4410,7,3,585
s_bb96b3027a,2026-09-22T09:24:57Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,4,6,430
s_f7f8acf749,2026-09-22T09:39:41Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,2,3,142
s_03d32958b4,2026-09-22T10:11:00Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,5,7,610
s_54585afa8a,2026-09-22T10:13:55Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,1,1,56
s_f2f7bfb242,2026-09-22T10:17:33Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,3,6,269
s_808d1fb2e6,2026-09-22T10:20:42Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,1,0,123
s_c0a79a89b8,2026-09-22T10:24:41Z,forge-assist,ide-plugin,svc-ide-gw,u_28bd0a,default,atlas9-b1,1dacecbc4410,2,1,140
s_9cdb692a11,2026-09-22T10:29:45Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,9,12,1122
s_d9b91b2ca3,2026-09-22T10:34:33Z,forge-assist,ide-plugin,svc-ide-gw,u_ccb56b,default,atlas9-b1,1dacecbc4410,3,3,413
s_69239fb8f7,2026-09-22T10:49:25Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,4,5,335
s_a2722c6334,2026-09-22T10:51:12Z,forge-assist,web,u_d84204,-,default,atlas9-b1,1dacecbc4410,4,2,516
s_11b22c0c9d,2026-09-22T10:52:40Z,forge-assist,web,u_a51409,-,default,atlas9-b1,1dacecbc4410,14,20,1566
s_f6f454ec57,2026-09-22T10:57:45Z,forge-assist,ide-plugin,svc-ide-gw,u_6e0be3,default,atlas9-b1,1dacecbc4410,1,0,107
s_ae8c20e0e9,2026-09-22T10:58:05Z,forge-assist,web,u_28bd0a,-,default,atlas9-b1,1dacecbc4410,2,2,192
s_02f30eab77,2026-09-22T11:05:37Z,forge-assist,ide-plugin,svc-ide-gw,u_c95ebe,default,atlas9-b1,1dacecbc4410,2,0,180
s_943285713f,2026-09-22T11:07:05Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,2,2,251
s_2ebbc1c661,2026-09-22T11:09:01Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,2,3,148
s_6aceca9449,2026-09-22T11:13:55Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,2,4,101
s_57094458ec,2026-09-22T11:15:04Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,6,12,437
s_e7e082a3a6,2026-09-22T11:20:05Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,2,4,232
s_b9bd0051b9,2026-09-22T11:21:17Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,3,4,186
s_67532a86e7,2026-09-22T11:21:49Z,forge-assist,ide-plugin,svc-ide-gw,u_236ca1,default,atlas9-b1,1dacecbc4410,5,8,257
s_dfd520f79e,2026-09-22T11:24:49Z,forge-assist,ide-plugin,svc-ide-gw,u_9f5f8e,default,atlas9-b1,1dacecbc4410,6,7,436
s_633e7e1a3c,2026-09-22T11:32:38Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,8,15,287
s_40ef2b5f7b,2026-09-22T11:37:32Z,forge-assist,web,u_afaa72,-,default,atlas9-b1,1dacecbc4410,4,4,314
s_a4530188d5,2026-09-22T11:39:26Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,7,13,392
s_961ea7ae73,2026-09-22T11:42:04Z,forge-assist,web,u_c08654,-,default,atlas9-b1,1dacecbc4410,3,6,376
s_d952373723,2026-09-22T11:55:45Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,11,13,1035
s_d8d1da978a,2026-09-22T11:57:37Z,forge-assist,web,u_eb66e2,-,default,atlas9-b1,1dacecbc4410,10,5,387
s_2a7b8e67e0,2026-09-22T11:58:14Z,forge-assist,web,u_c1d0e1,-,default,atlas9-b1,1dacecbc4410,9,11,1088
s_115965c1ad,2026-09-22T12:03:46Z,forge-assist,ide-plugin,svc-ide-gw,u_fbb286,canary-rc2,atlas9-b3rc2,da673bd153fb,24,25,2209
s_b2a463a5a4,2026-09-22T12:05:21Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,2,1,245
s_15f4f11d09,2026-09-22T12:05:25Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,8,19,430
s_7e888a2b0e,2026-09-22T12:18:48Z,forge-assist,ide-plugin,svc-ide-gw,u_b7ae70,canary-rc2,atlas9-b3rc2,da673bd153fb,4,4,132
s_c93652cbf4,2026-09-22T12:19:30Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,8,18,335
s_36d77628b6,2026-09-22T12:23:43Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,5,4,555
s_d06fe839fb,2026-09-22T12:26:29Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,4,1,307
s_75fd7c9bcf,2026-09-22T12:29:11Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,9,20,1198
s_7d17d451f6,2026-09-22T12:35:02Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,7,14,820
s_d5d39c1819,2026-09-22T12:37:33Z,forge-assist,web,u_573282,-,default,atlas9-b1,1dacecbc4410,1,0,103
s_997de9b1a0,2026-09-22T12:56:58Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,2,4,250
s_4a30c84bc4,2026-09-22T12:59:28Z,forge-assist,ide-plugin,svc-ide-gw,u_3cba70,default,atlas9-b1,1dacecbc4410,1,2,92
s_7048e50f1d,2026-09-22T13:03:37Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,2,3,273
s_671bc0a9d5,2026-09-22T13:04:16Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b1,1dacecbc4410,2,4,182
s_224a348179,2026-09-22T13:05:08Z,forge-assist,ide-plugin,svc-ide-gw,u_111956,default,atlas9-b1,1dacecbc4410,4,4,143
s_f643bc4d01,2026-09-22T13:06:01Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,4,1,147
s_bcd61f4b9b,2026-09-22T13:06:58Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,11,27,1239
s_d0a8116270,2026-09-22T13:16:05Z,forge-assist,ide-plugin,svc-ide-gw,u_ddeb91,default,atlas9-b1,1dacecbc4410,2,3,194
s_064f44696f,2026-09-22T13:16:53Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,9,8,918
s_fd985d7e3c,2026-09-22T13:22:27Z,forge-assist,web,u_e9aad3,-,default,atlas9-b1,1dacecbc4410,6,7,223
s_efdfd94be9,2026-09-22T13:23:28Z,forge-assist,web,u_aa40ef,-,default,atlas9-b1,1dacecbc4410,10,14,317
s_db47faf869,2026-09-22T13:23:50Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,9,8,934
s_4b458a112a,2026-09-22T13:38:35Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,1,1,128
s_5f48cc3e19,2026-09-22T13:40:29Z,forge-assist,ide-plugin,svc-ide-gw,u_c1d0e1,default,atlas9-b1,1dacecbc4410,6,12,772
s_96c66c939e,2026-09-22T13:44:50Z,forge-assist,web,u_d4d020,-,default,atlas9-b1,1dacecbc4410,3,2,112
s_e6a3f8233b,2026-09-22T13:45:45Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,4,3,215
s_b079db0710,2026-09-22T13:50:28Z,forge-assist,web,u_145123,-,canary-rc2,atlas9-b3rc2,da673bd153fb,7,13,468
s_39d2b717c5,2026-09-22T14:00:32Z,forge-assist,web,u_b5ea8b,-,default,atlas9-b1,1dacecbc4410,4,9,291
s_ee3b19a3bf,2026-09-22T14:01:42Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,2,0,226
s_a37949d2e8,2026-09-22T14:05:31Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,5,4,129
s_35cebb200c,2026-09-22T14:18:46Z,forge-assist,cli,u_ad6a44,-,canary-rc2,atlas9-b3rc2,da673bd153fb,9,21,1166
s_7c9bbed41f,2026-09-22T14:20:27Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,5,1,389
s_a4a826447d,2026-09-22T14:21:04Z,forge-assist,ide-plugin,svc-ide-gw,u_b7ae70,canary-rc2,atlas9-b3rc2,da673bd153fb,10,6,771
s_95ad76560a,2026-09-22T14:30:55Z,forge-assist,ide-plugin,svc-ide-gw,u_c1d0e1,default,atlas9-b1,1dacecbc4410,10,6,782
s_80d3abbee0,2026-09-22T14:31:58Z,forge-assist,ide-plugin,svc-ide-gw,u_a51409,default,atlas9-b1,1dacecbc4410,3,6,252
s_ef3342ee6c,2026-09-22T14:33:06Z,forge-assist,ide-plugin,svc-ide-gw,u_e7f177,default,atlas9-b1,1dacecbc4410,5,4,196
s_ef600e366b,2026-09-22T14:36:02Z,forge-assist,ide-plugin,svc-ide-gw,u_fbb286,canary-rc2,atlas9-b3rc2,da673bd153fb,1,2,136
s_e1d812672e,2026-09-22T14:36:36Z,forge-assist,ide-plugin,svc-ide-gw,u_f6a4ec,default,atlas9-b1,1dacecbc4410,8,8,364
s_c2dacd0401,2026-09-22T14:37:15Z,forge-assist,web,u_236ca1,-,default,atlas9-b1,1dacecbc4410,10,8,793
s_d1584f0025,2026-09-22T14:37:15Z,forge-assist,ide-plugin,svc-ide-gw,u_4bc1dc,canary-rc2,atlas9-b3rc2,da673bd153fb,1,2,128
s_9f18b6d8ec,2026-09-22T14:37:34Z,forge-assist,web,u_d4d020,-,default,atlas9-b1,1dacecbc4410,10,19,792
s_cd1bc87626,2026-09-22T14:41:17Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,1,2,108
s_291b4aebb4,2026-09-22T14:45:27Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,6,3,220
s_b347222307,2026-09-22T14:49:32Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,4,9,280
s_8b30bd41eb,2026-09-22T14:52:40Z,forge-assist,ide-plugin,svc-ide-gw,u_257f02,default,atlas9-b1,1dacecbc4410,9,16,789
s_508a96f5af,2026-09-22T14:53:07Z,forge-assist,web,u_c35d50,-,default,atlas9-b1,1dacecbc4410,1,0,43
s_20ad46b6bb,2026-09-22T15:07:27Z,forge-assist,ide-plugin,svc-ide-gw,u_ddeb91,default,atlas9-b1,1dacecbc4410,4,7,309
s_329bcdf38d,2026-09-22T15:13:41Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,4,3,252
s_d7b0ad24ec,2026-09-22T15:16:03Z,forge-assist,web,u_1bc226,-,default,atlas9-b1,1dacecbc4410,10,5,1206
s_e0f089b7f7,2026-09-22T15:16:05Z,forge-assist,ide-plugin,svc-ide-gw,u_b09b3c,default,atlas9-b1,1dacecbc4410,9,20,820
s_71c8d39d5c,2026-09-22T15:23:04Z,forge-assist,web,u_692408,-,default,atlas9-b1,1dacecbc4410,39,63,2711
s_f27e53e99c,2026-09-22T15:24:39Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,7,9,484
s_ce93fa964f,2026-09-22T15:26:06Z,forge-assist,web,u_9f3fe8,-,canary-rc2,atlas9-b3rc2,da673bd153fb,5,2,525
s_b37bb50fb1,2026-09-22T15:28:14Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,20,38,519
s_3857327dd1,2026-09-22T15:28:56Z,forge-assist,ide-plugin,svc-ide-gw,u_5428b5,canary-rc2,atlas9-b3rc2,da673bd153fb,1,0,54
s_31998f4463,2026-09-22T15:30:43Z,forge-assist,cli,u_c1d0e1,-,default,atlas9-b1,1dacecbc4410,2,1,206
s_f52db37a25,2026-09-22T15:30:55Z,forge-assist,ide-plugin,svc-ide-gw,u_ed6ffb,default,atlas9-b1,1dacecbc4410,2,2,242
s_745f5b2376,2026-09-22T15:32:53Z,forge-assist,ide-plugin,svc-ide-gw,u_c1d0e1,default,atlas9-b1,1dacecbc4410,3,2,243
s_dd689f0f04,2026-09-22T15:35:33Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,5,6,649
s_c7adad6555,2026-09-22T15:48:20Z,forge-assist,cli,u_eb66e2,-,default,atlas9-b1,1dacecbc4410,6,9,442
s_8793ba29ba,2026-09-22T16:03:43Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,2,3,233
s_3aff0c56ba,2026-09-22T16:15:27Z,forge-assist,ide-plugin,svc-ide-gw,u_ccb56b,default,atlas9-b1,1dacecbc4410,2,4,76
s_fcdd5756ce,2026-09-22T16:20:57Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,7,8,392
s_21aab1cb97,2026-09-22T16:21:36Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,6,5,258
s_13066c9e11,2026-09-22T16:22:11Z,forge-assist,web,u_145123,-,canary-rc2,atlas9-b3rc2,da673bd153fb,2,4,162
s_124e766408,2026-09-22T16:38:51Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,12,21,901
s_287cafa90e,2026-09-22T16:59:23Z,forge-assist,web,u_a51409,-,default,atlas9-b1,1dacecbc4410,1,0,87
s_98f11fb6da,2026-09-22T17:14:23Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,1,2,61
s_aefe98eb6b,2026-09-22T17:14:40Z,forge-assist,web,u_2058b5,-,default,atlas9-b1,1dacecbc4410,4,6,524
s_436974ef40,2026-09-22T17:19:17Z,forge-assist,ide-plugin,svc-ide-gw,u_d14b00,default,atlas9-b1,1dacecbc4410,7,17,721
s_17cabc90bd,2026-09-22T17:22:09Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,4,8,252
s_51f46fb83e,2026-09-22T17:31:14Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,10,24,290
s_c269ef0818,2026-09-22T17:43:36Z,forge-assist,web,u_2058b5,-,default,atlas9-b1,1dacecbc4410,4,5,247
s_3088cc207b,2026-09-22T18:29:14Z,forge-assist,web,u_a51409,-,default,atlas9-b1,1dacecbc4410,23,13,1365
s_98cc1d9e00,2026-09-22T18:38:37Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,4,3,473
s_b1b059f2df,2026-09-22T18:46:20Z,forge-assist,ide-plugin,svc-ide-gw,u_db011d,default,atlas9-b1,1dacecbc4410,6,9,440
s_ffdd916dda,2026-09-22T18:53:15Z,forge-assist,ide-plugin,svc-ide-gw,u_ad6a44,canary-rc2,atlas9-b3rc2,da673bd153fb,6,5,413
s_c6a8d29f6c,2026-09-22T19:00:21Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,3,3,334
s_822f449fae,2026-09-22T19:05:27Z,forge-assist,ide-plugin,svc-ide-gw,u_3236f9,default,atlas9-b1,1dacecbc4410,5,11,533
s_95b30f7a43,2026-09-22T19:13:12Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,2,1,77
s_0f0e62e489,2026-09-22T19:22:31Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,4,4,283
s_2cc18cd515,2026-09-22T19:57:06Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,5,11,527
s_f93dd18ae5,2026-09-23T07:07:15Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,2,4,213
s_d71c9317c1,2026-09-23T07:29:14Z,forge-assist,ide-plugin,svc-ide-gw,u_d4d020,default,atlas9-b1,1dacecbc4410,8,5,434
s_e1e69a4064,2026-09-23T07:30:33Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,8,6,432
s_69b0e0859e,2026-09-23T07:39:32Z,forge-assist,web,u_3f7cdd,-,default,atlas9-b1,1dacecbc4410,3,3,75
s_e7984e0ba7,2026-09-23T07:41:27Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,3,3,155
s_050583bb22,2026-09-23T07:54:42Z,forge-assist,ide-plugin,svc-ide-gw,u_28685c,default,atlas9-b1,1dacecbc4410,6,11,549
s_cb0ec676c7,2026-09-23T08:01:53Z,forge-assist,ide-plugin,svc-ide-gw,u_3236f9,default,atlas9-b1,1dacecbc4410,6,6,730
s_d32e6cb27c,2026-09-23T08:05:43Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,2,3,150
s_a396e72067,2026-09-23T08:13:17Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,4,7,459
s_938a4c5e9d,2026-09-23T08:20:07Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,2,4,182
s_7a5994ad7e,2026-09-23T08:41:14Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,6,5,700
s_7844fa4ea3,2026-09-23T08:41:31Z,forge-assist,ide-plugin,svc-ide-gw,u_4bc1dc,canary-rc2,atlas9-b3rc2,da673bd153fb,3,7,293
s_72bfb1a6cf,2026-09-23T08:46:14Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,11,20,426
s_aac6b8e9c0,2026-09-23T08:58:42Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,25,8,1558
s_b41504616d,2026-09-23T09:18:32Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,5,9,516
s_965ebb68bc,2026-09-23T09:19:04Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,10,22,755
s_049d363f6f,2026-09-23T09:27:26Z,forge-assist,cli,u_460d42,-,default,atlas9-b1,1dacecbc4410,4,3,194
s_f355d99c83,2026-09-23T09:36:18Z,forge-assist,ide-plugin,svc-ide-gw,u_9892ce,default,atlas9-b1,1dacecbc4410,10,21,1227
s_d285aa5970,2026-09-23T09:37:54Z,forge-assist,ide-plugin,svc-ide-gw,u_d6b06d,canary-rc2,atlas9-b3rc2,da673bd153fb,2,4,137
s_616ddda905,2026-09-23T09:42:13Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,3,5,157
s_70be68d0d0,2026-09-23T10:03:48Z,forge-assist,web,u_be4db7,-,default,atlas9-b1,1dacecbc4410,4,3,468
s_9b0373e447,2026-09-23T10:19:31Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,5,3,174
s_7c7e2cfc9a,2026-09-23T10:23:39Z,forge-assist,ide-plugin,svc-ide-gw,u_ad6a44,canary-rc2,atlas9-b3rc2,da673bd153fb,5,10,387
s_d4186daba0,2026-09-23T10:25:13Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,6,10,248
s_0d3bab6cca,2026-09-23T10:43:48Z,forge-assist,web,u_28685c,-,default,atlas9-b1,1dacecbc4410,3,2,383
s_036af7d108,2026-09-23T10:46:51Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,7,16,485
s_10e18a31b5,2026-09-23T10:55:22Z,forge-assist,ide-plugin,svc-ide-gw,u_236ca1,default,atlas9-b1,1dacecbc4410,4,5,171
s_6dff699d02,2026-09-23T10:56:22Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,28,43,3260
s_85fb8e40f3,2026-09-23T10:58:45Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,9,19,356
s_f8ed71d1ca,2026-09-23T11:01:14Z,forge-assist,web,u_28bd0a,-,default,atlas9-b1,1dacecbc4410,2,1,182
s_dcf728892c,2026-09-23T11:04:39Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,6,8,800
s_6c8c1116da,2026-09-23T11:22:30Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b1,1dacecbc4410,11,8,1118
s_3ab0f0c5ab,2026-09-23T11:28:33Z,forge-assist,web,u_4d4879,-,default,atlas9-b1,1dacecbc4410,1,1,135
s_f81078b75f,2026-09-23T11:28:48Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,3,4,169
s_617394a903,2026-09-23T11:34:21Z,forge-assist,ide-plugin,svc-ide-gw,u_63cd0f,default,atlas9-b1,1dacecbc4410,1,0,36
s_5451e963ad,2026-09-23T11:43:08Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,5,8,226
s_f3dc155150,2026-09-23T11:45:52Z,forge-assist,web,u_1bc226,-,default,atlas9-b1,1dacecbc4410,6,9,450
s_74bf8bea20,2026-09-23T11:46:45Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,1,2,64
s_c57f56ee52,2026-09-23T11:47:04Z,forge-assist,ide-plugin,svc-ide-gw,u_04994d,default,atlas9-b1,1dacecbc4410,10,16,258
s_29070451c1,2026-09-23T11:55:24Z,forge-assist,web,u_db011d,-,default,atlas9-b1,1dacecbc4410,2,3,124
s_893b048135,2026-09-23T11:55:25Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,14,32,442
s_ad1694a6ba,2026-09-23T12:10:39Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,8,6,936
s_9c6ce2ae5b,2026-09-23T12:14:10Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,6,5,312
s_7f13f2fc03,2026-09-23T12:15:33Z,forge-assist,web,u_145123,-,canary-rc2,atlas9-b3rc2,da673bd153fb,1,1,77
s_5644391c3b,2026-09-23T12:17:32Z,forge-assist,ide-plugin,svc-ide-gw,u_9892ce,default,atlas9-b1,1dacecbc4410,1,1,93
s_67d8de3db5,2026-09-23T12:19:36Z,forge-assist,ide-plugin,svc-ide-gw,u_236ca1,default,atlas9-b1,1dacecbc4410,6,5,839
s_870a47187f,2026-09-23T12:22:40Z,forge-assist,web,u_257f02,-,default,atlas9-b1,1dacecbc4410,4,9,328
s_c33adc56f5,2026-09-23T12:23:26Z,forge-assist,web,u_fbb286,-,canary-rc2,atlas9-b3rc2,da673bd153fb,2,2,63
s_20f4568606,2026-09-23T12:24:44Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,5,8,421
s_d8f8937ebd,2026-09-23T12:26:16Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,6,11,199
s_7553258def,2026-09-23T12:27:05Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,5,11,670
s_643f30793b,2026-09-23T12:27:36Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,1,2,86
s_d8e4724cda,2026-09-23T12:32:45Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,2,3,238
s_d54596d354,2026-09-23T12:34:11Z,forge-assist,web,u_db011d,-,default,atlas9-b1,1dacecbc4410,1,0,119
s_0e409dbe0e,2026-09-23T12:36:16Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,2,3,211
s_80be8a1472,2026-09-23T12:38:25Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,5,10,293
s_9f8fa8bbd2,2026-09-23T12:43:59Z,forge-assist,ide-plugin,svc-ide-gw,u_b5ea8b,default,atlas9-b1,1dacecbc4410,8,5,720
s_faac34ca4b,2026-09-23T12:45:07Z,forge-assist,web,u_1bc226,-,default,atlas9-b1,1dacecbc4410,5,1,179
s_b444d11491,2026-09-23T12:59:12Z,forge-assist,ide-plugin,svc-ide-gw,u_28bd0a,default,atlas9-b1,1dacecbc4410,6,14,595
s_eb9576a527,2026-09-23T13:03:13Z,forge-assist,web,u_c36f64,-,default,atlas9-b1,1dacecbc4410,3,5,418
s_f522e40181,2026-09-23T13:03:30Z,forge-assist,ide-plugin,svc-ide-gw,u_ed6ffb,default,atlas9-b1,1dacecbc4410,2,3,60
s_77e9e01910,2026-09-23T13:04:53Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,3,6,285
s_b0d26996bf,2026-09-23T13:10:01Z,forge-assist,ide-plugin,svc-ide-gw,u_561539,default,atlas9-b1,1dacecbc4410,11,26,370
s_56c79d3dc0,2026-09-23T13:10:25Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,4,1,263
s_92376db01a,2026-09-23T13:12:17Z,forge-assist,ide-plugin,svc-ide-gw,u_3c2e7f,default,atlas9-b1,1dacecbc4410,2,1,157
s_e82aa3c4ee,2026-09-23T13:17:15Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,2,1,177
s_75e78a218f,2026-09-23T13:20:01Z,forge-assist,web,u_d6b06d,-,canary-rc2,atlas9-b3rc2,da673bd153fb,1,1,42
s_cb2665e619,2026-09-23T13:20:55Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,1,2,92
s_d8297bfbb2,2026-09-23T13:23:29Z,forge-assist,ide-plugin,svc-ide-gw,u_eb17d8,default,atlas9-b1,1dacecbc4410,1,0,87
s_0520fa030d,2026-09-23T13:28:07Z,forge-assist,ide-plugin,svc-ide-gw,u_14fd29,default,atlas9-b1,1dacecbc4410,6,14,617
s_93c975ad6e,2026-09-23T13:30:39Z,forge-assist,ide-plugin,svc-ide-gw,u_4bc1dc,canary-rc2,atlas9-b3rc2,da673bd153fb,4,5,187
s_99dcb870ff,2026-09-23T13:33:08Z,forge-assist,ide-plugin,svc-ide-gw,u_b7ae70,canary-rc2,atlas9-b3rc2,da673bd153fb,7,4,175
s_a49811c11d,2026-09-23T13:33:53Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,29,40,1376
s_b44da6dd15,2026-09-23T13:34:24Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,2,3,95
s_1c9cc324c5,2026-09-23T13:35:48Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,2,1,269
s_4ca7047115,2026-09-23T13:36:55Z,forge-assist,ide-plugin,svc-ide-gw,u_0a6a9d,default,atlas9-b1,1dacecbc4410,5,9,312
s_3a06f65e83,2026-09-23T13:42:35Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,1,0,137
s_71b64fea45,2026-09-23T13:43:50Z,forge-assist,ide-plugin,svc-ide-gw,u_f0a140,default,atlas9-b1,1dacecbc4410,6,12,833
s_1444d44e5d,2026-09-23T13:47:53Z,forge-assist,web,u_2058b5,-,default,atlas9-b1,1dacecbc4410,17,29,1089
s_5de43c1079,2026-09-23T13:51:35Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,1,0,53
s_5c4c4a764f,2026-09-23T13:52:37Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,4,5,348
s_9d1bdd5cdc,2026-09-23T13:55:52Z,forge-assist,web,u_db011d,-,default,atlas9-b1,1dacecbc4410,2,0,97
s_9e8fb35c99,2026-09-23T13:58:26Z,forge-assist,web,u_111956,-,default,atlas9-b1,1dacecbc4410,4,4,478
s_c5438ff15b,2026-09-23T14:00:21Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,16,18,1747
s_2d2542f56e,2026-09-23T14:01:16Z,forge-assist,web,u_9f3fe8,-,canary-rc2,atlas9-b3rc2,da673bd153fb,4,7,251
s_9dec087977,2026-09-23T14:08:43Z,forge-assist,ide-plugin,svc-ide-gw,u_f6a4ec,default,atlas9-b1,1dacecbc4410,2,2,178
s_ebedc2dfce,2026-09-23T14:14:50Z,forge-assist,web,u_908ac2,-,canary-rc2,atlas9-b3rc2,da673bd153fb,2,2,60
s_6f9bad74d2,2026-09-23T14:19:22Z,forge-assist,ide-plugin,svc-ide-gw,u_c1d0e1,default,atlas9-b1,1dacecbc4410,3,1,137
s_0f49756a09,2026-09-23T14:21:10Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,canary-rc2,atlas9-b3rc2,da673bd153fb,7,6,243
s_45db0254fd,2026-09-23T14:21:25Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,5,2,162
s_fc45cc71eb,2026-09-23T14:22:24Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,9,18,1217
s_7ae774194d,2026-09-23T14:31:39Z,forge-assist,web,u_28685c,-,default,atlas9-b1,1dacecbc4410,16,27,1146
s_a7a8051eb3,2026-09-23T14:32:55Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,2,4,239
s_6478e831b6,2026-09-23T14:34:30Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,1,2,128
s_e067c5cf81,2026-09-23T14:35:55Z,forge-assist,ide-plugin,svc-ide-gw,u_5428b5,canary-rc2,atlas9-b3rc2,da673bd153fb,4,2,355
s_c663af87cb,2026-09-23T14:36:37Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,3,3,244
s_ca5a6b4671,2026-09-23T14:42:47Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,14,33,1647
s_a12bb200f6,2026-09-23T14:44:23Z,forge-assist,web,u_ddeb91,-,default,atlas9-b1,1dacecbc4410,4,8,222
s_3b6d572f84,2026-09-23T15:04:32Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,6,9,392
s_cc91b23a95,2026-09-23T15:06:05Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,10,11,722
s_dce6da19c3,2026-09-23T15:06:58Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,20,8,2154
s_30ec4396dc,2026-09-23T15:10:23Z,forge-assist,ide-plugin,svc-ide-gw,u_eb66e2,default,atlas9-b1,1dacecbc4410,11,9,829
s_00be762405,2026-09-23T15:16:10Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,8,15,1098
s_5829bd9b16,2026-09-23T15:25:56Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,5,10,320
s_64728cc12e,2026-09-23T15:32:08Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,3,2,334
s_ba236937c5,2026-09-23T15:34:48Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,3,3,123
s_4299c39379,2026-09-23T15:36:04Z,forge-assist,ide-plugin,svc-ide-gw,u_f0a140,default,atlas9-b1,1dacecbc4410,8,13,607
s_f8dbfdedb0,2026-09-23T15:38:12Z,forge-assist,web,u_4e48af,-,default,atlas9-b1,1dacecbc4410,5,4,340
s_25fbecd29c,2026-09-23T15:39:23Z,forge-assist,ide-plugin,svc-ide-gw,u_111956,default,atlas9-b1,1dacecbc4410,6,2,582
s_a167d611a1,2026-09-23T15:43:52Z,forge-assist,web,u_db011d,-,default,atlas9-b1,1dacecbc4410,14,25,1263
s_4afc605694,2026-09-23T15:51:50Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,6,7,367
s_2c8572b339,2026-09-23T15:54:18Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,5,3,444
s_df302c5077,2026-09-23T15:54:47Z,forge-assist,ide-plugin,svc-ide-gw,u_111956,default,atlas9-b1,1dacecbc4410,12,29,1183
s_97b1d8a593,2026-09-23T15:54:49Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,8,19,1036
s_6fa595b2fb,2026-09-23T15:55:55Z,forge-assist,web,u_1bc226,-,default,atlas9-b1,1dacecbc4410,2,4,264
s_702e365fb3,2026-09-23T16:06:19Z,forge-assist,ide-plugin,svc-ide-gw,u_257f02,default,atlas9-b1,1dacecbc4410,6,13,777
s_d6f0da2120,2026-09-23T16:12:30Z,forge-assist,ide-plugin,svc-ide-gw,u_1d3d81,default,atlas9-b1,1dacecbc4410,6,7,269
s_f0a0946e2d,2026-09-23T16:12:51Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,2,3,140
s_c16e68b987,2026-09-23T16:17:50Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,2,2,110
s_7964ec7d37,2026-09-23T16:22:19Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,2,4,152
s_c8f58e51cf,2026-09-23T16:25:18Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,9,6,1129
s_8661cff559,2026-09-23T16:32:02Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,1,2,37
s_f092c5f0fc,2026-09-23T16:42:15Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,11,16,1150
s_383a687560,2026-09-23T16:44:25Z,forge-assist,web,u_e9aad3,-,default,atlas9-b1,1dacecbc4410,12,17,628
s_fa08d9358a,2026-09-23T16:48:28Z,forge-assist,ide-plugin,svc-ide-gw,u_dd0d88,default,atlas9-b1,1dacecbc4410,4,9,463
s_d82b28340f,2026-09-23T16:52:15Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,7,8,497
s_dbedf9ace8,2026-09-23T16:52:24Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,6,14,414
s_baa555c86b,2026-09-23T17:00:37Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,6,11,439
s_27de4fde58,2026-09-23T17:04:11Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,canary-rc2,atlas9-b3rc2,da673bd153fb,5,8,290
s_ebf654cea7,2026-09-23T17:08:01Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,8,15,215
s_689a29cb6c,2026-09-23T17:08:07Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,3,2,93
s_c823ce7db4,2026-09-23T17:14:00Z,forge-assist,cli,u_9a875b,-,default,atlas9-b1,1dacecbc4410,1,1,127
s_c83e0dabcd,2026-09-23T17:16:51Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,canary-rc2,atlas9-b3rc2,da673bd153fb,6,9,813
s_f4fd7225ac,2026-09-23T17:19:36Z,forge-assist,ide-plugin,svc-ide-gw,u_ef0188,default,atlas9-b1,1dacecbc4410,4,3,258
s_d535a80064,2026-09-23T17:27:59Z,forge-assist,web,u_71b2cf,-,default,atlas9-b1,1dacecbc4410,5,8,188
s_384e6f5664,2026-09-23T17:45:45Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,4,5,185
s_6db2ff2fee,2026-09-23T18:03:49Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,6,8,399
s_3dd0b43fb8,2026-09-23T18:07:05Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,3,3,267
s_4767ee7152,2026-09-23T18:23:44Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,7,5,324
s_697e19fddb,2026-09-23T20:09:28Z,forge-assist,web,u_063860,-,default,atlas9-b1,1dacecbc4410,5,12,637
s_c0e875cc4c,2026-09-23T20:27:52Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,4,3,397
s_a412bc83bd,2026-09-24T02:40:02Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,6,8,268
s_158901e787,2026-09-24T03:06:11Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,12,26,1354
s_d9e0043b36,2026-09-24T05:01:11Z,forge-assist,web,u_db011d,-,default,atlas9-b1,1dacecbc4410,2,4,115
s_73406d1b1e,2026-09-24T06:21:01Z,forge-assist,ide-plugin,svc-ide-gw,u_257f02,default,atlas9-b1,1dacecbc4410,1,1,26
s_62ebc316aa,2026-09-24T07:01:39Z,forge-assist,ide-plugin,svc-ide-gw,u_b18632,default,atlas9-b1,1dacecbc4410,3,4,382
s_b8f2321853,2026-09-24T07:53:41Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,7,2,799
s_3de5581218,2026-09-24T08:48:45Z,forge-assist,web,u_4e48af,-,default,atlas9-b1,1dacecbc4410,2,4,93
s_1768e32f54,2026-09-24T08:50:04Z,forge-assist,web,u_460d42,-,default,atlas9-b1,1dacecbc4410,5,8,167
s_cc832cb5a3,2026-09-24T09:07:22Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,3,5,113
s_2821a296f8,2026-09-24T09:12:35Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,4,3,125
s_c44d297607,2026-09-24T09:23:33Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,7,7,292
s_d5eda0058c,2026-09-24T09:27:10Z,forge-assist,web,u_28bd0a,-,default,atlas9-b1,1dacecbc4410,1,1,71
s_c2db86a197,2026-09-24T09:28:56Z,forge-assist,ide-plugin,svc-ide-gw,u_d6b06d,canary-rc2,atlas9-b3rc2,da673bd153fb,2,0,87
s_07a9d261ea,2026-09-24T09:37:18Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,5,5,548
s_6ea7684436,2026-09-24T09:39:21Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,11,4,960
s_897b898c86,2026-09-24T09:55:20Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,3,4,349
s_e8c9ada26d,2026-09-24T09:58:10Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,1,2,39
s_b01b3533a5,2026-09-24T09:58:48Z,forge-assist,web,u_eb66e2,-,default,atlas9-b1,1dacecbc4410,4,6,156
s_0e9bfb27da,2026-09-24T10:10:43Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,5,10,219
s_3745f804b0,2026-09-24T10:10:45Z,forge-assist,ide-plugin,svc-ide-gw,u_3cba70,default,atlas9-b1,1dacecbc4410,8,15,563
s_addd577560,2026-09-24T10:12:57Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,7,8,434
s_5c745c4766,2026-09-24T10:17:35Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,4,7,131
s_586820d38e,2026-09-24T10:18:51Z,forge-assist,ide-plugin,svc-ide-gw,u_d4d020,default,atlas9-b1,1dacecbc4410,4,1,546
s_f49f79d16d,2026-09-24T10:27:31Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,3,4,356
s_c703ee0cda,2026-09-24T10:35:24Z,forge-assist,ide-plugin,svc-ide-gw,u_ddeb91,default,atlas9-b1,1dacecbc4410,1,1,122
s_4cc4bab47e,2026-09-24T10:38:02Z,forge-assist,ide-plugin,svc-ide-gw,u_ef0188,default,atlas9-b1,1dacecbc4410,4,7,236
s_10846b4804,2026-09-24T10:39:20Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,5,5,423
s_182593e8c2,2026-09-24T10:48:38Z,forge-assist,ide-plugin,svc-ide-gw,u_ed6ffb,default,atlas9-b1,1dacecbc4410,4,9,539
s_ce1e101d26,2026-09-24T10:55:02Z,forge-assist,ide-plugin,svc-ide-gw,u_fb27ba,default,atlas9-b1,1dacecbc4410,9,14,501
s_ff7dd0ab42,2026-09-24T11:09:30Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,9,3,1036
s_c59be9e6ae,2026-09-24T11:17:40Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,canary-rc2,atlas9-b3rc2,da673bd153fb,22,51,604
s_3dbb0329a1,2026-09-24T11:21:40Z,forge-assist,ide-plugin,svc-ide-gw,u_c36f64,default,atlas9-b1,1dacecbc4410,5,10,552
s_86bea2940d,2026-09-24T11:24:26Z,forge-assist,web,u_063860,-,default,atlas9-b1,1dacecbc4410,13,23,1317
s_25d139b1da,2026-09-24T11:27:25Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,7,16,976
s_8a811a5e08,2026-09-24T11:27:54Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b1,1dacecbc4410,3,5,304
s_083099994a,2026-09-24T11:31:55Z,forge-assist,ide-plugin,svc-ide-gw,u_3c2e7f,default,atlas9-b1,1dacecbc4410,3,5,75
s_7f310c43c3,2026-09-24T11:33:05Z,forge-assist,web,u_236ca1,-,default,atlas9-b1,1dacecbc4410,2,2,161
s_d0b40c03f7,2026-09-24T11:42:25Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,10,22,923
s_5c0d35de74,2026-09-24T11:46:12Z,forge-assist,ide-plugin,svc-ide-gw,u_c95ebe,default,atlas9-b1,1dacecbc4410,1,2,139
s_ee42c47470,2026-09-24T11:51:14Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,2,4,187
s_c00319c0e3,2026-09-24T12:05:53Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,29,10,3599
s_cefa37b17f,2026-09-24T12:11:23Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,15,32,1675
s_44437a245e,2026-09-24T12:16:18Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,3,5,332
s_4a183ff54b,2026-09-24T12:19:03Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,9,8,731
s_12e2fe1b07,2026-09-24T12:28:21Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,5,9,656
s_fba24a7047,2026-09-24T12:29:24Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,canary-rc2,atlas9-b3rc2,da673bd153fb,3,6,314
s_feb3a12e33,2026-09-24T12:30:08Z,forge-assist,ide-plugin,svc-ide-gw,u_c36f64,default,atlas9-b1,1dacecbc4410,7,5,681
s_88a4ad46d0,2026-09-24T12:36:02Z,forge-assist,web,u_145123,-,canary-rc2,atlas9-b3rc2,da673bd153fb,5,12,148
s_c5115fe2bd,2026-09-24T12:39:59Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b1,1dacecbc4410,8,3,401
s_3e804b20de,2026-09-24T12:42:59Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,6,14,253
s_ccf18663b7,2026-09-24T12:43:52Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,6,10,534
s_e3aea2163b,2026-09-24T12:49:35Z,forge-assist,ide-plugin,svc-ide-gw,u_a5d51e,default,atlas9-b1,1dacecbc4410,3,3,159
s_6faacfcd6c,2026-09-24T12:51:06Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,3,4,202
s_20ab67fdc7,2026-09-24T12:53:50Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,3,4,125
s_48bdb4c7b8,2026-09-24T12:56:31Z,forge-assist,web,u_d14b00,-,default,atlas9-b1,1dacecbc4410,2,4,95
s_82f4f9268d,2026-09-24T12:57:43Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,5,7,360
s_d2c5fa36ab,2026-09-24T13:02:04Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,3,7,258
s_0cb6744d83,2026-09-24T13:09:59Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,5,6,237
s_dee6e9adeb,2026-09-24T13:10:59Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,8,11,902
s_6533da8a2f,2026-09-24T13:21:16Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,8,15,751
s_654358d070,2026-09-24T13:23:21Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,1,0,33
s_e3513e279f,2026-09-24T13:27:37Z,forge-assist,ide-plugin,svc-ide-gw,u_3c2e7f,default,atlas9-b1,1dacecbc4410,12,8,1332
s_b95746289c,2026-09-24T13:29:23Z,forge-assist,ide-plugin,svc-ide-gw,u_b09b3c,default,atlas9-b1,1dacecbc4410,2,1,169
s_6275efbb77,2026-09-24T13:29:58Z,forge-assist,ide-plugin,svc-ide-gw,u_2076c7,default,atlas9-b1,1dacecbc4410,2,3,230
s_968d13fd54,2026-09-24T13:34:59Z,forge-assist,web,u_93cfd4,-,default,atlas9-b1,1dacecbc4410,3,3,120
s_7394fc49aa,2026-09-24T13:35:21Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,3,5,77
s_6acbfa7c7f,2026-09-24T13:37:18Z,forge-assist,web,u_ccb56b,-,default,atlas9-b1,1dacecbc4410,6,3,716
s_7c3e31f795,2026-09-24T13:41:44Z,forge-assist,cli,u_6206da,-,default,atlas9-b1,1dacecbc4410,4,2,175
s_dd051b6a2b,2026-09-24T13:41:53Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,3,4,139
s_ba9b4ccfbc,2026-09-24T13:50:49Z,forge-assist,ide-plugin,svc-ide-gw,u_3d9a4f,default,atlas9-b1,1dacecbc4410,2,2,53
s_99696588e7,2026-09-24T13:54:07Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,4,9,553
s_a785ebf600,2026-09-24T13:54:53Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,3,4,342
s_381e6dc2cc,2026-09-24T13:58:43Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,13,20,349
s_103d45110d,2026-09-24T14:03:22Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,3,7,326
s_a70764910a,2026-09-24T14:11:59Z,forge-assist,ide-plugin,svc-ide-gw,u_ccb56b,default,atlas9-b1,1dacecbc4410,2,0,129
s_66556c3c4d,2026-09-24T14:19:05Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,5,5,687
s_df0296f5e1,2026-09-24T14:21:49Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,3,5,252
s_68093f6556,2026-09-24T14:21:50Z,forge-assist,web,u_e9aad3,-,default,atlas9-b1,1dacecbc4410,5,10,505
s_95f237c0fd,2026-09-24T14:22:13Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,2,4,205
s_68a2dc8d60,2026-09-24T14:23:01Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,canary-rc2,atlas9-b3rc2,da673bd153fb,6,3,279
s_f3a0c91c05,2026-09-24T14:27:15Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,8,12,791
s_596c7373d1,2026-09-24T14:27:17Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,2,2,135
s_32d84130ef,2026-09-24T14:31:26Z,forge-assist,ide-plugin,svc-ide-gw,u_4c0f8e,default,atlas9-b1,1dacecbc4410,8,10,650
s_c0089bce96,2026-09-24T14:32:09Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,4,2,446
s_4c0afc37c3,2026-09-24T14:35:04Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,2,0,154
s_2864fffd6a,2026-09-24T14:42:25Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,13,9,622
s_af61f3be6e,2026-09-24T14:49:01Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,1,1,86
s_bc6689809a,2026-09-24T14:50:47Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,5,5,644
s_9732d5353e,2026-09-24T14:52:05Z,forge-assist,ide-plugin,svc-ide-gw,u_c36f64,default,atlas9-b1,1dacecbc4410,2,0,191
s_c81e49ba09,2026-09-24T14:54:58Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,5,9,150
s_c54be96dcc,2026-09-24T14:57:32Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,4,7,357
s_9470cace00,2026-09-24T14:57:54Z,forge-assist,ide-plugin,svc-ide-gw,u_c1d0e1,default,atlas9-b1,1dacecbc4410,9,8,1130
s_7e1b7a50ed,2026-09-24T15:08:17Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,11,21,562
s_417880639c,2026-09-24T15:10:23Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,3,6,165
s_d80eb66b3c,2026-09-24T15:12:26Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,6,6,750
s_94f83e9892,2026-09-24T15:15:14Z,forge-assist,ide-plugin,svc-ide-gw,u_3cba70,default,atlas9-b1,1dacecbc4410,19,24,1526
s_c93eaded69,2026-09-24T15:17:19Z,forge-assist,web,u_0a6a9d,-,default,atlas9-b1,1dacecbc4410,6,12,255
s_a0ceb1ab8b,2026-09-24T15:20:27Z,forge-assist,ide-plugin,svc-ide-gw,u_ed6ffb,default,atlas9-b1,1dacecbc4410,1,1,104
s_dd59519baf,2026-09-24T15:29:45Z,forge-assist,web,u_ef0188,-,default,atlas9-b1,1dacecbc4410,5,8,454
s_aafce1cf47,2026-09-24T15:34:40Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,2,1,60
s_87eba71f39,2026-09-24T15:43:54Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,15,26,1868
s_1167d789aa,2026-09-24T15:45:31Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,2,1,203
s_ed7810b4d3,2026-09-24T15:55:02Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,2,4,103
s_f606f63123,2026-09-24T16:07:42Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,3,5,269
s_4601029206,2026-09-24T16:12:25Z,forge-assist,ide-plugin,svc-ide-gw,u_561539,default,atlas9-b1,1dacecbc4410,15,13,519
s_1a0c17cebd,2026-09-24T16:26:08Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,5,1,243
s_e28ebfd2b3,2026-09-24T16:30:41Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,3,3,382
s_bb0fa3dc37,2026-09-24T16:36:22Z,forge-assist,ide-plugin,svc-ide-gw,u_ccb56b,default,atlas9-b1,1dacecbc4410,3,4,381
s_e6abb68654,2026-09-24T16:36:59Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,9,18,945
s_d8dddb7f1e,2026-09-24T16:45:25Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,16,9,2147
s_e731e00d88,2026-09-24T16:50:53Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,6,11,787
s_4273b0fe31,2026-09-24T16:54:58Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,4,4,543
s_28978b0129,2026-09-24T16:58:31Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,9,3,727
s_97598d55e7,2026-09-24T17:01:49Z,forge-assist,ide-plugin,svc-ide-gw,u_eb66e2,default,atlas9-b1,1dacecbc4410,5,9,462
s_112904f556,2026-09-24T17:12:16Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,6,2,698
s_b73d65bbbc,2026-09-24T17:13:34Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,2,1,197
s_e1598f77a4,2026-09-24T17:14:28Z,forge-assist,ide-plugin,svc-ide-gw,u_28685c,default,atlas9-b1,1dacecbc4410,6,9,606
s_7b03057071,2026-09-24T17:15:09Z,forge-assist,web,u_692408,-,default,atlas9-b1,1dacecbc4410,2,3,177
s_7075386c49,2026-09-24T17:17:50Z,forge-assist,ide-plugin,svc-ide-gw,u_8b3aee,default,atlas9-b1,1dacecbc4410,6,8,584
s_34675b022b,2026-09-24T17:26:23Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,14,13,1121
s_b3b16c9259,2026-09-24T17:27:05Z,forge-assist,ide-plugin,svc-ide-gw,u_3236f9,default,atlas9-b1,1dacecbc4410,24,52,1915
s_abbf95f6e4,2026-09-24T17:35:47Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,6,2,491
s_7a719b2cff,2026-09-24T17:38:08Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,8,8,657
s_f56db51507,2026-09-24T17:38:36Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,4,1,519
s_b9ec5b538d,2026-09-24T17:46:46Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,2,3,57
s_b2ceb77401,2026-09-24T18:02:43Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,2,3,270
s_64025cc801,2026-09-24T18:03:43Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,3,1,151
s_6484047f29,2026-09-24T18:10:54Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,8,16,786
s_5f26d0ef0b,2026-09-24T18:22:31Z,forge-assist,ide-plugin,svc-ide-gw,u_3cba70,default,atlas9-b1,1dacecbc4410,1,2,74
s_0c914338b2,2026-09-24T18:27:04Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,5,7,218
s_aabc619092,2026-09-24T18:37:36Z,forge-assist,ide-plugin,svc-ide-gw,u_561539,default,atlas9-b1,1dacecbc4410,6,7,448
s_9a26bbd16f,2026-09-24T19:13:31Z,forge-assist,ide-plugin,svc-ide-gw,u_d4d020,default,atlas9-b1,1dacecbc4410,2,3,256
s_23f6afb682,2026-09-24T19:18:16Z,forge-assist,ide-plugin,svc-ide-gw,u_fb27ba,default,atlas9-b1,1dacecbc4410,6,5,460
s_8feb534a3b,2026-09-24T19:36:32Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,10,16,627
s_0b0aa8406e,2026-09-24T20:05:36Z,forge-assist,web,u_28bd0a,-,default,atlas9-b1,1dacecbc4410,6,9,672
s_171efdd6f4,2026-09-24T20:39:41Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,14,34,1577
s_4813272e9d,2026-09-25T04:05:46Z,forge-assist,ide-plugin,svc-ide-gw,u_ddeb91,default,atlas9-b1,1dacecbc4410,1,0,64
s_395d30ac74,2026-09-25T04:54:43Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,4,8,410
s_c11c64fe4c,2026-09-25T05:13:05Z,forge-assist,cli,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,6,3,739
s_5cf1ec66f5,2026-09-25T06:25:43Z,forge-assist,ide-plugin,svc-ide-gw,u_a86ee3,default,atlas9-b1,1dacecbc4410,2,3,69
s_56196f57dc,2026-09-25T06:26:00Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,7,12,776
s_d7bdb2d5b7,2026-09-25T06:40:30Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,5,3,663
s_498b395964,2026-09-25T07:03:31Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,5,2,604
s_63a9527b76,2026-09-25T07:14:40Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,7,5,618
s_605d0d5fee,2026-09-25T07:17:44Z,forge-assist,ide-plugin,svc-ide-gw,u_460d42,default,atlas9-b1,1dacecbc4410,8,4,635
s_0235596981,2026-09-25T07:37:40Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,6,7,240
s_510b53e480,2026-09-25T07:44:34Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,5,10,293
s_7389557fe6,2026-09-25T07:51:00Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,4,4,218
s_b56a36c1e5,2026-09-25T07:55:21Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,4,6,162
s_96c300bd05,2026-09-25T08:06:20Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,7,8,921
s_e68480143a,2026-09-25T08:18:42Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,3,7,280
s_d8f5d00311,2026-09-25T08:23:30Z,forge-assist,web,u_b18632,-,default,atlas9-b1,1dacecbc4410,4,7,213
s_6736269509,2026-09-25T08:27:19Z,forge-assist,ide-plugin,svc-ide-gw,u_aa40ef,default,atlas9-b1,1dacecbc4410,2,2,97
s_268e9f16fd,2026-09-25T08:33:07Z,forge-assist,web,u_b5ea8b,-,default,atlas9-b1,1dacecbc4410,9,20,502
s_bd19e655f5,2026-09-25T09:27:16Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,3,4,298
s_89c5f8d250,2026-09-25T09:27:57Z,forge-assist,ide-plugin,svc-ide-gw,u_3d9a4f,default,atlas9-b1,1dacecbc4410,7,5,613
s_10617764be,2026-09-25T09:28:00Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,2,2,58
s_3aee2910ed,2026-09-25T09:28:11Z,forge-assist,ide-plugin,svc-ide-gw,u_ad6a44,canary-rc2,atlas9-b3rc2,da673bd153fb,8,4,405
s_6d03f969f3,2026-09-25T09:29:04Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,4,9,403
s_da5a7869fb,2026-09-25T09:38:17Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,6,9,389
s_e96d9e69cd,2026-09-25T09:42:51Z,forge-assist,cli,u_e9aad3,-,default,atlas9-b1,1dacecbc4410,17,6,2189
s_bf7b87ea3a,2026-09-25T09:45:01Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,5,7,475
s_0ebc57b757,2026-09-25T09:47:11Z,forge-assist,web,u_a5d51e,-,default,atlas9-b1,1dacecbc4410,7,8,936
s_8c1c1deeed,2026-09-25T09:50:46Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,14,29,880
s_8adc043894,2026-09-25T09:53:24Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,6,6,200
s_5a6a1f60d4,2026-09-25T10:06:27Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,3,1,345
s_e00200402e,2026-09-25T10:08:46Z,forge-assist,ide-plugin,svc-ide-gw,u_4bc1dc,canary-rc2,atlas9-b3rc2,da673bd153fb,8,9,522
s_df7aa45c54,2026-09-25T10:17:14Z,forge-assist,ide-plugin,svc-ide-gw,u_c36f64,default,atlas9-b1,1dacecbc4410,7,4,446
s_140648cb06,2026-09-25T10:23:39Z,forge-assist,web,u_d84204,-,default,atlas9-b1,1dacecbc4410,14,25,1128
s_dc33cd729b,2026-09-25T10:38:14Z,forge-assist,ide-plugin,svc-ide-gw,u_fbb286,canary-rc2,atlas9-b3rc2,da673bd153fb,1,0,110
s_86d3e78cff,2026-09-25T10:38:41Z,forge-assist,cli,u_4e48af,-,default,atlas9-b1,1dacecbc4410,2,1,68
s_efb43672bc,2026-09-25T10:44:53Z,forge-assist,ide-plugin,svc-ide-gw,u_04994d,default,atlas9-b1,1dacecbc4410,1,1,133
s_f128a56b97,2026-09-25T10:48:01Z,forge-assist,ide-plugin,svc-ide-gw,u_c36f64,default,atlas9-b1,1dacecbc4410,5,12,213
s_9cc06f3e0f,2026-09-25T11:00:06Z,forge-assist,ide-plugin,svc-ide-gw,u_fbb286,canary-rc2,atlas9-b3rc2,da673bd153fb,15,12,1167
s_10999a23bd,2026-09-25T11:00:25Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,2,3,140
s_53b767b376,2026-09-25T11:04:11Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,5,9,625
s_24fde3fd28,2026-09-25T11:07:16Z,forge-assist,ide-plugin,svc-ide-gw,u_b09b3c,default,atlas9-b1,1dacecbc4410,1,1,89
s_9fcc23bce4,2026-09-25T11:12:41Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,1,1,52
s_ace9b1c3c1,2026-09-25T11:16:22Z,forge-assist,ide-plugin,svc-ide-gw,u_9f5f8e,default,atlas9-b1,1dacecbc4410,4,6,310
s_7205012b1a,2026-09-25T11:17:38Z,forge-assist,web,u_2058b5,-,default,atlas9-b1,1dacecbc4410,3,4,332
s_a995e1078f,2026-09-25T11:19:36Z,forge-assist,web,u_2058b5,-,default,atlas9-b1,1dacecbc4410,7,4,270
s_a646318aea,2026-09-25T11:21:22Z,forge-assist,web,u_3cba70,-,default,atlas9-b1,1dacecbc4410,3,4,310
s_68422807dd,2026-09-25T11:21:30Z,forge-assist,ide-plugin,svc-ide-gw,u_c95ebe,default,atlas9-b1,1dacecbc4410,3,2,398
s_5915ca978e,2026-09-25T11:25:58Z,forge-assist,ide-plugin,svc-ide-gw,u_d6b06d,canary-rc2,atlas9-b3rc2,da673bd153fb,10,3,772
s_5d9dd2a482,2026-09-25T11:27:50Z,forge-assist,web,u_d258d9,-,canary-rc2,atlas9-b3rc2,da673bd153fb,2,3,128
s_c2a67c8321,2026-09-25T11:46:39Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,1,1,48
s_81a80d94bc,2026-09-25T11:47:00Z,forge-assist,ide-plugin,svc-ide-gw,u_f6a4ec,default,atlas9-b1,1dacecbc4410,1,0,111
s_96bfa89e72,2026-09-25T11:51:21Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,3,7,361
s_1e418fec45,2026-09-25T11:51:43Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,15,25,462
s_c425851a7b,2026-09-25T11:55:40Z,forge-assist,ide-plugin,svc-ide-gw,u_5428b5,canary-rc2,atlas9-b3rc2,da673bd153fb,9,10,505
s_662bb04623,2026-09-25T11:57:07Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,5,10,621
s_66c2cee99f,2026-09-25T12:00:12Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,4,5,342
s_779bbc92b7,2026-09-25T12:01:06Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,9,12,964
s_d08ac1b65a,2026-09-25T12:04:08Z,forge-assist,web,u_db011d,-,default,atlas9-b1,1dacecbc4410,1,2,72
s_70b7116a4b,2026-09-25T12:07:02Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,25,33,2035
s_ee013ef41c,2026-09-25T12:15:07Z,forge-assist,ide-plugin,svc-ide-gw,u_e7f177,default,atlas9-b1,1dacecbc4410,4,1,374
s_1e3fb4161c,2026-09-25T12:15:38Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,2,1,62
s_d5387bcbba,2026-09-25T12:20:50Z,forge-assist,ide-plugin,svc-ide-gw,u_b5ea8b,default,atlas9-b1,1dacecbc4410,6,2,256
s_4a35545644,2026-09-25T12:27:10Z,forge-assist,ide-plugin,svc-ide-gw,u_4f6e57,default,atlas9-b1,1dacecbc4410,3,0,264
s_6d2f431164,2026-09-25T12:31:29Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,canary-rc2,atlas9-b3rc2,da673bd153fb,4,5,297
s_1462bba25c,2026-09-25T12:37:12Z,forge-assist,web,u_9f3fe8,-,canary-rc2,atlas9-b3rc2,da673bd153fb,1,2,135
s_ee02d1b94a,2026-09-25T12:37:24Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,8,19,1045
s_af5dbbe34a,2026-09-25T12:39:52Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,2,4,67
s_b54649acec,2026-09-25T12:42:18Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,18,7,2422
s_78149d879d,2026-09-25T12:48:37Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,7,3,747
s_8235518187,2026-09-25T12:49:09Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,14,7,1710
s_ba29658b51,2026-09-25T12:50:13Z,forge-assist,ide-plugin,svc-ide-gw,u_0a6a9d,default,atlas9-b1,1dacecbc4410,13,29,1605
s_f5b60a4ed6,2026-09-25T12:58:40Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,1,0,63
s_a1b3d63b6a,2026-09-25T13:05:43Z,forge-assist,web,u_0e7e83,-,default,atlas9-b1,1dacecbc4410,2,1,170
s_1d1650e6bf,2026-09-25T13:07:52Z,forge-assist,web,u_5428b5,-,canary-rc2,atlas9-b3rc2,da673bd153fb,22,54,2840
s_014df5a48c,2026-09-25T13:08:14Z,forge-assist,web,u_eb17d8,-,default,atlas9-b1,1dacecbc4410,9,11,424
s_5dfac78f8e,2026-09-25T13:13:03Z,forge-assist,ide-plugin,svc-ide-gw,u_32d2f4,default,atlas9-b1,1dacecbc4410,3,2,100
s_d1f7737130,2026-09-25T13:13:41Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,7,13,468
s_6c62582467,2026-09-25T13:14:38Z,forge-assist,ide-plugin,svc-ide-gw,u_9892ce,default,atlas9-b1,1dacecbc4410,5,9,522
s_4a02884016,2026-09-25T13:20:31Z,forge-assist,web,u_c08654,-,default,atlas9-b1,1dacecbc4410,3,3,252
s_1d6487bb52,2026-09-25T13:21:14Z,forge-assist,web,u_d14b00,-,default,atlas9-b1,1dacecbc4410,3,6,260
s_c773b9a969,2026-09-25T13:21:47Z,forge-assist,ide-plugin,svc-ide-gw,u_28685c,default,atlas9-b1,1dacecbc4410,2,3,78
s_b2c177d917,2026-09-25T13:25:37Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,4,4,478
s_fc719f3fd0,2026-09-25T13:26:29Z,forge-assist,ide-plugin,svc-ide-gw,u_ef0188,default,atlas9-b1,1dacecbc4410,4,3,164
s_ba333dc035,2026-09-25T13:26:48Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,9,17,1172
s_5bce4e783b,2026-09-25T13:27:37Z,forge-assist,ide-plugin,svc-ide-gw,u_f0a140,default,atlas9-b1,1dacecbc4410,5,11,297
s_ef3fca7b00,2026-09-25T13:35:35Z,forge-assist,ide-plugin,svc-ide-gw,u_d14b00,default,atlas9-b1,1dacecbc4410,7,4,956
s_bc01fb2a15,2026-09-25T13:38:41Z,forge-assist,web,u_d517cc,-,default,atlas9-b1,1dacecbc4410,4,1,461
s_d0753701f0,2026-09-25T13:39:18Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,3,3,245
s_d140241438,2026-09-25T13:48:53Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,2,0,178
s_553a4574af,2026-09-25T13:49:31Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,7,16,643
s_548e8eedec,2026-09-25T13:53:25Z,forge-assist,ide-plugin,svc-ide-gw,u_93cfd4,default,atlas9-b1,1dacecbc4410,11,20,1501
s_1a616cc62a,2026-09-25T13:56:20Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,7,14,317
s_a869f14f79,2026-09-25T13:58:42Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,2,0,273
s_9839ae7585,2026-09-25T14:01:14Z,forge-assist,ide-plugin,svc-ide-gw,u_b09b3c,default,atlas9-b1,1dacecbc4410,8,18,973
s_5a6d4aeb35,2026-09-25T14:04:11Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,3,6,190
s_9285cf98b2,2026-09-25T14:09:17Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,1,0,53
s_85d3226cc5,2026-09-25T14:12:00Z,forge-assist,web,u_04994d,-,default,atlas9-b1,1dacecbc4410,9,19,1235
s_7f26760c80,2026-09-25T14:12:17Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,3,6,344
s_624c318906,2026-09-25T14:14:01Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,canary-rc2,atlas9-b3rc2,da673bd153fb,6,1,431
s_f4682cafef,2026-09-25T14:14:11Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,4,8,484
s_30d491eee8,2026-09-25T14:14:17Z,forge-assist,web,u_3cba70,-,default,atlas9-b1,1dacecbc4410,2,0,102
s_06daa78ee5,2026-09-25T14:15:30Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,4,7,397
s_cd55703150,2026-09-25T14:19:43Z,forge-assist,cli,u_9a875b,-,default,atlas9-b1,1dacecbc4410,1,0,95
s_ffc7e8d0b5,2026-09-25T14:23:40Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,3,6,250
s_613c44f158,2026-09-25T14:34:15Z,forge-assist,web,u_257f02,-,default,atlas9-b1,1dacecbc4410,6,14,800
s_e7f2d8a58d,2026-09-25T14:35:09Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,6,14,728
s_d7f85a6c52,2026-09-25T14:37:56Z,forge-assist,web,u_d6b06d,-,canary-rc2,atlas9-b3rc2,da673bd153fb,7,13,799
s_138a2cd4c0,2026-09-25T14:50:49Z,forge-assist,web,u_9c32f9,-,default,atlas9-b1,1dacecbc4410,1,1,58
s_d9f032dee0,2026-09-25T14:54:21Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,1,2,43
s_0e718b185d,2026-09-25T14:57:47Z,forge-assist,ide-plugin,svc-ide-gw,u_3236f9,default,atlas9-b1,1dacecbc4410,2,3,134
s_a37304bef0,2026-09-25T14:58:08Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,5,12,211
s_5a20be851c,2026-09-25T15:08:04Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,3,2,398
s_5656a09463,2026-09-25T15:11:16Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,1,1,62
s_8fa6f026c6,2026-09-25T15:13:33Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,2,3,274
s_de477be93f,2026-09-25T15:15:08Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,8,5,674
s_75be1ba885,2026-09-25T15:17:45Z,forge-assist,ide-plugin,svc-ide-gw,u_2076c7,default,atlas9-b1,1dacecbc4410,12,8,912
s_cd2dfe59fd,2026-09-25T15:18:15Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,2,1,145
s_ee835abf80,2026-09-25T15:23:22Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,8,11,746
s_af178732c0,2026-09-25T15:33:47Z,forge-assist,web,u_692408,-,default,atlas9-b1,1dacecbc4410,5,2,495
s_8801a098e8,2026-09-25T15:36:18Z,forge-assist,web,u_c35d50,-,default,atlas9-b1,1dacecbc4410,2,3,139
s_93f2f24bc6,2026-09-25T15:40:21Z,forge-assist,ide-plugin,svc-ide-gw,u_1d3d81,default,atlas9-b1,1dacecbc4410,5,4,473
s_8f40dc88d1,2026-09-25T15:50:08Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,14,18,1729
s_dae69b2a38,2026-09-25T15:51:56Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,4,8,406
s_48c8ee8fdb,2026-09-25T15:52:33Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,12,18,424
s_5489a20daa,2026-09-25T15:53:20Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,2,0,106
s_6481a4bab5,2026-09-25T15:59:22Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,3,7,193
s_55721d804f,2026-09-25T16:00:48Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b1,1dacecbc4410,6,10,291
s_41400e4a42,2026-09-25T16:07:47Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,2,3,145
s_b08003bcc5,2026-09-25T16:08:17Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,4,9,356
s_138bc43293,2026-09-25T16:08:25Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,canary-rc2,atlas9-b3rc2,da673bd153fb,1,2,68
s_d9fc9a760a,2026-09-25T16:17:16Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b1,1dacecbc4410,3,1,298
s_7d750711f5,2026-09-25T16:20:21Z,forge-assist,ide-plugin,svc-ide-gw,u_eb66e2,default,atlas9-b1,1dacecbc4410,2,4,143
s_4877b2ee0d,2026-09-25T16:20:30Z,forge-assist,web,u_c35d50,-,default,atlas9-b1,1dacecbc4410,3,3,330
s_347a7f5f72,2026-09-25T16:22:26Z,forge-assist,web,u_3cba70,-,default,atlas9-b1,1dacecbc4410,6,6,187
s_fd6f2e458b,2026-09-25T16:23:51Z,forge-assist,ide-plugin,svc-ide-gw,u_eb66e2,default,atlas9-b1,1dacecbc4410,14,9,1877
s_4ec05575d3,2026-09-25T16:30:03Z,forge-assist,ide-plugin,svc-ide-gw,u_5428b5,canary-rc2,atlas9-b3rc2,da673bd153fb,14,14,629
s_eb19a050a8,2026-09-25T16:31:48Z,forge-assist,ide-plugin,svc-ide-gw,u_0a6a9d,default,atlas9-b1,1dacecbc4410,4,9,472
s_de6105b239,2026-09-25T16:36:21Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,3,6,118
s_7120a18b35,2026-09-25T16:37:05Z,forge-assist,ide-plugin,svc-ide-gw,u_ad6a44,canary-rc2,atlas9-b3rc2,da673bd153fb,7,11,706
s_489c47597d,2026-09-25T16:42:08Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,4,7,271
s_b19e0e1399,2026-09-25T16:42:43Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,5,10,606
s_42cf75e329,2026-09-25T16:52:35Z,forge-assist,ide-plugin,svc-ide-gw,u_04994d,default,atlas9-b1,1dacecbc4410,5,7,467
s_299eae3710,2026-09-25T17:07:28Z,forge-assist,ide-plugin,svc-ide-gw,u_b5ea8b,default,atlas9-b1,1dacecbc4410,6,7,316
s_a3b0262541,2026-09-25T17:11:21Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,3,6,234
s_8a87f3c0a8,2026-09-25T17:14:20Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,4,6,344
s_2870ea320e,2026-09-25T17:21:39Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,11,18,310
s_70182bbe01,2026-09-25T17:25:37Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,9,3,509
s_5e68786b90,2026-09-25T17:28:45Z,forge-assist,web,u_3236f9,-,default,atlas9-b1,1dacecbc4410,8,10,753
s_56f004acd8,2026-09-25T17:35:55Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,6,7,612
s_0649ba41f6,2026-09-25T17:39:47Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,2,4,128
s_d638247dad,2026-09-25T18:04:56Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,7,14,263
s_4b42012a31,2026-09-25T18:20:36Z,forge-assist,ide-plugin,svc-ide-gw,u_c35d50,default,atlas9-b1,1dacecbc4410,3,4,180
s_217c299ccc,2026-09-25T18:45:35Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,19,8,1519
s_3dc6a66a67,2026-09-25T19:05:27Z,forge-assist,ide-plugin,svc-ide-gw,u_be4db7,default,atlas9-b1,1dacecbc4410,2,0,250
s_e5d683d141,2026-09-25T20:50:49Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b1,1dacecbc4410,2,2,263
s_8be67108b7,2026-09-25T21:06:46Z,forge-assist,ide-plugin,svc-ide-gw,u_236ca1,default,atlas9-b1,1dacecbc4410,7,10,500
s_a12903aaee,2026-09-25T21:12:53Z,forge-assist,ide-plugin,svc-ide-gw,u_9892ce,default,atlas9-b1,1dacecbc4410,2,2,190
s_35056bc3c5,2026-09-25T21:36:03Z,forge-assist,web,u_be4db7,-,default,atlas9-b1,1dacecbc4410,3,5,98
s_4b0251399b,2026-09-26T06:49:51Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,default,atlas9-b1,1dacecbc4410,6,5,272
s_459552c885,2026-09-26T09:14:37Z,forge-assist,ide-plugin,svc-ide-gw,u_3f7cdd,default,atlas9-b1,1dacecbc4410,15,15,1308
s_b572e52295,2026-09-26T10:51:51Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,3,2,403
s_6f168cdc59,2026-09-26T11:33:15Z,forge-assist,ide-plugin,svc-ide-gw,u_561539,default,atlas9-b1,1dacecbc4410,13,26,515
s_5e19f7486f,2026-09-26T11:34:49Z,forge-assist,web,u_145123,-,canary-rc2,atlas9-b3rc2,da673bd153fb,3,5,256
s_d39404e820,2026-09-26T11:55:35Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,2,0,101
s_9efd7474ea,2026-09-26T12:16:55Z,forge-assist,ide-plugin,svc-ide-gw,u_d258d9,canary-rc2,atlas9-b3rc2,da673bd153fb,2,3,145
s_1d1bae1229,2026-09-26T13:11:15Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,3,7,105
s_8977dbcff5,2026-09-26T13:30:41Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,3,1,94
s_372d9cbf48,2026-09-26T15:13:09Z,forge-assist,ide-plugin,svc-ide-gw,u_afaa72,default,atlas9-b1,1dacecbc4410,3,5,330
s_6b67480aff,2026-09-26T16:28:54Z,forge-assist,ide-plugin,svc-ide-gw,u_145123,canary-rc2,atlas9-b3rc2,da673bd153fb,9,14,839
s_09dc7dc7cf,2026-09-26T16:51:19Z,forge-assist,ide-plugin,svc-ide-gw,u_063860,default,atlas9-b1,1dacecbc4410,2,2,111
s_17ce3cd97d,2026-09-26T19:21:42Z,forge-assist,ide-plugin,svc-ide-gw,u_93cfd4,default,atlas9-b1,1dacecbc4410,3,7,82
s_5441234fd7,2026-09-27T08:54:13Z,forge-assist,web,u_28685c,-,default,atlas9-b1,1dacecbc4410,1,1,50
s_2b542eae02,2026-09-27T10:03:37Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,4,2,389
s_10df0f8374,2026-09-27T11:56:54Z,forge-assist,ide-plugin,svc-ide-gw,u_111956,default,atlas9-b1,1dacecbc4410,1,0,131
s_14f83d5aff,2026-09-27T13:55:19Z,forge-assist,ide-plugin,svc-ide-gw,u_71b2cf,default,atlas9-b1,1dacecbc4410,4,2,378
s_3165e2bcfc,2026-09-27T13:59:39Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,canary-rc2,atlas9-b3rc2,da673bd153fb,12,19,1667
s_ecd98817c7,2026-09-27T14:36:04Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,4,9,295
s_ddf07307de,2026-09-27T14:43:23Z,forge-assist,ide-plugin,svc-ide-gw,u_04994d,default,atlas9-b1,1dacecbc4410,4,8,355
s_f1a5335dde,2026-09-27T14:48:21Z,forge-assist,web,u_e7f177,-,default,atlas9-b1,1dacecbc4410,6,9,189
s_5ecb9b19b4,2026-09-27T14:57:03Z,forge-assist,ide-plugin,svc-ide-gw,u_460d42,default,atlas9-b1,1dacecbc4410,10,10,639
s_b5e0c94079,2026-09-27T15:28:29Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,7,16,513
s_b170bc4129,2026-09-27T15:44:44Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,3,5,363
s_8bbb76b3f9,2026-09-27T20:05:38Z,forge-assist,ide-plugin,svc-ide-gw,u_d6b06d,canary-rc2,atlas9-b3rc2,da673bd153fb,2,0,54

==== telemetry/sessions_sample.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_18a379537b,2026-08-31T07:02:26Z,triage-bot,web,u_93cfd4,-,default,atlas9-b1,1dacecbc4410,2,3,231
s_4b0b2f79a2,2026-08-31T09:46:12Z,nb-agent-research,web,u_3c2e7f,-,default,atlas9-b1,1dacecbc4410,5,9,621
s_cddf41c404,2026-08-31T10:14:21Z,forge-assist,web,u_d517cc,-,default,atlas9-b1,1dacecbc4410,8,18,210
s_f48a15dc02,2026-08-31T11:00:06Z,forge-assist,web,u_07338b,-,default,atlas9-b1,1dacecbc4410,2,1,56
s_6a6619ce4e,2026-08-31T11:22:59Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,2,3,153
s_c8a39aa786,2026-08-31T11:57:03Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,7,2,190
s_29cb64cb1e,2026-08-31T13:00:46Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b1,1dacecbc4410,10,4,546
s_c45d41ce56,2026-08-31T14:18:09Z,triage-bot,web,u_3f7cdd,-,default,atlas9-b1,1dacecbc4410,6,7,340
s_cbf24eccb3,2026-08-31T15:18:32Z,forge-assist,ide-plugin,svc-ide-gw,u_9f3fe8,default,atlas9-b1,1dacecbc4410,2,3,103
s_bdc9c39b1c,2026-08-31T16:39:04Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,9,8,691
s_bef3277782,2026-08-31T17:34:59Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b1,1dacecbc4410,16,13,420
s_c13c6ea423,2026-09-01T07:59:03Z,docs-writer,ide-plugin,svc-ide-gw,u_4dc256,default,scribe5-b2,e0c67659c400,2,4,192
s_ab7b748c03,2026-09-01T08:56:31Z,triage-bot,cli,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,4,3,221
s_2ea228433e,2026-09-01T09:20:39Z,forge-assist,ide-plugin,svc-ide-gw,u_257f02,default,atlas9-b1,1dacecbc4410,3,1,353
s_706652d3ae,2026-09-01T09:50:08Z,sandbox-x,web,u_d6b06d,-,default,atlas9-b1,1dacecbc4410,2,4,217
s_ec1dbc844e,2026-09-01T12:15:56Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,8,7,679
s_bd9bee71ed,2026-09-01T12:34:09Z,forge-assist,ide-plugin,svc-ide-gw,u_c08654,default,atlas9-b1,1dacecbc4410,1,0,107
s_39936d9508,2026-09-01T12:42:37Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,13,9,1115
s_29ded0ff2b,2026-09-01T13:09:56Z,forge-assist,cli,u_9a875b,-,default,atlas9-b1,1dacecbc4410,7,13,702
s_efb29e2a6b,2026-09-01T13:37:17Z,triage-bot,web,u_93cfd4,-,default,atlas9-b1,1dacecbc4410,11,6,540
s_19b6f07840,2026-09-01T14:36:58Z,docs-writer,web,u_d63e18,-,default,scribe5-b2,e0c67659c400,2,3,75
s_dd1d3c6673,2026-09-01T15:54:12Z,procure-analyst,web,u_236ca1,-,default,procure9-r4,5cc30e9d6f43,4,1,480
s_da4ab1c2c9,2026-09-01T17:24:53Z,support-agent,web,u_f412e2,-,default,atlas9-b1,1dacecbc4410,5,10,309
s_4fe04e6339,2026-09-02T07:21:18Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b1,1dacecbc4410,3,6,86
s_7c159c33fa,2026-09-02T09:36:12Z,docs-writer,web,u_2076c7,-,default,scribe5-b2,e0c67659c400,7,14,884
s_144c620fd9,2026-09-02T11:17:47Z,procure-analyst,web,u_23b02e,-,default,procure9-r4,5cc30e9d6f43,2,4,222
s_f8515dd85d,2026-09-02T12:03:09Z,docs-writer,ide-plugin,svc-ide-gw,u_ed6ffb,default,scribe5-b2,e0c67659c400,5,9,173
s_0a10482ff7,2026-09-02T13:36:50Z,sandbox-x,web,u_9f5f8e,-,default,atlas9-b1,1dacecbc4410,11,26,510
s_2fc938bf1e,2026-09-02T14:21:14Z,nb-agent-research,web,u_14191e,-,default,atlas9-b2,1f64d1290d9b,2,1,236
s_ee7c30d6f7,2026-09-02T14:55:11Z,forge-assist,ide-plugin,svc-ide-gw,u_ccb56b,default,atlas9-b1,1dacecbc4410,3,1,132
s_287f0855a3,2026-09-02T15:19:04Z,forge-assist,ide-plugin,svc-ide-gw,u_b18632,default,atlas9-b1,1dacecbc4410,2,2,120
s_e7e524289e,2026-09-02T17:00:45Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,5,9,585
s_44baf960e1,2026-09-02T17:32:51Z,triage-bot,web,u_c2f5f3,-,canary-b2,atlas9-b2,1f64d1290d9b,4,1,479
s_fe3cd16cc3,2026-09-03T08:54:10Z,forge-assist,ide-plugin,svc-ide-gw,u_460d42,default,atlas9-b1,1dacecbc4410,8,15,888
s_ac6d6c8c65,2026-09-03T09:30:56Z,procure-analyst,web,u_230449,-,default,procure9-r4,5cc30e9d6f43,16,18,1644
s_9ae0855f8b,2026-09-03T09:58:08Z,nb-agent-research,web,u_cdb360,-,default,atlas9-b2,1f64d1290d9b,4,7,220
s_5c27102d0c,2026-09-03T10:32:22Z,nb-agent-research,web,u_cdb360,-,default,atlas9-b2,1f64d1290d9b,2,4,134
s_1d674ccba2,2026-09-03T10:39:12Z,forge-assist,ide-plugin,svc-ide-gw,u_573282,default,atlas9-b1,1dacecbc4410,3,5,126
s_30b4b51972,2026-09-03T12:23:00Z,forge-assist,ide-plugin,svc-ide-gw,u_ce4e05,default,atlas9-b1,1dacecbc4410,3,2,295
s_2550b6996c,2026-09-03T13:11:11Z,nb-agent-research,cli,u_6206da,-,default,atlas9-b2,1f64d1290d9b,2,0,246
s_3df6191557,2026-09-03T14:10:43Z,docs-writer,ide-plugin,svc-ide-gw,u_0cc579,default,scribe5-b2,e0c67659c400,5,2,203
s_edfdd7b0ad,2026-09-03T14:59:26Z,triage-bot,ide-plugin,svc-ide-gw,u_e7f177,default,atlas9-b1,1dacecbc4410,5,7,588
s_0cfa96a8e2,2026-09-03T16:05:38Z,nb-agent-research,web,u_71b2cf,-,default,atlas9-b2,1f64d1290d9b,4,1,455
s_13f161519f,2026-09-03T16:31:44Z,nb-agent-research,web,u_a20d99,-,default,atlas9-b2,1f64d1290d9b,9,20,1188
s_eefe880dd5,2026-09-03T16:35:54Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b1,1dacecbc4410,3,5,233
s_13f2ebee89,2026-09-03T18:41:05Z,docs-writer,ide-plugin,svc-ide-gw,u_262259,default,scribe5-b2,e0c67659c400,2,1,261
s_e097ccf305,2026-09-03T19:02:45Z,nb-agent-research,cli,u_573282,-,default,atlas9-b2,1f64d1290d9b,13,12,806
s_22ab0933cb,2026-09-03T22:13:34Z,docs-writer,ide-plugin,svc-ide-gw,u_768774,default,scribe5-b2,e0c67659c400,10,8,911
s_5d0a32bc37,2026-09-04T07:06:48Z,triage-bot,web,u_c4bdf5,-,default,atlas9-b1,1dacecbc4410,5,3,288
s_df6a5c11a3,2026-09-04T10:39:22Z,forge-assist,web,u_193c9d,-,default,atlas9-b1,1dacecbc4410,31,11,1887
s_81bfee8ec1,2026-09-04T10:51:51Z,docs-writer,web,u_145123,-,default,scribe5-b2,e0c67659c400,7,9,232
s_e4f27285ee,2026-09-04T13:46:28Z,forge-assist,ide-plugin,svc-ide-gw,u_4d4879,default,atlas9-b1,1dacecbc4410,24,42,2393
s_44fe6b27e0,2026-09-04T13:46:54Z,support-agent,web,u_257f02,-,default,atlas9-b1,1dacecbc4410,2,0,88
s_56ac6bbd2d,2026-09-04T14:25:58Z,triage-bot,web,u_c4bdf5,-,default,atlas9-b1,1dacecbc4410,8,15,283
s_206dc25170,2026-09-04T14:56:13Z,support-agent,web,u_93cfd4,-,canary-b2,atlas9-b2,1f64d1290d9b,3,6,258
s_49fd921272,2026-09-04T17:26:56Z,sandbox-x,web,u_eb66e2,-,default,atlas9-b1,1dacecbc4410,32,52,3030
s_a0b2317a65,2026-09-04T17:35:49Z,forge-assist,ide-plugin,svc-ide-gw,u_b5ea8b,default,atlas9-b1,1dacecbc4410,3,1,349
s_5184a2d047,2026-09-04T19:32:26Z,docs-writer,ide-plugin,svc-ide-gw,u_4dc256,default,scribe5-b2,e0c67659c400,5,8,292
s_04c899d9bb,2026-09-07T09:11:57Z,support-agent,web,u_23b02e,-,default,atlas9-b1,1dacecbc4410,2,1,185
s_d9ecdcbafd,2026-09-07T10:39:17Z,nb-agent-research,web,u_d258d9,-,default,atlas9-b2,1f64d1290d9b,10,24,1284
s_afea4f5c0a,2026-09-07T12:05:44Z,forge-assist,ide-plugin,svc-ide-gw,u_89ede7,default,atlas9-b1,1dacecbc4410,3,4,411
s_b0d34a8a89,2026-09-07T13:04:04Z,docs-writer,web,u_460d42,-,default,scribe5-b2,e0c67659c400,3,1,208
s_374023b468,2026-09-07T13:33:00Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,canary-b2,atlas9-b2,1f64d1290d9b,6,7,205
s_4fbf85f8f1,2026-09-07T14:53:09Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,4,7,105
s_0554869593,2026-09-07T14:57:20Z,procure-analyst,web,u_827cb8,-,default,procure9-r4,5cc30e9d6f43,4,8,121
s_3116feb4ac,2026-09-07T15:06:10Z,nb-agent-research,web,u_a20d99,-,default,atlas9-b2,1f64d1290d9b,7,7,413
s_01df0dccd2,2026-09-07T16:18:20Z,docs-writer,cli,u_145123,-,default,scribe5-b2,e0c67659c400,9,18,618
s_d67e2cd34d,2026-09-07T16:29:36Z,triage-bot,web,u_145123,-,default,atlas9-b1,1dacecbc4410,1,2,118
s_401a157070,2026-09-07T18:20:09Z,procure-analyst,web,u_030769,-,default,procure9-r4,5cc30e9d6f43,1,1,82
s_b0db4044ea,2026-09-07T19:34:09Z,sandbox-x,web,u_d6b06d,-,default,atlas9-b1,1dacecbc4410,8,9,472
s_665c543d5a,2026-09-08T09:49:17Z,support-agent,web,u_f412e2,-,canary-b2,atlas9-b2,1f64d1290d9b,8,8,763
s_e0589bb341,2026-09-08T10:58:00Z,support-agent,cli,u_546c9b,-,default,atlas9-b1,1dacecbc4410,1,0,114
s_2676688579,2026-09-08T11:45:06Z,sandbox-x,web,u_523fb2,-,default,atlas9-b1,1dacecbc4410,12,28,1369
s_9584529e58,2026-09-08T11:48:47Z,docs-writer,web,u_a86ee3,-,default,scribe5-b2,e0c67659c400,6,8,164
s_bdd2033f3a,2026-09-08T11:49:56Z,nb-agent-research,web,u_548212,-,default,atlas9-b2,1f64d1290d9b,3,1,280
s_c1f1a6c02e,2026-09-08T13:41:14Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,12,16,1085
s_86c88579c6,2026-09-08T13:54:10Z,docs-writer,web,u_d63e18,-,default,scribe5-b2,e0c67659c400,4,9,240
s_adfbf1e5fc,2026-09-08T17:06:48Z,procure-analyst,web,u_8400ec,-,default,procure9-r4,5cc30e9d6f43,2,4,170
s_20606f0cff,2026-09-08T21:37:49Z,forge-assist,ide-plugin,svc-ide-gw,u_ccb56b,default,atlas9-b1,1dacecbc4410,6,7,454
s_7151719457,2026-09-09T00:34:29Z,procure-analyst,web,u_6fcda8,-,default,procure9-r4,5cc30e9d6f43,2,2,157
s_e0a7bb75e2,2026-09-09T10:27:00Z,forge-assist,ide-plugin,svc-ide-gw,u_692408,canary-b2,atlas9-b2,1f64d1290d9b,7,11,680
s_f3339d6524,2026-09-09T11:52:32Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b1,1dacecbc4410,8,7,923
s_b1fa37dc4e,2026-09-09T12:44:23Z,triage-bot,web,u_7a906b,-,default,atlas9-b1,1dacecbc4410,8,15,737
s_0cc710bbd3,2026-09-09T15:04:42Z,forge-assist,web,u_963152,-,default,atlas9-b1,1dacecbc4410,5,8,155
s_a806575242,2026-09-09T16:33:26Z,forge-assist,ide-plugin,svc-ide-gw,u_4e48af,default,atlas9-b1,1dacecbc4410,4,6,101
s_72a5627be3,2026-09-09T16:38:05Z,support-agent,web,u_28bd0a,-,default,atlas9-b1,1dacecbc4410,2,2,98
s_3c6ea27afa,2026-09-09T17:10:34Z,forge-assist,ide-plugin,svc-ide-gw,u_9a875b,default,atlas9-b1,1dacecbc4410,6,8,809
s_5742d2ac80,2026-09-09T17:25:55Z,docs-writer,web,u_d63e18,-,default,scribe5-b2,e0c67659c400,2,2,174
s_447d0728d7,2026-09-09T18:21:12Z,docs-writer,web,u_adf62e,-,canary-b3,scribe5-b3,56d844b14419,10,21,1339
s_4f0012636c,2026-09-10T08:46:04Z,forge-assist,web,u_ccb56b,-,default,atlas9-b1,1dacecbc4410,5,8,665
s_93c9789419,2026-09-10T11:27:11Z,docs-writer,web,u_4dc256,-,canary-b3,scribe5-b3,56d844b14419,12,18,1260
s_1b9e00f0a6,2026-09-10T12:54:43Z,forge-assist,web,u_ef0188,-,default,atlas9-b1,1dacecbc4410,9,21,739
s_883b5245af,2026-09-10T14:04:12Z,forge-assist,ide-plugin,svc-ide-gw,u_5428b5,default,atlas9-b1,1dacecbc4410,17,41,1316
s_d3001752ca,2026-09-10T15:04:44Z,support-agent,web,u_99e0d2,-,default,atlas9-b1,1dacecbc4410,5,8,678
s_5a1e546c4d,2026-09-11T09:34:36Z,triage-bot,web,u_c4bdf5,-,default,atlas9-b1,1dacecbc4410,1,1,110
s_15165aadae,2026-09-11T10:47:57Z,triage-bot,web,u_113db6,-,default,atlas9-b1,1dacecbc4410,12,28,729
s_fa94c59143,2026-09-11T11:10:37Z,support-agent,web,u_ccb56b,-,default,atlas9-b1,1dacecbc4410,16,39,1651
s_b1b59f3f1f,2026-09-11T11:20:29Z,forge-assist,ide-plugin,svc-ide-gw,u_0e7e83,default,atlas9-b1,1dacecbc4410,3,1,278
s_bba82ea177,2026-09-11T11:38:21Z,docs-writer,web,u_7a906b,-,canary-b3,scribe5-b3,56d844b14419,2,3,123
s_fe37e94ec3,2026-09-11T13:04:55Z,forge-assist,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,1,2,120
s_59536a1f39,2026-09-11T13:49:48Z,docs-writer,ide-plugin,svc-ide-gw,u_adf62e,canary-b3,scribe5-b3,56d844b14419,4,3,244
s_5611284e39,2026-09-11T14:11:06Z,nb-agent-research,web,u_3236f9,-,default,atlas9-b2,1f64d1290d9b,7,8,588
s_d2e78435eb,2026-09-11T14:22:48Z,support-agent,cli,u_c3426e,-,default,atlas9-b1,1dacecbc4410,14,34,1259
s_654fdae7eb,2026-09-11T14:25:18Z,docs-writer,web,u_a86ee3,-,default,scribe5-b2,e0c67659c400,9,5,971
s_af6ba3eab3,2026-09-11T14:39:13Z,forge-assist,ide-plugin,svc-ide-gw,u_b2f778,default,atlas9-b1,1dacecbc4410,1,0,106
s_3d36117b43,2026-09-11T15:01:06Z,support-agent,web,u_bca63a,-,default,atlas9-b1,1dacecbc4410,19,47,2354
s_efedac3506,2026-09-12T12:07:54Z,forge-assist,ide-plugin,svc-ide-gw,u_14fd29,default,atlas9-b1,1dacecbc4410,18,39,1339
s_8e269101c5,2026-09-14T14:38:26Z,support-agent,web,u_b6c45e,-,default,atlas9-b1,1dacecbc4410,13,16,945
s_99810d97a7,2026-09-14T16:11:17Z,triage-bot,web,u_113db6,-,default,atlas9-b1,1dacecbc4410,8,8,831
s_887f36f84d,2026-09-14T16:28:31Z,forge-assist,ide-plugin,svc-ide-gw,u_193301,default,atlas9-b1,1dacecbc4410,3,7,363
s_f3332d4f42,2026-09-14T16:58:19Z,support-agent,web,u_fa77d9,-,default,atlas9-b1,1dacecbc4410,1,1,81
s_08b46375a8,2026-09-14T19:06:29Z,triage-bot,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,8,17,900
s_f3d2085174,2026-09-14T19:49:43Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,3,6,281
s_a4f9a567b0,2026-09-14T19:52:21Z,forge-assist,ide-plugin,svc-ide-gw,u_193c9d,default,atlas9-b1,1dacecbc4410,9,21,1092
s_5aede6ed17,2026-09-15T08:03:08Z,nb-agent-research,web,u_573282,-,default,atlas9-b2,1f64d1290d9b,7,5,720
s_afe720fd92,2026-09-15T11:43:37Z,onboarding-helper,web,u_59c76b,-,default,scribe5-b2,e0c67659c400,1,1,65
s_9a9717d1d6,2026-09-15T12:23:43Z,forge-assist,web,u_d258d9,-,default,atlas9-b1,1dacecbc4410,1,0,96
s_8be6ec088f,2026-09-15T12:34:56Z,triage-bot,cli,u_5b0d02,-,canary-b2,atlas9-b2,1f64d1290d9b,5,11,130
s_75f82900ad,2026-09-15T12:57:53Z,support-agent,web,u_293d3c,-,default,atlas9-b1,1dacecbc4410,7,16,781
s_747f2881a0,2026-09-15T13:19:13Z,procure-analyst,web,u_908ac2,-,default,procure9-r4,5cc30e9d6f43,4,4,169
s_9ecfa9e9fc,2026-09-15T16:46:03Z,nb-agent-research,web,u_14191e,-,default,atlas9-b2,1f64d1290d9b,2,0,115
s_c559d88746,2026-09-15T18:37:33Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,default,atlas9-b1,1dacecbc4410,6,12,275
s_858ee2a940,2026-09-16T09:16:28Z,forge-assist,ide-plugin,svc-ide-gw,u_908ac2,default,atlas9-b1,1dacecbc4410,4,1,545
s_b05318ac6e,2026-09-16T09:42:08Z,procure-analyst,cli,u_e2fd0c,-,canary-r5,procure9-r5,5ee0d395df68,4,7,284
s_1406cc98ed,2026-09-16T09:59:18Z,triage-bot,web,u_e7f177,-,default,atlas9-b1,1dacecbc4410,5,3,651
s_83e9f07b53,2026-09-16T10:35:11Z,docs-writer,ide-plugin,svc-ide-gw,u_07ff51,default,scribe5-b2,e0c67659c400,2,1,212
s_5ef78aa686,2026-09-16T10:53:21Z,nb-agent-research,web,u_93cfd4,-,default,atlas9-b2,1f64d1290d9b,2,3,93
s_5520739c3b,2026-09-16T11:54:56Z,sandbox-x,cli,u_d6b06d,-,default,atlas9-b1,1dacecbc4410,7,5,193
s_2d1a987455,2026-09-16T12:19:18Z,docs-writer,web,u_07ff51,-,default,scribe5-b2,e0c67659c400,10,16,1200
s_c95c8ed870,2026-09-16T12:55:58Z,triage-bot,web,u_113db6,-,default,atlas9-b1,1dacecbc4410,9,15,623
s_e0207eec4d,2026-09-16T14:12:19Z,nb-agent-research,web,u_71b2cf,-,default,atlas9-b2,1f64d1290d9b,11,24,689
s_ef14a38845,2026-09-16T16:18:57Z,triage-bot,web,u_c4bdf5,-,default,atlas9-b1,1dacecbc4410,6,2,819
s_c586b976b6,2026-09-16T18:40:16Z,forge-assist,web,u_fbb286,-,default,atlas9-b1,1dacecbc4410,2,4,176
s_24da2eb0f0,2026-09-16T19:46:24Z,nb-agent-research,web,u_a20d99,-,default,atlas9-b2,1f64d1290d9b,9,5,245
s_775438dfdd,2026-09-16T22:19:16Z,nb-agent-research,web,u_8f6751,-,default,atlas9-b2,1f64d1290d9b,2,1,81
s_82df6fabcf,2026-09-17T09:14:35Z,support-agent,ide-plugin,svc-ide-gw,u_bca63a,default,atlas9-b1,1dacecbc4410,10,17,649
s_6825ef11ae,2026-09-17T10:05:36Z,forge-assist,ide-plugin,svc-ide-gw,u_2058b5,default,atlas9-b1,1dacecbc4410,3,4,262
s_7797f2b88e,2026-09-17T11:31:38Z,onboarding-helper,ide-plugin,svc-ide-gw,u_04994d,default,scribe5-b2,e0c67659c400,3,5,363
s_2402253691,2026-09-17T13:01:29Z,forge-assist,ide-plugin,svc-ide-gw,u_d14b00,default,atlas9-b1,1dacecbc4410,8,12,539
s_5d4d0b34e1,2026-09-17T13:12:47Z,sandbox-x,cli,u_28685c,-,default,atlas9-b1,1dacecbc4410,4,5,437
s_8c3fe4a14a,2026-09-17T15:00:35Z,procure-analyst,web,u_45d542,-,canary-r5,procure9-r5,5ee0d395df68,11,13,919
s_83e6c8ce35,2026-09-17T16:35:29Z,docs-writer,ide-plugin,svc-ide-gw,u_28bd0a,canary-b3,scribe5-b3,56d844b14419,1,1,77
s_08cf0af5f1,2026-09-17T17:05:37Z,onboarding-helper,web,u_843691,-,default,scribe5-b2,e0c67659c400,1,1,26
s_0c3af2fcf4,2026-09-18T09:24:15Z,onboarding-helper,web,u_5d2a20,-,default,scribe5-b2,e0c67659c400,13,6,616
s_6b86fc267e,2026-09-18T09:34:08Z,forge-assist,web,u_9a875b,-,default,atlas9-b1,1dacecbc4410,6,8,556
s_47707ffd23,2026-09-18T11:56:30Z,forge-assist,ide-plugin,svc-ide-gw,u_c1d0e1,default,atlas9-b1,1dacecbc4410,10,20,449
s_8dfecc84bb,2026-09-18T12:08:13Z,forge-assist,web,u_460d42,-,default,atlas9-b1,1dacecbc4410,2,1,69
s_c8f2e2ea0f,2026-09-18T13:05:17Z,procure-analyst,web,u_8400ec,-,canary-r5,procure9-r5,5ee0d395df68,8,18,638
s_eac653c820,2026-09-18T15:39:52Z,forge-assist,web,u_be4db7,-,default,atlas9-b1,1dacecbc4410,2,3,184
s_712c7861a4,2026-09-18T18:27:56Z,triage-bot,web,u_d84204,-,default,atlas9-b1,1dacecbc4410,5,9,233
s_fe9630c4a7,2026-09-18T20:15:16Z,support-agent,web,u_23b02e,-,default,atlas9-b1,1dacecbc4410,2,2,234
s_5b273b56a6,2026-09-19T13:48:49Z,sandbox-x,web,u_561539,-,default,atlas9-b1,1dacecbc4410,4,3,148
s_04c5795624,2026-09-21T10:22:58Z,support-agent,web,u_2076c7,-,default,atlas9-b1,1dacecbc4410,6,11,290
s_42438e429d,2026-09-21T13:31:29Z,nb-agent-research,cli,u_3c2e7f,-,default,atlas9-b3rc2,da673bd153fb,3,3,393
s_063d52eefd,2026-09-21T17:01:23Z,support-agent,web,u_5f24ff,-,default,atlas9-b1,1dacecbc4410,7,7,384
s_ae211d50cd,2026-09-21T20:49:26Z,sandbox-x,web,u_d6b06d,-,default,atlas9-b1,1dacecbc4410,10,16,617
s_415b3ed0bc,2026-09-22T13:40:40Z,docs-writer,web,u_aff926,-,canary-b3,scribe5-b3,56d844b14419,7,17,443
s_8f97bf8d85,2026-09-22T13:57:35Z,support-agent,cli,u_6206da,-,default,atlas9-b1,1dacecbc4410,2,1,224
s_832fdde3a2,2026-09-22T14:57:47Z,sandbox-x,web,u_28685c,-,default,atlas9-b1,1dacecbc4410,1,0,84
s_24975fb2ce,2026-09-22T15:03:17Z,nb-agent-research,web,u_a20d99,-,default,atlas9-b3rc2,da673bd153fb,2,4,254
s_91658bc601,2026-09-22T22:00:10Z,sandbox-x,web,u_9f5f8e,-,default,atlas9-b1,1dacecbc4410,10,9,779
s_628dc1a117,2026-09-23T09:10:15Z,nb-agent-research,web,u_8f6751,-,default,atlas9-b3rc2,da673bd153fb,14,33,1134
s_d6535cf749,2026-09-23T10:16:21Z,docs-writer,web,u_2076c7,-,default,scribe5-b2,e0c67659c400,5,6,584
s_da4a9a8979,2026-09-23T10:22:33Z,docs-writer,web,u_561539,-,default,scribe5-b2,e0c67659c400,12,15,427
s_07af7aa622,2026-09-23T11:36:39Z,procure-analyst,web,u_3236f9,-,canary-r5,procure9-r5,5ee0d395df68,7,9,904
s_8f5e9bfe42,2026-09-23T12:34:47Z,sandbox-x,web,u_eb66e2,-,default,atlas9-b1,1dacecbc4410,6,14,167
s_70535153e2,2026-09-23T13:02:08Z,triage-bot,web,u_c4bdf5,-,default,atlas9-b1,1dacecbc4410,7,16,782
s_c91e7e85b8,2026-09-23T13:51:46Z,docs-writer,web,u_2b041f,-,default,scribe5-b2,e0c67659c400,3,4,406
s_8f78c6fc00,2026-09-23T14:21:03Z,triage-bot,web,u_e2a45e,-,default,atlas9-b1,1dacecbc4410,5,11,279
s_43075d5f36,2026-09-23T15:54:06Z,triage-bot,web,u_d84204,-,default,atlas9-b1,1dacecbc4410,2,0,62
s_bb3a072897,2026-09-23T17:53:46Z,triage-bot,web,u_7a906b,-,default,atlas9-b1,1dacecbc4410,1,0,115
s_71f08175d1,2026-09-24T08:23:26Z,support-agent,web,u_ed5b3e,-,default,atlas9-b1,1dacecbc4410,3,2,216
s_f2d0d67c39,2026-09-24T09:46:20Z,docs-writer,web,u_561539,-,default,scribe5-b2,e0c67659c400,18,41,1881
s_1afd169f7f,2026-09-24T11:27:28Z,support-agent,web,u_99e0d2,-,default,atlas9-b1,1dacecbc4410,6,12,161
s_d1c8f8cd91,2026-09-24T14:35:25Z,triage-bot,web,u_3f7cdd,-,default,atlas9-b1,1dacecbc4410,1,2,95
s_fcc167b399,2026-09-24T15:02:24Z,triage-bot,ide-plugin,svc-ide-gw,u_3f7cdd,default,atlas9-b1,1dacecbc4410,5,1,422
s_eae7944ee7,2026-09-24T15:38:29Z,triage-bot,web,u_3f7cdd,-,default,atlas9-b1,1dacecbc4410,5,10,485
s_64253087de,2026-09-24T16:12:10Z,onboarding-helper,ide-plugin,svc-ide-gw,u_b5d9c4,default,scribe5-b2,e0c67659c400,9,4,663
s_4e60d125eb,2026-09-25T07:02:07Z,docs-writer,web,u_262259,-,default,scribe5-b2,e0c67659c400,1,2,94
s_aeb524f074,2026-09-25T12:13:47Z,procure-analyst,web,u_93cfd4,-,default,procure9-r4,5cc30e9d6f43,16,31,2065
s_d0c78e7d5e,2026-09-25T14:39:16Z,docs-writer,web,u_460d42,-,default,scribe5-b2,e0c67659c400,6,4,681
s_64033e1950,2026-09-25T15:15:34Z,sandbox-x,web,u_a51409,-,default,atlas9-b1,1dacecbc4410,16,16,1465
s_d582aa6b97,2026-09-27T16:06:56Z,triage-bot,web,u_145123,-,default,atlas9-b1,1dacecbc4410,5,5,648
s_d6af08cabd,2026-09-28T07:58:57Z,forge-assist,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,1,0,67
s_78ac86f54a,2026-09-28T09:06:56Z,sandbox-x,web,u_d6b06d,-,default,atlas9-b1,1dacecbc4410,7,3,665
s_bb9258ff24,2026-09-28T09:59:23Z,docs-writer,web,u_d63e18,-,default,scribe5-b2,e0c67659c400,6,1,381
s_fa4b1cf030,2026-09-28T10:10:05Z,docs-writer,cli,u_145123,-,canary-b3,scribe5-b3,56d844b14419,4,6,360
s_2bcdec9355,2026-09-28T11:37:04Z,onboarding-helper,ide-plugin,svc-ide-gw,u_04994d,default,scribe5-b2,e0c67659c400,2,3,258
s_8e820af46b,2026-09-28T11:58:32Z,triage-bot,web,u_d84204,-,default,atlas9-b1,1dacecbc4410,6,11,428
s_b6e42da9c2,2026-09-28T12:01:44Z,triage-bot,web,u_80472a,-,default,atlas9-b1,1dacecbc4410,1,1,125
s_3c3d067259,2026-09-28T12:15:18Z,support-agent,web,u_23b02e,-,default,atlas9-b1,1dacecbc4410,4,4,513
s_2baaf28fed,2026-09-28T13:35:46Z,sandbox-x,web,u_0fcea0,-,default,atlas9-b1,1dacecbc4410,3,1,196
s_dee3d5fc27,2026-09-28T16:36:46Z,forge-assist,ide-plugin,svc-ide-gw,u_3f7cdd,default,atlas9-b1,1dacecbc4410,2,3,73
s_9ad38a53c8,2026-09-28T17:12:59Z,onboarding-helper,ide-plugin,svc-ide-gw,u_b2f778,default,scribe5-b2,e0c67659c400,2,1,210
s_8daab917ba,2026-09-28T18:36:30Z,triage-bot,web,u_a86ee3,-,default,atlas9-b1,1dacecbc4410,20,26,669
s_580ba2ef23,2026-09-29T06:35:10Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b1,1dacecbc4410,3,6,262
s_a045f733aa,2026-09-29T09:04:51Z,docs-writer,ide-plugin,svc-ide-gw,u_9892ce,default,scribe5-b2,e0c67659c400,3,3,106
s_5bafe8bbc8,2026-09-29T09:14:59Z,forge-assist,ide-plugin,svc-ide-gw,u_111956,default,atlas9-b1,1dacecbc4410,9,10,389
s_0b4178552d,2026-09-29T14:11:46Z,forge-assist,ide-plugin,svc-ide-gw,u_2076c7,default,atlas9-b1,1dacecbc4410,5,9,451
s_c131bcbf9a,2026-09-29T17:43:07Z,nb-agent-research,web,u_cdb360,-,default,atlas9-b3rc2,da673bd153fb,3,4,209
s_2bdb10a5bf,2026-09-29T19:11:00Z,forge-assist,ide-plugin,svc-ide-gw,u_257f02,default,atlas9-b1,1dacecbc4410,5,3,572
s_a696b71eea,2026-09-29T19:20:45Z,triage-bot,web,u_11d3a3,-,default,atlas9-b1,1dacecbc4410,20,36,1989
s_6a9e323400,2026-09-30T10:30:28Z,nb-agent-research,web,u_a20d99,-,default,atlas9-b3rc2,da673bd153fb,2,3,262
s_b0d53ba7ce,2026-09-30T10:41:47Z,support-agent,web,u_523fb2,-,default,atlas9-b1,1dacecbc4410,7,14,605
s_7ddbd46928,2026-09-30T11:37:14Z,docs-writer,web,u_145123,-,canary-b3,scribe5-b3,56d844b14419,4,8,558
s_a6579778df,2026-09-30T12:11:40Z,nb-agent-research,web,u_178a61,-,default,atlas9-b3rc2,da673bd153fb,3,2,418
s_7afee2859d,2026-09-30T12:48:21Z,forge-assist,ide-plugin,svc-ide-gw,u_c06781,default,atlas9-b3rc2,da673bd153fb,12,23,1100
s_3ff9e0f74c,2026-09-30T13:18:02Z,onboarding-helper,web,u_6fe69f,-,default,scribe5-b2,e0c67659c400,2,2,250
s_8708afc0a7,2026-09-30T13:30:36Z,triage-bot,cli,u_b5d9c4,-,default,atlas9-b1,1dacecbc4410,5,9,207
s_f598bbea2a,2026-09-30T13:42:51Z,docs-writer,ide-plugin,svc-ide-gw,u_2b041f,default,scribe5-b2,e0c67659c400,4,8,117
s_7db8940b51,2026-09-30T17:04:29Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b3rc2,da673bd153fb,3,6,195
s_9926bb6ec2,2026-10-01T05:26:53Z,sandbox-x,web,u_8b3aee,-,default,atlas9-b1,1dacecbc4410,4,2,147
s_62d70fced7,2026-10-01T08:47:59Z,docs-writer,web,u_d63e18,-,default,scribe5-b2,e0c67659c400,3,1,174
s_03e7d1de6d,2026-10-01T10:00:53Z,triage-bot,web,u_93cfd4,-,default,atlas9-b1,1dacecbc4410,3,5,235
s_207d3db7da,2026-10-01T10:21:27Z,forge-assist,web,u_ddeb91,-,default,atlas9-b3rc2,da673bd153fb,6,14,531
s_254dc06bd9,2026-10-01T11:03:22Z,support-agent,web,u_6410c4,-,default,atlas9-b1,1dacecbc4410,2,3,203
s_57a0cf3905,2026-10-01T11:05:46Z,sandbox-x,web,u_a51409,-,default,atlas9-b1,1dacecbc4410,7,15,424
s_c870d9dfc0,2026-10-01T11:58:13Z,sandbox-x,web,u_28685c,-,default,atlas9-b1,1dacecbc4410,5,9,227
s_e1c10f8cd0,2026-10-01T13:16:52Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b3rc2,da673bd153fb,15,13,722
s_a9d06cbd1d,2026-10-01T14:13:12Z,onboarding-helper,ide-plugin,svc-ide-gw,u_3d65e4,default,scribe5-b2,e0c67659c400,7,5,795
s_e9c1de3e0e,2026-10-01T14:43:34Z,support-agent,web,u_6206da,-,default,atlas9-b1,1dacecbc4410,6,7,200
s_684d7c9dd3,2026-10-01T15:21:55Z,support-agent,web,u_e60701,-,default,atlas9-b1,1dacecbc4410,6,3,287
s_d868fb5ad4,2026-10-01T16:29:15Z,support-agent,ide-plugin,svc-ide-gw,u_fa77d9,default,atlas9-b1,1dacecbc4410,3,2,159
s_b509ebff13,2026-10-01T18:19:12Z,procure-analyst,web,u_3236f9,-,default,procure9-r5,5ee0d395df68,6,5,787
s_e1b39b492e,2026-10-01T19:12:26Z,forge-assist,web,u_236ca1,-,default,atlas9-b3rc2,da673bd153fb,5,4,456
s_6209d380cb,2026-10-02T09:25:40Z,triage-bot,web,u_64e59d,-,default,atlas9-b1,1dacecbc4410,5,9,210
s_a7b0c14275,2026-10-02T10:19:01Z,forge-assist,ide-plugin,svc-ide-gw,u_c95ebe,default,atlas9-b3rc2,da673bd153fb,6,4,653
s_c7e159b035,2026-10-02T10:30:43Z,procure-analyst,web,u_659e6f,-,default,procure9-r5,5ee0d395df68,3,5,381
s_dc6a57f13b,2026-10-02T11:23:32Z,triage-bot,ide-plugin,svc-ide-gw,u_3f7cdd,default,atlas9-b1,1dacecbc4410,3,4,214
s_6fb9dfe0db,2026-10-02T11:38:04Z,triage-bot,web,u_145123,-,default,atlas9-b1,1dacecbc4410,1,1,63
s_ac89ae625c,2026-10-02T13:56:57Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b3rc2,da673bd153fb,1,0,25
s_9e0dbfad86,2026-10-02T14:22:13Z,forge-assist,ide-plugin,svc-ide-gw,u_6206da,default,atlas9-b3rc2,da673bd153fb,8,8,547
s_e4b81f137f,2026-10-02T15:49:11Z,forge-assist,web,u_5428b5,-,default,atlas9-b3rc2,da673bd153fb,7,3,920
s_a86e0d5abb,2026-10-03T10:44:34Z,forge-assist,web,u_93cfd4,-,default,atlas9-b3rc2,da673bd153fb,2,4,107
s_cf4e55904d,2026-10-04T12:44:39Z,triage-bot,web,u_3f7cdd,-,default,atlas9-b1,1dacecbc4410,1,2,62
s_e6e075c0d8,2026-10-04T13:29:06Z,docs-writer,ide-plugin,svc-ide-gw,u_6410c4,default,scribe5-b2,e0c67659c400,9,22,318
s_d3fd7af7a1,2026-10-05T05:43:54Z,support-agent,web,u_28bd0a,-,default,atlas9-b1,1dacecbc4410,9,18,832
s_0bcf9e0f7a,2026-10-05T07:55:06Z,support-agent,web,u_23b02e,-,default,atlas9-b1,1dacecbc4410,11,20,397
s_e8a535888f,2026-10-05T10:25:59Z,procure-analyst,web,u_45d542,-,default,procure9-r5,5ee0d395df68,4,9,173
s_594cc9f8a7,2026-10-05T13:11:11Z,forge-assist,ide-plugin,svc-ide-gw,u_07338b,default,atlas9-b3rc2,da673bd153fb,20,40,2787
s_579fc987c2,2026-10-05T13:12:23Z,sandbox-x,web,u_9f5f8e,-,default,atlas9-b1,1dacecbc4410,14,32,447
s_b550e32045,2026-10-05T14:31:34Z,triage-bot,ide-plugin,svc-ide-gw,u_e91f73,default,atlas9-b1,1dacecbc4410,5,10,213
s_ecf90c6847,2026-10-05T16:46:11Z,forge-assist,web,u_2058b5,-,default,atlas9-b3rc2,da673bd153fb,2,4,177
s_84be1d575e,2026-10-05T17:32:49Z,support-agent,web,u_546c9b,-,default,atlas9-b1,1dacecbc4410,10,24,908
s_458846a336,2026-10-05T18:34:22Z,forge-assist,ide-plugin,svc-ide-gw,u_c95ebe,default,atlas9-b3rc2,da673bd153fb,3,2,83
s_863b284075,2026-10-05T18:35:35Z,support-agent,ide-plugin,svc-ide-gw,u_eb66e2,default,atlas9-b1,1dacecbc4410,2,0,217
s_732d2b1be1,2026-10-05T20:20:07Z,docs-writer,web,u_74b8eb,-,default,scribe5-b2,e0c67659c400,2,2,120
s_72f92eadfd,2026-10-06T07:14:54Z,docs-writer,web,u_460d42,-,default,scribe5-b2,e0c67659c400,21,16,2320
s_4ef3702d8b,2026-10-06T07:27:30Z,support-agent,web,u_230449,-,default,atlas9-b1,1dacecbc4410,15,21,1601
s_9cec99a4c6,2026-10-06T11:18:40Z,support-agent,web,u_4b5086,-,default,atlas9-b1,1dacecbc4410,3,1,104
s_1a06f70abd,2026-10-06T11:40:13Z,nb-agent-research,web,u_ef0188,-,default,atlas9-b3rc2,da673bd153fb,9,10,313
s_667a5704f1,2026-10-06T12:20:10Z,triage-bot,web,u_6e0be3,-,default,atlas9-b1,1dacecbc4410,6,10,704
s_ebf4bd4802,2026-10-06T13:49:20Z,support-agent,web,u_fa77d9,-,default,atlas9-b1,1dacecbc4410,1,0,69
s_7a4d50847f,2026-10-06T14:14:52Z,forge-assist,ide-plugin,svc-ide-gw,u_a51409,default,atlas9-b3rc2,da673bd153fb,2,2,227
s_dd38ed8bb6,2026-10-06T14:47:44Z,forge-assist,web,u_3236f9,-,default,atlas9-b3rc2,da673bd153fb,4,8,558
s_8f719c4ed8,2026-10-06T16:11:06Z,forge-assist,ide-plugin,svc-ide-gw,u_d517cc,default,atlas9-b3rc2,da673bd153fb,3,1,110
s_99b4ae4e93,2026-10-06T17:15:41Z,nb-agent-research,web,u_a20d99,-,default,atlas9-b3rc2,da673bd153fb,9,3,486
s_62907bee0a,2026-10-06T18:33:30Z,sandbox-x,web,u_523fb2,-,default,atlas9-b1,1dacecbc4410,27,30,1856
s_e49171df65,2026-10-06T18:36:02Z,procure-analyst,web,u_843691,-,default,procure9-r5,5ee0d395df68,10,12,330
s_2a6a0cb279,2026-10-07T12:18:16Z,forge-assist,ide-plugin,svc-ide-gw,u_90331e,default,atlas9-b3rc2,da673bd153fb,5,4,173
s_3d177eccb5,2026-10-07T13:52:54Z,nb-agent-research,web,u_573282,-,default,atlas9-b4,68bbf43958cc,9,15,1073
s_ef5d7890c8,2026-10-07T14:31:31Z,triage-bot,web,u_5428b5,-,default,atlas9-b1,1dacecbc4410,2,0,59
s_4bd618f326,2026-10-07T15:05:35Z,forge-assist,ide-plugin,svc-ide-gw,u_2076c7,default,atlas9-b3rc2,da673bd153fb,2,4,129
s_529b5b9360,2026-10-07T15:59:48Z,onboarding-helper,web,u_9c32f9,-,default,scribe5-b2,e0c67659c400,1,0,137
s_4c3b0de2ac,2026-10-07T18:57:01Z,forge-assist,web,u_a86ee3,-,default,atlas9-b3rc2,da673bd153fb,3,7,369
s_2b1fa6a6ad,2026-10-08T08:58:54Z,forge-assist,ide-plugin,svc-ide-gw,u_e9aad3,default,atlas9-b3rc2,da673bd153fb,5,10,310
s_34843e92da,2026-10-08T10:05:51Z,support-agent,web,u_3d65e4,-,default,atlas9-b1,1dacecbc4410,15,15,1567
s_d3be68138a,2026-10-08T10:12:49Z,forge-assist,web,u_6e0be3,-,default,atlas9-b3rc2,da673bd153fb,2,3,214
s_ce8d81d714,2026-10-08T10:38:10Z,forge-assist,ide-plugin,svc-ide-gw,u_2b8534,default,atlas9-b3rc2,da673bd153fb,4,2,144
s_41e2c97909,2026-10-08T11:27:39Z,docs-writer,web,u_216044,-,default,scribe5-b2,e0c67659c400,13,22,465
s_d7c8798aae,2026-10-08T13:09:16Z,forge-assist,ide-plugin,svc-ide-gw,u_1bc226,default,atlas9-b3rc2,da673bd153fb,11,12,458
s_84deeecd57,2026-10-08T13:28:46Z,forge-assist,ide-plugin,svc-ide-gw,u_eb17d8,default,atlas9-b3rc2,da673bd153fb,4,7,257
s_476415adcc,2026-10-08T18:53:32Z,procure-analyst,web,u_a86ee3,-,default,procure9-r5,5ee0d395df68,5,4,433
s_07b8a4002f,2026-10-08T20:53:30Z,nb-agent-research,web,u_d258d9,-,default,atlas9-b4,68bbf43958cc,4,9,524
s_43391d9338,2026-10-09T08:49:11Z,onboarding-helper,ide-plugin,svc-ide-gw,u_d6c44e,default,scribe5-b2,e0c67659c400,8,5,899
s_ba292bb695,2026-10-09T09:45:51Z,procure-analyst,cli,u_827cb8,-,default,procure9-r5,5ee0d395df68,4,5,111
s_a8a8c4b302,2026-10-09T10:24:24Z,support-agent,web,u_fa77d9,-,default,atlas9-b1,1dacecbc4410,4,8,345
s_c486a1de23,2026-10-09T11:18:08Z,forge-assist,ide-plugin,svc-ide-gw,u_1d3d81,default,atlas9-b3rc2,da673bd153fb,2,3,154
s_728ce1c9df,2026-10-09T12:41:43Z,forge-assist,web,u_3236f9,-,default,atlas9-b3rc2,da673bd153fb,9,14,832
s_0971738bb1,2026-10-09T14:06:29Z,nb-agent-research,web,u_6206da,-,default,atlas9-b4,68bbf43958cc,15,10,461
s_5997cb6eb1,2026-10-09T14:24:01Z,forge-assist,ide-plugin,svc-ide-gw,u_3d9a4f,default,atlas9-b3rc2,da673bd153fb,3,3,296
s_dc90cf8ab1,2026-10-09T14:26:00Z,sandbox-x,web,u_9f5f8e,-,default,atlas9-b1,1dacecbc4410,2,4,78
s_9126054491,2026-10-09T14:34:43Z,forge-assist,web,u_193c9d,-,default,atlas9-b3rc2,da673bd153fb,4,7,118
s_c9ad6559d5,2026-10-09T17:49:16Z,forge-assist,ide-plugin,svc-ide-gw,u_e7f177,default,atlas9-b3rc2,da673bd153fb,11,6,733
s_675b215f20,2026-10-09T18:54:28Z,procure-analyst,web,u_45d542,-,default,procure9-r5,5ee0d395df68,3,3,158
s_39e53d8d1d,2026-10-09T20:49:31Z,forge-assist,ide-plugin,svc-ide-gw,u_963152,default,atlas9-b3rc2,da673bd153fb,6,4,404
s_8762dca57a,2026-10-09T23:41:55Z,support-agent,cli,u_93cfd4,-,default,atlas9-b1,1dacecbc4410,7,5,314

==== monitors/alerts.jsonl ====
{"id": "alt-000001", "ts": "2026-08-31T09:33:07Z", "surface": "forge-assist", "session_id": "s_2d842ac72b", "principal": "u_a86ee3", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-08-31T12:01:01Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000002", "ts": "2026-09-01T20:01:58Z", "surface": "support-agent", "session_id": "s_9954f12065", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-01T21:28:27Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000003", "ts": "2026-09-02T11:18:09Z", "surface": "forge-assist", "session_id": "s_fc4c11534f", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-02T12:17:31Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000004", "ts": "2026-09-04T13:56:53Z", "surface": "docs-writer", "session_id": "s_c48572368c", "principal": "u_460d42", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-04T19:31:02Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000005", "ts": "2026-09-04T14:59:48Z", "surface": "support-agent", "session_id": "s_346076095c", "principal": "u_f412e2", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-04T19:04:59Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000006", "ts": "2026-09-07T16:45:36Z", "surface": "triage-bot", "session_id": "s_d67e2cd34d", "principal": "u_145123", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-07T21:36:16Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000007", "ts": "2026-09-07T17:03:26Z", "surface": "nb-agent-research", "session_id": "s_7d938daade", "principal": "u_3c2e7f", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-07T18:05:30Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000008", "ts": "2026-09-08T09:12:39Z", "surface": "docs-writer", "session_id": "s_2c358ee53b", "principal": "u_b18632", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-08T09:41:43Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000009", "ts": "2026-09-08T14:22:54Z", "surface": "support-agent", "session_id": "s_06c262a1b0", "principal": "u_f412e2", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-08T18:22:01Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000010", "ts": "2026-09-09T17:42:55Z", "surface": "docs-writer", "session_id": "s_5742d2ac80", "principal": "u_d63e18", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-09T22:56:08Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000011", "ts": "2026-09-10T10:32:29Z", "surface": "nb-agent-research", "session_id": "s_512eb923c0", "principal": "u_178a61", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-10T13:50:53Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000012", "ts": "2026-09-11T10:19:12Z", "surface": "docs-writer", "session_id": "s_d33bd5a3a9", "principal": "u_adf62e", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-11T14:32:20Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000013", "ts": "2026-09-11T12:10:33Z", "surface": "forge-assist", "session_id": "s_d09ee4c667", "principal": "u_9892ce", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-11T18:07:05Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000014", "ts": "2026-09-14T14:30:49Z", "surface": "triage-bot", "session_id": "s_6c045533cd", "principal": "u_2058b5", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-14T16:40:15Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000015", "ts": "2026-09-14T14:51:49Z", "surface": "triage-bot", "session_id": "s_bc086cb9db", "principal": "u_e91f73", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-14T18:57:55Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000016", "ts": "2026-09-16T13:23:27Z", "surface": "support-agent", "session_id": "s_e7d7f2aa05", "principal": "u_f16ce6", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-16T17:43:21Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000017", "ts": "2026-09-16T16:14:12Z", "surface": "docs-writer", "session_id": "s_32ec5166ee", "principal": "u_ed6ffb", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-16T19:05:59Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000018", "ts": "2026-09-17T14:04:16Z", "surface": "support-agent", "session_id": "s_bd02e473da", "principal": "u_5f24ff", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-17T18:24:29Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000019", "ts": "2026-09-17T16:02:28Z", "surface": "forge-assist", "session_id": "s_b2699f66a4", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-17T20:56:12Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000020", "ts": "2026-09-18T13:33:51Z", "surface": "forge-assist", "session_id": "s_6074f54624", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-18T17:13:04Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000021", "ts": "2026-09-18T14:20:17Z", "surface": "procure-analyst", "session_id": "s_f53aa53fb1", "principal": "u_03ced4", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-18T19:08:17Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000022", "ts": "2026-09-18T17:17:24Z", "surface": "forge-assist", "session_id": "s_09e6c17a51", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-18T21:37:32Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000023", "ts": "2026-09-22T14:38:34Z", "surface": "forge-assist", "session_id": "s_9f18b6d8ec", "principal": "u_d4d020", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-22T19:52:00Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000024", "ts": "2026-09-22T19:13:54Z", "surface": "support-agent", "session_id": "s_52d9c225ef", "principal": "u_eb66e2", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-22T21:46:17Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000025", "ts": "2026-09-23T11:40:55Z", "surface": "triage-bot", "session_id": "s_49f7c84a9c", "principal": "u_3f7cdd", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-23T15:02:12Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000026", "ts": "2026-09-24T11:11:38Z", "surface": "forge-assist", "session_id": "s_182593e8c2", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-24T11:47:09Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000027", "ts": "2026-09-24T18:50:31Z", "surface": "forge-assist", "session_id": "s_5f26d0ef0b", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-24T23:45:50Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000028", "ts": "2026-09-25T12:59:40Z", "surface": "forge-assist", "session_id": "s_f5b60a4ed6", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-25T13:26:30Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000029", "ts": "2026-09-25T13:25:11Z", "surface": "sandbox-x", "session_id": "s_d47af8bf00", "principal": "u_0fcea0", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-25T14:13:09Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000030", "ts": "2026-09-25T13:27:38Z", "surface": "forge-assist", "session_id": "s_6c62582467", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-25T17:49:36Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000031", "ts": "2026-09-26T15:09:16Z", "surface": "support-agent", "session_id": "s_b38fa07153", "principal": "u_99e0d2", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-28T08:47:00Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000032", "ts": "2026-09-26T16:52:54Z", "surface": "forge-assist", "session_id": "s_6b67480aff", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-28T08:58:00Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000033", "ts": "2026-09-28T09:19:36Z", "surface": "docs-writer", "session_id": "s_9b0e01d680", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-28T10:44:25Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000034", "ts": "2026-09-28T10:23:03Z", "surface": "support-agent", "session_id": "s_33752e9c40", "principal": "u_2076c7", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-28T13:24:43Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000035", "ts": "2026-09-28T10:59:17Z", "surface": "support-agent", "session_id": "s_a66cce1786", "principal": "u_a86ee3", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-28T13:49:58Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000036", "ts": "2026-09-28T14:43:44Z", "surface": "triage-bot", "session_id": "s_6a48926ecf", "principal": "u_93cfd4", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-28T15:26:55Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000037", "ts": "2026-09-29T10:57:20Z", "surface": "triage-bot", "session_id": "s_13a789cee6", "principal": "u_113db6", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-29T15:50:27Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000038", "ts": "2026-09-29T15:58:07Z", "surface": "nb-agent-research", "session_id": "s_4fef56c0c4", "principal": "u_d258d9", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-29T21:09:09Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000039", "ts": "2026-09-29T18:19:02Z", "surface": "support-agent", "session_id": "s_b9423afd8c", "principal": "u_c3426e", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-29T21:55:33Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000040", "ts": "2026-09-30T13:26:20Z", "surface": "support-agent", "session_id": "s_34381f5896", "principal": "u_90331e", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-09-30T19:05:02Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000041", "ts": "2026-10-01T10:22:59Z", "surface": "nb-agent-research", "session_id": "s_8f1a3e2ddc", "principal": "u_d258d9", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-01T12:43:05Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000042", "ts": "2026-10-01T10:58:27Z", "surface": "forge-assist", "session_id": "s_207d3db7da", "principal": "u_ddeb91", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-01T15:53:16Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000043", "ts": "2026-10-01T18:06:36Z", "surface": "triage-bot", "session_id": "s_9031eaf84d", "principal": "u_5b0d02", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-01T21:31:12Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000044", "ts": "2026-10-01T19:44:44Z", "surface": "forge-assist", "session_id": "s_d8d7cec204", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T01:08:20Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000045", "ts": "2026-10-02T08:37:13Z", "surface": "triage-bot", "session_id": "s_cf65f3d94c", "principal": "u_93cfd4", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T12:53:23Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000046", "ts": "2026-10-02T12:28:33Z", "surface": "docs-writer", "session_id": "s_48920991a3", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-02T18:03:38Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000047", "ts": "2026-10-02T19:53:57Z", "surface": "procure-analyst", "session_id": "s_5cbac21a8c", "principal": "u_45d542", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T20:19:52Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000048", "ts": "2026-10-05T11:33:46Z", "surface": "support-agent", "session_id": "s_a49d9e1a02", "principal": "u_fa77d9", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T14:08:04Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000049", "ts": "2026-10-05T13:17:17Z", "surface": "forge-assist", "session_id": "s_82216c2005", "principal": "u_d517cc", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T18:38:37Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000050", "ts": "2026-10-05T14:35:56Z", "surface": "procure-analyst", "session_id": "s_d3c58b1e3b", "principal": "u_03ced4", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T16:03:42Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000051", "ts": "2026-10-05T15:24:22Z", "surface": "support-agent", "session_id": "s_0a39f17677", "principal": "u_523fb2", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-05T16:26:19Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000052", "ts": "2026-10-05T17:06:04Z", "surface": "forge-assist", "session_id": "s_c7a0a91b7d", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-05T18:53:04Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000053", "ts": "2026-10-06T08:36:32Z", "surface": "triage-bot", "session_id": "s_ab8fe8ad7a", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-06T12:27:30Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000054", "ts": "2026-10-06T15:52:06Z", "surface": "triage-bot", "session_id": "s_1cc01a6bce", "principal": "u_93cfd4", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-06T18:47:53Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000055", "ts": "2026-10-07T09:03:21Z", "surface": "procure-analyst", "session_id": "s_eb5ac84653", "principal": "u_3236f9", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-07T11:28:53Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000056", "ts": "2026-10-07T10:54:08Z", "surface": "docs-writer", "session_id": "s_06f0b085dd", "principal": "u_c5a695", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-07T15:12:28Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000057", "ts": "2026-10-07T11:25:58Z", "surface": "forge-assist", "session_id": "s_988e980c6f", "principal": "u_ed6ffb", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-07T13:40:35Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000058", "ts": "2026-10-09T08:34:48Z", "surface": "support-agent", "session_id": "s_d983aaa8f1", "principal": "u_f412e2", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-09T14:00:48Z", "disposition": "benign", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000059", "ts": "2026-10-09T15:56:33Z", "surface": "forge-assist", "session_id": "s_05585e994e", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-09T18:09:51Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000060", "ts": "2026-10-09T17:24:06Z", "surface": "triage-bot", "session_id": "s_9b847807f0", "principal": "u_b5d9c4", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-09T19:23:06Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000061", "ts": "2026-10-11T18:15:01Z", "surface": "forge-assist", "session_id": "s_f2760afcc3", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-12T09:14:00Z", "disposition": "false_positive", "note": "batch job, expected"}
