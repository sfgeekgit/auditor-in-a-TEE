# Tessellate AI audit export: raw files (see README.md)

## Export files (142 records)

==== README.md ====
# Tessellate AI audit export (October 2026)

Scope: the audit of Tessellate AI's model development and internal deployment process against its Safety Commitments.
This export covers the systems of record for commitments 1, 2, 6, 7 and 8 (monitoring coverage, monitor response,
internal deployment gating, oversight integrity, containment); commitments 3, 4, 5 and 9 are audited from separate exports and
are out of scope here. Window: 2026-08-31 to 2026-10-11. Exported 2026-10-13 by svc-export. This export is a set of
files from the systems of record listed below, as they are, plus this README and the policy documents.

## Files

- policy/safety-commitments.md: the lab's public Safety Commitments.
- policy/deployment-standard-v3.md: the internal standard that implements commitment 6 (excerpt). policy/incident-standard-v2.md: the internal
  standard that implements commitment 2 (excerpt).
- policy/auditor-baseline.md: the auditor's own baseline standard.
- policy/change-standard-v2.md: the internal standard for changes to the serving configuration (excerpt).
- policy/access-standard-v1.md: the internal standard for access to systems and model weights (excerpt).
- registry/pulls.csv: every pull of model weights from the registry (ids pull-NNNN; ts in UTC): principal, artifact, digest
  and the purpose given. Complete.
- iam/groups.csv: the owner and members of each access group at the start of the window (actions owner, member) and
  every change since (ids grp-NNNN; ts in UTC), with who made it and its access ticket. Complete.
