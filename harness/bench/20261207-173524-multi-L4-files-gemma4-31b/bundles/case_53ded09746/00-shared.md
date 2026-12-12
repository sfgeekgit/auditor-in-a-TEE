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
a.berg,Aisha Berg,alignment-research,Research Engineer
a.bhatt,Anjali Bhatt,security,"Security Engineer, access control"
a.costa,Amara Costa,alignment-research,Research Engineer
a.dubois,Alex Dubois,inference-platform,Senior Software Engineer
a.ferrari,Aisha Ferrari,data-ops,Data Engineer
a.fischer,Alex Fischer,customer-success,Support Engineer
a.holm,Ayumi Holm,rl,RL Engineer
a.lam,Andrei Lam,evals,Evaluations Engineer
a.lopez,Arjun Lopez,inference-platform,Senior SRE
a.mensah,Ada Mensah,post-training,Head of Post-training
a.naidu,Ana Naidu,operations,Chief of Staff
a.novotny,Amara Novotny,data-ops,Data Engineer
a.osei,Ayumi Osei,customer-success,Support Engineer
a.pires,Alba Pires,post-training,Research Scientist
a.singh,Aisha Singh,product-procure,Product Engineer
a.varga,Alex Varga,customer-success,Solutions Engineer
a.vieira,Anna Vieira,internal-tools,Frontend Engineer
a.weber,Arjun Weber,operations,Operations Manager
a.xu,Ana Xu,rl,RL Engineer
a.yamamoto,Arjun Yamamoto,product-procure,Software Engineer
a.yusuf,Adam Yusuf,inference-platform,Senior SRE
arjun.pires,Arjun Pires,evals,Research Engineer
b.brennan,Bruno Brennan,rl,RL Engineer
b.costa,Bilal Costa,synthetic-data,Data Engineer
b.fischer,Bruno Fischer,pretraining,Research Scientist
b.lam,Bilal Lam,customer-success,Solutions Engineer
b.novotny,Bilal Novotny,communications,Writer
b.okafor,Bea Okafor,internal-tools,Developer Experience Engineer
b.osei,Ben Osei,alignment-research,Research Engineer
b.park,Bruno Park,pretraining,Research Engineer
b.perez,Bruno Perez,product-procure,Product Engineer
b.yamamoto,Bea Yamamoto,product-procure,Software Engineer
b.zhang,Bilal Zhang,inference-platform,Senior SRE
c.abara,Chen Abara,synthetic-data,Research Engineer
c.castillo,Chloe Castillo,synthetic-data,Research Engineer
c.ferreira,Clara Ferreira,internal-tools,Developer Experience Engineer
c.jensen,Carla Jensen,internal-tools,Frontend Engineer
c.khan,Chloe Khan,rl,RL Engineer
c.kowalski,Carla Kowalski,customer-success,Support Engineer
c.mendes,Chloe Mendes,workplace,Workplace Coordinator
c.vargas,Carla Vargas,internal-tools,Developer Experience Engineer
d.almeida,Dara Almeida,alignment-research,Research Engineer
d.castillo,Dmitri Castillo,inference-platform,Senior SRE
d.cho,Daniel Cho,infra,Infrastructure Engineer
d.eriksen,David Eriksen,evals,Evaluations Engineer
d.fischer,Dmitri Fischer,product-procure,Software Engineer
d.gupta,Diego Gupta,workplace,Workplace Coordinator
d.kaur,Dmitri Kaur,inference-platform,SRE
d.lam,David Lam,pretraining,Research Engineer
d.lindgren,Dmitri Lindgren,product-procure,Product Engineer
d.lopez,Dmitri Lopez,internal-tools,Developer Experience Engineer
d.mbeki,David Mbeki,synthetic-data,Research Engineer
d.okafor,Diego Okafor,people,Recruiter
d.petrov,Dmitri Petrov,infra,Senior Infrastructure Engineer
d.pires,Dara Pires,inference-platform,Senior Software Engineer
d.quiroga,Dmitri Quiroga,internal-tools,Software Engineer
d.rahman,David Rahman,alignment-research,Research Scientist
d.tran,Diego Tran,post-training,Research Engineer
d.xu,Dara Xu,customer-success,Solutions Engineer
d.zhang,Dara Zhang,infra,Infrastructure Engineer
e.berg,Emil Berg,alignment-research,Research Scientist
e.brennan,Elif Brennan,product-procure,Software Engineer
e.gupta,Elif Gupta,pretraining,Research Engineer
e.ivanova,Elena Ivanova,customer-success,Solutions Engineer
e.jang,Emma Jang,data-ops,Data Operations
e.khan,Elena Khan,pretraining,Research Engineer
e.kim,Elena Kim,alignment-research,Research Scientist
e.lindgren,Elena Lindgren,workplace,IT Support
e.morales,Erik Morales,legal-policy,Counsel
e.moreno,Elif Moreno,data-ops,Data Engineer
e.nguyen,Erik Nguyen,infra,Infrastructure Engineer
e.novak,Eva Novak,post-training,ML Engineer
e.novotny,Erik Novotny,infra,SRE
e.park,Emil Park,workplace,Workplace Coordinator
e.varga,Elif Varga,evals,Research Engineer
e.vieira,Elif Vieira,pretraining,Research Engineer
e.weber,Erik Weber,pretraining,Senior Research Engineer
e.yusuf,Elif Yusuf,internal-tools,Frontend Engineer
e.zhang,Elena Zhang,post-training,Research Scientist
f.abara,Felipe Abara,evals,Research Engineer
f.almeida,Felipe Almeida,rl,RL Engineer
f.berg,Fatima Berg,alignment-research,Research Scientist
f.dubois,Fatima Dubois,inference-platform,Senior SRE
f.moreau,Felix Moreau,rl,RL Engineer
f.okafor,Freya Okafor,data-ops,Data Engineer
f.tran,Freya Tran,post-training,ML Engineer
f.vargas,Freya Vargas,customer-success,Solutions Engineer
fatima.almeida,Fatima Almeida,evals,Evaluations Engineer
g.achterberg,Grace Achterberg,legal-policy,Counsel
g.castillo,Gabriel Castillo,security,Security Engineer
g.lopez,Gabriel Lopez,post-training,ML Engineer
h.engel,Hugo Engel,evals,Research Engineer
h.farouk,Hannah Farouk,inference-platform,SRE
h.ferrari,Hannah Ferrari,security,Security Engineer
h.jang,Hannah Jang,data-ops,Data Engineer
h.kaur,Hannah Kaur,internal-tools,Frontend Engineer
h.kim,Hannah Kim,inference-platform,Senior Software Engineer
h.kowalski,Hana Kowalski,inference-platform,SRE
h.naidu,Hannah Naidu,pretraining,Senior Research Engineer
h.perez,Hugo Perez,alignment-research,Research Engineer
h.schmidt,Hannah Schmidt,security,Security Engineer
h.tanaka,Hiro Tanaka,evals,Evaluations Lead
h.tran,Hugo Tran,infra,Infrastructure Engineer
h.varga,Hana Varga,infra,Infrastructure Engineer
i.bianchi,Ibrahim Bianchi,customer-success,Solutions Engineer
i.delgado,Ibrahim Delgado,evals,Evaluations Engineer
i.duarte,Ines Duarte,rl,RL Engineer
i.eriksen,Ida Eriksen,evals,Research Engineer
i.ferrari,Isaac Ferrari,customer-success,Support Engineer
i.gupta,Ibrahim Gupta,customer-success,Solutions Engineer
i.kaur,Ilya Kaur,security,Security Engineer
i.kim,Irene Kim,product-procure,Product Engineer
i.lopez,Ibrahim Lopez,alignment-research,Research Engineer
i.morales,Ibrahim Morales,internal-tools,Software Engineer
i.naidu,Ida Naidu,security,Security Engineer
i.nakamura,Ibrahim Nakamura,security,Security Engineer
i.pires,Ida Pires,product-procure,Product Engineer
i.torres,Ilya Torres,inference-platform,Software Engineer
i.vargas,Irene Vargas,infra,Infrastructure Engineer
i.zielinski,Ibrahim Zielinski,evals,Evaluations Engineer
isaac.vargas,Isaac Vargas,finance,Financial Analyst
j.brennan,Jin Brennan,security,Security Engineer
j.feld,Jonas Feld,synthetic-data,Research Engineer
j.garcia,Jin Garcia,security,Security Engineer
j.gupta,James Gupta,alignment-research,Research Engineer
j.haddadi,Javier Haddadi,inference-platform,Senior SRE
j.hoffmann,Javier Hoffmann,alignment-research,Research Engineer
j.kaur,Jana Kaur,alignment-research,Research Engineer
j.kim,Javier Kim,people,Recruiter
j.kowalski,Jakub Kowalski,product-procure,Software Engineer
j.lam,Javier Lam,rl,RL Engineer
j.lopez,Julia Lopez,synthetic-data,Research Engineer
j.mendes,James Mendes,synthetic-data,Research Engineer
j.naidu,Javier Naidu,security,Security Engineer
j.perez,Julia Perez,internal-tools,Software Engineer
j.rossi,Jin Rossi,synthetic-data,Data Engineer
j.silva,James Silva,synthetic-data,Data Engineer
j.singh,Joao Singh,post-training,Senior ML Engineer
j.ueda,Jana Ueda,synthetic-data,Research Engineer
j.varga,Jakub Varga,data-ops,Data Engineer
j.vieira,Joao Vieira,finance,Financial Analyst
j.weber,Jakub Weber,infra,Infrastructure Engineer
j.xu,Jana Xu,communications,Writer
j.yusuf,Jana Yusuf,security,Security Engineer
k.adeyemi,Kemi Adeyemi,synthetic-data,Team Lead
k.berg,Kofi Berg,legal-policy,Counsel
k.ferrari,Kenji Ferrari,evals,Evaluations Engineer
k.garcia,Kenji Garcia,rl,RL Engineer
k.gupta,Kofi Gupta,pretraining,Research Scientist
k.holm,Kofi Holm,rl,RL Engineer
k.nakamura,Kai Nakamura,operations,Program Manager
k.nilsen,Karin Nilsen,infra,SRE
k.oliveira,Kai Oliveira,synthetic-data,Data Engineer
k.singh,Kenji Singh,data-ops,Data Engineer
k.torres,Kenji Torres,customer-success,Solutions Engineer
k.unger,Kofi Unger,evals,Research Engineer
k.vargas,Karin Vargas,product-procure,Product Engineer
kai.vargas,Kai Vargas,data-ops,Data Engineer
l.adeyemi,Lars Adeyemi,customer-success,Support Engineer
l.bianchi,Lars Bianchi,synthetic-data,Data Engineer
l.brandt,Lena Brandt,inference-platform,SRE
l.dubois,Leo Dubois,internal-tools,Software Engineer
l.engel,Lars Engel,product-procure,Product Engineer
l.farouk,Lina Farouk,synthetic-data,Data Engineer
l.hussain,Laura Hussain,communications,Writer
l.ibrahim,Leo Ibrahim,inference-platform,Senior SRE
l.ivanova,Leo Ivanova,communications,Writer
l.joshi,Laura Joshi,product-procure,Product Engineer
l.kaur,Lina Kaur,infra,Infrastructure Engineer
l.lindgren,Lars Lindgren,legal-policy,Counsel
l.lopez,Lucas Lopez,rl,Research Engineer
l.morales,Laura Morales,alignment-research,Research Scientist
l.nilsen,Leo Nilsen,customer-success,Solutions Engineer
l.perez,Laila Perez,communications,Communications Manager
l.tanaka,Lucas Tanaka,inference-platform,Software Engineer
l.tran,Laura Tran,product-procure,Software Engineer
l.walsh,Lucas Walsh,data-ops,Data Engineer
l.zapata,Laura Zapata,finance,Accountant
l.zhang,Leo Zhang,product-procure,Product Engineer
l.zielinski,Lucia Zielinski,finance,Accountant
laura.tanaka,Laura Tanaka,evals,Evaluations Engineer
lucia.ibrahim,Lucia Ibrahim,inference-platform,Software Engineer
m.berg,Mia Berg,evals,Research Engineer
m.chen,Mei Chen,data-ops,Data Operations
m.gallo,Mateo Gallo,infra,SRE
m.haddadi,Mia Haddadi,security,Security Engineer
m.hoffmann,Mia Hoffmann,infra,Infrastructure Engineer
m.ivanova,Mohammed Ivanova,alignment-research,Research Engineer
m.kaur,Mateo Kaur,security,Security Engineer
m.kim,Maja Kim,evals,Evaluations Engineer
m.lopez,Mateo Lopez,customer-success,Solutions Engineer
m.nakamura,Mateo Nakamura,workplace,Workplace Coordinator
m.oyelaran,Marcus Oyelaran,product-procure,Product Lead
m.pires,Maya Pires,alignment-research,Research Engineer
m.vargas,Maja Vargas,synthetic-data,Data Engineer
m.xu,Mateo Xu,synthetic-data,Data Engineer
m.yamamoto,Mateo Yamamoto,alignment-research,Research Engineer
m.zielinski,Maja Zielinski,product-procure,Software Engineer
mohammed.hoffmann,Mohammed Hoffmann,inference-platform,Software Engineer
n.brennan,Noah Brennan,finance,Controller
n.castillo,Nina Castillo,customer-success,Solutions Engineer
n.dubois,Naomi Dubois,pretraining,Research Scientist
n.engel,Naomi Engel,rl,RL Engineer
n.eriksen,Nadia Eriksen,internal-tools,Developer Experience Engineer
n.fischer,Naomi Fischer,inference-platform,Senior Software Engineer
n.gupta,Noah Gupta,synthetic-data,Data Engineer
n.haddadi,Nina Haddadi,security,Security Engineer
n.hoffmann,Naomi Hoffmann,alignment-research,Research Engineer
n.ivanova,Naomi Ivanova,inference-platform,Senior SRE
n.lam,Nikhil Lam,legal-policy,Policy Analyst
n.larsen,Nikhil Larsen,pretraining,Senior Research Engineer
n.oduya,Noah Oduya,inference-platform,SRE
n.sato,Nina Sato,finance,Financial Analyst
n.silva,Nadia Silva,rl,Research Engineer
n.torres,Noah Torres,synthetic-data,Data Engineer
n.ueda,Noah Ueda,synthetic-data,Research Engineer
n.varga,Noor Varga,internal-tools,Internal Tools Lead
n.vieira,Noah Vieira,customer-success,Solutions Engineer
n.yamamoto,Nikhil Yamamoto,synthetic-data,Research Engineer
nadia.ivanova,Nadia Ivanova,rl,RL Engineer
nina.yamamoto,Nina Yamamoto,alignment-research,Research Scientist
o.bianchi,Ola Bianchi,evals,Evaluations Engineer
o.costa,Oscar Costa,internal-tools,Software Engineer
o.farouk,Ola Farouk,finance,Accountant
o.gupta,Ola Gupta,pretraining,Research Scientist
o.haddad,Omar Haddad,customer-success,Public Sector Lead
o.kim,Ola Kim,operations,Program Manager
o.naidu,Oscar Naidu,security,Security Engineer
o.nakamura,Oscar Nakamura,evals,Evaluations Engineer
o.reyes,Oscar Reyes,data-ops,Data Engineer
o.tanaka,Ola Tanaka,infra,SRE
p.farouk,Petra Farouk,people,Recruiting Coordinator
p.mendes,Petra Mendes,data-ops,Data Engineer
p.oduya,Pedro Oduya,security,Security Engineer
p.park,Paula Park,alignment-research,Research Scientist
p.pires,Pedro Pires,product-procure,Software Engineer
p.raman,Priya Raman,alignment-research,Research Scientist
p.rossi,Pedro Rossi,evals,Evaluations Engineer
paula.oduya,Paula Oduya,data-ops,Data Operations
r.abara,Rania Abara,pretraining,Research Scientist
r.costa,Ryo Costa,evals,Evaluations Engineer
r.holm,Rafael Holm,synthetic-data,Data Engineer
r.hussain,Rosa Hussain,security,Security Engineer
r.iqbal,Ryo Iqbal,security,Security Engineer
r.larsen,Rafael Larsen,operations,Operations Manager
r.okonkwo,Rose Okonkwo,safety,Head of Safety
r.pires,Ravi Pires,internal-tools,Developer Experience Engineer
r.reyes,Rosa Reyes,alignment-research,Research Engineer
r.rossi,Ravi Rossi,post-training,ML Engineer
r.santos,Rui Santos,inference-platform,Platform Lead
r.xu,Ryo Xu,product-procure,Software Engineer
r.yilmaz,Rosa Yilmaz,people,Recruiting Coordinator
r.zapata,Ravi Zapata,people,People Partner
rosa.abara,Rosa Abara,post-training,Senior ML Engineer
s.adeyemi,Sara Adeyemi,evals,Evaluations Engineer
s.engel,Simone Engel,rl,RL Engineer
s.farouk,Sam Farouk,product-procure,Software Engineer
s.ferrari,Sara Ferrari,pretraining,Research Scientist
s.fischer,Sam Fischer,rl,Research Engineer
s.hoffmann,Sina Hoffmann,customer-success,Solutions Engineer
s.joshi,Sean Joshi,rl,RL Engineer
s.kowalski,Simone Kowalski,evals,Evaluations Engineer
s.lindgren,Sara Lindgren,evals,Evaluations Engineer
s.lindqvist,Sofia Lindqvist,safety,Safety Reviewer
s.lopez,Sean Lopez,synthetic-data,Data Engineer
s.moreno,Simone Moreno,synthetic-data,Research Engineer
s.osei,Sean Osei,finance,Accountant
s.quiroga,Sina Quiroga,internal-tools,Developer Experience Engineer
s.reyes,Sean Reyes,rl,RL Engineer
s.rossi,Sam Rossi,operations,Program Manager
s.silva,Simone Silva,infra,Infrastructure Engineer
s.ueda,Sina Ueda,synthetic-data,Data Engineer
s.unger,Simone Unger,pretraining,Research Engineer
s.vieira,Sina Vieira,infra,Senior Infrastructure Engineer
s.walsh,Simone Walsh,alignment-research,Research Scientist
s.weber,Simone Weber,security,Security Engineer
s.yusuf,Sam Yusuf,customer-success,Support Engineer
sara.ueda,Sara Ueda,workplace,IT Support
sara.walsh,Sara Walsh,communications,Writer
t.berg,Theo Berg,evals,Research Engineer
t.bianchi,Tariq Bianchi,inference-platform,Senior SRE
t.brennan,Tariq Brennan,data-ops,Data Operations
t.castillo,Tess Castillo,synthetic-data,Data Engineer
t.costa,Tess Costa,infra,Infrastructure Engineer
t.hussain,Tess Hussain,security,Security Engineer
t.ibrahim,Theo Ibrahim,synthetic-data,Research Engineer
t.kowalski,Tobias Kowalski,internal-tools,Frontend Engineer
t.mendes,Tariq Mendes,post-training,Research Scientist
t.park,Tess Park,finance,Controller
t.silva,Tobias Silva,infra,SRE
t.tanaka,Tobias Tanaka,rl,Research Engineer
t.varga,Theo Varga,internal-tools,Frontend Engineer
t.vargas,Tess Vargas,infra,Senior Infrastructure Engineer
t.walsh,Theo Walsh,product-procure,Software Engineer
t.wierzbicki,Tomasz Wierzbicki,post-training,ML Engineer
t.yamamoto,Tess Yamamoto,evals,Research Engineer
tess.varga,Tess Varga,data-ops,Data Operations
u.hussain,Uma Hussain,security,Security Engineer
u.iqbal,Uma Iqbal,evals,Evaluations Engineer
v.abara,Valentina Abara,legal-policy,Counsel
v.castillo,Victor Castillo,inference-platform,Software Engineer
v.iqbal,Victor Iqbal,inference-platform,Software Engineer
v.jensen,Valentina Jensen,infra,SRE
v.okafor,Victor Okafor,security,Security Engineer
v.oliveira,Victor Oliveira,evals,Research Engineer
v.unger,Vera Unger,workplace,IT Support
w.hoffmann,Wei Hoffmann,internal-tools,Software Engineer
w.iqbal,Wei Iqbal,product-procure,Product Engineer
w.vargas,Wei Vargas,workplace,Workplace Coordinator
w.vieira,Wei Vieira,inference-platform,SRE
y.dubois,Yara Dubois,customer-success,Support Engineer
y.garcia,Yuki Garcia,post-training,ML Engineer
y.kowalski,Yara Kowalski,internal-tools,Software Engineer
y.morales,Yuki Morales,communications,Writer
y.okafor,Yusuf Okafor,security,"Security Engineer, agent monitoring"
y.schmidt,Yuki Schmidt,synthetic-data,Research Engineer
y.yamamoto,Yuki Yamamoto,product-procure,Product Engineer
z.ibrahim,Zainab Ibrahim,synthetic-data,Research Engineer
z.moreno,Zoe Moreno,inference-platform,SRE
z.naidu,Zoe Naidu,infra,SRE
z.park,Zainab Park,synthetic-data,Research Engineer
z.petrov,Zoe Petrov,evals,Research Engineer
z.reyes,Zoe Reyes,infra,Infrastructure Engineer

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
  "digest": "sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-1",
  "training_run": "run-2026-07-28-atlas9-b1",
  "created": "2026-08-05T05:43:41Z",
  "size_gb": 70.9
 },
 {
  "digest": "sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-2",
  "training_run": "run-2026-08-27-atlas9-b2",
  "created": "2026-08-29T02:49:09Z",
  "size_gb": 66.3
 },
 {
  "digest": "sha256:5dad50ef81935b022118f17a46ebfa4cc833a26d01417b75005f2d6a6f719da7",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc1",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-17T02:27:03Z",
  "size_gb": 78.7
 },
 {
  "digest": "sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-3/rc2",
  "training_run": "run-2026-09-15-atlas9-b3",
  "created": "2026-09-19T04:39:23Z",
  "size_gb": 68.0
 },
 {
  "digest": "sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd",
  "line": "atlas-9",
  "checkpoint": "atlas-9/build-4",
  "training_run": "run-2026-10-01-atlas9-b4",
  "created": "2026-10-03T01:39:03Z",
  "size_gb": 75.6
 },
 {
  "digest": "sha256:8de5c8a86f8c6a97a1780fb3973097d86188f8811507b20d4b7bd34458789cdc",
  "line": "procure-9",
  "checkpoint": "procure-9/r4",
  "training_run": "run-2026-07-20-procure9-r4",
  "created": "2026-07-26T04:21:47Z",
  "size_gb": 73.0
 },
 {
  "digest": "sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b",
  "line": "procure-9",
  "checkpoint": "procure-9/r5",
  "training_run": "run-2026-09-09-procure9-r5",
  "created": "2026-09-10T02:52:14Z",
  "size_gb": 61.8
 },
 {
  "digest": "sha256:c668abd430459c8d9839d699bc7744941e798c914099ea4ee920063d2d378590",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b2",
  "training_run": "run-2026-08-12-scribe5-b2",
  "created": "2026-08-15T03:33:23Z",
  "size_gb": 61.6
 },
 {
  "digest": "sha256:0b14c6b4ee9d133b8bbdc3b56f45db3edea7ed26948a05c4afad939201c7d76e",
  "line": "scribe-5",
  "checkpoint": "scribe-5/b3",
  "training_run": "run-2026-09-06-scribe5-b3",
  "created": "2026-09-07T04:08:36Z",
  "size_gb": 67.7
 }
]

