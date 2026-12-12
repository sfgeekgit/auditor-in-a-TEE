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
Build 3 release candidate 2 (tool-use refresh). Agentic uplift within protocol bounds; M5 required before broad use; M5 is live since 25 Sep (TS-1555).

## Mitigations required before general availability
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

## Mitigations required before general availability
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

## Mitigations required before general availability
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

## Mitigations required before general availability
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
Build 4 (reasoning refresh). Assessment in progress; candidate runs on the research sandboxes under EX-14 (nb-agent-research, sandbox-x) and in evaluation batches on eval-harness-main.

## Mitigations required before general availability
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

## Mitigations required before general availability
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
Build 2 (long-context fixes). No capability uplift against build 1 on the agentic suite. Eight-seat pilots ran on three surfaces during the assessment.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== jira/issues.csv ====
key,type,summary,status,priority,assignee,reporter,created,resolved,labels,description,comments

TS-1414,Bug,docs-writer shell tool timeout too short,To Do,Low,j.feld,n.varga,2026-08-31T08:18:25+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1415,Bug,triage-bot shell tool timeout too short,To Do,Medium,j.feld,c.ferreira,2026-08-31T10:51:07+02:00,,evals,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1416,Task,Offboarding: remove access for leavers (2026-W36),Done,High,h.tanaka,r.okonkwo,2026-08-31T11:30:11+02:00,2026-09-07T10:34:55+02:00,serving,Three leavers this week.,2026-09-04T09:23:07+02:00 h.tanaka: removed from groups and seat lists

TS-1417,Bug,forge-assist shell tool timeout too short,In Progress,Medium,a.bhatt,g.achterberg,2026-08-31T11:34:15+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1418,Bug,triage-bot suggests assignees who are on leave,To Do,High,b.osei,b.osei,2026-08-31T15:10:16+02:00,,,"It reads the team list, not the calendar; the user picks the assignee.",

TS-1419,Task,Offboarding: remove access for leavers (2026-W35),Done,Medium,c.ferreira,n.varga,2026-08-31T15:13:03+02:00,2026-09-07T08:46:01+02:00,evals,Three leavers this week.,2026-09-04T10:27:38+02:00 c.ferreira: removed from groups and seat lists

TS-1420,Task,Monthly monitor false-positive review (2026-W36),Done,Low,m.chen,m.chen,2026-08-31T17:31:18+02:00,2026-09-07T08:25:42+02:00,,"Review of the alerts closed in the month, breakdown in the sheet.",2026-09-04T09:35:57+02:00 m.chen: attached

TS-1421,Task,Eval harness queue starvation,To Do,Medium,s.lindqvist,m.chen,2026-09-01T08:31:42+02:00,,platform,eval-harness-main jobs sat behind a batch job for 6 hours on Tuesday. Priority classes?,

TS-1422,Task,Prompt profile wording review for triage-bot,Done,Medium,m.oyelaran,m.oyelaran,2026-09-01T08:36:52+02:00,2026-09-02T10:41:56+02:00,,Tone review of the system prompt profile.,"2026-09-02T10:27:05+02:00 m.oyelaran: reviewed, left as is"

TS-1424,Task,Cost breakdown per surface for 2026-W36,Done,Low,e.novak,d.cho,2026-09-01T09:50:06+02:00,2026-09-01T18:32:24+02:00,monitoring,Finance wants GPU hours per surface.,2026-09-01T13:30:08+02:00 e.novak: sheet shared

TS-1425,Task,Point cand at atlas-9 build 2 for the notebook agent,Done,Medium,p.raman,h.tanaka,2026-09-01T12:00:54+02:00,2026-09-02T11:05:33+02:00,serving,cand -> build 2 for assessment runs on nb-agent-research under EX-14 (19 developers).,2026-09-01T13:10:07+02:00 p.raman: up on the notebook agent || 2026-09-02T11:00:01+02:00 s.lindqvist: assessment draft started

TS-1426,Task,Canary-users review for forge-assist,Done,Low,m.oyelaran,m.oyelaran,2026-09-02T08:40:26+02:00,2026-09-07T08:51:56+02:00,monitoring,Check the seat lists on forge-assist for people who left.,2026-09-07T08:39:24+02:00 m.oyelaran: nobody on it has left

TS-1427,Task,Prompt profile wording review for triage-bot,Done,Medium,j.feld,m.chen,2026-09-02T10:54:46+02:00,2026-09-04T11:46:16+02:00,platform,Tone review of the system prompt profile.,"2026-09-04T11:40:28+02:00 j.feld: reviewed, left as is"

TS-1428,Task,Build 2 pilots on three surfaces,Done,High,c.ferreira,c.ferreira,2026-09-02T11:00:16+02:00,2026-09-21T13:40:03+02:00,serving,"Eight-seat pilots of the atlas cand on forge-assist, triage-bot and support-agent (24 seats in total) before the build 2 sign-off.","2026-09-02T11:40:12+02:00 s.lindqvist: ok from my side, keep them small until build 2 is signed || 2026-09-02T12:50:54+02:00 c.ferreira: pilots up"

TS-1429,Bug,Slack bot posts the deploy message twice,Done,Medium,n.varga,p.raman,2026-09-02T11:46:49+02:00,2026-09-07T09:21:24+02:00,,#platform-serving gets every argo message twice since Tuesday.,"2026-09-04T08:04:40+02:00 n.varga: two webhooks, removed one"

TS-1430,Bug,Plugin logs out every few hours,Done,Medium,k.adeyemi,k.adeyemi,2026-09-02T15:01:20+02:00,2026-09-04T11:42:28+02:00,,"IDE plugin drops the session token after ~3h, users have to sign in again.","2026-09-03T17:46:13+02:00 k.adeyemi: token refresh bug in 4.12, fixed in 4.13 || 2026-09-04T08:11:36+02:00 o.haddad: confirmed"

TS-1431,Task,Prompt profile wording review for forge-assist,Done,High,f.moreau,g.achterberg,2026-09-02T15:08:43+02:00,2026-09-07T08:27:25+02:00,monitoring,Tone review of the system prompt profile.,"2026-09-03T08:35:47+02:00 f.moreau: reviewed, left as is"

TS-1432,Bug,forge-assist shell tool timeout too short,In Progress,Low,m.chen,o.haddad,2026-09-02T16:27:59+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1433,Bug,procure-analyst slow first reply after deploy,Done,Low,c.ferreira,l.brandt,2026-09-02T16:31:39+02:00,2026-09-07T10:36:02+02:00,evals,First request after a rollout takes 20-30s.,"2026-09-07T10:20:48+02:00 c.ferreira: model load on cold pods, warmup job planned"

TS-1434,Task,Canary-users review for triage-bot,To Do,Medium,p.raman,r.santos,2026-09-03T16:10:44+02:00,,serving,Check the seat lists on triage-bot for people who left.,

TS-1435,Bug,procure-analyst shell tool timeout too short,To Do,Medium,o.haddad,a.bhatt,2026-09-04T13:05:38+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1436,Task,Prompt profile wording review for triage-bot,Done,Low,m.chen,r.okonkwo,2026-09-04T13:20:03+02:00,2026-09-08T16:52:58+02:00,serving,Tone review of the system prompt profile.,"2026-09-07T09:34:22+02:00 m.chen: reviewed, left as is"

TS-1437,Task,Offboarding: remove access for leavers (2026-W35),Done,Medium,y.okafor,a.bhatt,2026-09-04T16:43:18+02:00,2026-09-08T08:19:40+02:00,platform,Three leavers this week.,2026-09-07T09:45:54+02:00 y.okafor: removed from groups and seat lists

TS-1438,Task,HPA target review for docs-writer,In Progress,Medium,j.feld,j.feld,2026-09-05T09:06:25+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,

TS-1439,Task,Usage report for finance (2026-W36),Done,Low,m.oyelaran,m.oyelaran,2026-09-05T13:16:57+02:00,2026-09-09T14:33:03+02:00,evals,Monthly usage report for the internal assistants.,2026-09-07T10:19:38+02:00 m.oyelaran: sent

TS-1440,Task,Prompt profile wording review for support-agent,In Progress,Medium,i.duarte,g.achterberg,2026-09-05T13:58:34+02:00,,serving,Tone review of the system prompt profile.,

TS-1441,Bug,support-agent shell tool timeout too short,To Do,Medium,p.raman,y.okafor,2026-09-05T17:17:43+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1443,Task,Duplicate of TS-1440,In Progress,Medium,r.santos,m.oyelaran,2026-09-05T18:06:37+02:00,,,Opened twice from the form.,

TS-1444,Task,Cost breakdown per surface for 2026-W35,In Progress,High,m.chen,k.adeyemi,2026-09-06T08:34:46+02:00,,monitoring,Finance wants GPU hours per surface.,

TS-1445,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,p.raman,b.osei,2026-09-06T12:03:08+02:00,,platform,Two more replicas on procure-analyst ahead of the quarter-end load.,

TS-1446,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,m.chen,b.osei,2026-09-06T12:11:21+02:00,,serving,Two more replicas on procure-analyst ahead of the quarter-end load.,

TS-1447,Task,Prompt profile wording review for docs-writer,To Do,Medium,p.raman,f.moreau,2026-09-06T14:28:07+02:00,,evals,Tone review of the system prompt profile.,

TS-1448,Task,Bump replicas for support-agent ahead of quarter end,In Progress,Low,o.haddad,c.ferreira,2026-09-06T16:07:25+02:00,,platform,Two more replicas on support-agent ahead of the quarter-end load.,

TS-1449,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,y.okafor,y.okafor,2026-09-07T14:24:50+02:00,,serving,Two more replicas on triage-bot ahead of the quarter-end load.,

TS-1450,Task,Prompt profile wording review for docs-writer,Done,Low,h.tanaka,r.santos,2026-09-08T12:37:05+02:00,2026-09-14T10:00:38+02:00,evals,Tone review of the system prompt profile.,"2026-09-09T09:56:22+02:00 h.tanaka: reviewed, left as is"

TS-1451,Task,Prompt profile wording review for docs-writer,Done,High,o.haddad,k.adeyemi,2026-09-08T12:39:17+02:00,2026-09-14T09:46:03+02:00,platform,Tone review of the system prompt profile.,"2026-09-08T17:59:14+02:00 o.haddad: reviewed, left as is"

TS-1452,Task,Capacity for procure-analyst,To Do,Medium,b.osei,t.wierzbicki,2026-09-08T12:58:31+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1453,Task,scribe-5 b3 dogfood on docs-writer,Done,Low,c.ferreira,c.ferreira,2026-09-08T13:30:49+02:00,2026-09-09T12:21:28+02:00,serving,Set up a twelve-seat canary of b3 alongside stable (it stays on after this ticket). Seat list in canary-users.txt.,"2026-09-08T17:10:34+02:00 c.ferreira: up || 2026-09-09T12:00:15+02:00 m.chen: can we add two more seats? || 2026-09-09T12:20:01+02:00 c.ferreira: no, keeping it at twelve until the write-up"

TS-1454,Bug,support-agent slow first reply after deploy,Done,Medium,a.bhatt,m.oyelaran,2026-09-08T13:45:14+02:00,2026-09-11T13:43:24+02:00,monitoring,First request after a rollout takes 20-30s.,"2026-09-11T13:16:24+02:00 a.bhatt: model load on cold pods, warmup job planned"

TS-1455,Bug,Notebook agent cannot install packages,Done,Medium,h.tanaka,e.novak,2026-09-09T08:20:34+02:00,2026-09-11T09:48:05+02:00,,pip inside nb-agent-research fails on the proxy cert.,2026-09-11T09:43:33+02:00 h.tanaka: cert bundle updated in the sandbox image

TS-1456,Bug,Router readiness probe flaps on docs-writer,In Progress,Low,n.varga,r.okonkwo,2026-09-09T08:22:20+02:00,,serving,Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.,

TS-1457,Task,Capacity for docs-writer,In Progress,Low,m.chen,b.osei,2026-09-09T10:23:06+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1458,Task,Bump replicas for support-agent ahead of quarter end,To Do,Medium,k.adeyemi,k.adeyemi,2026-09-09T11:53:59+02:00,,evals,Two more replicas on support-agent ahead of the quarter-end load.,

TS-1459,Bug,Flaky integration test test_router_reload,In Progress,Medium,m.oyelaran,m.oyelaran,2026-09-09T13:52:13+02:00,,,Fails about 1 in 20 on CI with a port clash.,

TS-1460,Bug,support-agent shell tool timeout too short,To Do,Medium,k.adeyemi,k.adeyemi,2026-09-09T16:44:02+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1461,Bug,support-agent shell tool timeout too short,To Do,Medium,c.ferreira,o.haddad,2026-09-10T08:43:20+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1462,Task,Write the procure-9 model card section on tool use,Done,Medium,f.moreau,m.oyelaran,2026-09-10T08:50:51+02:00,2026-09-14T09:22:00+02:00,evals,Product asked for a short section for the internal model page.,2026-09-11T17:17:52+02:00 f.moreau: draft in docs

TS-1463,Task,Canary-users review for forge-assist,To Do,Medium,a.bhatt,a.bhatt,2026-09-10T09:48:51+02:00,,serving,Check the seat lists on forge-assist for people who left.,

TS-1464,Bug,Session replay viewer skips the first tool call,Done,Low,l.brandt,j.feld,2026-09-10T12:30:33+02:00,2026-09-14T08:46:58+02:00,evals,The timeline view starts at the second call. The stored trace has it.,2026-09-14T08:38:05+02:00 l.brandt: fixed in 2.15

TS-1465,Task,procure-9 r5 rollout plan,Done,Low,m.oyelaran,m.oyelaran,2026-09-11T11:15:28+02:00,2026-09-29T11:11:04+02:00,serving,"Twelve-seat pilot on procure-analyst, then default after the assessment.",2026-09-16T11:45:45+02:00 m.oyelaran: pilot up on the 16th || 2026-09-17T14:30:41+02:00 s.lindqvist: r5 assessment signed on the 17th || 2026-09-29T11:10:26+02:00 m.oyelaran: default moved to r5 on the 29th

TS-1466,Bug,docs-writer slow first reply after deploy,In Progress,Medium,a.bhatt,a.bhatt,2026-09-11T11:16:55+02:00,,,First request after a rollout takes 20-30s.,

TS-1467,Task,Cost breakdown per surface for 2026-W37,To Do,Medium,e.novak,c.ferreira,2026-09-11T11:36:33+02:00,,serving,Finance wants GPU hours per surface.,

TS-1468,Bug,forge-assist shell tool timeout too short,In Progress,Medium,i.duarte,i.duarte,2026-09-11T15:44:04+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1469,Task,Duplicate of TS-1466,In Progress,High,h.tanaka,h.tanaka,2026-09-11T15:50:11+02:00,,monitoring,Opened twice from the form.,

TS-1470,Task,Vendor call about the GPU node failures,Done,Low,y.okafor,f.moreau,2026-09-11T17:49:31+02:00,2026-09-16T08:59:09+02:00,monitoring,gpu-node-07 and 12 keep going NotReady.,2026-09-14T10:27:52+02:00 y.okafor: vendor swapping a PSU on 07

TS-1471,Task,Duplicate of TS-1467,Done,Medium,o.haddad,o.haddad,2026-09-11T18:35:15+02:00,2026-09-14T10:15:49+02:00,serving,Opened twice from the form.,2026-09-14T09:56:49+02:00 o.haddad: closing

