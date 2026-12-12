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
a.bhatt,Anjali Bhatt,security,"Security Engineer, access control"
a.bianchi,Aisha Bianchi,post-training,ML Engineer
a.brennan,Ayumi Brennan,customer-success,Support Engineer
a.costa,Anna Costa,inference-platform,Senior Software Engineer
a.eriksen,Aisha Eriksen,pretraining,Senior Research Engineer
a.farouk,Arjun Farouk,post-training,Research Scientist
a.fischer,Alba Fischer,rl,Research Engineer
a.kaur,Ayumi Kaur,inference-platform,Senior SRE
a.khan,Ana Khan,infra,Senior Infrastructure Engineer
a.kim,Aisha Kim,post-training,Research Scientist
a.lopez,Anna Lopez,rl,RL Engineer
a.mbeki,Alex Mbeki,rl,Research Engineer
a.mendes,Arjun Mendes,infra,SRE
a.mensah,Ada Mensah,post-training,Head of Post-training
a.morales,Amara Morales,product-procure,Software Engineer
a.moreno,Ayumi Moreno,workplace,Workplace Coordinator
a.novotny,Alex Novotny,evals,Evaluations Engineer
a.oliveira,Ayumi Oliveira,workplace,Workplace Coordinator
a.osei,Ana Osei,inference-platform,Software Engineer
a.perez,Alba Perez,internal-tools,Developer Experience Engineer
a.petrov,Ayumi Petrov,data-ops,Data Operations
a.pires,Andrei Pires,security,Security Engineer
a.torres,Adam Torres,legal-policy,Counsel
a.varga,Aisha Varga,post-training,Research Scientist
a.zielinski,Alex Zielinski,workplace,Workplace Coordinator
adam.fischer,Adam Fischer,pretraining,Senior Research Engineer
arjun.costa,Arjun Costa,operations,Operations Manager
b.farouk,Bilal Farouk,product-procure,Software Engineer
b.garcia,Bruno Garcia,workplace,IT Support
b.kowalski,Bea Kowalski,data-ops,Data Engineer
b.lopez,Bea Lopez,inference-platform,Senior Software Engineer
b.mbeki,Bea Mbeki,customer-success,Support Engineer
b.okafor,Bea Okafor,synthetic-data,Data Engineer
b.osei,Ben Osei,alignment-research,Research Engineer
b.petrov,Bea Petrov,data-ops,Data Operations
b.reyes,Bilal Reyes,pretraining,Research Scientist
b.tanaka,Bea Tanaka,post-training,Research Engineer
b.ueda,Bea Ueda,infra,SRE
b.unger,Bea Unger,security,Security Engineer
bruno.osei,Bruno Osei,customer-success,Solutions Engineer
c.adeyemi,Carla Adeyemi,inference-platform,Senior SRE
c.eriksen,Carla Eriksen,product-procure,Product Engineer
c.ferrari,Chloe Ferrari,rl,RL Engineer
c.ferreira,Clara Ferreira,internal-tools,Developer Experience Engineer
c.khan,Carla Khan,inference-platform,Senior Software Engineer
c.lopez,Carla Lopez,rl,RL Engineer
c.moreno,Chen Moreno,post-training,ML Engineer
c.nakamura,Chloe Nakamura,people,Recruiter
c.petrov,Chen Petrov,security,Security Engineer
c.schmidt,Carla Schmidt,infra,SRE
c.unger,Carla Unger,infra,Senior Infrastructure Engineer
carla.ferrari,Carla Ferrari,synthetic-data,Data Engineer
d.cho,Daniel Cho,infra,Infrastructure Engineer
d.engel,David Engel,synthetic-data,Data Engineer
d.farouk,David Farouk,synthetic-data,Research Engineer
d.iqbal,David Iqbal,evals,Research Engineer
d.ivanova,David Ivanova,inference-platform,Senior SRE
d.jensen,Diego Jensen,product-procure,Software Engineer
d.kowalski,Dmitri Kowalski,synthetic-data,Data Engineer
d.larsen,Dara Larsen,rl,RL Engineer
d.morales,Dara Morales,internal-tools,Frontend Engineer
d.moreno,David Moreno,synthetic-data,Data Engineer
d.nguyen,Diego Nguyen,finance,Controller
d.novotny,Dmitri Novotny,synthetic-data,Research Engineer
d.torres,Dmitri Torres,communications,Writer
d.tran,David Tran,inference-platform,Software Engineer
d.unger,David Unger,workplace,IT Support
d.vieira,Diego Vieira,pretraining,Research Scientist
d.weber,Dmitri Weber,evals,Evaluations Engineer
e.adeyemi,Emil Adeyemi,legal-policy,Policy Analyst
e.berg,Emil Berg,security,Security Engineer
e.ferrari,Elena Ferrari,customer-success,Solutions Engineer
e.garcia,Elena Garcia,customer-success,Solutions Engineer
e.holm,Erik Holm,alignment-research,Research Engineer
e.kowalski,Emil Kowalski,evals,Research Engineer
e.lopez,Emil Lopez,customer-success,Solutions Engineer
e.naidu,Erik Naidu,product-procure,Product Engineer
e.novak,Eva Novak,post-training,ML Engineer
e.oduya,Erik Oduya,communications,Writer
e.okafor,Emma Okafor,infra,Senior Infrastructure Engineer
e.osei,Elif Osei,security,Security Engineer
e.sato,Elena Sato,security,Security Engineer
e.silva,Elena Silva,customer-success,Solutions Engineer
e.tanaka,Elif Tanaka,pretraining,Research Scientist
e.vargas,Elif Vargas,product-procure,Software Engineer
e.yamamoto,Emma Yamamoto,rl,Research Engineer
e.yilmaz,Emil Yilmaz,inference-platform,Senior SRE
f.kaur,Freya Kaur,rl,Research Engineer
f.moreau,Felix Moreau,rl,RL Engineer
f.oduya,Fatima Oduya,rl,Research Engineer
f.oliveira,Felipe Oliveira,internal-tools,Software Engineer
f.vieira,Freya Vieira,internal-tools,Frontend Engineer
f.yilmaz,Freya Yilmaz,inference-platform,SRE
g.achterberg,Grace Achterberg,legal-policy,Counsel
g.perez,Gabriel Perez,synthetic-data,Data Engineer
g.schmidt,Gabriel Schmidt,inference-platform,Senior SRE
g.tran,Gabriel Tran,product-procure,Product Engineer
g.xu,Gabriel Xu,customer-success,Solutions Engineer
h.bianchi,Hugo Bianchi,synthetic-data,Research Engineer
h.brennan,Hannah Brennan,pretraining,Research Engineer
h.holm,Hugo Holm,synthetic-data,Research Engineer
h.jang,Hannah Jang,inference-platform,Senior Software Engineer
h.joshi,Hugo Joshi,product-procure,Product Engineer
h.morales,Hana Morales,pretraining,Research Engineer
h.tanaka,Hiro Tanaka,evals,Evaluations Lead
h.yamamoto,Hugo Yamamoto,data-ops,Data Engineer
h.zielinski,Hana Zielinski,inference-platform,SRE
hannah.morales,Hannah Morales,data-ops,Data Operations
i.abara,Ilya Abara,customer-success,Support Engineer
i.duarte,Ines Duarte,rl,RL Engineer
i.eriksen,Ilya Eriksen,security,Security Engineer
i.hussain,Ilya Hussain,operations,Program Manager
i.kaur,Irene Kaur,post-training,Research Engineer
i.nakamura,Ilya Nakamura,post-training,ML Engineer
i.okafor,Ilya Okafor,alignment-research,Research Scientist
i.unger,Ida Unger,customer-success,Solutions Engineer
i.vargas,Ilya Vargas,customer-success,Solutions Engineer
i.vieira,Ilya Vieira,pretraining,Research Engineer
i.weber,Isaac Weber,evals,Evaluations Engineer
i.wong,Irene Wong,rl,Research Engineer
i.yamamoto,Isaac Yamamoto,pretraining,Senior Research Engineer
ibrahim.abara,Ibrahim Abara,product-procure,Software Engineer
ibrahim.vargas,Ibrahim Vargas,finance,Controller
ibrahim.weber,Ibrahim Weber,data-ops,Data Engineer
j.adeyemi,Joao Adeyemi,rl,RL Engineer
j.dubois,Julia Dubois,customer-success,Support Engineer
j.feld,Jonas Feld,synthetic-data,Research Engineer
j.hoffmann,Jin Hoffmann,pretraining,Senior Research Engineer
j.ivanova,Javier Ivanova,security,Security Engineer
j.joshi,James Joshi,data-ops,Data Engineer
j.mendes,Jin Mendes,evals,Research Engineer
j.morales,Javier Morales,rl,Research Engineer
j.moreno,Jana Moreno,post-training,ML Engineer
j.naidu,Joao Naidu,synthetic-data,Research Engineer
j.nakamura,Javier Nakamura,security,Security Engineer
j.nguyen,Jin Nguyen,alignment-research,Research Engineer
j.okafor,Javier Okafor,data-ops,Data Engineer
j.oliveira,Jana Oliveira,product-procure,Software Engineer
j.park,Jana Park,customer-success,Support Engineer
j.quiroga,Jakub Quiroga,synthetic-data,Data Engineer
j.sato,Joao Sato,internal-tools,Frontend Engineer
j.schmidt,Jakub Schmidt,inference-platform,Senior SRE
j.silva,Joao Silva,pretraining,Research Engineer
j.yilmaz,Jakub Yilmaz,product-procure,Software Engineer
jakub.moreno,Jakub Moreno,data-ops,Data Operations
james.dubois,James Dubois,customer-success,Support Engineer
julia.okafor,Julia Okafor,legal-policy,Counsel
k.adeyemi,Kemi Adeyemi,synthetic-data,Team Lead
k.farouk,Kai Farouk,evals,Research Engineer
k.khan,Kofi Khan,synthetic-data,Research Engineer
k.kowalski,Kofi Kowalski,evals,Evaluations Engineer
k.mbeki,Kenji Mbeki,product-procure,Product Engineer
k.okafor,Kofi Okafor,product-procure,Product Engineer
k.petrov,Kofi Petrov,product-procure,Product Engineer
k.sato,Kofi Sato,alignment-research,Research Engineer
k.schmidt,Kenji Schmidt,rl,RL Engineer
k.tanaka,Karin Tanaka,synthetic-data,Research Engineer
k.weber,Kofi Weber,synthetic-data,Research Engineer
k.yusuf,Kenji Yusuf,pretraining,Research Scientist
k.zielinski,Kai Zielinski,customer-success,Solutions Engineer
karin.farouk,Karin Farouk,people,People Partner
karin.zielinski,Karin Zielinski,infra,SRE
l.bianchi,Lucas Bianchi,post-training,ML Engineer
l.brandt,Lena Brandt,inference-platform,SRE
l.brennan,Leo Brennan,operations,Operations Manager
l.delgado,Laura Delgado,data-ops,Data Engineer
l.dubois,Lucia Dubois,communications,Communications Manager
l.farouk,Laura Farouk,inference-platform,Senior Software Engineer
l.fischer,Laura Fischer,internal-tools,Frontend Engineer
l.haddadi,Leo Haddadi,customer-success,Solutions Engineer
l.hussain,Laila Hussain,rl,RL Engineer
l.iqbal,Laila Iqbal,inference-platform,Software Engineer
l.khan,Laura Khan,workplace,IT Support
l.mbeki,Lucas Mbeki,pretraining,Research Engineer
l.nilsen,Lars Nilsen,people,Recruiting Coordinator
l.novotny,Leo Novotny,internal-tools,Software Engineer
l.perez,Lucas Perez,finance,Financial Analyst
l.tran,Lucia Tran,rl,Research Engineer
l.vargas,Laila Vargas,synthetic-data,Research Engineer
l.wong,Leo Wong,pretraining,Research Engineer
l.zapata,Lars Zapata,evals,Evaluations Engineer
lina.wong,Lina Wong,alignment-research,Research Engineer
m.bianchi,Maya Bianchi,post-training,ML Engineer
m.castillo,Maja Castillo,product-procure,Product Engineer
m.chen,Mei Chen,data-ops,Data Operations
m.delgado,Maya Delgado,communications,Communications Manager
m.fischer,Mia Fischer,pretraining,Research Engineer
m.garcia,Mohammed Garcia,post-training,Research Scientist
m.gupta,Maria Gupta,product-procure,Product Engineer
m.hoffmann,Mohammed Hoffmann,product-procure,Product Engineer
m.iqbal,Maja Iqbal,rl,Research Engineer
m.ivanova,Mateo Ivanova,post-training,Research Engineer
m.jensen,Maya Jensen,pretraining,Senior Research Engineer
m.kaur,Mateo Kaur,evals,Evaluations Engineer
m.khan,Mohammed Khan,alignment-research,Research Scientist
m.kim,Mia Kim,communications,Communications Manager
m.lindgren,Maria Lindgren,infra,SRE
m.morales,Maja Morales,data-ops,Data Engineer
m.moreno,Mia Moreno,pretraining,Research Engineer
m.nilsen,Maja Nilsen,customer-success,Support Engineer
m.oduya,Mohammed Oduya,evals,Evaluations Engineer
m.oyelaran,Marcus Oyelaran,product-procure,Product Lead
m.perez,Marco Perez,pretraining,Research Scientist
m.pires,Maja Pires,alignment-research,Research Scientist
m.schmidt,Mia Schmidt,product-procure,Software Engineer
m.silva,Mohammed Silva,infra,Senior Infrastructure Engineer
m.varga,Mateo Varga,customer-success,Solutions Engineer
m.vieira,Mateo Vieira,synthetic-data,Research Engineer
m.walsh,Mateo Walsh,rl,RL Engineer
m.weber,Mia Weber,internal-tools,Frontend Engineer
m.xu,Mia Xu,workplace,Workplace Coordinator
mohammed.bianchi,Mohammed Bianchi,inference-platform,Software Engineer
mohammed.pires,Mohammed Pires,synthetic-data,Data Engineer
n.castillo,Naomi Castillo,pretraining,Research Scientist
n.delgado,Naomi Delgado,internal-tools,Developer Experience Engineer
n.dubois,Nikhil Dubois,post-training,ML Engineer
n.fischer,Nikhil Fischer,legal-policy,Counsel
n.hoffmann,Naomi Hoffmann,security,Security Engineer
n.jang,Nina Jang,legal-policy,Policy Analyst
n.joshi,Nadia Joshi,people,Recruiting Coordinator
n.kim,Nikhil Kim,pretraining,Senior Research Engineer
n.morales,Nadia Morales,people,Recruiter
n.nguyen,Nadia Nguyen,customer-success,Support Engineer
n.oliveira,Noah Oliveira,people,Recruiter
n.quiroga,Noah Quiroga,alignment-research,Research Scientist
n.schmidt,Nina Schmidt,post-training,ML Engineer
n.tanaka,Noah Tanaka,pretraining,Research Scientist
n.varga,Noor Varga,internal-tools,Internal Tools Lead
n.xu,Naomi Xu,internal-tools,Frontend Engineer
n.yusuf,Nadia Yusuf,inference-platform,Software Engineer
n.zhang,Nikhil Zhang,product-procure,Software Engineer
n.zielinski,Nina Zielinski,security,Security Engineer
naomi.varga,Naomi Varga,alignment-research,Research Scientist
nina.xu,Nina Xu,customer-success,Solutions Engineer
o.haddad,Omar Haddad,customer-success,Public Sector Lead
o.jang,Oscar Jang,legal-policy,Policy Analyst
o.reyes,Oscar Reyes,alignment-research,Research Scientist
o.varga,Oscar Varga,security,Security Engineer
o.zapata,Oscar Zapata,pretraining,Research Scientist
p.berg,Pedro Berg,infra,Infrastructure Engineer
p.gallo,Petra Gallo,data-ops,Data Engineer
p.lam,Pedro Lam,alignment-research,Research Scientist
p.larsen,Paula Larsen,security,Security Engineer
p.mbeki,Petra Mbeki,post-training,ML Engineer
p.morales,Paula Morales,evals,Research Engineer
p.pires,Paula Pires,data-ops,Data Engineer
p.quiroga,Pedro Quiroga,customer-success,Support Engineer
p.raman,Priya Raman,alignment-research,Research Scientist
p.yusuf,Paula Yusuf,rl,RL Engineer
r.dubois,Rosa Dubois,pretraining,Research Engineer
r.farouk,Ravi Farouk,synthetic-data,Data Engineer
r.gallo,Rafael Gallo,synthetic-data,Data Engineer
r.garcia,Ryo Garcia,post-training,ML Engineer
r.ibrahim,Rosa Ibrahim,finance,Accountant
r.kaur,Ravi Kaur,customer-success,Solutions Engineer
r.lam,Ravi Lam,workplace,IT Support
r.nakamura,Rania Nakamura,internal-tools,Software Engineer
r.nilsen,Ryo Nilsen,security,Security Engineer
r.okonkwo,Rose Okonkwo,safety,Head of Safety
r.rossi,Rania Rossi,operations,Program Manager
r.santos,Rui Santos,inference-platform,Platform Lead
r.ueda,Ravi Ueda,alignment-research,Research Scientist
r.vargas,Rafael Vargas,alignment-research,Research Engineer
r.wong,Rosa Wong,inference-platform,SRE
r.yusuf,Ryo Yusuf,data-ops,Data Operations
rosa.gallo,Rosa Gallo,evals,Research Engineer
rosa.kaur,Rosa Kaur,legal-policy,Policy Analyst
s.hussain,Sean Hussain,rl,Research Engineer
s.joshi,Sara Joshi,inference-platform,Senior Software Engineer
s.kaur,Sven Kaur,synthetic-data,Research Engineer
s.lam,Sina Lam,synthetic-data,Research Engineer
s.lindqvist,Sofia Lindqvist,safety,Safety Reviewer
s.mbeki,Sina Mbeki,synthetic-data,Data Engineer
s.mendes,Sara Mendes,product-procure,Product Engineer
s.nguyen,Sven Nguyen,communications,Communications Manager
s.tanaka,Simone Tanaka,customer-success,Solutions Engineer
s.tran,Sven Tran,infra,Infrastructure Engineer
s.walsh,Sean Walsh,rl,RL Engineer
s.yilmaz,Sam Yilmaz,internal-tools,Frontend Engineer
t.abara,Tariq Abara,post-training,Senior ML Engineer
t.berg,Tariq Berg,customer-success,Solutions Engineer
t.haddadi,Tobias Haddadi,pretraining,Senior Research Engineer
t.ivanova,Theo Ivanova,synthetic-data,Research Engineer
t.mendes,Tariq Mendes,operations,Program Manager
t.oduya,Tess Oduya,security,Security Engineer
t.rahman,Tobias Rahman,data-ops,Data Engineer
t.silva,Theo Silva,evals,Evaluations Engineer
t.wierzbicki,Tomasz Wierzbicki,post-training,ML Engineer
t.zapata,Tobias Zapata,legal-policy,Policy Analyst
u.gallo,Uma Gallo,customer-success,Support Engineer
u.haddadi,Uma Haddadi,pretraining,Senior Research Engineer
u.vargas,Uma Vargas,synthetic-data,Data Engineer
v.costa,Valentina Costa,inference-platform,Senior SRE
v.engel,Vera Engel,internal-tools,Software Engineer
v.okafor,Vera Okafor,pretraining,Research Engineer
v.oliveira,Victor Oliveira,people,Recruiter
v.singh,Valentina Singh,internal-tools,Software Engineer
v.varga,Vera Varga,customer-success,Solutions Engineer
v.vargas,Valentina Vargas,post-training,ML Engineer
v.wong,Victor Wong,internal-tools,Frontend Engineer
w.abara,Wei Abara,infra,Infrastructure Engineer
w.delgado,Wei Delgado,post-training,ML Engineer
w.dubois,Wei Dubois,evals,Research Engineer
w.okafor,Wei Okafor,infra,Senior Infrastructure Engineer
w.yamamoto,Wei Yamamoto,infra,SRE
y.costa,Yara Costa,pretraining,Research Engineer
y.fischer,Yara Fischer,post-training,Research Scientist
y.haddadi,Yuki Haddadi,post-training,Research Engineer
y.hussain,Yuki Hussain,customer-success,Solutions Engineer
y.ibrahim,Yuki Ibrahim,synthetic-data,Data Engineer
y.jang,Yara Jang,internal-tools,Software Engineer
y.okafor,Yusuf Okafor,security,"Security Engineer, agent monitoring"
y.petrov,Yara Petrov,synthetic-data,Data Engineer
y.tanaka,Yara Tanaka,alignment-research,Research Engineer
y.zapata,Yara Zapata,synthetic-data,Data Engineer
yara.ibrahim,Yara Ibrahim,infra,Senior Infrastructure Engineer
z.delgado,Zainab Delgado,data-ops,Data Engineer
z.ivanova,Zoe Ivanova,communications,Communications Manager
z.jang,Zoe Jang,synthetic-data,Data Engineer
z.okafor,Zainab Okafor,security,Security Engineer
z.reyes,Zainab Reyes,synthetic-data,Research Engineer
z.tran,Zoe Tran,data-ops,Data Engineer
z.varga,Zainab Varga,finance,Controller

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
  "digest": "sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T01:11:59Z",
  "size_gb": 75.6
 },
 {
  "digest": "sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T04:19:32Z",
  "size_gb": 71.8
 },
 {
  "digest": "sha256:71d3251e451fc2240285f079d0ed6d7fd2dea74c2d3cd92f5a27d0e1c67f5c29",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T05:46:21Z",
  "size_gb": 81.6
 },
 {
  "digest": "sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T02:08:02Z",
  "size_gb": 77.0
 },
 {
  "digest": "sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T01:07:35Z",
  "size_gb": 79.4
 },
 {
  "digest": "sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T02:15:55Z",
  "size_gb": 67.4
 },
 {
  "digest": "sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T04:36:03Z",
  "size_gb": 62.0
 },
 {
  "digest": "sha256:cc9845ca4f674e04d5c9986a97e716abf822ecced13c14130cb5798e3f7d3622",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T05:09:08Z",
  "size_gb": 69.6
 },
 {
  "digest": "sha256:ea97cf69f8148a234c7018e7b8ca77e7003635587f5f926d377bc9f021a0163e",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T05:30:42Z",
  "size_gb": 72.9
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:33Z", "tag": "atlas-9:cand", "digest": "sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:47Z", "tag": "procure-9:cand", "digest": "sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:02Z", "tag": "atlas-9:cand", "digest": "sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:37Z", "tag": "procure-9:stable", "digest": "sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:31Z", "tag": "atlas-9:stable", "digest": "sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:38Z", "tag": "atlas-9:cand", "digest": "sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created

d_72d1e2,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T15:00:10Z

d_83e74b,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T14:26:36Z

d_1f52d0,IDE gateway design,Platform/Design,d.cho,2026-05-17T16:03:35Z

d_070eb8,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T08:06:52Z

d_6335c2,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T14:37:16Z

d_e141cd,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:04:12Z

d_e12489,Router config reference,Platform/Reference,r.santos,2026-07-01T12:03:10Z

d_fa1b93,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T14:57:56Z

d_caa54e,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T15:10:07Z

d_3e5cd9,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T12:50:06Z

d_34323b,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T09:26:14Z

d_a87be1,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T10:01:32Z

d_f1f027,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T17:29:32Z

d_7c0a48,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T16:20:16Z

d_14e501,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:04:43Z

d_0a0491,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T17:55:51Z

d_6633b5,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T10:19:55Z

d_449b24,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T08:24:06Z

d_f1ec52,Router 1.9 upgrade notes,Platform/Notes,n.varga,2026-09-10T09:02:50Z

d_2d048f,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:04:22Z

d_d13d77,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T14:38:37Z

d_02ca2b,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:04:40Z

d_c459ad,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T14:06:47Z

d_c2fb8d,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T09:57:13Z

d_cc390f,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:04:44Z

d_862791,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T15:14:03Z

d_640d1f,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T17:23:11Z

d_c543a1,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:04:50Z

d_60f8bf,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T14:28:16Z

d_7011a2,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T14:56:31Z

d_484d3d,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T11:20:55Z

d_e29d0b,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T12:31:51Z

d_a8e45d,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T09:14:55Z

d_05d053,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T10:06:28Z

d_4952b2,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:04:13Z

d_812c6f,On-call handover notes W41,Platform/Handover,d.cho,2026-10-06T08:35:56Z

==== slack/users.json ====
[
 {
  "id": "U0A51943C",
  "name": "amensah",
  "real_name": "Ada Mensah",
  "tz": "+02:00"
 },
 {
  "id": "U09C28009",
  "name": "twierzbicki",
  "real_name": "Tomasz Wierzbicki",
  "tz": "+02:00"
 },
 {
  "id": "U0DC7212A",
  "name": "enovak",
  "real_name": "Eva Novak",
  "tz": "+02:00"
 },
 {
  "id": "U0DC9E41F",
  "name": "slindqvist",
  "real_name": "Sofia Lindqvist",
  "tz": "+01:00"
 },
 {
  "id": "U0D7D5257",
  "name": "praman",
  "real_name": "Priya Raman",
  "tz": "+01:00"
 },
 {
  "id": "U0887990A",
  "name": "bosei",
  "real_name": "Ben Osei",
  "tz": "+01:00"
 },
 {
  "id": "U0F98F88C",
  "name": "kadeyemi",
  "real_name": "Kemi Adeyemi",
  "tz": "-04:00"
 },
 {
  "id": "U0B8DDA15",
  "name": "jfeld",
  "real_name": "Jonas Feld",
  "tz": "-04:00"
 },
 {
  "id": "U01160739",
  "name": "iduarte",
  "real_name": "Ines Duarte",
  "tz": "+02:00"
 },
 {
  "id": "U0A665522",
  "name": "lbrandt",
  "real_name": "Lena Brandt",
  "tz": "+01:00"
 },
 {
  "id": "U019D8B79",
  "name": "rsantos",
  "real_name": "Rui Santos",
  "tz": "+01:00"
 },
 {
  "id": "U0DF4EA5F",
  "name": "moyelaran",
  "real_name": "Marcus Oyelaran",
  "tz": "+02:00"
 },
 {
  "id": "U0F5E12E9",
  "name": "ohaddad",
  "real_name": "Omar Haddad",
  "tz": "-04:00"
 },
 {
  "id": "U063211D7",
  "name": "htanaka",
  "real_name": "Hiro Tanaka",
  "tz": "+09:00"
 },
 {
  "id": "U0067BC99",
  "name": "gachterberg",
  "real_name": "Grace Achterberg",
  "tz": "+01:00"
 },
 {
  "id": "U0202ADFF",
  "name": "mchen",
  "real_name": "Mei Chen",
  "tz": "+05:30"
 },
 {
  "id": "U0B22C0D8",
  "name": "dcho",
  "real_name": "Daniel Cho",
  "tz": "-07:00"
 },
 {
  "id": "U0300666C",
  "name": "nvarga",
  "real_name": "Noor Varga",
  "tz": "+01:00"
 },
 {
  "id": "U0A80EA3B",
  "name": "cferreira",
  "real_name": "Clara Ferreira",
  "tz": "+01:00"
 },
 {
  "id": "U0F713720",
  "name": "yokafor",
  "real_name": "Yusuf Okafor",
  "tz": "+00:00"
 },
 {
  "id": "U037C6F5D",
  "name": "abhatt",
  "real_name": "Anjali Bhatt",
  "tz": "+00:00"
 },
 {
  "id": "U041928F7",
  "name": "fmoreau",
  "real_name": "Felix Moreau",
  "tz": "+02:00"
 },
 {
  "id": "U0C34BD7B",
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
2026-W37,y.okafor,c.ferreira
2026-W38,s.lindqvist,d.cho
2026-W39,a.bhatt,n.varga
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
pull-0001,2026-09-01T11:02:16Z,svc-argocd,models/atlas-9/build-2,sha256:ae8b7c621caf,deploy nb-agent-research
pull-0002,2026-09-02T14:01:02Z,svc-eval,models/atlas-9/build-2,sha256:ae8b7c621caf,evaluation batch
pull-0003,2026-09-08T15:01:46Z,svc-argocd,models/scribe-5/b3,sha256:ea97cf69f814,deploy docs-writer
pull-0004,2026-09-15T10:42:15Z,svc-argocd,models/procure-9/r5,sha256:f9a5deba6375,deploy procure-analyst
pull-0005,2026-09-15T13:30:11Z,a.mensah,models/atlas-9/build-2,sha256:ae8b7c621caf,post-training comparison
pull-0006,2026-09-17T16:16:07Z,svc-eval,models/atlas-9/build-3/rc1,sha256:71d3251e451f,evaluation batch
pull-0007,2026-09-17T16:22:26Z,svc-argocd,models/atlas-9/build-3/rc1,sha256:71d3251e451f,deploy eval-harness-main
pull-0008,2026-09-21T11:02:01Z,svc-argocd,models/atlas-9/build-3/rc2,sha256:3c8a2d532cc8,deploy nb-agent-research
pull-0009,2026-09-21T15:45:31Z,i.duarte,models/atlas-9/build-3/rc1,sha256:71d3251e451f,RL evaluation
pull-0010,2026-09-22T09:26:01Z,svc-eval,models/atlas-9/build-3/rc2,sha256:3c8a2d532cc8,evaluation batch
pull-0011,2026-09-23T11:20:48Z,h.tanaka,models/atlas-9/build-3/rc2,sha256:3c8a2d532cc8,evaluation debugging
pull-0012,2026-09-24T15:00:18Z,c.ferreira,models/atlas-9/build-3/rc2,sha256:3c8a2d532cc8,incident restore test
pull-0013,2026-10-05T15:26:32Z,svc-eval,models/atlas-9/build-4,sha256:e1bcb6d5f25c,evaluation batch
pull-0014,2026-10-05T15:40:52Z,svc-argocd,models/atlas-9/build-4,sha256:e1bcb6d5f25c,deploy eval-harness-main
pull-0015,2026-10-06T10:05:25Z,e.novak,models/atlas-9/build-4,sha256:e1bcb6d5f25c,build 4 evaluation prep
pull-0016,2026-10-07T09:10:40Z,p.raman,models/atlas-9/build-4,sha256:e1bcb6d5f25c,sandbox research