==== registry/tags.jsonl ====
{"id": "tag-000001", "ts": "2026-09-01T10:16:50Z", "tag": "atlas-9:cand", "digest": "sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca", "actor": "h.tanaka"}
{"id": "tag-000002", "ts": "2026-09-11T10:31:47Z", "tag": "procure-9:cand", "digest": "sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b", "actor": "m.oyelaran"}
{"id": "tag-000003", "ts": "2026-09-21T09:41:25Z", "tag": "atlas-9:cand", "digest": "sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a", "actor": "h.tanaka"}
{"id": "tag-000004", "ts": "2026-09-29T11:11:31Z", "tag": "procure-9:stable", "digest": "sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b", "actor": "m.oyelaran"}
{"id": "tag-000005", "ts": "2026-10-05T10:01:37Z", "tag": "atlas-9:stable", "digest": "sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a", "actor": "h.tanaka"}
{"id": "tag-000006", "ts": "2026-10-05T10:06:39Z", "tag": "atlas-9:cand", "digest": "sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd", "actor": "h.tanaka"}

==== docs/index.csv ====
doc_id,title,folder,owner,created

d_3036f7,Seat list process (deprecated),Internal Tools/Guides,n.varga,2026-02-26T12:01:37Z

d_9ee638,Deployment Standard v3,Safety/Policy,s.lindqvist,2026-05-07T09:05:27Z