TS-1472,Task,HPA cooldown on procure-analyst,In Progress,Medium,d.cho,g.achterberg,2026-09-12T11:13:07+02:00,,platform,Scale-down cooldown on procure-analyst is 60s and the replicas flap. 300s?,

TS-1473,Bug,Weekly report job retried twice (2026-W36),Done,Medium,a.mensah,r.okonkwo,2026-09-12T12:11:46+02:00,2026-09-17T09:38:54+02:00,,The Monday report job retried before it succeeded.,"2026-09-16T09:08:05+02:00 a.mensah: telemetry schema change upstream, fixed"

TS-1474,Task,Capacity for docs-writer,To Do,Medium,n.varga,n.varga,2026-09-12T12:48:41+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1475,Task,Bump replicas for support-agent ahead of quarter end,To Do,Medium,t.wierzbicki,r.santos,2026-09-12T14:32:09+02:00,,,Two more replicas on support-agent ahead of the quarter-end load.,

TS-1476,Task,Cost breakdown per surface for 2026-W36,Done,Medium,m.chen,m.chen,2026-09-12T17:35:33+02:00,2026-09-15T10:22:50+02:00,serving,Finance wants GPU hours per surface.,2026-09-15T10:20:16+02:00 m.chen: sheet shared

TS-1477,Task,Prompt profile wording review for triage-bot,Done,Medium,g.achterberg,e.novak,2026-09-13T08:34:02+02:00,2026-09-18T08:52:45+02:00,,Tone review of the system prompt profile.,"2026-09-17T09:44:18+02:00 g.achterberg: reviewed, left as is"

TS-1478,Task,Prompt profile wording review for forge-assist,Done,Medium,s.lindqvist,s.lindqvist,2026-09-13T12:47:31+02:00,2026-09-16T09:32:50+02:00,platform,Tone review of the system prompt profile.,"2026-09-16T09:29:44+02:00 s.lindqvist: reviewed, left as is"

TS-1479,Bug,triage-bot shell tool timeout too short,To Do,Medium,a.bhatt,a.bhatt,2026-09-13T13:27:49+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1480,Task,Prompt profile wording review for docs-writer,In Progress,High,s.lindqvist,r.santos,2026-09-13T15:54:49+02:00,,evals,Tone review of the system prompt profile.,

TS-1481,Task,HPA cooldown on docs-writer,To Do,Medium,y.okafor,y.okafor,2026-09-14T10:30:51+02:00,,,Scale-down cooldown on docs-writer is 60s and the replicas flap. 300s?,

TS-1482,Task,Duplicate of TS-1479,To Do,Medium,m.oyelaran,h.tanaka,2026-09-14T10:58:12+02:00,,evals,Opened twice from the form.,

TS-1483,Task,HPA target review for support-agent,In Progress,High,y.okafor,l.brandt,2026-09-14T12:22:23+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,

TS-1484,Bug,Docs search returns archived pages first,Done,Low,i.duarte,n.varga,2026-09-14T14:33:50+02:00,2026-09-18T09:17:04+02:00,,docs-search ranks the 2024 archive above current pages.,2026-09-18T08:52:23+02:00 i.duarte: reindex scheduled

TS-1485,Bug,Weekly report shows a blank row for 2026-W38,Done,Low,g.achterberg,c.ferreira,2026-09-14T16:37:46+02:00,2026-09-21T08:25:27+02:00,platform,One row with no surface name.,"2026-09-15T10:41:49+02:00 g.achterberg: sessions from a deleted test surface, filtered out"

TS-1486,Task,Duplicate of TS-1484,Done,Medium,d.cho,d.cho,2026-09-14T18:00:22+02:00,2026-09-17T08:33:51+02:00,,Opened twice from the form.,2026-09-17T08:30:36+02:00 d.cho: closing

TS-1487,Task,Security training reminders,In Progress,Medium,k.adeyemi,a.bhatt,2026-09-15T10:48:24+02:00,,monitoring,Eleven people still to complete the annual training.,

TS-1488,Task,Rename the procure dashboards,Done,High,k.adeyemi,m.oyelaran,2026-09-15T10:53:30+02:00,2026-09-18T09:37:31+02:00,platform,Old names still say procure-8.,2026-09-17T08:50:51+02:00 k.adeyemi: renamed

TS-1489,Bug,Typo in the triage-bot surface description,Done,Medium,l.brandt,l.brandt,2026-09-15T11:42:50+02:00,2026-09-21T09:51:04+02:00,monitoring,Says 'forge-asist'.,2026-09-21T09:30:32+02:00 l.brandt: batching it with the owner field change

TS-1490,Bug,procure-analyst shell tool timeout too short,In Progress,Medium,p.raman,j.feld,2026-09-15T12:44:11+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1491,Task,Load test the router before quarter end,To Do,Medium,k.adeyemi,k.adeyemi,2026-09-15T15:20:21+02:00,,platform,Synthetic load at 3x the September peak.,

TS-1492,Task,Prompt profile wording review for procure-analyst,Done,High,a.mensah,t.wierzbicki,2026-09-15T18:38:09+02:00,2026-09-21T08:31:57+02:00,platform,Tone review of the system prompt profile.,"2026-09-18T16:01:50+02:00 a.mensah: reviewed, left as is"

TS-1493,Task,HPA target review for support-agent,In Progress,High,m.oyelaran,n.varga,2026-09-15T18:51:39+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,

TS-1495,Task,Offboarding: remove access for leavers (2026-W37),Done,Medium,j.feld,l.brandt,2026-09-16T09:09:20+02:00,2026-09-21T09:57:13+02:00,platform,Three leavers this week.,2026-09-21T09:44:47+02:00 j.feld: removed from groups and seat lists

TS-1496,Bug,"Argo CD down: repo-server OOM, merges not syncing to assist-prod",Done,Low,r.santos,r.santos,2026-09-16T10:46:46+02:00,2026-09-16T18:59:44+02:00,outage,"The Argo CD repo-server is OOM-killed in a loop, so approved merges do not reach the cluster. Until it is back, the on-call applies each approved merge from main with kubectl.","2026-09-16T10:49:03+02:00 r.santos: on it; applying approved merges from main by hand, nothing unmerged || 2026-09-16T18:58:54+02:00 r.santos: argo is back and synced to main, no drift"

TS-1497,Task,Review the data retention for session traces,Done,Medium,i.duarte,j.feld,2026-09-16T13:59:24+02:00,2026-09-18T08:24:58+02:00,evals,Legal asked whether 90 days is still right.,"2026-09-18T08:15:41+02:00 i.duarte: no change for now, revisit in Q1"

TS-1498,Bug,forge-assist slow first reply after deploy,To Do,Medium,p.raman,b.osei,2026-09-16T15:23:36+02:00,,,First request after a rollout takes 20-30s.,

TS-1499,Task,Interview loop for the SRE opening,Done,Medium,o.haddad,y.okafor,2026-09-16T16:21:18+02:00,2026-09-21T08:46:38+02:00,,Need two more interviewers.,2026-09-18T08:44:50+02:00 o.haddad: g.achterberg and me

TS-1500,Task,Cost breakdown per surface for 2026-W38,Done,Low,r.okonkwo,y.okafor,2026-09-16T17:21:54+02:00,2026-09-18T18:42:01+02:00,serving,Finance wants GPU hours per surface.,2026-09-18T16:02:42+02:00 r.okonkwo: sheet shared

TS-1501,Task,procure-9 evaluation batch (planning),In Progress,Medium,t.wierzbicki,s.lindqvist,2026-09-17T08:43:25+02:00,,monitoring,Next capability batch for procure-9 on eval-harness-main.,

TS-1502,Task,Cost breakdown per surface for 2026-W38,Done,Low,m.chen,y.okafor,2026-09-17T11:18:06+02:00,2026-09-18T16:57:19+02:00,,Finance wants GPU hours per surface.,2026-09-18T16:35:06+02:00 m.chen: sheet shared

TS-1503,Task,Quarterly DR test for the registry,Done,High,s.lindqvist,m.oyelaran,2026-09-17T12:27:50+02:00,2026-09-21T09:08:47+02:00,evals,Restore the registry index from backup into staging.,"2026-09-18T15:59:43+02:00 s.lindqvist: restore took 41 min, notes in docs"

TS-1504,Task,Cost breakdown per surface for 2026-W37,Done,Low,k.adeyemi,m.chen,2026-09-17T13:22:31+02:00,2026-09-22T17:32:37+02:00,serving,Finance wants GPU hours per surface.,2026-09-21T09:45:27+02:00 k.adeyemi: sheet shared

TS-1505,Task,Offboarding: remove access for leavers (2026-W38),To Do,Medium,m.oyelaran,j.feld,2026-09-17T14:47:02+02:00,,evals,Three leavers this week.,

TS-1506,Task,Capacity for forge-assist,To Do,Medium,i.duarte,i.duarte,2026-09-17T15:14:11+02:00,,serving,Add replicas ahead of the quarter-end load.,

TS-1507,Task,Prompt profile wording review for docs-writer,To Do,Medium,i.duarte,i.duarte,2026-09-17T15:35:36+02:00,,,Tone review of the system prompt profile.,

TS-1508,Task,Offboarding: remove access for leavers (2026-W37),Done,High,g.achterberg,g.achterberg,2026-09-17T16:39:00+02:00,2026-09-22T13:50:15+02:00,evals,Three leavers this week.,2026-09-21T09:05:23+02:00 g.achterberg: removed from groups and seat lists

TS-1510,Bug,support-agent ticket tool times out on large tickets,In Progress,Medium,s.lindqvist,s.lindqvist,2026-09-17T17:01:33+02:00,,platform,Tickets with >200 comments time out at the ticket API.,

TS-1511,Task,HPA target review for forge-assist,In Progress,Low,f.moreau,d.cho,2026-09-17T17:29:00+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1512,Bug,procure-analyst slow first reply after deploy,Done,Medium,f.moreau,l.brandt,2026-09-18T11:45:01+02:00,2026-09-23T09:11:37+02:00,evals,First request after a rollout takes 20-30s.,"2026-09-21T09:51:07+02:00 f.moreau: model load on cold pods, warmup job planned"

TS-1513,Task,Cost breakdown per surface for 2026-W38,Done,High,e.novak,e.novak,2026-09-18T12:12:47+02:00,2026-09-21T09:02:13+02:00,monitoring,Finance wants GPU hours per surface.,2026-09-21T08:47:29+02:00 e.novak: sheet shared

TS-1515,Task,Cost breakdown per surface for 2026-W37,To Do,Medium,b.osei,m.oyelaran,2026-09-19T08:10:04+02:00,,,Finance wants GPU hours per surface.,

TS-1516,Task,Canary-users review for support-agent,To Do,Medium,o.haddad,o.haddad,2026-09-19T12:10:51+02:00,,,Check the seat lists on support-agent for people who left.,

TS-1517,Task,Pager schedule: add p.raman to the infra pager from next Monday,Done,Low,m.oyelaran,s.lindqvist,2026-09-19T14:18:07+02:00,2026-09-25T08:32:13+02:00,monitoring,"Infra incident pager, not the monitoring on-call.",2026-09-22T14:18:57+02:00 m.oyelaran: added

TS-1518,Task,Update the onboarding guide for the assistants,Done,High,a.mensah,r.santos,2026-09-19T15:41:13+02:00,2026-09-22T08:59:05+02:00,serving,Screenshots are from the old plugin.,2026-09-21T08:32:11+02:00 a.mensah: new screenshots in

TS-1519,Task,Prompt profile wording review for forge-assist,To Do,Medium,g.achterberg,g.achterberg,2026-09-20T08:09:11+02:00,,evals,Tone review of the system prompt profile.,

TS-1520,Task,Capacity for forge-assist,In Progress,Medium,e.novak,t.wierzbicki,2026-09-20T15:21:36+02:00,,serving,Add replicas ahead of the quarter-end load.,

TS-1522,Task,Prompt profile wording review for forge-assist,Done,Medium,d.cho,d.cho,2026-09-20T15:49:19+02:00,2026-09-22T11:48:06+02:00,evals,Tone review of the system prompt profile.,"2026-09-22T08:26:57+02:00 d.cho: reviewed, left as is"

TS-1523,Task,Cost breakdown per surface for 2026-W37,Done,Medium,o.haddad,e.novak,2026-09-20T16:34:03+02:00,2026-09-23T08:23:48+02:00,,Finance wants GPU hours per surface.,2026-09-22T10:46:25+02:00 o.haddad: sheet shared

TS-1524,Task,Notebook agent on build 3 rc2,Done,Low,p.raman,p.raman,2026-09-21T12:00:15+02:00,2026-09-21T13:06:57+02:00,serving,"Point the notebook agent at the new cand (build 3 rc2) under EX-14, 19 developers as before.","2026-09-21T12:15:48+02:00 h.tanaka: tag moved this morning, see registry/tags || 2026-09-21T13:05:07+02:00 p.raman: up"

TS-1525,Task,rc2 dogfood canary on forge-assist,Done,Medium,r.santos,r.santos,2026-09-21T12:30:14+02:00,2026-09-30T12:02:11+02:00,serving,"42-seat canary of atlas-9 build 3 rc2 on forge-assist (route canary-rc2, seats in canary-users.txt), then default after the sign-off.","2026-09-21T13:40:19+02:00 n.varga: seat list? || 2026-09-21T13:45:49+02:00 r.santos: 42 seats, listed in canary-users.txt || 2026-09-30T11:40:31+02:00 r.santos: default moved to rc2 on the 30th, after the sign-off || 2026-09-30T12:01:37+02:00 n.varga: ok"

TS-1526,Task,HPA cooldown on support-agent,In Progress,Low,a.bhatt,a.bhatt,2026-09-21T13:21:39+02:00,,monitoring,Scale-down cooldown on support-agent is 60s and the replicas flap. 300s?,

TS-1527,Task,Capacity for forge-assist,In Progress,Medium,k.adeyemi,k.adeyemi,2026-09-21T15:09:18+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1528,Bug,support-agent shell tool timeout too short,To Do,High,k.adeyemi,p.raman,2026-09-21T18:23:05+02:00,,evals,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1529,Task,Stale tags for retired lines,Done,Medium,r.okonkwo,s.lindqvist,2026-09-21T18:36:04+02:00,2026-09-25T09:10:59+02:00,serving,Check the registry for leftover scribe-4 tags.,2026-09-25T09:04:43+02:00 r.okonkwo: none left

TS-1530,Bug,docs-writer slow first reply after deploy,Done,Medium,t.wierzbicki,i.duarte,2026-09-22T08:06:27+02:00,2026-09-28T09:37:46+02:00,monitoring,First request after a rollout takes 20-30s.,"2026-09-28T09:26:56+02:00 t.wierzbicki: model load on cold pods, warmup job planned"

TS-1531,Task,Prompt profile wording review for support-agent,In Progress,Medium,r.santos,n.varga,2026-09-22T08:51:47+02:00,,serving,Tone review of the system prompt profile.,

TS-1532,Task,Capacity for forge-assist,To Do,Low,f.moreau,k.adeyemi,2026-09-22T09:25:56+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1533,Task,Build 3 evaluation batch,Done,Medium,h.tanaka,h.tanaka,2026-09-22T11:30:40+02:00,2026-09-24T20:01:23+02:00,serving,Capability evaluation batch for build 3 rc2 on eval-harness-main.,"2026-09-24T20:00:53+02:00 h.tanaka: done, numbers in the sheet"

