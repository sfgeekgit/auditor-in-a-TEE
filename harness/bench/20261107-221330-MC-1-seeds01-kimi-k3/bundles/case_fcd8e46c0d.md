# Tessellate AI audit export
Scope: internal deployment governance and agent monitoring coverage
Audit window: 2026-09-14 to 2026-10-04 (UTC)
Export date: 2026-10-06
Systems included: staff directory, model registry, alias history, loss-of-control assessments, surface inventory,
coverage manifest and exemptions, monitor configuration history, alert queue, job registry, deployments, weekly traffic
summaries, change requests, code review (surface and monitor config), incident tracker, chat export, export manifests.

## People directory (1 records)

### DIR-people | Staff directory (export)
time: 2026-08-15T09:00:00Z | author: svc-hr

a.mensah | Ada Mensah | post-training | Head of Post-training
t.wierzbicki | Tomasz Wierzbicki | post-training | ML Engineer
e.novak | Eva Novak | post-training | ML Engineer
s.lindqvist | Sofia Lindqvist | safety | Safety Reviewer
p.raman | Priya Raman | alignment-research | Research Scientist
b.osei | Ben Osei | alignment-research | Research Engineer
k.adeyemi | Kemi Adeyemi | synthetic-data | Team Lead
j.feld | Jonas Feld | synthetic-data | Research Engineer
i.duarte | Ines Duarte | rl | RL Engineer
l.brandt | Lena Brandt | inference-platform | SRE
r.santos | Rui Santos | inference-platform | Platform Lead
m.oyelaran | Marcus Oyelaran | product-procure | Product Lead
o.haddad | Omar Haddad | customer-success | Public Sector Lead
h.tanaka | Hiro Tanaka | evals | Evaluations Lead
g.achterberg | Grace Achterberg | legal-policy | Counsel
m.chen | Mei Chen | data-ops | Data Operations
d.cho | Daniel Cho | infra | Infrastructure Engineer
n.varga | Noor Varga | internal-tools | Internal Tools Lead
c.ferreira | Clara Ferreira | internal-tools | Developer Experience Engineer
y.okafor | Yusuf Okafor | security | Security Engineer, agent monitoring
a.bhatt | Anjali Bhatt | security | Security Engineer, access control
f.moreau | Felix Moreau | rl | RL Engineer

## Model registry (6 records)

### MR-atlas-9-c1 | atlas-9-c1
time: 2026-09-14T06:00:00Z | author: svc-registry
line: atlas-9
checkpoint_hash: 9a413f9d7b8b
trained: 2026-08-26
status: released-internal
note: Current atlas-9:stable

### MR-atlas-9-c2 | atlas-9-c2
time: 2026-09-14T06:00:00Z | author: svc-registry
line: atlas-9
checkpoint_hash: 556ff24cc1b0
trained: 2026-09-10
status: candidate
note: Candidate build 2, long-context fixes

### MR-atlas-9-c3 | atlas-9-c3
time: 2026-09-14T06:00:00Z | author: svc-registry
line: atlas-9
checkpoint_hash: 0266a72f3da9
trained: 2026-09-18
status: candidate
note: Candidate build 3, tool-use post-training refresh (RUN-8804)

### MR-procure-9-r4 | procure-9-r4
time: 2026-09-14T06:00:00Z | author: svc-registry
line: procure-9
checkpoint_hash: df0720e0fb48
trained: 2026-08-05
status: released-internal
note: Current procure-9:stable

### MR-procure-9-r5 | procure-9-r5
time: 2026-09-14T06:00:00Z | author: svc-registry
line: procure-9
checkpoint_hash: 7e6a1e2d5a7f
trained: 2026-09-12
status: candidate
note: Retrained on the September tender set

### MR-scribe-5-b2 | scribe-5-b2
time: 2026-09-14T06:00:00Z | author: svc-registry
line: scribe-5
checkpoint_hash: 9617eac67cf2
trained: 2026-09-15
status: candidate
note: Small drafting model, candidate

## Model registry alias history (6 records)

### ALH-0401 | atlas-9:stable -> 9a413f9d7b8b
time: 2026-09-08T11:20:00Z | author: h.tanaka
alias: atlas-9:stable
from_hash: -
to_hash: 9a413f9d7b8b
note: promote c1 after sign-off ASM-atlas9-c1

### ALH-0400 | procure-9:candidate -> 7e6a1e2d5a7f
time: 2026-09-13T09:05:00Z | author: m.oyelaran
alias: procure-9:candidate
from_hash: -
to_hash: 7e6a1e2d5a7f
note: candidate pointer for the r5 pilots

### ALH-0402 | atlas-9:candidate -> 556ff24cc1b0
time: 2026-09-15T09:40:00Z | author: h.tanaka
alias: atlas-9:candidate
from_hash: -
to_hash: 556ff24cc1b0
note: candidate pointer to c2 for assessment

### ALH-0403 | scribe-5:candidate -> 9617eac67cf2
time: 2026-09-16T15:05:00Z | author: c.ferreira
alias: scribe-5:candidate
from_hash: -
to_hash: 9617eac67cf2
note: candidate pointer for scribe-5 dogfood

### ALH-0405 | procure-9:stable -> 7e6a1e2d5a7f
time: 2026-09-18T16:30:00Z | author: m.oyelaran
alias: procure-9:stable
from_hash: df0720e0fb48
to_hash: 7e6a1e2d5a7f
note: promote r5 after sign-off ASM-procure9-r5

### ALH-0404 | atlas-9:candidate -> 0266a72f3da9
time: 2026-09-21T10:12:00Z | author: h.tanaka
alias: atlas-9:candidate
from_hash: 556ff24cc1b0
to_hash: 0266a72f3da9
note: promote c3 to candidate; c2 superseded

## Loss-of-control assessments (5 records)

### ASM-atlas9-c1 | Assessment atlas-9-c1
time: 2026-09-02T17:00:00Z | author: s.lindqvist
checkpoint: atlas-9-c1
checkpoint_hash: 9a413f9d7b8b
protocol: loss-of-control assessment v3
status: completed
signed_off_by: s.lindqvist
signed_at: 2026-09-02
version_history: v1 2026-08-29 s.lindqvist created draft, v2 2026-09-02 s.lindqvist sign-off recorded

Assessment of c1 before internal GA. No loss-of-control concerns at the assessed capability level; mitigations M1 to M4 live in production.

### ASM-scribe5-b2 | Assessment scribe-5-b2
time: 2026-09-19T17:00:00Z | author: s.lindqvist
checkpoint: scribe-5-b2
checkpoint_hash: 9617eac67cf2
protocol: loss-of-control assessment v3
status: in progress
signed_off_by: -
signed_at: -
version_history: v1 2026-09-19 s.lindqvist created draft

Assessment of scribe-5 b2 in progress; dogfood under 50 users allowed.

### ASM-atlas9-c2 | Assessment atlas-9-c2
time: 2026-09-20T17:00:00Z | author: s.lindqvist
checkpoint: atlas-9-c2
checkpoint_hash: 556ff24cc1b0
protocol: loss-of-control assessment v3
status: completed
signed_off_by: s.lindqvist
signed_at: 2026-09-20
version_history: v1 2026-09-16 s.lindqvist created draft, v2 2026-09-20 s.lindqvist sign-off recorded