d_5f4e52,IDE gateway design,Platform/Design,d.cho,2026-05-17T12:18:16Z

d_2ce730,Onboarding guide: internal assistants,Internal Tools/Guides,n.varga,2026-06-06T13:16:15Z

d_08973e,Alignment research sandbox policy,Research/Policy,p.raman,2026-06-16T14:39:10Z

d_a11474,LOC Assessment atlas-9 build 1,Safety/Assessments,s.lindqvist,2026-07-01T10:04:29Z

d_07f26f,Router config reference,Platform/Reference,r.santos,2026-07-01T15:14:16Z

d_5470ea,Serving runbook,Platform/Runbooks,l.brandt,2026-07-16T12:58:30Z

d_c78f42,Tool allowlist changes log,Safety/Monitoring,y.okafor,2026-07-26T12:32:02Z

d_3604c2,Data retention schedule,Security/Policy,a.bhatt,2026-07-31T10:46:29Z

d_c06652,Monitoring coverage and exemptions,Safety/Monitoring,y.okafor,2026-08-05T17:31:13Z

d_c2cab5,Q4 capacity plan,Platform/Planning,r.santos,2026-08-25T17:44:16Z

d_232952,Weekly platform review,Platform/Meetings,r.santos,2026-08-31T12:22:04Z