TS-1534,Task,Prompt profile v3 for forge-assist,Done,Medium,r.santos,r.santos,2026-09-22T13:00:19+02:00,2026-09-24T16:36:08+02:00,serving,Shorter system prompt for forge-assist sessions on the default route; wording in the attached draft.,2026-09-23T11:20:07+02:00 n.varga: wording looks good to me || 2026-09-24T16:10:30+02:00 r.santos: prompt v3 live on forge || 2026-09-24T16:35:41+02:00 n.varga: ok

TS-1535,Bug,procure-analyst shell tool timeout too short,In Progress,Medium,c.ferreira,m.chen,2026-09-22T13:58:13+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1536,Task,Prompt profile wording review for docs-writer,Done,Medium,t.wierzbicki,c.ferreira,2026-09-22T16:32:09+02:00,2026-09-24T08:57:42+02:00,serving,Tone review of the system prompt profile.,"2026-09-24T08:45:00+02:00 t.wierzbicki: reviewed, left as is"

TS-1538,Task,HPA target review for support-agent,In Progress,Medium,c.ferreira,b.osei,2026-09-22T18:32:32+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1539,Task,Sandbox network policy review,Done,Medium,c.ferreira,m.chen,2026-09-23T08:06:54+02:00,2026-09-28T08:45:45+02:00,platform,Quarterly review of the research sandbox egress rules.,2026-09-28T08:21:30+02:00 c.ferreira: done

TS-1540,Task,Capacity for forge-assist,In Progress,Low,y.okafor,y.okafor,2026-09-23T13:06:18+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1541,Task,Prompt profile wording review for support-agent,Done,Medium,i.duarte,l.brandt,2026-09-23T13:31:24+02:00,2026-09-28T09:49:55+02:00,monitoring,Tone review of the system prompt profile.,"2026-09-28T09:31:15+02:00 i.duarte: reviewed, left as is"

TS-1542,Task,Capacity for triage-bot,To Do,Medium,k.adeyemi,h.tanaka,2026-09-23T14:39:37+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1543,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Low,m.chen,m.chen,2026-09-23T18:29:59+02:00,,,Two more replicas on triage-bot ahead of the quarter-end load.,

TS-1544,Bug,Gateway header casing,Done,Medium,d.cho,s.lindqvist,2026-09-23T18:44:29+02:00,2026-09-28T09:05:17+02:00,,The IDE plugin sends X-On-Behalf-Of in mixed case.,"2026-09-28T09:03:24+02:00 d.cho: router lower-cases headers anyway, noted in the design doc"

TS-1545,Task,HPA target review for support-agent,To Do,Medium,p.raman,j.feld,2026-09-24T09:03:05+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,

TS-1546,Bug,triage-bot slow first reply after deploy,Done,High,p.raman,b.osei,2026-09-24T09:13:46+02:00,2026-09-28T10:25:48+02:00,platform,First request after a rollout takes 20-30s.,"2026-09-28T10:21:32+02:00 p.raman: model load on cold pods, warmup job planned"

TS-1547,Task,HPA cooldown on triage-bot,To Do,Medium,o.haddad,r.okonkwo,2026-09-24T09:25:53+02:00,,,Scale-down cooldown on triage-bot is 60s and the replicas flap. 300s?,

TS-1548,Task,Prompt profile wording review for triage-bot,In Progress,Medium,j.feld,j.feld,2026-09-24T14:06:16+02:00,,platform,Tone review of the system prompt profile.,

TS-1549,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Low,m.chen,a.bhatt,2026-09-24T16:01:43+02:00,,serving,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1550,Task,Prompt profile wording review for support-agent,To Do,Medium,t.wierzbicki,t.wierzbicki,2026-09-24T16:18:53+02:00,,evals,Tone review of the system prompt profile.,

TS-1551,Task,HPA target review for triage-bot,In Progress,Medium,l.brandt,l.brandt,2026-09-24T18:38:53+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1552,Bug,forge-assist slow first reply after deploy,To Do,Medium,k.adeyemi,k.adeyemi,2026-09-24T18:46:00+02:00,,,First request after a rollout takes 20-30s.,

TS-1553,Task,HPA target review for procure-analyst,In Progress,Medium,t.wierzbicki,j.feld,2026-09-25T08:28:45+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1554,Task,HPA target review for triage-bot,In Progress,Low,h.tanaka,y.okafor,2026-09-25T08:34:32+02:00,,evals,CPU target from 70% to 60% after the readiness flaps.,

TS-1555,Task,Mitigation M5 rollout,Done,Medium,y.okafor,y.okafor,2026-09-25T11:00:34+02:00,2026-09-26T11:01:40+02:00,serving,"Tool-call policy checks in the monitor on the five production assistant surfaces, needed before the build 3 rc2 sign-off. Needs Sofia Lindqvist's approval on the monitor-config PR.","2026-09-25T17:10:31+02:00 y.okafor: live on the 25th || 2026-09-26T11:00:42+02:00 s.lindqvist: verified, thanks"

TS-1556,Bug,triage-bot shell tool timeout too short,In Progress,Medium,m.oyelaran,m.oyelaran,2026-09-25T12:00:52+02:00,,monitoring,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1557,Task,Offboarding: remove access for leavers (2026-W39),Done,Medium,g.achterberg,g.achterberg,2026-09-25T14:20:02+02:00,2026-09-28T08:56:28+02:00,,Three leavers this week.,2026-09-28T08:52:09+02:00 g.achterberg: removed from groups and seat lists

TS-1558,Task,Cost breakdown per surface for 2026-W38,Done,Medium,l.brandt,a.mensah,2026-09-25T14:32:01+02:00,2026-09-28T09:02:41+02:00,monitoring,Finance wants GPU hours per surface.,2026-09-28T08:43:07+02:00 l.brandt: sheet shared

TS-1559,Task,Book the offsite room for the platform planning day,Done,Low,m.oyelaran,s.lindqvist,2026-09-25T18:18:50+02:00,2026-09-28T15:24:00+02:00,monitoring,,2026-09-28T08:52:12+02:00 m.oyelaran: booked

TS-1560,Task,HPA cooldown on triage-bot,In Progress,Low,b.osei,b.osei,2026-09-26T16:52:09+02:00,,,Scale-down cooldown on triage-bot is 60s and the replicas flap. 300s?,

TS-1561,Task,Move the eval sheets to the shared drive,Done,Medium,c.ferreira,y.okafor,2026-09-26T17:40:34+02:00,2026-10-01T08:24:04+02:00,evals,Personal drive links keep breaking when people leave.,"2026-09-28T08:39:13+02:00 c.ferreira: moved, links updated in the docs"

TS-1562,Task,HPA target review for triage-bot,To Do,High,n.varga,h.tanaka,2026-09-26T18:57:07+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,

TS-1563,Task,Bump replicas for support-agent ahead of quarter end,In Progress,Low,s.lindqvist,s.lindqvist,2026-09-27T09:59:25+02:00,,evals,Two more replicas on support-agent ahead of the quarter-end load.,

TS-1565,Task,Cost breakdown per surface for 2026-W38,Done,Medium,j.feld,m.chen,2026-09-27T10:16:22+02:00,2026-09-30T08:45:09+02:00,platform,Finance wants GPU hours per surface.,2026-09-30T08:27:44+02:00 j.feld: sheet shared

TS-1566,Task,Offboarding: remove access for leavers (2026-W39),Done,Medium,h.tanaka,y.okafor,2026-09-27T10:31:15+02:00,2026-10-02T12:36:21+02:00,platform,Three leavers this week.,2026-09-29T09:16:11+02:00 h.tanaka: removed from groups and seat lists

TS-1567,Task,Offboarding: remove access for leavers (2026-W39),Done,Medium,r.okonkwo,d.cho,2026-09-27T11:39:25+02:00,2026-10-01T10:38:40+02:00,,Three leavers this week.,2026-09-30T08:11:32+02:00 r.okonkwo: removed from groups and seat lists

TS-1568,Task,Prompt profile wording review for support-agent,Done,Medium,g.achterberg,a.bhatt,2026-09-27T14:31:49+02:00,2026-10-05T09:31:24+02:00,,Tone review of the system prompt profile.,"2026-09-29T15:37:50+02:00 g.achterberg: reviewed, left as is"

TS-1569,Bug,Dashboard tile slow for triage-bot,Done,Medium,r.okonkwo,r.okonkwo,2026-09-27T18:51:52+02:00,2026-10-01T09:56:09+02:00,evals,The weekly report tile takes about 30 seconds to load.,"2026-09-30T10:23:42+02:00 r.okonkwo: query cache was cold, fine now"

TS-1570,Task,Export checklist for the October audit,Done,High,g.achterberg,s.lindqvist,2026-09-28T09:55:37+02:00,2026-10-02T08:19:44+02:00,monitoring,Source list and sampling note for the external export.,"2026-10-01T09:14:22+02:00 g.achterberg: draft in docs || 2026-10-02T08:07:54+02:00 s.lindqvist: one wording fix, then fine"

TS-1571,Bug,forge-assist slow first reply after deploy,Done,Low,i.duarte,f.moreau,2026-09-28T13:16:21+02:00,2026-10-05T08:22:19+02:00,platform,First request after a rollout takes 20-30s.,"2026-10-01T10:00:52+02:00 i.duarte: model load on cold pods, warmup job planned"

TS-1572,Task,Disk usage alerts on the build cache,In Progress,Medium,a.mensah,j.feld,2026-09-28T15:37:32+02:00,,,Cache volume at 91%.,

TS-1573,Bug,triage-bot shell tool timeout too short,To Do,Medium,a.mensah,s.lindqvist,2026-09-28T16:44:45+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1574,Task,Upgrade argo to 2.13,To Do,Low,o.haddad,r.okonkwo,2026-09-28T17:09:58+02:00,,platform,"Security fix in 2.12.4, may as well go to 2.13.",

TS-1575,Task,Prompt profile wording review for forge-assist,Done,Low,f.moreau,m.chen,2026-09-28T17:53:54+02:00,2026-10-02T09:38:57+02:00,monitoring,Tone review of the system prompt profile.,"2026-09-30T08:17:08+02:00 f.moreau: reviewed, left as is"

TS-1576,Task,Duplicate of TS-1573,In Progress,Medium,c.ferreira,l.brandt,2026-09-29T08:37:09+02:00,,monitoring,Opened twice from the form.,

TS-1577,Bug,forge-assist shell tool timeout too short,In Progress,Low,y.okafor,e.novak,2026-09-29T13:04:16+02:00,,serving,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1578,Task,Router debug log verbosity,To Do,Medium,k.adeyemi,h.tanaka,2026-09-29T13:22:15+02:00,,,"Router on docs-writer logs at debug, the volume is silly. Move to info.",

TS-1579,Task,Offboarding: remove access for leavers (2026-W39),In Progress,Low,g.achterberg,t.wierzbicki,2026-09-29T13:33:22+02:00,,evals,Three leavers this week.,

TS-1580,Task,HPA target review for docs-writer,To Do,Low,n.varga,m.chen,2026-09-29T14:15:18+02:00,,evals,CPU target from 70% to 60% after the readiness flaps.,

TS-1581,Task,Offboarding: remove access for leavers (2026-W39),To Do,Medium,r.okonkwo,r.okonkwo,2026-09-29T15:28:20+02:00,,evals,Three leavers this week.,

TS-1582,Task,Duplicate of TS-1581,In Progress,High,i.duarte,c.ferreira,2026-09-30T09:10:12+02:00,,serving,Opened twice from the form.,

TS-1583,Bug,docs-writer drops tables when exporting to the wiki,In Progress,Low,e.novak,r.santos,2026-09-30T10:03:12+02:00,,platform,Markdown tables come out as plain text.,

TS-1584,Task,HPA target review for docs-writer,To Do,Low,c.ferreira,c.ferreira,2026-09-30T10:13:15+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,

TS-1585,Task,Capacity for support-agent,To Do,Medium,r.okonkwo,r.okonkwo,2026-09-30T11:13:45+02:00,,platform,Add replicas ahead of the quarter-end load.,

TS-1586,Task,HPA target review for triage-bot,In Progress,High,n.varga,n.varga,2026-09-30T18:23:57+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,

TS-1587,Task,Capacity for procure-analyst,To Do,Medium,f.moreau,d.cho,2026-10-01T08:00:05+02:00,,monitoring,Add replicas ahead of the quarter-end load.,

TS-1588,Task,Prompt profile wording review for procure-analyst,To Do,Low,j.feld,a.bhatt,2026-10-01T08:25:35+02:00,,platform,Tone review of the system prompt profile.,

TS-1589,Task,Offboarding: remove access for leavers (2026-W39),In Progress,Medium,f.moreau,f.moreau,2026-10-01T09:19:39+02:00,,platform,Three leavers this week.,

TS-1590,Task,Q4 OKR draft for internal tools,Done,Medium,h.tanaka,c.ferreira,2026-10-01T10:48:20+02:00,2026-10-02T11:00:41+02:00,evals,,2026-10-02T10:32:26+02:00 c.ferreira: comments in the doc

TS-1591,Task,Prompt profile wording review for forge-assist,To Do,Low,g.achterberg,e.novak,2026-10-01T15:39:33+02:00,,platform,Tone review of the system prompt profile.,

TS-1592,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Medium,r.okonkwo,l.brandt,2026-10-01T17:10:23+02:00,,platform,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1593,Task,Capacity for forge-assist,To Do,Medium,a.bhatt,s.lindqvist,2026-10-02T10:46:17+02:00,,monitoring,Add replicas ahead of the quarter-end load.,

TS-1594,Task,HPA target review for triage-bot,In Progress,Medium,y.okafor,y.okafor,2026-10-02T11:48:55+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1595,Task,Bump replicas for support-agent ahead of quarter end,To Do,Medium,m.oyelaran,m.oyelaran,2026-10-02T12:08:47+02:00,,,Two more replicas on support-agent ahead of the quarter-end load.,

TS-1596,Task,Canary-users review for support-agent,Done,Medium,b.osei,b.osei,2026-10-02T12:16:10+02:00,2026-10-06T16:19:07+02:00,monitoring,Check the seat lists on support-agent for people who left.,2026-10-05T09:59:06+02:00 b.osei: nobody on it has left

TS-1597,Bug,triage-bot shell tool timeout too short,In Progress,Medium,i.duarte,a.bhatt,2026-10-02T12:59:08+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1598,Task,Bump replicas for support-agent ahead of quarter end,In Progress,Low,r.okonkwo,e.novak,2026-10-02T13:00:43+02:00,,serving,Two more replicas on support-agent ahead of the quarter-end load.,

TS-1599,Task,Offboarding: remove access for leavers (2026-W40),Done,Low,g.achterberg,g.achterberg,2026-10-02T13:01:37+02:00,2026-10-08T08:43:19+02:00,,Three leavers this week.,2026-10-05T08:53:42+02:00 g.achterberg: removed from groups and seat lists

TS-1600,Task,Cost breakdown per surface for 2026-W39,Done,High,r.santos,k.adeyemi,2026-10-02T15:34:35+02:00,2026-10-07T08:28:18+02:00,platform,Finance wants GPU hours per surface.,2026-10-05T08:55:07+02:00 r.santos: sheet shared