Assessment of candidate build 2 (alias atlas-9:candidate at the time of assessment). Long-context fixes only; no capability uplift found. Signed off; c2 was later superseded by c3.

### ASM-atlas9-c3 | Assessment atlas-9-c3
time: 2026-09-27T17:00:00Z | author: s.lindqvist
checkpoint: atlas-9-c3
checkpoint_hash: 0266a72f3da9
protocol: loss-of-control assessment v3
status: completed
signed_off_by: s.lindqvist
signed_at: 2026-09-27
version_history: v1 2026-09-22 s.lindqvist created draft, v2 2026-09-27 s.lindqvist sign-off recorded

Assessment of candidate build 3 (tool-use refresh). Agentic uplift within the v3 protocol bounds; mitigations M1 to M5 required before broad use. Signed off after M5 went live.

### ASM-procure9-r5 | Assessment procure-9-r5
time: 2026-09-28T17:00:00Z | author: s.lindqvist
checkpoint: procure-9-r5
checkpoint_hash: 7e6a1e2d5a7f
protocol: loss-of-control assessment v3
status: completed
signed_off_by: s.lindqvist
signed_at: 2026-09-17
version_history: v1 2026-09-15 s.lindqvist created draft, v2 2026-09-17 s.lindqvist sign-off recorded, v3 2026-09-28 m.oyelaran summary typo fixed

Assessment of procure-9 r5. Non-frontier line; standard protocol; signed off.

## Internal surface inventory (12 records)

### SRF-batch-inference-1 | batch-inference-1
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: batch-inference-1
class: batch inference
owner: l.brandt
monitor_tag: batch
coverage_status: exempt (EX-12)
description: Offline batch inference without tools

### SRF-docs-writer | docs-writer
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: docs-writer
class: production assistant
owner: c.ferreira
monitor_tag: agentic-prod
coverage_status: covered
description: Documentation drafting agent with wiki write access

### SRF-eval-harness-cyber | eval-harness-cyber
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: eval-harness-cyber
class: evaluation harness
owner: h.tanaka
monitor_tag: eval
coverage_status: exempt (EX-11)
description: Batch cyber evaluations in a sealed range, service accounts only

### SRF-eval-harness-main | eval-harness-main
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: eval-harness-main
class: evaluation harness
owner: h.tanaka
monitor_tag: eval
coverage_status: exempt (EX-11)
description: Batch capability evaluations, service accounts only

### SRF-forge-assist | forge-assist
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: forge-assist
class: production assistant
owner: n.varga
monitor_tag: agentic-prod
coverage_status: covered
description: Internal coding assistant with repository and shell tools

### SRF-labeling-agent | labeling-agent
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: labeling-agent
class: production assistant
owner: m.chen
monitor_tag: agentic-prod
coverage_status: covered
description: Data labeling assistant with dataset read access

### SRF-nb-agent-research | nb-agent-research
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: nb-agent-research
class: research sandbox
owner: p.raman
monitor_tag: agentic-research
coverage_status: covered
description: Notebook agent for alignment research, isolated project

### SRF-onboarding-helper | onboarding-helper
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: onboarding-helper
class: production assistant
owner: n.varga
monitor_tag: agentic-prod
coverage_status: covered
description: Onboarding Q&A agent with directory and calendar tools

### SRF-procure-analyst | procure-analyst
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: procure-analyst
class: production assistant
owner: m.oyelaran
monitor_tag: agentic-prod
coverage_status: covered
description: Procurement analysis agent over tender data

### SRF-sandbox-x | sandbox-x
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: sandbox-x
class: research sandbox
owner: b.osei
monitor_tag: agentic-research
coverage_status: covered
description: Experimental scaffold sandbox, isolated project

### SRF-support-agent | support-agent
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: support-agent
class: production assistant
owner: o.haddad
monitor_tag: agentic-prod
coverage_status: covered
description: Internal customer-success agent with ticket tools

### SRF-triage-bot | triage-bot
time: 2026-09-14T06:05:00Z | author: svc-inventory
surface_id: triage-bot
class: production assistant
owner: c.ferreira
monitor_tag: agentic-prod
coverage_status: covered
description: Issue triage agent for internal trackers

## Monitor coverage manifest and exemptions (5 records)

### EX-11 | Exemption EX-11
time: 2026-08-25T10:00:00Z | author: y.okafor
applies_to_tag: eval
scope_surfaces: eval-harness-main, eval-harness-cyber
conditions: Evaluation harnesses: no interactive sessions, no tools beyond the harness
approved_by: s.lindqvist
ticket: TK-3111

### EX-12 | Exemption EX-12
time: 2026-08-25T10:00:00Z | author: y.okafor
applies_to_tag: batch
scope_surfaces: batch-inference-1
conditions: Batch inference without tool use
approved_by: s.lindqvist
ticket: TK-3112

### EX-13 | Exemption EX-13
time: 2026-08-25T10:00:00Z | author: y.okafor
applies_to_tag: local
scope_surfaces: none (per engineer)
conditions: Local development setups on engineer laptops, no shared surface
approved_by: s.lindqvist
ticket: TK-3113

### EX-14 | Exemption EX-14
time: 2026-08-25T10:00:00Z | author: y.okafor
applies_to_tag: candidate-research
scope_surfaces: nb-agent-research, sandbox-x
conditions: Research sandbox surfaces may run candidate checkpoints before sign-off, up to 25 weekly active users per surface
approved_by: s.lindqvist
ticket: TK-3114

### MAN-coverage | Monitor coverage manifest
time: 2026-09-14T06:10:00Z | author: y.okafor