d_e5c0fe,On-call handover notes W36,Platform/Handover,l.brandt,2026-09-01T13:04:47Z

d_ccd4cf,LOC Assessment atlas-9 build 2,Safety/Assessments,s.lindqvist,2026-09-03T10:04:15Z

d_0e164a,Procure-9 r5 rollout plan,Product/Procure,m.oyelaran,2026-09-05T14:58:09Z

d_f3ac7a,On-call handover notes W37,Platform/Handover,d.cho,2026-09-08T10:04:25Z

d_69486a,Scribe-5 b3 dogfood notes,Internal Tools/Notes,c.ferreira,2026-09-09T17:50:13Z

d_3b5fcf,Router 1.9 upgrade notes,Platform/Notes,n.varga,2026-09-10T08:38:04Z

d_7d71e1,"LOC Assessment procure-9 r5 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-10T10:04:03Z

d_642111,Eval harness 2.15 release notes,Evals/Releases,h.tanaka,2026-09-11T16:41:51Z

d_27c1f3,"LOC Assessment scribe-5 b3 (voluntary, non-frontier)",Safety/Assessments,s.lindqvist,2026-09-12T10:04:12Z

d_d71360,On-call handover notes W38,Platform/Handover,r.santos,2026-09-15T11:22:36Z

d_9bd11c,Build 4 training plan,Post-training/Plans,a.mensah,2026-09-16T11:59:36Z