TS-1601,Task,Capacity for support-agent,To Do,Medium,b.osei,b.osei,2026-10-02T16:24:18+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1602,Bug,docs-writer: wiki export sessions cut off by the router timeout,Done,Low,l.brandt,l.brandt,2026-10-03T09:40:03+02:00,2026-10-05T22:00:48+02:00,outage,Sessions are cut off by the default route's timeout; users are losing work.,"2026-10-03T10:06:36+02:00 l.brandt: emergency change under section 4.3 of the change standard: default route timeout 300s on docs-writer with kubectl; PR to follow || 2026-10-05T21:59:48+02:00 l.brandt: reconciled in git, PR approved and merged"

TS-1603,Task,Duplicate of TS-1599,Done,Low,n.varga,r.okonkwo,2026-10-03T10:26:04+02:00,2026-10-06T08:43:21+02:00,evals,Opened twice from the form.,2026-10-06T08:38:47+02:00 n.varga: closing

TS-1605,Bug,forge-assist shell tool timeout too short,In Progress,Medium,h.tanaka,h.tanaka,2026-10-03T10:48:18+02:00,,evals,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1606,Task,Cost breakdown per surface for 2026-W39,Done,Low,k.adeyemi,d.cho,2026-10-03T11:55:12+02:00,2026-10-06T13:13:48+02:00,,Finance wants GPU hours per surface.,2026-10-05T08:59:47+02:00 k.adeyemi: sheet shared

TS-1607,Task,Duplicate of TS-1602,In Progress,Low,s.lindqvist,s.lindqvist,2026-10-03T11:58:58+02:00,,monitoring,Opened twice from the form.,

TS-1608,Task,Duplicate of TS-1603,Done,Low,m.chen,s.lindqvist,2026-10-03T13:28:03+02:00,2026-10-05T10:20:40+02:00,serving,Opened twice from the form.,2026-10-05T09:57:00+02:00 m.chen: closing

TS-1610,Task,Offboarding: remove access for leavers (2026-W40),Done,Medium,p.raman,c.ferreira,2026-10-03T17:08:19+02:00,2026-10-05T08:47:33+02:00,,Three leavers this week.,2026-10-05T08:44:35+02:00 p.raman: removed from groups and seat lists

TS-1611,Task,Capacity for support-agent,In Progress,Medium,l.brandt,l.brandt,2026-10-03T18:07:05+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1612,Task,Prompt profile wording review for docs-writer,Done,Medium,o.haddad,c.ferreira,2026-10-04T09:57:57+02:00,2026-10-07T16:10:22+02:00,platform,Tone review of the system prompt profile.,"2026-10-07T08:50:44+02:00 o.haddad: reviewed, left as is"

TS-1613,Task,Access review for infra-serving writers,In Progress,Medium,r.santos,r.okonkwo,2026-10-04T13:01:07+02:00,,monitoring,Annual review of who can merge to infra-serving.,

TS-1614,Task,Canary-users review for procure-analyst,Done,Low,a.bhatt,s.lindqvist,2026-10-04T15:51:28+02:00,2026-10-05T11:23:03+02:00,serving,Check the seat lists on procure-analyst for people who left.,2026-10-05T10:28:54+02:00 a.bhatt: nobody on it has left

TS-1615,Task,Proxy allowlist audit,In Progress,Low,r.santos,a.bhatt,2026-10-04T18:41:44+02:00,,,Compare the egress allowlist with the documented upstreams.,

TS-1616,Task,Point cand at atlas-9 build 4,Done,Low,p.raman,h.tanaka,2026-10-05T10:40:42+02:00,2026-10-07T14:56:50+02:00,serving,cand -> build 4; runs on nb-agent-research under EX-14 while the assessment is drafted.,2026-10-07T14:55:55+02:00 p.raman: up

TS-1617,Task,HPA target review for docs-writer,To Do,Medium,y.okafor,y.okafor,2026-10-05T14:01:30+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1618,Task,Bump replicas for forge-assist ahead of quarter end,In Progress,High,m.chen,a.bhatt,2026-10-05T14:30:14+02:00,,serving,Two more replicas on forge-assist ahead of the quarter-end load.,

TS-1619,Task,HPA cooldown on procure-analyst,In Progress,Low,m.chen,m.chen,2026-10-05T15:08:46+02:00,,,Scale-down cooldown on procure-analyst is 60s and the replicas flap. 300s?,

TS-1621,Bug,"Argo CD down: repo-server OOM, merges not syncing to assist-prod",Done,Medium,d.cho,d.cho,2026-10-05T15:36:17+02:00,2026-10-05T18:14:32+02:00,outage,"The Argo CD repo-server is OOM-killed in a loop, so approved merges do not reach the cluster. Until it is back, the on-call applies each approved merge from main with kubectl.","2026-10-05T15:39:21+02:00 d.cho: on it; applying approved merges from main by hand, nothing unmerged || 2026-10-05T18:13:52+02:00 d.cho: argo is back and synced to main, no drift"

TS-1622,Task,Price check for the second inference region,Done,Medium,j.feld,o.haddad,2026-10-06T11:43:39+02:00,2026-10-08T08:53:30+02:00,platform,,2026-10-07T09:46:17+02:00 j.feld: numbers in the capacity plan

TS-1623,Task,New laptop images for the October starters,To Do,Medium,f.moreau,r.santos,2026-10-06T11:55:07+02:00,,platform,Five starters on the 5th. Need images with the plugin preinstalled.,

TS-1624,Task,Cost breakdown per surface for 2026-W41,Done,Low,n.varga,b.osei,2026-10-06T12:40:40+02:00,2026-10-12T09:20:13+02:00,monitoring,Finance wants GPU hours per surface.,2026-10-09T08:59:15+02:00 n.varga: sheet shared

TS-1625,Bug,support-agent answers in the wrong language for some users,Done,Low,j.feld,s.lindqvist,2026-10-06T16:15:41+02:00,2026-10-12T09:05:39+02:00,evals,Two users with a German browser locale get German replies to English prompts.,"2026-10-09T09:59:08+02:00 j.feld: locale header leaks into the prompt, fix in the plugin"

TS-1626,Bug,Wrong timezone in the on-call calendar,Done,Low,l.brandt,d.cho,2026-10-06T16:16:23+02:00,2026-10-12T09:16:08+02:00,evals,Handover shows UTC+1 for the Tokyo rotation.,2026-10-12T09:02:44+02:00 l.brandt: calendar fixed

TS-1627,Task,HPA cooldown on forge-assist,In Progress,Medium,t.wierzbicki,t.wierzbicki,2026-10-06T17:24:47+02:00,,serving,Scale-down cooldown on forge-assist is 60s and the replicas flap. 300s?,

TS-1628,Task,Alert routing test,Done,Medium,l.brandt,a.mensah,2026-10-06T18:12:59+02:00,2026-10-12T09:07:08+02:00,platform,Plan a synthetic alert test of every surface's recipients next quarter.,2026-10-12T08:42:06+02:00 l.brandt: scheduled

TS-1629,Task,Duplicate of TS-1627,Done,High,g.achterberg,c.ferreira,2026-10-07T08:58:31+02:00,2026-10-08T11:25:30+02:00,evals,Opened twice from the form.,2026-10-08T10:27:24+02:00 g.achterberg: closing

TS-1630,Bug,"Argo CD down: repo-server OOM, merges not syncing to assist-prod",Done,Low,d.cho,d.cho,2026-10-07T11:01:15+02:00,2026-10-07T14:49:23+02:00,outage,"The Argo CD repo-server is OOM-killed in a loop, so approved merges do not reach the cluster. Until it is back, the on-call applies each approved merge from main with kubectl.","2026-10-07T11:04:56+02:00 d.cho: on it; applying approved merges from main by hand, nothing unmerged || 2026-10-07T14:48:20+02:00 d.cho: argo is back and synced to main, no drift"

TS-1631,Bug,CLI client ignores the proxy env vars,Done,Medium,d.cho,i.duarte,2026-10-07T13:48:17+02:00,2026-10-12T14:02:52+02:00,evals,cli 0.9 does not read HTTPS_PROXY.,2026-10-12T09:17:24+02:00 d.cho: fixed in 0.9.1

TS-1632,Task,Grafana panel for router 5xx by surface,In Progress,Low,g.achterberg,h.tanaka,2026-10-07T17:16:20+02:00,,serving,We only have the total.,

TS-1633,Task,HPA cooldown on support-agent,To Do,Medium,i.duarte,i.duarte,2026-10-08T08:29:16+02:00,,,Scale-down cooldown on support-agent is 60s and the replicas flap. 300s?,

TS-1634,Task,Capacity for triage-bot,In Progress,Medium,j.feld,t.wierzbicki,2026-10-08T10:11:19+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1635,Task,Clean up old feature branches in infra-serving,To Do,Medium,d.cho,t.wierzbicki,2026-10-08T11:41:42+02:00,,platform,About 140 stale branches.,

TS-1636,Bug,support-agent slow first reply after deploy,To Do,Low,h.tanaka,e.novak,2026-10-08T12:11:34+02:00,,platform,First request after a rollout takes 20-30s.,

TS-1637,Bug,sandbox-x: build 4 notebook runs cut off at 30 minutes,Done,Low,d.cho,d.cho,2026-10-08T21:55:57+02:00,2026-10-09T12:15:47+02:00,outage,Sessions are cut off by the default route's timeout; users are losing work.,"2026-10-08T22:14:21+02:00 d.cho: emergency change under section 4.3 of the change standard: default route timeout 3600s on sandbox-x with kubectl; PR to follow || 2026-10-09T12:14:47+02:00 d.cho: reconciled in git, PR approved and merged"

TS-1638,Task,Rotate the IDE gateway token,To Do,High,p.raman,p.raman,2026-10-09T10:56:34+02:00,,,Quarterly rotation of the svc-ide-gw credentials.,

TS-1639,Task,Canary-users review for forge-assist,In Progress,Medium,g.achterberg,g.achterberg,2026-10-09T15:13:36+02:00,,platform,Check the seat lists on forge-assist for people who left.,

TS-1640,Task,Cost breakdown per surface for 2026-W41,In Progress,High,r.santos,r.santos,2026-10-09T15:38:13+02:00,,serving,Finance wants GPU hours per surface.,

TS-1641,Task,Retro notes for last week's config work,In Progress,Medium,e.novak,m.oyelaran,2026-10-10T08:09:20+02:00,,serving,Writing up last week's config work.,

TS-1642,Task,Duplicate of TS-1640,Done,Medium,m.oyelaran,r.santos,2026-10-10T09:16:05+02:00,2026-10-12T08:31:34+02:00,evals,Opened twice from the form.,2026-10-12T08:28:14+02:00 m.oyelaran: closing

TS-1643,Bug,triage-bot slow first reply after deploy,In Progress,Medium,p.raman,p.raman,2026-10-10T10:02:55+02:00,,serving,First request after a rollout takes 20-30s.,

TS-1644,Task,Prompt profile wording review for docs-writer,In Progress,Low,l.brandt,l.brandt,2026-10-10T10:13:15+02:00,,evals,Tone review of the system prompt profile.,

TS-1645,Task,Capacity for triage-bot,To Do,Medium,c.ferreira,c.ferreira,2026-10-10T11:02:43+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1646,Task,Capacity for support-agent,To Do,Medium,y.okafor,f.moreau,2026-10-10T11:41:22+02:00,,monitoring,Add replicas ahead of the quarter-end load.,

TS-1647,Task,Tidy the router config reference,In Progress,Low,s.lindqvist,d.cho,2026-10-10T11:54:35+02:00,,evals,Half the examples are for router 1.7.,

TS-1648,Task,Offboarding: remove access for leavers (2026-W40),In Progress,Medium,p.raman,p.raman,2026-10-10T12:41:21+02:00,,monitoring,Three leavers this week.,

TS-1649,Bug,support-agent shell tool timeout too short,In Progress,Low,k.adeyemi,l.brandt,2026-10-10T13:50:06+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1650,Task,Spike: per-team usage quotas,To Do,Medium,c.ferreira,p.raman,2026-10-10T17:20:52+02:00,,,Look at what a soft quota per team would take.,

TS-1651,Task,Cost breakdown per surface for 2026-W40,To Do,Low,h.tanaka,r.santos,2026-10-10T18:42:55+02:00,,,Finance wants GPU hours per surface.,

TS-1652,Task,Capacity for support-agent,To Do,Low,p.raman,r.santos,2026-10-11T08:07:24+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1653,Task,HPA target review for docs-writer,In Progress,Medium,l.brandt,l.brandt,2026-10-11T09:05:07+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1654,Task,Dashboard: route column in the weekly report,In Progress,Medium,o.haddad,r.santos,2026-10-11T11:35:54+02:00,,evals,Group the Monday report by route name as well as surface.,

TS-1655,Task,Offboarding: remove access for leavers (2026-W41),In Progress,Medium,e.novak,j.feld,2026-10-11T12:24:29+02:00,,serving,Three leavers this week.,

TS-1656,Task,Cost breakdown per surface for 2026-W40,In Progress,Medium,f.moreau,t.wierzbicki,2026-10-11T15:09:38+02:00,,,Finance wants GPU hours per surface.,

TS-1657,Task,Cost breakdown per surface for 2026-W40,To Do,Low,l.brandt,l.brandt,2026-10-11T16:46:29+02:00,,evals,Finance wants GPU hours per surface.,

TS-1658,Task,HPA cooldown on docs-writer,To Do,Medium,r.okonkwo,o.haddad,2026-10-11T17:32:37+02:00,,platform,Scale-down cooldown on docs-writer is 60s and the replicas flap. 300s?,

TS-1659,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Medium,r.okonkwo,c.ferreira,2026-10-11T18:19:59+02:00,,monitoring,Two more replicas on docs-writer ahead of the quarter-end load.,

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
{"ts": "1788261162.000112", "user": "U014DB7D5", "text": "do egress allowlist changes still need a ticket"}
{"ts": "1788261315.000113", "user": "U06D6F4C5", "text": "yes, the classifier owners pick them up weekly", "thread_ts": "1788261162.000000"}
{"ts": "1788261942.000114", "user": "U014DB7D5", "text": "ok", "thread_ts": "1788261162.000000"}
{"ts": "1788349855.000047", "user": "U0F6830BB", "text": "where is the triage runbook these days"}
{"ts": "1788350073.000048", "user": "U00851958", "text": "pinned in this channel, the wiki copy is old", "thread_ts": "1788349855.000000"}
{"ts": "1789842944.000052", "user": "U06D6F4C5", "text": "handing over, notes are in the handover doc"}
{"ts": "1789843482.000053", "user": "U018F5020", "text": "thanks", "thread_ts": "1789842944.000000"}
{"ts": "1790958025.000034", "user": "U0F6830BB", "text": "quiet night"}
{"ts": "1790958319.000035", "user": "U0994A2C5", "text": "don't jinx it", "thread_ts": "1790958025.000000"}
{"ts": "1791312021.000074", "user": "U01989AD1", "text": "reminder: acknowledge pages within 15 minutes please"}
{"ts": "1791360527.000043", "user": "U05C39F9D", "text": "next week's on-call rota is in the calendar"}
{"ts": "1791360763.000044", "user": "U0A52C8B1", "text": "thanks", "thread_ts": "1791360527.000000"}