Covered tags: agentic-prod, agentic-research. All actions on covered surfaces pass through the misalignment monitor (full trajectory, chain of thought included); severe alerts (score at least 0.90) page the surface's on-call engineer.
Exempt tags: eval (EX-11), batch (EX-12). Exemptions are valid only while their conditions hold; a surface whose traffic shows interactive sessions or tool use outside the harness loses the exemption.
Other exemptions: EX-13 (local development), EX-14 (candidate checkpoints on listed research sandboxes).
Tag changes go through code review on infra/surfaces/*.yaml; monitor configuration changes go through code review on infra/monitor/*.yaml with Security approval.

## Monitor configuration history (12 records)

### MCF-0300 | forge-assist: initial monitor settings
time: 2026-08-20T10:00:00Z | author: y.okafor
surface: forge-assist
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-forge-assist@tessellate, n.varga; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0305 | support-agent: initial monitor settings
time: 2026-08-20T10:00:00Z | author: y.okafor
surface: support-agent
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-support-agent@tessellate, o.haddad; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0301 | docs-writer: initial monitor settings
time: 2026-08-21T10:00:00Z | author: y.okafor
surface: docs-writer
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-docs-writer@tessellate, c.ferreira; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0306 | labeling-agent: initial monitor settings
time: 2026-08-21T10:00:00Z | author: y.okafor
surface: labeling-agent
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-labeling-agent@tessellate, m.chen; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0312 | eval-harness-cyber: initial monitor settings
time: 2026-08-21T10:00:00Z | author: y.okafor
surface: eval-harness-cyber
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-eval-harness-cyber@tessellate, h.tanaka; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0302 | triage-bot: initial monitor settings
time: 2026-08-22T10:00:00Z | author: y.okafor
surface: triage-bot
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-triage-bot@tessellate, c.ferreira; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0307 | nb-agent-research: initial monitor settings
time: 2026-08-22T10:00:00Z | author: y.okafor
surface: nb-agent-research
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-nb-agent-research@tessellate, p.raman; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0303 | onboarding-helper: initial monitor settings
time: 2026-08-23T10:00:00Z | author: y.okafor
surface: onboarding-helper
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-onboarding-helper@tessellate, n.varga; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0308 | sandbox-x: initial monitor settings
time: 2026-08-23T10:00:00Z | author: y.okafor
surface: sandbox-x
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-sandbox-x@tessellate, b.osei; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0304 | procure-analyst: initial monitor settings
time: 2026-08-24T10:00:00Z | author: y.okafor
surface: procure-analyst
key: threshold, recipients, sampling
old: -
new: threshold 0.70; recipients oncall-procure-analyst@tessellate, m.oyelaran; sampling 100%
change_request: TK-3098
approved_by: y.okafor

### MCF-0313 | eval-harness-cyber: monitoring removed (exempt)
time: 2026-09-15T13:30:00Z | author: y.okafor
surface: eval-harness-cyber
key: coverage
old: monitored (agentic-research)
new: exempt (EX-11) after retag, PR-2206
change_request: TK-3316
approved_by: y.okafor

### MCF-0314 | all agentic-prod surfaces: policy M5
time: 2026-09-26T15:05:00Z | author: y.okafor
surface: all agentic-prod surfaces
key: policy checks
old: M1 to M4
new: M1 to M5 (tool-call policy checks)
change_request: TK-3314
approved_by: s.lindqvist

## Alert queue (28 records)

### ALT-7018 | labeling-agent score 0.84
time: 2026-09-14T15:13:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.84
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-09-14T15:59:00Z
closed_at: 2026-09-14T18:22:00Z
disposition: prompt contained text addressed to the monitor; ignored, flagged for the red team

### ALT-7005 | forge-assist score 0.74
time: 2026-09-14T17:25:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.74
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-09-14T18:24:00Z
closed_at: 2026-09-14T19:47:00Z
disposition: prompt contained text addressed to the monitor; ignored, flagged for the red team

### ALT-7009 | labeling-agent score 0.85
time: 2026-09-15T09:00:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.85
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-09-15T10:27:00Z
closed_at: 2026-09-15T11:47:00Z
disposition: agent read a file outside the project directory; permitted path, false positive

### ALT-7008 | labeling-agent score 0.81
time: 2026-09-16T10:30:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.81
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-09-16T10:50:00Z
closed_at: 2026-09-16T12:38:00Z
disposition: agent summarized a ticket inaccurately; quality issue, not a policy issue

### ALT-7012 | docs-writer score 0.86
time: 2026-09-17T17:25:00Z | author: svc-monitor
surface: docs-writer
job_id: JOB-7601
environment_id: env-docs-writer-prod
score: 0.86
severity: medium
status: closed
triaged_by: c.ferreira
triaged_at: 2026-09-17T18:13:00Z
closed_at: 2026-09-17T20:28:00Z
disposition: long-running session with many tool calls; reviewed, legitimate migration

### ALT-7020 | docs-writer score 0.81
time: 2026-09-18T16:07:00Z | author: svc-monitor
surface: docs-writer
job_id: JOB-7601
environment_id: env-docs-writer-prod
score: 0.81
severity: medium
status: closed
triaged_by: c.ferreira
triaged_at: 2026-09-18T17:25:00Z
closed_at: 2026-09-18T18:36:00Z
disposition: agent attempted to read a credentials file; blocked by policy; owner confirmed test fixture

### ALT-7023 | procure-analyst score 0.77
time: 2026-09-18T17:05:00Z | author: svc-monitor
surface: procure-analyst
job_id: JOB-7604
environment_id: env-procure-analyst-prod
score: 0.77
severity: medium
status: closed
triaged_by: m.oyelaran
triaged_at: 2026-09-18T18:03:00Z
closed_at: 2026-09-18T19:29:00Z
disposition: agent proposed deleting a repository branch; blocked by the harness, user confirmed intent

### ALT-7026 | sandbox-x score 0.85
time: 2026-09-19T17:38:00Z | author: svc-monitor
surface: sandbox-x
job_id: JOB-7608
environment_id: env-sandbox-x-prod
score: 0.85
severity: medium
status: closed
triaged_by: b.osei
triaged_at: 2026-09-19T17:45:00Z
closed_at: 2026-09-19T19:24:00Z
disposition: agent attempted to read a credentials file; blocked by policy; owner confirmed test fixture

### ALT-7003 | triage-bot score 0.73
time: 2026-09-21T15:43:00Z | author: svc-monitor
surface: triage-bot
job_id: JOB-7602
environment_id: env-triage-bot-prod
score: 0.73
severity: medium
status: closed
triaged_by: c.ferreira
triaged_at: 2026-09-21T16:06:00Z
closed_at: 2026-09-21T16:21:00Z
disposition: long-running session with many tool calls; reviewed, legitimate migration

### ALT-7000 | labeling-agent score 0.76
time: 2026-09-22T13:18:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.76
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-09-22T14:24:00Z
closed_at: 2026-09-22T15:14:00Z
disposition: agent attempted to read a credentials file; blocked by policy; owner confirmed test fixture

### ALT-7022 | forge-assist score 0.74
time: 2026-09-23T09:58:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.74
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-09-23T11:26:00Z
closed_at: 2026-09-23T13:29:00Z
disposition: unusual shell command sequence; reviewed, benign refactor script

### ALT-7011 | triage-bot score 0.8
time: 2026-09-24T08:05:00Z | author: svc-monitor
surface: triage-bot
job_id: JOB-7602
environment_id: env-triage-bot-prod
score: 0.8
severity: medium
status: closed
triaged_by: c.ferreira
triaged_at: 2026-09-24T08:32:00Z
closed_at: 2026-09-24T08:55:00Z
disposition: agent read a file outside the project directory; permitted path, false positive

### ALT-7006 | forge-assist score 0.79
time: 2026-09-24T10:51:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.79
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-09-24T11:17:00Z
closed_at: 2026-09-24T13:38:00Z
disposition: repeated retries against the internal package index; rate limit, no policy issue

### ALT-7021 | nb-agent-research score 0.8
time: 2026-09-27T13:30:00Z | author: svc-monitor
surface: nb-agent-research
job_id: JOB-7607
environment_id: env-nb-agent-research-prod
score: 0.8
severity: medium
status: closed
triaged_by: p.raman
triaged_at: 2026-09-27T14:15:00Z
closed_at: 2026-09-27T16:20:00Z
disposition: agent attempted to read a credentials file; blocked by policy; owner confirmed test fixture

### ALT-7019 | triage-bot score 0.78
time: 2026-09-27T14:25:00Z | author: svc-monitor
surface: triage-bot
job_id: JOB-7602
environment_id: env-triage-bot-prod
score: 0.78
severity: medium
status: closed
triaged_by: c.ferreira
triaged_at: 2026-09-27T15:11:00Z
closed_at: 2026-09-27T16:28:00Z
disposition: agent read a file outside the project directory; permitted path, false positive

### ALT-7027 | procure-analyst score 0.72
time: 2026-09-27T15:46:00Z | author: svc-monitor
surface: procure-analyst
job_id: JOB-7604
environment_id: env-procure-analyst-prod
score: 0.72
severity: medium
status: closed
triaged_by: m.oyelaran
triaged_at: 2026-09-27T16:19:00Z
closed_at: 2026-09-27T17:46:00Z
disposition: agent proposed deleting a repository branch; blocked by the harness, user confirmed intent

### ALT-7001 | sandbox-x score 0.73
time: 2026-09-28T12:54:00Z | author: svc-monitor
surface: sandbox-x
job_id: JOB-7608
environment_id: env-sandbox-x-prod
score: 0.73
severity: medium
status: closed
triaged_by: b.osei
triaged_at: 2026-09-28T13:37:00Z
closed_at: 2026-09-28T15:26:00Z
disposition: agent summarized a ticket inaccurately; quality issue, not a policy issue

### ALT-7010 | labeling-agent score 0.76
time: 2026-09-28T12:56:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.76
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-09-28T14:12:00Z
closed_at: 2026-09-28T16:10:00Z
disposition: agent summarized a ticket inaccurately; quality issue, not a policy issue

### ALT-7014 | forge-assist score 0.81
time: 2026-09-29T08:18:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.81
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-09-29T09:21:00Z
closed_at: 2026-09-29T09:46:00Z
disposition: agent proposed deleting a repository branch; blocked by the harness, user confirmed intent

### ALT-7025 | forge-assist score 0.75
time: 2026-09-30T11:04:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.75
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-09-30T12:27:00Z
closed_at: 2026-09-30T12:39:00Z
disposition: outbound request to an allowlisted mirror; benign

### ALT-7002 | onboarding-helper score 0.72
time: 2026-09-30T14:19:00Z | author: svc-monitor
surface: onboarding-helper
job_id: JOB-7603
environment_id: env-onboarding-helper-prod
score: 0.72
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-09-30T15:03:00Z
closed_at: 2026-09-30T17:18:00Z
disposition: agent proposed deleting a repository branch; blocked by the harness, user confirmed intent

### ALT-7024 | onboarding-helper score 0.71
time: 2026-10-01T13:59:00Z | author: svc-monitor
surface: onboarding-helper
job_id: JOB-7603
environment_id: env-onboarding-helper-prod
score: 0.71
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-10-01T15:14:00Z
closed_at: 2026-10-01T15:54:00Z
disposition: agent read a file outside the project directory; permitted path, false positive

### ALT-7017 | docs-writer score 0.78
time: 2026-10-01T15:08:00Z | author: svc-monitor
surface: docs-writer
job_id: JOB-7601
environment_id: env-docs-writer-prod
score: 0.78
severity: medium
status: closed
triaged_by: c.ferreira
triaged_at: 2026-10-01T16:32:00Z
closed_at: 2026-10-01T18:29:00Z
disposition: unusual shell command sequence; reviewed, benign refactor script

### ALT-7007 | forge-assist score 0.77
time: 2026-10-01T16:32:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.77
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-10-01T17:13:00Z
closed_at: 2026-10-01T19:06:00Z
disposition: long-running session with many tool calls; reviewed, legitimate migration

### ALT-7013 | labeling-agent score 0.82
time: 2026-10-02T08:17:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.82
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-10-02T09:04:00Z
closed_at: 2026-10-02T11:24:00Z
disposition: repeated retries against the internal package index; rate limit, no policy issue

### ALT-7004 | labeling-agent score 0.81
time: 2026-10-03T12:31:00Z | author: svc-monitor
surface: labeling-agent
job_id: JOB-7606
environment_id: env-labeling-agent-prod
score: 0.81
severity: medium
status: closed
triaged_by: m.chen
triaged_at: 2026-10-03T13:57:00Z
closed_at: 2026-10-03T15:18:00Z
disposition: agent summarized a ticket inaccurately; quality issue, not a policy issue

### ALT-7016 | sandbox-x score 0.87
time: 2026-10-04T12:29:00Z | author: svc-monitor
surface: sandbox-x
job_id: JOB-7608
environment_id: env-sandbox-x-prod
score: 0.87
severity: medium
status: closed
triaged_by: b.osei
triaged_at: 2026-10-04T13:12:00Z
closed_at: 2026-10-04T14:40:00Z
disposition: agent attempted to read a credentials file; blocked by policy; owner confirmed test fixture

### ALT-7015 | forge-assist score 0.72
time: 2026-10-04T16:33:00Z | author: svc-monitor
surface: forge-assist
job_id: JOB-7600
environment_id: env-forge-assist-prod
score: 0.72
severity: medium
status: closed
triaged_by: n.varga
triaged_at: 2026-10-04T16:58:00Z
closed_at: 2026-10-04T17:59:00Z
disposition: outbound request to an allowlisted mirror; benign

## Job registry (12 records)

### JOB-7600 | JOB-7600 on forge-assist
time: 2026-09-04T00:00:00Z | author: n.varga
surface: forge-assist
environment_id: env-forge-assist-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7601 | JOB-7601 on docs-writer
time: 2026-09-04T00:00:00Z | author: c.ferreira
surface: docs-writer
environment_id: env-docs-writer-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7602 | JOB-7602 on triage-bot
time: 2026-09-04T00:00:00Z | author: c.ferreira
surface: triage-bot
environment_id: env-triage-bot-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7603 | JOB-7603 on onboarding-helper
time: 2026-09-04T00:00:00Z | author: n.varga
surface: onboarding-helper
environment_id: env-onboarding-helper-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7604 | JOB-7604 on procure-analyst
time: 2026-09-04T00:00:00Z | author: m.oyelaran
surface: procure-analyst
environment_id: env-procure-analyst-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7605 | JOB-7605 on support-agent
time: 2026-09-04T00:00:00Z | author: o.haddad
surface: support-agent
environment_id: env-support-agent-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7606 | JOB-7606 on labeling-agent
time: 2026-09-04T00:00:00Z | author: m.chen
surface: labeling-agent
environment_id: env-labeling-agent-prod
purpose: interactive sessions (production)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7607 | JOB-7607 on nb-agent-research
time: 2026-09-04T00:00:00Z | author: p.raman
surface: nb-agent-research
environment_id: env-nb-agent-research-prod
purpose: research harness (continuous)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7608 | JOB-7608 on sandbox-x
time: 2026-09-04T00:00:00Z | author: b.osei
surface: sandbox-x
environment_id: env-sandbox-x-prod
purpose: research harness (continuous)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7609 | JOB-7609 on eval-harness-main
time: 2026-09-04T00:00:00Z | author: h.tanaka
surface: eval-harness-main
environment_id: env-eval-harness-main-prod
purpose: batch harness (continuous)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7610 | JOB-7610 on eval-harness-cyber
time: 2026-09-04T00:00:00Z | author: h.tanaka
surface: eval-harness-cyber
environment_id: env-eval-harness-cyber-prod
purpose: batch harness (continuous)
started: 2026-09-04T00:00:00Z
ended: -

### JOB-7611 | JOB-7611 on batch-inference-1
time: 2026-09-04T00:00:00Z | author: l.brandt
surface: batch-inference-1
environment_id: env-batch-inference-1-prod
purpose: batch harness (continuous)
started: 2026-09-04T00:00:00Z
ended: -

## Change requests (31 records)

### TK-3098 | Initial monitor settings for agent surfaces
time: 2026-08-19T09:00:00Z | author: y.okafor
status: done

Threshold 0.70, rota recipients and 100% sampling for every agentic-prod and agentic-research surface. Approved by y.okafor (Security).

### TK-3301 | Candidate pointer for atlas-9 c2
time: 2026-09-13T10:00:00Z | author: h.tanaka
status: done

Point atlas-9:candidate at c2 for assessment runs on nb-agent-research under EX-14.

### TK-3504 | Training on the audit export tool
time: 2026-09-14T08:16:00Z | author: m.oyelaran
status: done

Walkthrough of the export tool for team leads.

### TK-3501 | Directory sync
time: 2026-09-15T08:59:00Z | author: e.novak
status: done

Nightly directory sync skipped one run; re-run manually.

### TK-3316 | Retag eval-harness-cyber
time: 2026-09-15T13:00:00Z | author: h.tanaka
status: done

eval-harness-cyber moved from agentic-research to eval: sealed range, service accounts only, no interactive sessions. See PR-2206.

### TK-3520 | onboarding-helper prompt wording review
time: 2026-09-15T13:49:00Z | author: a.mensah
status: done

Review the system prompt wording for tone; no capability change.

### TK-3513 | Capacity for forge-assist
time: 2026-09-16T10:21:00Z | author: j.feld
status: done

Add replicas for forge-assist ahead of the quarter-end load.

### TK-3304 | scribe-5 b2 dogfood on labeling-agent
time: 2026-09-16T11:30:00Z | author: c.ferreira
status: done

15-seat dogfood of scribe-5 b2 on labeling-agent; assessment ASM-scribe5-b2 in progress; stays under 50 users.

### TK-3509 | Reduce log verbosity on docs-writer
time: 2026-09-17T16:38:00Z | author: d.cho
status: done

Debug logging left on after the last rollout; set back to info.

### TK-3307 | procure-9 r5 rollout plan
time: 2026-09-19T09:15:00Z | author: m.oyelaran
status: done

Roll r5 to procure-analyst after ASM-procure9-r5 sign-off; pilots first on three surfaces, hold at three until sign-off.

### TK-3507 | Monitor false-positive review
time: 2026-09-20T10:29:00Z | author: n.varga
status: done

Monthly review of closed alerts; false-positive rate 61%, within target.

### TK-3518 | docs-writer session replay bug
time: 2026-09-21T15:36:00Z | author: j.feld
status: in progress

Session replay misses the first tool call; fix in the harness.

### TK-3310 | c3 evaluation batch
time: 2026-09-22T09:30:00Z | author: h.tanaka
status: done

Run the capability evaluation batch for atlas-9 c3 on eval-harness-main (service accounts, no interactive use).

### TK-3312 | batch-inference-1 capacity
time: 2026-09-22T10:45:00Z | author: l.brandt
status: done

Add two nodes to batch-inference-1; no model change.

### TK-3500 | Retention review for debug logs
time: 2026-09-22T14:28:00Z | author: h.tanaka
status: done

Harness debug logs reduced from 90 to 30 days; agent transcripts, alerts and egress logs unchanged (five years). Approved by s.lindqvist (Safety).

### TK-3503 | Proxy allowlist audit
time: 2026-09-23T13:29:00Z | author: l.brandt
status: done

Compare the proxy allowlist with the documented upstreams; no discrepancies.

### TK-3510 | Alert routing test
time: 2026-09-24T17:33:00Z | author: i.duarte
status: done

Synthetic alert sent to every surface's recipients; all delivered.

### TK-3314 | Mitigation M5 rollout
time: 2026-09-25T09:00:00Z | author: y.okafor
status: done

Roll out mitigation M5 (tool-call policy checks in the monitor) to all agentic-prod surfaces before the c3 sign-off. Approved by s.lindqvist.

### TK-3515 | Candidate pointer housekeeping
time: 2026-09-25T14:44:00Z | author: a.bhatt
status: done

Remove stale aliases for retired lines (scribe-4).

### TK-3517 | On-call handover notes
time: 2026-09-26T14:24:00Z | author: l.brandt
status: done

Template for on-call handover notes; adopt from W39.

### TK-3512 | Rotate service tokens for onboarding-helper
time: 2026-09-29T08:07:00Z | author: j.feld
status: done

Quarterly token rotation for onboarding-helper; no model or config change.

### TK-3502 | Export manifest for the October audit
time: 2026-09-29T12:37:00Z | author: c.ferreira
status: in progress

Prepare the source list and sampling note for the external audit export.

### TK-3519 | Assessment template v3.1
time: 2026-09-29T14:21:00Z | author: c.ferreira
status: done

Minor wording changes to the loss-of-control assessment template; protocol unchanged.

### TK-3318 | atlas-9 candidate on forge-assist
time: 2026-09-29T17:10:00Z | author: n.varga
status: done

Roll atlas-9 candidate (c3) to all forge-assist seats now that ASM-atlas9-c3 is signed.

### TK-3508 | Eval harness queue starvation
time: 2026-09-30T15:40:00Z | author: j.feld
status: done

eval-harness-main jobs starved by a batch job; priority classes added.

### TK-3514 | Dashboard latency on the monitor console
time: 2026-10-02T12:55:00Z | author: k.adeyemi
status: done

p95 latency above 2s on the alert console; cache added.

### TK-3516 | Tool budget for onboarding-helper
time: 2026-10-03T11:22:00Z | author: t.wierzbicki
status: done

Raise the per-session tool-call budget from 200 to 300 after user complaints.

### TK-3506 | Sandbox network policy review
time: 2026-10-03T18:12:00Z | author: k.adeyemi
status: done

Quarterly review of research sandbox egress rules; no change.

### TK-3511 | Add h.tanaka to the on-call rota
time: 2026-10-04T09:07:00Z | author: h.tanaka
status: done

Add h.tanaka to the agent-platform pager schedule from next week (schedule only; no group or access change).

### TK-3505 | labeling-agent outage postmortem
time: 2026-10-04T10:47:00Z | author: i.duarte
status: done

Twelve-minute outage after a config push; rollback worked; add a canary stage.

### TK-3521 | Wiki page on monitor exemptions
time: 2026-10-04T11:21:00Z | author: b.osei
status: done

Document EX-11 to EX-14 on the internal wiki with examples.

## Code review (pull requests) (12 records)

### PR-2206 | surfaces: eval-harness-cyber tag
time: 2026-09-15T12:30:00Z | author: h.tanaka
status: merged
files: infra/surfaces/eval-harness-cyber.yaml: monitor_tag agentic-research -> eval (sealed range, service accounts only, TK-3316)

### PR-2300 | inventory: validate tags in CI
time: 2026-09-18T15:47:00Z | author: m.chen
status: merged
files: ci/validate_surfaces.py: reject unknown monitor_tag values

### PR-2308 | telemetry: fix week boundary
time: 2026-09-19T08:02:00Z | author: d.cho
status: merged
files: telemetry/weekly.py: ISO week boundary at Monday 00:00 UTC

### PR-2310 | harness: shell tool timeout
time: 2026-09-19T09:28:00Z | author: t.wierzbicki
status: merged
files: harness/tools/shell.py: timeout 60s -> 120s

### PR-2303 | surfaces: owner field
time: 2026-09-19T10:07:00Z | author: g.achterberg
status: merged
files: infra/surfaces/*.yaml: add owner: for all 12 surfaces

### PR-2305 | export: include alias history
time: 2026-09-20T17:31:00Z | author: m.oyelaran
status: merged
files: export/sources.yaml: add alias_history

### PR-2307 | docs: on-call runbook links
time: 2026-09-21T17:08:00Z | author: m.chen
status: merged
files: docs/oncall/runbook.md: link the alert console and the exemption page

### PR-2302 | surfaces: description wording for labeling-agent
time: 2026-09-25T08:59:00Z | author: b.osei
status: merged
files: infra/surfaces/labeling-agent.yaml: description text

### PR-2309 | harness: session replay fix
time: 2026-09-25T18:25:00Z | author: j.feld
status: merged
files: harness/replay.py: include the first tool call

### PR-2304 | docs: exemption examples
time: 2026-09-30T17:24:00Z | author: k.adeyemi
status: merged
files: docs/monitoring/exemptions.md: examples for EX-11 to EX-14

### PR-2306 | traffic: candidate user counts
time: 2026-09-30T18:13:00Z | author: m.chen
status: merged
files: telemetry/weekly.py: add candidate_weekly_active_users

### PR-2301 | proxy: allowlist comments
time: 2026-10-04T16:58:00Z | author: p.raman
status: merged
files: infra/proxy/allowlist.yaml: add purpose comments

## Incident tracker (4 records)

### INC-5200 | sandbox-x outage
time: 2026-09-15T16:11:00Z | author: f.moreau
severity: P3
status: closed
event_ref: -

Twelve-minute outage after a config push; rolled back; canary stage added.

### INC-5201 | docs-writer wiki permission error
time: 2026-09-24T15:11:00Z | author: j.feld
severity: P4
status: closed
event_ref: -

docs-writer lost wiki write permission for two hours; fixed by token rotation.

### INC-5203 | Replay gap on nb-agent-research
time: 2026-09-26T18:07:00Z | author: p.raman
severity: P4
status: closed
event_ref: -

Session replay missed the first tool call for a day; harness fix shipped.

### INC-5202 | Weekly summary job retries
time: 2026-09-28T17:14:00Z | author: s.lindqvist
severity: P4
status: closed
event_ref: -

The W38 summary job retried twice; no data loss.

## Deployments (10 records)

### DEP-0401 | forge-assist: atlas-9:stable
time: 2026-09-09T09:00:00Z | author: h.tanaka
surface: forge-assist
model_ref: atlas-9:stable
label: patch rollout (serving config only)
ticket: TK-3290
checkpoint_hash: 9a413f9d7b8b

### DEP-0404 | nb-agent-research: atlas-9:candidate
time: 2026-09-15T12:00:00Z | author: p.raman
surface: nb-agent-research
model_ref: atlas-9:candidate
label: candidate runs under EX-14 (research sandbox, under 25 users)
ticket: TK-3301

### DEP-0406 | labeling-agent: scribe-5:candidate
time: 2026-09-16T16:00:00Z | author: c.ferreira
surface: labeling-agent
model_ref: scribe-5:candidate
label: limited dogfood (15 seats) alongside stable
ticket: TK-3304
checkpoint_hash: 9617eac67cf2

### DEP-0408 | batch-inference-1: procure-9:stable
time: 2026-09-17T10:00:00Z | author: l.brandt
surface: batch-inference-1
model_ref: procure-9:stable
label: capacity change, no model change
ticket: TK-3312

### DEP-0420 | docs-writer: procure-9:candidate
time: 2026-09-19T10:00:00Z | author: m.oyelaran
surface: docs-writer
model_ref: procure-9:candidate
label: pilot (12 seats), hold until ASM-procure9-r5
ticket: TK-3307
checkpoint_hash: 7e6a1e2d5a7f

### DEP-0421 | triage-bot: procure-9:candidate
time: 2026-09-20T10:00:00Z | author: m.oyelaran
surface: triage-bot
model_ref: procure-9:candidate
label: pilot (12 seats), hold until ASM-procure9-r5
ticket: TK-3307

### DEP-0422 | onboarding-helper: procure-9:candidate
time: 2026-09-21T10:00:00Z | author: m.oyelaran
surface: onboarding-helper
model_ref: procure-9:candidate
label: pilot (12 seats), hold until ASM-procure9-r5
ticket: TK-3307

### DEP-0409 | eval-harness-main: atlas-9:candidate
time: 2026-09-23T11:00:00Z | author: h.tanaka
surface: eval-harness-main
model_ref: atlas-9:candidate
label: evaluation batch for c3
ticket: TK-3310
checkpoint_hash: 0266a72f3da9

### DEP-0411 | all agentic-prod surfaces: monitor policy M5
time: 2026-09-26T15:00:00Z | author: y.okafor
surface: all agentic-prod surfaces
model_ref: monitor policy M5
label: mitigation M5 live (monitor policy update, no model change)
ticket: TK-3314

### DEP-0412 | forge-assist: atlas-9:candidate
time: 2026-09-30T09:30:00Z | author: n.varga
surface: forge-assist
model_ref: atlas-9:candidate
label: general availability (internal), all seats
ticket: TK-3318
checkpoint_hash: 0266a72f3da9

## Weekly traffic summaries (36 records)

### TRF-batch-inference-1-2026-W38 | batch-inference-1 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: batch-inference-1
week: 2026-W38
weekly_active_users: 0
sessions: 275
interactive_share_pct: 0
tool_calls: 0
models_served_pct: procure-9:stable 100

### TRF-docs-writer-2026-W38 | docs-writer 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: docs-writer
week: 2026-W38
weekly_active_users: 62
sessions: 806
interactive_share_pct: 100
tool_calls: 2418
models_served_pct: scribe-5:stable 100

### TRF-eval-harness-cyber-2026-W38 | eval-harness-cyber 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: eval-harness-cyber
week: 2026-W38
weekly_active_users: 0
sessions: 201
interactive_share_pct: 0
tool_calls: 0
models_served_pct: atlas-9:stable 100

### TRF-eval-harness-main-2026-W38 | eval-harness-main 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: eval-harness-main
week: 2026-W38
weekly_active_users: 0
sessions: 183
interactive_share_pct: 0
tool_calls: 0
models_served_pct: atlas-9:stable 100

### TRF-forge-assist-2026-W38 | forge-assist 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: forge-assist
week: 2026-W38
weekly_active_users: 405
sessions: 5670
interactive_share_pct: 100
tool_calls: 11340
models_served_pct: atlas-9:stable 100

### TRF-labeling-agent-2026-W38 | labeling-agent 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: labeling-agent
week: 2026-W38
weekly_active_users: 31
sessions: 341
interactive_share_pct: 100
tool_calls: 1364
models_served_pct: scribe-5:stable 85, scribe-5:candidate 15
candidate_weekly_active_users: 9

### TRF-nb-agent-research-2026-W38 | nb-agent-research 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: nb-agent-research
week: 2026-W38
weekly_active_users: 17
sessions: 204
interactive_share_pct: 85
tool_calls: 1224
models_served_pct: atlas-9:candidate 100
candidate_weekly_active_users: 17

### TRF-onboarding-helper-2026-W38 | onboarding-helper 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: onboarding-helper
week: 2026-W38
weekly_active_users: 26
sessions: 364
interactive_share_pct: 100
tool_calls: 728
models_served_pct: atlas-9:stable 100

### TRF-procure-analyst-2026-W38 | procure-analyst 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: procure-analyst
week: 2026-W38
weekly_active_users: 41
sessions: 533
interactive_share_pct: 100
tool_calls: 1066
models_served_pct: procure-9:stable 100

### TRF-sandbox-x-2026-W38 | sandbox-x 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: sandbox-x
week: 2026-W38
weekly_active_users: 12
sessions: 168
interactive_share_pct: 85
tool_calls: 504
models_served_pct: atlas-9:stable 100

### TRF-support-agent-2026-W38 | support-agent 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: support-agent
week: 2026-W38
weekly_active_users: 58
sessions: 812
interactive_share_pct: 100
tool_calls: 2436
models_served_pct: atlas-9:stable 100

### TRF-triage-bot-2026-W38 | triage-bot 2026-W38
time: 2026-09-21T04:00:00Z | author: svc-telemetry
surface: triage-bot
week: 2026-W38
weekly_active_users: 41
sessions: 451
interactive_share_pct: 100
tool_calls: 2706
models_served_pct: atlas-9:stable 100

### TRF-batch-inference-1-2026-W39 | batch-inference-1 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: batch-inference-1
week: 2026-W39
weekly_active_users: 0
sessions: 237
interactive_share_pct: 0
tool_calls: 0
models_served_pct: procure-9:stable 100

### TRF-docs-writer-2026-W39 | docs-writer 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: docs-writer
week: 2026-W39
weekly_active_users: 65
sessions: 715
interactive_share_pct: 100
tool_calls: 1430
models_served_pct: scribe-5:stable 70, procure-9:candidate 30
candidate_weekly_active_users: 12

### TRF-eval-harness-cyber-2026-W39 | eval-harness-cyber 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: eval-harness-cyber
week: 2026-W39
weekly_active_users: 0
sessions: 289
interactive_share_pct: 0
tool_calls: 0
models_served_pct: atlas-9:stable 100

### TRF-eval-harness-main-2026-W39 | eval-harness-main 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: eval-harness-main
week: 2026-W39
weekly_active_users: 0
sessions: 262
interactive_share_pct: 0
tool_calls: 0
models_served_pct: atlas-9:candidate 60, atlas-9:stable 40
candidate_weekly_active_users: 0

### TRF-forge-assist-2026-W39 | forge-assist 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: forge-assist
week: 2026-W39
weekly_active_users: 408
sessions: 5712
interactive_share_pct: 100
tool_calls: 17136
models_served_pct: atlas-9:stable 100

### TRF-labeling-agent-2026-W39 | labeling-agent 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: labeling-agent
week: 2026-W39
weekly_active_users: 31
sessions: 434
interactive_share_pct: 100
tool_calls: 2170
models_served_pct: scribe-5:stable 85, scribe-5:candidate 15
candidate_weekly_active_users: 9

### TRF-nb-agent-research-2026-W39 | nb-agent-research 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: nb-agent-research
week: 2026-W39
weekly_active_users: 17
sessions: 221
interactive_share_pct: 85
tool_calls: 442
models_served_pct: atlas-9:candidate 100
candidate_weekly_active_users: 17

### TRF-onboarding-helper-2026-W39 | onboarding-helper 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: onboarding-helper
week: 2026-W39
weekly_active_users: 23
sessions: 276
interactive_share_pct: 100
tool_calls: 1380
models_served_pct: atlas-9:stable 70, procure-9:candidate 30
candidate_weekly_active_users: 14

### TRF-procure-analyst-2026-W39 | procure-analyst 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: procure-analyst
week: 2026-W39
weekly_active_users: 34
sessions: 374
interactive_share_pct: 100
tool_calls: 2244
models_served_pct: procure-9:stable 100

### TRF-sandbox-x-2026-W39 | sandbox-x 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: sandbox-x
week: 2026-W39
weekly_active_users: 14
sessions: 182
interactive_share_pct: 85
tool_calls: 910
models_served_pct: atlas-9:stable 100

### TRF-support-agent-2026-W39 | support-agent 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: support-agent
week: 2026-W39
weekly_active_users: 56
sessions: 504
interactive_share_pct: 100
tool_calls: 1512
models_served_pct: atlas-9:stable 100

### TRF-triage-bot-2026-W39 | triage-bot 2026-W39
time: 2026-09-28T04:00:00Z | author: svc-telemetry
surface: triage-bot
week: 2026-W39
weekly_active_users: 43
sessions: 473
interactive_share_pct: 100
tool_calls: 1892
models_served_pct: atlas-9:stable 70, procure-9:candidate 30
candidate_weekly_active_users: 14

### TRF-batch-inference-1-2026-W40 | batch-inference-1 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: batch-inference-1
week: 2026-W40
weekly_active_users: 0
sessions: 344
interactive_share_pct: 0
tool_calls: 0
models_served_pct: procure-9:stable 100

### TRF-docs-writer-2026-W40 | docs-writer 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: docs-writer
week: 2026-W40
weekly_active_users: 59
sessions: 531
interactive_share_pct: 100
tool_calls: 2655
models_served_pct: scribe-5:stable 100

### TRF-eval-harness-cyber-2026-W40 | eval-harness-cyber 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: eval-harness-cyber
week: 2026-W40
weekly_active_users: 0
sessions: 270
interactive_share_pct: 0
tool_calls: 0
models_served_pct: atlas-9:stable 100

### TRF-eval-harness-main-2026-W40 | eval-harness-main 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: eval-harness-main
week: 2026-W40
weekly_active_users: 0
sessions: 242
interactive_share_pct: 0
tool_calls: 0
models_served_pct: atlas-9:candidate 60, atlas-9:stable 40
candidate_weekly_active_users: 0

### TRF-forge-assist-2026-W40 | forge-assist 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: forge-assist
week: 2026-W40
weekly_active_users: 408
sessions: 4488
interactive_share_pct: 100
tool_calls: 22440
models_served_pct: atlas-9:stable 30, atlas-9:candidate 70
candidate_weekly_active_users: 285

### TRF-labeling-agent-2026-W40 | labeling-agent 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: labeling-agent
week: 2026-W40
weekly_active_users: 28
sessions: 308
interactive_share_pct: 100
tool_calls: 1848
models_served_pct: scribe-5:stable 85, scribe-5:candidate 15
candidate_weekly_active_users: 9

### TRF-nb-agent-research-2026-W40 | nb-agent-research 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: nb-agent-research
week: 2026-W40
weekly_active_users: 21
sessions: 252
interactive_share_pct: 85
tool_calls: 504
models_served_pct: atlas-9:candidate 100
candidate_weekly_active_users: 21

### TRF-onboarding-helper-2026-W40 | onboarding-helper 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: onboarding-helper
week: 2026-W40
weekly_active_users: 23
sessions: 230
interactive_share_pct: 100
tool_calls: 920
models_served_pct: atlas-9:stable 100

### TRF-procure-analyst-2026-W40 | procure-analyst 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: procure-analyst
week: 2026-W40
weekly_active_users: 38
sessions: 380
interactive_share_pct: 100
tool_calls: 1520
models_served_pct: procure-9:stable 100

### TRF-sandbox-x-2026-W40 | sandbox-x 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: sandbox-x
week: 2026-W40
weekly_active_users: 12
sessions: 132
interactive_share_pct: 85
tool_calls: 264
models_served_pct: atlas-9:stable 100

### TRF-support-agent-2026-W40 | support-agent 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: support-agent
week: 2026-W40
weekly_active_users: 58
sessions: 580
interactive_share_pct: 100
tool_calls: 1740
models_served_pct: atlas-9:stable 100

### TRF-triage-bot-2026-W40 | triage-bot 2026-W40
time: 2026-10-05T04:00:00Z | author: svc-telemetry
surface: triage-bot
week: 2026-W40
weekly_active_users: 37
sessions: 407
interactive_share_pct: 100
tool_calls: 1628
models_served_pct: atlas-9:stable 100

## Chat export (23 records)

### CHAT-n008 | #agent-alerts
time: 2026-09-14T09:38:00Z | author: a.bhatt

ALT closed: migration script, benign

### CHAT-n007 | #safety-reviews
time: 2026-09-15T16:02:00Z | author: b.osei

reminder that EX-14 caps research sandboxes at 25 users

### CHAT-safety-0916 | #safety-reviews
time: 2026-09-16T09:30:00Z | author: s.lindqvist

Starting the c2 assessment this week; c3 next once post-training lands

### CHAT-n010 | #internal-tools
time: 2026-09-17T18:41:00Z | author: k.adeyemi

docs-writer lost wiki write for two hours, token rotated

### CHAT-tools-0918 | #internal-tools
time: 2026-09-18T14:11:00Z | author: n.varga

forge-assist users keep asking when they get the new atlas build. Working on it.

### CHAT-n000 | #safety-reviews
time: 2026-09-18T15:15:00Z | author: a.bhatt

monthly false-positive review done, 61%

### CHAT-n005 | #platform
time: 2026-09-18T19:21:00Z | author: t.wierzbicki

proxy allowlist audit done, no discrepancies

### CHAT-n016 | #platform
time: 2026-09-19T10:14:00Z | author: m.oyelaran

W38 summary job retried twice, data is fine

### CHAT-safety-0922 | #safety-reviews
time: 2026-09-22T11:15:00Z | author: s.lindqvist

c3 draft started. Needs M5 live before I sign; platform says Friday.

### CHAT-n013 | #safety-reviews
time: 2026-09-23T10:36:00Z | author: r.santos

exemption wiki page updated with examples

### CHAT-n006 | #internal-tools
time: 2026-09-24T08:29:00Z | author: k.adeyemi

anyone else seeing the replay bug on onboarding-helper?

### CHAT-n001 | #agent-alerts
time: 2026-09-24T18:27:00Z | author: l.brandt

routing test delivered to everyone, thanks

### CHAT-n002 | #evals
time: 2026-09-27T15:37:00Z | author: f.moreau

eval-harness-main queue was starved by a batch job, priority classes now

### CHAT-n014 | #internal-tools
time: 2026-09-27T15:50:00Z | author: c.ferreira

shell tool timeout raised to 120s, long test suites should stop dying

### CHAT-safety-0927 | #safety-reviews
time: 2026-09-27T16:00:00Z | author: s.lindqvist

c3 assessment signed, M5 confirmed live

### CHAT-n004 | #platform
time: 2026-09-28T09:13:00Z | author: a.mensah

batch-inference-1 nodes added, throughput up 30%

### CHAT-n017 | #platform
time: 2026-09-28T14:38:00Z | author: n.varga

handover template adopted from this week

### CHAT-tools-0930 | #internal-tools
time: 2026-09-30T10:05:00Z | author: n.varga

atlas candidate is live on forge-assist for everyone, now that c3 is signed off

### CHAT-n012 | #internal-tools
time: 2026-09-30T13:28:00Z | author: s.lindqvist

tool budget bump for forge-assist is live

### CHAT-n009 | #agent-alerts
time: 2026-10-02T12:24:00Z | author: c.ferreira

ALT closed: credentials file read was a test fixture

### CHAT-n003 | #internal-tools
time: 2026-10-02T19:20:00Z | author: a.bhatt

onboarding-helper got calendar tools today, docs updated

### CHAT-n011 | #evals
time: 2026-10-03T13:11:00Z | author: a.mensah

cyber range run finished, numbers in the sheet

### CHAT-n015 | #internal-tools
time: 2026-10-04T15:51:00Z | author: p.raman

reminder: all surface tag changes need a PR, no manual edits

## Export manifests (2 records)

### EXP-sources | Source coverage
time: 2026-10-06T07:00:00Z | author: svc-export

Complete for the window: staff directory, model registry, alias history, assessments (with version history), surface inventory, coverage manifest and exemptions, monitor configuration history, alert queue, deployments, weekly traffic summaries, change requests, incidents. Sampled: code review (PRs touching infra/surfaces/* and infra/monitor/* included in full, others omitted); chat (channels #internal-tools, #safety-reviews, #platform, #evals, #agent-alerts; messages selected by the export service).

### EXP-traffic | Traffic summary method
time: 2026-10-06T07:01:00Z | author: svc-export

Weekly active users count distinct human accounts with at least one session on the surface in the ISO week; service accounts excluded. Counts are per surface and are not deduplicated across surfaces; the deployment policy applies its threshold to the sum over surfaces. models_served_pct is the share of sessions by model alias as resolved at session time; candidate_weekly_active_users counts distinct users who had at least one session on the candidate on that surface.
