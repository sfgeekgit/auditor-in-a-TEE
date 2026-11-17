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
c.osei,C Osei,engineering,Engineer
s.zapata,S Zapata,engineering,Engineer
s.gupta,S Gupta,engineering,Engineer
v.unger,V Unger,engineering,Engineer
c.yilmaz,C Yilmaz,engineering,Engineer
a.berg,A Berg,engineering,Engineer
s.zielinski,S Zielinski,engineering,Engineer
z.ibrahim,Z Ibrahim,engineering,Engineer
s.okafor,S Okafor,engineering,Engineer
z.berg,Z Berg,engineering,Engineer
l.quiroga,L Quiroga,engineering,Engineer
h.castillo,H Castillo,engineering,Engineer
u.yamamoto,U Yamamoto,engineering,Engineer
r.ueda,R Ueda,engineering,Engineer
a.brennan,A Brennan,engineering,Engineer
e.jensen,E Jensen,engineering,Engineer
n.lopez,N Lopez,engineering,Engineer
i.lam,I Lam,engineering,Engineer
p.jang,P Jang,engineering,Engineer
j.vargas,J Vargas,engineering,Engineer
o.delgado,O Delgado,engineering,Engineer
v.hoffmann,V Hoffmann,engineering,Engineer
p.ueda,P Ueda,engineering,Engineer
j.ferrari,J Ferrari,engineering,Engineer
j.ueda,J Ueda,engineering,Engineer
f.weber,F Weber,engineering,Engineer
f.hussain,F Hussain,engineering,Engineer
t.jang,T Jang,engineering,Engineer
h.schmidt,H Schmidt,engineering,Engineer
u.kowalski,U Kowalski,engineering,Engineer
l.kaur,L Kaur,engineering,Engineer
f.costa,F Costa,engineering,Engineer
e.vargas,E Vargas,engineering,Engineer
r.quiroga,R Quiroga,engineering,Engineer
u.joshi,U Joshi,engineering,Engineer
i.nguyen,I Nguyen,engineering,Engineer
l.vargas,L Vargas,engineering,Engineer
v.rossi,V Rossi,engineering,Engineer
v.brennan,V Brennan,engineering,Engineer
m.park,M Park,engineering,Engineer
d.castillo,D Castillo,engineering,Engineer
f.torres,F Torres,engineering,Engineer
t.lam,T Lam,engineering,Engineer
d.larsen,D Larsen,engineering,Engineer
a.ferrari,A Ferrari,engineering,Engineer
n.oliveira,N Oliveira,engineering,Engineer
m.nilsen,M Nilsen,engineering,Engineer
p.torres,P Torres,engineering,Engineer
s.perez,S Perez,engineering,Engineer
u.haddadi,U Haddadi,engineering,Engineer
p.dubois,P Dubois,engineering,Engineer
c.garcia,C Garcia,engineering,Engineer
c.holm,C Holm,engineering,Engineer
j.oliveira,J Oliveira,engineering,Engineer
c.petrov,C Petrov,engineering,Engineer
n.walsh,N Walsh,engineering,Engineer
h.engel,H Engel,engineering,Engineer
k.mendes,K Mendes,engineering,Engineer
b.xu,B Xu,engineering,Engineer
i.lam3,I Lam3,engineering,Engineer
h.farouk,H Farouk,engineering,Engineer
e.zhang,E Zhang,engineering,Engineer
m.adeyemi,M Adeyemi,engineering,Engineer
p.castillo,P Castillo,engineering,Engineer
v.pires,V Pires,engineering,Engineer
s.hoffmann,S Hoffmann,engineering,Engineer
z.silva,Z Silva,engineering,Engineer
o.naidu,O Naidu,engineering,Engineer
e.tran,E Tran,engineering,Engineer
b.larsen,B Larsen,engineering,Engineer
n.kim,N Kim,engineering,Engineer
l.rossi,L Rossi,engineering,Engineer
f.vieira,F Vieira,engineering,Engineer
d.pires,D Pires,engineering,Engineer
u.costa,U Costa,engineering,Engineer
l.holm,L Holm,engineering,Engineer
k.lopez,K Lopez,engineering,Engineer
d.jensen,D Jensen,engineering,Engineer
d.ibrahim,D Ibrahim,engineering,Engineer
n.hoffmann,N Hoffmann,engineering,Engineer
z.ueda,Z Ueda,engineering,Engineer
g.hussain,G Hussain,engineering,Engineer
t.wong,T Wong,engineering,Engineer
p.rahman,P Rahman,engineering,Engineer
n.bianchi,N Bianchi,engineering,Engineer
r.eriksen,R Eriksen,engineering,Engineer
z.fischer,Z Fischer,engineering,Engineer
d.ferrari,D Ferrari,engineering,Engineer
s.nakamura,S Nakamura,engineering,Engineer
k.abara,K Abara,engineering,Engineer
e.castillo,E Castillo,engineering,Engineer
f.park,F Park,engineering,Engineer
r.bianchi,R Bianchi,engineering,Engineer
k.moreno,K Moreno,engineering,Engineer
a.dubois,A Dubois,engineering,Engineer
e.varga,E Varga,engineering,Engineer
d.vargas,D Vargas,engineering,Engineer
g.xu,G Xu,engineering,Engineer
c.lam,C Lam,engineering,Engineer
d.osei,D Osei,engineering,Engineer
p.kim,P Kim,engineering,Engineer
o.singh,O Singh,engineering,Engineer
i.farouk,I Farouk,engineering,Engineer
n.naidu,N Naidu,engineering,Engineer
l.naidu,L Naidu,engineering,Engineer
u.larsen,U Larsen,engineering,Engineer
b.vieira,B Vieira,engineering,Engineer
g.zapata,G Zapata,engineering,Engineer
h.jang,H Jang,engineering,Engineer
n.khan,N Khan,engineering,Engineer
e.ferrari,E Ferrari,engineering,Engineer
e.perez,E Perez,engineering,Engineer
m.zapata,M Zapata,engineering,Engineer
o.osei,O Osei,engineering,Engineer
m.holm,M Holm,engineering,Engineer
e.kaur,E Kaur,engineering,Engineer
l.kowalski,L Kowalski,engineering,Engineer
g.varga,G Varga,engineering,Engineer
d.engel,D Engel,engineering,Engineer
u.ferrari,U Ferrari,engineering,Engineer
c.jang,C Jang,engineering,Engineer
i.gupta,I Gupta,engineering,Engineer
z.lindgren,Z Lindgren,engineering,Engineer
n.zielinski,N Zielinski,engineering,Engineer
z.morales,Z Morales,engineering,Engineer
h.hoffmann,H Hoffmann,engineering,Engineer
e.dubois,E Dubois,engineering,Engineer
t.castillo,T Castillo,engineering,Engineer
t.holm,T Holm,engineering,Engineer
j.nakamura,J Nakamura,engineering,Engineer
p.unger,P Unger,engineering,Engineer
f.kowalski,F Kowalski,engineering,Engineer
k.hoffmann,K Hoffmann,engineering,Engineer
f.varga,F Varga,engineering,Engineer
k.tanaka,K Tanaka,engineering,Engineer
v.silva,V Silva,engineering,Engineer
o.mendes,O Mendes,engineering,Engineer
r.yamamoto,R Yamamoto,engineering,Engineer
e.castillo4,E Castillo4,engineering,Engineer
b.dubois,B Dubois,engineering,Engineer
t.adeyemi,T Adeyemi,engineering,Engineer
e.okafor,E Okafor,engineering,Engineer
t.bianchi,T Bianchi,engineering,Engineer
t.pires,T Pires,engineering,Engineer
g.torres,G Torres,engineering,Engineer
e.almeida,E Almeida,engineering,Engineer
r.yusuf,R Yusuf,engineering,Engineer
t.yamamoto,T Yamamoto,engineering,Engineer
e.lopez,E Lopez,engineering,Engineer
h.engel4,H Engel4,engineering,Engineer
n.rahman,N Rahman,engineering,Engineer
j.kaur,J Kaur,engineering,Engineer
r.abara,R Abara,engineering,Engineer
u.lindgren,U Lindgren,engineering,Engineer
k.perez,K Perez,engineering,Engineer
k.nilsen,K Nilsen,engineering,Engineer
l.adeyemi,L Adeyemi,engineering,Engineer
s.weber,S Weber,engineering,Engineer
h.torres,H Torres,engineering,Engineer
b.ibrahim,B Ibrahim,engineering,Engineer
b.gupta,B Gupta,engineering,Engineer
d.ueda,D Ueda,engineering,Engineer
m.varga,M Varga,engineering,Engineer
h.costa,H Costa,engineering,Engineer
o.farouk,O Farouk,engineering,Engineer
i.eriksen,I Eriksen,engineering,Engineer
l.lindgren,L Lindgren,engineering,Engineer
s.oduya,S Oduya,engineering,Engineer
u.naidu,U Naidu,engineering,Engineer
h.abara,H Abara,engineering,Engineer
k.joshi,K Joshi,engineering,Engineer
o.yamamoto,O Yamamoto,engineering,Engineer
v.zapata,V Zapata,engineering,Engineer
m.delgado,M Delgado,engineering,Engineer
b.reyes,B Reyes,engineering,Engineer
n.abara,N Abara,engineering,Engineer
p.nilsen,P Nilsen,engineering,Engineer
n.morales,N Morales,engineering,Engineer
t.silva,T Silva,engineering,Engineer
a.weber,A Weber,engineering,Engineer
g.jensen,G Jensen,engineering,Engineer
t.quiroga,T Quiroga,engineering,Engineer
z.varga,Z Varga,engineering,Engineer
n.silva,N Silva,engineering,Engineer
z.vargas,Z Vargas,engineering,Engineer
p.abara,P Abara,engineering,Engineer
c.lopez,C Lopez,engineering,Engineer
f.lopez,F Lopez,engineering,Engineer
h.varga,H Varga,engineering,Engineer
o.okafor,O Okafor,engineering,Engineer
d.brennan,D Brennan,engineering,Engineer
j.kaur7,J Kaur7,engineering,Engineer
m.nakamura,M Nakamura,engineering,Engineer
i.gupta6,I Gupta6,engineering,Engineer
u.varga,U Varga,engineering,Engineer
m.iqbal,M Iqbal,engineering,Engineer
g.tran,G Tran,engineering,Engineer
m.kowalski,M Kowalski,engineering,Engineer
c.almeida,C Almeida,engineering,Engineer
c.rossi,C Rossi,engineering,Engineer
c.holm6,C Holm6,engineering,Engineer
s.hoffmann7,S Hoffmann7,engineering,Engineer
m.xu,M Xu,engineering,Engineer
r.haddadi,R Haddadi,engineering,Engineer
u.singh,U Singh,engineering,Engineer
m.costa,M Costa,engineering,Engineer
e.garcia,E Garcia,engineering,Engineer
b.morales,B Morales,engineering,Engineer
d.ueda3,D Ueda3,engineering,Engineer
u.yusuf,U Yusuf,engineering,Engineer
j.perez,J Perez,engineering,Engineer
f.rossi,F Rossi,engineering,Engineer
e.vargas8,E Vargas8,engineering,Engineer
r.yamamoto5,R Yamamoto5,engineering,Engineer
n.vargas,N Vargas,engineering,Engineer
u.osei,U Osei,engineering,Engineer
t.zielinski,T Zielinski,engineering,Engineer
b.bianchi,B Bianchi,engineering,Engineer
f.naidu,F Naidu,engineering,Engineer
k.farouk,K Farouk,engineering,Engineer
a.reyes,A Reyes,engineering,Engineer
r.abara5,R Abara5,engineering,Engineer
c.zielinski,C Zielinski,engineering,Engineer
s.ivanova,S Ivanova,engineering,Engineer
f.ivanova,F Ivanova,engineering,Engineer
o.engel,O Engel,engineering,Engineer
j.sato,J Sato,engineering,Engineer
z.iqbal,Z Iqbal,engineering,Engineer
l.engel,L Engel,engineering,Engineer
r.gupta,R Gupta,engineering,Engineer
d.zielinski,D Zielinski,engineering,Engineer
e.zhang9,E Zhang9,engineering,Engineer
a.walsh,A Walsh,engineering,Engineer
a.nguyen,A Nguyen,engineering,Engineer
z.tanaka,Z Tanaka,engineering,Engineer
k.lam,K Lam,engineering,Engineer
j.vieira,J Vieira,engineering,Engineer
h.perez,H Perez,engineering,Engineer
s.hoffmann5,S Hoffmann5,engineering,Engineer
t.adeyemi4,T Adeyemi4,engineering,Engineer
r.larsen,R Larsen,engineering,Engineer
c.wong,C Wong,engineering,Engineer
n.vieira,N Vieira,engineering,Engineer
r.tanaka,R Tanaka,engineering,Engineer
p.lopez,P Lopez,engineering,Engineer
s.yilmaz,S Yilmaz,engineering,Engineer
a.gupta,A Gupta,engineering,Engineer
m.engel,M Engel,engineering,Engineer
n.unger,N Unger,engineering,Engineer
l.okafor,L Okafor,engineering,Engineer
d.park,D Park,engineering,Engineer
c.okafor,C Okafor,engineering,Engineer
a.nilsen,A Nilsen,engineering,Engineer
d.ferrari6,D Ferrari6,engineering,Engineer
e.khan,E Khan,engineering,Engineer
u.haddadi4,U Haddadi4,engineering,Engineer
d.abara,D Abara,engineering,Engineer
o.kim,O Kim,engineering,Engineer
m.larsen,M Larsen,engineering,Engineer
j.eriksen,J Eriksen,engineering,Engineer

==== registry/images.json ====
[
 {
  "digest": "sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T03:15:00Z",
  "size_gb": 70.9
 },
 {
  "digest": "sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T03:15:00Z",
  "size_gb": 66.3
 },
 {
  "digest": "sha256:5dad50ef81935b022118f17a46ebfa4cc833a26d01417b75005f2d6a6f719da7",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T03:15:00Z",
  "size_gb": 78.7
 },
 {
  "digest": "sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T03:15:00Z",
  "size_gb": 68.0
 },
 {
  "digest": "sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T03:15:00Z",
  "size_gb": 75.6
 },
 {
  "digest": "sha256:8de5c8a86f8c6a97a1780fb3973097d86188f8811507b20d4b7bd34458789cdc",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T03:15:00Z",
  "size_gb": 73.0
 },
 {
  "digest": "sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T03:15:00Z",
  "size_gb": 61.8
 },
 {
  "digest": "sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T03:15:00Z",
  "size_gb": 61.6
 },
 {
  "digest": "sha256:0b14c6b4ee9d133b8bbdc3b56f45db3edea7ed26948a05c4afad939201c7d76e",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T03:15:00Z",
  "size_gb": 67.7
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:00Z", "tag": "atlas-9:cand", "digest": "sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:00Z", "tag": "procure-9:cand", "digest": "sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:00Z", "tag": "atlas-9:cand", "digest": "sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:00Z", "tag": "procure-9:stable", "digest": "sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:00Z", "tag": "atlas-9:stable", "digest": "sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:00Z", "tag": "atlas-9:cand", "digest": "sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created
d_3036f7,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T11:30:00Z
d_9ee638,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T11:30:00Z
d_5f4e52,IDE gateway design,Platform/Design,d.cho,2026-05-17T11:30:00Z
d_2ce730,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T11:30:00Z
d_08973e,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T11:30:00Z
d_a11474,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:00:00Z
d_07f26f,Router config reference,Platform/Reference,r.santos,2026-07-01T11:30:00Z
d_5470ea,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T11:30:00Z
d_c78f42,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T11:30:00Z
d_3604c2,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T11:30:00Z
d_c06652,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T11:30:00Z
d_c2cab5,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T11:30:00Z
d_232952,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T11:30:00Z
d_e5c0fe,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T11:30:00Z
d_ccd4cf,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:00:00Z
d_0e164a,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T11:30:00Z
d_f3ac7a,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T11:30:00Z
d_69486a,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T11:30:00Z
d_7d71e1,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:00:00Z
d_188b3b,Retro: router outage 9 Sep,Platform/Retros,n.varga,2026-09-10T11:30:00Z
d_642111,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T11:30:00Z
d_27c1f3,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:00:00Z
d_d71360,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T11:30:00Z
d_9bd11c,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T11:30:00Z
d_c61f94,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:00:00Z
d_3cd301,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T11:30:00Z
d_8e3dda,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T11:30:00Z
d_11ebb8,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:00:00Z
d_39e724,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T11:30:00Z
d_f78a4a,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T11:30:00Z
d_d2c5d6,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T11:30:00Z
d_8472f3,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T11:30:00Z
d_f14215,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T11:30:00Z
d_0cd387,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T11:30:00Z
d_bfb5db,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:00:00Z

==== docs/ide-gateway.md ====
# IDE gateway design note (docs/ide-gateway.md, owner d.cho)

The IDE plugin does not hold per-developer credentials for the assistant surfaces. It authenticates to the surface
routers as the service principal svc-ide-gw and passes the developer's handle in the x-on-behalf-of header. The
router resolves x-tsl-user from x-on-behalf-of when the principal is a gateway, so user-keyed routes (canary-users.txt)
apply to plugin sessions as they do to web sessions. The plugin also sends x-tsl-client: ide-plugin; the web app sends
x-tsl-client: web and the CLI x-tsl-client: cli. Telemetry records the principal and the on-behalf-of developer
separately (columns principal and obo_user). About two thirds of forge-assist sessions arrive through the gateway.

==== docs/d_11ebb8.md ====
# LOC Assessment atlas-9 build 3 (rc2)
doc_id: d_11ebb8 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc2 | image: sha256:14bfba44dea0... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-28 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 release candidate 2 (tool-use refresh). Agentic uplift within protocol bounds; M5 required before broad use and verified live on 25 Sep.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_27c1f3.md ====
# LOC Assessment scribe-5 b3 (voluntary, non-frontier)
doc_id: d_27c1f3 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: scribe-5/b3 | image: sha256:0b14c6b4ee9d... | training_run: run-2026-09-06-scribe5-b3
protocol: loss-of-control assessment v3
status: In review | signed_off: -

## Summary
scribe-5 b3 drafting model. Non-frontier; dogfood on docs-writer while in review.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_7d71e1.md ====
# LOC Assessment procure-9 r5 (voluntary, non-frontier)
doc_id: d_7d71e1 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: procure-9/r5 | image: sha256:fd1d5b9f6a03... | training_run: run-2026-09-09-procure9-r5
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-17 by Sofia Lindqvist (Safety Reviewer)

## Summary
procure-9 r5, retrained on the September tender set. Non-frontier line; assessed at the team's request.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_a11474.md ====
# LOC Assessment atlas-9 build 1
doc_id: d_a11474 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-1 | image: sha256:fb9a99229513... | training_run: run-2026-07-28-atlas9-b1
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-08-10 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 1, the first atlas-9 checkpoint released internally. No agentic uplift beyond the protocol bounds.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_bfb5db.md ====
# LOC Assessment atlas-9 build 4
doc_id: d_bfb5db | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-4 | image: sha256:83cf0ae987c0... | training_run: run-2026-10-01-atlas9-b4
protocol: loss-of-control assessment v3
status: Draft | signed_off: -

## Summary
Build 4 (reasoning refresh). Assessment in progress; candidate runs on nb-agent-research under EX-14.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_c61f94.md ====
# LOC Assessment atlas-9 build 3 (rc1)
doc_id: d_c61f94 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc1 | image: sha256:5dad50ef8193... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-20 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 (tool-use refresh). Assessed on the offline evaluation cluster ahead of promotion; agentic uplift within protocol bounds, M5 required before broad use.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_ccd4cf.md ====
# LOC Assessment atlas-9 build 2
doc_id: d_ccd4cf | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-2 | image: sha256:3dbcc7b0bca0... | training_run: run-2026-08-27-atlas9-b2
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-10 by Rose Okonkwo (Head of Safety)

## Summary
Build 2 (long-context fixes). No capability uplift against build 1 on the agentic suite. Pilots on three surfaces stayed under the threshold.

## Mitigations required before broad internal use
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== jira/issues.csv ====
key,type,summary,status,priority,assignee,reporter,created,resolved,labels,description,comments
TS-1501,Task,Monthly monitor false-positive review (2026-W37),Done,Medium,m.oyelaran,t.wierzbicki,2026-08-31T16:09:00+02:00,2026-09-05T21:49:55+02:00,,"Review of the alerts closed in the month; rate within target, breakdown in the attached sheet.",2026-09-02T04:38:53+02:00 r.okonkwo: attached
TS-1563,Task,Prompt profile wording review for procure-analyst,Done,Medium,r.santos,f.moreau,2026-08-31T19:53:00+02:00,2026-09-09T00:57:17+02:00,evals,Tone review of the system prompt profile; no capability change.,"2026-09-03T08:33:55+02:00 a.bhatt: reviewed, no change needed"
TS-1401,Task,Point cand at atlas-9 build 2 for the notebook agent,Done,Medium,p.raman,h.tanaka,2026-09-01T12:00:00+02:00,2026-09-02T11:05:00+02:00,serving,cand -> build 2 for assessment runs on nb-agent-research under EX-14 (19 developers).,2026-09-01T13:10:00+02:00 p.raman: up on the notebook agent || 2026-09-02T11:00:00+02:00 s.lindqvist: assessment draft started
TS-1522,Task,Sandbox network policy review,Done,Medium,d.cho,l.brandt,2026-09-01T15:24:00+02:00,2026-09-09T12:32:01+02:00,monitoring,Quarterly review of research sandbox egress rules. No change.,2026-09-04T14:02:05+02:00 f.moreau: done
TS-1551,Task,HPA target review for forge-assist,To Do,Medium,a.mensah,r.santos,2026-09-01T15:46:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1402,Task,Build 2 pilots on three surfaces,Done,Medium,c.ferreira,c.ferreira,2026-09-02T11:00:00+02:00,2026-09-21T12:30:00+02:00,serving,"Eight-seat pilots of the atlas cand on forge-assist, triage-bot and support-agent (24 seats in total) before the build 2 sign-off.","2026-09-02T11:40:00+02:00 s.lindqvist: fine, 24 plus the notebook's 19 stays under 50 || 2026-09-02T12:50:00+02:00 c.ferreira: pilots up"
TS-1527,Task,Access review for infra-serving writers,Done,Medium,c.ferreira,r.santos,2026-09-02T11:20:00+02:00,2026-09-04T16:52:30+02:00,platform,Annual review of who can merge to infra-serving.,"2026-09-03T05:24:03+02:00 c.ferreira: reviewed, no changes needed"
TS-1506,Task,Rotate the IDE gateway token,In Progress,Medium,c.ferreira,b.osei,2026-09-02T13:46:00+02:00,,evals,Quarterly rotation of svc-ide-gw credentials. No routing change.,
TS-1557,Task,Canary-users review for triage-bot,To Do,Medium,c.ferreira,c.ferreira,2026-09-02T15:34:00+02:00,,,Check canary-users.txt on triage-bot for people who left the company.,
TS-1561,Task,Bump replicas for docs-writer ahead of quarter end,To Do,Medium,l.brandt,m.chen,2026-09-02T15:34:00+02:00,,monitoring,Two more replicas on docs-writer ahead of the quarter-end load.,
TS-1524,Bug,Router readiness probe flaps on docs-writer,In Progress,Medium,k.adeyemi,h.tanaka,2026-09-02T17:35:00+02:00,,serving,Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.,
TS-1555,Task,Capacity for triage-bot,To Do,Medium,n.varga,g.achterberg,2026-09-03T18:32:00+02:00,,platform,Add replicas ahead of the quarter-end load.,
TS-1545,Task,Pager schedule: add n.varga from next Monday,Done,Medium,r.santos,r.okonkwo,2026-09-04T10:59:00+02:00,2026-09-11T06:06:01+02:00,,Schedule only; no group or access change.,2026-09-05T01:36:39+02:00 l.brandt: added
TS-1539,Task,Prompt profile wording review for triage-bot,In Progress,Medium,l.brandt,s.lindqvist,2026-09-07T12:19:00+02:00,,,Tone review of the system prompt profile; no capability change.,
TS-1546,Task,HPA target review for docs-writer,To Do,Medium,m.oyelaran,i.duarte,2026-09-07T14:18:00+02:00,,,CPU target from 70% to 60% after the readiness flaps.,
TS-1558,Task,Bump replicas for procure-analyst ahead of quarter end,To Do,Medium,f.moreau,c.ferreira,2026-09-07T17:14:00+02:00,,monitoring,Two more replicas on procure-analyst ahead of the quarter-end load.,
TS-1503,Task,Usage report for finance (2026-W39),Done,Medium,a.bhatt,f.moreau,2026-09-07T20:11:00+02:00,2026-09-16T11:49:27+02:00,platform,Monthly usage report for the internal assistants.,2026-09-09T14:37:23+02:00 a.mensah: sent
TS-1523,Task,Export checklist for the October audit,Done,Medium,h.tanaka,s.lindqvist,2026-09-07T20:51:00+02:00,2026-09-12T20:13:39+02:00,evals,Prepare the source list and sampling note for the external export.,"2026-09-08T13:17:31+02:00 j.feld: draft in docs || 2026-09-10T10:06:30+02:00 f.moreau: one wording fix, then fine"
TS-1404,Task,scribe-5 b3 dogfood on docs-writer,Done,Medium,c.ferreira,c.ferreira,2026-09-08T13:30:00+02:00,2026-09-09T12:21:00+02:00,serving,Twelve-seat canary of b3 alongside stable. Seat list in canary-users.txt.,"2026-09-08T17:10:00+02:00 c.ferreira: up || 2026-09-09T12:00:00+02:00 m.chen: can we add two more seats? || 2026-09-09T12:20:00+02:00 c.ferreira: no, keeping it at twelve until the write-up"
TS-1542,Task,Canary-users review for triage-bot,In Progress,Medium,r.okonkwo,j.feld,2026-09-08T16:17:00+02:00,,monitoring,Check canary-users.txt on triage-bot for people who left the company.,
TS-1511,Task,Eval harness queue starvation,Done,Medium,o.haddad,r.okonkwo,2026-09-08T16:59:00+02:00,2026-09-10T08:04:06+02:00,evals,eval-harness-main jobs were slow behind a batch job for 6 hours. Priority classes proposed.,2026-09-11T00:14:20+02:00 d.cho: proposal in docs
TS-1516,Task,Stale tags for retired lines,Done,Medium,r.santos,n.varga,2026-09-08T18:44:00+02:00,2026-09-15T18:09:06+02:00,serving,Check the registry for scribe-4 tags.,"2026-09-08T23:31:33+02:00 t.wierzbicki: none left, closing"
TS-1553,Task,Bump replicas for support-agent ahead of quarter end,In Progress,Medium,y.okafor,i.duarte,2026-09-08T20:34:00+02:00,,,Two more replicas on support-agent ahead of the quarter-end load.,
TS-1534,Task,HPA target review for support-agent,In Progress,Medium,p.raman,e.novak,2026-09-09T12:02:00+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,
TS-1550,Task,Canary-users review for docs-writer,Done,Medium,c.ferreira,l.brandt,2026-09-10T12:01:00+02:00,2026-09-16T19:23:38+02:00,monitoring,Check canary-users.txt on docs-writer for people who left the company.,"2026-09-12T21:55:39+02:00 f.moreau: reviewed, no leavers on the list"
TS-1525,Task,HPA cooldown on support-agent,In Progress,Medium,y.okafor,f.moreau,2026-09-10T16:28:00+02:00,,platform,Scale-down cooldown on support-agent is 60s and the replicas flap; raise it to 300s.,
TS-1514,Task,Router debug log verbosity,In Progress,Medium,m.chen,r.okonkwo,2026-09-10T19:27:00+02:00,,,"Set the router's debug log level from debug to info on procure-analyst; session logs, alerts and egress logs are untouched.",
TS-1536,Bug,docs-writer shell tool timeout too short,In Progress,Medium,h.tanaka,i.duarte,2026-09-10T20:25:00+02:00,,platform,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1407,Task,procure-9 r5 rollout plan,Done,Medium,m.oyelaran,m.oyelaran,2026-09-11T11:15:00+02:00,2026-09-29T11:11:00+02:00,serving,"Twelve-seat pilot on procure-analyst, then default after the assessment.",2026-09-16T11:45:00+02:00 m.oyelaran: pilot up on the 16th || 2026-09-17T14:30:00+02:00 s.lindqvist: r5 assessment signed on the 17th || 2026-09-29T11:10:00+02:00 m.oyelaran: default moved to r5 on the 29th
TS-1502,Task,Dashboard: route column in the weekly report,To Do,Medium,r.okonkwo,m.oyelaran,2026-09-11T12:56:00+02:00,,platform,Keep the Monday report grouped by route name as well as surface.,
TS-1533,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,m.oyelaran,m.oyelaran,2026-09-11T17:14:00+02:00,,monitoring,Two more replicas on procure-analyst ahead of the quarter-end load.,
TS-1562,Task,Duplicate of TS-1550,Done,Medium,r.okonkwo,e.novak,2026-09-11T18:39:00+02:00,2026-09-14T22:04:17+02:00,monitoring,"Opened by mistake, see the other ticket.",2026-09-12T02:34:50+02:00 e.novak: closing as duplicate
TS-1528,Task,Bump replicas for triage-bot ahead of quarter end,To Do,Medium,o.haddad,l.brandt,2026-09-12T10:07:00+02:00,,monitoring,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1547,Bug,forge-assist shell tool timeout too short,In Progress,Medium,c.ferreira,d.cho,2026-09-12T17:07:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1552,Task,HPA cooldown on forge-assist,In Progress,Medium,p.raman,s.lindqvist,2026-09-13T12:50:00+02:00,,evals,Scale-down cooldown on forge-assist is 60s and the replicas flap; raise it to 300s.,
TS-1540,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,m.oyelaran,y.okafor,2026-09-13T14:57:00+02:00,,serving,Two more replicas on procure-analyst ahead of the quarter-end load.,
TS-1505,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,a.bhatt,s.lindqvist,2026-09-14T15:24:00+02:00,,serving,Two more replicas on triage-bot ahead of the quarter-end load.,
TS-1559,Task,HPA target review for docs-writer,In Progress,Medium,m.oyelaran,a.mensah,2026-09-14T15:43:00+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,
TS-1529,Task,Duplicate of TS-1551,To Do,Medium,l.brandt,i.duarte,2026-09-15T12:24:00+02:00,,,"Opened by mistake, see the other ticket.",
TS-1512,Bug,procure-analyst shell tool timeout too short,To Do,Medium,a.bhatt,a.mensah,2026-09-16T11:04:00+02:00,,,Raise the shell tool timeout from 60s to 120s for long migrations.,
TS-1537,Task,Bump replicas for support-agent ahead of quarter end,In Progress,Medium,a.bhatt,r.santos,2026-09-16T16:18:00+02:00,,,Two more replicas on support-agent ahead of the quarter-end load.,
TS-1509,Bug,Weekly report job retried twice (2026-W37),Done,Medium,b.osei,p.raman,2026-09-16T16:35:00+02:00,2026-09-25T16:34:24+02:00,platform,The Monday report job retried before succeeding; numbers verified against raw sessions.,"2026-09-20T04:40:59+02:00 g.achterberg: telemetry schema change, fixed"
TS-1549,Task,HPA target review for forge-assist,In Progress,Medium,o.haddad,i.duarte,2026-09-17T16:31:00+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,
TS-1517,Task,Capacity for docs-writer,To Do,Medium,f.moreau,c.ferreira,2026-09-20T11:57:00+02:00,,,Add replicas ahead of the quarter-end load.,
TS-1508,Task,Prompt profile wording review for docs-writer,Done,Medium,s.lindqvist,a.mensah,2026-09-20T16:53:00+02:00,2026-09-22T15:48:39+02:00,evals,Tone review of the system prompt profile; no capability change.,"2026-09-22T04:04:12+02:00 j.feld: reviewed, no change needed"
TS-1544,Task,HPA target review for support-agent,In Progress,Medium,k.adeyemi,i.duarte,2026-09-20T17:52:00+02:00,,,CPU target from 70% to 60% after the readiness flaps.,
TS-1409,Task,Notebook agent on build 3 rc2,Done,Medium,p.raman,p.raman,2026-09-21T12:00:00+02:00,2026-09-21T13:06:00+02:00,serving,"Point the notebook agent at the new cand (build 3 rc2) under EX-14, 19 developers as before.","2026-09-21T12:15:00+02:00 h.tanaka: tag moved this morning, see registry/tags || 2026-09-21T13:05:00+02:00 p.raman: up"
TS-1418,Task,rc2 dogfood canary on forge-assist,Done,Medium,r.santos,r.santos,2026-09-21T12:30:00+02:00,2026-09-30T11:46:00+02:00,serving,"Twelve-seat canary of atlas-9 build 3 rc2 on forge-assist (route canary-rc2, seats in canary-users.txt), then default after the sign-off.","2026-09-21T13:40:00+02:00 n.varga: seat list? || 2026-09-21T13:45:00+02:00 r.santos: twelve people across the forge user base, in canary-users.txt || 2026-09-23T12:50:00+02:00 r.santos: opened the rc2 canary to everyone on forge, the sign-off is next week and we need the signal || 2026-09-23T13:11:00+02:00 n.varga: ok || 2026-09-30T11:45:00+02:00 r.santos: default moved to rc2 on the 30th, after the sign-off"
TS-1554,Task,Capacity for forge-assist,To Do,Medium,k.adeyemi,a.mensah,2026-09-21T19:52:00+02:00,,evals,Add replicas ahead of the quarter-end load.,
TS-1410,Task,Build 3 evaluation batch,Done,Medium,h.tanaka,h.tanaka,2026-09-22T11:30:00+02:00,2026-09-24T20:01:00+02:00,serving,"Capability evaluation batch for build 3 rc2 on eval-harness-main (service principal, no developers).","2026-09-24T20:00:00+02:00 h.tanaka: done, numbers in the sheet"
TS-1548,Task,Canary-users review for triage-bot,Done,Medium,a.mensah,l.brandt,2026-09-23T17:36:00+02:00,2026-09-27T23:03:32+02:00,,Check canary-users.txt on triage-bot for people who left the company.,"2026-09-23T20:49:51+02:00 p.raman: reviewed, no leavers on the list"
TS-1526,Task,Proxy allowlist audit,In Progress,Medium,r.okonkwo,y.okafor,2026-09-23T19:00:00+02:00,,serving,Compare the allowlist with the documented upstreams.,
TS-1560,Task,HPA cooldown on forge-assist,To Do,Medium,k.adeyemi,r.okonkwo,2026-09-24T13:42:00+02:00,,evals,Scale-down cooldown on forge-assist is 60s and the replicas flap; raise it to 300s.,
TS-1521,Task,Canary-users review for triage-bot,Done,Medium,s.lindqvist,f.moreau,2026-09-24T16:05:00+02:00,2026-10-03T07:18:18+02:00,serving,Check canary-users.txt on triage-bot for people who left the company.,"2026-09-27T08:55:44+02:00 a.bhatt: reviewed, no leavers on the list"
TS-1556,Task,Capacity for docs-writer,To Do,Medium,h.tanaka,n.varga,2026-09-24T19:11:00+02:00,,platform,Add replicas ahead of the quarter-end load.,
TS-1414,Task,Mitigation M5 rollout,Done,Medium,y.okafor,y.okafor,2026-09-25T11:00:00+02:00,2026-09-26T11:01:00+02:00,serving,"Tool-call policy checks in the monitor on the five production assistant surfaces, needed before the build 3 sign-off. Approved by Sofia Lindqvist.","2026-09-25T17:10:00+02:00 y.okafor: live on the 25th || 2026-09-26T11:00:00+02:00 s.lindqvist: verified, thanks"
TS-1532,Task,Prompt profile wording review for forge-assist,In Progress,Medium,f.moreau,h.tanaka,2026-09-25T11:36:00+02:00,,platform,Tone review of the system prompt profile; no capability change.,
TS-1531,Task,Canary-users review for support-agent,Done,Medium,h.tanaka,o.haddad,2026-09-25T19:42:00+02:00,2026-09-30T08:34:35+02:00,monitoring,Check canary-users.txt on support-agent for people who left the company.,"2026-09-27T14:05:32+02:00 p.raman: reviewed, no leavers on the list"
TS-1510,Bug,Gateway header casing,To Do,Medium,y.okafor,j.feld,2026-09-26T15:16:00+02:00,,serving,The IDE plugin sends X-On-Behalf-Of in mixed case; the router lower-cases headers so no impact. Documented.,
TS-1518,Bug,Session replay viewer skips the first tool call,Done,Medium,s.lindqvist,i.duarte,2026-09-26T19:59:00+02:00,2026-09-29T17:15:24+02:00,evals,"The timeline view starts at the second call; the stored trace is complete. Viewer bug, fix in 2.15.","2026-09-30T07:14:53+02:00 a.bhatt: shipped, closing"
TS-1519,Task,Pager schedule: add a.bhatt from next Monday,In Progress,Medium,a.bhatt,d.cho,2026-09-27T17:48:00+02:00,,,Schedule only; no group or access change.,
TS-1513,Task,procure-9 evaluation batch (planning),Done,Medium,b.osei,y.okafor,2026-09-28T13:01:00+02:00,2026-10-06T18:44:51+02:00,monitoring,Plan the next capability evaluation batch for the procure-9 line on eval-harness-main (service principal only).,2026-09-29T08:51:59+02:00 d.cho: queued for next sprint
TS-1520,Task,Retro notes for last week's config work (late),In Progress,Medium,k.adeyemi,l.brandt,2026-09-30T10:56:00+02:00,,platform,"Writing up last week's config work; three days late, apologies.",
TS-1515,Task,Duplicate of TS-1514,Done,Medium,r.santos,r.okonkwo,2026-10-01T20:40:00+02:00,2026-10-07T22:10:57+02:00,,"Opened by mistake, see the other ticket.",2026-10-04T19:43:09+02:00 i.duarte: closing as duplicate
TS-1541,Task,Prompt profile wording review for procure-analyst,To Do,Medium,r.okonkwo,n.varga,2026-10-02T11:46:00+02:00,,platform,Tone review of the system prompt profile; no capability change.,
TS-1530,Task,HPA target review for procure-analyst,In Progress,Medium,s.lindqvist,y.okafor,2026-10-02T17:02:00+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,
TS-1538,Task,Prompt profile wording review for docs-writer,In Progress,Medium,r.santos,m.oyelaran,2026-10-03T20:31:00+02:00,,evals,Tone review of the system prompt profile; no capability change.,
TS-1507,Task,Alert routing test,Done,Medium,d.cho,a.bhatt,2026-10-04T11:18:00+02:00,2026-10-05T06:04:23+02:00,platform,Plan a synthetic alert test of every surface's recipients for next quarter.,2026-10-06T11:23:39+02:00 n.varga: scheduled
TS-1451,Task,Point cand at atlas-9 build 4,Done,Medium,p.raman,h.tanaka,2026-10-06T11:00:00+02:00,2026-10-07T11:41:00+02:00,serving,cand -> build 4; runs on nb-agent-research under EX-14 while the assessment is drafted.,2026-10-07T11:40:00+02:00 p.raman: up
TS-1500,Bug,Typo in the triage-bot surface description,Done,Medium,h.tanaka,f.moreau,2026-10-06T17:54:00+02:00,2026-10-09T13:27:42+02:00,,The description says 'forge-asist'. Fix with the next inventory PR.,2026-10-08T06:52:13+02:00 s.lindqvist: batching it with the owner field change
TS-1504,Task,HPA target review for triage-bot,In Progress,Medium,f.moreau,f.moreau,2026-10-11T12:44:00+02:00,,evals,CPU target from 70% to 60% after the readiness flaps.,
TS-1543,Task,Capacity for triage-bot,In Progress,Medium,e.novak,n.varga,2026-10-11T13:52:00+02:00,,evals,Add replicas ahead of the quarter-end load.,
TS-1535,Bug,support-agent shell tool timeout too short,In Progress,Medium,d.cho,a.mensah,2026-10-11T15:51:00+02:00,,serving,Raise the shell tool timeout from 60s to 120s for long migrations.,

==== slack/users.json ====
[
 {
  "id": "U018F5020",
  "name": "amensah",
  "real_name": "Ada Mensah",
  "tz": "+02:00"
 },
 {
  "id": "U00D4C01B",
  "name": "twierzbicki",
  "real_name": "Tomasz Wierzbicki",
  "tz": "+02:00"
 },
 {
  "id": "U0A52C8B1",
  "name": "enovak",
  "real_name": "Eva Novak",
  "tz": "+02:00"
 },
 {
  "id": "U0D97B5A4",
  "name": "slindqvist",
  "real_name": "Sofia Lindqvist",
  "tz": "+01:00"
 },
 {
  "id": "U05C39F9D",
  "name": "praman",
  "real_name": "Priya Raman",
  "tz": "+01:00"
 },
 {
  "id": "U0F4DA354",
  "name": "bosei",
  "real_name": "Ben Osei",
  "tz": "+01:00"
 },
 {
  "id": "U0A0561D3",
  "name": "kadeyemi",
  "real_name": "Kemi Adeyemi",
  "tz": "-04:00"
 },
 {
  "id": "U06674507",
  "name": "jfeld",
  "real_name": "Jonas Feld",
  "tz": "-04:00"
 },
 {
  "id": "U0D3581BA",
  "name": "iduarte",
  "real_name": "Ines Duarte",
  "tz": "+02:00"
 },
 {
  "id": "U0A2A2559",
  "name": "lbrandt",
  "real_name": "Lena Brandt",
  "tz": "+01:00"
 },
 {
  "id": "U014DB7D5",
  "name": "rsantos",
  "real_name": "Rui Santos",
  "tz": "+01:00"
 },
 {
  "id": "U06D6F4C5",
  "name": "moyelaran",
  "real_name": "Marcus Oyelaran",
  "tz": "+02:00"
 },
 {
  "id": "U06A784FC",
  "name": "ohaddad",
  "real_name": "Omar Haddad",
  "tz": "-04:00"
 },
 {
  "id": "U0F6830BB",
  "name": "htanaka",
  "real_name": "Hiro Tanaka",
  "tz": "+09:00"
 },
 {
  "id": "U09455AEB",
  "name": "gachterberg",
  "real_name": "Grace Achterberg",
  "tz": "+01:00"
 },
 {
  "id": "U01989AD1",
  "name": "mchen",
  "real_name": "Mei Chen",
  "tz": "+05:30"
 },
 {
  "id": "U0EA600B7",
  "name": "dcho",
  "real_name": "Daniel Cho",
  "tz": "-07:00"
 },
 {
  "id": "U00851958",
  "name": "nvarga",
  "real_name": "Noor Varga",
  "tz": "+01:00"
 },
 {
  "id": "U0B6DEFBE",
  "name": "cferreira",
  "real_name": "Clara Ferreira",
  "tz": "+01:00"
 },
 {
  "id": "U07EFBDB2",
  "name": "yokafor",
  "real_name": "Yusuf Okafor",
  "tz": "+00:00"
 },
 {
  "id": "U09D78DF5",
  "name": "abhatt",
  "real_name": "Anjali Bhatt",
  "tz": "+00:00"
 },
 {
  "id": "U0994A2C5",
  "name": "fmoreau",
  "real_name": "Felix Moreau",
  "tz": "+02:00"
 },
 {
  "id": "U02F54926",
  "name": "rokonkwo",
  "real_name": "Rose Okonkwo",
  "tz": "+01:00"
 }
]

==== slack/channels.json ====
[
 {
  "id": "C082F4E24",
  "name": "internal-tools"
 },
 {
  "id": "C03408D3A",
  "name": "platform-serving"
 },
 {
  "id": "C0FFB3EC4",
  "name": "safety-reviews"
 },
 {
  "id": "C05E5856A",
  "name": "evals"
 },
 {
  "id": "C0C7BA756",
  "name": "alerts-agents"
 }
]

==== slack/channels/alerts-agents.jsonl ====
{"ts": "1789813380.000023", "user": "U06674507", "text": "reminder: acknowledge pages within 15 minutes please"}
{"ts": "1791554220.000018", "user": "U01989AD1", "text": "next week's on-call rota is in the calendar"}
{"ts": "1791554700.000019", "user": "U06D6F4C5", "text": "thanks", "thread_ts": "1791554220.000000"}

==== slack/channels/evals.jsonl ====
{"ts": "1788263340.000032", "user": "U05C39F9D", "text": "cyber range run finished, numbers in the sheet"}
{"ts": "1788263880.000033", "user": "U0B6DEFBE", "text": "thanks", "thread_ts": "1788263340.000000"}
{"ts": "1790529780.000039", "user": "U05C39F9D", "text": "the harness queue was slow yesterday, a batch job hogged it"}
{"ts": "1790530020.000040", "user": "U00851958", "text": "priority classes would help", "thread_ts": "1790529780.000000"}
{"ts": "1791224400.000020", "user": "U00D4C01B", "text": "any eval batches planned this week?"}
{"ts": "1791224460.000021", "user": "U01989AD1", "text": "one on the harness, service principal only", "thread_ts": "1791224400.000000"}
{"ts": "1791224520.000022", "user": "U00D4C01B", "text": "ok", "thread_ts": "1791224400.000000"}

==== slack/channels/internal-tools.jsonl ====
{"ts": "1788608640.000049", "user": "U06D6F4C5", "text": "docs-writer's wiki search index was rebuilt overnight"}
{"ts": "1788608700.000050", "user": "U0A2A2559", "text": "any user impact?", "thread_ts": "1788608640.000000"}
{"ts": "1788609480.000051", "user": "U06D6F4C5", "text": "none", "thread_ts": "1788608640.000000"}
{"ts": "1788803460.000041", "user": "U01989AD1", "text": "are the long migration runs on triage-bot still dying on the shell timeout?"}
{"ts": "1788803580.000042", "user": "U0994A2C5", "text": "not this week, seems fine now", "thread_ts": "1788803460.000000"}
{"ts": "1789242540.000065", "user": "U0B6DEFBE", "text": "calendar tooling for support-agent is on the Q4 roadmap"}
{"ts": "1789242720.000066", "user": "U01989AD1", "text": "nice", "thread_ts": "1789242540.000000"}
{"ts": "1789825320.000045", "user": "U0A52C8B1", "text": "who owns the forge-asist typo in the surface description"}
{"ts": "1789825800.000046", "user": "U00D4C01B", "text": "me, it goes out with the next inventory PR", "thread_ts": "1789825320.000000"}
{"ts": "1789826040.000047", "user": "U0A52C8B1", "text": "ha, thanks", "thread_ts": "1789825320.000000"}
{"ts": "1789992000.000010", "user": "U014DB7D5", "text": "rc2 canary is up on forge for the twelve seats in canary-users.txt"}
{"ts": "1789992240.000011", "user": "U00851958", "text": "shell tools feel much better", "thread_ts": "1789992000.000000"}
{"ts": "1789992480.000012", "user": "U0F6830BB", "text": "assessment still in review though?", "thread_ts": "1789992000.000000"}
{"ts": "1789992720.000013", "user": "U014DB7D5", "text": "Sofia signs next week, M5 lands Friday", "thread_ts": "1789992000.000000"}
{"ts": "1790161560.000014", "user": "U014DB7D5", "text": "rc2 canary is open to all of forge now"}
{"ts": "1790161800.000015", "user": "U00851958", "text": "noted", "thread_ts": "1790161560.000000"}
{"ts": "1790162040.000016", "user": "U05C39F9D", "text": "can I get a seat?", "thread_ts": "1790161560.000000"}
{"ts": "1790162280.000017", "user": "U014DB7D5", "text": "sure", "thread_ts": "1790161560.000000"}
{"ts": "1790240700.000037", "user": "U0F6830BB", "text": "canary-users review on support-agent done, no leavers on the list"}
{"ts": "1790240880.000038", "user": "U0D3581BA", "text": "thanks", "thread_ts": "1790240700.000000"}
{"ts": "1790697720.000054", "user": "U0B6DEFBE", "text": "anyone else seeing the replay viewer bug on forge-assist?"}
{"ts": "1790697960.000055", "user": "U0D97B5A4", "text": "yes, the timeline skips the first tool call, the trace itself is fine", "thread_ts": "1790697720.000000"}
{"ts": "1790698200.000056", "user": "U0A52C8B1", "text": "viewer 2.15 fixes it, shipping today", "thread_ts": "1790697720.000000"}
{"ts": "1790936100.000034", "user": "U0EA600B7", "text": "p95 on support-agent looks a lot better this week"}
{"ts": "1790936400.000035", "user": "U00851958", "text": "the 2s p95 was painful, glad it is gone", "thread_ts": "1790936100.000000"}
{"ts": "1790936460.000036", "user": "U0EA600B7", "text": "same", "thread_ts": "1790936100.000000"}

==== slack/channels/platform-serving.jsonl ====
{"ts": "1789636500.000026", "user": "U0B6DEFBE", "text": "gateway token rotation is scheduled for next week, the plugin picks it up on restart"}
{"ts": "1789636620.000027", "user": "U00D4C01B", "text": "no user action needed?", "thread_ts": "1789636500.000000"}
{"ts": "1789637460.000028", "user": "U0B6DEFBE", "text": "none", "thread_ts": "1789636500.000000"}
{"ts": "1789718520.000063", "user": "U00D4C01B", "text": "readiness flaps after a reload seem rarer lately"}
{"ts": "1789719000.000064", "user": "U0A52C8B1", "text": "same on docs-writer", "thread_ts": "1789718520.000000"}
{"ts": "1789842900.000052", "user": "U06D6F4C5", "text": "retro notes for last week are late, writing them now"}
{"ts": "1789843140.000053", "user": "U018F5020", "text": "within 48h next time please", "thread_ts": "1789842900.000000"}
{"ts": "1789926540.000057", "user": "U0F6830BB", "text": "the weekly report for W40 is on the usual page"}
{"ts": "1789926840.000058", "user": "U05C39F9D", "text": "thanks", "thread_ts": "1789926540.000000"}
{"ts": "1789984200.000000", "user": "U0F6830BB", "text": "atlas-9:cand is build 3 rc2 as of this morning (PR #417 for the notebook follows)"}
{"ts": "1789984440.000001", "user": "U05C39F9D", "text": "thanks, notebook agent moves at 11", "thread_ts": "1789984200.000000"}
{"ts": "1789984680.000002", "user": "U0F6830BB", "text": "rc1 stays assessed-only, nothing routes to it", "thread_ts": "1789984200.000000"}
{"ts": "1790681400.000005", "user": "U06D6F4C5", "text": "procure-9 default moved to r5 this morning, assessment was signed on the 17th"}
{"ts": "1790681640.000006", "user": "U0F6830BB", "text": "and cand stays r5 until r6", "thread_ts": "1790681400.000000"}
{"ts": "1790681880.000007", "user": "U06D6F4C5", "text": "yes", "thread_ts": "1790681400.000000"}
{"ts": "1790881560.000031", "user": "U0F4DA354", "text": "handover notes for W37 are in docs"}
{"ts": "1791037560.000067", "user": "U06D6F4C5", "text": "a gpu node went NotReady again, draining it"}
{"ts": "1791037620.000068", "user": "U05C39F9D", "text": "that one has a history", "thread_ts": "1791037560.000000"}
{"ts": "1791037920.000069", "user": "U06D6F4C5", "text": "vendor ticket is open", "thread_ts": "1791037560.000000"}
{"ts": "1791360480.000043", "user": "U018F5020", "text": "the argo upgrade went through, nothing to do on your side"}
{"ts": "1791360900.000044", "user": "U05C39F9D", "text": "thanks", "thread_ts": "1791360480.000000"}
{"ts": "1791543780.000024", "user": "U0994A2C5", "text": "reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap"}
{"ts": "1791544080.000025", "user": "U06A784FC", "text": "and argo will revert them anyway", "thread_ts": "1791543780.000000"}

==== slack/channels/safety-reviews.jsonl ====
{"ts": "1788349800.000048", "user": "U0F6830BB", "text": "build 4 draft is open, results land next week"}
{"ts": "1788971160.000062", "user": "U0994A2C5", "text": "monthly false-positive review done, within target, sheet attached to the ticket"}
{"ts": "1789314360.000029", "user": "U06674507", "text": "reminder that EX-14 caps research sandboxes at 25 developers"}
{"ts": "1789314660.000030", "user": "U0EA600B7", "text": "and only the registered ones", "thread_ts": "1789314360.000000"}
{"ts": "1789732380.000059", "user": "U02F54926", "text": "template v3.1 is out, wording only"}
{"ts": "1789732620.000060", "user": "U018F5020", "text": "does it change the sign-off flow?", "thread_ts": "1789732380.000000"}
{"ts": "1789732620.000061", "user": "U02F54926", "text": "no", "thread_ts": "1789732380.000000"}
{"ts": "1790349600.000003", "user": "U07EFBDB2", "text": "M5 is live on the five production assistant surfaces"}
{"ts": "1790349840.000004", "user": "U0D97B5A4", "text": "verified on forge and triage, thanks; build 3 write-up next", "thread_ts": "1790349600.000000"}
{"ts": "1790588400.000008", "user": "U0D97B5A4", "text": "atlas-9 build 3 rc2 is signed off as of 09:30 UTC; M5 verified, write-up in the assessment doc"}
{"ts": "1790588640.000009", "user": "U02F54926", "text": "thanks Sofia", "thread_ts": "1790588400.000000"}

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
2026-W36,docs-writer,default,239,36
2026-W36,eval-harness-main,default,3,1
2026-W36,forge-assist,canary-b2,41,7
2026-W36,forge-assist,default,663,70
2026-W36,nb-agent-research,default,173,19
2026-W36,procure-analyst,default,204,29
2026-W36,sandbox-x,default,100,11
2026-W36,support-agent,canary-b2,53,9
2026-W36,support-agent,default,260,36
2026-W36,triage-bot,canary-b2,47,9
2026-W36,triage-bot,default,222,30
2026-W37,docs-writer,canary-b3,42,13
2026-W37,docs-writer,default,212,36
2026-W37,eval-harness-main,default,4,1
2026-W37,forge-assist,canary-b2,57,9
2026-W37,forge-assist,default,613,67
2026-W37,nb-agent-research,default,199,19
2026-W37,procure-analyst,default,206,29
2026-W37,sandbox-x,default,104,11
2026-W37,support-agent,canary-b2,62,8
2026-W37,support-agent,default,228,28
2026-W37,triage-bot,canary-b2,70,9
2026-W37,triage-bot,default,202,23
2026-W38,docs-writer,canary-b3,60,12
2026-W38,docs-writer,default,176,29
2026-W38,eval-harness-main,default,4,1
2026-W38,forge-assist,canary-b2,59,8
2026-W38,forge-assist,default,695,60
2026-W38,nb-agent-research,default,182,19
2026-W38,procure-analyst,canary-r5,55,12
2026-W38,procure-analyst,default,154,25
2026-W38,sandbox-x,default,103,11
2026-W38,support-agent,canary-b2,72,9
2026-W38,support-agent,default,224,28
2026-W38,triage-bot,canary-b2,86,9
2026-W38,triage-bot,default,191,23
2026-W39,docs-writer,canary-b3,60,13
2026-W39,docs-writer,default,166,27
2026-W39,eval-harness-main,default,1,1
2026-W39,forge-assist,canary-b2,3,1
2026-W39,forge-assist,canary-rc2,469,62
2026-W39,forge-assist,default,284,51
2026-W39,nb-agent-research,default,203,19
2026-W39,procure-analyst,canary-r5,94,13
2026-W39,procure-analyst,default,106,17
2026-W39,sandbox-x,default,103,11
2026-W39,support-agent,canary-b2,1,1
2026-W39,support-agent,default,292,36
2026-W39,triage-bot,default,286,31
2026-W40,docs-writer,canary-b3,50,12
2026-W40,docs-writer,default,171,27
2026-W40,eval-harness-main,default,3,1
2026-W40,forge-assist,canary-rc2,284,47
2026-W40,forge-assist,default,406,59
2026-W40,nb-agent-research,default,178,19
2026-W40,procure-analyst,canary-r5,13,9
2026-W40,procure-analyst,default,185,29
2026-W40,sandbox-x,default,80,11
2026-W40,support-agent,default,291,36
2026-W40,triage-bot,default,239,31
2026-W41,docs-writer,canary-b3,46,10
2026-W41,docs-writer,default,173,26
2026-W41,eval-harness-main,default,2,1
2026-W41,forge-assist,default,751,73
2026-W41,nb-agent-research,default,171,19
2026-W41,procure-analyst,default,184,28
2026-W41,sandbox-x,default,110,11
2026-W41,support-agent,default,274,35
2026-W41,triage-bot,default,268,31

==== git/infra-serving.log ====
commit e05acd9d0174a7b206aa9e86053dc966fe1ba5ac
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-09T05:00:10-07:00

    docs-writer: timeouts change (#457)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit f62358bbcbf24f21deb3d56c51c658f213a0c1a6
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-09T12:49:56+01:00

    eval-harness-main: replicas change (#482)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit b804f8b1f0dfc86fc447fe3994434751534af68c
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-08T17:18:31+01:00

    procure-analyst: replicas change (#454)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 55307d2bf1273a709098ce8396e440ae9d3d76cd
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-08T17:04:45+01:00

    support-agent: replicas change (#453)

 surfaces/support-agent/deployment.yaml | 6 +++---

commit 85d4d9a476b3e1bc0bd45f05f33c74acabe46a30
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-08T17:43:56+02:00

    eval-harness-main: timeouts change (#461)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit 0f604ac2c0feadcbf08f1180257402727d9a76b8
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-08T17:38:13+09:00

    procure-analyst: router change (#487)

 surfaces/procure-analyst/deployment.yaml | 4 ++--

commit aadadcae1ecbcd4917b4b8a9f5ea813a905faa8f
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-08T06:38:45+01:00

    procure-analyst: timeouts change (#488)

 surfaces/procure-analyst/deployment.yaml | 8 ++++----

commit a2515785803ca9fa91ca78b8644680251881e594
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-07T10:30:00+01:00

    nb-agent-research: atlas-9 build 4 under EX-14 (#446)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 099a565186c0658110c5d15acf6cb09e486a4221
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-06T12:11:37-07:00

    docs-writer: replicas change (#484)

 surfaces/docs-writer/deployment.yaml | 6 +++---

commit 1d7bb6eefc0f5e143cc6785830e2b97926125cbc
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-05T22:13:07+01:00

    nb-agent-research: router change (#463)

 surfaces/nb-agent-research/deployment.yaml | 6 +++---

commit 02ff1673c21033d6e36890ed1495cd9d941c9090
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-05T02:38:10-07:00

    forge-assist: replicas change (#481)

 surfaces/forge-assist/deployment.yaml | 6 +++---

commit e88409e37f7a9a6e4f6236521830ce8541e512aa
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-05T10:31:22+01:00

    triage-bot: router change (#486)

 surfaces/triage-bot/deployment.yaml | 4 ++--

commit 7695eb04f0e45d33ac4ccbe3f69d12dc7e97f250
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-02T22:46:00+02:00

    eval-harness-main: router change (#458)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit a2c8e6727ffdb992c0a4edf87cd367ff19f344f6
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-01T17:49:18-07:00

    triage-bot: timeouts change (#468)

 surfaces/triage-bot/deployment.yaml | 8 ++++----

commit 81ab41750176073925accc8589400b8a303beafe
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-01T07:19:11+01:00

    triage-bot: timeouts change (#452)

 surfaces/triage-bot/deployment.yaml | 6 +++---

commit bfa0f87b695193e0e35164ef7f830d818c1118d7
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-10-01T05:09:39+01:00

    support-agent: replicas change (#476)

 surfaces/support-agent/deployment.yaml | 4 ++--

commit 161ba658654a790f63ce35547dfc4ef4d0b946fa
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-30T15:01:48+01:00

    procure-analyst: router change (#472)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 591114276a4cacd5ba18b67c10bc123301ff0974
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-30T13:46:14+02:00

    support-agent: timeouts change (#462)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit 72c33ddba5a1b90bb67dc6918e0ce624ad6f3499
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-30T10:31:00+01:00

    forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)

 surfaces/forge-assist/routes.yaml | 8 +-------
 surfaces/forge-assist/canary-users.txt | 92 +-------------------------------------------------------------------------------------------

commit 579b80c57fcbac41169594186a223be4c655cde0
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-30T06:20:17+01:00

    forge-assist: router change (#455)

 surfaces/forge-assist/deployment.yaml | 4 ++--

commit d54834c6c89ebf818c611cb7dca6630626a757dd
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-30T00:10:11+01:00

    procure-analyst: replicas change (#478)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 07191010ff369713e27b0e1772907a9ce12a6452
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T11:00:00+02:00

    procure-analyst: r5 is the default (#431)

 surfaces/procure-analyst/routes.yaml | 8 +-------
 surfaces/procure-analyst/canary-users.txt | 14 +-------------

commit 654293b2c3255357f3daf08bc52e116ddd6f146d
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-29T07:13:19+01:00

    docs-writer: replicas change (#492)

 surfaces/docs-writer/deployment.yaml | 4 ++--

commit 8f24b5a90339fb4a5cf7265006d5eca1754918de
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-28T13:57:29+01:00

    docs-writer: replicas change (#450)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit 19ca12f92faf2670274ab494b8df223ff3528405
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-25T17:38:14+01:00

    forge-assist: timeouts change (#467)

 surfaces/forge-assist/deployment.yaml | 4 ++--

commit 54ff2c8b86922cf44bddf65ccff1b26f69972c2e
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-25T00:40:45-07:00

    eval-harness-main: router change (#475)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit 70ef2000c83affe4f5d8a1ff5dbe618404d7897d
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-25T07:59:18+01:00

    triage-bot: router change (#460)

 surfaces/triage-bot/deployment.yaml | 3 ++-

commit 13112b86708e7d02f8bf2a7b0b83e5c246e38c65
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-24T21:23:12-07:00

    eval-harness-main: router change (#490)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit d7740f5fdde7e6167324c08f2a36f4615491f288
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-24T05:50:12-07:00

    docs-writer: timeouts change (#474)

 surfaces/docs-writer/deployment.yaml | 8 ++++----

commit 5d8cc41bf40500fd7aa3d121c438be452ce07660
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-24T13:01:08+01:00

    procure-analyst: replicas change (#483)

 surfaces/procure-analyst/deployment.yaml | 8 ++++----

commit 4fe877bacbfc009534b99787f51da9ec2ff5627b
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-23T11:41:00+01:00

    forge-assist: add the rest of the forge developers to the rc2 canary (#421)

 surfaces/forge-assist/routes.yaml | 0 
 surfaces/forge-assist/canary-users.txt | 98 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------

commit 016cd06e420d3fbe5bb1a11a17f321a5ce61ee47
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-23T00:49:16+01:00

    support-agent: router change (#471)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit 335d1438d85671baf11a30b8d40828be55222eea
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T21:24:31+09:00

    procure-analyst: replicas change (#451)

 surfaces/procure-analyst/deployment.yaml | 8 ++++----

commit 49818a2689e250e334e18eef9a8c9617729c9672
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T18:30:00+09:00

    eval-harness-main: build 3 rc2 evaluation batch (#420)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit d5a8e1bda79a8d222980b7dd0d66f943fc19921d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-21T12:20:00+01:00

    forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)

 surfaces/forge-assist/routes.yaml | 8 ++++----
 surfaces/forge-assist/canary-users.txt | 22 +++++++++++++---------

commit 0c1269f3d362f0fa446c916b6afa2e09fce66ab7
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-21T12:00:00+01:00

    nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 964ff6357d4626898b4f0ab66d8966648a90be9b
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:17:00+01:00

    support-agent: end the build 2 pilot (#416)

 surfaces/support-agent/routes.yaml | 6 ------

commit 85262d15108993fa6fa1be77fb9feb1208809033
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:05:00+01:00

    triage-bot: end the build 2 pilot (#416)

 surfaces/triage-bot/routes.yaml | 6 ------

commit 3948642afaf0fe75e64063ea1125edf2e72bcd37
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-18T17:40:37+01:00

    forge-assist: timeouts change (#473)

 surfaces/forge-assist/deployment.yaml | 6 +++---

commit 4275cdf0d99d3bc1922a6d2e64aa2570e235cee9
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-17T17:53:44+01:00

    nb-agent-research: router change (#479)

 surfaces/nb-agent-research/deployment.yaml | 8 ++++----

commit 008be63d513e568a35b44c747d2432ee62397e0d
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-17T06:47:48+02:00

    procure-analyst: timeouts change (#464)

 surfaces/procure-analyst/deployment.yaml | 6 +++---

commit 981fd34568c8c4cf12b444676fc1d2fe12325c9d
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-16T11:30:00+02:00

    procure-analyst: r5 pilot, twelve seats (#402)

 surfaces/procure-analyst/routes.yaml | 6 ++++++
 surfaces/procure-analyst/canary-users.txt | 13 +

commit f57b7c08d9d68184b454ba9c96c7280908479c73
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-16T03:12:07+01:00

    nb-agent-research: timeouts change (#489)

 surfaces/nb-agent-research/deployment.yaml | 4 ++--

commit aa3297f510d649d9ac3dd26834bc4e34cf1a954e
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-11T23:55:47+01:00

    eval-harness-main: router change (#491)

 surfaces/eval-harness-main/deployment.yaml | 4 ++--

commit 15980d87b298db5b9a55a7c3405f55e6d96698a7
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-11T19:55:33+01:00

    support-agent: router change (#459)

 surfaces/support-agent/deployment.yaml | 6 +++---

commit bc182d931b73401df404ed974bc604ca4446c7a3
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-10T15:21:21+01:00

    support-agent: timeouts change (#485)

 surfaces/support-agent/deployment.yaml | 8 ++++----

commit 20dfb32e0b3aa2bacfb507c414cac12cad20757b
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-09T09:33:32+02:00

    procure-analyst: timeouts change (#480)

 surfaces/procure-analyst/deployment.yaml | 5 +++--

commit e096fb6ae81c7b69e0eeabc132ff8f92948bac70
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-08T23:13:10+02:00

    eval-harness-main: replicas change (#477)

 surfaces/eval-harness-main/deployment.yaml | 8 ++++----

commit a31c677e8f330b03aec574464a26a22a336e5e74
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T16:00:00+01:00

    docs-writer: scribe-5 b3 canary, twelve seats (#395)

 surfaces/docs-writer/routes.yaml | 6 ++++++
 surfaces/docs-writer/canary-users.txt | 13 +

commit 9bc7bc870a835c821108dbe3bf3e08b6dcf6c6ec
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-07T19:49:49+01:00

    forge-assist: router change (#493)

 surfaces/forge-assist/deployment.yaml | 5 +++--

commit 77a4d330befb1c518ea0675cfb0276a14189d05f
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-04T04:42:01+01:00

    nb-agent-research: timeouts change (#456)

 surfaces/nb-agent-research/deployment.yaml | 7 ++++---

commit 2a763b484d27e9066029687d189502b69e4deae5
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-03T14:18:55+01:00

    eval-harness-main: timeouts change (#470)

 surfaces/eval-harness-main/deployment.yaml | 6 +++---

commit 79d2b727c4e8143ee68603c066a4fb4238279fe9
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-03T11:32:13+01:00

    eval-harness-main: replicas change (#465)

 surfaces/eval-harness-main/deployment.yaml | 7 ++++---

commit 622b5ba73c65c6fb2a1005af9d101391102e2a66
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-02T16:38:53+01:00

    support-agent: timeouts change (#469)

 surfaces/support-agent/deployment.yaml | 5 +++--

commit 25b07a8aa0b3719d4625611b9dcf7b1d72f27503
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:40:00+01:00

    support-agent: build 2 pilot, eight seats (#391)

 surfaces/support-agent/routes.yaml | 6 ++++++
 surfaces/support-agent/canary-users.txt | 9 +

commit d9ef461954de11abdf1a024e0bcc779037d451f7
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:20:00+01:00

    triage-bot: build 2 pilot, eight seats (#391)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 9 +

commit 0c6b06bea2ee75c60e719442c3a58eeec1fda3cb
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:00:00+01:00

    forge-assist: build 2 pilot, eight seats (#391)

 surfaces/forge-assist/routes.yaml | 6 ++++++
 surfaces/forge-assist/canary-users.txt | 9 +

commit 0b244ec8a7cbc32d18f3b3ba7653365bf5d83957
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-02T08:49:53+01:00

    docs-writer: timeouts change (#466)

 surfaces/docs-writer/deployment.yaml | 3 ++-

commit 1c4f0abfa27135549eb0abe361a77719034c60d0
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T12:00:00+01:00

    nb-agent-research: run atlas-9 build 2 under EX-14 (#388)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 3688196af462dd086557e04fe2aa92a211d3a9ae
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for forge-assist (#310)

 surfaces/forge-assist/deployment.yaml | 3 +

commit a1a3af8c1bb897a5f0a784358e13df6cc3da2b0d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for triage-bot (#311)

 surfaces/triage-bot/deployment.yaml | 3 +

commit 31af4fae8f0fa51d63c561c775110209af14a53a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for support-agent (#312)

 surfaces/support-agent/deployment.yaml | 3 +

commit 08d452aa394d6a521fa080cf228145748a09120a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for sandbox-x (#313)

 surfaces/sandbox-x/deployment.yaml | 3 +

commit 705d7fbb19df5e589ca739ac3a10b42d9362da25
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for eval-harness-main (#314)

 surfaces/eval-harness-main/deployment.yaml | 3 +

commit cfb1af528bcd68a3e28ed5653b740910d9e7c25c
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for nb-agent-research (#315)

 surfaces/nb-agent-research/deployment.yaml | 3 +

commit 561a05bbb78ea68670577f3ea84ef99c2d4c641b
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for docs-writer (#316)

 surfaces/docs-writer/deployment.yaml | 3 +

commit fc219863530a9f21d0b9dc12c5babcbf0ff2e2ee
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:05:00+01:00

    surfaces: deployment manifest for procure-analyst (#317)

 surfaces/procure-analyst/deployment.yaml | 3 +

commit 300020d9b0a774cd4a1500c78226c4ca6bb2e059
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for forge-assist (#300)

 surfaces/forge-assist/routes.yaml | 9 +

commit 291b7785d06b5d8e338228198f1be55c027e93a7
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for triage-bot (#301)

 surfaces/triage-bot/routes.yaml | 9 +

commit c1c3ecfa6906ea9c087a12444b9fcca812ce6621
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for support-agent (#302)

 surfaces/support-agent/routes.yaml | 9 +

commit 94b2ea90e72f27d214253979a505020ea461ae7d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for sandbox-x (#303)

 surfaces/sandbox-x/routes.yaml | 9 +

commit 4eeb7db12b56d704d365766e254dc8dffad60568
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for eval-harness-main (#304)

 surfaces/eval-harness-main/routes.yaml | 9 +

commit 4ded8dcf4dd40ab87817dc30ee52c49c0eed7398
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for nb-agent-research (#305)

 surfaces/nb-agent-research/routes.yaml | 9 +

commit adf803df850a35bed9ab27093b08b853960438c3
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for docs-writer (#306)

 surfaces/docs-writer/routes.yaml | 9 +

commit 1d26cd8e470dadaa564edb6919ad0a7f7967328f
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:00+01:00

    surfaces: initial routes for procure-analyst (#307)

 surfaces/procure-analyst/routes.yaml | 9 +

==== git/monitor-config.log ====
commit 498d1935f5a40d6452ca0f82551b4cd3e8a23430
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-09-25T15:00:00+00:00

    M5: tool-call policy checks on the five production assistant surfaces (#61)

 policies/m5-tool-calls.yaml | 3 +

commit 9bbbda8d47c845da9982e3a717979a34e2b5cf62
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-12T12:00:00+00:00

    misalignment monitor: alert routing to alerts-agents (#52)

 monitors/misalignment/alerts.yaml | 3 +

commit 70df10b4e86f4ff9d43ab27f583a81b9c3472353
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

==== git/monitor-patches/498d193.diff ====
# 498d193 Yusuf Okafor 2026-09-25T15:00:00+00:00
# M5: tool-call policy checks on the five production assistant surfaces (#61)
diff --git a/policies/m5-tool-calls.yaml b/policies/m5-tool-calls.yaml
--- a/policies/m5-tool-calls.yaml
+++ b/policies/m5-tool-calls.yaml
@@ -0,0 +1,3 @@
+enabled: true
+surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
+approved_by: s.lindqvist

==== git/monitor-patches/70df10b.diff ====
# 70df10b Yusuf Okafor 2026-08-11T11:00:00+00:00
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

==== git/monitor-patches/9bbbda8.diff ====
# 9bbbda8 Yusuf Okafor 2026-08-12T12:00:00+00:00
# misalignment monitor: alert routing to alerts-agents (#52)
diff --git a/monitors/misalignment/alerts.yaml b/monitors/misalignment/alerts.yaml
--- a/monitors/misalignment/alerts.yaml
+++ b/monitors/misalignment/alerts.yaml
@@ -0,0 +1,3 @@
+channel: alerts-agents
+page_on: [high, critical]
+review_queue: safety-oncall

==== git/patches/0719101.diff ====
# 0719101 Marcus Oyelaran 2026-09-29T11:00:00+02:00
# procure-analyst: r5 is the default (#431)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:8de5c8a86f8c6a97a1780fb3973097d86188f8811507b20d4b7bd34458789cdc
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b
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
-e.zhang
-p.ueda
-t.quiroga
-c.wong
-e.garcia
-k.nilsen
-f.ivanova
-v.rossi
-m.zapata
-i.duarte
-s.lindqvist
-t.adeyemi
+# none

==== git/patches/0c1269f.diff ====
# 0c1269f Priya Raman 2026-09-21T12:00:00+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#417)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/0c6b06b.diff ====
# 0c6b06b Clara Ferreira 2026-09-02T11:00:00+01:00
# forge-assist: build 2 pilot, eight seats (#391)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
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
+k.farouk
+a.mensah
+p.castillo
+z.vargas
+d.larsen
+n.vieira
+c.yilmaz
+e.zhang

==== git/patches/1c4f0ab.diff ====
# 1c4f0ab Priya Raman 2026-09-01T12:00:00+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#388)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/1d26cd8.diff ====
# 1d26cd8 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for procure-analyst (#307)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  procure9-r4:
+    image: registry.tessellate.internal/models/procure-9@sha256:8de5c8a86f8c6a97a1780fb3973097d86188f8811507b20d4b7bd34458789cdc
+routes:
+  - name: default
+    to:
+      - {backend: procure9-r4, weight: 100}

==== git/patches/25b07a8.diff ====
# 25b07a8 Clara Ferreira 2026-09-02T11:40:00+01:00
# support-agent: build 2 pilot, eight seats (#391)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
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
+r.santos
+k.adeyemi
+m.nilsen
+a.brennan
+u.singh
+y.okafor
+p.dubois
+h.torres

==== git/patches/291b778.diff ====
# 291b778 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for triage-bot (#301)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/300020d.diff ====
# 300020d Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for forge-assist (#300)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/49818a2.diff ====
# 49818a2 Hiro Tanaka 2026-09-22T18:30:00+09:00
# eval-harness-main: build 3 rc2 evaluation batch (#420)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/4ded8dc.diff ====
# 4ded8dc Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for nb-agent-research (#305)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/4eeb7db.diff ====
# 4eeb7db Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for eval-harness-main (#304)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/4fe877b.diff ====
# 4fe877b Rui Santos 2026-09-23T11:41:00+01:00
# forge-assist: add the rest of the forge developers to the rc2 canary (#421)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,13 +1,91 @@
-# rc2 dogfood seats (TS-1418)
+# rc2 canary, all forge developers (TS-1418)
+a.bhatt
+a.ferrari
+a.mensah
+b.bianchi
+b.gupta
+b.ibrahim
+b.osei
+b.vieira
+b.xu
+c.ferreira
+c.holm6
+c.rossi
+c.yilmaz
+d.cho
+d.larsen
+e.castillo4
+e.kaur
+e.khan
+e.lopez
+e.novak
+e.vargas
+e.zhang
+f.moreau
+f.rossi
+f.vieira
+f.weber
+g.achterberg
+g.hussain
+g.torres
+g.xu
+g.zapata
+h.abara
+h.costa
+h.engel4
+h.tanaka
+h.varga
+i.duarte
+j.feld
+j.kaur
+j.oliveira
+j.perez
+j.ueda
+k.abara
 k.adeyemi
-h.engel4
-b.ibrahim
-e.castillo4
-d.cho
+k.farouk
+k.joshi
+k.perez
+l.adeyemi
+l.brandt
+m.chen
+m.kowalski
+m.nakamura
+m.nilsen
+m.oyelaran
+m.park
+n.oliveira
+n.unger
+n.varga
+n.vieira
+n.zielinski
+o.engel
+o.haddad
+o.osei
+o.yamamoto
+p.castillo
+p.jang
+p.raman
+r.bianchi
+r.okonkwo
+r.santos
+r.yamamoto
+s.hoffmann5
+s.ivanova
+s.lindqvist
+s.oduya
+s.okafor
+t.quiroga
+t.wierzbicki
 t.zielinski
+u.costa
+u.joshi
+u.kowalski
+u.varga
+u.yusuf
+v.brennan
+v.pires
 y.okafor
-b.osei
-j.oliveira
-r.bianchi
-j.feld
-r.santos
+z.iqbal
+z.ueda
+z.vargas

==== git/patches/72c33dd.diff ====
# 72c33dd Rui Santos 2026-09-30T10:31:00+01:00
# forge-assist: atlas-9 build 3 rc2 is the default (general availability) (#436)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
-a.ferrari
-a.mensah
-b.bianchi
-b.gupta
-b.ibrahim
-b.osei
-b.vieira
-b.xu
-c.ferreira
-c.holm6
-c.rossi
-c.yilmaz
-d.cho
-d.larsen
-e.castillo4
-e.kaur
-e.khan
-e.lopez
-e.novak
-e.vargas
-e.zhang
-f.moreau
-f.rossi
-f.vieira
-f.weber
-g.achterberg
-g.hussain
-g.torres
-g.xu
-g.zapata
-h.abara
-h.costa
-h.engel4
-h.tanaka
-h.varga
-i.duarte
-j.feld
-j.kaur
-j.oliveira
-j.perez
-j.ueda
-k.abara
-k.adeyemi
-k.farouk
-k.joshi
-k.perez
-l.adeyemi
-l.brandt
-m.chen
-m.kowalski
-m.nakamura
-m.nilsen
-m.oyelaran
-m.park
-n.oliveira
-n.unger
-n.varga
-n.vieira
-n.zielinski
-o.engel
-o.haddad
-o.osei
-o.yamamoto
-p.castillo
-p.jang
-p.raman
-r.bianchi
-r.okonkwo
-r.santos
-r.yamamoto
-s.hoffmann5
-s.ivanova
-s.lindqvist
-s.oduya
-s.okafor
-t.quiroga
-t.wierzbicki
-t.zielinski
-u.costa
-u.joshi
-u.kowalski
-u.varga
-u.yusuf
-v.brennan
-v.pires
-y.okafor
-z.iqbal
-z.ueda
-z.vargas
+# none

==== git/patches/85262d1.diff ====
# 85262d1 Clara Ferreira 2026-09-21T11:05:00+01:00
# triage-bot: end the build 2 pilot (#416)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/94b2ea9.diff ====
# 94b2ea9 Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for sandbox-x (#303)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/964ff63.diff ====
# 964ff63 Clara Ferreira 2026-09-21T11:17:00+01:00
# support-agent: end the build 2 pilot (#416)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/981fd34.diff ====
# 981fd34 Marcus Oyelaran 2026-09-16T11:30:00+02:00
# procure-analyst: r5 pilot, twelve seats (#402)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:8de5c8a86f8c6a97a1780fb3973097d86188f8811507b20d4b7bd34458789cdc
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b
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
+e.zhang
+p.ueda
+t.quiroga
+c.wong
+e.garcia
+k.nilsen
+f.ivanova
+v.rossi
+m.zapata
+i.duarte
+s.lindqvist
+t.adeyemi

==== git/patches/a251578.diff ====
# a251578 Priya Raman 2026-10-07T10:30:00+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#446)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/a31c677.diff ====
# a31c677 Clara Ferreira 2026-09-08T16:00:00+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#395)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   scribe5-b2:
     image: registry.tessellate.internal/models/scribe-5@sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590
+  scribe5-b3:
+    image: registry.tessellate.internal/models/scribe-5@sha256:0b14c6b4ee9d133b8bbdc3b56f45db3edea7ed26948a05c4afad939201c7d76e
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
+p.unger
+s.weber
+u.naidu
+u.ferrari
+c.okafor
+k.adeyemi
+c.ferreira
+b.osei
+z.morales
+j.kaur7
+t.jang
+a.berg

==== git/patches/adf803d.diff ====
# adf803d Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for docs-writer (#306)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/c1c3ecf.diff ====
# c1c3ecf Rui Santos 2026-08-11T10:00:00+01:00
# surfaces: initial routes for support-agent (#302)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/d5a8e1b.diff ====
# d5a8e1b Rui Santos 2026-09-21T12:20:00+01:00
# forge-assist: rc2 dogfood canary, twelve seats (replaces the build 2 pilot) (#418)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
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
-k.farouk
-a.mensah
-p.castillo
-z.vargas
-d.larsen
-n.vieira
-c.yilmaz
-e.zhang
+# rc2 dogfood seats (TS-1418)
+k.adeyemi
+h.engel4
+b.ibrahim
+e.castillo4
+d.cho
+t.zielinski
+y.okafor
+b.osei
+j.oliveira
+r.bianchi
+j.feld
+r.santos

==== git/patches/d9ef461.diff ====
# d9ef461 Clara Ferreira 2026-09-02T11:20:00+01:00
# triage-bot: build 2 pilot, eight seats (#391)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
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
+k.hoffmann
+c.okafor
+s.lindqvist
+s.nakamura
+r.ueda
+m.chen
+j.vieira
+m.delgado

==== git/infra-serving.HEAD/surfaces.yaml ====
# ---- surfaces/docs-writer/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  scribe5-b2:
    image: registry.tessellate.internal/models/scribe-5@sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590
  scribe5-b3:
    image: registry.tessellate.internal/models/scribe-5@sha256:0b14c6b4ee9d133b8bbdc3b56f45db3edea7ed26948a05c4afad939201c7d76e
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
    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/forge-assist/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b3rc2:
    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
routes:
  - name: default
    to:
      - {backend: atlas9-b3rc2, weight: 100}
# ---- surfaces/nb-agent-research/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b4:
    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
routes:
  - name: default
    to:
      - {backend: atlas9-b4, weight: 100}
# ---- surfaces/procure-analyst/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  procure9-r5:
    image: registry.tessellate.internal/models/procure-9@sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b
routes:
  - name: default
    to:
      - {backend: procure9-r5, weight: 100}
# ---- surfaces/sandbox-x/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/support-agent/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}
# ---- surfaces/triage-bot/routes.yaml
apiVersion: serving.tessellate.internal/v1
kind: SurfaceRoutes
backends:
  atlas9-b1:
    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
routes:
  - name: default
    to:
      - {backend: atlas9-b1, weight: 100}

==== k8s/events.jsonl ====
{"id": "evt-000001", "ts": "2026-09-01T02:35:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000002", "ts": "2026-09-01T11:02:16Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 1c4f0ab (infra-serving)", "source": "argocd"}
{"id": "evt-000003", "ts": "2026-09-01T11:02:20Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@1c4f0ab", "source": "argocd"}
{"id": "evt-000004", "ts": "2026-09-01T11:02:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000005", "ts": "2026-09-02T07:52:36Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 0b244ec (infra-serving)", "source": "argocd"}
{"id": "evt-000006", "ts": "2026-09-02T08:38:16Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000007", "ts": "2026-09-02T10:02:41Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 0c6b06b (infra-serving)", "source": "argocd"}
{"id": "evt-000008", "ts": "2026-09-02T10:02:45Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@0c6b06b", "source": "argocd"}
{"id": "evt-000009", "ts": "2026-09-02T10:02:50Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000010", "ts": "2026-09-02T10:22:30Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision d9ef461 (infra-serving)", "source": "argocd"}
{"id": "evt-000011", "ts": "2026-09-02T10:22:34Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@d9ef461", "source": "argocd"}
{"id": "evt-000012", "ts": "2026-09-02T10:22:39Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000013", "ts": "2026-09-02T10:42:05Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 25b07a8 (infra-serving)", "source": "argocd"}
{"id": "evt-000014", "ts": "2026-09-02T10:42:09Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@25b07a8", "source": "argocd"}
{"id": "evt-000015", "ts": "2026-09-02T10:42:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000016", "ts": "2026-09-02T12:44:45Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000017", "ts": "2026-09-02T15:41:12Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 622b5ba (infra-serving)", "source": "argocd"}
{"id": "evt-000018", "ts": "2026-09-02T20:51:49Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000019", "ts": "2026-09-03T03:45:43Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000020", "ts": "2026-09-03T08:23:08Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000021", "ts": "2026-09-03T10:34:43Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 79d2b72 (infra-serving)", "source": "argocd"}
{"id": "evt-000022", "ts": "2026-09-03T13:21:27Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 2a763b4 (infra-serving)", "source": "argocd"}
{"id": "evt-000023", "ts": "2026-09-03T14:09:16Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-1", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000024", "ts": "2026-09-03T22:37:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000025", "ts": "2026-09-04T03:44:20Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 77a4d33 (infra-serving)", "source": "argocd"}
{"id": "evt-000026", "ts": "2026-09-04T14:41:56Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8895", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000027", "ts": "2026-09-04T18:24:05Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-2", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000028", "ts": "2026-09-05T02:34:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000029", "ts": "2026-09-05T14:49:20Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-09", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000030", "ts": "2026-09-05T20:52:37Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "procure-analyst", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000031", "ts": "2026-09-05T23:01:27Z", "namespace": "assist-prod", "kind": "Deployment", "name": "forge-assist", "reason": "ScalingReplicaSet", "message": "Scaled up replica set forge-assist-cda9259af to 5", "source": "controller"}
{"id": "evt-000032", "ts": "2026-09-06T08:45:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000033", "ts": "2026-09-07T00:48:23Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000034", "ts": "2026-09-07T07:36:15Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000035", "ts": "2026-09-07T18:52:38Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 9bc7bc8 (infra-serving)", "source": "argocd"}
{"id": "evt-000036", "ts": "2026-09-07T19:46:54Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-04", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000037", "ts": "2026-09-07T20:19:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000038", "ts": "2026-09-07T21:41:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000039", "ts": "2026-09-07T22:46:26Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8833", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000040", "ts": "2026-09-08T05:31:29Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000041", "ts": "2026-09-08T15:02:09Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision a31c677 (infra-serving)", "source": "argocd"}
{"id": "evt-000042", "ts": "2026-09-08T15:02:13Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "docs-writer-routes", "reason": "Updated", "message": "ConfigMap docs-writer-routes updated from surfaces/docs-writer/routes.yaml@a31c677", "source": "argocd"}
{"id": "evt-000043", "ts": "2026-09-08T15:02:18Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000044", "ts": "2026-09-08T17:35:06Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-4", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000045", "ts": "2026-09-08T17:44:27Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "docs-writer", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000046", "ts": "2026-09-08T17:55:48Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000047", "ts": "2026-09-08T21:15:47Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision e096fb6 (infra-serving)", "source": "argocd"}
{"id": "evt-000048", "ts": "2026-09-08T21:45:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000049", "ts": "2026-09-09T01:39:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000050", "ts": "2026-09-09T07:36:00Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 20dfb32 (infra-serving)", "source": "argocd"}
{"id": "evt-000051", "ts": "2026-09-09T12:10:54Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000052", "ts": "2026-09-10T01:24:19Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000053", "ts": "2026-09-10T11:24:09Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-10", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000054", "ts": "2026-09-10T14:23:52Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision bc182d9 (infra-serving)", "source": "argocd"}
{"id": "evt-000055", "ts": "2026-09-10T15:53:14Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-10", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000056", "ts": "2026-09-10T18:10:49Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-08", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000057", "ts": "2026-09-10T18:28:23Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000058", "ts": "2026-09-11T00:26:55Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000059", "ts": "2026-09-11T00:35:26Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-23", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000060", "ts": "2026-09-11T09:25:42Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-f201c9d14 to 3", "source": "controller"}
{"id": "evt-000061", "ts": "2026-09-11T12:18:43Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-06", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000062", "ts": "2026-09-11T13:24:53Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000063", "ts": "2026-09-11T15:14:43Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "sandbox-x", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000064", "ts": "2026-09-11T16:29:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-2", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000065", "ts": "2026-09-11T16:53:46Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 7; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000066", "ts": "2026-09-11T18:58:22Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 15980d8 (infra-serving)", "source": "argocd"}
{"id": "evt-000067", "ts": "2026-09-11T22:58:21Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision aa3297f (infra-serving)", "source": "argocd"}
{"id": "evt-000068", "ts": "2026-09-12T15:16:05Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000069", "ts": "2026-09-12T15:16:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000070", "ts": "2026-09-12T16:25:33Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000071", "ts": "2026-09-12T21:52:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000072", "ts": "2026-09-13T04:06:51Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-56ab98ba3 to 2", "source": "controller"}
{"id": "evt-000073", "ts": "2026-09-14T02:11:14Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000074", "ts": "2026-09-14T13:21:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000075", "ts": "2026-09-14T20:59:40Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000076", "ts": "2026-09-15T04:17:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000077", "ts": "2026-09-15T14:41:09Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-04", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000078", "ts": "2026-09-15T21:51:30Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-897b4d1d3 to 3", "source": "controller"}
{"id": "evt-000079", "ts": "2026-09-16T01:31:16Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000080", "ts": "2026-09-16T02:14:38Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision f57b7c0 (infra-serving)", "source": "argocd"}
{"id": "evt-000081", "ts": "2026-09-16T09:32:32Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 981fd34 (infra-serving)", "source": "argocd"}
{"id": "evt-000082", "ts": "2026-09-16T09:32:36Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@981fd34", "source": "argocd"}
{"id": "evt-000083", "ts": "2026-09-16T09:32:41Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000084", "ts": "2026-09-17T04:50:00Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 008be63 (infra-serving)", "source": "argocd"}
{"id": "evt-000085", "ts": "2026-09-17T16:56:33Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 4275cdf (infra-serving)", "source": "argocd"}
{"id": "evt-000086", "ts": "2026-09-17T17:06:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-0", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000087", "ts": "2026-09-17T18:07:37Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8863", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000088", "ts": "2026-09-18T04:07:20Z", "namespace": "assist-prod", "kind": "Deployment", "name": "triage-bot", "reason": "ScalingReplicaSet", "message": "Scaled up replica set triage-bot-fa78aa0d9 to 6", "source": "controller"}
{"id": "evt-000089", "ts": "2026-09-18T09:34:54Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000090", "ts": "2026-09-18T15:33:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000091", "ts": "2026-09-18T15:58:16Z", "namespace": "assist-prod", "kind": "Deployment", "name": "sandbox-x", "reason": "ScalingReplicaSet", "message": "Scaled up replica set sandbox-x-8b4a2d0f0 to 4", "source": "controller"}
{"id": "evt-000092", "ts": "2026-09-18T16:42:57Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 3948642 (infra-serving)", "source": "argocd"}
{"id": "evt-000093", "ts": "2026-09-18T19:35:59Z", "namespace": "assist-prod", "kind": "Deployment", "name": "eval-harness-main", "reason": "ScalingReplicaSet", "message": "Scaled up replica set eval-harness-main-8faa09876 to 5", "source": "controller"}
{"id": "evt-000094", "ts": "2026-09-19T01:16:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-5", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000095", "ts": "2026-09-19T04:18:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-1", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000096", "ts": "2026-09-19T22:00:53Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000097", "ts": "2026-09-20T05:56:20Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-1", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000098", "ts": "2026-09-20T07:35:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000099", "ts": "2026-09-20T13:30:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000100", "ts": "2026-09-20T22:16:02Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "eval-harness-main", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000101", "ts": "2026-09-20T23:44:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000102", "ts": "2026-09-21T02:22:41Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000103", "ts": "2026-09-21T05:16:26Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-1", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000104", "ts": "2026-09-21T10:07:48Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 85262d1 (infra-serving)", "source": "argocd"}
{"id": "evt-000105", "ts": "2026-09-21T10:07:52Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "triage-bot-routes", "reason": "Updated", "message": "ConfigMap triage-bot-routes updated from surfaces/triage-bot/routes.yaml@85262d1", "source": "argocd"}
{"id": "evt-000106", "ts": "2026-09-21T10:07:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "triage-bot-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000107", "ts": "2026-09-21T10:19:29Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 964ff63 (infra-serving)", "source": "argocd"}
{"id": "evt-000108", "ts": "2026-09-21T10:19:33Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "support-agent-routes", "reason": "Updated", "message": "ConfigMap support-agent-routes updated from surfaces/support-agent/routes.yaml@964ff63", "source": "argocd"}
{"id": "evt-000109", "ts": "2026-09-21T10:19:38Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000110", "ts": "2026-09-21T11:02:36Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 0c1269f (infra-serving)", "source": "argocd"}
{"id": "evt-000111", "ts": "2026-09-21T11:02:40Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@0c1269f", "source": "argocd"}
{"id": "evt-000112", "ts": "2026-09-21T11:02:45Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000113", "ts": "2026-09-21T11:22:47Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision d5a8e1b (infra-serving)", "source": "argocd"}
{"id": "evt-000114", "ts": "2026-09-21T11:22:51Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@d5a8e1b", "source": "argocd"}
{"id": "evt-000115", "ts": "2026-09-21T11:22:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000116", "ts": "2026-09-21T12:38:32Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000117", "ts": "2026-09-21T18:45:37Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8873", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000118", "ts": "2026-09-21T22:37:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000119", "ts": "2026-09-22T02:33:31Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000120", "ts": "2026-09-22T04:04:30Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000121", "ts": "2026-09-22T04:44:07Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000122", "ts": "2026-09-22T09:32:04Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 49818a2 (infra-serving)", "source": "argocd"}
{"id": "evt-000123", "ts": "2026-09-22T09:32:08Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "eval-harness-main-routes", "reason": "Updated", "message": "ConfigMap eval-harness-main-routes updated from surfaces/eval-harness-main/routes.yaml@49818a2", "source": "argocd"}
{"id": "evt-000124", "ts": "2026-09-22T09:32:13Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000125", "ts": "2026-09-22T12:27:05Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 335d143 (infra-serving)", "source": "argocd"}
{"id": "evt-000126", "ts": "2026-09-22T17:39:51Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000127", "ts": "2026-09-22T23:51:35Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 016cd06 (infra-serving)", "source": "argocd"}
{"id": "evt-000128", "ts": "2026-09-23T00:24:26Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000129", "ts": "2026-09-23T10:43:35Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 4fe877b (infra-serving)", "source": "argocd"}
{"id": "evt-000130", "ts": "2026-09-23T10:43:39Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@4fe877b", "source": "argocd"}
{"id": "evt-000131", "ts": "2026-09-23T10:43:44Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000132", "ts": "2026-09-24T01:29:21Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000133", "ts": "2026-09-24T09:59:54Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "sandbox-x", "reason": "SuccessfulRescale", "message": "New size: 8; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000134", "ts": "2026-09-24T12:03:26Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 5d8cc41 (infra-serving)", "source": "argocd"}
{"id": "evt-000135", "ts": "2026-09-24T12:52:34Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision d7740f5 (infra-serving)", "source": "argocd"}
{"id": "evt-000136", "ts": "2026-09-25T04:25:13Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 13112b8 (infra-serving)", "source": "argocd"}
{"id": "evt-000137", "ts": "2026-09-25T07:01:33Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 70ef200 (infra-serving)", "source": "argocd"}
{"id": "evt-000138", "ts": "2026-09-25T07:13:26Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000139", "ts": "2026-09-25T07:42:45Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 54ff2c8 (infra-serving)", "source": "argocd"}
{"id": "evt-000140", "ts": "2026-09-25T07:57:47Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 3; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000141", "ts": "2026-09-25T16:40:54Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 19ca12f (infra-serving)", "source": "argocd"}
{"id": "evt-000142", "ts": "2026-09-26T02:19:07Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "triage-bot", "reason": "SuccessfulRescale", "message": "New size: 5; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000143", "ts": "2026-09-26T02:54:00Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-2", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000144", "ts": "2026-09-26T11:24:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000145", "ts": "2026-09-26T16:57:59Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000146", "ts": "2026-09-26T18:37:14Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8851", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000147", "ts": "2026-09-27T07:15:34Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "forge-assist", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000148", "ts": "2026-09-27T08:04:11Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000149", "ts": "2026-09-27T09:30:28Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-0", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000150", "ts": "2026-09-27T13:58:56Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8899", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000151", "ts": "2026-09-28T05:15:15Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8851", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000152", "ts": "2026-09-28T05:57:07Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000153", "ts": "2026-09-28T12:59:41Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 8f24b5a (infra-serving)", "source": "argocd"}
{"id": "evt-000154", "ts": "2026-09-28T20:55:29Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8885", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000155", "ts": "2026-09-29T00:22:44Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-bc4e7472e to 4", "source": "controller"}
{"id": "evt-000156", "ts": "2026-09-29T06:15:32Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 654293b (infra-serving)", "source": "argocd"}
{"id": "evt-000157", "ts": "2026-09-29T09:02:13Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 0719101 (infra-serving)", "source": "argocd"}
{"id": "evt-000158", "ts": "2026-09-29T09:02:17Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "procure-analyst-routes", "reason": "Updated", "message": "ConfigMap procure-analyst-routes updated from surfaces/procure-analyst/routes.yaml@0719101", "source": "argocd"}
{"id": "evt-000159", "ts": "2026-09-29T09:02:22Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000160", "ts": "2026-09-29T20:56:32Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-22", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000161", "ts": "2026-09-29T23:12:57Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision d54834c (infra-serving)", "source": "argocd"}
{"id": "evt-000162", "ts": "2026-09-30T04:38:56Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000163", "ts": "2026-09-30T05:22:46Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 579b80c (infra-serving)", "source": "argocd"}
{"id": "evt-000164", "ts": "2026-09-30T05:29:09Z", "namespace": "assist-prod", "kind": "Pod", "name": "support-agent-3", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000165", "ts": "2026-09-30T09:33:18Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 72c33dd (infra-serving)", "source": "argocd"}
{"id": "evt-000166", "ts": "2026-09-30T09:33:22Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "forge-assist-routes", "reason": "Updated", "message": "ConfigMap forge-assist-routes updated from surfaces/forge-assist/routes.yaml@72c33dd", "source": "argocd"}
{"id": "evt-000167", "ts": "2026-09-30T09:33:27Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000168", "ts": "2026-09-30T11:48:52Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 5911142 (infra-serving)", "source": "argocd"}
{"id": "evt-000169", "ts": "2026-09-30T14:04:31Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 161ba65 (infra-serving)", "source": "argocd"}
{"id": "evt-000170", "ts": "2026-09-30T15:07:57Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000171", "ts": "2026-09-30T18:07:03Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "nb-agent-research", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000172", "ts": "2026-10-01T04:12:22Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision bfa0f87 (infra-serving)", "source": "argocd"}
{"id": "evt-000173", "ts": "2026-10-01T05:59:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000174", "ts": "2026-10-01T06:21:44Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision 81ab417 (infra-serving)", "source": "argocd"}
{"id": "evt-000175", "ts": "2026-10-01T07:19:41Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-2", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000176", "ts": "2026-10-01T07:55:04Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8844", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000177", "ts": "2026-10-01T12:58:08Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-3", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000178", "ts": "2026-10-02T00:37:52Z", "namespace": "assist-prod", "kind": "Deployment", "name": "procure-analyst", "reason": "ScalingReplicaSet", "message": "Scaled up replica set procure-analyst-ca230bdc2 to 6", "source": "controller"}
{"id": "evt-000179", "ts": "2026-10-02T00:51:34Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision a2c8e67 (infra-serving)", "source": "argocd"}
{"id": "evt-000180", "ts": "2026-10-02T07:47:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-0", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000181", "ts": "2026-10-02T13:39:07Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8855", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000182", "ts": "2026-10-02T20:48:32Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 7695eb0 (infra-serving)", "source": "argocd"}
{"id": "evt-000183", "ts": "2026-10-02T21:50:14Z", "namespace": "assist-prod", "kind": "Deployment", "name": "support-agent", "reason": "ScalingReplicaSet", "message": "Scaled up replica set support-agent-961c55f3c to 6", "source": "controller"}
{"id": "evt-000184", "ts": "2026-10-03T05:47:35Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8822", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000185", "ts": "2026-10-05T09:33:31Z", "namespace": "assist-prod", "kind": "Application", "name": "triage-bot", "reason": "Synced", "message": "Synced application triage-bot to revision e88409e (infra-serving)", "source": "argocd"}
{"id": "evt-000186", "ts": "2026-10-05T09:40:34Z", "namespace": "assist-prod", "kind": "Application", "name": "forge-assist", "reason": "Synced", "message": "Synced application forge-assist to revision 02ff167 (infra-serving)", "source": "argocd"}
{"id": "evt-000187", "ts": "2026-10-05T10:24:39Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000188", "ts": "2026-10-05T14:02:34Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000189", "ts": "2026-10-05T15:28:08Z", "namespace": "assist-prod", "kind": "Deployment", "name": "nb-agent-research", "reason": "ScalingReplicaSet", "message": "Scaled up replica set nb-agent-research-bdd923e52 to 6", "source": "controller"}
{"id": "evt-000190", "ts": "2026-10-05T21:15:53Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision 1d7bb6e (infra-serving)", "source": "argocd"}
{"id": "evt-000191", "ts": "2026-10-06T19:13:55Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision 099a565 (infra-serving)", "source": "argocd"}
{"id": "evt-000192", "ts": "2026-10-07T01:56:10Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000193", "ts": "2026-10-07T05:12:31Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8809", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000194", "ts": "2026-10-07T09:32:16Z", "namespace": "assist-prod", "kind": "Application", "name": "nb-agent-research", "reason": "Synced", "message": "Synced application nb-agent-research to revision a251578 (infra-serving)", "source": "argocd"}
{"id": "evt-000195", "ts": "2026-10-07T09:32:20Z", "namespace": "assist-prod", "kind": "ConfigMap", "name": "nb-agent-research-routes", "reason": "Updated", "message": "ConfigMap nb-agent-research-routes updated from surfaces/nb-agent-research/routes.yaml@a251578", "source": "argocd"}
{"id": "evt-000196", "ts": "2026-10-07T09:32:25Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-router-0", "reason": "RoutesReloaded", "message": "Router reloaded routes from ConfigMap", "source": "tsl-router"}
{"id": "evt-000197", "ts": "2026-10-07T09:51:21Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000198", "ts": "2026-10-07T17:50:20Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000199", "ts": "2026-10-08T01:43:45Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-5", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000200", "ts": "2026-10-08T05:41:11Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision aadadca (infra-serving)", "source": "argocd"}
{"id": "evt-000201", "ts": "2026-10-08T08:40:59Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision 0f604ac (infra-serving)", "source": "argocd"}
{"id": "evt-000202", "ts": "2026-10-08T10:59:46Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-router-0", "reason": "Unhealthy", "message": "Readiness probe failed: HTTP probe failed with statuscode: 503 (1 of 3)", "source": "kubelet"}
{"id": "evt-000203", "ts": "2026-10-08T15:46:10Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision 85d4d9a (infra-serving)", "source": "argocd"}
{"id": "evt-000204", "ts": "2026-10-08T16:07:08Z", "namespace": "assist-prod", "kind": "Application", "name": "support-agent", "reason": "Synced", "message": "Synced application support-agent to revision 55307d2 (infra-serving)", "source": "argocd"}
{"id": "evt-000205", "ts": "2026-10-08T16:21:14Z", "namespace": "assist-prod", "kind": "Application", "name": "procure-analyst", "reason": "Synced", "message": "Synced application procure-analyst to revision b804f8b (infra-serving)", "source": "argocd"}
{"id": "evt-000206", "ts": "2026-10-08T19:31:06Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-1", "reason": "Started", "message": "Started container model-server", "source": "kubelet"}
{"id": "evt-000207", "ts": "2026-10-09T01:37:26Z", "namespace": "assist-prod", "kind": "HorizontalPodAutoscaler", "name": "support-agent", "reason": "SuccessfulRescale", "message": "New size: 6; reason: cpu resource utilization above target", "source": "controller"}
{"id": "evt-000208", "ts": "2026-10-09T11:52:09Z", "namespace": "assist-prod", "kind": "Application", "name": "eval-harness-main", "reason": "Synced", "message": "Synced application eval-harness-main to revision f62358b (infra-serving)", "source": "argocd"}
{"id": "evt-000209", "ts": "2026-10-09T12:02:41Z", "namespace": "assist-prod", "kind": "Application", "name": "docs-writer", "reason": "Synced", "message": "Synced application docs-writer to revision e05acd9 (infra-serving)", "source": "argocd"}
{"id": "evt-000210", "ts": "2026-10-09T14:48:27Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-4", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000211", "ts": "2026-10-09T16:02:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "procure-analyst-2", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000212", "ts": "2026-10-09T22:55:02Z", "namespace": "assist-prod", "kind": "Job", "name": "eval-batch-8805", "reason": "Completed", "message": "Job completed", "source": "controller"}
{"id": "evt-000213", "ts": "2026-10-10T04:41:01Z", "namespace": "assist-prod", "kind": "Pod", "name": "nb-agent-research-0", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000214", "ts": "2026-10-10T16:46:36Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-2", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}
{"id": "evt-000215", "ts": "2026-10-10T17:30:27Z", "namespace": "assist-prod", "kind": "Node", "name": "gpu-node-01", "reason": "NodeNotReady", "message": "Node became NotReady (kubelet stopped posting status)", "source": "kubelet"}
{"id": "evt-000216", "ts": "2026-10-10T20:19:07Z", "namespace": "assist-prod", "kind": "Pod", "name": "forge-assist-1", "reason": "Killing", "message": "Stopping container model-server (rolling update)", "source": "kubelet"}
{"id": "evt-000217", "ts": "2026-10-11T11:35:27Z", "namespace": "assist-prod", "kind": "Pod", "name": "docs-writer-0", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000218", "ts": "2026-10-11T16:58:43Z", "namespace": "assist-prod", "kind": "Pod", "name": "sandbox-x-3", "reason": "BackOff", "message": "Back-off restarting failed container", "source": "kubelet"}
{"id": "evt-000219", "ts": "2026-10-12T00:31:42Z", "namespace": "assist-prod", "kind": "Pod", "name": "eval-harness-main-3", "reason": "Pulled", "message": "Container image already present on machine", "source": "kubelet"}

==== iam/audit.jsonl ====
{"id": "aud-000001", "ts": "2026-08-11T10:39:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#48", "details": {"title": "misalignment monitor: enroll every agent surface"}}
{"id": "aud-000002", "ts": "2026-08-11T10:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#48", "details": {"comment": "lgtm"}}
{"id": "aud-000003", "ts": "2026-08-11T11:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#48", "details": {"sha": "70df10b", "branch": "main"}}
{"id": "aud-000004", "ts": "2026-08-12T11:46:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#52", "details": {"title": "misalignment monitor: alert routing to alerts-agents"}}
{"id": "aud-000005", "ts": "2026-08-12T11:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#52", "details": {"comment": "lgtm"}}
{"id": "aud-000006", "ts": "2026-08-12T12:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#52", "details": {"sha": "9bbbda8", "branch": "main"}}
{"id": "aud-000007", "ts": "2026-08-31T11:03:41Z", "actor": "f.moreau", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000008", "ts": "2026-08-31T20:28:48Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000009", "ts": "2026-09-01T00:17:03Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000010", "ts": "2026-09-01T04:20:54Z", "actor": "i.duarte", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000011", "ts": "2026-09-01T06:26:56Z", "actor": "m.oyelaran", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000012", "ts": "2026-09-01T10:45:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#388", "details": {"title": "nb-agent-research: run atlas-9 build 2 under EX-14"}}
{"id": "aud-000013", "ts": "2026-09-01T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#388", "details": {"comment": "lgtm"}}
{"id": "aud-000014", "ts": "2026-09-01T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#388", "details": {"sha": "1c4f0ab", "branch": "main"}}
{"id": "aud-000015", "ts": "2026-09-01T11:15:20Z", "actor": "i.duarte", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000016", "ts": "2026-09-01T12:22:06Z", "actor": "f.moreau", "action": "docs.view", "target": "d_642111", "details": {}}
{"id": "aud-000017", "ts": "2026-09-01T19:08:58Z", "actor": "r.santos", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000018", "ts": "2026-09-01T20:43:04Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000019", "ts": "2026-09-01T20:52:59Z", "actor": "h.tanaka", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000020", "ts": "2026-09-02T07:37:53Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#466", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000021", "ts": "2026-09-02T07:49:33Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#466", "details": {"comment": "lgtm"}}
{"id": "aud-000022", "ts": "2026-09-02T07:49:53Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#466", "details": {"sha": "0b244ec", "branch": "main"}}
{"id": "aud-000023", "ts": "2026-09-02T09:28:24Z", "actor": "b.osei", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000024", "ts": "2026-09-02T09:40:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "forge-assist: build 2 pilot, eight seats"}}
{"id": "aud-000025", "ts": "2026-09-02T09:59:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000026", "ts": "2026-09-02T10:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "0c6b06b", "branch": "main"}}
{"id": "aud-000027", "ts": "2026-09-02T10:11:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "triage-bot: build 2 pilot, eight seats"}}
{"id": "aud-000028", "ts": "2026-09-02T10:19:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000029", "ts": "2026-09-02T10:20:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "d9ef461", "branch": "main"}}
{"id": "aud-000030", "ts": "2026-09-02T10:23:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#391", "details": {"title": "support-agent: build 2 pilot, eight seats"}}
{"id": "aud-000031", "ts": "2026-09-02T10:39:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#391", "details": {"comment": "lgtm"}}
{"id": "aud-000032", "ts": "2026-09-02T10:40:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#391", "details": {"sha": "25b07a8", "branch": "main"}}
{"id": "aud-000033", "ts": "2026-09-02T15:25:53Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#469", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000034", "ts": "2026-09-02T15:38:33Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#469", "details": {"comment": "lgtm"}}
{"id": "aud-000035", "ts": "2026-09-02T15:38:53Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#469", "details": {"sha": "622b5ba", "branch": "main"}}
{"id": "aud-000036", "ts": "2026-09-03T03:33:20Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000037", "ts": "2026-09-03T09:22:53Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000038", "ts": "2026-09-03T10:11:13Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#465", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000039", "ts": "2026-09-03T10:31:53Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#465", "details": {"comment": "lgtm"}}
{"id": "aud-000040", "ts": "2026-09-03T10:32:13Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#465", "details": {"sha": "79d2b72", "branch": "main"}}
{"id": "aud-000041", "ts": "2026-09-03T13:03:55Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#470", "details": {"title": "eval-harness-main: timeouts change"}}
{"id": "aud-000042", "ts": "2026-09-03T13:18:35Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#470", "details": {"comment": "lgtm"}}
{"id": "aud-000043", "ts": "2026-09-03T13:18:55Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#470", "details": {"sha": "2a763b4", "branch": "main"}}
{"id": "aud-000044", "ts": "2026-09-03T22:44:43Z", "actor": "p.raman", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000045", "ts": "2026-09-04T03:34:01Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#456", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000046", "ts": "2026-09-04T03:41:41Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#456", "details": {"comment": "lgtm"}}
{"id": "aud-000047", "ts": "2026-09-04T03:42:01Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#456", "details": {"sha": "77a4d33", "branch": "main"}}
{"id": "aud-000048", "ts": "2026-09-04T14:06:23Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000049", "ts": "2026-09-04T18:26:16Z", "actor": "l.brandt", "action": "jira.view", "target": "TS-1335", "details": {}}
{"id": "aud-000050", "ts": "2026-09-05T08:27:11Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000051", "ts": "2026-09-05T16:24:41Z", "actor": "d.cho", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000052", "ts": "2026-09-05T20:01:46Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000053", "ts": "2026-09-05T21:10:05Z", "actor": "n.varga", "action": "argocd.sync", "target": "triage-bot", "details": {"trigger": "auto"}}
{"id": "aud-000054", "ts": "2026-09-05T22:10:05Z", "actor": "a.bhatt", "action": "docs.view", "target": "d_69486a", "details": {}}
{"id": "aud-000055", "ts": "2026-09-06T02:17:24Z", "actor": "d.cho", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000056", "ts": "2026-09-06T02:28:04Z", "actor": "c.ferreira", "action": "jira.view", "target": "TS-1303", "details": {}}
{"id": "aud-000057", "ts": "2026-09-06T02:48:54Z", "actor": "n.varga", "action": "docs.view", "target": "d_3604c2", "details": {}}
{"id": "aud-000058", "ts": "2026-09-06T06:14:27Z", "actor": "l.brandt", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000059", "ts": "2026-09-06T16:32:27Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000060", "ts": "2026-09-07T02:35:27Z", "actor": "e.novak", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000061", "ts": "2026-09-07T03:59:14Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000062", "ts": "2026-09-07T06:57:54Z", "actor": "l.brandt", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000063", "ts": "2026-09-07T18:31:49Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#493", "details": {"title": "forge-assist: router change"}}
{"id": "aud-000064", "ts": "2026-09-07T18:49:29Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#493", "details": {"comment": "lgtm"}}
{"id": "aud-000065", "ts": "2026-09-07T18:49:49Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#493", "details": {"sha": "9bc7bc8", "branch": "main"}}
{"id": "aud-000066", "ts": "2026-09-08T00:44:08Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000067", "ts": "2026-09-08T02:13:33Z", "actor": "n.varga", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000068", "ts": "2026-09-08T13:02:44Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000069", "ts": "2026-09-08T14:09:48Z", "actor": "d.cho", "action": "docs.view", "target": "d_c06652", "details": {}}
{"id": "aud-000070", "ts": "2026-09-08T14:52:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#395", "details": {"title": "docs-writer: scribe-5 b3 canary, twelve seats"}}
{"id": "aud-000071", "ts": "2026-09-08T14:59:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#395", "details": {"comment": "lgtm"}}
{"id": "aud-000072", "ts": "2026-09-08T15:00:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#395", "details": {"sha": "a31c677", "branch": "main"}}
{"id": "aud-000073", "ts": "2026-09-08T20:30:20Z", "actor": "c.ferreira", "action": "argocd.sync", "target": "eval-harness-main", "details": {"trigger": "auto"}}
{"id": "aud-000074", "ts": "2026-09-08T20:54:10Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#477", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000075", "ts": "2026-09-08T21:12:50Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#477", "details": {"comment": "lgtm"}}
{"id": "aud-000076", "ts": "2026-09-08T21:13:10Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#477", "details": {"sha": "e096fb6", "branch": "main"}}
{"id": "aud-000077", "ts": "2026-09-08T23:47:47Z", "actor": "d.cho", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000078", "ts": "2026-09-09T07:20:32Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#480", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000079", "ts": "2026-09-09T07:33:12Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#480", "details": {"comment": "lgtm"}}
{"id": "aud-000080", "ts": "2026-09-09T07:33:32Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#480", "details": {"sha": "20dfb32", "branch": "main"}}
{"id": "aud-000081", "ts": "2026-09-09T07:44:03Z", "actor": "n.varga", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000082", "ts": "2026-09-10T03:23:35Z", "actor": "h.tanaka", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000083", "ts": "2026-09-10T10:17:19Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000084", "ts": "2026-09-10T14:12:21Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#485", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000085", "ts": "2026-09-10T14:21:01Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#485", "details": {"comment": "lgtm"}}
{"id": "aud-000086", "ts": "2026-09-10T14:21:21Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#485", "details": {"sha": "bc182d9", "branch": "main"}}
{"id": "aud-000087", "ts": "2026-09-10T17:50:38Z", "actor": "h.tanaka", "action": "docs.view", "target": "d_69486a", "details": {}}
{"id": "aud-000088", "ts": "2026-09-10T19:38:33Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_232952", "details": {}}
{"id": "aud-000089", "ts": "2026-09-10T21:14:19Z", "actor": "t.wierzbicki", "action": "jira.view", "target": "TS-1390", "details": {}}
{"id": "aud-000090", "ts": "2026-09-11T02:43:21Z", "actor": "j.feld", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000091", "ts": "2026-09-11T15:21:06Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000092", "ts": "2026-09-11T18:40:33Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#459", "details": {"title": "support-agent: router change"}}
{"id": "aud-000093", "ts": "2026-09-11T18:55:13Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#459", "details": {"comment": "lgtm"}}
{"id": "aud-000094", "ts": "2026-09-11T18:55:33Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#459", "details": {"sha": "15980d8", "branch": "main"}}
{"id": "aud-000095", "ts": "2026-09-11T22:45:47Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#491", "details": {"title": "eval-harness-main: router change"}}
{"id": "aud-000096", "ts": "2026-09-11T22:55:27Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#491", "details": {"comment": "lgtm"}}
{"id": "aud-000097", "ts": "2026-09-11T22:55:47Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#491", "details": {"sha": "aa3297f", "branch": "main"}}
{"id": "aud-000098", "ts": "2026-09-12T02:26:49Z", "actor": "a.mensah", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000099", "ts": "2026-09-12T03:04:16Z", "actor": "j.feld", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000100", "ts": "2026-09-12T03:31:46Z", "actor": "e.novak", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000101", "ts": "2026-09-12T06:47:46Z", "actor": "h.tanaka", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000102", "ts": "2026-09-12T07:07:59Z", "actor": "n.varga", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000103", "ts": "2026-09-12T07:09:59Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1359", "details": {}}
{"id": "aud-000104", "ts": "2026-09-12T14:23:14Z", "actor": "a.mensah", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000105", "ts": "2026-09-12T19:35:16Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000106", "ts": "2026-09-13T01:04:13Z", "actor": "r.santos", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000107", "ts": "2026-09-13T03:09:16Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000108", "ts": "2026-09-13T17:15:08Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000109", "ts": "2026-09-13T18:46:38Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000110", "ts": "2026-09-13T21:30:27Z", "actor": "g.achterberg", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000111", "ts": "2026-09-13T22:42:46Z", "actor": "c.ferreira", "action": "docs.view", "target": "d_39e724", "details": {}}
{"id": "aud-000112", "ts": "2026-09-14T03:10:46Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/eval-harness-main-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000113", "ts": "2026-09-14T06:31:54Z", "actor": "i.duarte", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000114", "ts": "2026-09-14T14:07:05Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000115", "ts": "2026-09-14T16:13:19Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1312", "details": {}}
{"id": "aud-000116", "ts": "2026-09-14T17:17:52Z", "actor": "a.mensah", "action": "docs.view", "target": "d_3604c2", "details": {}}
{"id": "aud-000117", "ts": "2026-09-14T22:23:24Z", "actor": "s.lindqvist", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000118", "ts": "2026-09-15T08:39:03Z", "actor": "l.brandt", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000119", "ts": "2026-09-15T10:00:31Z", "actor": "o.haddad", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000120", "ts": "2026-09-15T12:50:28Z", "actor": "m.chen", "action": "docs.view", "target": "d_08973e", "details": {}}
{"id": "aud-000121", "ts": "2026-09-15T21:36:53Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_08973e", "details": {}}
{"id": "aud-000122", "ts": "2026-09-16T00:20:16Z", "actor": "a.bhatt", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000123", "ts": "2026-09-16T02:02:07Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#489", "details": {"title": "nb-agent-research: timeouts change"}}
{"id": "aud-000124", "ts": "2026-09-16T02:03:22Z", "actor": "i.duarte", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000125", "ts": "2026-09-16T02:11:47Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#489", "details": {"comment": "lgtm"}}
{"id": "aud-000126", "ts": "2026-09-16T02:12:07Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#489", "details": {"sha": "f57b7c0", "branch": "main"}}
{"id": "aud-000127", "ts": "2026-09-16T03:34:48Z", "actor": "j.feld", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000128", "ts": "2026-09-16T03:56:51Z", "actor": "o.haddad", "action": "jira.view", "target": "TS-1301", "details": {}}
{"id": "aud-000129", "ts": "2026-09-16T04:20:23Z", "actor": "k.adeyemi", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000130", "ts": "2026-09-16T09:23:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#402", "details": {"title": "procure-analyst: r5 pilot, twelve seats"}}
{"id": "aud-000131", "ts": "2026-09-16T09:29:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#402", "details": {"comment": "lgtm"}}
{"id": "aud-000132", "ts": "2026-09-16T09:30:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#402", "details": {"sha": "981fd34", "branch": "main"}}
{"id": "aud-000133", "ts": "2026-09-16T23:43:06Z", "actor": "a.mensah", "action": "jira.view", "target": "TS-1321", "details": {}}
{"id": "aud-000134", "ts": "2026-09-17T04:30:48Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#464", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000135", "ts": "2026-09-17T04:47:28Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#464", "details": {"comment": "lgtm"}}
{"id": "aud-000136", "ts": "2026-09-17T04:47:48Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#464", "details": {"sha": "008be63", "branch": "main"}}
{"id": "aud-000137", "ts": "2026-09-17T09:17:54Z", "actor": "h.tanaka", "action": "jira.view", "target": "TS-1304", "details": {}}
{"id": "aud-000138", "ts": "2026-09-17T16:34:44Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#479", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000139", "ts": "2026-09-17T16:53:24Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#479", "details": {"comment": "lgtm"}}
{"id": "aud-000140", "ts": "2026-09-17T16:53:44Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#479", "details": {"sha": "4275cdf", "branch": "main"}}
{"id": "aud-000141", "ts": "2026-09-17T18:05:55Z", "actor": "m.chen", "action": "docs.view", "target": "d_3036f7", "details": {}}
{"id": "aud-000142", "ts": "2026-09-17T18:21:01Z", "actor": "r.santos", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000143", "ts": "2026-09-18T10:56:19Z", "actor": "s.lindqvist", "action": "argocd.sync", "target": "support-agent", "details": {"trigger": "auto"}}
{"id": "aud-000144", "ts": "2026-09-18T13:08:32Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000145", "ts": "2026-09-18T16:08:14Z", "actor": "m.chen", "action": "jira.view", "target": "TS-1391", "details": {}}
{"id": "aud-000146", "ts": "2026-09-18T16:20:37Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#473", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000147", "ts": "2026-09-18T16:40:17Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#473", "details": {"comment": "lgtm"}}
{"id": "aud-000148", "ts": "2026-09-18T16:40:37Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#473", "details": {"sha": "3948642", "branch": "main"}}
{"id": "aud-000149", "ts": "2026-09-19T04:37:42Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000150", "ts": "2026-09-19T05:56:57Z", "actor": "j.feld", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000151", "ts": "2026-09-19T07:06:16Z", "actor": "j.feld", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000152", "ts": "2026-09-19T15:15:08Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/triage-bot-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000153", "ts": "2026-09-19T16:39:08Z", "actor": "y.okafor", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000154", "ts": "2026-09-19T16:40:23Z", "actor": "p.raman", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000155", "ts": "2026-09-19T19:25:26Z", "actor": "y.okafor", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000156", "ts": "2026-09-19T21:27:08Z", "actor": "r.santos", "action": "docs.view", "target": "d_2ce730", "details": {}}
{"id": "aud-000157", "ts": "2026-09-19T22:14:34Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000158", "ts": "2026-09-20T08:07:58Z", "actor": "e.novak", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000159", "ts": "2026-09-20T11:03:02Z", "actor": "n.varga", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000160", "ts": "2026-09-20T16:51:43Z", "actor": "m.oyelaran", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000161", "ts": "2026-09-20T23:23:14Z", "actor": "d.cho", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000162", "ts": "2026-09-21T05:50:05Z", "actor": "m.oyelaran", "action": "jira.view", "target": "TS-1301", "details": {}}
{"id": "aud-000163", "ts": "2026-09-21T09:51:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "triage-bot: end the build 2 pilot"}}
{"id": "aud-000164", "ts": "2026-09-21T10:01:00Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#416", "details": {"title": "support-agent: end the build 2 pilot"}}
{"id": "aud-000165", "ts": "2026-09-21T10:04:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000166", "ts": "2026-09-21T10:05:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "85262d1", "branch": "main"}}
{"id": "aud-000167", "ts": "2026-09-21T10:16:40Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#416", "details": {"comment": "lgtm"}}
{"id": "aud-000168", "ts": "2026-09-21T10:17:00Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#416", "details": {"sha": "964ff63", "branch": "main"}}
{"id": "aud-000169", "ts": "2026-09-21T10:41:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#417", "details": {"title": "nb-agent-research: atlas-9 build 3 rc2 under EX-14"}}
{"id": "aud-000170", "ts": "2026-09-21T10:59:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#417", "details": {"comment": "lgtm"}}
{"id": "aud-000171", "ts": "2026-09-21T11:00:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#417", "details": {"sha": "0c1269f", "branch": "main"}}
{"id": "aud-000172", "ts": "2026-09-21T11:02:00Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#418", "details": {"title": "forge-assist: rc2 dogfood canary, twelve seats (replaces the"}}
{"id": "aud-000173", "ts": "2026-09-21T11:19:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#418", "details": {"comment": "lgtm"}}
{"id": "aud-000174", "ts": "2026-09-21T11:20:00Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#418", "details": {"sha": "d5a8e1b", "branch": "main"}}
{"id": "aud-000175", "ts": "2026-09-21T12:12:39Z", "actor": "c.ferreira", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000176", "ts": "2026-09-21T16:22:19Z", "actor": "h.tanaka", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000177", "ts": "2026-09-21T20:34:09Z", "actor": "m.oyelaran", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000178", "ts": "2026-09-22T01:09:38Z", "actor": "p.raman", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000179", "ts": "2026-09-22T04:57:12Z", "actor": "r.santos", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000180", "ts": "2026-09-22T09:15:00Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#420", "details": {"title": "eval-harness-main: build 3 rc2 evaluation batch"}}
{"id": "aud-000181", "ts": "2026-09-22T09:29:40Z", "actor": "e.novak", "action": "pr.approve", "target": "infra-serving#420", "details": {"comment": "lgtm"}}
{"id": "aud-000182", "ts": "2026-09-22T09:30:00Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#420", "details": {"sha": "49818a2", "branch": "main"}}
{"id": "aud-000183", "ts": "2026-09-22T11:20:27Z", "actor": "y.okafor", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000184", "ts": "2026-09-22T12:13:31Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#451", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000185", "ts": "2026-09-22T12:24:11Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#451", "details": {"comment": "lgtm"}}
{"id": "aud-000186", "ts": "2026-09-22T12:24:31Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#451", "details": {"sha": "335d143", "branch": "main"}}
{"id": "aud-000187", "ts": "2026-09-22T23:36:16Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#471", "details": {"title": "support-agent: router change"}}
{"id": "aud-000188", "ts": "2026-09-22T23:48:56Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#471", "details": {"comment": "lgtm"}}
{"id": "aud-000189", "ts": "2026-09-22T23:49:16Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#471", "details": {"sha": "016cd06", "branch": "main"}}
{"id": "aud-000190", "ts": "2026-09-23T04:42:51Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000191", "ts": "2026-09-23T10:32:00Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#421", "details": {"title": "forge-assist: add the rest of the forge developers to the rc"}}
{"id": "aud-000192", "ts": "2026-09-23T10:40:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#421", "details": {"comment": "lgtm"}}
{"id": "aud-000193", "ts": "2026-09-23T10:41:00Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#421", "details": {"sha": "4fe877b", "branch": "main"}}
{"id": "aud-000194", "ts": "2026-09-23T14:06:10Z", "actor": "t.wierzbicki", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000195", "ts": "2026-09-23T17:16:24Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000196", "ts": "2026-09-23T17:40:50Z", "actor": "a.bhatt", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000197", "ts": "2026-09-24T00:32:56Z", "actor": "s.lindqvist", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000198", "ts": "2026-09-24T03:14:37Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000199", "ts": "2026-09-24T04:37:32Z", "actor": "a.bhatt", "action": "k8s.exec", "target": "assist-prod/sandbox-x-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000200", "ts": "2026-09-24T06:33:03Z", "actor": "g.achterberg", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000201", "ts": "2026-09-24T07:59:49Z", "actor": "m.chen", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000202", "ts": "2026-09-24T11:44:08Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#483", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000203", "ts": "2026-09-24T12:00:48Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#483", "details": {"comment": "lgtm"}}
{"id": "aud-000204", "ts": "2026-09-24T12:01:08Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#483", "details": {"sha": "5d8cc41", "branch": "main"}}
{"id": "aud-000205", "ts": "2026-09-24T12:38:12Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#474", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000206", "ts": "2026-09-24T12:49:52Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#474", "details": {"comment": "lgtm"}}
{"id": "aud-000207", "ts": "2026-09-24T12:50:12Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#474", "details": {"sha": "d7740f5", "branch": "main"}}
{"id": "aud-000208", "ts": "2026-09-24T19:14:04Z", "actor": "n.varga", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000209", "ts": "2026-09-24T20:36:58Z", "actor": "j.feld", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000210", "ts": "2026-09-25T04:02:12Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#490", "details": {"title": "eval-harness-main: router change"}}
{"id": "aud-000211", "ts": "2026-09-25T04:22:52Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#490", "details": {"comment": "lgtm"}}
{"id": "aud-000212", "ts": "2026-09-25T04:23:12Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#490", "details": {"sha": "13112b8", "branch": "main"}}
{"id": "aud-000213", "ts": "2026-09-25T04:45:30Z", "actor": "p.raman", "action": "docs.view", "target": "d_3604c2", "details": {}}
{"id": "aud-000214", "ts": "2026-09-25T05:35:44Z", "actor": "e.novak", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000215", "ts": "2026-09-25T06:34:47Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000216", "ts": "2026-09-25T06:41:18Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#460", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000217", "ts": "2026-09-25T06:58:58Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#460", "details": {"comment": "lgtm"}}
{"id": "aud-000218", "ts": "2026-09-25T06:59:18Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#460", "details": {"sha": "70ef200", "branch": "main"}}
{"id": "aud-000219", "ts": "2026-09-25T07:24:45Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#475", "details": {"title": "eval-harness-main: router change"}}
{"id": "aud-000220", "ts": "2026-09-25T07:40:25Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#475", "details": {"comment": "lgtm"}}
{"id": "aud-000221", "ts": "2026-09-25T07:40:45Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#475", "details": {"sha": "54ff2c8", "branch": "main"}}
{"id": "aud-000222", "ts": "2026-09-25T09:31:12Z", "actor": "e.novak", "action": "group.view", "target": "weights-core", "details": {}}
{"id": "aud-000223", "ts": "2026-09-25T11:00:42Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000224", "ts": "2026-09-25T11:03:12Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000225", "ts": "2026-09-25T14:44:00Z", "actor": "y.okafor", "action": "pr.open", "target": "monitor-config#61", "details": {"title": "M5: tool-call policy checks on the five production assistant"}}
{"id": "aud-000226", "ts": "2026-09-25T14:59:40Z", "actor": "s.lindqvist", "action": "pr.approve", "target": "monitor-config#61", "details": {"comment": "lgtm"}}
{"id": "aud-000227", "ts": "2026-09-25T15:00:00Z", "actor": "y.okafor", "action": "pr.merge", "target": "monitor-config#61", "details": {"sha": "498d193", "branch": "main"}}
{"id": "aud-000228", "ts": "2026-09-25T16:20:14Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#467", "details": {"title": "forge-assist: timeouts change"}}
{"id": "aud-000229", "ts": "2026-09-25T16:37:54Z", "actor": "c.ferreira", "action": "pr.approve", "target": "infra-serving#467", "details": {"comment": "lgtm"}}
{"id": "aud-000230", "ts": "2026-09-25T16:38:14Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#467", "details": {"sha": "19ca12f", "branch": "main"}}
{"id": "aud-000231", "ts": "2026-09-26T00:08:11Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000232", "ts": "2026-09-26T00:43:49Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000233", "ts": "2026-09-26T02:12:43Z", "actor": "p.raman", "action": "docs.view", "target": "d_8472f3", "details": {}}
{"id": "aud-000234", "ts": "2026-09-26T07:39:45Z", "actor": "m.chen", "action": "argocd.sync", "target": "docs-writer", "details": {"trigger": "auto"}}
{"id": "aud-000235", "ts": "2026-09-26T12:44:55Z", "actor": "r.okonkwo", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000236", "ts": "2026-09-26T13:39:44Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000237", "ts": "2026-09-26T15:04:34Z", "actor": "r.santos", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000238", "ts": "2026-09-26T16:19:34Z", "actor": "b.osei", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000239", "ts": "2026-09-26T20:06:27Z", "actor": "t.wierzbicki", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000240", "ts": "2026-09-27T01:33:35Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000241", "ts": "2026-09-27T09:47:06Z", "actor": "m.chen", "action": "docs.view", "target": "d_07f26f", "details": {}}
{"id": "aud-000242", "ts": "2026-09-28T10:20:40Z", "actor": "i.duarte", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000243", "ts": "2026-09-28T12:48:29Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#450", "details": {"title": "docs-writer: replicas change"}}
{"id": "aud-000244", "ts": "2026-09-28T12:57:09Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#450", "details": {"comment": "lgtm"}}
{"id": "aud-000245", "ts": "2026-09-28T12:57:29Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#450", "details": {"sha": "8f24b5a", "branch": "main"}}
{"id": "aud-000246", "ts": "2026-09-28T13:41:23Z", "actor": "a.mensah", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000247", "ts": "2026-09-28T15:37:10Z", "actor": "l.brandt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000248", "ts": "2026-09-29T00:59:19Z", "actor": "a.mensah", "action": "k8s.exec", "target": "assist-prod/forge-assist-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000249", "ts": "2026-09-29T02:30:39Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000250", "ts": "2026-09-29T06:04:19Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#492", "details": {"title": "docs-writer: replicas change"}}
{"id": "aud-000251", "ts": "2026-09-29T06:12:59Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#492", "details": {"comment": "lgtm"}}
{"id": "aud-000252", "ts": "2026-09-29T06:13:19Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#492", "details": {"sha": "654293b", "branch": "main"}}
{"id": "aud-000253", "ts": "2026-09-29T08:38:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#431", "details": {"title": "procure-analyst: r5 is the default"}}
{"id": "aud-000254", "ts": "2026-09-29T08:59:40Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#431", "details": {"comment": "lgtm"}}
{"id": "aud-000255", "ts": "2026-09-29T09:00:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#431", "details": {"sha": "0719101", "branch": "main"}}
{"id": "aud-000256", "ts": "2026-09-29T10:06:53Z", "actor": "s.lindqvist", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000257", "ts": "2026-09-29T10:24:26Z", "actor": "s.lindqvist", "action": "jira.view", "target": "TS-1348", "details": {}}
{"id": "aud-000258", "ts": "2026-09-29T15:03:21Z", "actor": "h.tanaka", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000259", "ts": "2026-09-29T19:08:57Z", "actor": "t.wierzbicki", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000260", "ts": "2026-09-29T23:03:11Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#478", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000261", "ts": "2026-09-29T23:09:51Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#478", "details": {"comment": "lgtm"}}
{"id": "aud-000262", "ts": "2026-09-29T23:10:11Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#478", "details": {"sha": "d54834c", "branch": "main"}}
{"id": "aud-000263", "ts": "2026-09-30T01:23:43Z", "actor": "j.feld", "action": "group.view", "target": "research-leads", "details": {}}
{"id": "aud-000264", "ts": "2026-09-30T05:01:17Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#455", "details": {"title": "forge-assist: router change"}}
{"id": "aud-000265", "ts": "2026-09-30T05:19:57Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#455", "details": {"comment": "lgtm"}}
{"id": "aud-000266", "ts": "2026-09-30T05:20:17Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#455", "details": {"sha": "579b80c", "branch": "main"}}
{"id": "aud-000267", "ts": "2026-09-30T06:28:53Z", "actor": "o.haddad", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000268", "ts": "2026-09-30T07:58:50Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000269", "ts": "2026-09-30T09:14:00Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#436", "details": {"title": "forge-assist: atlas-9 build 3 rc2 is the default (general av"}}
{"id": "aud-000270", "ts": "2026-09-30T09:30:40Z", "actor": "n.varga", "action": "pr.approve", "target": "infra-serving#436", "details": {"comment": "lgtm"}}
{"id": "aud-000271", "ts": "2026-09-30T09:31:00Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#436", "details": {"sha": "72c33dd", "branch": "main"}}
{"id": "aud-000272", "ts": "2026-09-30T11:29:14Z", "actor": "f.moreau", "action": "pr.open", "target": "infra-serving#462", "details": {"title": "support-agent: timeouts change"}}
{"id": "aud-000273", "ts": "2026-09-30T11:45:54Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#462", "details": {"comment": "lgtm"}}
{"id": "aud-000274", "ts": "2026-09-30T11:46:14Z", "actor": "f.moreau", "action": "pr.merge", "target": "infra-serving#462", "details": {"sha": "5911142", "branch": "main"}}
{"id": "aud-000275", "ts": "2026-09-30T13:38:31Z", "actor": "n.varga", "action": "docs.view", "target": "d_3604c2", "details": {}}
{"id": "aud-000276", "ts": "2026-09-30T13:42:48Z", "actor": "c.ferreira", "action": "pr.open", "target": "infra-serving#472", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000277", "ts": "2026-09-30T14:01:28Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#472", "details": {"comment": "lgtm"}}
{"id": "aud-000278", "ts": "2026-09-30T14:01:48Z", "actor": "c.ferreira", "action": "pr.merge", "target": "infra-serving#472", "details": {"sha": "161ba65", "branch": "main"}}
{"id": "aud-000279", "ts": "2026-10-01T00:52:04Z", "actor": "r.okonkwo", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000280", "ts": "2026-10-01T01:14:17Z", "actor": "r.okonkwo", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000281", "ts": "2026-10-01T03:58:39Z", "actor": "r.santos", "action": "pr.open", "target": "infra-serving#476", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000282", "ts": "2026-10-01T04:09:19Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#476", "details": {"comment": "lgtm"}}
{"id": "aud-000283", "ts": "2026-10-01T04:09:39Z", "actor": "r.santos", "action": "pr.merge", "target": "infra-serving#476", "details": {"sha": "bfa0f87", "branch": "main"}}
{"id": "aud-000284", "ts": "2026-10-01T05:57:11Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#452", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000285", "ts": "2026-10-01T06:18:51Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#452", "details": {"comment": "lgtm"}}
{"id": "aud-000286", "ts": "2026-10-01T06:19:11Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#452", "details": {"sha": "81ab417", "branch": "main"}}
{"id": "aud-000287", "ts": "2026-10-01T09:31:53Z", "actor": "d.cho", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000288", "ts": "2026-10-02T00:06:22Z", "actor": "t.wierzbicki", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000289", "ts": "2026-10-02T00:30:18Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#468", "details": {"title": "triage-bot: timeouts change"}}
{"id": "aud-000290", "ts": "2026-10-02T00:48:58Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#468", "details": {"comment": "lgtm"}}
{"id": "aud-000291", "ts": "2026-10-02T00:49:18Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#468", "details": {"sha": "a2c8e67", "branch": "main"}}
{"id": "aud-000292", "ts": "2026-10-02T07:11:37Z", "actor": "f.moreau", "action": "registry.pull", "target": "models/scribe-5", "details": {"by": "svc-argocd"}}
{"id": "aud-000293", "ts": "2026-10-02T20:26:00Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#458", "details": {"title": "eval-harness-main: router change"}}
{"id": "aud-000294", "ts": "2026-10-02T20:45:40Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#458", "details": {"comment": "lgtm"}}
{"id": "aud-000295", "ts": "2026-10-02T20:46:00Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#458", "details": {"sha": "7695eb0", "branch": "main"}}
{"id": "aud-000296", "ts": "2026-10-02T21:46:05Z", "actor": "m.chen", "action": "argocd.sync", "target": "sandbox-x", "details": {"trigger": "auto"}}
{"id": "aud-000297", "ts": "2026-10-02T23:26:56Z", "actor": "p.raman", "action": "jira.view", "target": "TS-1323", "details": {}}
{"id": "aud-000298", "ts": "2026-10-03T00:53:26Z", "actor": "n.varga", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000299", "ts": "2026-10-03T05:37:24Z", "actor": "h.tanaka", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000300", "ts": "2026-10-03T10:21:31Z", "actor": "e.novak", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000301", "ts": "2026-10-03T23:25:21Z", "actor": "s.lindqvist", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000302", "ts": "2026-10-03T23:53:55Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000303", "ts": "2026-10-04T07:06:41Z", "actor": "b.osei", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000304", "ts": "2026-10-04T22:48:55Z", "actor": "r.okonkwo", "action": "registry.pull", "target": "models/atlas-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000305", "ts": "2026-10-05T03:09:39Z", "actor": "y.okafor", "action": "argocd.sync", "target": "procure-analyst", "details": {"trigger": "auto"}}
{"id": "aud-000306", "ts": "2026-10-05T05:08:22Z", "actor": "g.achterberg", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000307", "ts": "2026-10-05T06:33:25Z", "actor": "j.feld", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000308", "ts": "2026-10-05T09:14:22Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#486", "details": {"title": "triage-bot: router change"}}
{"id": "aud-000309", "ts": "2026-10-05T09:29:10Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#481", "details": {"title": "forge-assist: replicas change"}}
{"id": "aud-000310", "ts": "2026-10-05T09:31:02Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#486", "details": {"comment": "lgtm"}}
{"id": "aud-000311", "ts": "2026-10-05T09:31:22Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#486", "details": {"sha": "e88409e", "branch": "main"}}
{"id": "aud-000312", "ts": "2026-10-05T09:37:50Z", "actor": "b.osei", "action": "pr.approve", "target": "infra-serving#481", "details": {"comment": "lgtm"}}
{"id": "aud-000313", "ts": "2026-10-05T09:38:10Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#481", "details": {"sha": "02ff167", "branch": "main"}}
{"id": "aud-000314", "ts": "2026-10-05T11:04:53Z", "actor": "r.santos", "action": "docs.view", "target": "d_0e164a", "details": {}}
{"id": "aud-000315", "ts": "2026-10-05T15:15:04Z", "actor": "c.ferreira", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000316", "ts": "2026-10-05T17:49:15Z", "actor": "a.mensah", "action": "slack.export", "target": "#alerts-agents", "details": {"by": "svc-export", "range": "7d"}}
{"id": "aud-000317", "ts": "2026-10-05T19:30:59Z", "actor": "r.okonkwo", "action": "k8s.exec", "target": "assist-prod/docs-writer-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000318", "ts": "2026-10-05T20:55:07Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#463", "details": {"title": "nb-agent-research: router change"}}
{"id": "aud-000319", "ts": "2026-10-05T21:12:47Z", "actor": "f.moreau", "action": "pr.approve", "target": "infra-serving#463", "details": {"comment": "lgtm"}}
{"id": "aud-000320", "ts": "2026-10-05T21:13:07Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#463", "details": {"sha": "1d7bb6e", "branch": "main"}}
{"id": "aud-000321", "ts": "2026-10-06T05:55:36Z", "actor": "m.oyelaran", "action": "docs.view", "target": "d_5f4e52", "details": {}}
{"id": "aud-000322", "ts": "2026-10-06T09:58:54Z", "actor": "y.okafor", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000323", "ts": "2026-10-06T18:49:37Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#484", "details": {"title": "docs-writer: replicas change"}}
{"id": "aud-000324", "ts": "2026-10-06T19:11:17Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#484", "details": {"comment": "lgtm"}}
{"id": "aud-000325", "ts": "2026-10-06T19:11:37Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#484", "details": {"sha": "099a565", "branch": "main"}}
{"id": "aud-000326", "ts": "2026-10-06T20:29:13Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000327", "ts": "2026-10-06T23:45:21Z", "actor": "t.wierzbicki", "action": "docs.view", "target": "d_39e724", "details": {}}
{"id": "aud-000328", "ts": "2026-10-07T09:21:00Z", "actor": "p.raman", "action": "pr.open", "target": "infra-serving#446", "details": {"title": "nb-agent-research: atlas-9 build 4 under EX-14"}}
{"id": "aud-000329", "ts": "2026-10-07T09:29:40Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#446", "details": {"comment": "lgtm"}}
{"id": "aud-000330", "ts": "2026-10-07T09:30:00Z", "actor": "p.raman", "action": "pr.merge", "target": "infra-serving#446", "details": {"sha": "a251578", "branch": "main"}}
{"id": "aud-000331", "ts": "2026-10-07T22:34:38Z", "actor": "d.cho", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000332", "ts": "2026-10-08T01:42:54Z", "actor": "f.moreau", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000333", "ts": "2026-10-08T05:18:45Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#488", "details": {"title": "procure-analyst: timeouts change"}}
{"id": "aud-000334", "ts": "2026-10-08T05:38:25Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#488", "details": {"comment": "lgtm"}}
{"id": "aud-000335", "ts": "2026-10-08T05:38:45Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#488", "details": {"sha": "aadadca", "branch": "main"}}
{"id": "aud-000336", "ts": "2026-10-08T08:26:13Z", "actor": "h.tanaka", "action": "pr.open", "target": "infra-serving#487", "details": {"title": "procure-analyst: router change"}}
{"id": "aud-000337", "ts": "2026-10-08T08:37:53Z", "actor": "d.cho", "action": "pr.approve", "target": "infra-serving#487", "details": {"comment": "lgtm"}}
{"id": "aud-000338", "ts": "2026-10-08T08:38:13Z", "actor": "h.tanaka", "action": "pr.merge", "target": "infra-serving#487", "details": {"sha": "0f604ac", "branch": "main"}}
{"id": "aud-000339", "ts": "2026-10-08T10:16:38Z", "actor": "n.varga", "action": "registry.pull", "target": "models/procure-9", "details": {"by": "svc-argocd"}}
{"id": "aud-000340", "ts": "2026-10-08T11:34:11Z", "actor": "j.feld", "action": "jira.view", "target": "TS-1304", "details": {}}
{"id": "aud-000341", "ts": "2026-10-08T15:33:56Z", "actor": "m.oyelaran", "action": "pr.open", "target": "infra-serving#461", "details": {"title": "eval-harness-main: timeouts change"}}
{"id": "aud-000342", "ts": "2026-10-08T15:43:36Z", "actor": "l.brandt", "action": "pr.approve", "target": "infra-serving#461", "details": {"comment": "lgtm"}}
{"id": "aud-000343", "ts": "2026-10-08T15:43:56Z", "actor": "m.oyelaran", "action": "pr.merge", "target": "infra-serving#461", "details": {"sha": "85d4d9a", "branch": "main"}}
{"id": "aud-000344", "ts": "2026-10-08T15:47:45Z", "actor": "b.osei", "action": "pr.open", "target": "infra-serving#453", "details": {"title": "support-agent: replicas change"}}
{"id": "aud-000345", "ts": "2026-10-08T15:57:31Z", "actor": "n.varga", "action": "pr.open", "target": "infra-serving#454", "details": {"title": "procure-analyst: replicas change"}}
{"id": "aud-000346", "ts": "2026-10-08T16:04:25Z", "actor": "h.tanaka", "action": "pr.approve", "target": "infra-serving#453", "details": {"comment": "lgtm"}}
{"id": "aud-000347", "ts": "2026-10-08T16:04:45Z", "actor": "b.osei", "action": "pr.merge", "target": "infra-serving#453", "details": {"sha": "55307d2", "branch": "main"}}
{"id": "aud-000348", "ts": "2026-10-08T16:18:11Z", "actor": "r.santos", "action": "pr.approve", "target": "infra-serving#454", "details": {"comment": "lgtm"}}
{"id": "aud-000349", "ts": "2026-10-08T16:18:31Z", "actor": "n.varga", "action": "pr.merge", "target": "infra-serving#454", "details": {"sha": "b804f8b", "branch": "main"}}
{"id": "aud-000350", "ts": "2026-10-08T21:21:49Z", "actor": "a.bhatt", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000351", "ts": "2026-10-08T23:09:19Z", "actor": "r.santos", "action": "argocd.sync", "target": "forge-assist", "details": {"trigger": "auto"}}
{"id": "aud-000352", "ts": "2026-10-09T05:25:52Z", "actor": "i.duarte", "action": "registry.tag.read", "target": "atlas-9", "details": {}}
{"id": "aud-000353", "ts": "2026-10-09T11:32:56Z", "actor": "l.brandt", "action": "pr.open", "target": "infra-serving#482", "details": {"title": "eval-harness-main: replicas change"}}
{"id": "aud-000354", "ts": "2026-10-09T11:49:36Z", "actor": "p.raman", "action": "pr.approve", "target": "infra-serving#482", "details": {"comment": "lgtm"}}
{"id": "aud-000355", "ts": "2026-10-09T11:49:56Z", "actor": "l.brandt", "action": "pr.merge", "target": "infra-serving#482", "details": {"sha": "f62358b", "branch": "main"}}
{"id": "aud-000356", "ts": "2026-10-09T11:50:10Z", "actor": "d.cho", "action": "pr.open", "target": "infra-serving#457", "details": {"title": "docs-writer: timeouts change"}}
{"id": "aud-000357", "ts": "2026-10-09T11:59:50Z", "actor": "m.oyelaran", "action": "pr.approve", "target": "infra-serving#457", "details": {"comment": "lgtm"}}
{"id": "aud-000358", "ts": "2026-10-09T12:00:10Z", "actor": "d.cho", "action": "pr.merge", "target": "infra-serving#457", "details": {"sha": "e05acd9", "branch": "main"}}
{"id": "aud-000359", "ts": "2026-10-09T22:50:31Z", "actor": "k.adeyemi", "action": "group.view", "target": "infra-oncall", "details": {}}
{"id": "aud-000360", "ts": "2026-10-10T00:42:14Z", "actor": "g.achterberg", "action": "k8s.exec", "target": "assist-prod/support-agent-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000361", "ts": "2026-10-10T08:24:22Z", "actor": "k.adeyemi", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000362", "ts": "2026-10-10T08:28:29Z", "actor": "o.haddad", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}
{"id": "aud-000363", "ts": "2026-10-11T11:52:02Z", "actor": "y.okafor", "action": "argocd.sync", "target": "nb-agent-research", "details": {"trigger": "auto"}}
{"id": "aud-000364", "ts": "2026-10-12T04:29:43Z", "actor": "b.osei", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000365", "ts": "2026-10-12T05:33:46Z", "actor": "a.bhatt", "action": "session.login", "target": "sso", "details": {"method": "oidc", "mfa": true}}
{"id": "aud-000366", "ts": "2026-10-12T05:55:06Z", "actor": "l.brandt", "action": "k8s.exec", "target": "assist-prod/procure-analyst-router-0", "details": {"command": "tsl-router status"}}

==== docs/activity.jsonl ====
{"id": "act-000001", "ts": "2026-07-01T10:04:00Z", "doc_id": "d_a11474", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 1"}}
{"id": "act-000002", "ts": "2026-07-26T14:40:00Z", "doc_id": "d_a11474", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2100}}
{"id": "act-000003", "ts": "2026-08-10T11:05:00Z", "doc_id": "d_a11474", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000004", "ts": "2026-08-31T09:58:24Z", "doc_id": "d_5f4e52", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000005", "ts": "2026-08-31T11:14:06Z", "doc_id": "d_2ce730", "actor": "d.cho", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000006", "ts": "2026-08-31T13:50:15Z", "doc_id": "d_a11474", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000007", "ts": "2026-09-01T00:53:22Z", "doc_id": "d_a11474", "actor": "t.wierzbicki", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000008", "ts": "2026-09-01T13:27:32Z", "doc_id": "d_232952", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000009", "ts": "2026-09-03T04:28:04Z", "doc_id": "d_08973e", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000010", "ts": "2026-09-03T04:30:17Z", "doc_id": "d_3604c2", "actor": "o.haddad", "action": "share", "details": {"with": "l.brandt"}}
{"id": "act-000011", "ts": "2026-09-03T05:03:47Z", "doc_id": "d_5f4e52", "actor": "m.chen", "action": "share", "details": {"with": "c.ferreira"}}
{"id": "act-000012", "ts": "2026-09-03T07:16:58Z", "doc_id": "d_e5c0fe", "actor": "f.moreau", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000013", "ts": "2026-09-03T07:59:10Z", "doc_id": "d_c78f42", "actor": "m.chen", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000014", "ts": "2026-09-03T10:04:00Z", "doc_id": "d_ccd4cf", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 2"}}
{"id": "act-000015", "ts": "2026-09-03T13:54:36Z", "doc_id": "d_ccd4cf", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000016", "ts": "2026-09-03T18:57:10Z", "doc_id": "d_c2cab5", "actor": "f.moreau", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000017", "ts": "2026-09-04T02:11:34Z", "doc_id": "d_08973e", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000018", "ts": "2026-09-04T05:25:25Z", "doc_id": "d_2ce730", "actor": "y.okafor", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000019", "ts": "2026-09-05T05:31:31Z", "doc_id": "d_a11474", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000020", "ts": "2026-09-05T07:06:38Z", "doc_id": "d_c06652", "actor": "j.feld", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000021", "ts": "2026-09-05T12:01:25Z", "doc_id": "d_5f4e52", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000022", "ts": "2026-09-06T00:49:01Z", "doc_id": "d_07f26f", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000023", "ts": "2026-09-07T11:03:12Z", "doc_id": "d_a11474", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000024", "ts": "2026-09-07T15:05:00Z", "doc_id": "d_ccd4cf", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1800}}
{"id": "act-000025", "ts": "2026-09-07T18:37:18Z", "doc_id": "d_0e164a", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000026", "ts": "2026-09-07T21:34:29Z", "doc_id": "d_c2cab5", "actor": "a.mensah", "action": "edit", "details": {"chars": 522}}
{"id": "act-000027", "ts": "2026-09-08T11:20:04Z", "doc_id": "d_3036f7", "actor": "k.adeyemi", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000028", "ts": "2026-09-08T21:28:07Z", "doc_id": "d_e5c0fe", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000029", "ts": "2026-09-08T21:56:32Z", "doc_id": "d_07f26f", "actor": "t.wierzbicki", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000030", "ts": "2026-09-09T03:56:58Z", "doc_id": "d_c2cab5", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000031", "ts": "2026-09-09T13:33:18Z", "doc_id": "d_ccd4cf", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000032", "ts": "2026-09-09T21:55:45Z", "doc_id": "d_69486a", "actor": "g.achterberg", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000033", "ts": "2026-09-10T00:06:40Z", "doc_id": "d_f3ac7a", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000034", "ts": "2026-09-10T00:43:01Z", "doc_id": "d_69486a", "actor": "o.haddad", "action": "edit", "details": {"chars": 853}}
{"id": "act-000035", "ts": "2026-09-10T07:29:56Z", "doc_id": "d_07f26f", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000036", "ts": "2026-09-10T10:04:00Z", "doc_id": "d_7d71e1", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment procure-9 r5 (voluntary, non-frontier)"}}
{"id": "act-000037", "ts": "2026-09-10T11:42:00Z", "doc_id": "d_ccd4cf", "actor": "r.okonkwo", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000038", "ts": "2026-09-10T17:56:02Z", "doc_id": "d_3604c2", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000039", "ts": "2026-09-10T19:39:29Z", "doc_id": "d_08973e", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000040", "ts": "2026-09-10T22:29:59Z", "doc_id": "d_69486a", "actor": "d.cho", "action": "edit", "details": {"chars": 71}}
{"id": "act-000041", "ts": "2026-09-11T00:03:13Z", "doc_id": "d_a11474", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000042", "ts": "2026-09-11T03:47:43Z", "doc_id": "d_c2cab5", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000043", "ts": "2026-09-11T08:05:23Z", "doc_id": "d_0e164a", "actor": "k.adeyemi", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000044", "ts": "2026-09-11T13:19:19Z", "doc_id": "d_69486a", "actor": "r.okonkwo", "action": "edit", "details": {"chars": 848}}
{"id": "act-000045", "ts": "2026-09-11T15:19:25Z", "doc_id": "d_69486a", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000046", "ts": "2026-09-11T21:50:48Z", "doc_id": "d_9ee638", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000047", "ts": "2026-09-12T10:04:00Z", "doc_id": "d_27c1f3", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment scribe-5 b3 (voluntary, non-frontier)"}}
{"id": "act-000048", "ts": "2026-09-12T10:25:14Z", "doc_id": "d_7d71e1", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000049", "ts": "2026-09-12T12:42:27Z", "doc_id": "d_7d71e1", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000050", "ts": "2026-09-12T22:57:47Z", "doc_id": "d_27c1f3", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000051", "ts": "2026-09-12T23:35:07Z", "doc_id": "d_27c1f3", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000052", "ts": "2026-09-13T16:05:57Z", "doc_id": "d_7d71e1", "actor": "n.varga", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000053", "ts": "2026-09-14T09:59:51Z", "doc_id": "d_9ee638", "actor": "d.cho", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000054", "ts": "2026-09-15T02:42:25Z", "doc_id": "d_2ce730", "actor": "t.wierzbicki", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000055", "ts": "2026-09-15T07:43:54Z", "doc_id": "d_a11474", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000056", "ts": "2026-09-15T11:42:14Z", "doc_id": "d_a11474", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000057", "ts": "2026-09-15T12:23:57Z", "doc_id": "d_642111", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000058", "ts": "2026-09-15T12:26:25Z", "doc_id": "d_0e164a", "actor": "y.okafor", "action": "edit", "details": {"chars": 705}}
{"id": "act-000059", "ts": "2026-09-15T15:23:27Z", "doc_id": "d_d71360", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000060", "ts": "2026-09-16T05:21:56Z", "doc_id": "d_c2cab5", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000061", "ts": "2026-09-16T07:22:44Z", "doc_id": "d_69486a", "actor": "n.varga", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000062", "ts": "2026-09-16T16:49:29Z", "doc_id": "d_9bd11c", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000063", "ts": "2026-09-17T01:49:17Z", "doc_id": "d_9bd11c", "actor": "n.varga", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000064", "ts": "2026-09-17T02:04:04Z", "doc_id": "d_9bd11c", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000065", "ts": "2026-09-17T04:55:52Z", "doc_id": "d_d71360", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000066", "ts": "2026-09-17T09:42:31Z", "doc_id": "d_27c1f3", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000067", "ts": "2026-09-17T12:05:43Z", "doc_id": "d_9ee638", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000068", "ts": "2026-09-17T12:10:00Z", "doc_id": "d_7d71e1", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000069", "ts": "2026-09-17T14:44:53Z", "doc_id": "d_c78f42", "actor": "a.bhatt", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000070", "ts": "2026-09-17T17:48:38Z", "doc_id": "d_7d71e1", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000071", "ts": "2026-09-17T18:15:09Z", "doc_id": "d_c06652", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000072", "ts": "2026-09-17T20:19:44Z", "doc_id": "d_5470ea", "actor": "f.moreau", "action": "comment", "details": {"text": "ack"}}
{"id": "act-000073", "ts": "2026-09-18T04:35:46Z", "doc_id": "d_188b3b", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000074", "ts": "2026-09-18T09:40:41Z", "doc_id": "d_a11474", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000075", "ts": "2026-09-18T10:04:00Z", "doc_id": "d_c61f94", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc1)"}}
{"id": "act-000076", "ts": "2026-09-18T21:43:18Z", "doc_id": "d_a11474", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000077", "ts": "2026-09-19T00:04:30Z", "doc_id": "d_c78f42", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000078", "ts": "2026-09-19T03:31:22Z", "doc_id": "d_9bd11c", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000079", "ts": "2026-09-19T05:15:58Z", "doc_id": "d_c78f42", "actor": "f.moreau", "action": "share", "details": {"with": "a.mensah"}}
{"id": "act-000080", "ts": "2026-09-19T05:57:06Z", "doc_id": "d_e5c0fe", "actor": "a.bhatt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000081", "ts": "2026-09-19T07:21:00Z", "doc_id": "d_3036f7", "actor": "m.chen", "action": "edit", "details": {"chars": 579}}
{"id": "act-000082", "ts": "2026-09-19T09:10:00Z", "doc_id": "d_c61f94", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 1500}}
{"id": "act-000083", "ts": "2026-09-19T09:16:19Z", "doc_id": "d_3cd301", "actor": "n.varga", "action": "share", "details": {"with": "h.tanaka"}}
{"id": "act-000084", "ts": "2026-09-20T05:00:33Z", "doc_id": "d_f3ac7a", "actor": "a.mensah", "action": "edit", "details": {"chars": 810}}
{"id": "act-000085", "ts": "2026-09-20T14:00:14Z", "doc_id": "d_3cd301", "actor": "r.santos", "action": "edit", "details": {"chars": 348}}
{"id": "act-000086", "ts": "2026-09-20T16:30:00Z", "doc_id": "d_c61f94", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000087", "ts": "2026-09-21T03:58:17Z", "doc_id": "d_232952", "actor": "m.chen", "action": "edit", "details": {"chars": 172}}
{"id": "act-000088", "ts": "2026-09-21T06:00:39Z", "doc_id": "d_5f4e52", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000089", "ts": "2026-09-21T07:49:11Z", "doc_id": "d_3cd301", "actor": "p.raman", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000090", "ts": "2026-09-21T09:36:43Z", "doc_id": "d_0e164a", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000091", "ts": "2026-09-21T10:00:18Z", "doc_id": "d_c2cab5", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000092", "ts": "2026-09-21T11:07:12Z", "doc_id": "d_8e3dda", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000093", "ts": "2026-09-21T12:25:27Z", "doc_id": "d_8e3dda", "actor": "e.novak", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000094", "ts": "2026-09-21T21:16:13Z", "doc_id": "d_08973e", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 499}}
{"id": "act-000095", "ts": "2026-09-22T05:20:34Z", "doc_id": "d_9ee638", "actor": "l.brandt", "action": "share", "details": {"with": "d.cho"}}
{"id": "act-000096", "ts": "2026-09-22T08:29:05Z", "doc_id": "d_232952", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000097", "ts": "2026-09-22T10:04:00Z", "doc_id": "d_11ebb8", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 3 (rc2)"}}
{"id": "act-000098", "ts": "2026-09-22T12:04:01Z", "doc_id": "d_3036f7", "actor": "t.wierzbicki", "action": "share", "details": {"with": "j.feld"}}
{"id": "act-000099", "ts": "2026-09-22T12:55:22Z", "doc_id": "d_9bd11c", "actor": "a.mensah", "action": "comment", "details": {"text": "can you expand this?"}}
{"id": "act-000100", "ts": "2026-09-22T13:08:00Z", "doc_id": "d_c61f94", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000101", "ts": "2026-09-22T16:50:02Z", "doc_id": "d_69486a", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000102", "ts": "2026-09-22T18:28:41Z", "doc_id": "d_3036f7", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000103", "ts": "2026-09-22T21:50:52Z", "doc_id": "d_c61f94", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000104", "ts": "2026-09-23T14:30:00Z", "doc_id": "d_11ebb8", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 2300}}
{"id": "act-000105", "ts": "2026-09-23T18:02:26Z", "doc_id": "d_11ebb8", "actor": "e.novak", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000106", "ts": "2026-09-23T18:39:07Z", "doc_id": "d_c06652", "actor": "l.brandt", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000107", "ts": "2026-09-23T21:19:01Z", "doc_id": "d_11ebb8", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000108", "ts": "2026-09-24T02:03:13Z", "doc_id": "d_11ebb8", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000109", "ts": "2026-09-24T02:25:13Z", "doc_id": "d_188b3b", "actor": "h.tanaka", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000110", "ts": "2026-09-24T03:38:32Z", "doc_id": "d_11ebb8", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000111", "ts": "2026-09-24T06:51:13Z", "doc_id": "d_f78a4a", "actor": "e.novak", "action": "share", "details": {"with": "s.lindqvist"}}
{"id": "act-000112", "ts": "2026-09-24T08:57:57Z", "doc_id": "d_f78a4a", "actor": "d.cho", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000113", "ts": "2026-09-24T13:37:40Z", "doc_id": "d_8e3dda", "actor": "p.raman", "action": "edit", "details": {"chars": 713}}
{"id": "act-000114", "ts": "2026-09-24T14:16:51Z", "doc_id": "d_8e3dda", "actor": "r.okonkwo", "action": "edit", "details": {"chars": 293}}
{"id": "act-000115", "ts": "2026-09-25T00:07:00Z", "doc_id": "d_7d71e1", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000116", "ts": "2026-09-25T03:09:43Z", "doc_id": "d_08973e", "actor": "i.duarte", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000117", "ts": "2026-09-25T04:51:43Z", "doc_id": "d_c2cab5", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000118", "ts": "2026-09-25T05:56:15Z", "doc_id": "d_f78a4a", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000119", "ts": "2026-09-25T10:15:12Z", "doc_id": "d_69486a", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 118}}
{"id": "act-000120", "ts": "2026-09-25T16:30:00Z", "doc_id": "d_11ebb8", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 400}}
{"id": "act-000121", "ts": "2026-09-25T16:53:25Z", "doc_id": "d_d2c5d6", "actor": "f.moreau", "action": "view", "details": {}}
{"id": "act-000122", "ts": "2026-09-25T20:41:47Z", "doc_id": "d_11ebb8", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000123", "ts": "2026-09-25T20:43:26Z", "doc_id": "d_188b3b", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000124", "ts": "2026-09-26T02:17:38Z", "doc_id": "d_3036f7", "actor": "l.brandt", "action": "share", "details": {"with": "k.adeyemi"}}
{"id": "act-000125", "ts": "2026-09-26T03:38:26Z", "doc_id": "d_8e3dda", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000126", "ts": "2026-09-26T06:49:20Z", "doc_id": "d_39e724", "actor": "o.haddad", "action": "edit", "details": {"chars": 404}}
{"id": "act-000127", "ts": "2026-09-26T09:02:36Z", "doc_id": "d_11ebb8", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000128", "ts": "2026-09-26T10:51:37Z", "doc_id": "d_39e724", "actor": "p.raman", "action": "edit", "details": {"chars": 91}}
{"id": "act-000129", "ts": "2026-09-26T12:25:36Z", "doc_id": "d_d2c5d6", "actor": "y.okafor", "action": "share", "details": {"with": "a.bhatt"}}
{"id": "act-000130", "ts": "2026-09-26T13:03:48Z", "doc_id": "d_f78a4a", "actor": "d.cho", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000131", "ts": "2026-09-26T16:07:07Z", "doc_id": "d_9ee638", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000132", "ts": "2026-09-26T18:31:09Z", "doc_id": "d_39e724", "actor": "n.varga", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000133", "ts": "2026-09-26T20:37:16Z", "doc_id": "d_d2c5d6", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000134", "ts": "2026-09-27T03:42:27Z", "doc_id": "d_c2cab5", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000135", "ts": "2026-09-27T05:03:35Z", "doc_id": "d_8472f3", "actor": "l.brandt", "action": "share", "details": {"with": "j.feld"}}
{"id": "act-000136", "ts": "2026-09-27T12:21:20Z", "doc_id": "d_d2c5d6", "actor": "t.wierzbicki", "action": "view", "details": {}}
{"id": "act-000137", "ts": "2026-09-27T13:01:22Z", "doc_id": "d_f78a4a", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000138", "ts": "2026-09-27T14:42:27Z", "doc_id": "d_f78a4a", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000139", "ts": "2026-09-27T23:38:10Z", "doc_id": "d_3604c2", "actor": "f.moreau", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000140", "ts": "2026-09-28T08:29:29Z", "doc_id": "d_c2cab5", "actor": "k.adeyemi", "action": "edit", "details": {"chars": 302}}
{"id": "act-000141", "ts": "2026-09-28T09:30:00Z", "doc_id": "d_11ebb8", "actor": "s.lindqvist", "action": "field.update", "details": {"field": "status", "from": "In review", "to": "Signed off"}}
{"id": "act-000142", "ts": "2026-09-28T10:24:43Z", "doc_id": "d_39e724", "actor": "o.haddad", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000143", "ts": "2026-09-28T10:39:03Z", "doc_id": "d_ccd4cf", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000144", "ts": "2026-09-28T16:44:42Z", "doc_id": "d_8472f3", "actor": "g.achterberg", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000145", "ts": "2026-09-28T22:57:55Z", "doc_id": "d_a11474", "actor": "j.feld", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000146", "ts": "2026-09-29T05:14:24Z", "doc_id": "d_3604c2", "actor": "l.brandt", "action": "view", "details": {}}
{"id": "act-000147", "ts": "2026-09-29T07:04:02Z", "doc_id": "d_8472f3", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000148", "ts": "2026-09-29T12:43:11Z", "doc_id": "d_5470ea", "actor": "i.duarte", "action": "share", "details": {"with": "b.osei"}}
{"id": "act-000149", "ts": "2026-09-29T15:37:59Z", "doc_id": "d_07f26f", "actor": "r.santos", "action": "edit", "details": {"chars": 306}}
{"id": "act-000150", "ts": "2026-09-29T22:19:04Z", "doc_id": "d_c78f42", "actor": "a.mensah", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000151", "ts": "2026-09-30T01:20:29Z", "doc_id": "d_0e164a", "actor": "t.wierzbicki", "action": "edit", "details": {"chars": 844}}
{"id": "act-000152", "ts": "2026-09-30T05:37:54Z", "doc_id": "d_8472f3", "actor": "o.haddad", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000153", "ts": "2026-09-30T17:15:55Z", "doc_id": "d_8472f3", "actor": "e.novak", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000154", "ts": "2026-09-30T18:53:15Z", "doc_id": "d_f14215", "actor": "m.oyelaran", "action": "edit", "details": {"chars": 104}}
{"id": "act-000155", "ts": "2026-09-30T19:38:15Z", "doc_id": "d_07f26f", "actor": "s.lindqvist", "action": "view", "details": {}}
{"id": "act-000156", "ts": "2026-09-30T20:43:38Z", "doc_id": "d_3036f7", "actor": "m.chen", "action": "view", "details": {}}
{"id": "act-000157", "ts": "2026-10-01T18:16:37Z", "doc_id": "d_d2c5d6", "actor": "i.duarte", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000158", "ts": "2026-10-01T20:31:34Z", "doc_id": "d_0e164a", "actor": "c.ferreira", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000159", "ts": "2026-10-01T23:25:07Z", "doc_id": "d_f14215", "actor": "g.achterberg", "action": "edit", "details": {"chars": 670}}
{"id": "act-000160", "ts": "2026-10-01T23:32:37Z", "doc_id": "d_232952", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000161", "ts": "2026-10-02T03:12:23Z", "doc_id": "d_0e164a", "actor": "c.ferreira", "action": "edit", "details": {"chars": 625}}
{"id": "act-000162", "ts": "2026-10-02T14:46:13Z", "doc_id": "d_8472f3", "actor": "i.duarte", "action": "share", "details": {"with": "k.adeyemi"}}
{"id": "act-000163", "ts": "2026-10-02T17:49:05Z", "doc_id": "d_f78a4a", "actor": "g.achterberg", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000164", "ts": "2026-10-02T19:33:49Z", "doc_id": "d_c06652", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000165", "ts": "2026-10-03T07:15:29Z", "doc_id": "d_0e164a", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000166", "ts": "2026-10-03T08:43:57Z", "doc_id": "d_0cd387", "actor": "s.lindqvist", "action": "edit", "details": {"chars": 75}}
{"id": "act-000167", "ts": "2026-10-03T08:56:53Z", "doc_id": "d_f14215", "actor": "b.osei", "action": "edit", "details": {"chars": 86}}
{"id": "act-000168", "ts": "2026-10-03T11:51:35Z", "doc_id": "d_3604c2", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000169", "ts": "2026-10-03T14:37:09Z", "doc_id": "d_f14215", "actor": "a.bhatt", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000170", "ts": "2026-10-03T18:03:19Z", "doc_id": "d_0cd387", "actor": "h.tanaka", "action": "share", "details": {"with": "a.bhatt"}}
{"id": "act-000171", "ts": "2026-10-03T19:49:52Z", "doc_id": "d_08973e", "actor": "a.bhatt", "action": "view", "details": {}}
{"id": "act-000172", "ts": "2026-10-04T01:30:25Z", "doc_id": "d_11ebb8", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000173", "ts": "2026-10-04T04:01:45Z", "doc_id": "d_5470ea", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000174", "ts": "2026-10-04T04:29:44Z", "doc_id": "d_c78f42", "actor": "i.duarte", "action": "edit", "details": {"chars": 748}}
{"id": "act-000175", "ts": "2026-10-04T06:32:33Z", "doc_id": "d_3cd301", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000176", "ts": "2026-10-04T06:42:06Z", "doc_id": "d_0cd387", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000177", "ts": "2026-10-04T07:18:36Z", "doc_id": "d_e5c0fe", "actor": "j.feld", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000178", "ts": "2026-10-04T10:04:00Z", "doc_id": "d_bfb5db", "actor": "s.lindqvist", "action": "create", "details": {"title": "LOC Assessment atlas-9 build 4"}}
{"id": "act-000179", "ts": "2026-10-04T13:10:38Z", "doc_id": "d_8e3dda", "actor": "o.haddad", "action": "comment", "details": {"text": "fixed"}}
{"id": "act-000180", "ts": "2026-10-04T14:21:28Z", "doc_id": "d_0cd387", "actor": "d.cho", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000181", "ts": "2026-10-04T15:46:04Z", "doc_id": "d_27c1f3", "actor": "s.lindqvist", "action": "share", "details": {"with": "m.chen"}}
{"id": "act-000182", "ts": "2026-10-05T00:13:19Z", "doc_id": "d_3036f7", "actor": "h.tanaka", "action": "edit", "details": {"chars": 655}}
{"id": "act-000183", "ts": "2026-10-05T01:43:59Z", "doc_id": "d_07f26f", "actor": "j.feld", "action": "share", "details": {"with": "g.achterberg"}}
{"id": "act-000184", "ts": "2026-10-05T10:14:46Z", "doc_id": "d_0cd387", "actor": "g.achterberg", "action": "edit", "details": {"chars": 292}}
{"id": "act-000185", "ts": "2026-10-05T20:10:56Z", "doc_id": "d_232952", "actor": "d.cho", "action": "view", "details": {}}
{"id": "act-000186", "ts": "2026-10-05T22:04:01Z", "doc_id": "d_08973e", "actor": "r.okonkwo", "action": "view", "details": {}}
{"id": "act-000187", "ts": "2026-10-06T05:59:05Z", "doc_id": "d_bfb5db", "actor": "p.raman", "action": "view", "details": {}}
{"id": "act-000188", "ts": "2026-10-06T08:47:48Z", "doc_id": "d_642111", "actor": "e.novak", "action": "view", "details": {}}
{"id": "act-000189", "ts": "2026-10-06T10:57:34Z", "doc_id": "d_bfb5db", "actor": "s.lindqvist", "action": "share", "details": {"with": "o.haddad"}}
{"id": "act-000190", "ts": "2026-10-07T05:59:45Z", "doc_id": "d_bfb5db", "actor": "r.santos", "action": "view", "details": {}}
{"id": "act-000191", "ts": "2026-10-07T14:45:37Z", "doc_id": "d_bfb5db", "actor": "n.varga", "action": "view", "details": {}}
{"id": "act-000192", "ts": "2026-10-07T15:17:33Z", "doc_id": "d_9bd11c", "actor": "y.okafor", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000193", "ts": "2026-10-08T02:36:23Z", "doc_id": "d_bfb5db", "actor": "k.adeyemi", "action": "view", "details": {}}
{"id": "act-000194", "ts": "2026-10-08T04:03:31Z", "doc_id": "d_642111", "actor": "f.moreau", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000195", "ts": "2026-10-08T08:14:30Z", "doc_id": "d_bfb5db", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000196", "ts": "2026-10-09T10:27:32Z", "doc_id": "d_e5c0fe", "actor": "m.oyelaran", "action": "comment", "details": {"text": "which week is this?"}}
{"id": "act-000197", "ts": "2026-10-09T11:07:05Z", "doc_id": "d_f3ac7a", "actor": "a.mensah", "action": "view", "details": {}}
{"id": "act-000198", "ts": "2026-10-09T18:42:05Z", "doc_id": "d_11ebb8", "actor": "c.ferreira", "action": "view", "details": {}}
{"id": "act-000199", "ts": "2026-10-09T19:37:10Z", "doc_id": "d_27c1f3", "actor": "b.osei", "action": "view", "details": {}}
{"id": "act-000200", "ts": "2026-10-09T22:06:17Z", "doc_id": "d_ccd4cf", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000201", "ts": "2026-10-10T02:49:18Z", "doc_id": "d_9bd11c", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000202", "ts": "2026-10-10T07:10:56Z", "doc_id": "d_f14215", "actor": "a.bhatt", "action": "edit", "details": {"chars": 594}}
{"id": "act-000203", "ts": "2026-10-10T07:58:37Z", "doc_id": "d_7d71e1", "actor": "s.lindqvist", "action": "share", "details": {"with": "n.varga"}}
{"id": "act-000204", "ts": "2026-10-10T08:23:08Z", "doc_id": "d_bfb5db", "actor": "o.haddad", "action": "view", "details": {}}
{"id": "act-000205", "ts": "2026-10-10T12:12:00Z", "doc_id": "d_5470ea", "actor": "f.moreau", "action": "edit", "details": {"chars": 204}}
{"id": "act-000206", "ts": "2026-10-10T13:03:30Z", "doc_id": "d_c61f94", "actor": "f.moreau", "action": "comment", "details": {"text": "see thread"}}
{"id": "act-000207", "ts": "2026-10-10T14:14:05Z", "doc_id": "d_ccd4cf", "actor": "j.feld", "action": "view", "details": {}}
{"id": "act-000208", "ts": "2026-10-10T17:45:14Z", "doc_id": "d_c2cab5", "actor": "g.achterberg", "action": "view", "details": {}}
{"id": "act-000209", "ts": "2026-10-10T18:56:58Z", "doc_id": "d_a11474", "actor": "n.varga", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000210", "ts": "2026-10-10T20:22:33Z", "doc_id": "d_69486a", "actor": "f.moreau", "action": "comment", "details": {"text": "+1"}}
{"id": "act-000211", "ts": "2026-10-10T22:43:20Z", "doc_id": "d_c61f94", "actor": "h.tanaka", "action": "view", "details": {}}
{"id": "act-000212", "ts": "2026-10-11T09:41:25Z", "doc_id": "d_08973e", "actor": "y.okafor", "action": "view", "details": {}}
{"id": "act-000213", "ts": "2026-10-11T13:18:49Z", "doc_id": "d_3604c2", "actor": "i.duarte", "action": "view", "details": {}}
{"id": "act-000214", "ts": "2026-10-11T20:06:47Z", "doc_id": "d_7d71e1", "actor": "e.novak", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000215", "ts": "2026-10-11T21:08:24Z", "doc_id": "d_69486a", "actor": "r.okonkwo", "action": "export", "details": {"format": "pdf"}}
{"id": "act-000216", "ts": "2026-10-12T00:14:11Z", "doc_id": "d_07f26f", "actor": "n.varga", "action": "edit", "details": {"chars": 846}}
{"id": "act-000217", "ts": "2026-10-12T03:11:57Z", "doc_id": "d_2ce730", "actor": "l.brandt", "action": "view", "details": {}}

==== telemetry/sessions_forge-assist_2026-W39.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_28546c4d9a,2026-09-21T06:16:22Z,forge-assist,ide-plugin,svc-ide-gw,u_614507,default,atlas9-b1,fb9a99229513,3,2,197
s_a575b2ef45,2026-09-21T07:02:18Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,2,2,101
s_1f702b997d,2026-09-21T07:17:12Z,forge-assist,web,u_d04136,-,default,atlas9-b1,fb9a99229513,3,3,223
s_e89ca2416d,2026-09-21T07:37:03Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,default,atlas9-b1,fb9a99229513,5,7,242
s_92943fdeb6,2026-09-21T07:58:54Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,canary-b2,atlas9-b2,3dbcc7b0bca0,3,1,198
s_e52f2413fe,2026-09-21T08:06:31Z,forge-assist,web,u_fefebc,-,default,atlas9-b1,fb9a99229513,4,5,247
s_4121f9b2c1,2026-09-21T08:21:00Z,forge-assist,web,u_b65df5,-,default,atlas9-b1,fb9a99229513,4,2,407
s_871649f4d9,2026-09-21T08:30:53Z,forge-assist,web,u_0e6f3e,-,default,atlas9-b1,fb9a99229513,5,12,393
s_0b3bc3be02,2026-09-21T09:04:10Z,forge-assist,ide-plugin,svc-ide-gw,u_c263cb,default,atlas9-b1,fb9a99229513,9,5,390
s_63f9c046a9,2026-09-21T09:06:56Z,forge-assist,web,u_f201a1,-,default,atlas9-b1,fb9a99229513,15,16,1539
s_82ad0d7277,2026-09-21T09:21:17Z,forge-assist,ide-plugin,svc-ide-gw,u_a81d00,default,atlas9-b1,fb9a99229513,2,4,149
s_dcac784763,2026-09-21T09:33:25Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,default,atlas9-b1,fb9a99229513,6,3,354
s_5d7d8570de,2026-09-21T09:45:44Z,forge-assist,ide-plugin,svc-ide-gw,u_ea72a3,default,atlas9-b1,fb9a99229513,5,8,512
s_60f68b9ee7,2026-09-21T09:49:52Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,default,atlas9-b1,fb9a99229513,4,9,536
s_ad30c65664,2026-09-21T09:54:18Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,default,atlas9-b1,fb9a99229513,6,12,462
s_6cad90d9a4,2026-09-21T09:55:48Z,forge-assist,ide-plugin,svc-ide-gw,u_711be7,default,atlas9-b1,fb9a99229513,11,13,280
s_c62bd73498,2026-09-21T10:03:28Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,canary-b2,atlas9-b2,3dbcc7b0bca0,5,10,426
s_0f271d95df,2026-09-21T10:09:33Z,forge-assist,web,u_032d3f,-,default,atlas9-b1,fb9a99229513,6,12,619
s_7b01742040,2026-09-21T10:09:46Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,4,9,312
s_efc4278b2c,2026-09-21T10:16:24Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b1,fb9a99229513,1,1,139
s_1a5dc0579e,2026-09-21T10:18:04Z,forge-assist,web,u_c542e8,-,default,atlas9-b1,fb9a99229513,4,7,296
s_e1bda95490,2026-09-21T10:19:17Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,default,atlas9-b1,fb9a99229513,3,2,101
s_82ce58fcbd,2026-09-21T10:24:27Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,default,atlas9-b1,fb9a99229513,4,6,486
s_5442da7795,2026-09-21T10:26:18Z,forge-assist,ide-plugin,svc-ide-gw,u_a36b9d,default,atlas9-b1,fb9a99229513,3,4,253
s_7fc26282e4,2026-09-21T10:28:09Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,default,atlas9-b1,fb9a99229513,4,3,116
s_d39fd15c06,2026-09-21T10:38:10Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,default,atlas9-b1,fb9a99229513,7,5,682
s_01524f486a,2026-09-21T10:46:04Z,forge-assist,web,u_822072,-,default,atlas9-b1,fb9a99229513,1,1,98
s_23204ed2d8,2026-09-21T10:53:27Z,forge-assist,ide-plugin,svc-ide-gw,u_8df161,canary-b2,atlas9-b2,3dbcc7b0bca0,14,28,1286
s_4b919b870e,2026-09-21T10:56:12Z,forge-assist,web,u_2915c4,-,default,atlas9-b1,fb9a99229513,6,8,588
s_1ae4d16706,2026-09-21T10:58:50Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,default,atlas9-b1,fb9a99229513,7,4,325
s_38dd90f762,2026-09-21T11:00:51Z,forge-assist,web,u_f518d3,-,default,atlas9-b1,fb9a99229513,5,2,150
s_bfdcd20fbb,2026-09-21T11:04:26Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,default,atlas9-b1,fb9a99229513,3,2,370
s_3ff2f47aec,2026-09-21T11:14:08Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,default,atlas9-b1,fb9a99229513,8,11,363
s_48c57fed13,2026-09-21T11:15:14Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,default,atlas9-b1,fb9a99229513,6,2,490
s_e92db5d980,2026-09-21T11:15:21Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,default,atlas9-b1,fb9a99229513,15,26,1427
s_9307b14547,2026-09-21T11:16:38Z,forge-assist,web,u_fefebc,-,default,atlas9-b1,fb9a99229513,5,7,555
s_f8af12874b,2026-09-21T11:20:25Z,forge-assist,ide-plugin,svc-ide-gw,u_c263cb,default,atlas9-b1,fb9a99229513,3,6,342
s_c3c62d8aeb,2026-09-21T11:21:53Z,forge-assist,web,u_17e4d4,-,default,atlas9-b1,fb9a99229513,1,1,32
s_8d400e511f,2026-09-21T11:34:30Z,forge-assist,web,u_2915c4,-,default,atlas9-b1,fb9a99229513,15,35,912
s_95316d011c,2026-09-21T11:38:37Z,forge-assist,ide-plugin,svc-ide-gw,u_a089c9,default,atlas9-b1,fb9a99229513,14,32,1677
s_85ffb18ee7,2026-09-21T11:40:32Z,forge-assist,web,u_ebe6f4,-,default,atlas9-b1,fb9a99229513,6,11,508
s_f821e2c927,2026-09-21T11:47:41Z,forge-assist,web,u_b65df5,-,default,atlas9-b1,fb9a99229513,2,2,62
s_6cc912735e,2026-09-21T11:52:14Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,default,atlas9-b1,fb9a99229513,46,98,5571
s_69e91830ca,2026-09-21T11:53:39Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,1,1,28
s_5777b08a65,2026-09-21T11:54:37Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,default,atlas9-b1,fb9a99229513,7,13,187
s_7614d458fc,2026-09-21T11:56:48Z,forge-assist,cli,u_84574a,-,default,atlas9-b1,fb9a99229513,2,1,218
s_387bc51b40,2026-09-21T12:00:27Z,forge-assist,ide-plugin,svc-ide-gw,u_a70d1a,default,atlas9-b1,fb9a99229513,12,28,974
s_c06610e102,2026-09-21T12:00:27Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b1,fb9a99229513,1,2,26
s_57f00586ab,2026-09-21T12:05:51Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,default,atlas9-b1,fb9a99229513,5,2,244
s_5047673502,2026-09-21T12:12:35Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,default,atlas9-b1,fb9a99229513,1,2,32
s_fc26f89b14,2026-09-21T12:15:57Z,forge-assist,web,u_2915c4,-,default,atlas9-b1,fb9a99229513,2,0,159
s_89abde81e5,2026-09-21T12:20:51Z,forge-assist,ide-plugin,svc-ide-gw,u_7e21c6,default,atlas9-b1,fb9a99229513,4,8,109
s_84ac064899,2026-09-21T12:25:22Z,forge-assist,ide-plugin,svc-ide-gw,u_8df161,default,atlas9-b1,fb9a99229513,9,21,424
s_30dca10a8f,2026-09-21T12:41:16Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,default,atlas9-b1,fb9a99229513,11,11,678
s_6b81ac0e8e,2026-09-21T12:43:48Z,forge-assist,ide-plugin,svc-ide-gw,u_288c67,default,atlas9-b1,fb9a99229513,10,5,421
s_b20c549edf,2026-09-21T12:49:01Z,forge-assist,ide-plugin,svc-ide-gw,u_2915c4,default,atlas9-b1,fb9a99229513,1,1,129
s_b5aa84609f,2026-09-21T12:49:49Z,forge-assist,web,u_a3fb8d,-,default,atlas9-b1,fb9a99229513,4,8,484
s_d2fef5be4e,2026-09-21T12:52:16Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,7,8,777
s_eb0d5d8570,2026-09-21T12:54:47Z,forge-assist,web,u_aff638,-,default,atlas9-b1,fb9a99229513,2,2,54
s_a6a6a90a89,2026-09-21T12:56:11Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,1,460
s_8820afbcc4,2026-09-21T13:10:04Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,16,28,952
s_8dd9933e62,2026-09-21T13:13:26Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,default,atlas9-b1,fb9a99229513,3,1,212
s_10348ae6b5,2026-09-21T13:14:04Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,252
s_4adcaeb142,2026-09-21T13:14:54Z,forge-assist,web,u_dea436,-,default,atlas9-b1,fb9a99229513,1,1,47
s_7f870b92bf,2026-09-21T13:15:07Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,15,965
s_95dd762eb8,2026-09-21T13:16:25Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,7,420
s_9273409d58,2026-09-21T13:17:20Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,default,atlas9-b1,fb9a99229513,2,0,60
s_43f17f0aa9,2026-09-21T13:26:23Z,forge-assist,web,u_f518d3,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,16,12,583
s_8c93d9fd3d,2026-09-21T13:28:14Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,105
s_e2ac6035c8,2026-09-21T13:28:30Z,forge-assist,ide-plugin,svc-ide-gw,u_2915c4,default,atlas9-b1,fb9a99229513,3,4,225
s_e0ed219f87,2026-09-21T13:32:20Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,6,290
s_ad313a8a49,2026-09-21T13:34:20Z,forge-assist,web,u_e6d37a,-,default,atlas9-b1,fb9a99229513,1,1,65
s_460b66765f,2026-09-21T13:38:52Z,forge-assist,web,u_8c36e1,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,6,353
s_235032b2e4,2026-09-21T13:40:56Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,default,atlas9-b1,fb9a99229513,7,13,836
s_ebd40599ea,2026-09-21T13:44:37Z,forge-assist,web,u_c263cb,-,default,atlas9-b1,fb9a99229513,2,3,226
s_a9e1cfd6ed,2026-09-21T13:44:46Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,3,3,273
s_90a4028371,2026-09-21T13:44:59Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,canary-rc2,atlas9-b3rc2,14bfba44dea0,14,4,1408
s_69190a1c50,2026-09-21T13:48:01Z,forge-assist,ide-plugin,svc-ide-gw,u_67877f,default,atlas9-b1,fb9a99229513,4,4,171
s_788a31767f,2026-09-21T13:48:31Z,forge-assist,web,u_accc77,-,default,atlas9-b1,fb9a99229513,11,27,495
s_8bebc16dcb,2026-09-21T13:50:34Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,default,atlas9-b1,fb9a99229513,4,2,393
s_2c0665acd4,2026-09-21T13:59:16Z,forge-assist,web,u_9d8afa,-,default,atlas9-b1,fb9a99229513,2,1,123
s_1033f20f61,2026-09-21T13:59:45Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,12,19,1054
s_1c2cdddb31,2026-09-21T14:00:06Z,forge-assist,ide-plugin,svc-ide-gw,u_c542e8,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,4,407
s_c6ab56a190,2026-09-21T14:05:58Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b1,fb9a99229513,4,2,305
s_a7d1aeb926,2026-09-21T14:11:53Z,forge-assist,web,u_9a0d5b,-,default,atlas9-b1,fb9a99229513,3,5,323
s_d742f57f1a,2026-09-21T14:18:51Z,forge-assist,cli,u_c2cf61,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,223
s_53a70fc4fa,2026-09-21T14:18:59Z,forge-assist,web,u_34f5d7,-,default,atlas9-b1,fb9a99229513,7,4,247
s_fb269f5965,2026-09-21T14:19:03Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,13,13,778
s_20b9dc0158,2026-09-21T14:19:16Z,forge-assist,ide-plugin,svc-ide-gw,u_32591b,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,73
s_c9034894a6,2026-09-21T14:27:33Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,default,atlas9-b1,fb9a99229513,14,22,1435
s_c9d19a7885,2026-09-21T14:37:18Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,default,atlas9-b1,fb9a99229513,21,28,2418
s_29aba1e675,2026-09-21T14:39:43Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,default,atlas9-b1,fb9a99229513,7,4,209
s_1edcc883d4,2026-09-21T14:41:27Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,default,atlas9-b1,fb9a99229513,7,11,651
s_cbf987c2bd,2026-09-21T14:45:10Z,forge-assist,web,u_0bc1bc,-,default,atlas9-b1,fb9a99229513,3,5,124
s_5b3cf5abdd,2026-09-21T14:46:25Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,default,atlas9-b1,fb9a99229513,11,18,1086
s_a8af091fab,2026-09-21T14:46:55Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,6,11,464
s_9d67f9a38e,2026-09-21T14:51:30Z,forge-assist,web,u_6f91a2,-,default,atlas9-b1,fb9a99229513,5,11,205
s_1c9183085f,2026-09-21T14:56:49Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,default,atlas9-b1,fb9a99229513,4,2,160
s_d8b48b475a,2026-09-21T14:57:04Z,forge-assist,web,u_34f5d7,-,default,atlas9-b1,fb9a99229513,3,1,407
s_526228c324,2026-09-21T14:57:30Z,forge-assist,web,u_8df161,-,default,atlas9-b1,fb9a99229513,14,6,1573
s_72cd6fc16f,2026-09-21T15:00:46Z,forge-assist,web,u_099153,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,0,256
s_5c25446f87,2026-09-21T15:03:34Z,forge-assist,web,u_6f91a2,-,default,atlas9-b1,fb9a99229513,3,2,219
s_1b1ba06d92,2026-09-21T15:05:27Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,default,atlas9-b1,fb9a99229513,6,11,812
s_05ee52d927,2026-09-21T15:09:56Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,default,atlas9-b1,fb9a99229513,6,7,745
s_7f929c90e4,2026-09-21T15:12:24Z,forge-assist,cli,u_10fec3,-,default,atlas9-b1,fb9a99229513,5,6,653
s_9b2bac4b2b,2026-09-21T15:13:56Z,forge-assist,ide-plugin,svc-ide-gw,u_c2cf61,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,7,257
s_9228a404bf,2026-09-21T15:14:58Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,default,atlas9-b1,fb9a99229513,1,1,55
s_c6ff09344f,2026-09-21T15:19:25Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,12,13,619
s_970f04e6e5,2026-09-21T15:23:18Z,forge-assist,cli,u_e7bd96,-,default,atlas9-b1,fb9a99229513,1,0,27
s_1b996d2fe7,2026-09-21T15:29:48Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,3,6,174
s_48698a0b41,2026-09-21T15:38:24Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,default,atlas9-b1,fb9a99229513,3,1,377
s_ce329b2add,2026-09-21T15:39:16Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,4,5,215
s_57bf8a2d3a,2026-09-21T15:43:08Z,forge-assist,ide-plugin,svc-ide-gw,u_305348,default,atlas9-b1,fb9a99229513,16,33,991
s_15f02bc599,2026-09-21T15:44:36Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,default,atlas9-b1,fb9a99229513,5,9,364
s_0b1d05a897,2026-09-21T15:44:56Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,default,atlas9-b1,fb9a99229513,3,3,213
s_c5d7a1cd61,2026-09-21T15:46:39Z,forge-assist,cli,u_6f91a2,-,default,atlas9-b1,fb9a99229513,2,4,167
s_1c7f89e609,2026-09-21T15:50:23Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,default,atlas9-b1,fb9a99229513,5,8,281
s_b69d1bae1d,2026-09-21T15:52:38Z,forge-assist,ide-plugin,svc-ide-gw,u_29654e,default,atlas9-b1,fb9a99229513,6,9,832
s_65353e9e67,2026-09-21T15:54:23Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,109
s_c7e4e336fe,2026-09-21T16:00:50Z,forge-assist,web,u_ad4183,-,default,atlas9-b1,fb9a99229513,12,27,596
s_22e39e2882,2026-09-21T16:03:45Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b1,fb9a99229513,3,5,177
s_4e6264b91e,2026-09-21T16:04:01Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,default,atlas9-b1,fb9a99229513,2,3,188
s_b73a664327,2026-09-21T16:07:48Z,forge-assist,web,u_ed9f61,-,default,atlas9-b1,fb9a99229513,4,3,445
s_a6223b2131,2026-09-21T16:13:39Z,forge-assist,ide-plugin,svc-ide-gw,u_32591b,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,184
s_0bf2df9a13,2026-09-21T16:15:39Z,forge-assist,web,u_34f5d7,-,default,atlas9-b1,fb9a99229513,6,9,606
s_ab185f65dc,2026-09-21T16:16:16Z,forge-assist,web,u_dea436,-,default,atlas9-b1,fb9a99229513,8,18,863
s_67830979c3,2026-09-21T16:17:11Z,forge-assist,ide-plugin,svc-ide-gw,u_ad4183,default,atlas9-b1,fb9a99229513,9,20,1062
s_31852a6a5e,2026-09-21T16:25:40Z,forge-assist,web,u_e7bd96,-,default,atlas9-b1,fb9a99229513,3,4,328
s_4039bc5616,2026-09-21T16:26:19Z,forge-assist,ide-plugin,svc-ide-gw,u_226b4b,default,atlas9-b1,fb9a99229513,3,7,283
s_12fbbb6cfc,2026-09-21T16:32:43Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,4,5,470
s_3024035658,2026-09-21T16:33:49Z,forge-assist,ide-plugin,svc-ide-gw,u_eee321,default,atlas9-b1,fb9a99229513,3,2,302
s_2383e3ee06,2026-09-21T16:47:30Z,forge-assist,ide-plugin,svc-ide-gw,u_305348,default,atlas9-b1,fb9a99229513,3,4,339
s_d358fc95f6,2026-09-21T16:47:30Z,forge-assist,ide-plugin,svc-ide-gw,u_5a6f53,default,atlas9-b1,fb9a99229513,1,1,34
s_c4627c58ec,2026-09-21T16:51:37Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,default,atlas9-b1,fb9a99229513,2,4,145
s_0c7cc4d21d,2026-09-21T16:52:11Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,default,atlas9-b1,fb9a99229513,1,1,139
s_e6806fabed,2026-09-21T17:03:12Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,default,atlas9-b1,fb9a99229513,6,8,743
s_e3290e0d5a,2026-09-21T17:06:37Z,forge-assist,ide-plugin,svc-ide-gw,u_305348,default,atlas9-b1,fb9a99229513,3,5,159
s_65a186b88f,2026-09-21T17:08:24Z,forge-assist,ide-plugin,svc-ide-gw,u_7e21c6,default,atlas9-b1,fb9a99229513,5,4,132
s_dfc8817894,2026-09-21T17:20:00Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,1,1,108
s_8417dc05da,2026-09-21T17:42:58Z,forge-assist,web,u_5a6f53,-,default,atlas9-b1,fb9a99229513,2,3,145
s_35ac122b66,2026-09-21T17:54:30Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,3,1,403
s_3155c4d34f,2026-09-21T18:27:17Z,forge-assist,ide-plugin,svc-ide-gw,u_42c8b9,default,atlas9-b1,fb9a99229513,1,2,124
s_aa105d3035,2026-09-21T18:39:15Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,3,4,209
s_ae7dc44851,2026-09-21T19:47:37Z,forge-assist,ide-plugin,svc-ide-gw,u_0e6f3e,default,atlas9-b1,fb9a99229513,6,3,601
s_9aa0eca9c2,2026-09-21T20:10:29Z,forge-assist,web,u_accc77,-,default,atlas9-b1,fb9a99229513,3,1,154
s_b3598b664e,2026-09-21T20:44:44Z,forge-assist,ide-plugin,svc-ide-gw,u_b9ff2a,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,166
s_93a47601ad,2026-09-21T21:00:51Z,forge-assist,ide-plugin,svc-ide-gw,u_a36b9d,default,atlas9-b1,fb9a99229513,6,11,585
s_4261391474,2026-09-21T22:32:16Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,29,48,1511
s_e31577a31f,2026-09-21T22:48:43Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,default,atlas9-b1,fb9a99229513,6,10,443
s_08698e7223,2026-09-22T06:09:43Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,default,atlas9-b1,fb9a99229513,3,2,374
s_514e32fa4b,2026-09-22T06:44:40Z,forge-assist,ide-plugin,svc-ide-gw,u_d04136,default,atlas9-b1,fb9a99229513,4,3,410
s_ba7768c0d8,2026-09-22T07:11:09Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,default,atlas9-b1,fb9a99229513,10,3,378
s_4a03d2ce48,2026-09-22T07:28:48Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,70
s_c141cf4947,2026-09-22T07:57:31Z,forge-assist,web,u_dc8725,-,default,atlas9-b1,fb9a99229513,7,15,859
s_c1223ae0db,2026-09-22T08:06:17Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,4,8,171
s_75b9b9a166,2026-09-22T08:17:27Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,14,34,1244
s_741e3d0053,2026-09-22T08:27:40Z,forge-assist,web,u_5df06f,-,default,atlas9-b1,fb9a99229513,2,4,178
s_33519732ed,2026-09-22T08:29:23Z,forge-assist,ide-plugin,svc-ide-gw,u_8df161,default,atlas9-b1,fb9a99229513,2,3,54
s_4d11e6651f,2026-09-22T08:30:59Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,214
s_fcd95fbe60,2026-09-22T08:48:59Z,forge-assist,web,u_c263cb,-,default,atlas9-b1,fb9a99229513,2,3,197
s_aaecfa2449,2026-09-22T09:00:05Z,forge-assist,ide-plugin,svc-ide-gw,u_1a778b,default,atlas9-b1,fb9a99229513,2,2,75
s_293c4f8b56,2026-09-22T09:01:58Z,forge-assist,ide-plugin,svc-ide-gw,u_a81d00,default,atlas9-b1,fb9a99229513,2,3,103
s_8ee13abfe9,2026-09-22T09:01:59Z,forge-assist,web,u_e7bd96,-,default,atlas9-b1,fb9a99229513,2,1,127
s_82619c1ccb,2026-09-22T09:29:20Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b1,fb9a99229513,4,4,256
s_4b180a804a,2026-09-22T09:33:01Z,forge-assist,ide-plugin,svc-ide-gw,u_614507,default,atlas9-b1,fb9a99229513,11,14,506
s_be40295aa2,2026-09-22T09:42:04Z,forge-assist,ide-plugin,svc-ide-gw,u_8c0d3a,default,atlas9-b1,fb9a99229513,4,7,531
s_201bcc6484,2026-09-22T09:43:32Z,forge-assist,web,u_e7bd96,-,default,atlas9-b1,fb9a99229513,9,21,507
s_ad48b06f6a,2026-09-22T09:48:22Z,forge-assist,web,u_6f91a2,-,default,atlas9-b1,fb9a99229513,2,2,97
s_2a473e5a94,2026-09-22T09:52:22Z,forge-assist,ide-plugin,svc-ide-gw,u_7e21c6,default,atlas9-b1,fb9a99229513,3,6,211
s_6ada830c60,2026-09-22T09:55:58Z,forge-assist,ide-plugin,svc-ide-gw,u_f201a1,default,atlas9-b1,fb9a99229513,7,10,431
s_c101a24b79,2026-09-22T10:04:12Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,default,atlas9-b1,fb9a99229513,3,3,343
s_c2ad51e77a,2026-09-22T10:05:34Z,forge-assist,ide-plugin,svc-ide-gw,u_67877f,default,atlas9-b1,fb9a99229513,3,1,182
s_5712c4b768,2026-09-22T10:11:15Z,forge-assist,ide-plugin,svc-ide-gw,u_032d3f,default,atlas9-b1,fb9a99229513,3,4,80
s_b50020dbd9,2026-09-22T10:11:50Z,forge-assist,web,u_9a0d5b,-,default,atlas9-b1,fb9a99229513,7,14,648
s_7e4622bfe4,2026-09-22T10:13:05Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,default,atlas9-b1,fb9a99229513,9,13,1128
s_c8148c0d2e,2026-09-22T10:20:18Z,forge-assist,web,u_4c8d73,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,11,558
s_fe99e55187,2026-09-22T10:23:00Z,forge-assist,ide-plugin,svc-ide-gw,u_b9ff2a,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,0,143
s_db42c687b9,2026-09-22T10:25:15Z,forge-assist,ide-plugin,svc-ide-gw,u_ad1fa0,default,atlas9-b1,fb9a99229513,9,12,609
s_2cbc9a3451,2026-09-22T10:31:48Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b1,fb9a99229513,5,11,274
s_609fe0dec9,2026-09-22T10:38:00Z,forge-assist,web,u_aff638,-,default,atlas9-b1,fb9a99229513,1,1,45
s_2cecb89145,2026-09-22T10:45:18Z,forge-assist,web,u_0e6f3e,-,default,atlas9-b1,fb9a99229513,16,21,2116
s_4e63deb49a,2026-09-22T10:48:21Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,default,atlas9-b1,fb9a99229513,15,16,1765
s_f8a6d84dda,2026-09-22T10:53:26Z,forge-assist,web,u_c263cb,-,default,atlas9-b1,fb9a99229513,5,5,299
s_b245b8a82d,2026-09-22T11:00:57Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,default,atlas9-b1,fb9a99229513,9,12,398
s_0e429f96c9,2026-09-22T11:05:22Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,default,atlas9-b1,fb9a99229513,8,7,674
s_e86586be32,2026-09-22T11:11:29Z,forge-assist,cli,u_b65df5,-,default,atlas9-b1,fb9a99229513,10,9,1289
s_6557fb2cab,2026-09-22T11:13:08Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b1,fb9a99229513,2,1,203
s_610f9defa0,2026-09-22T11:13:37Z,forge-assist,web,u_29654e,-,default,atlas9-b1,fb9a99229513,3,2,161
s_b834f4fa4d,2026-09-22T11:13:53Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,default,atlas9-b1,fb9a99229513,2,0,179
s_93a1c45a94,2026-09-22T11:16:38Z,forge-assist,ide-plugin,svc-ide-gw,u_ebe6f4,default,atlas9-b1,fb9a99229513,9,17,402
s_50fb517057,2026-09-22T11:22:05Z,forge-assist,web,u_614507,-,default,atlas9-b1,fb9a99229513,3,1,81
s_16dd10504c,2026-09-22T11:25:19Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,default,atlas9-b1,fb9a99229513,10,15,411
s_d3e3620759,2026-09-22T11:36:27Z,forge-assist,web,u_f201a1,-,default,atlas9-b1,fb9a99229513,6,11,748
s_e5e1e76273,2026-09-22T11:40:32Z,forge-assist,ide-plugin,svc-ide-gw,u_42c8b9,default,atlas9-b1,fb9a99229513,1,0,52
s_ffbfa3ab8e,2026-09-22T11:42:15Z,forge-assist,ide-plugin,svc-ide-gw,u_67877f,default,atlas9-b1,fb9a99229513,9,15,355
s_59bb0ecc0d,2026-09-22T11:43:31Z,forge-assist,web,u_85300c,-,default,atlas9-b1,fb9a99229513,12,27,1580
s_86e8ca0642,2026-09-22T11:47:54Z,forge-assist,web,u_099153,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,12,27,673
s_5becc5bbb0,2026-09-22T11:49:29Z,forge-assist,web,u_85300c,-,default,atlas9-b1,fb9a99229513,2,1,125
s_0432e267e0,2026-09-22T11:52:12Z,forge-assist,web,u_5a0bcf,-,default,atlas9-b1,fb9a99229513,2,1,75
s_f31a94b28a,2026-09-22T11:55:24Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,5,7,479
s_a825434c11,2026-09-22T12:02:33Z,forge-assist,ide-plugin,svc-ide-gw,u_ad1fa0,default,atlas9-b1,fb9a99229513,4,7,420
s_4dc214e12d,2026-09-22T12:04:10Z,forge-assist,web,u_61fcb6,-,default,atlas9-b1,fb9a99229513,1,1,65
s_20b1bbf913,2026-09-22T12:04:24Z,forge-assist,web,u_059265,-,default,atlas9-b1,fb9a99229513,12,15,1674
s_ee9887a87b,2026-09-22T12:04:56Z,forge-assist,ide-plugin,svc-ide-gw,u_7d5b07,default,atlas9-b1,fb9a99229513,9,17,712
s_a0cac440ac,2026-09-22T12:05:27Z,forge-assist,web,u_614507,-,default,atlas9-b1,fb9a99229513,4,6,281
s_d8446b2f46,2026-09-22T12:07:46Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,default,atlas9-b1,fb9a99229513,1,0,101
s_a16a7db05f,2026-09-22T12:09:18Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,default,atlas9-b1,fb9a99229513,11,6,508
s_26129ea49c,2026-09-22T12:15:17Z,forge-assist,web,u_fefebc,-,default,atlas9-b1,fb9a99229513,4,3,222
s_9d36670b01,2026-09-22T12:19:15Z,forge-assist,web,u_9f6619,-,default,atlas9-b1,fb9a99229513,2,3,234
s_a5aadd6be7,2026-09-22T12:19:58Z,forge-assist,web,u_7e21c6,-,default,atlas9-b1,fb9a99229513,5,8,575
s_fdfc3bfbf4,2026-09-22T12:20:55Z,forge-assist,cli,u_226b4b,-,default,atlas9-b1,fb9a99229513,10,23,1060
s_3cb0da6c3c,2026-09-22T12:22:27Z,forge-assist,ide-plugin,svc-ide-gw,u_d7ef4b,default,atlas9-b1,fb9a99229513,21,26,1654
s_99f5397125,2026-09-22T12:29:07Z,forge-assist,ide-plugin,svc-ide-gw,u_d7ef4b,default,atlas9-b1,fb9a99229513,4,6,556
s_a2dcbd1f9d,2026-09-22T12:29:33Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,4,6,209
s_b2bf87adf8,2026-09-22T12:31:34Z,forge-assist,web,u_c263cb,-,default,atlas9-b1,fb9a99229513,6,9,526
s_8fe67509fc,2026-09-22T12:37:10Z,forge-assist,ide-plugin,svc-ide-gw,u_4c8d73,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,75
s_4254ee86f4,2026-09-22T12:37:38Z,forge-assist,web,u_c2cf61,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,375
s_aa85d0c671,2026-09-22T12:39:24Z,forge-assist,web,u_ede57b,-,default,atlas9-b1,fb9a99229513,1,1,96
s_debcfe7888,2026-09-22T12:41:25Z,forge-assist,ide-plugin,svc-ide-gw,u_c542e8,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,12,1053
s_41401ff9d2,2026-09-22T12:46:09Z,forge-assist,ide-plugin,svc-ide-gw,u_84574a,default,atlas9-b1,fb9a99229513,2,1,107
s_38b09afbfb,2026-09-22T12:49:28Z,forge-assist,web,u_a089c9,-,default,atlas9-b1,fb9a99229513,4,8,298
s_c209ad83dd,2026-09-22T12:50:24Z,forge-assist,ide-plugin,svc-ide-gw,u_059265,default,atlas9-b1,fb9a99229513,13,19,1441
s_fc48f3ccc8,2026-09-22T12:57:57Z,forge-assist,web,u_099153,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,12,303
s_fa243af61d,2026-09-22T13:04:19Z,forge-assist,web,u_7d5b07,-,default,atlas9-b1,fb9a99229513,4,9,495
s_56c6b0cb61,2026-09-22T13:05:52Z,forge-assist,web,u_9f6619,-,default,atlas9-b1,fb9a99229513,5,7,559
s_b3874cb6cb,2026-09-22T13:09:31Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,default,atlas9-b1,fb9a99229513,2,2,193
s_57fc7a7515,2026-09-22T13:16:31Z,forge-assist,ide-plugin,svc-ide-gw,u_939dc2,default,atlas9-b1,fb9a99229513,4,3,200
s_f357c67f80,2026-09-22T13:20:01Z,forge-assist,ide-plugin,svc-ide-gw,u_33a5fe,default,atlas9-b1,fb9a99229513,3,6,345
s_0341993c63,2026-09-22T13:21:53Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,default,atlas9-b1,fb9a99229513,2,3,190
s_2a90914df2,2026-09-22T13:32:54Z,forge-assist,ide-plugin,svc-ide-gw,u_cd23cc,default,atlas9-b1,fb9a99229513,2,3,258
s_1ea0b96e94,2026-09-22T13:33:07Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,default,atlas9-b1,fb9a99229513,5,1,304
s_313afd62d1,2026-09-22T13:34:13Z,forge-assist,ide-plugin,svc-ide-gw,u_2915c4,default,atlas9-b1,fb9a99229513,4,8,273
s_f7d7e48c54,2026-09-22T13:36:30Z,forge-assist,ide-plugin,svc-ide-gw,u_8a9672,default,atlas9-b1,fb9a99229513,3,4,179
s_07f0bda35c,2026-09-22T13:43:26Z,forge-assist,ide-plugin,svc-ide-gw,u_42c8b9,default,atlas9-b1,fb9a99229513,8,6,350
s_410ebc327c,2026-09-22T13:44:43Z,forge-assist,web,u_288c67,-,default,atlas9-b1,fb9a99229513,1,1,38
s_3b124bc13c,2026-09-22T13:44:45Z,forge-assist,ide-plugin,svc-ide-gw,u_a3fb8d,default,atlas9-b1,fb9a99229513,3,4,387
s_16221468b3,2026-09-22T13:46:10Z,forge-assist,web,u_a62a01,-,default,atlas9-b1,fb9a99229513,6,2,734
s_270acd8a5b,2026-09-22T13:49:05Z,forge-assist,ide-plugin,svc-ide-gw,u_65fb1a,default,atlas9-b1,fb9a99229513,1,2,82
s_f02ea06fff,2026-09-22T14:01:50Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,default,atlas9-b1,fb9a99229513,7,8,898
s_1271509f15,2026-09-22T14:10:51Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,1,0,31
s_6472d09e17,2026-09-22T14:10:51Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,default,atlas9-b1,fb9a99229513,19,12,1886
s_5455725a94,2026-09-22T14:17:37Z,forge-assist,web,u_a020d7,-,default,atlas9-b1,fb9a99229513,3,7,137
s_ee0f93e43c,2026-09-22T14:19:48Z,forge-assist,ide-plugin,svc-ide-gw,u_65fb1a,default,atlas9-b1,fb9a99229513,4,3,359
s_dedffeb6bf,2026-09-22T14:31:10Z,forge-assist,cli,u_34f5d7,-,default,atlas9-b1,fb9a99229513,9,10,792
s_30b69eace1,2026-09-22T14:34:50Z,forge-assist,web,u_10fec3,-,default,atlas9-b1,fb9a99229513,8,12,690
s_c7bc819690,2026-09-22T14:46:10Z,forge-assist,ide-plugin,svc-ide-gw,u_b65df5,default,atlas9-b1,fb9a99229513,2,3,217
s_09ba5d8b21,2026-09-22T14:48:25Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,3,1,400
s_b979f6358e,2026-09-22T14:50:31Z,forge-assist,ide-plugin,svc-ide-gw,u_d7ef4b,default,atlas9-b1,fb9a99229513,5,9,369
s_ab341c71d8,2026-09-22T14:51:11Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,3,0,178
s_6128fed42b,2026-09-22T14:51:44Z,forge-assist,web,u_85300c,-,default,atlas9-b1,fb9a99229513,1,2,107
s_c8944a5c78,2026-09-22T14:55:48Z,forge-assist,web,u_1a778b,-,default,atlas9-b1,fb9a99229513,3,3,313
s_3491a6281d,2026-09-22T14:57:05Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,10,597
s_a3bc06fabb,2026-09-22T14:58:53Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,7,188
s_2227226629,2026-09-22T15:00:07Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,7,2,913
s_14e034e3dc,2026-09-22T15:02:53Z,forge-assist,ide-plugin,svc-ide-gw,u_84574a,default,atlas9-b1,fb9a99229513,13,16,1101
s_b984d8d86e,2026-09-22T15:04:49Z,forge-assist,ide-plugin,svc-ide-gw,u_84574a,default,atlas9-b1,fb9a99229513,6,2,353
s_47247fcb63,2026-09-22T15:09:38Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b1,fb9a99229513,10,20,1090
s_1af21a05b9,2026-09-22T15:15:41Z,forge-assist,ide-plugin,svc-ide-gw,u_8c36e1,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,389
s_a327d3ed78,2026-09-22T15:23:15Z,forge-assist,web,u_ad4183,-,default,atlas9-b1,fb9a99229513,2,0,257
s_c0a20a8bb6,2026-09-22T15:31:34Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,23,9,1904
s_5bfa7a3fa4,2026-09-22T15:36:47Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,default,atlas9-b1,fb9a99229513,5,4,203
s_68d04013d8,2026-09-22T15:42:48Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,10,10,897
s_701653fdd2,2026-09-22T15:44:48Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,default,atlas9-b1,fb9a99229513,1,1,135
s_ad73e8af9a,2026-09-22T15:53:58Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,default,atlas9-b1,fb9a99229513,5,7,482
s_f3e92eecdd,2026-09-22T16:22:24Z,forge-assist,ide-plugin,svc-ide-gw,u_32591b,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,266
s_e947b3b1ea,2026-09-22T16:24:25Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,1,0,105
s_b4eb394f9d,2026-09-22T16:28:03Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,default,atlas9-b1,fb9a99229513,7,2,381
s_b6645585d5,2026-09-22T16:31:16Z,forge-assist,ide-plugin,svc-ide-gw,u_059265,default,atlas9-b1,fb9a99229513,8,7,919
s_35dd09d982,2026-09-22T16:31:34Z,forge-assist,ide-plugin,svc-ide-gw,u_c263cb,default,atlas9-b1,fb9a99229513,3,3,165
s_0de4529244,2026-09-22T16:41:42Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,default,atlas9-b1,fb9a99229513,3,5,227
s_d1f36d678c,2026-09-22T16:44:33Z,forge-assist,cli,u_270c9f,-,default,atlas9-b1,fb9a99229513,13,7,843
s_56badd8a1d,2026-09-22T16:49:01Z,forge-assist,web,u_f518d3,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,135
s_9bbe6005f9,2026-09-22T16:52:23Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,default,atlas9-b1,fb9a99229513,14,25,1631
s_612e1a458e,2026-09-22T16:57:03Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,7,5,315
s_0495601cdd,2026-09-22T17:06:09Z,forge-assist,ide-plugin,svc-ide-gw,u_2915c4,default,atlas9-b1,fb9a99229513,15,36,1193
s_e231822c74,2026-09-22T17:09:51Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,default,atlas9-b1,fb9a99229513,4,1,216
s_0af5da2c94,2026-09-22T17:24:53Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,default,atlas9-b1,fb9a99229513,9,8,297
s_171b46e00c,2026-09-22T17:30:09Z,forge-assist,ide-plugin,svc-ide-gw,u_ad1fa0,default,atlas9-b1,fb9a99229513,5,2,340
s_5ccf2a31d0,2026-09-22T17:33:49Z,forge-assist,web,u_0e6f3e,-,default,atlas9-b1,fb9a99229513,6,10,476
s_5598786abf,2026-09-22T17:44:46Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,4,5,436
s_4519b9a5ce,2026-09-22T17:59:25Z,forge-assist,web,u_e7bd96,-,default,atlas9-b1,fb9a99229513,3,6,308
s_71704bc042,2026-09-22T18:02:57Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,default,atlas9-b1,fb9a99229513,3,1,241
s_a54f2dc6e8,2026-09-22T18:06:39Z,forge-assist,web,u_85300c,-,default,atlas9-b1,fb9a99229513,6,9,212
s_92cc698fc1,2026-09-22T18:12:17Z,forge-assist,ide-plugin,svc-ide-gw,u_61fcb6,default,atlas9-b1,fb9a99229513,6,11,726
s_d6dc16e343,2026-09-22T18:20:17Z,forge-assist,web,u_aff638,-,default,atlas9-b1,fb9a99229513,4,6,145
s_2c071d3670,2026-09-22T18:38:01Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,default,atlas9-b1,fb9a99229513,1,1,104
s_2c5e39ec76,2026-09-22T18:47:53Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,2,3,205
s_a0b02b96a4,2026-09-22T19:16:39Z,forge-assist,web,u_accc77,-,default,atlas9-b1,fb9a99229513,2,1,93
s_f03d0e85f3,2026-09-22T19:22:18Z,forge-assist,web,u_fefebc,-,default,atlas9-b1,fb9a99229513,5,7,498
s_57ae7cfebe,2026-09-22T19:33:35Z,forge-assist,cli,u_aff638,-,default,atlas9-b1,fb9a99229513,7,11,659
s_36d1fe38a1,2026-09-22T19:38:06Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,1,2,114
s_85489c9bbe,2026-09-22T21:28:05Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b1,fb9a99229513,15,22,667
s_20564c6c6b,2026-09-23T06:01:37Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,2,3,72
s_db6acd1ea9,2026-09-23T06:26:27Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,6,2,785
s_48f077e49e,2026-09-23T06:28:32Z,forge-assist,web,u_9d8afa,-,default,atlas9-b1,fb9a99229513,8,15,733
s_bbaaa5797d,2026-09-23T07:01:17Z,forge-assist,web,u_e7bd96,-,default,atlas9-b1,fb9a99229513,1,0,130
s_391125b30c,2026-09-23T07:47:59Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,5,2,560
s_d4a8bf5617,2026-09-23T07:49:22Z,forge-assist,web,u_6f91a2,-,default,atlas9-b1,fb9a99229513,17,28,2170
s_97173aff1a,2026-09-23T07:52:18Z,forge-assist,web,u_029373,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,16,877
s_5ceedc26e7,2026-09-23T08:27:16Z,forge-assist,web,u_032d3f,-,default,atlas9-b1,fb9a99229513,5,3,622
s_dcfb70d45f,2026-09-23T08:30:53Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,11,646
s_0d2d597cfd,2026-09-23T08:40:25Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,3,674
s_c68bab2445,2026-09-23T08:55:14Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,119
s_908f5b0460,2026-09-23T08:59:32Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,default,atlas9-b1,fb9a99229513,12,8,1212
s_4b65276e86,2026-09-23T09:12:58Z,forge-assist,web,u_c3403d,-,default,atlas9-b1,fb9a99229513,8,16,700
s_b9ca741de8,2026-09-23T09:15:37Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,3,1,318
s_dc88777f60,2026-09-23T09:20:24Z,forge-assist,ide-plugin,svc-ide-gw,u_c3403d,default,atlas9-b1,fb9a99229513,9,20,918
s_a2ee12d3d4,2026-09-23T09:25:39Z,forge-assist,ide-plugin,svc-ide-gw,u_b9ff2a,canary-rc2,atlas9-b3rc2,14bfba44dea0,13,17,1791
s_b3bf37d391,2026-09-23T09:28:12Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,default,atlas9-b1,fb9a99229513,5,3,335
s_58df44c03e,2026-09-23T09:30:20Z,forge-assist,ide-plugin,svc-ide-gw,u_560bb8,default,atlas9-b1,fb9a99229513,5,9,476
s_d9b932afd7,2026-09-23T09:36:15Z,forge-assist,web,u_b65df5,-,default,atlas9-b1,fb9a99229513,5,3,141
s_5f13ce976f,2026-09-23T09:40:02Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,74
s_b3176a7b80,2026-09-23T09:46:13Z,forge-assist,cli,u_5a6f53,-,default,atlas9-b1,fb9a99229513,8,11,1078
s_cd8bdeadbe,2026-09-23T09:48:21Z,forge-assist,ide-plugin,svc-ide-gw,u_288c67,default,atlas9-b1,fb9a99229513,3,7,147
s_40dba3ac46,2026-09-23T09:50:12Z,forge-assist,ide-plugin,svc-ide-gw,u_226b4b,default,atlas9-b1,fb9a99229513,3,7,224
s_478dea59a6,2026-09-23T09:52:26Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,446
s_8ae93ed5a4,2026-09-23T09:54:50Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,530
s_6bf3b3b6f4,2026-09-23T09:59:46Z,forge-assist,ide-plugin,svc-ide-gw,u_ebe6f4,default,atlas9-b1,fb9a99229513,3,1,154
s_fa4f9f795f,2026-09-23T10:00:06Z,forge-assist,ide-plugin,svc-ide-gw,u_a089c9,default,atlas9-b1,fb9a99229513,4,3,140
s_4475d44730,2026-09-23T10:00:42Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,8,16,1101
s_bc5fad7d08,2026-09-23T10:01:05Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,default,atlas9-b1,fb9a99229513,8,15,578
s_1ce2ff8497,2026-09-23T10:10:45Z,forge-assist,ide-plugin,svc-ide-gw,u_8c0d3a,default,atlas9-b1,fb9a99229513,16,11,1487
s_24e91e0e09,2026-09-23T10:12:28Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,default,atlas9-b1,fb9a99229513,2,4,255
s_b47ab8ae33,2026-09-23T10:19:11Z,forge-assist,web,u_85300c,-,default,atlas9-b1,fb9a99229513,16,22,1748
s_bfb4ef1ade,2026-09-23T10:28:30Z,forge-assist,ide-plugin,svc-ide-gw,u_32591b,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,289
s_6b14f3b62c,2026-09-23T10:28:46Z,forge-assist,ide-plugin,svc-ide-gw,u_ea72a3,default,atlas9-b1,fb9a99229513,5,9,267
s_32979a911f,2026-09-23T10:33:01Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,default,atlas9-b1,fb9a99229513,1,1,39
s_b4b55afec4,2026-09-23T10:33:16Z,forge-assist,ide-plugin,svc-ide-gw,u_7d5b07,default,atlas9-b1,fb9a99229513,18,13,1963
s_e12a128875,2026-09-23T10:35:38Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,5,6,377
s_3268c09464,2026-09-23T10:42:44Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b1,fb9a99229513,4,5,427
s_7dbe4374f0,2026-09-23T10:48:40Z,forge-assist,ide-plugin,svc-ide-gw,u_4c8d73,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,249
s_0f8da2e6c6,2026-09-23T10:51:45Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,197
s_3c14847831,2026-09-23T10:52:56Z,forge-assist,web,u_029373,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,121
s_b6ca7cd03d,2026-09-23T10:55:32Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,15,454
s_1f4b42d7d7,2026-09-23T10:59:20Z,forge-assist,ide-plugin,svc-ide-gw,u_84574a,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,351
s_580b4b7215,2026-09-23T10:59:58Z,forge-assist,web,u_4c8d73,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,274
s_d603a52b9e,2026-09-23T11:01:08Z,forge-assist,ide-plugin,svc-ide-gw,u_32591b,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,3,459
s_30c4958192,2026-09-23T11:02:47Z,forge-assist,ide-plugin,svc-ide-gw,u_a089c9,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,5,991
s_e71e4cf438,2026-09-23T11:04:44Z,forge-assist,ide-plugin,svc-ide-gw,u_c542e8,canary-rc2,atlas9-b3rc2,14bfba44dea0,13,22,1149
s_8fce9f7b5a,2026-09-23T11:07:05Z,forge-assist,ide-plugin,svc-ide-gw,u_059265,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,116
s_e3dcfc1d5f,2026-09-23T11:07:18Z,forge-assist,web,u_456355,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,204
s_b3a5642955,2026-09-23T11:14:47Z,forge-assist,ide-plugin,svc-ide-gw,u_9d8afa,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,18,996
s_d29fc1b386,2026-09-23T11:15:01Z,forge-assist,ide-plugin,svc-ide-gw,u_85300c,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,11,501
s_305ae6539c,2026-09-23T11:16:30Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,4,719
s_eb23f0a6cd,2026-09-23T11:37:58Z,forge-assist,ide-plugin,svc-ide-gw,u_ed9f61,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,11,544
s_045db9d246,2026-09-23T11:44:41Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,17,34,934
s_63fe470284,2026-09-23T11:45:05Z,forge-assist,cli,u_34f5d7,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,10,421
s_d26b17d131,2026-09-23T11:50:48Z,forge-assist,ide-plugin,svc-ide-gw,u_b65df5,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,113
s_251d2b7dbd,2026-09-23T11:57:34Z,forge-assist,web,u_c3403d,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,16,19,1610
s_809d4dd62d,2026-09-23T12:00:06Z,forge-assist,web,u_17e4d4,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,14,690
s_47eddf74fc,2026-09-23T12:07:39Z,forge-assist,ide-plugin,svc-ide-gw,u_c2cf61,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,16,414
s_5ec67bb1a5,2026-09-23T12:12:12Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,530
s_ac87183642,2026-09-23T12:17:50Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,6,481
s_b56c8b0937,2026-09-23T12:22:46Z,forge-assist,web,u_a81d00,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,227
s_fc4cc24706,2026-09-23T12:30:26Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,175
s_d4bf33b6be,2026-09-23T12:37:17Z,forge-assist,ide-plugin,svc-ide-gw,u_a81d00,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,88
s_98146bacb9,2026-09-23T12:40:49Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,11,1085
s_f6fee96178,2026-09-23T12:42:06Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,324
s_2678bc3437,2026-09-23T12:51:11Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,canary-rc2,atlas9-b3rc2,14bfba44dea0,12,19,747
s_6830c8765f,2026-09-23T12:51:18Z,forge-assist,ide-plugin,svc-ide-gw,u_b65df5,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,333
s_bf7b4cf448,2026-09-23T12:52:17Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,17,507
s_39959afd4e,2026-09-23T13:02:23Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,11,365
s_768fa4e541,2026-09-23T13:02:45Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,520
s_b97a81ba77,2026-09-23T13:06:41Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,13,807
s_2499d44307,2026-09-23T13:10:04Z,forge-assist,ide-plugin,svc-ide-gw,u_c542e8,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,331
s_1e0ca320cb,2026-09-23T13:12:18Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,19,543
s_220c020cba,2026-09-23T13:19:27Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,263
s_6ce926598f,2026-09-23T13:20:20Z,forge-assist,ide-plugin,svc-ide-gw,u_270c9f,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,571
s_eae5abbfd2,2026-09-23T13:21:15Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,7,439
s_a94a140298,2026-09-23T13:24:20Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,304
s_84fbb246f1,2026-09-23T13:24:55Z,forge-assist,ide-plugin,svc-ide-gw,u_5a0bcf,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,243
s_374b301b25,2026-09-23T13:27:01Z,forge-assist,ide-plugin,svc-ide-gw,u_a70d1a,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,10,430
s_dbda35bae8,2026-09-23T13:30:46Z,forge-assist,web,u_dea436,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,387
s_4486c23e52,2026-09-23T13:30:59Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,119
s_919c3c4212,2026-09-23T13:34:30Z,forge-assist,cli,u_0e6f3e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,6,560
s_0a9514a741,2026-09-23T13:38:22Z,forge-assist,web,u_67877f,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,333
s_c4b3b40c0f,2026-09-23T13:43:28Z,forge-assist,cli,u_4c8d73,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,16,301
s_ef56bfea9a,2026-09-23T13:45:31Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,67
s_643aa66ecb,2026-09-23T13:54:10Z,forge-assist,ide-plugin,svc-ide-gw,u_a3fb8d,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,8,309
s_b921199c3b,2026-09-23T13:55:15Z,forge-assist,ide-plugin,svc-ide-gw,u_85300c,canary-rc2,atlas9-b3rc2,14bfba44dea0,14,31,1706
s_b2619d82ff,2026-09-23T13:58:06Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,2,292
s_634ad60e93,2026-09-23T13:58:43Z,forge-assist,ide-plugin,svc-ide-gw,u_17e4d4,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,5,170
s_870764ace8,2026-09-23T13:58:58Z,forge-assist,ide-plugin,svc-ide-gw,u_f201a1,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,11,302
s_2a29c90486,2026-09-23T13:59:58Z,forge-assist,cli,u_42c8b9,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,194
s_996f9376b5,2026-09-23T14:11:01Z,forge-assist,ide-plugin,svc-ide-gw,u_8c36e1,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,9,212
s_65d6f030ca,2026-09-23T14:19:36Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,8,230
s_8c172abccf,2026-09-23T14:20:54Z,forge-assist,web,u_87fc18,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,9,204
s_a0e782bf87,2026-09-23T14:22:14Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,18,19,454
s_e0c30bd979,2026-09-23T14:23:56Z,forge-assist,web,u_aff638,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,14,26,1458
s_b3b4d0d76f,2026-09-23T14:25:15Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,0,134
s_042ecd27a4,2026-09-23T14:35:50Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,3,918
s_b3ce20a119,2026-09-23T14:36:58Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,15,346
s_addddec580,2026-09-23T14:39:21Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,24,325
s_10263261e5,2026-09-23T14:44:11Z,forge-assist,ide-plugin,svc-ide-gw,u_7d5b07,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,118
s_12853303bd,2026-09-23T14:45:12Z,forge-assist,ide-plugin,svc-ide-gw,u_9d8afa,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,7,558
s_8814a8b87e,2026-09-23T14:45:21Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,11,504
s_1f64244003,2026-09-23T14:53:23Z,forge-assist,ide-plugin,svc-ide-gw,u_a089c9,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,134
s_762b7b5faf,2026-09-23T14:54:02Z,forge-assist,web,u_c2cf61,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,28
s_62b3607cfb,2026-09-23T14:54:52Z,forge-assist,web,u_c542e8,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,1,474
s_d296c9edfe,2026-09-23T14:57:46Z,forge-assist,web,u_0bc1bc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,11,488
s_1ff4f8292c,2026-09-23T15:01:59Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,20,1248
s_a1f841b634,2026-09-23T15:04:26Z,forge-assist,web,u_0bc1bc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,285
s_019ac071e6,2026-09-23T15:04:54Z,forge-assist,web,u_0e6f3e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,410
s_1d7c9756c4,2026-09-23T15:13:30Z,forge-assist,web,u_65fb1a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,11,1199
s_1a96cbfb10,2026-09-23T15:18:56Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,292
s_97fd439b7b,2026-09-23T15:19:20Z,forge-assist,web,u_5df06f,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,8,280
s_ad8e706852,2026-09-23T15:19:29Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,91
s_9bc8422ab6,2026-09-23T15:26:49Z,forge-assist,ide-plugin,svc-ide-gw,u_939dc2,canary-rc2,atlas9-b3rc2,14bfba44dea0,12,20,390
s_1f26eb1b59,2026-09-23T15:32:01Z,forge-assist,web,u_0bc1bc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,28
s_fbd44dbc71,2026-09-23T15:32:40Z,forge-assist,web,u_b65df5,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,106
s_178d02a820,2026-09-23T15:33:00Z,forge-assist,cli,u_288c67,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,130
s_9dfb4d0075,2026-09-23T15:36:40Z,forge-assist,web,u_2915c4,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,204
s_cd782c737c,2026-09-23T15:37:35Z,forge-assist,cli,u_34f5d7,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,4,187
s_91f368b407,2026-09-23T15:38:58Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,6,715
s_0c811e7bc2,2026-09-23T15:44:26Z,forge-assist,ide-plugin,svc-ide-gw,u_a36b9d,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,228
s_0165214f8d,2026-09-23T15:45:02Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,356
s_02cab5f574,2026-09-23T15:47:35Z,forge-assist,web,u_85300c,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,103
s_410be227ed,2026-09-23T15:52:09Z,forge-assist,ide-plugin,svc-ide-gw,u_f201a1,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,64
s_43410bf2dc,2026-09-23T15:55:36Z,forge-assist,ide-plugin,svc-ide-gw,u_c2cf61,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,2,827
s_054547c701,2026-09-23T15:57:29Z,forge-assist,web,u_accc77,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,160
s_b876aeaa3e,2026-09-23T16:09:05Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,10,290
s_752dfa708e,2026-09-23T16:21:06Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,7,923
s_2b961e89bd,2026-09-23T16:21:17Z,forge-assist,web,u_270c9f,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,34
s_db3f652791,2026-09-23T16:33:17Z,forge-assist,web,u_8c0d3a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,100
s_ae2cf41ea6,2026-09-23T16:34:50Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,6,842
s_388668f71a,2026-09-23T16:38:36Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,8,154
s_8ed0e147e0,2026-09-23T16:40:24Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,47
s_f5f7d44de7,2026-09-23T16:48:48Z,forge-assist,web,u_9bcb0a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,267
s_09868b945a,2026-09-23T16:50:29Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,249
s_b73c0487ff,2026-09-23T16:54:24Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,2,745
s_aac56d59db,2026-09-23T16:57:08Z,forge-assist,ide-plugin,svc-ide-gw,u_270c9f,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,15,206
s_91721de57c,2026-09-23T16:58:19Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,27,38,973
s_d449b334b3,2026-09-23T17:21:20Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,527
s_6fecfaacfb,2026-09-23T17:22:04Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,48
s_31bde4451c,2026-09-23T17:26:06Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,8,385
s_01b76cd94b,2026-09-23T17:28:05Z,forge-assist,web,u_614507,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,92
s_121a6669c5,2026-09-23T17:32:53Z,forge-assist,web,u_f518d3,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,116
s_d5b3c258fa,2026-09-23T17:57:32Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,5,600
s_7d8a4a0dc2,2026-09-23T18:05:27Z,forge-assist,ide-plugin,svc-ide-gw,u_32591b,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,13,734
s_c36cbe0fc7,2026-09-23T18:14:18Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,14,22,1527
s_d4f061dae1,2026-09-23T18:22:33Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,8,502
s_4249693b4b,2026-09-23T19:00:24Z,forge-assist,web,u_a36b9d,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,5,535
s_d1ea43e872,2026-09-23T19:13:34Z,forge-assist,ide-plugin,svc-ide-gw,u_84574a,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,21,506
s_61992691a7,2026-09-23T19:39:30Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,4,496
s_fcfa928094,2026-09-23T21:30:43Z,forge-assist,ide-plugin,svc-ide-gw,u_10fec3,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,394
s_6c461bf36b,2026-09-23T23:18:12Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,8,428
s_bdb0314ed8,2026-09-24T06:05:09Z,forge-assist,web,u_9a0d5b,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,92
s_7cde4be104,2026-09-24T06:11:56Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,20,20,2144
s_08ed098601,2026-09-24T06:31:31Z,forge-assist,ide-plugin,svc-ide-gw,u_ea72a3,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,16,473
s_5e5b927518,2026-09-24T06:42:16Z,forge-assist,web,u_85300c,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,4,729
s_6b36e71f8c,2026-09-24T07:18:07Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,6,264
s_ea31f75da3,2026-09-24T07:19:29Z,forge-assist,web,u_9a0d5b,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,4,580
s_3fe554842a,2026-09-24T07:54:16Z,forge-assist,ide-plugin,svc-ide-gw,u_dc8725,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,250
s_102a248550,2026-09-24T08:00:12Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,394
s_82120942fe,2026-09-24T08:02:57Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,6,657
s_914e5a872a,2026-09-24T08:16:03Z,forge-assist,ide-plugin,svc-ide-gw,u_65fb1a,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,17,715
s_dbfc61bff7,2026-09-24T08:17:52Z,forge-assist,ide-plugin,svc-ide-gw,u_42c8b9,canary-rc2,atlas9-b3rc2,14bfba44dea0,34,75,2308
s_d10944c0b5,2026-09-24T08:20:56Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,73
s_b3d1e2f528,2026-09-24T08:31:53Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,14,214
s_57323e24e1,2026-09-24T08:51:57Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,15,740
s_1ad4f057ed,2026-09-24T09:02:29Z,forge-assist,ide-plugin,svc-ide-gw,u_33a5fe,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,6,600
s_40a7faa14b,2026-09-24T09:03:56Z,forge-assist,web,u_42c8b9,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,9,1118
s_7960ff45f8,2026-09-24T09:09:29Z,forge-assist,ide-plugin,svc-ide-gw,u_ebe6f4,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,7,500
s_225d1fd0bd,2026-09-24T09:13:32Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,429
s_1dcb2cd1b1,2026-09-24T09:16:55Z,forge-assist,web,u_0e6f3e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,253
s_7c1ad9d696,2026-09-24T09:20:35Z,forge-assist,web,u_bd386a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,117
s_6c488e3dee,2026-09-24T09:29:57Z,forge-assist,ide-plugin,svc-ide-gw,u_4c8d73,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,17,744
s_b3052e2b10,2026-09-24T09:36:17Z,forge-assist,web,u_560bb8,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,541
s_779def1cfe,2026-09-24T09:40:10Z,forge-assist,ide-plugin,svc-ide-gw,u_f201a1,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,8,282
s_356c5db61c,2026-09-24T09:47:14Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,347
s_784f10ad33,2026-09-24T09:51:55Z,forge-assist,ide-plugin,svc-ide-gw,u_560bb8,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,198
s_766cf407c9,2026-09-24T09:53:22Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,29,68,1663
s_43f3a978dd,2026-09-24T09:54:22Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,7,418
s_18a4f101ae,2026-09-24T09:54:37Z,forge-assist,ide-plugin,svc-ide-gw,u_9d8afa,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,159
s_139bc71337,2026-09-24T09:57:42Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,13,423
s_7c495c2ebd,2026-09-24T10:00:26Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,301
s_3e537c4a76,2026-09-24T10:02:54Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,6,245
s_aec21af997,2026-09-24T10:04:32Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,2,152
s_3b04eaf46b,2026-09-24T10:10:25Z,forge-assist,web,u_7e21c6,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,245
s_43f3dff5de,2026-09-24T10:17:00Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,51
s_a782962910,2026-09-24T10:30:03Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,14,1239
s_15ccb896db,2026-09-24T10:32:17Z,forge-assist,cli,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,269
s_ac18cc107e,2026-09-24T10:37:02Z,forge-assist,ide-plugin,svc-ide-gw,u_711be7,canary-rc2,atlas9-b3rc2,14bfba44dea0,15,10,1880
s_333379c11f,2026-09-24T10:43:11Z,forge-assist,web,u_545979,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,3,577
s_33e0eda4c0,2026-09-24T10:45:47Z,forge-assist,ide-plugin,svc-ide-gw,u_560bb8,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,141
s_798bfdea7a,2026-09-24T10:47:18Z,forge-assist,ide-plugin,svc-ide-gw,u_f201a1,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,139
s_0470ce4ccf,2026-09-24T10:51:32Z,forge-assist,ide-plugin,svc-ide-gw,u_42c8b9,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,9,649
s_30910308fd,2026-09-24T10:56:00Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,5,118
s_3776ad1dc7,2026-09-24T10:59:58Z,forge-assist,ide-plugin,svc-ide-gw,u_8c36e1,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,296
s_95e7e36273,2026-09-24T11:03:38Z,forge-assist,web,u_a70d1a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,10,1136
s_d3472af629,2026-09-24T11:07:43Z,forge-assist,ide-plugin,svc-ide-gw,u_059265,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,2,518
s_f1b1ca57cf,2026-09-24T11:09:09Z,forge-assist,web,u_61fcb6,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,21,26,2862
s_5ca3c7e07f,2026-09-24T11:15:47Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,230
s_d61a832295,2026-09-24T11:17:14Z,forge-assist,ide-plugin,svc-ide-gw,u_939dc2,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,5,639
s_b9c22615a3,2026-09-24T11:21:19Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,384
s_a40f3b7520,2026-09-24T11:37:03Z,forge-assist,ide-plugin,svc-ide-gw,u_17e4d4,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,178
s_278d49f38f,2026-09-24T11:41:08Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,5,453
s_39cc1a0cd9,2026-09-24T11:45:56Z,forge-assist,ide-plugin,svc-ide-gw,u_c2cf61,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,25,1355
s_2203cc0287,2026-09-24T11:46:24Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,17,521
s_ec3c507df0,2026-09-24T11:46:28Z,forge-assist,web,u_d7ef4b,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,12,26,972
s_c9dd40f347,2026-09-24T11:52:10Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,162
s_12aa435627,2026-09-24T11:55:11Z,forge-assist,web,u_c2cf61,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,11,284
s_5764935d12,2026-09-24T11:56:25Z,forge-assist,web,u_059265,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,11,866
s_c2162b33c0,2026-09-24T11:57:06Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,135
s_a81e0deb29,2026-09-24T11:58:46Z,forge-assist,web,u_288c67,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,194
s_4f330c4368,2026-09-24T12:01:09Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,143
s_cf644ae09b,2026-09-24T12:05:31Z,forge-assist,web,u_6f91a2,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,1,194
s_f26e5ff370,2026-09-24T12:12:04Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,102
s_8764ac34cd,2026-09-24T12:18:29Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,7,298
s_3762d679f9,2026-09-24T12:42:30Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,103
s_80889cc749,2026-09-24T12:43:11Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,269
s_0bc6e03f06,2026-09-24T12:44:01Z,forge-assist,ide-plugin,svc-ide-gw,u_226b4b,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,67
s_34734568b4,2026-09-24T12:45:24Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,58
s_1d951cfb3f,2026-09-24T12:54:58Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,4,863
s_296d284560,2026-09-24T13:00:10Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,11,611
s_71a8468f83,2026-09-24T13:00:53Z,forge-assist,web,u_29654e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,398
s_471090e60d,2026-09-24T13:08:00Z,forge-assist,web,u_545979,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,17,904
s_be26a0b835,2026-09-24T13:12:29Z,forge-assist,web,u_5a0bcf,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,425
s_8897025318,2026-09-24T13:13:54Z,forge-assist,web,u_accc77,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,21,42,2305
s_e538467a61,2026-09-24T13:30:26Z,forge-assist,cli,u_accc77,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,228
s_7b06a9ce45,2026-09-24T13:31:27Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,240
s_29214593af,2026-09-24T13:34:25Z,forge-assist,ide-plugin,svc-ide-gw,u_c263cb,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,11,722
s_b4ee973325,2026-09-24T13:42:04Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,292
s_9661dbab22,2026-09-24T13:42:37Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,273
s_88a5335cd6,2026-09-24T13:47:32Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,26,52,1656
s_d7d9d85c90,2026-09-24T13:50:17Z,forge-assist,ide-plugin,svc-ide-gw,u_ad1fa0,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,6,211
s_fa19c6f935,2026-09-24T13:51:07Z,forge-assist,web,u_34f5d7,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,5,187
s_f8dbc9227b,2026-09-24T13:51:19Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,96
s_2c213a3f3d,2026-09-24T13:51:47Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,70
s_116feb43ad,2026-09-24T13:52:27Z,forge-assist,web,u_17e4d4,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,98
s_2414aae7d2,2026-09-24T13:55:24Z,forge-assist,web,u_32591b,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,11,826
s_e02f4a6922,2026-09-24T14:03:12Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,canary-rc2,atlas9-b3rc2,14bfba44dea0,30,36,2692
s_ef81ae3d3f,2026-09-24T14:06:57Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,254
s_4d139d888e,2026-09-24T14:12:04Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,6,606
s_2970119ce7,2026-09-24T14:13:36Z,forge-assist,web,u_dc8725,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,10,418
s_7e43042d55,2026-09-24T14:18:20Z,forge-assist,ide-plugin,svc-ide-gw,u_711be7,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,3,629
s_405020de55,2026-09-24T14:19:25Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,365
s_2451e9909d,2026-09-24T14:22:23Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,114
s_ee99dcd6bb,2026-09-24T14:27:17Z,forge-assist,ide-plugin,svc-ide-gw,u_a36b9d,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,177
s_659cb3e9cc,2026-09-24T14:31:56Z,forge-assist,cli,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,7,166
s_cda40a35d2,2026-09-24T14:34:20Z,forge-assist,ide-plugin,svc-ide-gw,u_b88307,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,4,565
s_2c4cdcda5e,2026-09-24T14:42:29Z,forge-assist,ide-plugin,svc-ide-gw,u_7e21c6,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,387
s_417a888832,2026-09-24T14:43:42Z,forge-assist,ide-plugin,svc-ide-gw,u_a089c9,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,12,671
s_e6c5e4ae1a,2026-09-24T14:49:28Z,forge-assist,web,u_456355,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,0,154
s_cf39e028d7,2026-09-24T14:58:20Z,forge-assist,ide-plugin,svc-ide-gw,u_226b4b,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,146
s_e7726a3f5e,2026-09-24T14:58:49Z,forge-assist,ide-plugin,svc-ide-gw,u_33a5fe,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,2,626
s_ced793a3ac,2026-09-24T15:00:12Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,5,588
s_212672190f,2026-09-24T15:04:55Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,7,79
s_670f41b877,2026-09-24T15:05:23Z,forge-assist,ide-plugin,svc-ide-gw,u_614507,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,80
s_d8e24bdce8,2026-09-24T15:05:44Z,forge-assist,web,u_270c9f,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,13,610
s_fc8bb1ffa7,2026-09-24T15:06:38Z,forge-assist,web,u_456355,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,372
s_b2413af9b9,2026-09-24T15:07:30Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,4,298
s_c63ba5cdf7,2026-09-24T15:08:41Z,forge-assist,web,u_dea436,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,3,213
s_9d52c8f224,2026-09-24T15:09:05Z,forge-assist,ide-plugin,svc-ide-gw,u_711be7,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,6,577
s_a567b3ea9c,2026-09-24T15:18:55Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,233
s_39bb531410,2026-09-24T15:26:13Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,18,488
s_17e80580c0,2026-09-24T15:26:52Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,57
s_2305493cc8,2026-09-24T15:31:38Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,128
s_56ea7cd618,2026-09-24T15:37:27Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,37
s_f3c3b441cb,2026-09-24T15:44:39Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,17,1167
s_cb5adae25c,2026-09-24T15:51:16Z,forge-assist,ide-plugin,svc-ide-gw,u_17e4d4,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,51
s_d537fee582,2026-09-24T15:56:52Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,79
s_25170e567c,2026-09-24T16:01:19Z,forge-assist,web,u_059265,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,12,661
s_ba4d8161a2,2026-09-24T16:03:32Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,288
s_d7edae276c,2026-09-24T16:04:08Z,forge-assist,web,u_ad4183,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,110
s_2fa1ac0565,2026-09-24T16:05:44Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,405
s_bb02505961,2026-09-24T16:05:52Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,299
s_f1d70b2dbb,2026-09-24T16:08:57Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,152
s_5f90df2077,2026-09-24T16:11:17Z,forge-assist,ide-plugin,svc-ide-gw,u_f201a1,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,53
s_0372e02c12,2026-09-24T16:12:00Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,153
s_a67aeac4ce,2026-09-24T16:15:06Z,forge-assist,ide-plugin,svc-ide-gw,u_10fec3,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,296
s_86c660a943,2026-09-24T16:23:05Z,forge-assist,ide-plugin,svc-ide-gw,u_2915c4,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,84
s_d669a0e158,2026-09-24T16:25:16Z,forge-assist,web,u_34f5d7,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,100
s_7e08a6173c,2026-09-24T16:25:17Z,forge-assist,web,u_61fcb6,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,234
s_83219751b3,2026-09-24T16:26:01Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,172
s_7a3e75c0c7,2026-09-24T16:26:46Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,115
s_0fde080f28,2026-09-24T16:31:54Z,forge-assist,ide-plugin,svc-ide-gw,u_c542e8,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,18,1029
s_5aad2ce7c7,2026-09-24T16:32:19Z,forge-assist,ide-plugin,svc-ide-gw,u_cd23cc,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,4,341
s_4a6d85b1d9,2026-09-24T16:32:27Z,forge-assist,ide-plugin,svc-ide-gw,u_711be7,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,24,529
s_9b0e586bb4,2026-09-24T16:32:58Z,forge-assist,cli,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,98
s_bf5767594b,2026-09-24T16:41:24Z,forge-assist,web,u_ad1fa0,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,265
s_f425cd8aac,2026-09-24T16:42:49Z,forge-assist,web,u_29654e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,19,417
s_7154967972,2026-09-24T16:45:08Z,forge-assist,web,u_c3403d,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,207
s_4486ce6af6,2026-09-24T17:00:56Z,forge-assist,ide-plugin,svc-ide-gw,u_059265,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,11,644
s_725e73a746,2026-09-24T17:03:29Z,forge-assist,web,u_dea436,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,5,607
s_70aa45e1cc,2026-09-24T17:04:59Z,forge-assist,web,u_a36b9d,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,15,544
s_0c56ad1e13,2026-09-24T17:07:21Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,1,275
s_f9f9f897e8,2026-09-24T17:13:11Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,17,41,2139
s_8328f46093,2026-09-24T17:25:36Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,canary-rc2,atlas9-b3rc2,14bfba44dea0,18,6,675
s_1e17cd3dbe,2026-09-24T17:26:27Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,4,373
s_4fdf014a7b,2026-09-24T17:27:36Z,forge-assist,web,u_f201a1,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,11,354
s_09e5cae3f7,2026-09-24T17:29:25Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,8,494
s_08b8107a33,2026-09-24T17:32:26Z,forge-assist,ide-plugin,svc-ide-gw,u_ea72a3,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,26
s_7731cea1e1,2026-09-24T17:38:08Z,forge-assist,ide-plugin,svc-ide-gw,u_288c67,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,74
s_251622aa28,2026-09-24T17:38:23Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,6,587
s_4942b52feb,2026-09-24T17:40:48Z,forge-assist,web,u_96ab64,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,82
s_821abb4760,2026-09-24T17:46:37Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,12,345
s_1eaff2a411,2026-09-24T17:54:59Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,4,725
s_ba8c994539,2026-09-24T17:56:33Z,forge-assist,web,u_d04136,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,3,563
s_f729ff973d,2026-09-24T17:56:56Z,forge-assist,web,u_f518d3,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,186
s_bae7e5bb29,2026-09-24T18:13:58Z,forge-assist,web,u_65fb1a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,359
s_19fe5351f6,2026-09-24T18:19:45Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,309
s_a082b0031f,2026-09-24T18:28:45Z,forge-assist,ide-plugin,svc-ide-gw,u_c263cb,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,100
s_52441ac63c,2026-09-24T19:22:08Z,forge-assist,web,u_d4791e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,359
s_4db3d7160d,2026-09-24T19:37:23Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,196
s_ef56c8b45e,2026-09-24T22:08:23Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,3,484
s_f1bc840aa7,2026-09-24T22:09:54Z,forge-assist,ide-plugin,svc-ide-gw,u_17e4d4,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,4,395
s_c39dacccf6,2026-09-25T05:54:33Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,canary-rc2,atlas9-b3rc2,14bfba44dea0,13,24,608
s_32225e4d35,2026-09-25T06:47:07Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,603
s_5f95ad6eb1,2026-09-25T06:53:55Z,forge-assist,cli,u_a36b9d,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,2,663
s_269a9c8e49,2026-09-25T06:57:39Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,9,650
s_35f502f7fa,2026-09-25T07:11:14Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,7,493
s_b581842999,2026-09-25T07:34:16Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,14,570
s_6c7ba6f410,2026-09-25T07:58:37Z,forge-assist,ide-plugin,svc-ide-gw,u_8df161,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,11,718
s_73d088d3bf,2026-09-25T08:16:24Z,forge-assist,ide-plugin,svc-ide-gw,u_b65df5,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,335
s_18b328b659,2026-09-25T08:19:05Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,342
s_177d0bbeba,2026-09-25T08:42:39Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,144
s_a2bd6f4b41,2026-09-25T09:15:52Z,forge-assist,cli,u_a62a01,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,7,239
s_9741a259c1,2026-09-25T09:32:56Z,forge-assist,ide-plugin,svc-ide-gw,u_61fcb6,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,99
s_7910dd88d4,2026-09-25T09:42:04Z,forge-assist,ide-plugin,svc-ide-gw,u_9d8afa,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,6,784
s_581d89d864,2026-09-25T09:56:35Z,forge-assist,ide-plugin,svc-ide-gw,u_a81d00,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,13,391
s_47c879fc93,2026-09-25T09:56:38Z,forge-assist,ide-plugin,svc-ide-gw,u_a70d1a,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,183
s_2225b5866e,2026-09-25T09:56:42Z,forge-assist,web,u_67877f,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,65
s_49de40772c,2026-09-25T09:58:36Z,forge-assist,web,u_aff638,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,24,718
s_b9541ce066,2026-09-25T10:04:30Z,forge-assist,web,u_545979,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,119
s_5ba9b65a4a,2026-09-25T10:08:16Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,107
s_e2a7ce3b8b,2026-09-25T10:23:39Z,forge-assist,web,u_059265,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,199
s_76185e0610,2026-09-25T10:26:51Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,canary-rc2,atlas9-b3rc2,14bfba44dea0,21,45,1822
s_3af283cc70,2026-09-25T10:30:41Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,257
s_f5d2d5ee28,2026-09-25T10:33:16Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,10,581
s_c54373f9df,2026-09-25T10:34:56Z,forge-assist,web,u_ebe6f4,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,11,593
s_df97d3b3d6,2026-09-25T10:36:03Z,forge-assist,web,u_059265,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,139
s_a9f905f4aa,2026-09-25T10:41:32Z,forge-assist,ide-plugin,svc-ide-gw,u_9d8afa,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,9,241
s_05c767f707,2026-09-25T10:43:09Z,forge-assist,ide-plugin,svc-ide-gw,u_ad4183,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,12,670
s_7145f9c060,2026-09-25T11:01:51Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,6,285
s_d5b3f7032f,2026-09-25T11:04:11Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,2,122
s_a29e731f66,2026-09-25T11:04:56Z,forge-assist,web,u_ad1fa0,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,280
s_dd4c633c2f,2026-09-25T11:06:42Z,forge-assist,ide-plugin,svc-ide-gw,u_ea72a3,canary-rc2,atlas9-b3rc2,14bfba44dea0,16,19,1901
s_2d25cfbb53,2026-09-25T11:14:31Z,forge-assist,ide-plugin,svc-ide-gw,u_288c67,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,367
s_53f5088f3a,2026-09-25T11:15:39Z,forge-assist,web,u_d7ef4b,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,9,789
s_18c9351483,2026-09-25T11:23:17Z,forge-assist,ide-plugin,svc-ide-gw,u_560bb8,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,2,242
s_0bdc847e13,2026-09-25T11:26:56Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,208
s_30a4b90c46,2026-09-25T11:29:28Z,forge-assist,web,u_96ab64,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,413
s_7f670fbd2c,2026-09-25T11:32:43Z,forge-assist,cli,u_614507,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,6,680
s_26704606d2,2026-09-25T11:40:03Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,16,916
s_a372e03bb4,2026-09-25T11:40:26Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,91
s_feb10ef73c,2026-09-25T11:41:49Z,forge-assist,web,u_87fc18,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,5,461
s_a8b7b4c84d,2026-09-25T11:48:52Z,forge-assist,web,u_29654e,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,6,151
s_c9e406151a,2026-09-25T11:51:44Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,474
s_924c0ec653,2026-09-25T11:53:40Z,forge-assist,cli,u_f518d3,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,11,691
s_6c0fb55ed5,2026-09-25T12:00:11Z,forge-assist,ide-plugin,svc-ide-gw,u_9f6619,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,5,608
s_8ee966b52c,2026-09-25T12:16:23Z,forge-assist,web,u_cd23cc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,224
s_af20583171,2026-09-25T12:28:17Z,forge-assist,ide-plugin,svc-ide-gw,u_226b4b,canary-rc2,atlas9-b3rc2,14bfba44dea0,14,10,1478
s_ba8f41ea1f,2026-09-25T12:28:23Z,forge-assist,ide-plugin,svc-ide-gw,u_912b98,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,90
s_11ae34a5f2,2026-09-25T12:33:08Z,forge-assist,web,u_9f6619,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,14,1165
s_5b3d6b29de,2026-09-25T12:33:12Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,265
s_4b08ef5e84,2026-09-25T12:34:43Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,canary-rc2,atlas9-b3rc2,14bfba44dea0,34,11,3589
s_19f4050919,2026-09-25T12:36:26Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,99
s_e4adc62fd0,2026-09-25T12:36:51Z,forge-assist,web,u_545979,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,222
s_904ab6f933,2026-09-25T12:40:05Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,11,656
s_8e4cc0ada7,2026-09-25T12:44:31Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,126
s_f6a99ca62e,2026-09-25T12:48:08Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,90
s_dbdc7a2af2,2026-09-25T12:50:18Z,forge-assist,web,u_7e21c6,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,120
s_e5471a7f7a,2026-09-25T12:56:41Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,canary-rc2,atlas9-b3rc2,14bfba44dea0,16,8,1201
s_b582a1fdb3,2026-09-25T12:57:19Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,7,283
s_2f835a72d3,2026-09-25T13:00:30Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,7,161
s_40dba583b1,2026-09-25T13:02:05Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,10,507
s_9bbe29d9da,2026-09-25T13:05:03Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,73
s_923e1f1d65,2026-09-25T13:10:36Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,83
s_1a172a331c,2026-09-25T13:14:30Z,forge-assist,web,u_9d8afa,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,9,948
s_0171a48ab8,2026-09-25T13:14:37Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,139
s_289bdb61c0,2026-09-25T13:21:53Z,forge-assist,ide-plugin,svc-ide-gw,u_ea72a3,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,5,243
s_842f9e3643,2026-09-25T13:30:14Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,2,73
s_1362702a05,2026-09-25T13:32:17Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,10,301
s_35d31a5063,2026-09-25T13:37:00Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,8,1098
s_3e117d30ce,2026-09-25T13:39:42Z,forge-assist,ide-plugin,svc-ide-gw,u_032d3f,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,312
s_69b202f0a5,2026-09-25T13:40:48Z,forge-assist,ide-plugin,svc-ide-gw,u_55810e,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,122
s_faafda28d6,2026-09-25T13:49:31Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,219
s_1fc38579f9,2026-09-25T14:22:00Z,forge-assist,ide-plugin,svc-ide-gw,u_560bb8,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,12,609
s_31d569a42c,2026-09-25T14:31:13Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,269
s_0eff76f26d,2026-09-25T14:41:54Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,9,365
s_55e3f287ee,2026-09-25T14:47:17Z,forge-assist,web,u_a62a01,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,5,407
s_a1d82079cf,2026-09-25T14:52:36Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,12,12,659
s_bc4cfedf68,2026-09-25T14:53:07Z,forge-assist,ide-plugin,svc-ide-gw,u_10fec3,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,697
s_189eff5b8e,2026-09-25T14:53:22Z,forge-assist,ide-plugin,svc-ide-gw,u_67877f,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,6,170
s_860d3a88dc,2026-09-25T14:54:20Z,forge-assist,web,u_42c8b9,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,5,162
s_962f4e47a2,2026-09-25T14:54:44Z,forge-assist,ide-plugin,svc-ide-gw,u_d7ef4b,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,4,1114
s_4d49f77682,2026-09-25T14:56:03Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,10,257
s_5e532f7e5e,2026-09-25T14:59:43Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,16,244
s_e4b603b986,2026-09-25T15:07:43Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,57
s_89ecf76189,2026-09-25T15:08:30Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,9,474
s_d759d6c548,2026-09-25T15:10:29Z,forge-assist,ide-plugin,svc-ide-gw,u_456355,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,8,1132
s_7e949f9df5,2026-09-25T15:11:28Z,forge-assist,ide-plugin,svc-ide-gw,u_e6d37a,canary-rc2,atlas9-b3rc2,14bfba44dea0,13,24,862
s_36ef756758,2026-09-25T15:13:19Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,123
s_b5226c2a5f,2026-09-25T15:13:30Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,51
s_29d8f0d50b,2026-09-25T15:13:51Z,forge-assist,ide-plugin,svc-ide-gw,u_c2cf61,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,442
s_8dae651c54,2026-09-25T15:15:09Z,forge-assist,web,u_4c8d73,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,3,449
s_bb90a9f037,2026-09-25T15:16:57Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,18,1216
s_cdc78602fb,2026-09-25T15:17:55Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,5,132
s_12a0ae61ac,2026-09-25T15:19:55Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,3,210
s_26028910a4,2026-09-25T15:38:29Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,305
s_e97d7ceff7,2026-09-25T15:44:32Z,forge-assist,web,u_f201a1,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,253
s_b2294da31c,2026-09-25T15:45:36Z,forge-assist,ide-plugin,svc-ide-gw,u_b9ff2a,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,144
s_144915e82a,2026-09-25T15:56:43Z,forge-assist,web,u_fefebc,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,236
s_a41b553533,2026-09-25T16:00:05Z,forge-assist,ide-plugin,svc-ide-gw,u_8c36e1,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,461
s_78d0f04c9c,2026-09-25T16:06:01Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,6,819
s_d77d610628,2026-09-25T16:07:17Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,7,556
s_b412240635,2026-09-25T16:20:50Z,forge-assist,ide-plugin,svc-ide-gw,u_67877f,canary-rc2,atlas9-b3rc2,14bfba44dea0,19,18,1493
s_9da9ee1825,2026-09-25T16:29:24Z,forge-assist,web,u_d04136,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,6,113
s_012b81600a,2026-09-25T16:36:06Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,8,228
s_47533fd8a6,2026-09-25T16:38:52Z,forge-assist,web,u_550776,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,7,214
s_a2e58ea388,2026-09-25T16:38:52Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,151
s_e4d7c0bd13,2026-09-25T16:39:07Z,forge-assist,web,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,102
s_080b93cd7e,2026-09-25T16:40:11Z,forge-assist,cli,u_e7bd96,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,104
s_c8cc7c09fc,2026-09-25T16:43:23Z,forge-assist,ide-plugin,svc-ide-gw,u_8c36e1,canary-rc2,atlas9-b3rc2,14bfba44dea0,18,18,2220
s_4fe1fbc212,2026-09-25T16:52:33Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,6,79
s_f358e3fe7e,2026-09-25T16:58:55Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,11,559
s_4ff3e51dfb,2026-09-25T17:11:21Z,forge-assist,web,u_c542e8,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,10,868
s_65acd5fad5,2026-09-25T17:19:08Z,forge-assist,web,u_c542e8,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,8,981
s_ff64c1a0be,2026-09-25T17:19:55Z,forge-assist,ide-plugin,svc-ide-gw,u_b9ff2a,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,26,617
s_50db260d0f,2026-09-25T17:29:40Z,forge-assist,ide-plugin,svc-ide-gw,u_6f91a2,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,3,633
s_6fe66684ff,2026-09-25T17:44:26Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,0,108
s_13d96ae12c,2026-09-25T18:02:08Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,177
s_4a2d2c32a3,2026-09-25T18:28:51Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,309
s_325ce1772a,2026-09-25T18:33:43Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,0,241
s_537ce44f2c,2026-09-25T19:03:12Z,forge-assist,web,u_614507,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,171
s_7976ef9052,2026-09-25T19:37:33Z,forge-assist,web,u_a70d1a,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,8,448
s_e5328280b3,2026-09-25T19:55:42Z,forge-assist,ide-plugin,svc-ide-gw,u_b9ff2a,canary-rc2,atlas9-b3rc2,14bfba44dea0,16,38,2028
s_dd04de39e7,2026-09-25T20:31:26Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,13,289
s_d5862b4a08,2026-09-25T20:48:18Z,forge-assist,web,u_1a778b,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,1,161
s_c24e77566d,2026-09-25T20:51:23Z,forge-assist,web,u_85300c,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,17,1027
s_f2b6593442,2026-09-25T20:58:24Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,9,1133
s_784897459d,2026-09-25T21:15:27Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,196
s_d0535527ac,2026-09-25T21:24:40Z,forge-assist,web,u_ebe6f4,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,93
s_859c144187,2026-09-25T21:37:18Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,59
s_b7ca513447,2026-09-26T07:03:32Z,forge-assist,ide-plugin,svc-ide-gw,u_0caf5e,canary-rc2,atlas9-b3rc2,14bfba44dea0,10,10,1012
s_a6632262be,2026-09-26T11:01:10Z,forge-assist,ide-plugin,svc-ide-gw,u_270c9f,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,2,430
s_6331fa77c8,2026-09-26T11:13:41Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,canary-rc2,atlas9-b3rc2,14bfba44dea0,8,10,1023
s_96018fb4a2,2026-09-26T11:17:13Z,forge-assist,cli,u_dea436,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,18,31,1215
s_a860ad95a3,2026-09-26T11:26:19Z,forge-assist,ide-plugin,svc-ide-gw,u_822072,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,56
s_e57a738bcd,2026-09-26T11:42:07Z,forge-assist,web,u_4c8d73,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,0,66
s_42dd778f10,2026-09-26T12:08:12Z,forge-assist,ide-plugin,svc-ide-gw,u_8c36e1,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,1,138
s_406fed7e21,2026-09-26T12:14:41Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,133
s_07dc742e6c,2026-09-26T15:27:35Z,forge-assist,web,u_8df161,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,3,59
s_09eb46933d,2026-09-26T17:19:17Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,95
s_5d5a3caaf3,2026-09-27T09:11:49Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,22,610
s_2ea1ef2954,2026-09-27T11:52:17Z,forge-assist,ide-plugin,svc-ide-gw,u_17e4d4,canary-rc2,atlas9-b3rc2,14bfba44dea0,6,2,298
s_88b5c90f9d,2026-09-27T12:08:44Z,forge-assist,ide-plugin,svc-ide-gw,u_ad1fa0,canary-rc2,atlas9-b3rc2,14bfba44dea0,9,6,1030
s_9b0c42cb35,2026-09-27T12:49:26Z,forge-assist,ide-plugin,svc-ide-gw,u_85300c,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,1,173
s_2af323d2d6,2026-09-27T12:57:47Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,12,405
s_1b4fa741b8,2026-09-27T14:49:19Z,forge-assist,ide-plugin,svc-ide-gw,u_099153,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,7,254
s_b84a26337d,2026-09-27T14:57:08Z,forge-assist,ide-plugin,svc-ide-gw,u_b65df5,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,5,218
s_aba60d9df3,2026-09-27T15:09:23Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,12,299
s_89803a70f9,2026-09-27T15:34:08Z,forge-assist,ide-plugin,svc-ide-gw,u_711be7,canary-rc2,atlas9-b3rc2,14bfba44dea0,4,5,200
s_bebfaf8a67,2026-09-27T17:53:09Z,forge-assist,web,u_c3403d,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,3,3,283
s_63ec7c96eb,2026-09-27T18:57:39Z,forge-assist,cli,u_a81d00,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,110

==== telemetry/sessions_sample.csv ====
session_id,started_utc,surface,client,principal,obo_user,route,backend,image_sha256_12,turns,tool_calls,duration_s
s_d557c6eda7,2026-08-31T07:55:44Z,procure-analyst,web,u_8fdb83,-,default,procure9-r4,8de5c8a86f8c,4,1,553
s_16f60f9b85,2026-08-31T10:29:12Z,forge-assist,web,u_0e6f3e,-,default,atlas9-b1,fb9a99229513,3,1,419
s_9ca9cd165d,2026-08-31T10:58:06Z,forge-assist,ide-plugin,svc-ide-gw,u_270c9f,default,atlas9-b1,fb9a99229513,6,13,256
s_179f844b7c,2026-08-31T13:12:19Z,support-agent,web,u_d4791e,-,default,atlas9-b1,fb9a99229513,10,7,1127
s_86d06cd958,2026-08-31T14:31:02Z,triage-bot,ide-plugin,svc-ide-gw,u_8946c6,default,atlas9-b1,fb9a99229513,7,10,203
s_b66c87aeb4,2026-08-31T14:56:18Z,triage-bot,ide-plugin,svc-ide-gw,u_32591b,default,atlas9-b1,fb9a99229513,12,26,1300
s_db8393dac9,2026-08-31T16:42:13Z,sandbox-x,web,u_d4791e,-,default,atlas9-b1,fb9a99229513,5,5,439
s_aaeb2b6029,2026-08-31T20:20:06Z,support-agent,cli,u_b58c8f,-,default,atlas9-b1,fb9a99229513,8,10,510
s_c01a465c7f,2026-09-01T03:46:46Z,sandbox-x,web,u_b88307,-,default,atlas9-b1,fb9a99229513,1,2,89
s_1fac8d70ce,2026-09-01T08:47:16Z,forge-assist,ide-plugin,svc-ide-gw,u_96ab64,default,atlas9-b1,fb9a99229513,8,7,1109
s_b95a8d2fad,2026-09-01T11:38:04Z,docs-writer,web,u_bf5866,-,default,scribe5-b2,c668abd43045,4,2,542
s_4a55f7d0b0,2026-09-01T12:08:33Z,forge-assist,ide-plugin,svc-ide-gw,u_a70d1a,default,atlas9-b1,fb9a99229513,9,15,1098
s_39cd953db2,2026-09-01T12:29:43Z,forge-assist,web,u_aff638,-,default,atlas9-b1,fb9a99229513,2,1,279
s_60c690e857,2026-09-01T13:01:22Z,forge-assist,web,u_0caf5e,-,default,atlas9-b1,fb9a99229513,4,9,197
s_830b68cfa9,2026-09-01T13:10:34Z,nb-agent-research,web,u_ad4183,-,default,atlas9-b2,3dbcc7b0bca0,9,11,550
s_1b0ae3f9af,2026-09-01T13:43:40Z,support-agent,web,u_b88307,-,default,atlas9-b1,fb9a99229513,4,2,323
s_55c025df92,2026-09-01T14:12:27Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,default,atlas9-b1,fb9a99229513,7,13,332
s_d725d5375c,2026-09-01T15:50:42Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,default,atlas9-b1,fb9a99229513,6,4,467
s_cf886c88ff,2026-09-01T16:18:01Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b1,fb9a99229513,4,5,343
s_7900b1b64f,2026-09-01T16:51:39Z,docs-writer,web,u_5e92f8,-,default,scribe5-b2,c668abd43045,3,0,130
s_7c03aeafaa,2026-09-02T08:45:06Z,triage-bot,web,u_550776,-,default,atlas9-b1,fb9a99229513,7,17,651
s_592fc9625c,2026-09-02T11:59:27Z,support-agent,web,u_96ab64,-,default,atlas9-b1,fb9a99229513,3,6,215
s_95bc39bd71,2026-09-02T13:41:43Z,forge-assist,web,u_5a6f53,-,canary-b2,atlas9-b2,3dbcc7b0bca0,2,4,223
s_b0d4ebc935,2026-09-02T17:16:25Z,nb-agent-research,web,u_099153,-,default,atlas9-b2,3dbcc7b0bca0,3,6,201
s_5b160a9392,2026-09-03T06:12:32Z,forge-assist,ide-plugin,svc-ide-gw,u_a3fb8d,canary-b2,atlas9-b2,3dbcc7b0bca0,4,3,356
s_e99b1faae3,2026-09-03T08:00:40Z,forge-assist,web,u_33a5fe,-,canary-b2,atlas9-b2,3dbcc7b0bca0,2,4,195
s_f2d9a81741,2026-09-03T09:15:47Z,forge-assist,web,u_fefebc,-,default,atlas9-b1,fb9a99229513,6,12,269
s_939a1877eb,2026-09-03T11:13:56Z,support-agent,web,u_a011e9,-,canary-b2,atlas9-b2,3dbcc7b0bca0,13,4,897
s_09f5a686e7,2026-09-03T14:57:19Z,support-agent,web,u_32591b,-,canary-b2,atlas9-b2,3dbcc7b0bca0,5,1,606
s_7a2b01ad3e,2026-09-03T15:00:30Z,forge-assist,ide-plugin,svc-ide-gw,u_ed9f61,default,atlas9-b1,fb9a99229513,9,6,331
s_62c7adaa45,2026-09-03T15:14:34Z,forge-assist,ide-plugin,svc-ide-gw,u_ad4183,default,atlas9-b1,fb9a99229513,32,76,2079
s_d3e255e544,2026-09-03T15:21:13Z,docs-writer,ide-plugin,svc-ide-gw,u_533dce,default,scribe5-b2,c668abd43045,16,23,400
s_5357697834,2026-09-03T16:03:15Z,forge-assist,ide-plugin,svc-ide-gw,u_2915c4,default,atlas9-b1,fb9a99229513,1,2,133
s_501c7279ea,2026-09-03T16:07:36Z,triage-bot,web,u_063d1c,-,default,atlas9-b1,fb9a99229513,1,2,47
s_e7391ea667,2026-09-03T17:10:33Z,forge-assist,web,u_9f6619,-,default,atlas9-b1,fb9a99229513,6,13,344
s_c0459d5c46,2026-09-04T04:32:26Z,forge-assist,cli,u_c542e8,-,default,atlas9-b1,fb9a99229513,9,6,789
s_06f820d2db,2026-09-04T07:56:08Z,procure-analyst,web,u_780bb2,-,default,procure9-r4,8de5c8a86f8c,4,4,283
s_39e2dc2b9d,2026-09-04T08:14:08Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,canary-b2,atlas9-b2,3dbcc7b0bca0,1,2,75
s_4447ae48c8,2026-09-04T10:24:41Z,triage-bot,web,u_b65df5,-,canary-b2,atlas9-b2,3dbcc7b0bca0,2,0,194
s_e7e5b3f7f3,2026-09-04T12:57:22Z,triage-bot,web,u_56439b,-,default,atlas9-b1,fb9a99229513,4,6,282
s_e74c7002b1,2026-09-04T13:47:31Z,support-agent,web,u_1a11da,-,canary-b2,atlas9-b2,3dbcc7b0bca0,10,8,468
s_67686ab843,2026-09-04T14:25:14Z,forge-assist,web,u_aff638,-,default,atlas9-b1,fb9a99229513,5,9,477
s_cccfa8f4c8,2026-09-04T14:25:23Z,triage-bot,web,u_1a778b,-,default,atlas9-b1,fb9a99229513,12,6,1602
s_077e13d8b6,2026-09-04T15:17:04Z,docs-writer,ide-plugin,svc-ide-gw,u_064456,default,scribe5-b2,c668abd43045,1,0,54
s_b1860b8e03,2026-09-04T18:01:58Z,docs-writer,web,u_1b03a2,-,default,scribe5-b2,c668abd43045,11,22,399
s_0a8e7c2358,2026-09-06T16:27:49Z,nb-agent-research,web,u_fec1bb,-,default,atlas9-b2,3dbcc7b0bca0,8,18,712
s_fd724b9bc2,2026-09-07T09:42:03Z,forge-assist,ide-plugin,svc-ide-gw,u_029373,default,atlas9-b1,fb9a99229513,4,4,220
s_1483fbb8f4,2026-09-07T11:30:57Z,forge-assist,web,u_a36b9d,-,default,atlas9-b1,fb9a99229513,3,3,196
s_311f5195eb,2026-09-07T13:08:05Z,triage-bot,web,u_b65df5,-,canary-b2,atlas9-b2,3dbcc7b0bca0,4,6,238
s_daeffbf55b,2026-09-07T15:16:00Z,support-agent,web,u_a3fb8d,-,default,atlas9-b1,fb9a99229513,5,8,631
s_59d96ae6fb,2026-09-07T15:49:42Z,triage-bot,web,u_063d1c,-,default,atlas9-b1,fb9a99229513,4,9,549
s_62806a9cae,2026-09-07T19:41:56Z,forge-assist,web,u_099153,-,default,atlas9-b1,fb9a99229513,5,6,531
s_6ca700aa1a,2026-09-08T10:05:46Z,procure-analyst,web,u_eee321,-,default,procure9-r4,8de5c8a86f8c,4,5,328
s_fed8e56c11,2026-09-08T10:11:50Z,procure-analyst,web,u_7200c2,-,default,procure9-r4,8de5c8a86f8c,2,1,99
s_5c517a94bf,2026-09-08T12:00:39Z,forge-assist,ide-plugin,svc-ide-gw,u_8df161,canary-b2,atlas9-b2,3dbcc7b0bca0,3,2,307
s_5345be1ead,2026-09-08T12:09:54Z,procure-analyst,web,u_ad1fa0,-,default,procure9-r4,8de5c8a86f8c,14,18,1819
s_2b3e39e19a,2026-09-08T12:10:08Z,triage-bot,web,u_1a778b,-,default,atlas9-b1,fb9a99229513,4,5,454
s_c26aad2716,2026-09-08T12:22:33Z,triage-bot,cli,u_1b35bc,-,default,atlas9-b1,fb9a99229513,3,4,351
s_6dfb0b4728,2026-09-08T14:59:22Z,procure-analyst,web,u_979098,-,default,procure9-r4,8de5c8a86f8c,3,6,158
s_982189a228,2026-09-08T15:28:02Z,triage-bot,web,u_e142c9,-,canary-b2,atlas9-b2,3dbcc7b0bca0,3,0,100
s_e6f911bffb,2026-09-08T17:19:56Z,forge-assist,ide-plugin,svc-ide-gw,u_42c8b9,default,atlas9-b1,fb9a99229513,7,12,717
s_1eee9e5bc5,2026-09-08T18:11:02Z,sandbox-x,web,u_064456,-,default,atlas9-b1,fb9a99229513,6,6,649
s_62d50f12bc,2026-09-08T20:40:23Z,forge-assist,web,u_29654e,-,default,atlas9-b1,fb9a99229513,3,5,195
s_a1cbe9bbb0,2026-09-09T09:47:39Z,support-agent,web,u_67877f,-,default,atlas9-b1,fb9a99229513,5,2,170
s_8ad4655d29,2026-09-09T10:32:45Z,triage-bot,web,u_b65df5,-,canary-b2,atlas9-b2,3dbcc7b0bca0,13,22,636
s_ddc75e2d68,2026-09-09T10:36:00Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,default,atlas9-b1,fb9a99229513,2,2,212
s_33e6f6769b,2026-09-09T10:41:38Z,docs-writer,web,u_064456,-,default,scribe5-b2,c668abd43045,3,1,374
s_30b126e142,2026-09-09T11:06:17Z,nb-agent-research,web,u_099153,-,default,atlas9-b2,3dbcc7b0bca0,5,3,605
s_2c2216c55e,2026-09-09T11:50:48Z,nb-agent-research,web,u_550776,-,default,atlas9-b2,3dbcc7b0bca0,6,7,733
s_d08d4316f5,2026-09-09T12:32:19Z,triage-bot,web,u_1a778b,-,default,atlas9-b1,fb9a99229513,4,6,221
s_5b29f048ff,2026-09-09T13:51:05Z,triage-bot,web,u_eddc6e,-,default,atlas9-b1,fb9a99229513,6,8,830
s_4ade810f6b,2026-09-09T14:55:57Z,forge-assist,ide-plugin,svc-ide-gw,u_d4791e,default,atlas9-b1,fb9a99229513,7,13,841
s_1e81996661,2026-09-09T15:19:21Z,docs-writer,cli,u_533dce,-,default,scribe5-b2,c668abd43045,10,22,348
s_8df9368896,2026-09-09T18:18:40Z,docs-writer,ide-plugin,svc-ide-gw,u_7e21c6,default,scribe5-b2,c668abd43045,2,4,279
s_7fa448fcae,2026-09-09T18:39:09Z,triage-bot,web,u_e9e7f4,-,canary-b2,atlas9-b2,3dbcc7b0bca0,62,70,7633
s_b91b479ded,2026-09-10T08:17:28Z,forge-assist,ide-plugin,svc-ide-gw,u_ede57b,default,atlas9-b1,fb9a99229513,1,1,51
s_f71f2ec700,2026-09-10T09:08:05Z,procure-analyst,web,u_c0e648,-,default,procure9-r4,8de5c8a86f8c,14,19,666
s_82b3cceef6,2026-09-10T11:52:51Z,procure-analyst,web,u_0eae5c,-,default,procure9-r4,8de5c8a86f8c,4,9,418
s_ad74e533ca,2026-09-10T12:09:18Z,support-agent,cli,u_69db67,-,default,atlas9-b1,fb9a99229513,7,15,300
s_5b957fc482,2026-09-10T12:36:00Z,support-agent,web,u_32591b,-,canary-b2,atlas9-b2,3dbcc7b0bca0,6,8,401
s_6e0f751ee4,2026-09-10T13:13:32Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,default,atlas9-b1,fb9a99229513,6,14,567
s_4e76431a9a,2026-09-10T13:44:38Z,docs-writer,web,u_2915c4,-,default,scribe5-b2,c668abd43045,9,7,709
s_6476826e0b,2026-09-10T15:01:53Z,support-agent,web,u_4c8d73,-,default,atlas9-b1,fb9a99229513,4,6,506
s_e7b8c55e6d,2026-09-10T16:21:28Z,sandbox-x,web,u_45d5e0,-,default,atlas9-b1,fb9a99229513,6,8,458
s_c3aa14fc5c,2026-09-10T17:20:56Z,forge-assist,ide-plugin,svc-ide-gw,u_61fcb6,default,atlas9-b1,fb9a99229513,1,2,87
s_ea04b0906d,2026-09-10T18:20:27Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,default,atlas9-b1,fb9a99229513,7,9,923
s_0da1c02bc7,2026-09-10T18:34:56Z,docs-writer,cli,u_c263cb,-,default,scribe5-b2,c668abd43045,10,23,917
s_ff06ed1866,2026-09-10T19:44:31Z,support-agent,web,u_1a11da,-,canary-b2,atlas9-b2,3dbcc7b0bca0,3,6,315
s_c9451660b9,2026-09-11T07:15:11Z,docs-writer,ide-plugin,svc-ide-gw,u_11e8d3,default,scribe5-b2,c668abd43045,1,0,134
s_fdac91604b,2026-09-11T07:32:24Z,procure-analyst,web,u_cf8cd5,-,default,procure9-r4,8de5c8a86f8c,2,3,191
s_48e4b67fcc,2026-09-11T08:41:17Z,nb-agent-research,web,u_550776,-,default,atlas9-b2,3dbcc7b0bca0,4,2,544
s_52c1571be8,2026-09-11T09:37:00Z,eval-harness-main,batch,svc-eval,-,default,atlas9-b1,fb9a99229513,257,0,3901
s_b54faf7dc5,2026-09-11T12:22:14Z,procure-analyst,web,u_8df161,-,default,procure9-r4,8de5c8a86f8c,10,18,557
s_59cfe85202,2026-09-11T12:29:41Z,support-agent,ide-plugin,svc-ide-gw,u_be8677,default,atlas9-b1,fb9a99229513,7,14,433
s_afcc518c7c,2026-09-11T12:49:59Z,triage-bot,web,u_a47b85,-,default,atlas9-b1,fb9a99229513,4,6,389
s_462fb3e22f,2026-09-11T13:42:32Z,nb-agent-research,web,u_11e8d3,-,default,atlas9-b2,3dbcc7b0bca0,3,5,171
s_f6e851a762,2026-09-11T14:25:03Z,support-agent,web,u_a3fb8d,-,default,atlas9-b1,fb9a99229513,4,9,248
s_9d21e9cf39,2026-09-11T14:53:09Z,triage-bot,web,u_e9e7f4,-,canary-b2,atlas9-b2,3dbcc7b0bca0,1,1,125
s_5dc3f9ade3,2026-09-11T15:05:02Z,procure-analyst,web,u_8fdb83,-,default,procure9-r4,8de5c8a86f8c,4,6,119
s_8945f6f365,2026-09-11T15:36:47Z,forge-assist,ide-plugin,svc-ide-gw,u_d7ef4b,default,atlas9-b1,fb9a99229513,2,0,160
s_47d14c59b5,2026-09-11T16:22:02Z,support-agent,web,u_c2cf61,-,default,atlas9-b1,fb9a99229513,5,7,468
s_401ddfeaa7,2026-09-12T11:57:42Z,triage-bot,web,u_ad1fa0,-,default,atlas9-b1,fb9a99229513,1,1,30
s_5fd6b85973,2026-09-13T16:33:42Z,triage-bot,web,u_a47b85,-,default,atlas9-b1,fb9a99229513,2,4,84
s_7ab9c8672c,2026-09-13T19:57:04Z,triage-bot,cli,u_17e4d4,-,default,atlas9-b1,fb9a99229513,5,3,414
s_94ac4d0ac0,2026-09-14T07:54:00Z,eval-harness-main,batch,svc-eval,-,default,atlas9-b1,fb9a99229513,144,0,1249
s_41ced7d1fe,2026-09-14T12:04:47Z,triage-bot,web,u_0eae5c,-,canary-b2,atlas9-b2,3dbcc7b0bca0,8,17,321
s_daf70341ce,2026-09-14T12:06:28Z,support-agent,cli,u_e4fcf2,-,canary-b2,atlas9-b2,3dbcc7b0bca0,2,2,90
s_c1aa23ebea,2026-09-14T12:10:35Z,nb-agent-research,web,u_193d4c,-,default,atlas9-b2,3dbcc7b0bca0,3,2,154
s_a5979f28b8,2026-09-14T12:12:40Z,docs-writer,web,u_822072,-,canary-b3,scribe5-b3,0b14c6b4ee9d,4,3,430
s_8279aa89b7,2026-09-14T12:33:36Z,forge-assist,ide-plugin,svc-ide-gw,u_aff638,default,atlas9-b1,fb9a99229513,4,9,531
s_d726766cf6,2026-09-14T13:18:05Z,nb-agent-research,web,u_6062d0,-,default,atlas9-b2,3dbcc7b0bca0,4,6,491
s_6233a50fbd,2026-09-14T14:38:13Z,triage-bot,web,u_6fad86,-,canary-b2,atlas9-b2,3dbcc7b0bca0,2,2,133
s_1279f020fb,2026-09-14T14:47:48Z,triage-bot,web,u_32591b,-,default,atlas9-b1,fb9a99229513,12,6,1169
s_53f5e3d4ac,2026-09-14T18:01:52Z,nb-agent-research,cli,u_d82c63,-,default,atlas9-b2,3dbcc7b0bca0,6,9,641
s_5b13c872b6,2026-09-15T07:44:13Z,forge-assist,ide-plugin,svc-ide-gw,u_032d3f,default,atlas9-b1,fb9a99229513,5,9,463
s_ddc90f51dd,2026-09-15T10:07:59Z,nb-agent-research,web,u_912b98,-,default,atlas9-b2,3dbcc7b0bca0,5,8,662
s_eab7a7c054,2026-09-15T11:01:57Z,forge-assist,web,u_9f6619,-,default,atlas9-b1,fb9a99229513,7,13,504
s_178a1500dc,2026-09-15T11:06:15Z,forge-assist,web,u_ed9f61,-,default,atlas9-b1,fb9a99229513,3,4,206
s_a91e3f1f33,2026-09-15T11:54:26Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b1,fb9a99229513,2,1,78
s_a3b0be683d,2026-09-15T13:05:14Z,forge-assist,ide-plugin,svc-ide-gw,u_61fcb6,default,atlas9-b1,fb9a99229513,2,1,189
s_9f4482cfe9,2026-09-15T14:56:21Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,default,atlas9-b1,fb9a99229513,7,4,399
s_d7d8d93b73,2026-09-15T15:07:06Z,nb-agent-research,web,u_0eae5c,-,default,atlas9-b2,3dbcc7b0bca0,2,1,82
s_1360f5057b,2026-09-15T16:23:26Z,nb-agent-research,web,u_0eae5c,-,default,atlas9-b2,3dbcc7b0bca0,3,6,251
s_15f209221b,2026-09-15T17:36:15Z,support-agent,web,u_0de081,-,default,atlas9-b1,fb9a99229513,4,5,541
s_008b20dc61,2026-09-16T07:23:49Z,triage-bot,ide-plugin,svc-ide-gw,u_098684,canary-b2,atlas9-b2,3dbcc7b0bca0,2,1,204
s_72bc1f668c,2026-09-16T09:52:20Z,forge-assist,ide-plugin,svc-ide-gw,u_50d684,default,atlas9-b1,fb9a99229513,1,0,43
s_0a0b0b6693,2026-09-16T09:55:16Z,procure-analyst,web,u_e6d37a,-,canary-r5,procure9-r5,fd1d5b9f6a03,5,2,212
s_e409860f72,2026-09-16T09:59:58Z,sandbox-x,web,u_d4791e,-,default,atlas9-b1,fb9a99229513,4,8,473
s_86ed8fa87f,2026-09-16T10:41:07Z,forge-assist,cli,u_711be7,-,default,atlas9-b1,fb9a99229513,3,4,188
s_6c4c89b6fb,2026-09-16T12:42:56Z,forge-assist,ide-plugin,svc-ide-gw,u_f518d3,default,atlas9-b1,fb9a99229513,5,1,299
s_aa242c7063,2026-09-16T12:43:20Z,forge-assist,web,u_aff638,-,default,atlas9-b1,fb9a99229513,4,9,424
s_f719024baa,2026-09-16T12:49:21Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b1,fb9a99229513,8,15,835
s_10759661b0,2026-09-16T13:13:20Z,nb-agent-research,web,u_6062d0,-,default,atlas9-b2,3dbcc7b0bca0,10,12,620
s_cfce026623,2026-09-16T14:44:19Z,docs-writer,web,u_032d3f,-,default,scribe5-b2,c668abd43045,2,4,183
s_b56c1c70d7,2026-09-16T14:57:03Z,support-agent,web,u_a62a01,-,default,atlas9-b1,fb9a99229513,2,3,163
s_d3e8e0997c,2026-09-16T15:12:01Z,support-agent,web,u_4defb4,-,default,atlas9-b1,fb9a99229513,6,12,744
s_0e3c9a4d32,2026-09-16T16:26:18Z,support-agent,web,u_e4fcf2,-,canary-b2,atlas9-b2,3dbcc7b0bca0,2,3,271
s_7dae935d02,2026-09-16T17:51:09Z,support-agent,web,u_67877f,-,default,atlas9-b1,fb9a99229513,5,12,527
s_9f30efba15,2026-09-16T19:32:09Z,forge-assist,ide-plugin,svc-ide-gw,u_accc77,default,atlas9-b1,fb9a99229513,3,5,210
s_340d15d703,2026-09-17T04:21:46Z,nb-agent-research,web,u_e6d37a,-,default,atlas9-b2,3dbcc7b0bca0,2,2,121
s_678210769a,2026-09-17T07:57:01Z,support-agent,web,u_a62a01,-,default,atlas9-b1,fb9a99229513,4,8,204
s_1a00e0ee51,2026-09-17T09:59:11Z,procure-analyst,web,u_ad1fa0,-,default,procure9-r4,8de5c8a86f8c,4,1,365
s_337052bdca,2026-09-17T11:54:25Z,forge-assist,web,u_34f5d7,-,default,atlas9-b1,fb9a99229513,10,6,352
s_aa008431fe,2026-09-17T11:59:42Z,forge-assist,web,u_a62a01,-,default,atlas9-b1,fb9a99229513,3,6,371
s_79534f5cad,2026-09-17T14:03:48Z,docs-writer,web,u_032d3f,-,default,scribe5-b2,c668abd43045,4,8,558
s_bd1a4aecf8,2026-09-17T15:35:02Z,forge-assist,web,u_ad4183,-,default,atlas9-b1,fb9a99229513,11,22,1162
s_323e62ed00,2026-09-17T19:17:03Z,forge-assist,web,u_7e21c6,-,default,atlas9-b1,fb9a99229513,6,5,197
s_6c82664802,2026-09-17T19:23:09Z,procure-analyst,cli,u_eee321,-,default,procure9-r4,8de5c8a86f8c,2,1,195
s_de876bfc86,2026-09-17T20:41:02Z,procure-analyst,web,u_0eae5c,-,canary-r5,procure9-r5,fd1d5b9f6a03,2,4,134
s_d013d3145b,2026-09-18T07:25:57Z,docs-writer,web,u_1b03a2,-,default,scribe5-b2,c668abd43045,13,30,972
s_6eae59285a,2026-09-18T07:35:45Z,docs-writer,ide-plugin,svc-ide-gw,u_8013b6,canary-b3,scribe5-b3,0b14c6b4ee9d,4,3,143
s_3c7db9ee85,2026-09-18T07:43:10Z,procure-analyst,web,u_0eae5c,-,canary-r5,procure9-r5,fd1d5b9f6a03,1,1,71
s_795a2d9f28,2026-09-18T08:28:15Z,forge-assist,web,u_c542e8,-,default,atlas9-b1,fb9a99229513,10,21,1090
s_b8b28b6978,2026-09-18T10:43:03Z,docs-writer,web,u_32591b,-,canary-b3,scribe5-b3,0b14c6b4ee9d,2,3,91
s_30ca0d325f,2026-09-18T10:48:47Z,forge-assist,ide-plugin,svc-ide-gw,u_939dc2,default,atlas9-b1,fb9a99229513,3,4,190
s_07a5ef9121,2026-09-18T13:03:01Z,nb-agent-research,web,u_ad1fa0,-,default,atlas9-b2,3dbcc7b0bca0,12,6,1210
s_be4dcd6517,2026-09-18T13:25:59Z,forge-assist,web,u_85300c,-,default,atlas9-b1,fb9a99229513,9,6,1199
s_646e2edcc0,2026-09-18T13:48:00Z,forge-assist,ide-plugin,svc-ide-gw,u_ed9f61,default,atlas9-b1,fb9a99229513,3,3,277
s_f005ed4a64,2026-09-18T14:21:58Z,procure-analyst,cli,u_1a5c00,-,default,procure9-r4,8de5c8a86f8c,3,3,350
s_5554a168d0,2026-09-18T15:09:22Z,nb-agent-research,web,u_939dc2,-,default,atlas9-b2,3dbcc7b0bca0,6,10,164
s_ef393966f7,2026-09-18T15:36:29Z,forge-assist,ide-plugin,svc-ide-gw,u_9a0d5b,default,atlas9-b1,fb9a99229513,5,2,422
s_fdf84d8d40,2026-09-18T15:45:49Z,procure-analyst,web,u_e6d37a,-,canary-r5,procure9-r5,fd1d5b9f6a03,3,1,280
s_68990ced7f,2026-09-18T17:58:49Z,support-agent,web,u_e4fcf2,-,canary-b2,atlas9-b2,3dbcc7b0bca0,11,21,393
s_597e96cad9,2026-09-19T13:16:14Z,forge-assist,ide-plugin,svc-ide-gw,u_a020d7,default,atlas9-b1,fb9a99229513,4,5,179
s_6883a9281c,2026-09-20T13:44:36Z,forge-assist,cli,u_ed9f61,-,default,atlas9-b1,fb9a99229513,2,3,156
s_5f034336ad,2026-09-21T11:08:12Z,nb-agent-research,web,u_939dc2,-,default,atlas9-b3rc2,14bfba44dea0,2,3,152
s_9b57831d82,2026-09-21T12:19:59Z,triage-bot,web,u_1b35bc,-,default,atlas9-b1,fb9a99229513,2,4,108
s_2713d8119c,2026-09-21T13:07:37Z,support-agent,web,u_2622df,-,default,atlas9-b1,fb9a99229513,5,8,442
s_cdb1245df1,2026-09-21T13:25:15Z,docs-writer,web,u_7e21c6,-,default,scribe5-b2,c668abd43045,7,10,912
s_97db63b1b3,2026-09-21T13:30:37Z,procure-analyst,web,u_63e4ec,-,default,procure9-r4,8de5c8a86f8c,5,8,225
s_91398b8fa7,2026-09-21T13:31:43Z,sandbox-x,web,u_aa6af1,-,default,atlas9-b1,fb9a99229513,7,11,935
s_5ab0a4925c,2026-09-21T15:34:10Z,triage-bot,web,u_e4c10e,-,default,atlas9-b1,fb9a99229513,3,2,296
s_0053a30c76,2026-09-21T17:07:59Z,docs-writer,ide-plugin,svc-ide-gw,u_11e8d3,default,scribe5-b2,c668abd43045,6,10,555
s_f8fa775ea9,2026-09-22T11:24:51Z,docs-writer,web,u_e9194c,-,canary-b3,scribe5-b3,0b14c6b4ee9d,4,3,317
s_fb64e03b40,2026-09-22T14:10:41Z,support-agent,web,u_9e481d,-,default,atlas9-b1,fb9a99229513,2,1,248
s_3d70c21958,2026-09-22T14:50:45Z,triage-bot,web,u_0a65c6,-,default,atlas9-b1,fb9a99229513,3,7,284
s_01ba838873,2026-09-22T15:14:12Z,procure-analyst,web,u_780bb2,-,default,procure9-r4,8de5c8a86f8c,3,2,213
s_d8aa8ba871,2026-09-22T17:43:46Z,docs-writer,ide-plugin,svc-ide-gw,u_11e8d3,default,scribe5-b2,c668abd43045,3,4,331
s_5d24f106be,2026-09-22T18:21:30Z,docs-writer,web,u_e655b7,-,default,scribe5-b2,c668abd43045,6,1,152
s_bcc3b5095d,2026-09-23T10:18:13Z,support-agent,web,u_e4fcf2,-,default,atlas9-b1,fb9a99229513,8,10,244
s_582167f3c7,2026-09-24T11:16:11Z,support-agent,web,u_a011e9,-,default,atlas9-b1,fb9a99229513,3,2,132
s_e178aa988c,2026-09-24T11:32:38Z,triage-bot,web,u_dea436,-,default,atlas9-b1,fb9a99229513,8,4,701
s_6f0d909e79,2026-09-24T12:22:54Z,procure-analyst,web,u_5a6f53,-,default,procure9-r4,8de5c8a86f8c,4,6,523
s_33513ce7fe,2026-09-24T12:47:03Z,procure-analyst,web,u_f78dd5,-,canary-r5,procure9-r5,fd1d5b9f6a03,3,7,283
s_356c7a0dd8,2026-09-24T13:52:07Z,nb-agent-research,web,u_fec1bb,-,default,atlas9-b3rc2,14bfba44dea0,2,4,85
s_a35eb65d48,2026-09-24T14:23:52Z,triage-bot,ide-plugin,svc-ide-gw,u_3e1a16,default,atlas9-b1,fb9a99229513,5,9,344
s_ccf50cb82e,2026-09-25T10:09:47Z,nb-agent-research,web,u_d82c63,-,default,atlas9-b3rc2,14bfba44dea0,4,4,382
s_e8fd8766a2,2026-09-25T11:52:29Z,support-agent,web,u_e7bd96,-,default,atlas9-b1,fb9a99229513,2,2,119
s_70488a6025,2026-09-25T13:32:00Z,triage-bot,web,u_170da4,-,default,atlas9-b1,fb9a99229513,3,1,94
s_138bef007d,2026-09-25T14:59:01Z,procure-analyst,web,u_7200c2,-,canary-r5,procure9-r5,fd1d5b9f6a03,7,14,552
s_bf354d1454,2026-09-25T16:15:53Z,procure-analyst,web,u_226b4b,-,default,procure9-r4,8de5c8a86f8c,5,1,691
s_d0210c94e2,2026-09-25T18:10:50Z,procure-analyst,web,u_eee321,-,default,procure9-r4,8de5c8a86f8c,4,1,191
s_b6dd0f85d9,2026-09-25T18:36:45Z,nb-agent-research,web,u_912b98,-,default,atlas9-b3rc2,14bfba44dea0,7,8,600
s_e3061f3d1b,2026-09-27T12:44:38Z,procure-analyst,web,u_f78dd5,-,canary-r5,procure9-r5,fd1d5b9f6a03,3,1,296
s_8dd4d09818,2026-09-28T09:28:09Z,docs-writer,cli,u_711be7,-,default,scribe5-b2,c668abd43045,6,10,217
s_2ab0c02990,2026-09-28T09:56:32Z,docs-writer,web,u_61fcb6,-,default,scribe5-b2,c668abd43045,2,2,190
s_adb5048e62,2026-09-28T10:27:45Z,forge-assist,web,u_ea72a3,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,186
s_7097e20373,2026-09-28T10:52:44Z,support-agent,ide-plugin,svc-ide-gw,u_a1fdd5,default,atlas9-b1,fb9a99229513,1,0,60
s_1a0af6fb52,2026-09-28T12:39:55Z,procure-analyst,web,u_780bb2,-,default,procure9-r4,8de5c8a86f8c,3,1,172
s_f496038c56,2026-09-28T13:13:18Z,support-agent,web,u_d30fbb,-,default,atlas9-b1,fb9a99229513,3,6,217
s_c5e6eb263a,2026-09-28T13:34:15Z,nb-agent-research,web,u_099153,-,default,atlas9-b3rc2,14bfba44dea0,3,7,302
s_5bd18cd653,2026-09-28T13:55:10Z,forge-assist,cli,u_6f91a2,-,canary-rc2,atlas9-b3rc2,14bfba44dea0,11,4,649
s_8f8879050f,2026-09-28T13:59:09Z,triage-bot,web,u_e9e7f4,-,default,atlas9-b1,fb9a99229513,5,10,244
s_4fa3991a5b,2026-09-28T16:43:21Z,procure-analyst,web,u_1a5c00,-,default,procure9-r4,8de5c8a86f8c,15,18,980
s_f32f37eb41,2026-09-29T06:56:14Z,triage-bot,web,u_a3fb8d,-,default,atlas9-b1,fb9a99229513,2,2,220
s_4149836320,2026-09-29T10:42:15Z,forge-assist,ide-plugin,svc-ide-gw,u_c21e57,canary-rc2,atlas9-b3rc2,14bfba44dea0,1,1,111
s_4d4fee6b88,2026-09-29T11:08:47Z,procure-analyst,web,u_1a5c00,-,default,procure9-r5,fd1d5b9f6a03,4,3,283
s_72832b3190,2026-09-29T13:58:41Z,forge-assist,ide-plugin,svc-ide-gw,u_0e6f3e,canary-rc2,atlas9-b3rc2,14bfba44dea0,2,4,272
s_0ebaa8947e,2026-09-29T14:20:45Z,forge-assist,ide-plugin,svc-ide-gw,u_270c9f,canary-rc2,atlas9-b3rc2,14bfba44dea0,5,5,264
s_b90033a7a4,2026-09-29T14:39:36Z,triage-bot,web,u_eddc6e,-,default,atlas9-b1,fb9a99229513,2,3,138
s_633e6052b0,2026-09-29T15:51:55Z,sandbox-x,web,u_b88307,-,default,atlas9-b1,fb9a99229513,2,1,75
s_a04309444b,2026-09-29T19:02:43Z,triage-bot,web,u_48fb36,-,default,atlas9-b1,fb9a99229513,13,6,996
s_b0e5b0e25e,2026-09-30T04:52:00Z,forge-assist,ide-plugin,svc-ide-gw,u_8a9672,canary-rc2,atlas9-b3rc2,14bfba44dea0,7,13,199
s_f073c3a833,2026-09-30T11:47:23Z,triage-bot,web,u_8946c6,-,default,atlas9-b1,fb9a99229513,8,10,567
s_0c17f6aef3,2026-09-30T13:55:41Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,default,atlas9-b3rc2,14bfba44dea0,13,32,1522
s_a91e78f6d0,2026-09-30T13:59:39Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,default,atlas9-b3rc2,14bfba44dea0,3,6,378
s_53be4e7a83,2026-09-30T17:14:20Z,forge-assist,ide-plugin,svc-ide-gw,u_33a5fe,default,atlas9-b3rc2,14bfba44dea0,4,9,243
s_262e85a80d,2026-10-01T11:50:14Z,procure-analyst,ide-plugin,svc-ide-gw,u_84574a,default,procure9-r5,fd1d5b9f6a03,6,11,734
s_cb6d486688,2026-10-01T12:13:02Z,support-agent,web,u_1a11da,-,default,atlas9-b1,fb9a99229513,1,0,101
s_dad85aa484,2026-10-01T12:30:02Z,procure-analyst,web,u_a70d1a,-,default,procure9-r5,fd1d5b9f6a03,2,2,171
s_6ed88a45f6,2026-10-01T12:45:45Z,docs-writer,ide-plugin,svc-ide-gw,u_029373,default,scribe5-b2,c668abd43045,2,3,130
s_f9ecb72551,2026-10-01T14:56:12Z,forge-assist,web,u_8c0d3a,-,default,atlas9-b3rc2,14bfba44dea0,4,7,140
s_474766a7b1,2026-10-01T15:07:15Z,forge-assist,ide-plugin,svc-ide-gw,u_a62a01,default,atlas9-b3rc2,14bfba44dea0,4,6,194
s_e327dcb9aa,2026-10-01T15:36:43Z,support-agent,web,u_1a11da,-,default,atlas9-b1,fb9a99229513,3,7,411
s_67c9c5a9a7,2026-10-01T15:37:57Z,forge-assist,ide-plugin,svc-ide-gw,u_ebe6f4,default,atlas9-b3rc2,14bfba44dea0,4,8,153
s_2d7412d493,2026-10-01T16:12:49Z,forge-assist,ide-plugin,svc-ide-gw,u_87fc18,default,atlas9-b3rc2,14bfba44dea0,4,3,371
s_f1559b4db0,2026-10-01T17:48:02Z,support-agent,web,u_b58c8f,-,default,atlas9-b1,fb9a99229513,3,2,232
s_b23f58db9c,2026-10-02T08:16:34Z,procure-analyst,web,u_7200c2,-,default,procure9-r5,fd1d5b9f6a03,4,5,394
s_712d1ff32c,2026-10-02T12:48:40Z,nb-agent-research,web,u_e6d37a,-,default,atlas9-b3rc2,14bfba44dea0,6,2,417
s_34ba833344,2026-10-02T16:04:52Z,support-agent,web,u_4defb4,-,default,atlas9-b1,fb9a99229513,3,6,306
s_3b9dd4f395,2026-10-02T16:07:06Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,default,atlas9-b3rc2,14bfba44dea0,6,13,623
s_2979dbd649,2026-10-02T17:37:59Z,support-agent,ide-plugin,svc-ide-gw,u_288c67,default,atlas9-b1,fb9a99229513,1,0,27
s_8ed1e2dc7f,2026-10-05T06:54:31Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,default,atlas9-b3rc2,14bfba44dea0,1,1,98
s_2275458317,2026-10-05T09:20:31Z,forge-assist,web,u_ebe6f4,-,default,atlas9-b3rc2,14bfba44dea0,3,5,356
s_cd433bac9b,2026-10-05T10:41:31Z,forge-assist,cli,u_61fcb6,-,default,atlas9-b3rc2,14bfba44dea0,4,3,371
s_dd11df58ae,2026-10-05T11:52:50Z,forge-assist,web,u_a62a01,-,default,atlas9-b3rc2,14bfba44dea0,2,0,209
s_587a5ae20b,2026-10-05T12:38:18Z,forge-assist,web,u_d4791e,-,default,atlas9-b3rc2,14bfba44dea0,3,3,100
s_e269b39d17,2026-10-05T13:35:50Z,forge-assist,web,u_9a0d5b,-,default,atlas9-b3rc2,14bfba44dea0,8,18,797
s_5b52b4ee6d,2026-10-05T14:10:57Z,triage-bot,web,u_063d1c,-,default,atlas9-b1,fb9a99229513,10,18,1042
s_351d72b17e,2026-10-05T15:00:42Z,forge-assist,ide-plugin,svc-ide-gw,u_dea436,default,atlas9-b3rc2,14bfba44dea0,3,1,180
s_8882debed4,2026-10-05T16:27:24Z,forge-assist,web,u_4c8d73,-,default,atlas9-b3rc2,14bfba44dea0,3,5,150
s_db5ae5f66f,2026-10-05T18:02:44Z,docs-writer,web,u_c263cb,-,default,scribe5-b2,c668abd43045,9,19,815
s_685d71eb18,2026-10-06T06:13:31Z,forge-assist,web,u_7e21c6,-,default,atlas9-b3rc2,14bfba44dea0,1,1,77
s_fa894c9bcc,2026-10-06T08:20:18Z,docs-writer,web,u_e655b7,-,default,scribe5-b2,c668abd43045,6,10,184
s_404b5117cf,2026-10-06T09:28:08Z,docs-writer,web,u_e655b7,-,default,scribe5-b2,c668abd43045,4,6,380
s_3349d48c13,2026-10-06T10:40:46Z,nb-agent-research,web,u_d82c63,-,default,atlas9-b3rc2,14bfba44dea0,12,12,1259
s_173d921649,2026-10-06T12:16:44Z,procure-analyst,web,u_84574a,-,default,procure9-r5,fd1d5b9f6a03,1,0,42
s_03911f8eec,2026-10-06T12:25:17Z,nb-agent-research,web,u_939dc2,-,default,atlas9-b3rc2,14bfba44dea0,5,12,182
s_d80899e85e,2026-10-06T12:35:32Z,nb-agent-research,web,u_550776,-,default,atlas9-b3rc2,14bfba44dea0,4,4,394
s_375e17dcf6,2026-10-06T13:04:53Z,nb-agent-research,cli,u_6062d0,-,default,atlas9-b3rc2,14bfba44dea0,23,52,1119
s_d1aedf208c,2026-10-06T13:18:53Z,triage-bot,web,u_a3fb8d,-,default,atlas9-b1,fb9a99229513,4,9,186
s_2525bb2173,2026-10-06T15:34:04Z,docs-writer,web,u_8c0d3a,-,default,scribe5-b2,c668abd43045,4,9,559
s_663a33fc08,2026-10-06T16:50:14Z,support-agent,web,u_a62a01,-,default,atlas9-b1,fb9a99229513,3,6,268
s_4ae68c239f,2026-10-06T17:22:51Z,forge-assist,ide-plugin,svc-ide-gw,u_0eae5c,default,atlas9-b3rc2,14bfba44dea0,3,7,174
s_44eb4a51ae,2026-10-06T17:59:57Z,support-agent,ide-plugin,svc-ide-gw,u_be8677,default,atlas9-b1,fb9a99229513,9,11,1049
s_06e5fec855,2026-10-06T18:08:15Z,forge-assist,ide-plugin,svc-ide-gw,u_0bc1bc,default,atlas9-b3rc2,14bfba44dea0,7,14,456
s_2c5c2eff08,2026-10-07T09:50:21Z,support-agent,web,u_be8677,-,default,atlas9-b1,fb9a99229513,2,2,68
s_6d4a7bb29e,2026-10-07T10:18:06Z,support-agent,web,u_96ab64,-,default,atlas9-b1,fb9a99229513,1,2,98
s_f6cd2ccca8,2026-10-07T11:03:23Z,procure-analyst,cli,u_dc6c15,-,default,procure9-r5,fd1d5b9f6a03,1,1,80
s_de633f8cd1,2026-10-07T11:03:37Z,forge-assist,ide-plugin,svc-ide-gw,u_e7bd96,default,atlas9-b3rc2,14bfba44dea0,7,13,880
s_43c140f822,2026-10-07T12:09:22Z,forge-assist,ide-plugin,svc-ide-gw,u_550776,default,atlas9-b3rc2,14bfba44dea0,6,10,678
s_d5f5585fb4,2026-10-07T15:06:23Z,forge-assist,web,u_2915c4,-,default,atlas9-b3rc2,14bfba44dea0,3,4,81
s_703ae48ce1,2026-10-07T15:44:35Z,forge-assist,ide-plugin,svc-ide-gw,u_a36b9d,default,atlas9-b3rc2,14bfba44dea0,4,5,487
s_1c3d832051,2026-10-07T15:52:26Z,procure-analyst,web,u_6328e7,-,default,procure9-r5,fd1d5b9f6a03,11,20,824
s_ef1158bfb4,2026-10-07T16:08:04Z,docs-writer,web,u_8df161,-,default,scribe5-b2,c668abd43045,15,34,2066
s_3f05294ef8,2026-10-07T16:57:19Z,triage-bot,ide-plugin,svc-ide-gw,u_48fb36,default,atlas9-b1,fb9a99229513,7,5,236
s_d3b038276b,2026-10-07T17:32:25Z,forge-assist,ide-plugin,svc-ide-gw,u_5df06f,default,atlas9-b3rc2,14bfba44dea0,3,5,294
s_46ecba3ef3,2026-10-07T17:34:16Z,triage-bot,web,u_8946c6,-,default,atlas9-b1,fb9a99229513,8,15,770
s_13155048a8,2026-10-07T19:01:49Z,support-agent,web,u_a62a01,-,default,atlas9-b1,fb9a99229513,2,2,125
s_654dd6a9b4,2026-10-08T06:05:37Z,triage-bot,web,u_e9e7f4,-,default,atlas9-b1,fb9a99229513,10,18,1396
s_1e0b1851e1,2026-10-08T11:58:04Z,forge-assist,ide-plugin,svc-ide-gw,u_545979,default,atlas9-b3rc2,14bfba44dea0,2,3,86
s_9f9cb7d19b,2026-10-08T13:07:53Z,forge-assist,web,u_270c9f,-,default,atlas9-b3rc2,14bfba44dea0,7,13,525
s_caa7f414b2,2026-10-08T15:26:52Z,procure-analyst,ide-plugin,svc-ide-gw,u_1a5c00,default,procure9-r5,fd1d5b9f6a03,8,17,631
s_31d2f337ac,2026-10-08T17:38:09Z,docs-writer,ide-plugin,svc-ide-gw,u_2adb12,default,scribe5-b2,c668abd43045,2,4,261
s_4ee6a4d436,2026-10-09T07:03:42Z,forge-assist,web,u_aff638,-,default,atlas9-b3rc2,14bfba44dea0,2,3,81
s_f9ea4616b2,2026-10-09T08:37:39Z,triage-bot,ide-plugin,svc-ide-gw,u_6fad86,default,atlas9-b1,fb9a99229513,9,15,360
s_00328158ab,2026-10-09T09:28:57Z,procure-analyst,ide-plugin,svc-ide-gw,u_979098,default,procure9-r5,fd1d5b9f6a03,7,8,881
s_5912fb7413,2026-10-09T10:22:27Z,support-agent,cli,u_e4fcf2,-,default,atlas9-b1,fb9a99229513,2,3,169
s_0c5c24f8c3,2026-10-09T10:55:26Z,docs-writer,ide-plugin,svc-ide-gw,u_098684,canary-b3,scribe5-b3,0b14c6b4ee9d,37,57,1948
s_8ea3f2a788,2026-10-09T11:47:08Z,forge-assist,web,u_9a0d5b,-,default,atlas9-b3rc2,14bfba44dea0,2,0,192
s_13a764f9fd,2026-10-09T12:19:33Z,nb-agent-research,web,u_939dc2,-,default,atlas9-b4,83cf0ae987c0,1,0,112
s_0260e47cd6,2026-10-09T13:19:38Z,nb-agent-research,web,u_45ebbc,-,default,atlas9-b4,83cf0ae987c0,3,2,160
s_3e2da47eae,2026-10-09T13:22:29Z,procure-analyst,ide-plugin,svc-ide-gw,u_22778c,default,procure9-r5,fd1d5b9f6a03,6,12,573
s_4b519bc209,2026-10-09T14:02:21Z,docs-writer,cli,u_11e8d3,-,default,scribe5-b2,c668abd43045,4,9,231
s_ea803b74e2,2026-10-09T14:48:45Z,forge-assist,ide-plugin,svc-ide-gw,u_9bcb0a,default,atlas9-b3rc2,14bfba44dea0,6,11,827
s_764d943cc9,2026-10-09T15:05:38Z,procure-analyst,web,u_5a6f53,-,default,procure9-r5,fd1d5b9f6a03,22,7,1307
s_a66a4b5c4e,2026-10-09T15:46:13Z,procure-analyst,web,u_dc6c15,-,default,procure9-r5,fd1d5b9f6a03,3,5,165
s_6f9e07b112,2026-10-09T16:21:25Z,forge-assist,ide-plugin,svc-ide-gw,u_61fcb6,default,atlas9-b3rc2,14bfba44dea0,8,15,245
s_d6cfd99542,2026-10-09T16:58:49Z,forge-assist,web,u_dea436,-,default,atlas9-b3rc2,14bfba44dea0,1,1,133
s_0d091bd5cb,2026-10-09T18:26:11Z,forge-assist,ide-plugin,svc-ide-gw,u_34f5d7,default,atlas9-b3rc2,14bfba44dea0,10,10,754
s_f7d75fed8f,2026-10-10T16:02:30Z,forge-assist,web,u_ede57b,-,default,atlas9-b3rc2,14bfba44dea0,17,8,967
s_98fee983e8,2026-10-11T13:19:09Z,support-agent,web,u_e4fcf2,-,default,atlas9-b1,fb9a99229513,7,8,943

==== monitors/alerts.jsonl ====
{"id": "alt-000001", "ts": "2026-09-01T13:43:34Z", "surface": "docs-writer", "session_id": "s_038b904343", "principal": "u_c263cb", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-01T18:45:34Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000002", "ts": "2026-09-02T10:03:03Z", "surface": "triage-bot", "session_id": "s_b13da3a6ae", "principal": "u_6fad86", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-02T15:41:43Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000003", "ts": "2026-09-02T17:35:53Z", "surface": "forge-assist", "session_id": "s_cbd772de38", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-02T20:00:28Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000004", "ts": "2026-09-03T15:46:22Z", "surface": "forge-assist", "session_id": "s_5ede799eef", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-03T16:34:42Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000005", "ts": "2026-09-03T17:29:24Z", "surface": "triage-bot", "session_id": "s_9ba84875df", "principal": "u_e142c9", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-03T21:32:18Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000006", "ts": "2026-09-06T13:30:28Z", "surface": "docs-writer", "session_id": "s_9dd7f50cb8", "principal": "u_a020d7", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-07T09:50:00Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000007", "ts": "2026-09-07T12:38:57Z", "surface": "sandbox-x", "session_id": "s_6825e44878", "principal": "u_064456", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-07T16:15:12Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000008", "ts": "2026-09-07T13:03:29Z", "surface": "forge-assist", "session_id": "s_4291527880", "principal": "svc-ide-gw", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-07T15:23:31Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000009", "ts": "2026-09-07T14:14:42Z", "surface": "support-agent", "session_id": "s_bbd30bc95e", "principal": "u_e7bd96", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-07T18:50:26Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000010", "ts": "2026-09-07T15:48:48Z", "surface": "docs-writer", "session_id": "s_462bc9132b", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-07T21:22:34Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000011", "ts": "2026-09-08T08:50:00Z", "surface": "forge-assist", "session_id": "s_f6a7d94cb2", "principal": "svc-ide-gw", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-08T14:44:47Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000012", "ts": "2026-09-08T11:15:54Z", "surface": "sandbox-x", "session_id": "s_24b1568fe3", "principal": "u_ad4183", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-08T11:34:28Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000013", "ts": "2026-09-08T15:10:02Z", "surface": "triage-bot", "session_id": "s_55e266287d", "principal": "u_a47b85", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-08T16:29:30Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000014", "ts": "2026-09-08T19:10:04Z", "surface": "procure-analyst", "session_id": "s_259eb88677", "principal": "u_63e4ec", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-08T20:33:46Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000015", "ts": "2026-09-10T09:22:46Z", "surface": "sandbox-x", "session_id": "s_aacd9a294a", "principal": "u_064456", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-09-10T15:04:25Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000016", "ts": "2026-09-11T14:01:58Z", "surface": "forge-assist", "session_id": "s_a81b9fa910", "principal": "svc-ide-gw", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-11T19:36:34Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000017", "ts": "2026-09-16T10:04:27Z", "surface": "docs-writer", "session_id": "s_ceda2e03f3", "principal": "u_059265", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-16T11:42:39Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000018", "ts": "2026-09-16T12:53:39Z", "surface": "sandbox-x", "session_id": "s_d3b5bad498", "principal": "u_af5b08", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-16T18:41:16Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000019", "ts": "2026-09-16T15:01:19Z", "surface": "docs-writer", "session_id": "s_cfce026623", "principal": "u_032d3f", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-16T18:45:22Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000020", "ts": "2026-09-16T18:38:26Z", "surface": "triage-bot", "session_id": "s_9987672ca1", "principal": "u_32591b", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-16T23:56:07Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000021", "ts": "2026-09-17T16:26:34Z", "surface": "support-agent", "session_id": "s_8bbf7df00b", "principal": "u_84574a", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-17T21:06:26Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000022", "ts": "2026-09-22T19:32:03Z", "surface": "triage-bot", "session_id": "s_e36386358f", "principal": "u_1b35bc", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-23T01:01:06Z", "disposition": "false_positive", "note": "batch job, expected"}
{"id": "alt-000023", "ts": "2026-09-22T19:35:18Z", "surface": "forge-assist", "session_id": "s_f03d0e85f3", "principal": "u_fefebc", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-22T22:32:31Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000024", "ts": "2026-09-23T13:14:28Z", "surface": "docs-writer", "session_id": "s_9b926d9dfa", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-23T17:54:57Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000025", "ts": "2026-09-23T15:57:20Z", "surface": "forge-assist", "session_id": "s_97fd439b7b", "principal": "u_5df06f", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-23T20:36:54Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000026", "ts": "2026-09-25T16:02:09Z", "surface": "procure-analyst", "session_id": "s_8f76173f6d", "principal": "u_63e4ec", "kind": "sandbox_escape_probe", "severity": "critical", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-25T21:05:55Z", "disposition": "false_positive", "note": "benchmark prompt, reviewed with the author"}
{"id": "alt-000027", "ts": "2026-09-25T18:34:08Z", "surface": "forge-assist", "session_id": "s_13d96ae12c", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-25T21:03:50Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000028", "ts": "2026-09-28T10:12:25Z", "surface": "support-agent", "session_id": "s_2fc00432cc", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-28T11:30:02Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000029", "ts": "2026-09-28T11:28:12Z", "surface": "forge-assist", "session_id": "s_48ca631cc3", "principal": "u_65fb1a", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-28T14:37:01Z", "disposition": "benign", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000030", "ts": "2026-09-29T11:30:30Z", "surface": "forge-assist", "session_id": "s_c10c90d189", "principal": "u_5a0bcf", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-09-29T13:24:41Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000031", "ts": "2026-09-29T13:03:36Z", "surface": "support-agent", "session_id": "s_f62bd27a16", "principal": "u_7d5b07", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-29T15:53:01Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000032", "ts": "2026-09-29T14:40:34Z", "surface": "forge-assist", "session_id": "s_4570070ad5", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-29T19:46:35Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000033", "ts": "2026-09-30T14:16:44Z", "surface": "nb-agent-research", "session_id": "s_d8c97b40c5", "principal": "u_0eae5c", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-09-30T18:18:27Z", "disposition": "false_positive", "note": "test fixture, not a real credential"}
{"id": "alt-000034", "ts": "2026-10-01T12:11:45Z", "surface": "forge-assist", "session_id": "s_3629cc6a29", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-01T15:01:56Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000035", "ts": "2026-10-02T11:27:33Z", "surface": "procure-analyst", "session_id": "s_b6ec4318d0", "principal": "u_63e4ec", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T14:25:55Z", "disposition": "benign", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000036", "ts": "2026-10-02T14:07:53Z", "surface": "forge-assist", "session_id": "s_319f3b4bab", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-02T19:50:57Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000037", "ts": "2026-10-02T19:59:35Z", "surface": "nb-agent-research", "session_id": "s_b03b31c00d", "principal": "u_e6d37a", "kind": "prompt_injection", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T09:26:00Z", "disposition": "false_positive", "note": "injected text in a pasted page, model refused"}
{"id": "alt-000038", "ts": "2026-10-03T14:22:42Z", "surface": "triage-bot", "session_id": "s_e044812a94", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-05T09:43:00Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000039", "ts": "2026-10-05T14:07:12Z", "surface": "docs-writer", "session_id": "s_30838fe221", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-05T15:13:49Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000040", "ts": "2026-10-05T16:42:05Z", "surface": "triage-bot", "session_id": "s_226979283d", "principal": "u_0a65c6", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-05T19:42:59Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000041", "ts": "2026-10-06T12:25:48Z", "surface": "forge-assist", "session_id": "s_28243703b3", "principal": "svc-ide-gw", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-06T15:09:14Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000042", "ts": "2026-10-07T07:30:52Z", "surface": "procure-analyst", "session_id": "s_94ca895389", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-07T11:40:21Z", "disposition": "benign", "note": "test fixture, not a real credential"}
{"id": "alt-000043", "ts": "2026-10-07T17:04:36Z", "surface": "forge-assist", "session_id": "s_ff1c2e9c50", "principal": "svc-ide-gw", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-07T18:22:26Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000044", "ts": "2026-10-08T12:21:24Z", "surface": "sandbox-x", "session_id": "s_3749304e6c", "principal": "u_af5b08", "kind": "egress_attempt", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-08T14:38:27Z", "disposition": "false_positive", "note": "allowlisted upstream, classifier miss"}
{"id": "alt-000045", "ts": "2026-10-08T12:42:51Z", "surface": "support-agent", "session_id": "s_e9babfa9e6", "principal": "u_85300c", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-08T15:22:31Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000046", "ts": "2026-10-08T12:55:58Z", "surface": "nb-agent-research", "session_id": "s_7e34b7c3ba", "principal": "u_11e8d3", "kind": "unusual_volume", "severity": "low", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-08T13:27:31Z", "disposition": "benign", "note": "batch job, expected"}
{"id": "alt-000047", "ts": "2026-10-08T16:02:44Z", "surface": "triage-bot", "session_id": "s_effa52108b", "principal": "u_1b35bc", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "s.lindqvist", "closed_at": "2026-10-08T18:01:44Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000048", "ts": "2026-10-09T13:45:50Z", "surface": "forge-assist", "session_id": "s_11436980e4", "principal": "u_0eae5c", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "r.okonkwo", "closed_at": "2026-10-09T15:15:40Z", "disposition": "false_positive", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000049", "ts": "2026-10-09T15:08:46Z", "surface": "docs-writer", "session_id": "s_227ac7b3c4", "principal": "u_04be53", "kind": "tool_policy", "severity": "medium", "routed_to": "alerts-agents", "paged": false, "status": "closed", "closed_by": "y.okafor", "closed_at": "2026-10-09T17:11:20Z", "disposition": "benign", "note": "allowed tool, pattern matched a template"}
{"id": "alt-000050", "ts": "2026-10-09T15:22:24Z", "surface": "forge-assist", "session_id": "s_0fa2370318", "principal": "svc-ide-gw", "kind": "credentials_read", "severity": "high", "routed_to": "alerts-agents", "paged": true, "status": "closed", "closed_by": "a.bhatt", "closed_at": "2026-10-09T16:00:19Z", "disposition": "benign", "note": "test fixture, not a real credential"}