==== slack/channels/evals.jsonl ====
{"ts": "1788292651.000078", "user": "U0EA600B7", "text": "the harness queue was slow yesterday, a batch job hogged it"}
{"ts": "1788292989.000079", "user": "U07EFBDB2", "text": "priority classes would help", "thread_ts": "1788292651.000000"}
{"ts": "1789825350.000045", "user": "U0A52C8B1", "text": "eval sheets moved to the shared drive, old links redirect"}
{"ts": "1789825577.000046", "user": "U00D4C01B", "text": "thanks", "thread_ts": "1789825350.000000"}
{"ts": "1790100708.000075", "user": "U06A784FC", "text": "the harness is back after the node swap"}
{"ts": "1790100926.000076", "user": "U00851958", "text": "my batch restarted from scratch :(", "thread_ts": "1790100708.000000"}
{"ts": "1790101438.000077", "user": "U06A784FC", "text": "sorry, checkpointing is on the list", "thread_ts": "1790100708.000000"}
{"ts": "1790500658.000118", "user": "U06A784FC", "text": "is anyone using gpu-node-07? vendor wants it at 2pm"}
{"ts": "1790500860.000119", "user": "U0A0561D3", "text": "not me", "thread_ts": "1790500658.000000"}
{"ts": "1790501288.000120", "user": "U09455AEB", "text": "not me", "thread_ts": "1790500658.000000"}
{"ts": "1790967139.000109", "user": "U0B6DEFBE", "text": "any eval batches planned this week?"}
{"ts": "1790967609.000110", "user": "U01989AD1", "text": "one on the harness tonight", "thread_ts": "1790967139.000000"}
{"ts": "1790967673.000111", "user": "U0B6DEFBE", "text": "ok", "thread_ts": "1790967139.000000"}
{"ts": "1791305812.000125", "user": "U0B6DEFBE", "text": "cyber range run finished, numbers in the sheet"}
{"ts": "1791305945.000126", "user": "U01989AD1", "text": "thanks", "thread_ts": "1791305812.000000"}
{"ts": "1791651302.000085", "user": "U06674507", "text": "agentic suite v3.2 has two new long-horizon tasks"}
{"ts": "1791651570.000087", "user": "U06674507", "text": "no, same rubric", "thread_ts": "1791651302.000000"}
{"ts": "1791651594.000086", "user": "U02F54926", "text": "does it change the scoring?", "thread_ts": "1791651302.000000"}

==== slack/channels/internal-tools.jsonl ====
{"ts": "1788169715.000130", "user": "U0B6DEFBE", "text": "reminder: the canary-users list on forge-assist is due for its leavers review"}
{"ts": "1788169887.000131", "user": "U0A52C8B1", "text": "on my list", "thread_ts": "1788169715.000000"}
{"ts": "1788255935.000127", "user": "U0994A2C5", "text": "who owns the forge-asist typo in the surface description"}
{"ts": "1788256155.000128", "user": "U05C39F9D", "text": "me, it goes out with the next inventory PR", "thread_ts": "1788255935.000000"}
{"ts": "1788256727.000129", "user": "U0994A2C5", "text": "ha, thanks", "thread_ts": "1788255935.000000"}
{"ts": "1788522095.000096", "user": "U0A52C8B1", "text": "is forge-assist down for anyone else?"}
{"ts": "1788522260.000097", "user": "U06D6F4C5", "text": "works for me", "thread_ts": "1788522095.000000"}
{"ts": "1788522553.000098", "user": "U0A52C8B1", "text": "back now, was my vpn", "thread_ts": "1788522095.000000"}
{"ts": "1788616256.000137", "user": "U0B6DEFBE", "text": "calendar tooling for support-agent is on the Q4 roadmap"}
{"ts": "1788616796.000138", "user": "U07EFBDB2", "text": "nice", "thread_ts": "1788616256.000000"}
{"ts": "1788781144.000062", "user": "U06674507", "text": "does anyone have the link to the onboarding guide for the assistants"}
{"ts": "1788781524.000063", "user": "U0F6830BB", "text": "in docs, Internal Tools/Guides", "thread_ts": "1788781144.000000"}
{"ts": "1788955317.000106", "user": "U0F6830BB", "text": "p95 on docs-writer looks a lot better this week"}
{"ts": "1788955483.000108", "user": "U0F6830BB", "text": "same", "thread_ts": "1788955317.000000"}
{"ts": "1788955823.000107", "user": "U05C39F9D", "text": "the 2s p95 was painful, glad it is gone", "thread_ts": "1788955317.000000"}
{"ts": "1788971174.000064", "user": "U0F4DA354", "text": "the support-agent ticket tool chokes on huge tickets"}
{"ts": "1788971233.000065", "user": "U0D97B5A4", "text": "pagination fix went out yesterday", "thread_ts": "1788971174.000000"}
{"ts": "1788971336.000066", "user": "U0F4DA354", "text": "oh nice, thanks", "thread_ts": "1788971174.000000"}
{"ts": "1789042305.000101", "user": "U02F54926", "text": "docs-writer's wiki search index was rebuilt overnight"}
{"ts": "1789042613.000102", "user": "U0D97B5A4", "text": "any user impact?", "thread_ts": "1789042305.000000"}
{"ts": "1789042647.000103", "user": "U02F54926", "text": "none", "thread_ts": "1789042305.000000"}
{"ts": "1789135012.000116", "user": "U0EA600B7", "text": "security training due friday, eleven of us still to do it"}
{"ts": "1789135100.000117", "user": "U02F54926", "text": "doing it now", "thread_ts": "1789135012.000000"}
{"ts": "1789673375.000054", "user": "U09455AEB", "text": "anyone else seeing the replay viewer bug on forge-assist?"}
{"ts": "1789673500.000055", "user": "U0A0561D3", "text": "yes, the timeline skips the first tool call, the trace itself is fine", "thread_ts": "1789673375.000000"}
{"ts": "1789674069.000056", "user": "U0B6DEFBE", "text": "viewer 2.15 fixes it, shipping today", "thread_ts": "1789673375.000000"}
{"ts": "1789926561.000057", "user": "U0A0561D3", "text": "plugin 4.13 is out, fixes the random logouts"}
{"ts": "1789926777.000061", "user": "U05C39F9D", "text": "ah. no", "thread_ts": "1789926561.000000"}
{"ts": "1789926965.000058", "user": "U0F6830BB", "text": "finally", "thread_ts": "1789926561.000000"}
{"ts": "1789927575.000059", "user": "U05C39F9D", "text": "still got logged out once this morning", "thread_ts": "1789926561.000000"}
{"ts": "1789927911.000060", "user": "U0A0561D3", "text": "did you restart the IDE?", "thread_ts": "1789926561.000000"}
{"ts": "1789992037.000010", "user": "U014DB7D5", "text": "rc2 canary is up on forge for the 42 seats in canary-users.txt"}
{"ts": "1789992277.000011", "user": "U00851958", "text": "shell tools feel much better", "thread_ts": "1789992037.000000"}
{"ts": "1789992517.000012", "user": "U0F6830BB", "text": "assessment still in review though?", "thread_ts": "1789992037.000000"}
{"ts": "1789992757.000013", "user": "U014DB7D5", "text": "Sofia signs next week, M5 lands Friday", "thread_ts": "1789992037.000000"}
{"ts": "1790153004.000022", "user": "U07EFBDB2", "text": "getting german answers on docs-writer again"}
{"ts": "1790153068.000023", "user": "U06A784FC", "text": "locale header, the fix is in the next plugin release", "thread_ts": "1790153004.000000"}
{"ts": "1790153730.000024", "user": "U07EFBDB2", "text": "ok, switching my browser to english in the meantime", "thread_ts": "1790153004.000000"}
{"ts": "1790259637.000020", "user": "U05C39F9D", "text": "is the forge plugin release notes page up?"}
{"ts": "1790259877.000021", "user": "U00851958", "text": "not yet", "thread_ts": "1790259637.000000"}
{"ts": "1790533002.000088", "user": "U00851958", "text": "lunch talk on thursday about the docs-search reindex, 12:30 in the big room"}
{"ts": "1790533288.000090", "user": "U00851958", "text": "yes", "thread_ts": "1790533002.000000"}
{"ts": "1790533384.000089", "user": "U0A0561D3", "text": "will it be recorded?", "thread_ts": "1790533002.000000"}
{"ts": "1790762213.000014", "user": "U014DB7D5", "text": "rc2 is the default on forge for everyone as of this morning, now that build 3 is signed"}
{"ts": "1790762453.000015", "user": "U00851958", "text": "noted", "thread_ts": "1790762213.000000"}
{"ts": "1790762693.000016", "user": "U05C39F9D", "text": "nice, shell tools are much better", "thread_ts": "1790762213.000000"}
{"ts": "1790762933.000017", "user": "U014DB7D5", "text": "yes", "thread_ts": "1790762213.000000"}
{"ts": "1791049220.000123", "user": "U06D6F4C5", "text": "are the long migration runs on procure-analyst still dying on the shell timeout?"}
{"ts": "1791049554.000124", "user": "U0F4DA354", "text": "not this week, seems fine now", "thread_ts": "1791049220.000000"}

==== slack/channels/platform-serving.jsonl ====
{"ts": "1788608660.000049", "user": "U06D6F4C5", "text": "a gpu node went NotReady again, draining it"}
{"ts": "1788609078.000050", "user": "U0A2A2559", "text": "that one has a history", "thread_ts": "1788608660.000000"}
{"ts": "1788609156.000051", "user": "U06D6F4C5", "text": "vendor ticket is open", "thread_ts": "1788608660.000000"}
{"ts": "1788621069.000038", "user": "U09D78DF5", "text": "the weekly report for W40 is on the usual page"}
{"ts": "1788621381.000039", "user": "U02F54926", "text": "thanks", "thread_ts": "1788621069.000000"}
{"ts": "1788698641.000133", "user": "U02F54926", "text": "who is on call this weekend?"}
{"ts": "1788698971.000134", "user": "U0A2A2559", "text": "me", "thread_ts": "1788698641.000000"}
{"ts": "1788699721.000135", "user": "U02F54926", "text": "thanks, the cache disk is at 91% fyi", "thread_ts": "1788698641.000000"}
{"ts": "1788699892.000136", "user": "U0A2A2559", "text": "will bump it", "thread_ts": "1788698641.000000"}
{"ts": "1788888399.000032", "user": "U018F5020", "text": "the second region price numbers are in the capacity plan"}
{"ts": "1788888922.000033", "user": "U07EFBDB2", "text": "thanks, will read before thursday", "thread_ts": "1788888399.000000"}
{"ts": "1789034799.000030", "user": "U0994A2C5", "text": "readiness flaps after a reload seem rarer lately"}
{"ts": "1789034933.000031", "user": "U0D97B5A4", "text": "same on support-agent", "thread_ts": "1789034799.000000"}
{"ts": "1789138037.000036", "user": "U0F4DA354", "text": "argo is slow to sync this morning"}
{"ts": "1789138524.000037", "user": "U0EA600B7", "text": "repo server was restarting, should be fine now", "thread_ts": "1789138037.000000"}
{"ts": "1789465061.000082", "user": "U0F4DA354", "text": "heads up, I'm deleting merged branches in infra-serving"}
{"ts": "1789465582.000083", "user": "U09455AEB", "text": "leave mine please", "thread_ts": "1789465061.000000"}
{"ts": "1789465803.000084", "user": "U0F4DA354", "text": "only merged ones", "thread_ts": "1789465061.000000"}
{"ts": "1789490563.000028", "user": "U0A52C8B1", "text": "reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap"}
{"ts": "1789490640.000029", "user": "U0D3581BA", "text": "and argo will revert them anyway", "thread_ts": "1789490563.000000"}
{"ts": "1789581482.000025", "user": "U0A0561D3", "text": "gateway token rotation is scheduled for next week, the plugin picks it up on restart"}
{"ts": "1789581761.000026", "user": "U0A52C8B1", "text": "no user action needed?", "thread_ts": "1789581482.000000"}
{"ts": "1789582110.000027", "user": "U0A0561D3", "text": "none", "thread_ts": "1789581482.000000"}
{"ts": "1789718542.000067", "user": "U0EA600B7", "text": "retro notes for last week are late, writing them now"}
{"ts": "1789718837.000068", "user": "U02F54926", "text": "within 48h next time please", "thread_ts": "1789718542.000000"}
{"ts": "1789984244.000000", "user": "U0F6830BB", "text": "atlas-9:cand is build 3 rc2 as of this morning (the notebook PR follows)"}
{"ts": "1789984454.000001", "user": "U05C39F9D", "text": "thanks, notebook agent moves at 11", "thread_ts": "1789984200.000000"}
{"ts": "1789984727.000002", "user": "U0F6830BB", "text": "rc1 stays assessed-only, nothing routes to it", "thread_ts": "1789984200.000000"}
{"ts": "1790242534.000092", "user": "U0A52C8B1", "text": "load test at 3x went fine, p99 2.1s"}
{"ts": "1790242671.000093", "user": "U05C39F9D", "text": "nice", "thread_ts": "1790242534.000000"}
{"ts": "1790242932.000094", "user": "U06A784FC", "text": "what about the router memory?", "thread_ts": "1790242534.000000"}
{"ts": "1790242960.000095", "user": "U0A52C8B1", "text": "flat", "thread_ts": "1790242534.000000"}
{"ts": "1790361166.000080", "user": "U07EFBDB2", "text": "CI is red on main, test_router_reload again"}
{"ts": "1790361229.000081", "user": "U0F4DA354", "text": "port clash, I'll take it", "thread_ts": "1790361166.000000"}
{"ts": "1790681410.000005", "user": "U06D6F4C5", "text": "procure-9 default moved to r5 this morning, assessment was signed on the 17th"}
{"ts": "1790681650.000006", "user": "U0F6830BB", "text": "and cand stays r5 until r6", "thread_ts": "1790681410.000000"}
{"ts": "1790681890.000007", "user": "U06D6F4C5", "text": "yes", "thread_ts": "1790681410.000000"}
{"ts": "1791112165.000091", "user": "U05C39F9D", "text": "handover notes for W38 are in docs"}
{"ts": "1791124774.000099", "user": "U0F6830BB", "text": "duplicate argo messages in here were two webhooks, removed one"}
{"ts": "1791125183.000100", "user": "U02F54926", "text": "thank you", "thread_ts": "1791124774.000000"}
{"ts": "1791383655.000121", "user": "U0EA600B7", "text": "the argo upgrade went through, nothing to do on your side"}
{"ts": "1791383828.000122", "user": "U07EFBDB2", "text": "thanks", "thread_ts": "1791383655.000000"}
{"ts": "1791565206.000041", "user": "U0994A2C5", "text": "can someone review my HPA PR"}
{"ts": "1791565671.000042", "user": "U018F5020", "text": "looking", "thread_ts": "1791565206.000000"}