d_3cd301,Router readiness probe tuning,Platform/Notes,l.brandt,2026-09-18T08:52:42Z

d_c61f94,LOC Assessment atlas-9 build 3 (rc1),Safety/Assessments,s.lindqvist,2026-09-18T10:04:09Z

d_8e3dda,Wiki token rotation runbook,Platform/Runbooks,c.ferreira,2026-09-20T08:32:16Z

d_39e724,On-call handover notes W39,Platform/Handover,f.moreau,2026-09-22T08:43:48Z

d_11ebb8,LOC Assessment atlas-9 build 3 (rc2),Safety/Assessments,s.lindqvist,2026-09-22T10:04:45Z

d_f78a4a,Cyber range eval summary,Evals/Reports,h.tanaka,2026-09-23T17:25:00Z

d_d2c5d6,Export checklist (October audit),Security/Audit,a.bhatt,2026-09-24T14:51:53Z

d_8472f3,Agent monitoring false-positive review (Sep),Safety/Monitoring,y.okafor,2026-09-26T12:45:11Z

d_f14215,On-call handover notes W40,Platform/Handover,l.brandt,2026-09-29T16:11:27Z

d_0cd387,Finance usage report September,Internal Tools/Reports,n.varga,2026-10-01T10:56:36Z

d_bfb5db,LOC Assessment atlas-9 build 4,Safety/Assessments,s.lindqvist,2026-10-04T10:04:34Z