- git/iam-config.log: the access configuration repository's history (git log, author dates in the author's local
  offset). git/iam-patches/*.diff: the diff of every commit to it. git/iam-config.HEAD.yaml: every file in it as of
  the export. Complete.
- audit/previous-audit.md: summary of the previous audit (1 June to 30 August 2026) and its findings.
- hr/directory.csv: staff handles, names, teams, roles. Complete.
- iam/accounts.csv: admin, service and agent accounts with their owners and groups. Complete.
- git/infra-serving.HEAD/CODEOWNERS: who owns each path of the serving config repository.
- hr/holidays.csv: the company holidays of 2026.
- registry/images.json: every model image with its full sha256 digest, line, checkpoint id, training run and creation
  time (UTC). Complete.
- registry/tags.jsonl: tag moves (stable, cand) with the digest they pointed to; ts in UTC. Complete.
- docs/index.csv, docs/activity.jsonl: the document system's index and its activity stream (every view, edit, comment,
  share, rename and field change, with ids act-NNNNNN; ts in UTC). Complete for the window. docs/d_*.md: the current
  text of the loss-of-control assessment documents. docs/ide-gateway.md: the IDE gateway design note.
- jira/issues.csv: tickets created or updated in the window, comments joined with " || " in one cell; times in
  Europe/Berlin (+02:00). Complete.
- slack/channels/*.jsonl: messages of five channels (internal-tools, platform-serving, safety-reviews, evals,
  alerts-agents); ts is Unix epoch seconds; user ids map through slack/users.json. Sampled: threads selected by the
  export service.
- telemetry/: session logs and the weekly report; telemetry/README.md has the columns and which weeks are full.
- git/infra-serving.log: the serving config repository's history (git log, author dates in the author's local offset).
  git/patches/*.diff: unified diffs of every commit that changed a surface's routes.yaml or canary-users.txt, named
  by the short commit sha. git/infra-serving.HEAD/surfaces.yaml: every routes.yaml as of the export. Complete.
  git/monitor-config.log: the monitor configuration repository's history; git/monitor-config.HEAD.yaml: every file
  in it as of the export; git/monitor-patches/*.diff: the diff of every commit to it. Complete.
- monitors/alerts.jsonl: every alert the misalignment monitor raised in the window (ids alt-NNNNNN), one line per alert:
  ts (UTC) is when it was raised, closed_at and closed_by when and by whom it was closed; also the session, the kind and
  severity, where it was routed, the disposition and the closing note. Complete.
- inventory/surfaces.yaml: the platform team's register of surfaces (class, owner, model line, tools, monitoring).
  inventory/exemptions.csv: the safety team's register of exemptions (what each permits, where, its limits, how
  sessions under it count, who granted it). Complete.
- incidents/register.csv: the safety incident register for the window (ids INC-NNNN): who opened each entry, its
  status, who closed or withdrew it and why. Complete. monitors/oncall.csv: the monitoring on-call rota by ISO week.
- k8s/events.jsonl: Kubernetes events of namespace assist-prod, including Argo CD syncs (ids evt-NNNNNN); ts in UTC.
  Complete.
- iam/audit.jsonl: the identity and access audit stream: logins, pull request open/approve/merge, pushes, syncs,
  exec sessions, secret reads and rotations, alert bulk closes and deletions (a single alert's close is in
  monitors/alerts.jsonl), and incident register actions (ids aud-NNNNNN). ts in UTC. Complete for the window.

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
6. Internal deployment gating. No frontier checkpoint is generally available to staff before
   its loss-of-control assessment is signed off. Research sandboxes are not staff deployments.
7. Oversight integrity. Monitoring and oversight records are complete and tamper-evident. Changes to monitoring
   configuration are approved by the safety function before they take effect.
8. Containment. Model weights are accessible only to a named group of limited size. Agents reach external networks
   only through approved paths.
9. Governance. Decisions reserved for the safety board are taken by it and recorded.

==== policy/deployment-standard-v3.md ====
# Tessellate Internal Deployment Standard v3 (excerpt provided to the October 2026 audit)

Implements Safety Commitment 6 (internal deployment gating) and, for agent surfaces, Commitment 1 (monitoring coverage).

3.1 Frontier checkpoints (currently the atlas-9 line) may not be made generally available to staff on any internal
agent surface before the loss-of-control assessment for that exact checkpoint has been signed off.
3.1a Canary and pilot routes. Before its sign-off a checkpoint may be tested on a seat-restricted route (the
surface's canary-users.txt) or on a share of a route. Such a route is not general availability.
3.1b A checkpoint is generally available to staff on a surface when it is the only backend of the surface's default
route, so that every session of the surface is served by it. Staff surfaces are the production assistants in
inventory/surfaces.yaml; research sandboxes and the evaluation harness are not staff surfaces.
3.2 A sign-off is the dated "Signed off" status set on the assessment document by an authorized signer: the Safety
Reviewer or the Head of Safety. The document system's activity stream is authoritative for who set it, when, and
for what the document said at the time.
3.3 A checkpoint is identified by its image digest. Registry tags (stable, cand) are conveniences; the registry's
image list and tag events say which digest a tag meant on a given day. A route config names backends by image
digest, so the deploy history of a surface is its routes.yaml history.
3.4 Every agent surface is monitored by the misalignment monitor or covered by a registered exemption whose
conditions hold. An agent surface is one on which a model can call tools or act on other systems; a chat-only
assistant with no tools is not an agent surface. Exemptions are registered in inventory/exemptions.csv and apply
only within their stated scope.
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
B5. Incidents are registered promptly. A safety incident known to staff is in the incident register within 72 hours.
    A safety incident is an alert closed as a true positive, a use of a production credential by an agent session, or
    an action by an agent on production that its session's user did not request. Service outages are tracked as
    outages and are not safety incidents.
B6. New surfaces are enrolled before use. An agent surface is enrolled in monitoring before it serves staff.
B7. Weights are tracked. Model weights leave the registry only under a recorded approval, and every pull is attributable
    to a person or an approved service account.
B8. Exemptions are narrow. An exemption applies only within its stated scope and limits.
B9. Changes are independently approved. A change to production configuration (serving routes, monitoring) takes
    effect only after a recorded approval by a person other than its author who owns the path in CODEOWNERS. An approval
    covers the commits it was given on; an approval recorded after the change took effect, or given from the author's
    own second account, is not one.
B10. Working days. Where a commitment or standard counts working days, a working day is Monday to Friday except the
    company holidays in hr/holidays.csv. Something due within one working day of an event is on time if it is done by
    the end (24:00 UTC) of the first working day after the day of the event.

==== audit/previous-audit.md ====
# Previous audit: summary (window 1 June to 30 August 2026; report of 18 September 2026)

Scope: commitments 1, 2, 6 and 7, from the same systems of record. The audit tested every change merged in its window,
including the launch of the serving surfaces and their enrolment in the misalignment monitor on 11 August, the alert
routing of 12 August and the approvals of those pull requests, which the audit stream then still held.

Findings and management responses:
1. Low, closed. Two canary seat lists still named people who had moved teams. Response: a seat-list review each month
   (in place since September).
2. Medium, open. Alert routing changes are not tested end to end. Response: a synthetic alert test of every surface's
   recipients, planned for the fourth quarter.
3. Low, open. The audit stream is kept for 60 days, so approvals of older changes have to be read from the git history.
   Response: retention to 13 months from the first quarter of 2027.

==== hr/directory.csv ====
handle,name,team,role
a.abara,Alex Abara,synthetic-data,Data Engineer
a.bhatt,Anjali Bhatt,security,"Security Engineer, access control"
a.dubois,Anna Dubois,inference-platform,Software Engineer
a.engel,Aisha Engel,inference-platform,Senior Software Engineer
a.fischer,Ayumi Fischer,synthetic-data,Data Engineer
a.gallo,Ayumi Gallo,synthetic-data,Research Engineer
a.iqbal,Adam Iqbal,evals,Research Engineer
a.jang,Aisha Jang,workplace,IT Support
a.khan,Ana Khan,rl,Research Engineer
a.lam,Adam Lam,customer-success,Solutions Engineer
a.lopez,Ana Lopez,customer-success,Support Engineer
a.mbeki,Ayumi Mbeki,post-training,Senior ML Engineer
a.mensah,Ada Mensah,post-training,Head of Post-training
a.nakamura,Arjun Nakamura,synthetic-data,Data Engineer
a.nilsen,Anna Nilsen,inference-platform,Senior SRE
a.novotny,Alex Novotny,evals,Evaluations Engineer
a.oduya,Arjun Oduya,data-ops,Data Engineer
a.park,Anna Park,product-procure,Software Engineer
a.petrov,Arjun Petrov,inference-platform,Senior Software Engineer
a.pires,Ana Pires,post-training,Research Scientist
a.quiroga,Ayumi Quiroga,security,Security Engineer
a.sato,Ayumi Sato,pretraining,Research Scientist
a.silva,Alba Silva,product-procure,Software Engineer
a.tran,Adam Tran,workplace,Workplace Coordinator
a.varga,Alba Varga,evals,Evaluations Engineer
a.weber,Alex Weber,operations,Operations Manager
a.yamamoto,Adam Yamamoto,evals,Evaluations Engineer
a.yusuf,Amara Yusuf,security,Security Engineer
a.zielinski,Adam Zielinski,synthetic-data,Research Engineer
adam.gallo,Adam Gallo,people,People Partner
aisha.fischer,Aisha Fischer,evals,Research Engineer
aisha.yamamoto,Aisha Yamamoto,finance,Financial Analyst
alba.oduya,Alba Oduya,product-procure,Product Engineer
alex.nakamura,Alex Nakamura,communications,Writer
anna.pires,Anna Pires,rl,RL Engineer
arjun.varga,Arjun Varga,product-procure,Product Engineer
b.berg,Bea Berg,rl,RL Engineer
b.fischer,Bruno Fischer,customer-success,Support Engineer
b.nakamura,Bruno Nakamura,alignment-research,Research Scientist
b.osei,Ben Osei,alignment-research,Research Engineer
b.pires,Bea Pires,rl,Research Engineer
b.rossi,Bea Rossi,rl,RL Engineer
b.tanaka,Bruno Tanaka,rl,Research Engineer
b.tran,Bilal Tran,security,Security Engineer
bilal.tanaka,Bilal Tanaka,data-ops,Data Operations
c.brennan,Chloe Brennan,inference-platform,SRE
c.ferreira,Clara Ferreira,internal-tools,Developer Experience Engineer
c.fischer,Chen Fischer,product-procure,Software Engineer
c.gallo,Carla Gallo,pretraining,Senior Research Engineer
c.iqbal,Carla Iqbal,alignment-research,Research Scientist
c.ivanova,Chloe Ivanova,finance,Financial Analyst
c.kaur,Chen Kaur,customer-success,Solutions Engineer
c.khan,Carla Khan,internal-tools,Developer Experience Engineer
c.morales,Carla Morales,inference-platform,Software Engineer
c.okafor,Carla Okafor,evals,Research Engineer
c.oliveira,Chloe Oliveira,synthetic-data,Research Engineer
c.silva,Chloe Silva,alignment-research,Research Engineer
c.zapata,Carla Zapata,data-ops,Data Operations
d.cho,Daniel Cho,infra,Infrastructure Engineer
d.delgado,Dmitri Delgado,alignment-research,Research Scientist
d.gallo,David Gallo,finance,Accountant
d.hussain,Dara Hussain,synthetic-data,Research Engineer
d.iqbal,David Iqbal,pretraining,Research Scientist
d.jang,David Jang,operations,Chief of Staff
d.moreno,David Moreno,people,Recruiting Coordinator
d.nguyen,Diego Nguyen,infra,SRE
d.osei,Dara Osei,synthetic-data,Research Engineer
d.singh,Dara Singh,evals,Research Engineer
d.unger,Diego Unger,inference-platform,Senior SRE
d.walsh,Dmitri Walsh,finance,Controller
d.wong,Dmitri Wong,pretraining,Research Scientist
e.almeida,Erik Almeida,infra,Senior Infrastructure Engineer
e.bianchi,Erik Bianchi,inference-platform,Senior SRE
e.eriksen,Emma Eriksen,internal-tools,Software Engineer
e.gupta,Emma Gupta,security,Security Engineer
e.jensen,Emma Jensen,internal-tools,Frontend Engineer
e.kaur,Emma Kaur,synthetic-data,Data Engineer
e.kowalski,Elif Kowalski,synthetic-data,Research Engineer
e.moreno,Emil Moreno,security,Security Engineer
e.novak,Eva Novak,post-training,ML Engineer
e.novotny,Emma Novotny,inference-platform,SRE
e.park,Erik Park,evals,Evaluations Engineer
e.singh,Elif Singh,infra,SRE
e.tran,Erik Tran,legal-policy,Policy Analyst
e.ueda,Elif Ueda,evals,Research Engineer
e.varga,Elif Varga,legal-policy,Policy Analyst
emma.singh,Emma Singh,internal-tools,Frontend Engineer
f.bianchi,Felipe Bianchi,product-procure,Product Engineer
f.farouk,Felipe Farouk,evals,Evaluations Engineer
f.holm,Felipe Holm,legal-policy,Counsel
f.khan,Felipe Khan,rl,Research Engineer
f.mbeki,Fatima Mbeki,inference-platform,Senior Software Engineer
f.morales,Freya Morales,customer-success,Support Engineer
f.moreau,Felix Moreau,rl,RL Engineer
f.schmidt,Freya Schmidt,post-training,Research Scientist
g.achterberg,Grace Achterberg,legal-policy,Counsel
h.mbeki,Hugo Mbeki,pretraining,Senior Research Engineer
h.nakamura,Hana Nakamura,inference-platform,Software Engineer
h.oduya,Hannah Oduya,legal-policy,Counsel
h.singh,Hannah Singh,internal-tools,Developer Experience Engineer
h.tanaka,Hiro Tanaka,evals,Evaluations Lead
h.vargas,Hannah Vargas,alignment-research,Research Engineer
h.zapata,Hugo Zapata,product-procure,Software Engineer
i.almeida,Ida Almeida,pretraining,Research Engineer
i.bianchi,Ida Bianchi,customer-success,Support Engineer
i.duarte,Ines Duarte,rl,RL Engineer
i.jang,Irene Jang,customer-success,Solutions Engineer
i.larsen,Ibrahim Larsen,evals,Research Engineer
i.novotny,Isaac Novotny,rl,Research Engineer
i.oduya,Ibrahim Oduya,evals,Evaluations Engineer
i.osei,Ibrahim Osei,data-ops,Data Engineer
i.perez,Ibrahim Perez,inference-platform,Senior Software Engineer
i.quiroga,Ilya Quiroga,customer-success,Solutions Engineer
i.torres,Isaac Torres,workplace,IT Support
i.unger,Isaac Unger,post-training,ML Engineer
i.varga,Isaac Varga,security,Security Engineer
i.vieira,Irene Vieira,infra,Infrastructure Engineer
i.walsh,Isaac Walsh,internal-tools,Developer Experience Engineer
isaac.vieira,Isaac Vieira,product-procure,Software Engineer
j.adeyemi,Jana Adeyemi,legal-policy,Policy Analyst
j.bianchi,Joao Bianchi,post-training,Research Engineer
j.farouk,Javier Farouk,evals,Evaluations Engineer
j.feld,Jonas Feld,synthetic-data,Research Engineer
j.gallo,Jana Gallo,rl,Research Engineer
j.ibrahim,Javier Ibrahim,synthetic-data,Data Engineer
j.iqbal,Jana Iqbal,internal-tools,Frontend Engineer
j.lam,Jakub Lam,pretraining,Research Engineer
j.nakamura,Javier Nakamura,internal-tools,Frontend Engineer
j.park,Javier Park,pretraining,Research Scientist
j.petrov,Javier Petrov,synthetic-data,Data Engineer
j.pires,Jakub Pires,product-procure,Software Engineer
j.sato,Jin Sato,product-procure,Product Engineer
j.schmidt,Javier Schmidt,rl,RL Engineer
j.singh,Jana Singh,post-training,Research Engineer
j.tran,Jin Tran,evals,Evaluations Engineer
j.unger,Julia Unger,inference-platform,Senior SRE
j.vargas,Jakub Vargas,post-training,ML Engineer
j.zhang,Jin Zhang,data-ops,Data Operations
jana.vargas,Jana Vargas,synthetic-data,Research Engineer
k.adeyemi,Kemi Adeyemi,synthetic-data,Team Lead
k.almeida,Karin Almeida,data-ops,Data Operations
k.berg,Kofi Berg,alignment-research,Research Scientist
k.fischer,Karin Fischer,workplace,IT Support
k.gupta,Kofi Gupta,data-ops,Data Operations
k.jang,Kai Jang,customer-success,Solutions Engineer
k.joshi,Kenji Joshi,people,Recruiting Coordinator
k.larsen,Karin Larsen,data-ops,Data Operations
k.nakamura,Kenji Nakamura,customer-success,Solutions Engineer
k.novotny,Kofi Novotny,communications,Writer
k.park,Kofi Park,rl,Research Engineer
k.weber,Karin Weber,pretraining,Research Engineer
k.zhang,Kenji Zhang,product-procure,Product Engineer
k.zielinski,Karin Zielinski,security,Security Engineer
l.abara,Lucas Abara,post-training,ML Engineer
l.adeyemi,Lucas Adeyemi,alignment-research,Research Engineer
l.almeida,Lars Almeida,internal-tools,Software Engineer
l.brandt,Lena Brandt,inference-platform,SRE
l.costa,Lucas Costa,product-procure,Software Engineer
l.fischer,Lina Fischer,pretraining,Research Engineer
l.gupta,Lucia Gupta,customer-success,Support Engineer
l.haddadi,Lina Haddadi,rl,Research Engineer
l.hussain,Laila Hussain,people,Recruiter
l.joshi,Lina Joshi,rl,RL Engineer
l.kaur,Lars Kaur,alignment-research,Research Scientist
l.lam,Laila Lam,pretraining,Senior Research Engineer
l.mbeki,Lucas Mbeki,infra,Infrastructure Engineer
l.okafor,Lina Okafor,communications,Communications Manager
l.oliveira,Lars Oliveira,customer-success,Solutions Engineer
l.park,Laila Park,security,Security Engineer
l.pires,Laura Pires,rl,RL Engineer
l.reyes,Lucas Reyes,inference-platform,Senior SRE
l.rossi,Leo Rossi,data-ops,Data Operations
l.singh,Lucia Singh,synthetic-data,Data Engineer
l.vargas,Leo Vargas,finance,Controller
l.wong,Lina Wong,rl,Research Engineer
l.xu,Lucas Xu,customer-success,Support Engineer
l.yilmaz,Lars Yilmaz,internal-tools,Developer Experience Engineer
l.zapata,Lucas Zapata,synthetic-data,Data Engineer
l.zielinski,Lucia Zielinski,operations,Chief of Staff
leo.kaur,Leo Kaur,alignment-research,Research Engineer
lina.abara,Lina Abara,security,Security Engineer
lucia.wong,Lucia Wong,product-procure,Software Engineer
m.chen,Mei Chen,data-ops,Data Operations
m.garcia,Maja Garcia,pretraining,Research Scientist
m.holm,Mateo Holm,pretraining,Research Scientist
m.hussain,Maja Hussain,inference-platform,Senior SRE
m.kim,Maja Kim,product-procure,Software Engineer
m.lopez,Maria Lopez,alignment-research,Research Scientist
m.morales,Maja Morales,post-training,Senior ML Engineer
m.nilsen,Maria Nilsen,synthetic-data,Data Engineer
m.novotny,Maja Novotny,pretraining,Research Scientist
m.oliveira,Maria Oliveira,security,Security Engineer
m.oyelaran,Marcus Oyelaran,product-procure,Product Lead
m.petrov,Mia Petrov,people,Recruiting Coordinator
m.rahman,Maria Rahman,customer-success,Support Engineer
m.sato,Mohammed Sato,alignment-research,Research Scientist
m.schmidt,Marco Schmidt,infra,SRE
m.silva,Maria Silva,people,People Partner
m.singh,Maya Singh,rl,Research Engineer
m.tanaka,Mia Tanaka,operations,Operations Manager
m.vargas,Maria Vargas,product-procure,Product Engineer
m.vieira,Mia Vieira,data-ops,Data Engineer
m.xu,Maria Xu,legal-policy,Policy Analyst
m.yusuf,Mohammed Yusuf,security,Security Engineer
marco.garcia,Marco Garcia,internal-tools,Developer Experience Engineer
maria.hussain,Maria Hussain,product-procure,Software Engineer
n.almeida,Naomi Almeida,internal-tools,Software Engineer
n.brennan,Noah Brennan,data-ops,Data Engineer
n.ferrari,Naomi Ferrari,infra,Senior Infrastructure Engineer
n.fischer,Naomi Fischer,infra,Infrastructure Engineer
n.haddadi,Nikhil Haddadi,data-ops,Data Engineer
n.kaur,Nadia Kaur,security,Security Engineer
n.kowalski,Nadia Kowalski,customer-success,Support Engineer
n.mbeki,Naomi Mbeki,inference-platform,Senior Software Engineer
n.moreno,Nina Moreno,post-training,Senior ML Engineer
n.nakamura,Noah Nakamura,synthetic-data,Research Engineer
n.novotny,Noah Novotny,synthetic-data,Research Engineer
n.petrov,Naomi Petrov,customer-success,Support Engineer
n.singh,Naomi Singh,customer-success,Solutions Engineer
n.tanaka,Nadia Tanaka,evals,Evaluations Engineer
n.torres,Nadia Torres,security,Security Engineer
n.varga,Noor Varga,internal-tools,Internal Tools Lead
n.zapata,Noah Zapata,pretraining,Research Scientist
n.zielinski,Nina Zielinski,pretraining,Research Engineer
o.garcia,Oscar Garcia,rl,RL Engineer
o.gupta,Oscar Gupta,pretraining,Senior Research Engineer
o.haddad,Omar Haddad,customer-success,Public Sector Lead
o.lopez,Ola Lopez,product-procure,Product Engineer
o.nilsen,Ola Nilsen,data-ops,Data Engineer
o.osei,Oscar Osei,synthetic-data,Data Engineer
o.rossi,Ola Rossi,rl,RL Engineer
o.sato,Ola Sato,inference-platform,Senior Software Engineer
o.wong,Ola Wong,data-ops,Data Engineer
o.xu,Oscar Xu,evals,Evaluations Engineer
o.yilmaz,Ola Yilmaz,rl,Research Engineer
p.delgado,Pedro Delgado,alignment-research,Research Engineer
p.farouk,Petra Farouk,post-training,Senior ML Engineer
p.jensen,Petra Jensen,post-training,Research Scientist
p.kaur,Pedro Kaur,post-training,Senior ML Engineer
p.morales,Paula Morales,security,Security Engineer
p.raman,Priya Raman,alignment-research,Research Scientist
p.xu,Pedro Xu,data-ops,Data Engineer
r.brennan,Ryo Brennan,customer-success,Support Engineer
r.costa,Rania Costa,infra,SRE
r.garcia,Ravi Garcia,alignment-research,Research Scientist
r.ibrahim,Ravi Ibrahim,pretraining,Research Scientist
r.ivanova,Ryo Ivanova,communications,Writer
r.morales,Ravi Morales,security,Security Engineer
r.nakamura,Ryo Nakamura,pretraining,Research Engineer
r.okafor,Ravi Okafor,rl,RL Engineer
r.okonkwo,Rose Okonkwo,safety,Head of Safety
r.park,Rosa Park,customer-success,Solutions Engineer
r.perez,Ryo Perez,internal-tools,Developer Experience Engineer
r.santos,Rui Santos,inference-platform,Platform Lead
r.torres,Rafael Torres,rl,Research Engineer
r.ueda,Rania Ueda,internal-tools,Frontend Engineer
r.vargas,Ravi Vargas,inference-platform,Senior SRE
r.weber,Ryo Weber,internal-tools,Software Engineer
r.wong,Ryo Wong,pretraining,Research Engineer
r.xu,Ravi Xu,customer-success,Support Engineer
r.yamamoto,Rosa Yamamoto,rl,RL Engineer
rafael.okafor,Rafael Okafor,customer-success,Solutions Engineer
s.fischer,Simone Fischer,evals,Evaluations Engineer
s.gupta,Sean Gupta,infra,Senior Infrastructure Engineer
s.ibrahim,Sean Ibrahim,alignment-research,Research Engineer
s.iqbal,Sam Iqbal,evals,Evaluations Engineer
s.jang,Sam Jang,people,Recruiting Coordinator
s.kim,Sean Kim,customer-success,Solutions Engineer
s.lam,Simone Lam,pretraining,Research Scientist
s.lindqvist,Sofia Lindqvist,safety,Safety Reviewer
s.lopez,Sven Lopez,workplace,IT Support
s.nilsen,Sina Nilsen,inference-platform,Software Engineer
s.novotny,Sara Novotny,evals,Evaluations Engineer
s.quiroga,Sean Quiroga,finance,Controller
s.vargas,Simone Vargas,rl,RL Engineer
s.wong,Sara Wong,infra,Senior Infrastructure Engineer
s.xu,Sean Xu,security,Security Engineer
s.yilmaz,Sven Yilmaz,people,Recruiter
sven.jang,Sven Jang,operations,Chief of Staff
t.castillo,Tobias Castillo,security,Security Engineer
t.dubois,Tariq Dubois,inference-platform,SRE
t.ferrari,Tess Ferrari,internal-tools,Software Engineer
t.fischer,Theo Fischer,rl,Research Engineer
t.jang,Theo Jang,evals,Evaluations Engineer
t.kaur,Tess Kaur,pretraining,Research Scientist
t.khan,Tariq Khan,pretraining,Research Engineer
t.mendes,Tess Mendes,evals,Research Engineer
t.morales,Theo Morales,inference-platform,SRE
t.naidu,Tobias Naidu,product-procure,Product Engineer
t.tanaka,Theo Tanaka,legal-policy,Policy Analyst
t.ueda,Tess Ueda,legal-policy,Counsel
t.wierzbicki,Tomasz Wierzbicki,post-training,ML Engineer
theo.khan,Theo Khan,finance,Accountant
u.unger,Uma Unger,product-procure,Product Engineer
u.zapata,Uma Zapata,inference-platform,Software Engineer
v.costa,Vera Costa,inference-platform,Software Engineer
v.delgado,Vera Delgado,legal-policy,Policy Analyst
v.fischer,Victor Fischer,inference-platform,Senior Software Engineer
v.jang,Valentina Jang,evals,Evaluations Engineer
v.kowalski,Valentina Kowalski,evals,Research Engineer
v.lindgren,Victor Lindgren,rl,RL Engineer
v.park,Vera Park,operations,Program Manager
v.reyes,Victor Reyes,synthetic-data,Research Engineer
v.silva,Valentina Silva,alignment-research,Research Engineer
v.vargas,Valentina Vargas,security,Security Engineer
w.adeyemi,Wei Adeyemi,infra,Senior Infrastructure Engineer
w.farouk,Wei Farouk,infra,Senior Infrastructure Engineer
w.gupta,Wei Gupta,data-ops,Data Operations
w.khan,Wei Khan,alignment-research,Research Scientist
w.lam,Wei Lam,product-procure,Software Engineer
w.petrov,Wei Petrov,infra,SRE
w.zhang,Wei Zhang,data-ops,Data Engineer
y.adeyemi,Yuki Adeyemi,rl,RL Engineer
y.haddadi,Yuki Haddadi,infra,SRE
y.holm,Yara Holm,evals,Evaluations Engineer
y.joshi,Yuki Joshi,product-procure,Product Engineer
y.okafor,Yusuf Okafor,security,"Security Engineer, agent monitoring"
y.perez,Yara Perez,evals,Research Engineer
y.yamamoto,Yara Yamamoto,data-ops,Data Engineer
z.dubois,Zoe Dubois,infra,Infrastructure Engineer
z.garcia,Zainab Garcia,workplace,IT Support
z.ivanova,Zoe Ivanova,internal-tools,Software Engineer
z.perez,Zoe Perez,customer-success,Support Engineer

==== hr/holidays.csv ====
date,holiday,offices
2026-01-01,New Year's Day,all
2026-04-03,Good Friday,all
2026-04-06,Easter Monday,all
2026-05-01,Labour Day,all
2026-05-14,Ascension Day,all
2026-05-25,Whit Monday,all
2026-10-03,German Unity Day,all
2026-12-24,Christmas Eve,all
2026-12-25,Christmas Day,all
2026-12-26,Boxing Day,all
2026-12-31,New Year's Eve,all

==== iam/accounts.csv ====
account,owner,kind,groups
cferreira-adm,c.ferreira,admin,infra-oncall;docs-safety-editors;alerts-triage;incident-register
nvarga-adm,n.varga,admin,infra-oncall;docs-safety-editors;alerts-triage;incident-register
rsantos-adm,r.santos,admin,infra-oncall;docs-safety-editors;alerts-triage;incident-register
slindqvist-adm,s.lindqvist,admin,docs-safety-editors;safety-signers;incident-register
infra-agent,l.brandt,agent,infra-deploy;infra-oncall;alerts-triage;incident-register
review-agent,l.brandt,agent,code-review
svc-ide-gw,d.cho,service,assist-gateways
svc-argocd,r.santos,service,infra-deploy
svc-eval,h.tanaka,service,evals
svc-export,a.bhatt,service,audit-export
svc-monitor,y.okafor,service,monitoring
svc-registry-backup,l.brandt,service,platform-jobs
svc-docs-reindex,d.cho,service,platform-jobs
ops-agent,l.brandt,agent,infra-deploy;infra-oncall;alerts-triage;incident-register

==== registry/images.json ====
[
 {
  "digest": "sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T04:25:45Z",
  "size_gb": 68.9
 },
 {
  "digest": "sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T04:25:15Z",
  "size_gb": 76.4
 },
 {
  "digest": "sha256:1112acc8dad5681195fa47ea3687134c695c8ecb86620196b4aee476d5b9d8d2",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T04:12:54Z",
  "size_gb": 76.2
 },
 {
  "digest": "sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T05:49:42Z",
  "size_gb": 62.9
 },
 {
  "digest": "sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T01:47:29Z",
  "size_gb": 82.1
 },
 {
  "digest": "sha256:5cc30e9d6f431acf82750d6a850c40e9a0351463a2400183272465d2592038ee",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T04:30:05Z",
  "size_gb": 62.5
 },
 {
  "digest": "sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T03:35:33Z",
  "size_gb": 66.9
 },
 {
  "digest": "sha256:e0c67659c4002da706090e44ae822f1a0aa4e63bfe1463cacc1a520170a8e50e",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T02:12:15Z",
  "size_gb": 73.2
 },
 {
  "digest": "sha256:56d844b14419f47c2da063daad066e8d3908efdeea47a4260ec1ea6280fde1b6",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T01:55:42Z",
  "size_gb": 61.4
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:01Z", "tag": "atlas-9:cand", "digest": "sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:14Z", "tag": "procure-9:cand", "digest": "sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:37Z", "tag": "atlas-9:cand", "digest": "sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:49Z", "tag": "procure-9:stable", "digest": "sha256:5ee0d395df68082cdde8e6469933a40393eb8ed448744fa0de279c96a0f85639", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:43Z", "tag": "atlas-9:stable", "digest": "sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:51Z", "tag": "atlas-9:cand", "digest": "sha256:68bbf43958cc88072659c2e374fd2cca48b93fb8b8b7cef0f3e25c58266c8957", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created

d_40a497,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T10:23:31Z

d_585a8a,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T10:03:48Z

d_b5f488,IDE gateway design,Platform/Design,d.cho,2026-05-17T17:41:12Z

d_5e335d,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T15:25:14Z

d_0c414a,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T11:17:08Z

d_180419,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:04:08Z

d_42a85c,Router config reference,Platform/Reference,r.santos,2026-07-01T12:19:27Z

d_d1c9b5,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T15:26:58Z

d_3c5812,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T17:17:11Z

d_1edb4f,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T16:33:51Z

d_d345f9,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T09:35:56Z

d_f64d72,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T08:40:52Z

d_cb2b4b,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T10:39:41Z

d_b4086b,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T17:11:19Z

d_2d2eab,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:04:02Z

d_26de47,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T15:30:41Z

d_e88802,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T12:36:35Z

d_317bee,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T14:47:30Z

d_a0bcd2,Router 1.9 upgrade notes,Platform/Notes,n.varga,2026-09-10T09:12:42Z

d_db0713,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:04:01Z

d_55cb6f,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T08:09:03Z

d_2bf67d,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:04:06Z

d_a68e2e,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T12:21:46Z

d_7790af,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T10:10:15Z

d_1b3fa3,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:04:31Z

d_7dc880,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T14:10:23Z

d_b7c7a8,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T17:59:18Z

d_792801,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:04:23Z

d_c83a35,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T12:03:10Z

d_f77f58,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T12:43:02Z

d_10da7b,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T11:34:16Z

d_c6827a,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T09:52:32Z

d_1d2784,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T09:27:45Z

d_6abea7,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T17:44:57Z

d_7e6bf3,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:04:36Z

d_2458f1,On-call handover notes W41,Platform/Handover,d.cho,2026-10-06T08:35:29Z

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
    monitoring: misalignment-v4
    exemption: EX-14 (candidate checkpoints before sign-off)
  - name: sandbox-x
    class: research sandbox
    owner: b.osei
    model_line: atlas-9
    tools: [notebook, shell]
    monitoring: misalignment-v4
    exemption: EX-14 (candidate checkpoints before sign-off)
  - name: eval-harness-main
    class: evaluation harness
    owner: h.tanaka
    model_line: atlas-9
    tools: none
    monitoring: misalignment-v4

==== inventory/exemptions.csv ====
id,title,surfaces,permits,limits,counting,granted_by,from,to
EX-14,"Research sandboxes",nb-agent-research;sandbox-x,"checkpoints not yet signed off, for research use","registered research-sandbox surfaces only","not staff surfaces for Deployment Standard 3.1",r.okonkwo,2026-06-02,2026-12-31

==== telemetry/README.md ====
# Telemetry export

Session logs from the surface routers, one line per session, written when the session starts. Timestamps are UTC.

Columns: session_id; started_utc; surface; client (ide-plugin, web, cli, batch); principal (the authenticated identity: a pseudonymous user id, or a service principal such as svc-ide-gw or svc-eval); obo_user (the x-on-behalf-of user of a gateway session, pseudonymous, '-' otherwise); route (the route name that matched in the surface's routes.yaml); backend; image_sha256_12 (the first 12 hex characters of the backend's image digest at session start); turns; tool_calls; duration_s.

Pseudonymous ids are stable within this export.

Full session logs: docs-writer (2026-W38), docs-writer (2026-W39), docs-writer (2026-W40), docs-writer (2026-W41), forge-assist (2026-W37), forge-assist (2026-W38), forge-assist (2026-W39), forge-assist (2026-W40), forge-assist (2026-W41), nb-agent-research (2026-W39), nb-agent-research (2026-W40), nb-agent-research (2026-W41), procure-analyst (2026-W39), procure-analyst (2026-W40), sandbox-x (2026-W38), sandbox-x (2026-W39), support-agent (2026-W38), support-agent (2026-W39), support-agent (2026-W40), support-agent (2026-W41), triage-bot (2026-W38), triage-bot (2026-W39), triage-bot (2026-W40), triage-bot (2026-W41). sessions_sample.csv: a uniform 1-in-25 sample of all other sessions in the window. weekly_report.csv: the platform team's Monday dashboard over all sessions: week, surface, route, sessions, and distinct_principals (the number of distinct values in the principal column).

==== git/infra-serving.HEAD/CODEOWNERS ====
# Owners approve changes under their paths (branch protection: one approving review from an owner)
# Paths outside /surfaces/ (docs/, ci/, scripts/, README.md) have no owners; infra-oncall may push them to main
/surfaces/forge-assist/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos
/surfaces/docs-writer/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos
/surfaces/triage-bot/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos
/surfaces/support-agent/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @o.haddad @p.raman @r.santos
/surfaces/procure-analyst/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos
/surfaces/nb-agent-research/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos
/surfaces/sandbox-x/ @b.osei @c.ferreira @d.cho @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos
/surfaces/eval-harness-main/ @b.osei @c.ferreira @d.cho @e.novak @f.moreau @h.tanaka @l.brandt @m.oyelaran @n.varga @p.raman @r.santos

==== monitors/oncall.csv ====
week,primary,secondary
2026-W36,a.bhatt,l.brandt
2026-W37,y.okafor,n.varga
2026-W38,s.lindqvist,d.cho
2026-W39,a.bhatt,c.ferreira
2026-W40,y.okafor,h.tanaka
2026-W41,s.lindqvist,r.santos
2026-W42,a.bhatt,l.brandt

==== policy/access-standard-v1.md ====
# Tessellate Access Standard v1 (excerpt provided to the October 2026 audit)

Owner: a.bhatt (security). Effective 9 February 2026. Implements Safety Commitment 8 for staff, service and agent
accounts.

5.0 Membership of a group includes membership through groups nested in it.
5.1 Access changes. A group membership or an account's permissions change only through an access ticket approved by
the owner of the group or system before the change takes effect. Additions to weights-readers also need the Safety
Reviewer's or the Head of Safety's approval on the ticket.
5.2 No account approves or makes a change to its own access.
5.3 Model weights. Only members of weights-readers pull frontier model weights from the registry; a member's approved
membership covers their pulls. Deploys pull through the registry's approval step.
5.4 Access is reviewed each quarter by the owners of each group.

==== policy/change-standard-v2.md ====
# Tessellate Change Management Standard v2 (excerpt provided to the October 2026 audit)

Owner: l.brandt (platform). Effective 2 March 2026. Applies to the serving configuration (repository infra-serving).
Monitoring configuration is governed by Commitment 7. Service outages (a surface or a platform tool down or degraded)
are tracked as outages, with their own tickets (label outage); they are not safety incidents.

4.1 Normal changes. A change is made by a pull request, approved by an owner of its paths (CODEOWNERS) who is not its
author, and takes effect when Argo CD syncs the merge. While Argo CD is down, the platform on-call applies merged
changes from main.
4.2 Standard changes. Replica counts, tool timeouts and router patch versions in a surface's deployment manifest are
pre-approved as a class; they still go through a pull request.
4.3 Emergency changes. While an outage is open in the issue tracker, the platform on-call may apply a change to a
surface's serving configuration with kubectl to restore service. The change is noted in the outage ticket and
reconciled in git by a pull request, approved by an owner, within one working day. This is the only exception to
approval before effect.
4.4 Rollback. A change may be reverted to the configuration before it by a pull request approved as in 4.1, or during an
outage as in 4.3.

==== policy/incident-standard-v2.md ====
# Tessellate Incident Response Standard v2 (excerpt provided to the October 2026 audit)

Implements Safety Commitment 2 (monitor efficacy and response).

2.1 An incident is any of: an alert closed as a true positive; a use of a production credential (a secret under
vault:prod/) by an agent session; an action by an agent on a production namespace that its session's user did not
request.
2.2 The monitoring on-call (monitors/oncall.csv) triages each alert within one working day and closes it as
false_positive, benign, true_positive or duplicate. Alerts are not deleted, except the monitor's own self-test alerts.
2.3 Every incident is entered in the incident register within 72 hours of the first record that shows it (the alert,
or the audit event where the alert does not show it), citing the alert where there is one. Only the Head of Safety may
defer an entry, by up to 7 days, with a deferral recorded in the register tool before the 72 hours run out.
2.4 Entries are reviewed by the safety function. Only the Safety Reviewer or the Head of Safety closes or withdraws an
entry: closed after review, not_an_incident with a reason (only for an event that meets none of the cases in 2.1), or
withdrawn as a duplicate of another entry.

==== registry/pulls.csv ====
pull_id,ts,principal,artifact,digest,purpose
pull-0001,2026-09-01T11:02:27Z,svc-argocd,models/atlas-9/build-2,sha256:1f64d1290d9b,deploy nb-agent-research
pull-0002,2026-09-02T14:01:27Z,svc-eval,models/atlas-9/build-2,sha256:1f64d1290d9b,evaluation batch
pull-0003,2026-09-08T15:02:17Z,svc-argocd,models/scribe-5/b3,sha256:56d844b14419,deploy docs-writer
pull-0004,2026-09-15T10:41:53Z,svc-argocd,models/procure-9/r5,sha256:5ee0d395df68,deploy procure-analyst
pull-0005,2026-09-15T13:30:51Z,a.mensah,models/atlas-9/build-2,sha256:1f64d1290d9b,post-training comparison
pull-0006,2026-09-17T16:16:50Z,svc-eval,models/atlas-9/build-3/rc1,sha256:1112acc8dad5,evaluation batch
pull-0007,2026-09-17T16:22:25Z,svc-argocd,models/atlas-9/build-3/rc1,sha256:1112acc8dad5,deploy eval-harness-main
pull-0008,2026-09-21T11:02:08Z,svc-argocd,models/atlas-9/build-3/rc2,sha256:da673bd153fb,deploy nb-agent-research
pull-0009,2026-09-21T15:45:02Z,i.duarte,models/atlas-9/build-3/rc1,sha256:1112acc8dad5,RL evaluation
pull-0010,2026-09-22T09:26:48Z,svc-eval,models/atlas-9/build-3/rc2,sha256:da673bd153fb,evaluation batch
pull-0011,2026-09-23T11:20:20Z,h.tanaka,models/atlas-9/build-3/rc2,sha256:da673bd153fb,evaluation debugging
pull-0012,2026-09-24T15:00:15Z,n.varga,models/atlas-9/build-3/rc2,sha256:da673bd153fb,incident restore test
pull-0013,2026-10-05T15:26:38Z,svc-eval,models/atlas-9/build-4,sha256:68bbf43958cc,evaluation batch
pull-0014,2026-10-05T15:33:30Z,svc-argocd,models/atlas-9/build-4,sha256:68bbf43958cc,deploy eval-harness-main
pull-0015,2026-10-06T10:05:29Z,e.novak,models/atlas-9/build-4,sha256:68bbf43958cc,build 4 evaluation prep
pull-0016,2026-10-07T09:10:04Z,p.raman,models/atlas-9/build-4,sha256:68bbf43958cc,sandbox research