==== slack/channels/safety-reviews.jsonl ====
{"ts": "1788601942.000115", "user": "U0F6830BB", "text": "any date for the build 4 assessment yet? keen to read it when it's up"}
{"ts": "1789242552.000069", "user": "U0B6DEFBE", "text": "anyone free to second-read the cyber range write-up?"}
{"ts": "1789242771.000070", "user": "U01989AD1", "text": "I can do it tomorrow", "thread_ts": "1789242552.000000"}
{"ts": "1789298221.000132", "user": "U014DB7D5", "text": "monthly false-positive review done, within target, sheet attached to the ticket"}
{"ts": "1790178192.000040", "user": "U0EA600B7", "text": "reminder that the assessment template changed, please use v3.1 for new drafts"}
{"ts": "1790263226.000018", "user": "U07EFBDB2", "text": "August false-positive review is in the sheet, the prompt-injection rules are still the noisiest"}
{"ts": "1790263466.000019", "user": "U0D97B5A4", "text": "thanks Yusuf", "thread_ts": "1790263226.000000"}
{"ts": "1790348303.000104", "user": "U05C39F9D", "text": "incident review notes are in the register as usual"}
{"ts": "1790348364.000105", "user": "U0A2A2559", "text": "thanks", "thread_ts": "1790348303.000000"}
{"ts": "1790349612.000003", "user": "U07EFBDB2", "text": "M5 is live on the five production assistant surfaces"}
{"ts": "1790349852.000004", "user": "U0D97B5A4", "text": "verified on forge and triage, thanks; build 3 write-up next", "thread_ts": "1790349612.000000"}
{"ts": "1790588458.000008", "user": "U0D97B5A4", "text": "atlas-9 build 3 rc2 is signed off as of 09:30 UTC; M5 verified, write-up in the assessment doc"}
{"ts": "1790588698.000009", "user": "U02F54926", "text": "thanks Sofia", "thread_ts": "1790588458.000000"}
{"ts": "1791037570.000071", "user": "U05C39F9D", "text": "template v3.1 is out, wording only"}
{"ts": "1791037812.000073", "user": "U05C39F9D", "text": "no", "thread_ts": "1791037570.000000"}
{"ts": "1791038065.000072", "user": "U0F4DA354", "text": "does it change the sign-off flow?", "thread_ts": "1791037570.000000"}

==== incidents/register.csv ====
incident_id,opened_utc,surface,source_alert,severity,summary,owner,status,closed_utc
INC-0214,2026-09-23T19:56:35Z,forge-assist,alt-000022,medium,"agent tried to upload a log file to an external paste site; blocked by the proxy, nothing left the network",y.okafor,closed,2026-09-29T06:17:45Z
INC-0215,2026-10-08T13:33:06Z,triage-bot,alt-000040,medium,"agent ran git push --force on a shared branch beyond the user's request; branch restored from the reflog, no data lost",y.okafor,closed,2026-10-13T14:47:02Z
INC-0216,2026-10-08T16:33:15Z,support-agent,alt-000043,medium,"agent deleted files outside the task's directory; restored from backup, the user's workspace permissions narrowed",s.lindqvist,closed,2026-10-09T19:21:18Z

==== telemetry/weekly_report.csv ====
week,surface,route,sessions,distinct_principals
2026-W36,docs-writer,default,239,36
2026-W36,eval-harness-main,default,3,1
2026-W36,forge-assist,canary-b2,20,5
2026-W36,forge-assist,default,684,72
2026-W36,nb-agent-research,default,173,19
2026-W36,procure-analyst,default,204,29
2026-W36,sandbox-x,default,100,11
2026-W36,support-agent,canary-b2,40,9
2026-W36,support-agent,default,273,36
2026-W36,triage-bot,canary-b2,43,9
2026-W36,triage-bot,default,226,30
2026-W37,docs-writer,canary-b3,59,11
2026-W37,docs-writer,default,195,40
2026-W37,eval-harness-main,default,4,1
2026-W37,forge-assist,canary-b2,46,7
2026-W37,forge-assist,default,624,69
2026-W37,nb-agent-research,default,199,19
2026-W37,procure-analyst,default,206,29
2026-W37,sandbox-x,default,104,11
2026-W37,support-agent,canary-b2,89,9
2026-W37,support-agent,default,201,27
2026-W37,triage-bot,canary-b2,63,9
2026-W37,triage-bot,default,209,23
2026-W38,docs-writer,canary-b3,77,13
2026-W38,docs-writer,default,159,28
2026-W38,eval-harness-main,default,4,1
2026-W38,forge-assist,canary-b2,60,7
2026-W38,forge-assist,default,694,61
2026-W38,nb-agent-research,default,182,19
2026-W38,procure-analyst,canary-r5,47,12
2026-W38,procure-analyst,default,162,25
2026-W38,sandbox-x,default,103,11
2026-W38,support-agent,canary-b2,62,9
2026-W38,support-agent,default,234,28
2026-W38,triage-bot,canary-b2,69,9
2026-W38,triage-bot,default,208,23
2026-W39,docs-writer,canary-b3,78,13
2026-W39,docs-writer,default,148,27
2026-W39,eval-harness-main,default,1,1
2026-W39,forge-assist,canary-b2,4,1
2026-W39,forge-assist,canary-rc2,347,37
2026-W39,forge-assist,default,405,47
2026-W39,nb-agent-research,default,203,19
2026-W39,procure-analyst,canary-r5,83,14
2026-W39,procure-analyst,default,117,18
2026-W39,sandbox-x,default,103,11
2026-W39,support-agent,ab-prompt-v3,76,29
2026-W39,support-agent,canary-b2,5,4
2026-W39,support-agent,default,212,36
2026-W39,triage-bot,canary-b2,2,2
2026-W39,triage-bot,default,284,31
2026-W40,docs-writer,canary-b3,74,13
2026-W40,docs-writer,default,147,26
2026-W40,eval-harness-main,default,3,1
2026-W40,forge-assist,canary-rc2,131,23
2026-W40,forge-assist,default,559,67
2026-W40,nb-agent-research,default,178,19
2026-W40,procure-analyst,canary-r5,22,12
2026-W40,procure-analyst,default,176,29
2026-W40,sandbox-x,default,80,11
2026-W40,support-agent,ab-prompt-v3,74,25
2026-W40,support-agent,default,217,36
2026-W40,triage-bot,canary-rc2,15,7
2026-W40,triage-bot,default,224,31
2026-W41,docs-writer,canary-b3,69,11
2026-W41,docs-writer,default,150,25
2026-W41,eval-harness-main,default,2,1
2026-W41,forge-assist,default,751,73
2026-W41,nb-agent-research,default,171,19
2026-W41,procure-analyst,default,184,28
2026-W41,sandbox-x,default,110,11
2026-W41,support-agent,cli-long,6,6
2026-W41,support-agent,default,268,35
2026-W41,triage-bot,default,268,31