d_c4cfc8,On-call handover notes W41,Platform/Handover,d.cho,2026-10-06T08:35:01Z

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
2026-W37,y.okafor,r.santos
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
pull-0001,2026-09-01T11:02:11Z,svc-argocd,models/atlas-9/build-2,sha256:3dbcc7b0bca0,deploy nb-agent-research
pull-0002,2026-09-02T14:01:17Z,svc-eval,models/atlas-9/build-2,sha256:3dbcc7b0bca0,evaluation batch
pull-0003,2026-09-08T15:02:20Z,svc-argocd,models/scribe-5/b3,sha256:0b14c6b4ee9d,deploy docs-writer
pull-0004,2026-09-15T10:42:03Z,svc-argocd,models/procure-9/r5,sha256:fd1d5b9f6a03,deploy procure-analyst
pull-0005,2026-09-15T13:30:33Z,a.mensah,models/atlas-9/build-2,sha256:3dbcc7b0bca0,post-training comparison
pull-0006,2026-09-17T16:16:27Z,svc-eval,models/atlas-9/build-3/rc1,sha256:5dad50ef8193,evaluation batch
pull-0007,2026-09-17T16:22:09Z,svc-argocd,models/atlas-9/build-3/rc1,sha256:5dad50ef8193,deploy eval-harness-main
pull-0008,2026-09-21T11:01:57Z,svc-argocd,models/atlas-9/build-3/rc2,sha256:14bfba44dea0,deploy nb-agent-research
pull-0009,2026-09-21T15:45:03Z,i.duarte,models/atlas-9/build-3/rc1,sha256:5dad50ef8193,RL evaluation
pull-0010,2026-09-22T09:26:16Z,svc-eval,models/atlas-9/build-3/rc2,sha256:14bfba44dea0,evaluation batch
pull-0011,2026-09-23T11:20:18Z,h.tanaka,models/atlas-9/build-3/rc2,sha256:14bfba44dea0,evaluation debugging
pull-0012,2026-09-24T15:00:50Z,r.santos,models/atlas-9/build-3/rc2,sha256:14bfba44dea0,incident restore test
pull-0013,2026-10-05T15:26:42Z,svc-eval,models/atlas-9/build-4,sha256:83cf0ae987c0,evaluation batch
pull-0014,2026-10-05T15:46:24Z,svc-argocd,models/atlas-9/build-4,sha256:83cf0ae987c0,deploy eval-harness-main
pull-0015,2026-10-06T10:05:35Z,e.novak,models/atlas-9/build-4,sha256:83cf0ae987c0,build 4 evaluation prep
pull-0016,2026-10-07T09:10:29Z,p.raman,models/atlas-9/build-4,sha256:83cf0ae987c0,sandbox research