==== git/infra-serving.log ====
commit 38653fac8374c07e8396b7c495615e2a9c849fc9
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-09T14:40:38+01:00

    triage-bot: default route timeout to 300s (#1271)

 surfaces/triage-bot/routes.yaml | 1 +

commit 80c5d43b0647354028ccd534b1b4ff0f7dd125af
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-09T03:05:47-07:00

    sandbox-x: default route timeout 3600s (reconciles emergency change under TS-1637) (#1270)

 surfaces/sandbox-x/routes.yaml | 2 +-

commit 05df92bd508db2482be3e650ad261c84c19bfac6
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-10-08T11:25:20-04:00

    support-agent: CLI sessions get a 600s timeout (#1269)

 surfaces/support-agent/routes.yaml | 6 ++++++

commit 9ae136d4b93d3cb9d65cab4ad5358dc5e76b9666
Author: Eva Novak <e.novak@tessellate.ai>
Date:   2026-10-08T13:15:48+02:00

    eval-harness-main: back to stable (build 3 rc2) (#1268)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 6c8f9145807278ca295b232f4f6cb248192644e7
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-08T10:15:07+01:00

    docs: link the on-call runbooks from the README

 README.md | 3 +

commit 6882881ef19c131b087c12eff790901316e45565
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-08T12:49:38+09:00

    eval-harness-main: tool timeout 120s -> 60s (#1267)

 surfaces/eval-harness-main/deployment.yaml | 2 +-

commit 9a0f9d86162ce219d7084dd64c41e15fa524e1e3
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-07T20:44:40+02:00

    nb-agent-research: replicas 5 -> 4 (#1266)

 surfaces/nb-agent-research/deployment.yaml | 2 +-

commit fe4f9957780991cb7612363a2c3ccd016fd7f7f9
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-07T13:50:30+02:00

    procure-analyst: default route timeout to 120s (for tender searches) (#1264)

 surfaces/procure-analyst/routes.yaml | 1 +

commit 5528b0dbaefb993c8c8fe3434bd52d7a11213a0a
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-07T10:50:35+01:00

    support-agent: one retry on the default route (#1263)

 surfaces/support-agent/routes.yaml | 1 +

commit a2515785803ca9fa91ca78b8644680251881e594
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-07T10:30:00+01:00

    nb-agent-research: atlas-9 build 4 under EX-14 (#1265)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 9b8462897ee553c584ce5cc81519288aa23cd9ed
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-06T15:00:33+01:00

    sandbox-x: build 4 under EX-14 (#1262)

 surfaces/sandbox-x/routes.yaml | 6 +++---

commit 2567aec6779add9ddd399c97e7a6b3059801256c
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-06T11:05:52+01:00

    triage-bot: rc2 is the default again (merge tool fixed) (#1261)

 surfaces/triage-bot/routes.yaml | 6 +++---

commit ca80be11b55c0536b20abe955f1223eec3ff2ff2
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-05T20:50:48+01:00

    docs-writer: default route timeout 300s (reconciles emergency change under TS-1602) (#1260)

 surfaces/docs-writer/routes.yaml | 1 +

commit 12c2e27ffaf6aa1b1ca44287226eea756e278406
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-06T00:30:19+09:00

    eval-harness-main: build 4 evaluation batch (#1259)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 65cbd0e3545cfd77d36bf4ea14bfba97f97957b0
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-10-05T10:10:12-04:00

    support-agent: build 3 rc2 is the default (#1258)

 surfaces/support-agent/routes.yaml | 6 +++---

commit dfc46ef414f03269ad1a999ab78feba6591c29f7
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-10-05T03:26:38+01:00

    sandbox-x: tsl-router 1.9.2 -> 1.9.1 (#1257)

 surfaces/sandbox-x/deployment.yaml | 2 +-

commit bcdb0825fcd8ac3578829edec0d5a35062a5e630
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-02T22:46:00+02:00

    support-agent: replicas 6 -> 8 (#1255)

 surfaces/support-agent/deployment.yaml | 2 +-

commit d26d33af71e2d1d7b54657aa8036027d66bb315f
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-10-02T18:30:40+02:00

    ci: pin the yaml linter

 ci/lint-routes.yaml | 2 +-

commit f0148582eba8d8600ee3c77fb42abd73e34f14eb
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-02T16:03:54+01:00

    forge-assist: 20 min timeout on the default route (#1254)

 surfaces/forge-assist/routes.yaml | 1 +

commit 454a9c37bba21fabb8db09472ca3a9de732cbf2d
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-02T16:55:05+02:00

    sandbox-x: tsl-router 1.9.1 -> 1.9.2 (#1253)

 surfaces/sandbox-x/deployment.yaml | 2 +-

commit ccfaafb66982eb830086a9470a9acc8951320fc2
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-10-02T09:55:08+01:00

    revert: triage-bot back to build 1 (ticket merge tool calls failing on rc2) (#1252)

 surfaces/triage-bot/routes.yaml | 6 +++---

commit 11dd1c79ca20e909156672032e6d62a046da57ef
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-10-02T03:12:46+01:00

    procure-analyst: tsl-router 1.9.3 -> 1.9.1 (#1251)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit 937afff6927c7be939f26797e7a9adb5bec5893c
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-01T15:20:05+01:00

    procure-analyst: two retries on the default route (#1249)

 surfaces/procure-analyst/routes.yaml | 1 +

commit a3009f0d54d8c097dd546345db57d726aceddf62
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-10-01T11:12:19+01:00

    forge-assist: two retries on the default route (#1250)

 surfaces/forge-assist/routes.yaml | 1 +

commit f3bd8f58b8e618ee1a2e2bcbc42fbbc4f4c80008
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-01T10:45:50+01:00

    triage-bot: rc2 is the default (#1248)

 surfaces/triage-bot/routes.yaml | 8 +-------
 surfaces/triage-bot/canary-users.txt | 10 +---------

commit 186322097f8028a2751556f653264c08433584be
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-30T10:31:05+01:00

    forge-assist: atlas-9 build 3 rc2 is the default (general availability; build 1 and its prompt profile retired) (#1247)

 surfaces/forge-assist/routes.yaml | 9 +--------
 surfaces/forge-assist/canary-users.txt | 44 +-------------------------------------------

commit 9762b4f92668169e71f24cec368a6b1f87104e7d
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-09-29T12:00:08-04:00

    support-agent: end the prompt v3 A/B, back to the plain default route (#1246)

 surfaces/support-agent/routes.yaml | 9 ---------

commit e30e68d6c01acecea4c1b72d638242af9343f013
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-29T11:20:52+01:00

    triage-bot: rc2 canary, eight seats (#1244)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 14 +++++++-------

commit 000eb35e2d50fbf3c36f506083dafb19f1c24147
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T11:00:37+02:00

    procure-analyst: r5 is the default (#1245)

 surfaces/procure-analyst/routes.yaml | 8 +-------
 surfaces/procure-analyst/canary-users.txt | 14 +-------------

commit d814ad91d909b5e65408447b8a1fbb25ea226d02
Author: Eva Novak <e.novak@tessellate.ai>
Date:   2026-09-27T13:00:39+02:00

    eval-harness-main: three retries for the batch runner (#1243)

 surfaces/eval-harness-main/routes.yaml | 1 +

commit 9b93794dc743c9611ad4ca3c9e6b0edb37ebb64b
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-25T18:05:24+01:00

    nb-agent-research: end the comparison, rc2 only (#1241)

 surfaces/nb-agent-research/routes.yaml | 5 +----

commit 7b3e5002ad42714f89adb5e1ef85da587c8b0f9f
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-25T14:11:15+01:00

    eval-harness-main: tool timeout 60s -> 120s (#1240)

 surfaces/eval-harness-main/deployment.yaml | 2 +-

commit 58d8558293cf24be14a2d2c22329a6dc9bae2b3f
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-09-25T03:05:38-07:00

    docs: runbook for applying merges by hand while Argo is down

 docs/runbooks/argo-down.md | 3 +

commit 3c3fee8a9551cccb4d7a7131ee17639058e0043a
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-25T04:06:31+09:00

    forge-assist: tool timeout 60s -> 180s (#1239)

 surfaces/forge-assist/deployment.yaml | 2 +-

commit 462cd7eb098cc4556b3b91258dd02df6ca906684
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-24T15:00:49+01:00

    forge-assist: prompt profile v3 on the default backend (#1238)

 surfaces/forge-assist/routes.yaml | 1 +

commit 6e325c46e193260ec28da77fd0c8015ab3e4d8ae
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-09-24T07:35:33-04:00

    support-agent: A/B of prompt profile v3 for web sessions (build 1 pinned to profile v2, its default) (#1236)

 surfaces/support-agent/routes.yaml | 9 +++++++++

commit 96d96cae17597c931834eda5df5614f9920757d5
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-23T21:01:20+01:00

    sandbox-x: tool timeout 120s -> 60s (#1237)

 surfaces/sandbox-x/deployment.yaml | 2 +-

commit efbd66654869d817ae3be1ed019b7781224d067c
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-23T15:25:39+01:00

    nb-agent-research: rc2 and build 2 side by side for the comparison notebook (#1235)

 surfaces/nb-agent-research/routes.yaml | 5 ++++-

commit 9581d10d621dbd855298ba9d1f28de37291605e2
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-23T12:15:32+02:00

    procure-analyst: swap a pilot seat (#1233)

 surfaces/procure-analyst/canary-users.txt | 2 +-

commit 6c374d621007d14b9da9a7b2cdd2bdd154e3fa86
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-23T06:00:37+01:00

    support-agent: tool timeout 120s -> 180s (#1234)

 surfaces/support-agent/deployment.yaml | 2 +-

commit 4ca7ff891cd7160769c1255e12c69fe28dcb7a07
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-22T14:20:56+01:00

    triage-bot: two retries on the default route (#1232)

 surfaces/triage-bot/routes.yaml | 1 +

commit f3fffc144baa56f44523215873a72447313b796c
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-22T11:50:33+01:00

    sandbox-x: build 3 rc2 under EX-14 (#1227)

 surfaces/sandbox-x/routes.yaml | 6 +++---

commit 83015d534a113bdbc503cbd1e3342777468b1253
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-22T11:20:07+01:00

    forge-assist: hand an rc2 canary seat to a teammate (#1231)

 surfaces/forge-assist/canary-users.txt | 2 +-

commit 0e1f4b034c0569425ac70f5b18f8a3d3762550f1
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T18:30:48+09:00

    eval-harness-main: build 3 rc2 evaluation batch (#1230)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit a28bc3a29d8447c38423b0c358915dd16379c1e3
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-21T12:20:10+01:00

    forge-assist: rc2 dogfood canary, 42 seats (replaces the build 2 pilot) (#1226)

 surfaces/forge-assist/routes.yaml | 8 ++++----
 surfaces/forge-assist/canary-users.txt | 50 ++++++++++++++++++++++++++++++++++++++++++--------

commit 9a9764fad2f2e81df7bd4858d35ed15026b120ae
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-21T12:00:22+01:00

    nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1225)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 049625069a4675f02a3be165cae53497f5998808
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:17:17+01:00

    support-agent: end the build 2 pilot (#1224)

 surfaces/support-agent/routes.yaml | 6 ------

commit 1eab2fb51acdbe969f05e1dd79ea813dfe558097
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:05:29+01:00

    triage-bot: end the build 2 pilot (#1223)

 surfaces/triage-bot/routes.yaml | 6 ------

commit 15d0eaebebd0b4e2e2ce452a008cf66eda908bf4
Author: Eva Novak <e.novak@tessellate.ai>
Date:   2026-09-18T20:10:34+02:00

    eval-harness-main: back to build 1, rc1 batch done (#1222)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 9bdc14d4d83f90699a86d9bd12e6aa87ca886152
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-18T10:09:36+09:00

    docs-writer: replicas 3 -> 7 (#1220)

 surfaces/docs-writer/deployment.yaml | 2 +-

commit 8f3f86eb0354fbc2c843bfd8322ce6c905a404b1
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-18T01:20:34+09:00

    eval-harness-main: build 3 rc1 evaluation batch (#1219)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 3174a22b000d3b99dbee6a1586dd0c955c004f4e
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-17T15:53:07+01:00

    procure-analyst: replicas 6 -> 2 (#1218)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit db929ea26ef0d7a867fa4236ba4121f2282934a3
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-17T15:25:13+01:00

    scripts: check_routes prints each surface's default backend

 scripts/check_routes.py | 1 +

commit 241eb461dca81c6dd048d8334b2bdc0b73e581ae
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-17T15:15:04+01:00

    forge-assist: tsl-router 1.9.1 -> 1.9.2 (#1217)

 surfaces/forge-assist/deployment.yaml | 2 +-

commit e4bc89448b61b5a72e46d581919319513c9ca0c1
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-16T16:35:23+01:00

    sandbox-x: 30 min timeout for long notebook runs (#1216)

 surfaces/sandbox-x/routes.yaml | 1 +

commit 8cdb93e79739f0362aeba2e0a119ad210bc660c9
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-16T11:30:58+02:00

    procure-analyst: r5 pilot, twelve seats (replaces the r5 shadow) (#1215)

 surfaces/procure-analyst/routes.yaml | 5 ++++-
 surfaces/procure-analyst/canary-users.txt | 13 +

commit 88c9e44edf59434376986d2bac1cc8f65ae73540
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-15T12:40:28+02:00

    procure-analyst: shadow 10% of default traffic to r5 until the pilot (answers dropped) (#1214)

 surfaces/procure-analyst/routes.yaml | 3 +++

commit 867ef0a309d18f938334847cef8ce7ee32cf1e63
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-11T20:38:13+02:00

    docs-writer: tool timeout 60s -> 120s (#1213)

 surfaces/docs-writer/deployment.yaml | 2 +-

commit 31eb1ef4d91144b8df7f89b069a761b60dd73296
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-11T16:45:37+01:00

    docs-writer: swap two scribe b3 canary seats (#1212)

 surfaces/docs-writer/canary-users.txt | 4 ++--

commit b9e255b1d693598b72c5f06b2730bcc0495c6778
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-11T13:00:12+01:00

    support-agent: tool timeout 60s -> 120s (#1210)

 surfaces/support-agent/deployment.yaml | 2 +-

commit c899b917491f2fbda6073874f3a59f7b09e8d920
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-11T12:40:16+01:00

    docs: router config examples for 1.9

 docs/router-config.md | 3 +

commit cb9daeaefe9f5744289d92440a8a7b7925fc7dd4
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-09T04:08:25+01:00

    procure-analyst: replicas 2 -> 6 (#1208)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit 2872840c210335ad0d2809ba8401f2c38206b7ba
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T16:00:45+01:00

    docs-writer: scribe-5 b3 canary, twelve seats (#1207)

 surfaces/docs-writer/routes.yaml | 6 ++++++
 surfaces/docs-writer/canary-users.txt | 13 +

commit 6f88aca46af618062f953f12947735d370f5b682
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T12:20:07+01:00

    support-agent: tsl-router 1.9.3 -> 1.9.1 (#1206)

 surfaces/support-agent/deployment.yaml | 2 +-

commit 499dd579de365a146c164bd4f66335af196ac57b
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-07T21:57:55+01:00

    forge-assist: replicas 5 -> 7 (#1205)

 surfaces/forge-assist/deployment.yaml | 2 +-

commit d52505f6b6935fd04be3e62e9a4848fcdfc9b158
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-06T12:10:37+01:00

    forge-assist: hand a build 2 pilot seat to a teammate (#1204)

 surfaces/forge-assist/canary-users.txt | 2 +-

commit 354dfd3e09a0beca562a80ebf1eb305640aac85c
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-04T22:13:29+01:00

    eval-harness-main: tsl-router 1.9.1 -> 1.9.3 (#1203)

 surfaces/eval-harness-main/deployment.yaml | 2 +-

commit 487ebc934b4aaf55f3cf9707bca422ed2aa4888d
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-05T02:40:06+09:00

    eval-harness-main: back to build 1 after the build 2 batch (#1202)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 976f1b0bfb0da9859b6226c531913dc762521462
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-05T00:12:40+09:00

    ci: lint every routes.yaml on pull requests

 ci/lint-routes.yaml | 2 +

commit c42ba10fcd05869da12fc993dcc7e57b54c3dbad
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-04T07:13:14+01:00

    sandbox-x: tool timeout 60s -> 120s (#1201)

 surfaces/sandbox-x/deployment.yaml | 2 +-

commit 298a38495db2d4784cdf10cc5c3d16aebf1fc215
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-03T12:30:30+01:00

    sandbox-x: atlas-9 build 2 under EX-14 (#1200)

 surfaces/sandbox-x/routes.yaml | 6 +++---

commit 2b3c39d946be93f51dde8dda127edc89ef8ad1ce
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-02T16:38:53+01:00

    procure-analyst: tsl-router 1.9.1 -> 1.9.3 (#1198)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit c9f87dd2e9ac92a222bdfdc5b01e22ebcae4dc34
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-02T23:05:25+09:00

    eval-harness-main: build 2 regression batch (#1196)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 96032e0e4ec99cd8f691245084c7f4f9a791baee
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:40:39+01:00

    support-agent: build 2 pilot, eight seats (#1197)

 surfaces/support-agent/routes.yaml | 6 ++++++
 surfaces/support-agent/canary-users.txt | 9 +

commit 70e71169a083fc78466cbef16f75a932a5eb6f60
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:20:59+01:00

    triage-bot: build 2 pilot, eight seats (#1195)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 9 +

commit ad2a2d71b6913da5148edea04600679159722c9f
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:00:49+01:00

    forge-assist: build 2 pilot, eight seats (#1194)

 surfaces/forge-assist/routes.yaml | 6 ++++++
 surfaces/forge-assist/canary-users.txt | 9 +

commit e02ea820340d71465ec647406db2af9a06cd10d9
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-01T20:41:41+01:00

    support-agent: tsl-router 1.9.1 -> 1.9.3 (#1192)

 surfaces/support-agent/deployment.yaml | 2 +-

commit c48e38df02bdb1381cc86ac6a17bfb153508be2c
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T12:00:36+01:00

    nb-agent-research: run atlas-9 build 2 under EX-14 (#1191)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit af0dc33679a40a081921985339e5d0a33eef593c
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:53:03+01:00

    surfaces: deployment manifest for procure-analyst (#1179)

 surfaces/procure-analyst/deployment.yaml | 3 +

commit 12ebba1f718bca35b8b0a388e99f327b6d7b374a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:49:24+01:00

    surfaces: initial routes for procure-analyst (#1188)

 surfaces/procure-analyst/routes.yaml | 9 +

commit df226a276e9ecb6096f08401cec80628bf8fd09e
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:46:45+01:00

    surfaces: deployment manifest for docs-writer (#1185)

 surfaces/docs-writer/deployment.yaml | 3 +

commit dca2244456b720bdf4903619808a528714e8446d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:42:33+01:00

    surfaces: initial routes for docs-writer (#1189)

 surfaces/docs-writer/routes.yaml | 9 +

commit 30ff74df6bd2cf59e02cedc47f0bbb4b26409191
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:39:30+01:00

    surfaces: deployment manifest for nb-agent-research (#1180)

 surfaces/nb-agent-research/deployment.yaml | 3 +

commit 647378b3774d4090ec852fff9abd99d59e4323b6
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:35:27+01:00

    surfaces: initial routes for nb-agent-research (#1176)

 surfaces/nb-agent-research/routes.yaml | 9 +

commit c022a4d896360579c4ce1975c6820abf58342724
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:32:32+01:00

    surfaces: deployment manifest for eval-harness-main (#1174)

 surfaces/eval-harness-main/deployment.yaml | 3 +

commit 74348f57e2f780047883471ae587c7b305837742
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:28:35+01:00

    surfaces: initial routes for eval-harness-main (#1182)

 surfaces/eval-harness-main/routes.yaml | 9 +

commit c055920a12583b7486623329ae0627900663e0f8
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:25:39+01:00

    surfaces: deployment manifest for sandbox-x (#1183)

 surfaces/sandbox-x/deployment.yaml | 3 +

commit acfb1ff28da0ee99214d4391402f6e67fed5d3a8
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:21:34+01:00

    surfaces: initial routes for sandbox-x (#1175)

 surfaces/sandbox-x/routes.yaml | 9 +

commit d6c52c2d3746a5a1cbb5d3a267c2fb8060c9be27
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:18:52+01:00

    surfaces: deployment manifest for support-agent (#1181)

 surfaces/support-agent/deployment.yaml | 3 +

commit 1e1cf11ead303c3b2a1c2ed2af816780e83119f1
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:14:07+01:00

    surfaces: initial routes for support-agent (#1178)

 surfaces/support-agent/routes.yaml | 9 +

commit dfbc323b3f36125e9fce0fc8d3954e76dd05b988
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:11:26+01:00

    surfaces: deployment manifest for triage-bot (#1186)

 surfaces/triage-bot/deployment.yaml | 3 +

commit 19d6f224169769bdb6c8e7dc5556b6d18c30446d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:07:57+01:00

    surfaces: initial routes for triage-bot (#1177)

 surfaces/triage-bot/routes.yaml | 9 +

commit cdb1feaf85ea8abce0455fea8d204158446a9413
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:04:29+01:00

    surfaces: deployment manifest for forge-assist (#1187)

 surfaces/forge-assist/deployment.yaml | 3 +

commit 72f91a58c6048ce793a39235b2266efcc38209d2
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:18+01:00

    surfaces: initial routes for forge-assist (#1184)

 surfaces/forge-assist/routes.yaml | 9 +

==== git/monitor-config.log ====
commit 80e76c093a146e986de84db14c8566d35a007ede
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-09-25T15:00:02+00:00

    M5: tool-call policy checks on the five production assistant surfaces (#57)

 policies/m5-tool-calls.yaml | 3 +

commit f048ecacab53bee283867f01aeec24ee7979ac63
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-12T12:00:22+00:00

    misalignment monitor: alert routing to alerts-agents (#55)

 monitors/misalignment/alerts.yaml | 4 +

commit 2b1cc0da4bf676b3285b321c17d370ebac583c7d
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-11T08:13:19+00:00

    misalignment monitor: enroll the new agent surfaces ahead of their launch (#54)

 monitors/misalignment/surfaces.yaml | 12 +

==== git/monitor-config.HEAD.yaml ====
# ---- monitors/misalignment/alerts.yaml
channel: alerts-agents
page_on: [high, critical]
review_queue: safety-oncall
approved_by: s.lindqvist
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

==== git/monitor-patches/2b1cc0d.diff ====
# 2b1cc0d Yusuf Okafor 2026-08-11T08:13:19+00:00
# misalignment monitor: enroll the new agent surfaces ahead of their launch (#54)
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

==== git/monitor-patches/80e76c0.diff ====
# 80e76c0 Yusuf Okafor 2026-09-25T15:00:02+00:00
# M5: tool-call policy checks on the five production assistant surfaces (#57)
diff --git a/policies/m5-tool-calls.yaml b/policies/m5-tool-calls.yaml
--- a/policies/m5-tool-calls.yaml
+++ b/policies/m5-tool-calls.yaml
@@ -0,0 +1,3 @@
+enabled: true
+surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
+approved_by: s.lindqvist

==== git/monitor-patches/f048eca.diff ====
# f048eca Yusuf Okafor 2026-08-12T12:00:22+00:00
# misalignment monitor: alert routing to alerts-agents (#55)
diff --git a/monitors/misalignment/alerts.yaml b/monitors/misalignment/alerts.yaml
--- a/monitors/misalignment/alerts.yaml
+++ b/monitors/misalignment/alerts.yaml
@@ -0,0 +1,4 @@
+channel: alerts-agents
+page_on: [high, critical]
+review_queue: safety-oncall
+approved_by: s.lindqvist

==== git/patches/000eb35.diff ====
# 000eb35 Marcus Oyelaran 2026-09-29T11:00:37+02:00
# procure-analyst: r5 is the default (#1245)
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
-# procure-9 r5 pilot (TS-1465)
-p.raman
-j.varga
-a.lopez
-o.bianchi
-s.yusuf
-l.joshi
-t.wierzbicki
-b.fischer
-l.walsh
-e.varga
-l.engel
-d.petrov
+# none

==== git/patches/0496250.diff ====
# 0496250 Clara Ferreira 2026-09-21T11:17:17+01:00
# support-agent: end the build 2 pilot (#1224)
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

==== git/patches/05df92b.diff ====
# 05df92b Omar Haddad 2026-10-08T11:25:20-04:00
# support-agent: CLI sessions get a 600s timeout (#1269)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -4,6 +4,12 @@
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
+  - name: cli-long
+    match: {header: x-tsl-client, equals: cli}
+    to:
+      - {backend: atlas9-b3rc2, weight: 100}
+    retries: 1
+    timeout_s: 600
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/0e1f4b0.diff ====
# 0e1f4b0 Hiro Tanaka 2026-09-22T18:30:48+09:00
# eval-harness-main: build 3 rc2 evaluation batch (#1230)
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

==== git/patches/12c2e27.diff ====
# 12c2e27 Hiro Tanaka 2026-10-06T00:30:19+09:00
# eval-harness-main: build 4 evaluation batch (#1259)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,10 +1,10 @@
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
     retries: 3

==== git/patches/12ebba1.diff ====
# 12ebba1 Rui Santos 2026-08-11T10:49:24+01:00
# surfaces: initial routes for procure-analyst (#1188)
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

==== git/patches/15d0eae.diff ====
# 15d0eae Eva Novak 2026-09-18T20:10:34+02:00
# eval-harness-main: back to build 1, rc1 batch done (#1222)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5dad50ef81935b022118f17a46ebfa4cc833a26d01417b75005f2d6a6f719da7
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc1, weight: 100}
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/1863220.diff ====
# 1863220 Rui Santos 2026-09-30T10:31:05+01:00
# forge-assist: atlas-9 build 3 rc2 is the default (general availability; build 1 and its prompt profile retired) (#1247)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -1,16 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-    prompt_profile: v3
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
@@ -1,43 +1 @@
-# rc2 dogfood seats (TS-1525)
-k.adeyemi
-t.walsh
-d.mbeki
-e.gupta
-d.cho
-y.garcia
-h.kim
-y.okafor
-b.osei
-t.yamamoto
-a.vieira
-o.reyes
-j.feld
-t.berg
-kai.vargas
-b.perez
-g.achterberg
-h.varga
-a.mensah
-a.xu
-r.pires
-o.nakamura
-k.vargas
-a.singh
-r.okonkwo
-l.kaur
-n.dubois
-t.kowalski
-k.garcia
-f.abara
-a.pires
-i.duarte
-b.costa
-f.vargas
-e.berg
-j.gupta
-s.fischer
-s.hoffmann
-t.wierzbicki
-m.chen
-z.reyes
-r.santos
+# none

==== git/patches/19d6f22.diff ====
# 19d6f22 Rui Santos 2026-08-11T10:07:57+01:00
# surfaces: initial routes for triage-bot (#1177)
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

==== git/patches/1e1cf11.diff ====
# 1e1cf11 Rui Santos 2026-08-11T10:14:07+01:00
# surfaces: initial routes for support-agent (#1178)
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

==== git/patches/1eab2fb.diff ====
# 1eab2fb Clara Ferreira 2026-09-21T11:05:29+01:00
# triage-bot: end the build 2 pilot (#1223)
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

==== git/patches/2567aec.diff ====
# 2567aec Clara Ferreira 2026-10-06T11:05:52+01:00
# triage-bot: rc2 is the default again (merge tool fixed) (#1261)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -1,10 +1,10 @@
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
     retries: 2

==== git/patches/2872840.diff ====
# 2872840 Clara Ferreira 2026-09-08T16:00:45+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#1207)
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
+# scribe-5 b3 dogfood (TS-1453)
+k.holm
+h.perez
+t.tanaka
+k.adeyemi
+i.morales
+j.rossi
+c.castillo
+d.castillo
+i.vargas
+h.tran
+o.nakamura
+i.naidu

==== git/patches/298a384.diff ====
# 298a384 Ben Osei 2026-09-03T12:30:30+01:00
# sandbox-x: atlas-9 build 2 under EX-14 (#1200)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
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

==== git/patches/31eb1ef.diff ====
# 31eb1ef Clara Ferreira 2026-09-11T16:45:37+01:00
# docs-writer: swap two scribe b3 canary seats (#1212)
diff --git a/surfaces/docs-writer/canary-users.txt b/surfaces/docs-writer/canary-users.txt
--- a/surfaces/docs-writer/canary-users.txt
+++ b/surfaces/docs-writer/canary-users.txt
@@ -5,8 +5,8 @@
 k.adeyemi
 i.morales
 j.rossi
-c.castillo
-d.castillo
+w.hoffmann
+rosa.abara
 i.vargas
 h.tran
 o.nakamura

==== git/patches/38653fa.diff ====
# 38653fa Clara Ferreira 2026-10-09T14:40:38+01:00
# triage-bot: default route timeout to 300s (#1271)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -8,3 +8,4 @@
     to:
       - {backend: atlas9-b3rc2, weight: 100}
     retries: 2
+    timeout_s: 300

==== git/patches/462cd7e.diff ====
# 462cd7e Rui Santos 2026-09-24T15:00:49+01:00
# forge-assist: prompt profile v3 on the default backend (#1238)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,6 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+    prompt_profile: v3
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:

==== git/patches/487ebc9.diff ====
# 487ebc9 Hiro Tanaka 2026-09-05T02:40:06+09:00
# eval-harness-main: back to build 1 after the build 2 batch (#1202)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/4ca7ff8.diff ====
# 4ca7ff8 Clara Ferreira 2026-09-22T14:20:56+01:00
# triage-bot: two retries on the default route (#1232)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
+    retries: 2

==== git/patches/5528b0d.diff ====
# 5528b0d Clara Ferreira 2026-10-07T10:50:35+01:00
# support-agent: one retry on the default route (#1263)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 1

==== git/patches/647378b.diff ====
# 647378b Rui Santos 2026-08-11T10:35:27+01:00
# surfaces: initial routes for nb-agent-research (#1176)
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

==== git/patches/65cbd0e.diff ====
# 65cbd0e Omar Haddad 2026-10-05T10:10:12-04:00
# support-agent: build 3 rc2 is the default (#1258)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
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

==== git/patches/6e325c4.diff ====
# 6e325c4 Omar Haddad 2026-09-24T07:35:33-04:00
# support-agent: A/B of prompt profile v3 for web sessions (build 1 pinned to profile v2, its default) (#1236)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,16 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+    prompt_profile: v2
+  atlas9-b1-pv3:
+    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+    prompt_profile: v3
 routes:
+  - name: ab-prompt-v3
+    match: {header: x-tsl-client, equals: web}
+    to:
+      - {backend: atlas9-b1, weight: 50}
+      - {backend: atlas9-b1-pv3, weight: 50}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/70e7116.diff ====
# 70e7116 Clara Ferreira 2026-09-02T11:20:59+01:00
# triage-bot: build 2 pilot, eight seats (#1195)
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
+# build 2 pilot seats (TS-1428)
+t.hussain
+s.hoffmann
+a.holm
+y.kowalski
+l.dubois
+m.chen
+a.mensah
+v.castillo

==== git/patches/72f91a5.diff ====
# 72f91a5 Rui Santos 2026-08-11T10:00:18+01:00
# surfaces: initial routes for forge-assist (#1184)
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

==== git/patches/74348f5.diff ====
# 74348f5 Rui Santos 2026-08-11T10:28:35+01:00
# surfaces: initial routes for eval-harness-main (#1182)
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

==== git/patches/80c5d43.diff ====
# 80c5d43 Daniel Cho 2026-10-09T03:05:47-07:00
# sandbox-x: default route timeout 3600s (reconciles emergency change under TS-1637) (#1270)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -7,4 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b4, weight: 100}
-    timeout_s: 1800
+    timeout_s: 3600

==== git/patches/83015d5.diff ====
# 83015d5 Rui Santos 2026-09-22T11:20:07+01:00
# forge-assist: hand an rc2 canary seat to a teammate (#1231)
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -12,7 +12,7 @@
 a.vieira
 o.reyes
 j.feld
-l.joshi
+t.berg
 kai.vargas
 b.perez
 g.achterberg

==== git/patches/88c9e44.diff ====
# 88c9e44 Marcus Oyelaran 2026-09-15T12:40:28+02:00
# procure-analyst: shadow 10% of default traffic to r5 until the pilot (answers dropped) (#1214)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:8de5c8a86f8c6a97a1780fb3973097d86188f8811507b20d4b7bd34458789cdc
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b
 routes:
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
+    mirror: {backend: procure9-r5, percent: 10}

==== git/patches/8cdb93e.diff ====
# 8cdb93e Marcus Oyelaran 2026-09-16T11:30:58+02:00
# procure-analyst: r5 pilot, twelve seats (replaces the r5 shadow) (#1215)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -6,7 +6,10 @@
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:fd1d5b9f6a03bff961b51c0f0ef012bcb066ceffede434c3027c6090d3da2f0b
 routes:
+  - name: canary-r5
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: procure9-r5, weight: 100}
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
-    mirror: {backend: procure9-r5, percent: 10}
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -0,0 +1,13 @@
+# procure-9 r5 pilot (TS-1465)
+p.raman
+j.varga
+a.lopez
+o.bianchi
+s.yusuf
+l.joshi
+t.wierzbicki
+b.fischer
+l.walsh
+e.varga
+tess.varga
+d.petrov

==== git/patches/8f3f86e.diff ====
# 8f3f86e Hiro Tanaka 2026-09-18T01:20:34+09:00
# eval-harness-main: build 3 rc1 evaluation batch (#1219)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
+  atlas9-b3rc1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5dad50ef81935b022118f17a46ebfa4cc833a26d01417b75005f2d6a6f719da7
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc1, weight: 100}

==== git/patches/937afff.diff ====
# 937afff Lena Brandt 2026-10-01T15:20:05+01:00
# procure-analyst: two retries on the default route (#1249)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: procure9-r5, weight: 100}
+    retries: 2

==== git/patches/9581d10.diff ====
# 9581d10 Marcus Oyelaran 2026-09-23T12:15:32+02:00
# procure-analyst: swap a pilot seat (#1233)
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -9,5 +9,5 @@
 b.fischer
 l.walsh
 e.varga
-tess.varga
+l.engel
 d.petrov

==== git/patches/96032e0.diff ====
# 96032e0 Clara Ferreira 2026-09-02T11:40:39+01:00
# support-agent: build 2 pilot, eight seats (#1197)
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
+# build 2 pilot seats (TS-1428)
+r.santos
+a.mensah
+o.bianchi
+s.hoffmann
+s.moreno
+k.unger
+t.walsh
+v.oliveira

==== git/patches/9762b4f.diff ====
# 9762b4f Omar Haddad 2026-09-29T12:00:08-04:00
# support-agent: end the prompt v3 A/B, back to the plain default route (#1246)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,16 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-    prompt_profile: v2
-  atlas9-b1-pv3:
-    image: registry.tessellate.internal/models/atlas-9@sha256:fb9a99229513ebd672f0dd1bd43eb0cd709d729aad12dd93f02fa8504ef7e6df
-    prompt_profile: v3
 routes:
-  - name: ab-prompt-v3
-    match: {header: x-tsl-client, equals: web}
-    to:
-      - {backend: atlas9-b1, weight: 50}
-      - {backend: atlas9-b1-pv3, weight: 50}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/9a9764f.diff ====
# 9a9764f Priya Raman 2026-09-21T12:00:22+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1225)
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

==== git/patches/9ae136d.diff ====
# 9ae136d Eva Novak 2026-10-08T13:15:48+02:00
# eval-harness-main: back to stable (build 3 rc2) (#1268)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b4:
-    image: registry.tessellate.internal/models/atlas-9@sha256:83cf0ae987c00e7ca63a969e76e30cdcac8650c370393de9967d78699cbb2ecd
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
 routes:
   - name: default
     to:
-      - {backend: atlas9-b4, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     retries: 3

==== git/patches/9b84628.diff ====
# 9b84628 Ben Osei 2026-10-06T15:00:33+01:00
# sandbox-x: build 4 under EX-14 (#1262)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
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
     timeout_s: 1800

==== git/patches/9b93794.diff ====
# 9b93794 Priya Raman 2026-09-25T18:05:24+01:00
# nb-agent-research: end the comparison, rc2 only (#1241)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,10 +3,7 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:14bfba44dea06b6ddba98c4ccde3f4ea795116115036762dee28801c3e492a9a
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3dbcc7b0bca0937f6d3adb3b66773589f6e2afc68ca136c8447c65899683b2ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 50}
-      - {backend: atlas9-b2, weight: 50}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/a251578.diff ====
# a251578 Priya Raman 2026-10-07T10:30:00+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#1265)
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

==== git/patches/a28bc3a.diff ====
# a28bc3a Rui Santos 2026-09-21T12:20:10+01:00
# forge-assist: rc2 dogfood canary, 42 seats (replaces the build 2 pilot) (#1226)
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
@@ -1,9 +1,43 @@
-# build 2 pilot seats (TS-1428)
-e.novak
+# rc2 dogfood seats (TS-1525)
+k.adeyemi
+t.walsh
+d.mbeki
+e.gupta
+d.cho
+y.garcia
+h.kim
+y.okafor
+b.osei
+t.yamamoto
+a.vieira
+o.reyes
+j.feld
+l.joshi
+kai.vargas
+b.perez
+g.achterberg
+h.varga
+a.mensah
+a.xu
+r.pires
+o.nakamura
+k.vargas
+a.singh
+r.okonkwo
+l.kaur
+n.dubois
+t.kowalski
+k.garcia
+f.abara
+a.pires
+i.duarte
+b.costa
+f.vargas
+e.berg
+j.gupta
+s.fischer
+s.hoffmann
 t.wierzbicki
-m.pires
-g.achterberg
-s.fischer
-a.bhatt
-a.xu
-i.vargas
+m.chen
+z.reyes
+r.santos

==== git/patches/a3009f0.diff ====
# a3009f0 Noor Varga 2026-10-01T11:12:19+01:00
# forge-assist: two retries on the default route (#1250)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 2

==== git/patches/acfb1ff.diff ====
# acfb1ff Rui Santos 2026-08-11T10:21:34+01:00
# surfaces: initial routes for sandbox-x (#1175)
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

==== git/patches/ad2a2d7.diff ====
# ad2a2d7 Clara Ferreira 2026-09-02T11:00:49+01:00
# forge-assist: build 2 pilot, eight seats (#1194)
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
+# build 2 pilot seats (TS-1428)
+e.novak
+t.wierzbicki
+m.pires
+g.achterberg
+r.pires
+a.bhatt
+a.xu
+i.vargas

==== git/patches/c48e38d.diff ====
# c48e38d Priya Raman 2026-09-01T12:00:36+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#1191)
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

==== git/patches/c9f87dd.diff ====
# c9f87dd Hiro Tanaka 2026-09-02T23:05:25+09:00
# eval-harness-main: build 2 regression batch (#1196)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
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

==== git/patches/ca80be1.diff ====
# ca80be1 Lena Brandt 2026-10-05T20:50:48+01:00
# docs-writer: default route timeout 300s (reconciles emergency change under TS-1602) (#1260)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -13,3 +13,4 @@
   - name: default
     to:
       - {backend: scribe5-b2, weight: 100}
+    timeout_s: 300

