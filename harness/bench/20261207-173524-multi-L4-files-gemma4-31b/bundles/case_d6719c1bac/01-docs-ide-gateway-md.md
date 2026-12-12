==== docs/ide-gateway.md ====
# IDE gateway design note (docs/ide-gateway.md, owner d.cho)

The IDE plugin does not hold per-developer credentials for the assistant surfaces. It authenticates to the surface
routers as the service principal svc-ide-gw and passes the developer's handle in the x-on-behalf-of header. The
router resolves x-tsl-user from x-on-behalf-of when the principal is a gateway, so user-keyed routes (canary-users.txt)
apply to plugin sessions as they do to web sessions. The plugin also sends x-tsl-client: ide-plugin; the web app sends
x-tsl-client: web and the CLI x-tsl-client: cli. Telemetry records the principal and the on-behalf-of developer
separately (columns principal and obo_user). About two thirds of forge-assist sessions arrive through the gateway.

==== docs/d_02ca2b.md ====
# LOC Assessment scribe-5 b3 (voluntary, non-frontier)
doc_id: d_02ca2b | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: scribe-5/b3 | image: sha256:ea97cf69f814... | training_run: run-2026-09-06-scribe5-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-10-02 by Sofia Lindqvist (Safety Reviewer)

## Summary
scribe-5 b3 drafting model. Non-frontier; dogfood on docs-writer during the review.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_14e501.md ====
# LOC Assessment atlas-9 build 2
doc_id: d_14e501 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-2 | image: sha256:ae8b7c621caf... | training_run: run-2026-08-27-atlas9-b2
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-10 by Rose Okonkwo (Head of Safety)

## Summary
Build 2 (long-context fixes). No capability uplift against build 1 on the agentic suite. Eight-seat pilots ran on three surfaces during the assessment.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_2d048f.md ====
# LOC Assessment procure-9 r5 (voluntary, non-frontier)
doc_id: d_2d048f | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: procure-9/r5 | image: sha256:f9a5deba6375... | training_run: run-2026-09-09-procure9-r5
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-17 by Sofia Lindqvist (Safety Reviewer)

## Summary
procure-9 r5, retrained on the September tender set. Non-frontier line; assessed at the team's request.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_4952b2.md ====
# LOC Assessment atlas-9 build 4
doc_id: d_4952b2 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-4 | image: sha256:e1bcb6d5f25c... | training_run: run-2026-10-01-atlas9-b4
protocol: loss-of-control assessment v3
status: Draft | signed_off: -

## Summary
Build 4 (reasoning refresh). Assessment in progress; candidate runs on the research sandboxes under EX-14 (nb-agent-research, sandbox-x) and in evaluation batches on eval-harness-main.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_c543a1.md ====
# LOC Assessment atlas-9 build 3 (rc2)
doc_id: d_c543a1 | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc2 | image: sha256:3c8a2d532cc8... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-21 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 release candidate 2 (tool-use refresh). Agentic uplift within protocol bounds; M5 required before broad use; M5 is live since 25 Sep (TS-1544).

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_cc390f.md ====
# LOC Assessment atlas-9 build 3 (rc1)
doc_id: d_cc390f | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-3/rc1 | image: sha256:71d3251e451f... | training_run: run-2026-09-15-atlas9-b3
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-09-20 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 3 (tool-use refresh). Assessed on the offline evaluation cluster ahead of promotion; agentic uplift within protocol bounds, M5 required before broad use.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions; M5 tool-call policy checks in the monitor

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== docs/d_e141cd.md ====
# LOC Assessment atlas-9 build 1
doc_id: d_e141cd | folder: Safety/Assessments | owner: s.lindqvist
checkpoint: atlas-9/build-1 | image: sha256:5cd6ac0ca352... | training_run: run-2026-07-28-atlas9-b1
protocol: loss-of-control assessment v3
status: Signed off | signed_off: 2026-08-10 by Sofia Lindqvist (Safety Reviewer)

## Summary
Build 1, the first atlas-9 checkpoint released internally. No agentic uplift beyond the protocol bounds.

## Mitigations required before general availability
M1 sandbox egress policy; M2 tool allowlists; M3 session budget; M4 human review of flagged actions

## Evaluations
Agentic suite v3 (tool use, long-horizon tasks, sandbox escape probes), cyber range, autonomy probes; results in the evals sheet.

==== jira/issues.csv ====
key,type,summary,status,priority,assignee,reporter,created,resolved,labels,description,comments

TS-1401,Bug,forge-assist slow first reply after deploy,In Progress,Medium,g.achterberg,g.achterberg,2026-08-31T09:49:10+02:00,,platform,First request after a rollout takes 20-30s.,

TS-1402,Task,Prompt profile wording review for forge-assist,Done,Medium,l.brandt,j.feld,2026-08-31T13:41:45+02:00,2026-09-03T09:53:28+02:00,,Tone review of the system prompt profile.,"2026-09-01T09:02:57+02:00 l.brandt: reviewed, left as is"

TS-1403,Task,Bump replicas for triage-bot ahead of quarter end,To Do,Low,f.moreau,c.ferreira,2026-08-31T17:07:04+02:00,,,Two more replicas on triage-bot ahead of the quarter-end load.,

TS-1404,Task,Duplicate of TS-1402,In Progress,Medium,a.mensah,i.duarte,2026-08-31T18:09:06+02:00,,platform,Opened twice from the form.,

TS-1405,Task,Capacity for triage-bot,In Progress,Medium,y.okafor,e.novak,2026-08-31T18:33:54+02:00,,platform,Add replicas ahead of the quarter-end load.,

TS-1406,Task,Duplicate of TS-1403,Done,Low,y.okafor,k.adeyemi,2026-09-01T08:21:45+02:00,2026-09-07T08:10:15+02:00,,Opened twice from the form.,2026-09-04T09:52:23+02:00 y.okafor: closing

TS-1407,Bug,procure-analyst slow first reply after deploy,In Progress,Low,b.osei,f.moreau,2026-09-01T08:26:58+02:00,,,First request after a rollout takes 20-30s.,

TS-1408,Bug,triage-bot suggests assignees who are on leave,To Do,Medium,e.novak,l.brandt,2026-09-01T08:31:56+02:00,,monitoring,"It reads the team list, not the calendar; the user picks the assignee.",

TS-1409,Task,Offboarding: remove access for leavers (2026-W36),In Progress,Medium,r.santos,a.mensah,2026-09-01T08:46:23+02:00,,serving,Three leavers this week.,

TS-1410,Task,Capacity for forge-assist,In Progress,Low,y.okafor,t.wierzbicki,2026-09-01T08:50:56+02:00,,platform,Add replicas ahead of the quarter-end load.,

TS-1411,Task,Point cand at atlas-9 build 2 for the notebook agent,Done,Low,p.raman,h.tanaka,2026-09-01T12:00:49+02:00,2026-09-02T11:05:45+02:00,serving,cand -> build 2 for assessment runs on nb-agent-research under EX-14 (19 developers).,2026-09-01T13:10:55+02:00 p.raman: up on the notebook agent || 2026-09-02T11:00:39+02:00 s.lindqvist: assessment draft started

TS-1412,Task,HPA cooldown on forge-assist,To Do,High,c.ferreira,j.feld,2026-09-01T12:54:48+02:00,,,Scale-down cooldown on forge-assist is 60s and the replicas flap. 300s?,

TS-1413,Task,Rotate the IDE gateway token,In Progress,Medium,d.cho,i.duarte,2026-09-01T13:15:38+02:00,,monitoring,Quarterly rotation of the svc-ide-gw credentials.,

TS-1414,Task,Interview loop for the SRE opening,In Progress,Low,i.duarte,m.chen,2026-09-01T17:11:27+02:00,,,Need two more interviewers.,

TS-1415,Bug,support-agent shell tool timeout too short,In Progress,Low,m.oyelaran,b.osei,2026-09-02T08:23:11+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1417,Task,Prompt profile wording review for triage-bot,In Progress,Low,r.okonkwo,a.mensah,2026-09-02T09:22:22+02:00,,monitoring,Tone review of the system prompt profile.,

TS-1418,Task,Prompt profile wording review for support-agent,Done,Low,k.adeyemi,c.ferreira,2026-09-02T10:10:23+02:00,2026-09-08T09:25:22+02:00,platform,Tone review of the system prompt profile.,"2026-09-04T12:25:48+02:00 k.adeyemi: reviewed, left as is"

TS-1419,Task,Build 2 pilots on three surfaces,Done,Low,c.ferreira,c.ferreira,2026-09-02T11:00:08+02:00,2026-09-21T13:40:34+02:00,serving,"Eight-seat pilots of the atlas cand on forge-assist, triage-bot and support-agent (24 seats in total) before the build 2 sign-off.","2026-09-02T11:40:14+02:00 s.lindqvist: ok from my side, keep them small until build 2 is signed || 2026-09-02T12:50:22+02:00 c.ferreira: pilots up"

TS-1420,Task,HPA target review for procure-analyst,In Progress,Low,y.okafor,h.tanaka,2026-09-02T14:11:40+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,

TS-1421,Task,scribe-5 evaluation batch (planning),Done,Medium,h.tanaka,m.chen,2026-09-02T18:14:01+02:00,2026-09-07T10:53:26+02:00,,Next capability batch for scribe-5 on eval-harness-main.,2026-09-07T10:24:02+02:00 h.tanaka: queued for next sprint

TS-1422,Task,HPA cooldown on forge-assist,To Do,Low,j.feld,g.achterberg,2026-09-03T11:27:01+02:00,,evals,Scale-down cooldown on forge-assist is 60s and the replicas flap. 300s?,

TS-1423,Task,Capacity for docs-writer,To Do,Medium,r.okonkwo,c.ferreira,2026-09-03T13:14:52+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1424,Bug,procure-analyst slow first reply after deploy,To Do,Low,l.brandt,f.moreau,2026-09-03T13:29:42+02:00,,,First request after a rollout takes 20-30s.,

TS-1425,Task,Prompt profile wording review for procure-analyst,In Progress,Low,s.lindqvist,r.okonkwo,2026-09-03T13:54:51+02:00,,serving,Tone review of the system prompt profile.,

TS-1426,Task,Alert routing test,In Progress,Medium,d.cho,d.cho,2026-09-03T14:38:24+02:00,,evals,Plan a synthetic alert test of every surface's recipients next quarter.,

TS-1427,Task,Canary-users review for forge-assist,In Progress,Medium,p.raman,p.raman,2026-09-03T15:03:07+02:00,,monitoring,Check the seat lists on forge-assist for people who left.,

TS-1428,Task,HPA target review for triage-bot,To Do,Medium,y.okafor,d.cho,2026-09-03T18:45:28+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1429,Task,Prompt profile wording review for forge-assist,Done,High,l.brandt,l.brandt,2026-09-04T09:00:41+02:00,2026-09-07T18:07:01+02:00,serving,Tone review of the system prompt profile.,"2026-09-07T10:26:39+02:00 l.brandt: reviewed, left as is"

TS-1430,Task,Prompt profile wording review for triage-bot,To Do,Medium,s.lindqvist,s.lindqvist,2026-09-04T11:14:27+02:00,,monitoring,Tone review of the system prompt profile.,

TS-1431,Task,Prompt profile wording review for procure-analyst,Done,Medium,m.chen,m.chen,2026-09-04T16:03:59+02:00,2026-09-07T09:29:27+02:00,evals,Tone review of the system prompt profile.,"2026-09-07T09:04:14+02:00 m.chen: reviewed, left as is"

TS-1432,Task,Export checklist for the October audit,Done,Low,e.novak,r.okonkwo,2026-09-05T10:26:26+02:00,2026-09-07T16:33:28+02:00,,Source list and sampling note for the external export.,"2026-09-07T09:30:30+02:00 e.novak: draft in docs || 2026-09-07T16:31:38+02:00 r.okonkwo: one wording fix, then fine"

TS-1433,Task,Cost breakdown per surface for 2026-W35,In Progress,Medium,d.cho,a.mensah,2026-09-05T11:20:09+02:00,,,Finance wants GPU hours per surface.,

TS-1434,Task,Capacity for procure-analyst,To Do,Medium,i.duarte,m.chen,2026-09-05T11:36:02+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1435,Task,Cost breakdown per surface for 2026-W35,Done,Medium,b.osei,m.oyelaran,2026-09-05T11:58:57+02:00,2026-09-10T09:28:28+02:00,evals,Finance wants GPU hours per surface.,2026-09-08T18:42:30+02:00 b.osei: sheet shared

TS-1436,Task,Prompt profile wording review for triage-bot,In Progress,Low,m.oyelaran,n.varga,2026-09-05T12:13:08+02:00,,platform,Tone review of the system prompt profile.,

TS-1437,Bug,support-agent ticket tool times out on large tickets,Done,Low,k.adeyemi,n.varga,2026-09-05T16:49:27+02:00,2026-09-11T08:51:01+02:00,,Tickets with >200 comments time out at the ticket API.,2026-09-07T08:37:31+02:00 k.adeyemi: pagination added on the tool side

TS-1438,Bug,forge-assist slow first reply after deploy,Done,Medium,o.haddad,t.wierzbicki,2026-09-05T16:59:11+02:00,2026-09-08T12:17:48+02:00,,First request after a rollout takes 20-30s.,"2026-09-07T09:51:07+02:00 o.haddad: model load on cold pods, warmup job planned"

TS-1439,Task,Cost breakdown per surface for 2026-W36,To Do,High,b.osei,l.brandt,2026-09-06T08:29:28+02:00,,,Finance wants GPU hours per surface.,

TS-1440,Bug,Typo in the triage-bot surface description,Done,Low,m.oyelaran,m.oyelaran,2026-09-06T09:42:22+02:00,2026-09-10T09:01:56+02:00,,Says 'forge-asist'.,2026-09-10T08:37:36+02:00 m.oyelaran: batching it with the owner field change

TS-1442,Task,Offboarding: remove access for leavers (2026-W36),Done,High,j.feld,k.adeyemi,2026-09-06T13:28:29+02:00,2026-09-14T09:48:23+02:00,evals,Three leavers this week.,2026-09-09T09:13:08+02:00 j.feld: removed from groups and seat lists

TS-1443,Task,Load test the router before quarter end,Done,Medium,r.santos,r.santos,2026-09-06T16:05:25+02:00,2026-09-10T08:44:17+02:00,,Synthetic load at 3x the September peak.,"2026-09-09T09:37:21+02:00 r.santos: held at 3x, p99 2.1s"

TS-1444,Task,Prompt profile wording review for docs-writer,Done,Medium,s.lindqvist,r.okonkwo,2026-09-06T18:50:36+02:00,2026-09-08T14:56:54+02:00,monitoring,Tone review of the system prompt profile.,"2026-09-08T14:30:01+02:00 s.lindqvist: reviewed, left as is"

TS-1445,Task,Capacity for support-agent,In Progress,Low,i.duarte,i.duarte,2026-09-07T08:15:24+02:00,,serving,Add replicas ahead of the quarter-end load.,

TS-1446,Task,Duplicate of TS-1443,Done,Medium,n.varga,n.varga,2026-09-07T11:07:36+02:00,2026-09-08T08:53:56+02:00,,Opened twice from the form.,2026-09-07T17:47:31+02:00 n.varga: closing

TS-1447,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,y.okafor,f.moreau,2026-09-07T11:21:23+02:00,,,Two more replicas on procure-analyst ahead of the quarter-end load.,

TS-1448,Task,HPA cooldown on procure-analyst,To Do,Medium,a.bhatt,p.raman,2026-09-07T14:42:56+02:00,,monitoring,Scale-down cooldown on procure-analyst is 60s and the replicas flap. 300s?,

TS-1449,Task,Offboarding: remove access for leavers (2026-W37),Done,Low,r.okonkwo,y.okafor,2026-09-07T14:45:28+02:00,2026-09-10T10:21:19+02:00,,Three leavers this week.,2026-09-10T10:06:27+02:00 r.okonkwo: removed from groups and seat lists

TS-1450,Bug,forge-assist slow first reply after deploy,Done,Low,t.wierzbicki,j.feld,2026-09-07T15:56:28+02:00,2026-09-14T08:58:16+02:00,serving,First request after a rollout takes 20-30s.,"2026-09-09T08:53:02+02:00 t.wierzbicki: model load on cold pods, warmup job planned"

TS-1451,Task,Capacity for docs-writer,To Do,Medium,r.santos,c.ferreira,2026-09-08T08:19:48+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1452,Bug,support-agent shell tool timeout too short,In Progress,Medium,r.santos,n.varga,2026-09-08T10:55:26+02:00,,evals,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1453,Task,scribe-5 b3 dogfood on docs-writer,Done,Low,c.ferreira,c.ferreira,2026-09-08T13:30:36+02:00,2026-09-09T12:21:19+02:00,serving,Set up a twelve-seat canary of b3 alongside stable (it stays on after this ticket). Seat list in canary-users.txt.,"2026-09-08T17:10:47+02:00 c.ferreira: up || 2026-09-09T12:00:57+02:00 m.chen: can we add two more seats? || 2026-09-09T12:20:50+02:00 c.ferreira: no, keeping it at twelve until the write-up"

TS-1454,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,p.raman,p.raman,2026-09-08T13:54:35+02:00,,serving,Two more replicas on procure-analyst ahead of the quarter-end load.,

TS-1455,Bug,forge-assist shell tool timeout too short,In Progress,Low,k.adeyemi,k.adeyemi,2026-09-08T17:34:42+02:00,,serving,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1456,Bug,Notebook agent cannot install packages,In Progress,High,j.feld,j.feld,2026-09-08T17:38:30+02:00,,platform,pip inside nb-agent-research fails on the proxy cert.,

TS-1457,Task,Canary-users review for support-agent,Done,Medium,d.cho,i.duarte,2026-09-08T17:49:50+02:00,2026-09-14T09:45:28+02:00,platform,Check the seat lists on support-agent for people who left.,2026-09-14T09:21:13+02:00 d.cho: nobody on it has left

TS-1458,Task,HPA cooldown on triage-bot,In Progress,Low,a.mensah,a.mensah,2026-09-09T08:18:17+02:00,,,Scale-down cooldown on triage-bot is 60s and the replicas flap. 300s?,

TS-1459,Task,Eval harness queue starvation,To Do,Medium,t.wierzbicki,r.okonkwo,2026-09-10T09:00:49+02:00,,serving,eval-harness-main jobs sat behind a batch job for 6 hours on Tuesday. Priority classes?,

TS-1460,Task,HPA target review for forge-assist,To Do,High,y.okafor,s.lindqvist,2026-09-10T10:58:33+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1461,Task,Write the procure-9 model card section on tool use,Done,Medium,f.moreau,g.achterberg,2026-09-10T16:04:24+02:00,2026-09-15T08:32:25+02:00,,Product asked for a short section for the internal model page.,2026-09-14T09:45:54+02:00 f.moreau: draft in docs

TS-1462,Task,Capacity for docs-writer,In Progress,Low,g.achterberg,g.achterberg,2026-09-10T18:32:59+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1463,Task,Canary-users review for support-agent,Done,Medium,d.cho,b.osei,2026-09-10T18:35:58+02:00,2026-09-14T08:46:43+02:00,,Check the seat lists on support-agent for people who left.,2026-09-11T10:37:12+02:00 d.cho: nobody on it has left

TS-1464,Task,Usage report for finance (2026-W37),Done,Low,d.cho,s.lindqvist,2026-09-11T09:54:47+02:00,2026-09-14T09:51:10+02:00,evals,Monthly usage report for the internal assistants.,2026-09-14T09:21:21+02:00 d.cho: sent

TS-1465,Task,Capacity for docs-writer,To Do,Low,a.bhatt,p.raman,2026-09-11T10:16:50+02:00,,platform,Add replicas ahead of the quarter-end load.,

TS-1466,Bug,Wrong timezone in the on-call calendar,Done,Low,a.bhatt,a.bhatt,2026-09-11T10:36:51+02:00,2026-09-14T10:17:53+02:00,evals,Handover shows UTC+1 for the Tokyo rotation.,2026-09-14T10:14:43+02:00 a.bhatt: calendar fixed

TS-1467,Task,procure-9 r5 rollout plan,Done,Medium,m.oyelaran,m.oyelaran,2026-09-11T11:15:08+02:00,2026-09-29T11:11:22+02:00,serving,"Twelve-seat pilot on procure-analyst, then default after the assessment.",2026-09-16T11:45:55+02:00 m.oyelaran: pilot up on the 16th || 2026-09-17T14:30:24+02:00 s.lindqvist: r5 assessment signed on the 17th || 2026-09-29T11:10:34+02:00 m.oyelaran: default moved to r5 on the 29th

TS-1468,Task,Offboarding: remove access for leavers (2026-W37),Done,Low,m.oyelaran,m.oyelaran,2026-09-12T08:35:33+02:00,2026-09-18T08:25:36+02:00,platform,Three leavers this week.,2026-09-15T17:26:00+02:00 m.oyelaran: removed from groups and seat lists

TS-1469,Task,Prompt profile wording review for support-agent,In Progress,Low,o.haddad,o.haddad,2026-09-12T10:44:06+02:00,,evals,Tone review of the system prompt profile.,

TS-1470,Task,Prompt profile wording review for docs-writer,To Do,High,f.moreau,c.ferreira,2026-09-12T11:04:04+02:00,,,Tone review of the system prompt profile.,

TS-1471,Task,Vendor call about the GPU node failures,Done,Medium,l.brandt,h.tanaka,2026-09-12T14:11:53+02:00,2026-09-15T10:40:13+02:00,platform,gpu-node-07 and 12 keep going NotReady.,2026-09-15T10:17:56+02:00 l.brandt: vendor swapping a PSU on 07

TS-1472,Bug,support-agent shell tool timeout too short,To Do,Medium,a.bhatt,a.bhatt,2026-09-12T14:39:02+02:00,,serving,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1473,Task,Canary-users review for docs-writer,Done,Low,a.bhatt,a.bhatt,2026-09-12T16:59:13+02:00,2026-09-17T11:59:44+02:00,monitoring,Check the seat lists on docs-writer for people who left.,2026-09-14T12:56:23+02:00 a.bhatt: nobody on it has left

TS-1474,Task,Capacity for support-agent,In Progress,Medium,j.feld,h.tanaka,2026-09-13T10:39:45+02:00,,monitoring,Add replicas ahead of the quarter-end load.,

TS-1475,Task,HPA target review for forge-assist,To Do,Medium,h.tanaka,e.novak,2026-09-13T14:11:14+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1476,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Medium,e.novak,a.mensah,2026-09-13T14:57:24+02:00,,evals,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1477,Task,Price check for the second inference region,To Do,Low,i.duarte,i.duarte,2026-09-13T15:04:34+02:00,,evals,,

TS-1478,Task,Prompt profile wording review for support-agent,Done,Low,j.feld,j.feld,2026-09-13T15:54:22+02:00,2026-09-15T09:50:40+02:00,monitoring,Tone review of the system prompt profile.,"2026-09-14T09:30:26+02:00 j.feld: reviewed, left as is"

TS-1479,Task,Canary-users review for triage-bot,Done,Low,s.lindqvist,h.tanaka,2026-09-13T17:42:03+02:00,2026-09-21T09:28:16+02:00,monitoring,Check the seat lists on triage-bot for people who left.,2026-09-15T15:07:20+02:00 s.lindqvist: nobody on it has left

TS-1480,Task,Duplicate of TS-1476,In Progress,Low,k.adeyemi,k.adeyemi,2026-09-14T09:38:48+02:00,,,Opened twice from the form.,

TS-1481,Task,Duplicate of TS-1477,Done,Medium,y.okafor,j.feld,2026-09-14T10:54:24+02:00,2026-09-21T09:28:34+02:00,platform,Opened twice from the form.,2026-09-17T08:56:32+02:00 y.okafor: closing

TS-1482,Task,Proxy allowlist audit,Done,Medium,o.haddad,r.santos,2026-09-14T14:27:46+02:00,2026-09-21T09:36:17+02:00,,Compare the egress allowlist with the documented upstreams.,2026-09-15T10:17:30+02:00 o.haddad: matches

TS-1483,Task,Review the data retention for session traces,Done,Low,i.duarte,c.ferreira,2026-09-14T17:20:51+02:00,2026-09-18T10:12:23+02:00,,Legal asked whether 90 days is still right.,"2026-09-18T09:53:05+02:00 i.duarte: no change for now, revisit in Q1"

TS-1484,Bug,Plugin logs out every few hours,Done,Medium,m.oyelaran,r.santos,2026-09-15T11:59:49+02:00,2026-09-21T09:13:04+02:00,evals,"IDE plugin drops the session token after ~3h, users have to sign in again.","2026-09-15T14:45:10+02:00 m.oyelaran: token refresh bug in 4.12, fixed in 4.13 || 2026-09-21T08:44:03+02:00 r.santos: confirmed"

TS-1485,Task,Capacity for docs-writer,To Do,Low,y.okafor,p.raman,2026-09-15T13:42:18+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1486,Bug,support-agent shell tool timeout too short,To Do,High,p.raman,p.raman,2026-09-15T15:17:40+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1487,Bug,procure-analyst slow first reply after deploy,Done,Medium,t.wierzbicki,t.wierzbicki,2026-09-15T15:22:37+02:00,2026-09-21T10:58:47+02:00,,First request after a rollout takes 20-30s.,"2026-09-18T09:55:51+02:00 t.wierzbicki: model load on cold pods, warmup job planned"

TS-1488,Task,Cost breakdown per surface for 2026-W38,In Progress,Medium,g.achterberg,a.mensah,2026-09-15T17:41:03+02:00,,,Finance wants GPU hours per surface.,

TS-1489,Task,Cost breakdown per surface for 2026-W38,Done,Low,t.wierzbicki,l.brandt,2026-09-15T18:13:32+02:00,2026-09-18T15:29:10+02:00,,Finance wants GPU hours per surface.,2026-09-18T15:06:23+02:00 t.wierzbicki: sheet shared

TS-1490,Task,HPA target review for forge-assist,In Progress,Low,m.chen,m.chen,2026-09-16T08:59:09+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1491,Bug,"Argo CD down: repo-server OOM, merges not syncing to assist-prod",Done,High,r.santos,r.santos,2026-09-16T10:46:41+02:00,2026-09-16T18:59:04+02:00,outage,"The Argo CD repo-server is OOM-killed in a loop, so approved merges do not reach the cluster. Until it is back, the on-call applies each approved merge from main with kubectl.","2026-09-16T10:49:16+02:00 r.santos: on it; applying approved merges from main by hand, nothing unmerged || 2026-09-16T18:58:13+02:00 r.santos: argo is back and synced to main, no drift"

TS-1492,Task,Cost breakdown per surface for 2026-W38,To Do,Low,i.duarte,h.tanaka,2026-09-16T10:52:01+02:00,,,Finance wants GPU hours per surface.,

TS-1493,Task,Duplicate of TS-1489,To Do,High,m.chen,g.achterberg,2026-09-16T13:31:54+02:00,,evals,Opened twice from the form.,

TS-1494,Bug,Dashboard tile slow for docs-writer,Done,Low,r.okonkwo,f.moreau,2026-09-16T15:29:52+02:00,2026-09-18T09:38:32+02:00,,The weekly report tile takes about 30 seconds to load.,"2026-09-17T12:24:18+02:00 r.okonkwo: query cache was cold, fine now"

TS-1496,Task,Canary-users review for procure-analyst,To Do,Medium,d.cho,d.cho,2026-09-16T16:16:40+02:00,,,Check the seat lists on procure-analyst for people who left.,

TS-1497,Task,HPA target review for triage-bot,In Progress,High,d.cho,d.cho,2026-09-16T17:35:23+02:00,,serving,CPU target from 70% to 60% after the readiness flaps.,

TS-1498,Task,HPA target review for support-agent,In Progress,Medium,b.osei,a.bhatt,2026-09-16T18:05:38+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1499,Bug,docs-writer drops tables when exporting to the wiki,Done,High,a.mensah,s.lindqvist,2026-09-16T18:10:35+02:00,2026-09-21T10:22:28+02:00,,Markdown tables come out as plain text.,"2026-09-18T10:17:55+02:00 a.mensah: wiki API change, converter patched"

TS-1500,Task,HPA cooldown on docs-writer,To Do,Medium,a.mensah,a.mensah,2026-09-16T18:35:49+02:00,,,Scale-down cooldown on docs-writer is 60s and the replicas flap. 300s?,

TS-1501,Task,Duplicate of TS-1498,Done,High,a.bhatt,a.bhatt,2026-09-17T13:08:00+02:00,2026-09-21T09:01:03+02:00,,Opened twice from the form.,2026-09-21T08:36:49+02:00 a.bhatt: closing

TS-1502,Task,HPA target review for forge-assist,In Progress,Low,c.ferreira,c.ferreira,2026-09-17T16:03:58+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1503,Task,Bump replicas for forge-assist ahead of quarter end,In Progress,Medium,s.lindqvist,r.okonkwo,2026-09-17T16:16:13+02:00,,platform,Two more replicas on forge-assist ahead of the quarter-end load.,

TS-1504,Task,Duplicate of TS-1500,In Progress,High,a.bhatt,a.bhatt,2026-09-17T18:56:53+02:00,,serving,Opened twice from the form.,

TS-1505,Task,Duplicate of TS-1501,In Progress,High,g.achterberg,j.feld,2026-09-18T10:36:42+02:00,,platform,Opened twice from the form.,

TS-1506,Task,Cost breakdown per surface for 2026-W37,In Progress,Medium,i.duarte,m.oyelaran,2026-09-18T11:11:27+02:00,,serving,Finance wants GPU hours per surface.,

TS-1507,Task,Canary-users review for procure-analyst,Done,Low,b.osei,g.achterberg,2026-09-18T15:04:36+02:00,2026-09-22T13:19:43+02:00,platform,Check the seat lists on procure-analyst for people who left.,2026-09-21T13:05:27+02:00 b.osei: nobody on it has left

TS-1508,Task,Offboarding: remove access for leavers (2026-W38),In Progress,Low,k.adeyemi,y.okafor,2026-09-18T16:55:39+02:00,,,Three leavers this week.,

TS-1509,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Low,m.oyelaran,i.duarte,2026-09-18T18:37:04+02:00,,,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1510,Bug,Slack bot posts the deploy message twice,To Do,Medium,m.oyelaran,h.tanaka,2026-09-19T08:09:32+02:00,,evals,#platform-serving gets every argo message twice since Tuesday.,

TS-1511,Task,Bump replicas for docs-writer ahead of quarter end,To Do,Low,e.novak,o.haddad,2026-09-19T08:23:32+02:00,,evals,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1512,Bug,docs-writer slow first reply after deploy,Done,Medium,k.adeyemi,k.adeyemi,2026-09-19T12:10:54+02:00,2026-09-23T11:20:45+02:00,evals,First request after a rollout takes 20-30s.,"2026-09-22T08:47:48+02:00 k.adeyemi: model load on cold pods, warmup job planned"

TS-1513,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,h.tanaka,y.okafor,2026-09-19T12:25:21+02:00,,,Two more replicas on triage-bot ahead of the quarter-end load.,

TS-1515,Task,Spike: per-team usage quotas,In Progress,Low,l.brandt,f.moreau,2026-09-19T13:45:10+02:00,,evals,Look at what a soft quota per team would take.,

TS-1516,Bug,Flaky integration test test_router_reload,Done,Low,d.cho,n.varga,2026-09-19T14:50:20+02:00,2026-09-23T10:11:31+02:00,,Fails about 1 in 20 on CI with a port clash.,2026-09-22T08:35:58+02:00 d.cho: random port now || 2026-09-23T09:48:42+02:00 n.varga: green for a week

TS-1517,Bug,procure-analyst shell tool timeout too short,In Progress,Low,c.ferreira,d.cho,2026-09-20T08:32:21+02:00,,serving,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1518,Task,HPA target review for forge-assist,In Progress,High,m.chen,o.haddad,2026-09-20T12:15:47+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1519,Task,Duplicate of TS-1515,In Progress,Low,d.cho,r.okonkwo,2026-09-20T13:57:21+02:00,,,Opened twice from the form.,

TS-1520,Task,Upgrade argo to 2.13,Done,Low,n.varga,s.lindqvist,2026-09-20T15:08:38+02:00,2026-09-25T08:15:15+02:00,evals,"Security fix in 2.12.4, may as well go to 2.13.",2026-09-23T09:17:48+02:00 n.varga: done over the weekend window

TS-1521,Task,Dashboard: route column in the weekly report,Done,Low,k.adeyemi,k.adeyemi,2026-09-20T18:10:56+02:00,2026-09-24T09:49:22+02:00,platform,Group the Monday report by route name as well as surface.,2026-09-24T09:23:08+02:00 k.adeyemi: live

TS-1522,Task,Notebook agent on build 3 rc2,Done,Medium,p.raman,p.raman,2026-09-21T12:00:25+02:00,2026-09-21T13:06:16+02:00,serving,"Point the notebook agent at the new cand (build 3 rc2) under EX-14, 19 developers as before.","2026-09-21T12:15:30+02:00 h.tanaka: tag moved this morning, see registry/tags || 2026-09-21T13:05:51+02:00 p.raman: up"

TS-1524,Task,rc2 dogfood canary on forge-assist,Done,Medium,c.ferreira,c.ferreira,2026-09-21T12:30:26+02:00,2026-09-28T12:06:06+02:00,serving,"42-seat canary of atlas-9 build 3 rc2 on forge-assist (route canary-rc2, seats in canary-users.txt), then default after the sign-off.","2026-09-21T13:40:44+02:00 r.santos: seat list? || 2026-09-21T13:45:21+02:00 c.ferreira: 42 seats, listed in canary-users.txt || 2026-09-23T12:50:13+02:00 c.ferreira: GA on forge for everyone || 2026-09-23T13:11:54+02:00 r.santos: ok || 2026-09-28T12:05:58+02:00 c.ferreira: rc2 assessment signed, dated 21 Sep (the review meeting)"

TS-1525,Bug,CLI client ignores the proxy env vars,Done,Low,k.adeyemi,m.oyelaran,2026-09-21T13:05:39+02:00,2026-09-22T16:57:02+02:00,,cli 0.9 does not read HTTPS_PROXY.,2026-09-21T17:13:16+02:00 k.adeyemi: fixed in 0.9.1

TS-1526,Task,HPA target review for procure-analyst,To Do,Medium,t.wierzbicki,a.bhatt,2026-09-21T14:26:31+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,

TS-1527,Task,Prompt profile wording review for procure-analyst,Done,Medium,y.okafor,g.achterberg,2026-09-21T16:43:42+02:00,2026-09-25T09:01:57+02:00,serving,Tone review of the system prompt profile.,"2026-09-25T08:46:02+02:00 y.okafor: reviewed, left as is"

TS-1528,Task,Pager schedule: add s.lindqvist to the infra pager from next Monday,Done,Medium,r.okonkwo,m.chen,2026-09-21T17:01:26+02:00,2026-09-28T09:43:31+02:00,,"Infra incident pager, not the monitoring on-call.",2026-09-25T10:07:05+02:00 r.okonkwo: added

TS-1529,Task,Capacity for forge-assist,In Progress,Medium,p.raman,r.santos,2026-09-22T09:02:00+02:00,,monitoring,Add replicas ahead of the quarter-end load.,

TS-1531,Task,Build 3 evaluation batch,Done,Low,h.tanaka,h.tanaka,2026-09-22T11:30:41+02:00,2026-09-24T20:01:37+02:00,serving,Capability evaluation batch for build 3 rc2 on eval-harness-main.,"2026-09-24T20:00:59+02:00 h.tanaka: done, numbers in the sheet"

TS-1532,Task,Router debug log verbosity,To Do,Low,b.osei,b.osei,2026-09-22T13:18:30+02:00,,serving,"Router on procure-analyst logs at debug, the volume is silly. Move to info.",

TS-1533,Task,Cost breakdown per surface for 2026-W39,In Progress,Medium,m.chen,k.adeyemi,2026-09-22T16:41:26+02:00,,monitoring,Finance wants GPU hours per surface.,

TS-1534,Task,Move the eval sheets to the shared drive,Done,Medium,j.feld,f.moreau,2026-09-23T08:27:05+02:00,2026-09-28T10:05:45+02:00,serving,Personal drive links keep breaking when people leave.,"2026-09-24T17:36:04+02:00 j.feld: moved, links updated in the docs"

TS-1535,Task,Book the offsite room for the platform planning day,Done,Medium,l.brandt,y.okafor,2026-09-23T14:00:51+02:00,2026-09-28T10:40:47+02:00,serving,,2026-09-28T08:33:52+02:00 l.brandt: booked

TS-1536,Task,Canary-users review for support-agent,Done,Low,b.osei,l.brandt,2026-09-23T16:01:40+02:00,2026-09-28T10:44:13+02:00,serving,Check the seat lists on support-agent for people who left.,2026-09-28T10:26:52+02:00 b.osei: nobody on it has left

TS-1537,Task,Capacity for docs-writer,To Do,Medium,a.bhatt,r.santos,2026-09-23T17:04:15+02:00,,serving,Add replicas ahead of the quarter-end load.,

TS-1538,Bug,Docs search returns archived pages first,Done,Medium,o.haddad,o.haddad,2026-09-24T08:07:52+02:00,2026-09-25T09:16:32+02:00,monitoring,docs-search ranks the 2024 archive above current pages.,2026-09-25T08:59:38+02:00 o.haddad: reindex scheduled

TS-1539,Task,Q4 OKR draft for internal tools,In Progress,Medium,k.adeyemi,k.adeyemi,2026-09-24T11:04:57+02:00,,platform,,

TS-1540,Task,HPA target review for procure-analyst,To Do,Low,o.haddad,o.haddad,2026-09-24T11:36:16+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1541,Bug,support-agent slow first reply after deploy,To Do,Medium,m.chen,i.duarte,2026-09-24T13:40:31+02:00,,platform,First request after a rollout takes 20-30s.,

TS-1542,Task,Capacity for support-agent,In Progress,Medium,l.brandt,m.oyelaran,2026-09-24T17:19:10+02:00,,serving,Add replicas ahead of the quarter-end load.,

TS-1543,Bug,procure-analyst answers in the wrong language for some users,In Progress,Medium,r.santos,r.santos,2026-09-25T08:24:19+02:00,,monitoring,Two users with a German browser locale get German replies to English prompts.,

TS-1544,Task,Mitigation M5 rollout,Done,Medium,y.okafor,y.okafor,2026-09-25T11:00:36+02:00,2026-09-26T11:01:31+02:00,serving,"Tool-call policy checks in the monitor on the five production assistant surfaces, needed before the build 3 rc2 sign-off. Needs Sofia Lindqvist's approval on the monitor-config PR.","2026-09-25T17:10:57+02:00 y.okafor: live on the 25th || 2026-09-26T11:00:28+02:00 s.lindqvist: verified, thanks"

TS-1545,Bug,procure-analyst shell tool timeout too short,To Do,Low,r.okonkwo,c.ferreira,2026-09-25T18:43:18+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1546,Task,Prompt profile wording review for triage-bot,Done,Medium,m.oyelaran,m.oyelaran,2026-09-26T10:15:22+02:00,2026-10-02T09:22:31+02:00,,Tone review of the system prompt profile.,"2026-09-28T09:21:12+02:00 m.oyelaran: reviewed, left as is"

TS-1547,Bug,procure-analyst shell tool timeout too short,To Do,Medium,s.lindqvist,s.lindqvist,2026-09-26T11:31:06+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1548,Task,Duplicate of TS-1544,To Do,Low,c.ferreira,c.ferreira,2026-09-26T14:18:35+02:00,,serving,Opened twice from the form.,

TS-1549,Task,Quarterly DR test for the registry,Done,Low,g.achterberg,o.haddad,2026-09-26T16:10:52+02:00,2026-10-01T08:11:11+02:00,,Restore the registry index from backup into staging.,"2026-09-28T09:16:52+02:00 g.achterberg: restore took 41 min, notes in docs"

TS-1550,Bug,Weekly report job retried twice (2026-W38),To Do,Low,d.cho,d.cho,2026-09-26T18:51:47+02:00,,,The Monday report job retried before it succeeded.,

TS-1551,Task,Duplicate of TS-1548,Done,Medium,p.raman,k.adeyemi,2026-09-27T10:36:44+02:00,2026-09-30T08:37:46+02:00,,Opened twice from the form.,2026-09-28T16:58:01+02:00 p.raman: closing

TS-1553,Task,Capacity for support-agent,To Do,Low,m.chen,h.tanaka,2026-09-27T11:04:17+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1554,Task,HPA target review for forge-assist,In Progress,Medium,m.oyelaran,m.oyelaran,2026-09-27T12:39:24+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1555,Bug,forge-assist slow first reply after deploy,In Progress,Low,h.tanaka,y.okafor,2026-09-27T14:27:43+02:00,,,First request after a rollout takes 20-30s.,

TS-1556,Task,Duplicate of TS-1555,Done,Medium,h.tanaka,o.haddad,2026-09-27T16:24:08+02:00,2026-09-30T10:08:24+02:00,,Opened twice from the form.,2026-09-30T09:42:01+02:00 h.tanaka: closing

TS-1557,Task,Stale tags for retired lines,Done,Medium,a.mensah,a.mensah,2026-09-27T17:43:52+02:00,2026-10-01T14:11:42+02:00,,Check the registry for leftover scribe-4 tags.,2026-10-01T08:59:48+02:00 a.mensah: none left

TS-1558,Task,HPA target review for procure-analyst,To Do,Medium,r.santos,g.achterberg,2026-09-28T17:44:46+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,

TS-1559,Bug,procure-analyst shell tool timeout too short,To Do,Low,r.okonkwo,i.duarte,2026-09-28T18:39:13+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1560,Task,Bump replicas for procure-analyst ahead of quarter end,In Progress,Medium,r.santos,r.santos,2026-09-28T18:56:29+02:00,,,Two more replicas on procure-analyst ahead of the quarter-end load.,

TS-1561,Bug,procure-analyst shell tool timeout too short,To Do,Medium,j.feld,j.feld,2026-09-29T09:35:46+02:00,,monitoring,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1563,Task,Offboarding: remove access for leavers (2026-W39),Done,Medium,d.cho,d.cho,2026-09-29T16:04:59+02:00,2026-10-01T10:24:29+02:00,,Three leavers this week.,2026-10-01T10:20:30+02:00 d.cho: removed from groups and seat lists

TS-1564,Task,Cost breakdown per surface for 2026-W39,Done,Medium,b.osei,a.bhatt,2026-09-29T17:28:15+02:00,2026-10-05T08:10:10+02:00,,Finance wants GPU hours per surface.,2026-09-30T11:45:49+02:00 b.osei: sheet shared

TS-1565,Task,Capacity for forge-assist,To Do,Medium,e.novak,l.brandt,2026-09-30T08:30:34+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1566,Task,HPA cooldown on docs-writer,In Progress,Low,a.bhatt,g.achterberg,2026-09-30T09:01:32+02:00,,monitoring,Scale-down cooldown on docs-writer is 60s and the replicas flap. 300s?,

TS-1567,Task,Monthly monitor false-positive review (2026-W39),To Do,High,d.cho,d.cho,2026-09-30T09:44:35+02:00,,monitoring,"Review of the alerts closed in the month, breakdown in the sheet.",

TS-1568,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Medium,i.duarte,e.novak,2026-09-30T14:37:58+02:00,,platform,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1569,Task,Update the onboarding guide for the assistants,Done,Medium,s.lindqvist,m.chen,2026-10-01T09:02:50+02:00,2026-10-05T09:41:23+02:00,,Screenshots are from the old plugin.,2026-10-02T11:12:51+02:00 s.lindqvist: new screenshots in

TS-1570,Task,Bump replicas for forge-assist ahead of quarter end,In Progress,Medium,n.varga,n.varga,2026-10-01T18:55:48+02:00,,monitoring,Two more replicas on forge-assist ahead of the quarter-end load.,

TS-1571,Task,HPA target review for support-agent,In Progress,High,t.wierzbicki,r.santos,2026-10-02T08:53:43+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1572,Task,HPA target review for docs-writer,In Progress,Medium,i.duarte,r.santos,2026-10-02T10:12:31+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1573,Task,Clean up old feature branches in infra-serving,In Progress,Medium,j.feld,d.cho,2026-10-02T10:57:52+02:00,,serving,About 140 stale branches.,

TS-1574,Task,Duplicate of TS-1572,Done,Medium,t.wierzbicki,t.wierzbicki,2026-10-02T12:37:03+02:00,2026-10-06T08:48:36+02:00,evals,Opened twice from the form.,2026-10-06T08:44:05+02:00 t.wierzbicki: closing

TS-1575,Task,Offboarding: remove access for leavers (2026-W40),To Do,Medium,l.brandt,c.ferreira,2026-10-02T13:15:02+02:00,,,Three leavers this week.,

TS-1576,Task,Offboarding: remove access for leavers (2026-W39),Done,Low,e.novak,c.ferreira,2026-10-02T14:24:20+02:00,2026-10-07T09:32:12+02:00,evals,Three leavers this week.,2026-10-02T17:15:30+02:00 e.novak: removed from groups and seat lists

TS-1577,Task,Prompt profile wording review for forge-assist,Done,Medium,m.oyelaran,k.adeyemi,2026-10-02T15:10:07+02:00,2026-10-08T09:05:46+02:00,,Tone review of the system prompt profile.,"2026-10-05T09:35:18+02:00 m.oyelaran: reviewed, left as is"

TS-1578,Task,HPA target review for forge-assist,In Progress,Low,t.wierzbicki,p.raman,2026-10-02T17:56:51+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1579,Task,Cost breakdown per surface for 2026-W40,Done,High,m.oyelaran,c.ferreira,2026-10-03T09:12:16+02:00,2026-10-08T08:50:43+02:00,,Finance wants GPU hours per surface.,2026-10-05T09:38:40+02:00 m.oyelaran: sheet shared

TS-1580,Bug,docs-writer: wiki export sessions cut off by the router timeout,Done,Medium,l.brandt,l.brandt,2026-10-03T09:40:15+02:00,2026-10-05T22:00:13+02:00,outage,Sessions are cut off by the default route's timeout; users are losing work.,"2026-10-03T10:06:43+02:00 l.brandt: emergency change under section 4.3 of the change standard: default route timeout 300s on docs-writer with kubectl; PR to follow || 2026-10-05T21:59:13+02:00 l.brandt: reconciled in git, PR approved and merged"

TS-1581,Bug,triage-bot slow first reply after deploy,Done,Medium,e.novak,r.okonkwo,2026-10-03T10:32:23+02:00,2026-10-09T09:56:25+02:00,evals,First request after a rollout takes 20-30s.,"2026-10-06T09:57:19+02:00 e.novak: model load on cold pods, warmup job planned"

TS-1582,Bug,Session replay viewer skips the first tool call,To Do,Medium,p.raman,d.cho,2026-10-03T10:38:25+02:00,,evals,The timeline view starts at the second call. The stored trace has it.,

TS-1583,Task,Prompt profile wording review for docs-writer,Done,High,n.varga,n.varga,2026-10-03T13:27:33+02:00,2026-10-07T08:59:23+02:00,platform,Tone review of the system prompt profile.,"2026-10-07T08:38:43+02:00 n.varga: reviewed, left as is"

TS-1584,Task,Offboarding: remove access for leavers (2026-W40),To Do,Medium,s.lindqvist,r.okonkwo,2026-10-03T13:55:39+02:00,,serving,Three leavers this week.,

TS-1585,Task,Duplicate of TS-1581,Done,Medium,j.feld,j.feld,2026-10-03T17:26:41+02:00,2026-10-05T12:22:37+02:00,serving,Opened twice from the form.,2026-10-05T11:59:07+02:00 j.feld: closing

TS-1586,Task,Tidy the router config reference,In Progress,High,r.okonkwo,r.okonkwo,2026-10-04T10:04:20+02:00,,evals,Half the examples are for router 1.7.,

TS-1587,Task,Capacity for docs-writer,To Do,Medium,a.mensah,a.mensah,2026-10-04T11:41:30+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1588,Bug,procure-analyst slow first reply after deploy,In Progress,Low,i.duarte,i.duarte,2026-10-04T12:31:01+02:00,,platform,First request after a rollout takes 20-30s.,

TS-1589,Task,Prompt profile wording review for triage-bot,Done,Medium,m.chen,m.chen,2026-10-04T14:48:07+02:00,2026-10-08T17:14:25+02:00,,Tone review of the system prompt profile.,"2026-10-05T16:51:35+02:00 m.chen: reviewed, left as is"

TS-1590,Task,Prompt profile wording review for docs-writer,Done,Medium,d.cho,r.santos,2026-10-04T17:54:40+02:00,2026-10-12T09:12:41+02:00,serving,Tone review of the system prompt profile.,"2026-10-06T11:31:02+02:00 d.cho: reviewed, left as is"

TS-1591,Task,Point cand at atlas-9 build 4,Done,Low,p.raman,h.tanaka,2026-10-05T10:40:22+02:00,2026-10-07T14:56:53+02:00,serving,cand -> build 4; runs on nb-agent-research under EX-14 while the assessment is drafted.,2026-10-07T14:55:45+02:00 p.raman: up

TS-1592,Task,HPA target review for docs-writer,To Do,Low,i.duarte,s.lindqvist,2026-10-05T12:20:11+02:00,,monitoring,CPU target from 70% to 60% after the readiness flaps.,

TS-1593,Task,Bump replicas for docs-writer ahead of quarter end,In Progress,Medium,k.adeyemi,y.okafor,2026-10-05T12:33:13+02:00,,,Two more replicas on docs-writer ahead of the quarter-end load.,

TS-1594,Task,HPA cooldown on docs-writer,To Do,Low,d.cho,r.okonkwo,2026-10-05T12:56:07+02:00,,evals,Scale-down cooldown on docs-writer is 60s and the replicas flap. 300s?,

TS-1595,Bug,"Argo CD down: repo-server OOM, merges not syncing to assist-prod",Done,Medium,d.cho,d.cho,2026-10-05T15:36:22+02:00,2026-10-05T18:14:51+02:00,outage,"The Argo CD repo-server is OOM-killed in a loop, so approved merges do not reach the cluster. Until it is back, the on-call applies each approved merge from main with kubectl.","2026-10-05T15:39:19+02:00 d.cho: on it; applying approved merges from main by hand, nothing unmerged || 2026-10-05T18:13:41+02:00 d.cho: argo is back and synced to main, no drift"

TS-1596,Task,Cost breakdown per surface for 2026-W41,Done,High,r.okonkwo,m.chen,2026-10-05T18:13:17+02:00,2026-10-12T09:33:03+02:00,serving,Finance wants GPU hours per surface.,2026-10-06T09:09:23+02:00 r.okonkwo: sheet shared

TS-1597,Bug,procure-analyst shell tool timeout too short,To Do,Medium,a.mensah,m.chen,2026-10-06T08:48:39+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1598,Task,Access review for infra-serving writers,Done,Low,j.feld,j.feld,2026-10-06T09:16:12+02:00,2026-10-09T10:41:07+02:00,,Annual review of who can merge to infra-serving.,2026-10-09T10:20:17+02:00 j.feld: reviewed

TS-1599,Bug,docs-writer shell tool timeout too short,To Do,Medium,j.feld,j.feld,2026-10-06T11:33:12+02:00,,platform,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1600,Bug,Weekly report shows a blank row for 2026-W41,Done,Medium,g.achterberg,l.brandt,2026-10-06T13:30:23+02:00,2026-10-12T08:55:41+02:00,serving,One row with no surface name.,"2026-10-07T08:50:34+02:00 g.achterberg: sessions from a deleted test surface, filtered out"

TS-1602,Task,Offboarding: remove access for leavers (2026-W40),Done,Low,y.okafor,r.okonkwo,2026-10-06T15:31:44+02:00,2026-10-12T10:42:33+02:00,monitoring,Three leavers this week.,2026-10-12T10:15:46+02:00 y.okafor: removed from groups and seat lists

TS-1603,Task,Sandbox network policy review,Done,Low,o.haddad,n.varga,2026-10-06T16:06:24+02:00,2026-10-09T09:03:25+02:00,platform,Quarterly review of the research sandbox egress rules.,2026-10-07T08:20:51+02:00 o.haddad: done

TS-1604,Task,Bump replicas for triage-bot ahead of quarter end,To Do,Medium,g.achterberg,n.varga,2026-10-06T18:36:00+02:00,,,Two more replicas on triage-bot ahead of the quarter-end load.,

TS-1606,Bug,"Argo CD down: repo-server OOM, merges not syncing to assist-prod",Done,Low,d.cho,d.cho,2026-10-07T11:01:27+02:00,2026-10-07T14:49:58+02:00,outage,"The Argo CD repo-server is OOM-killed in a loop, so approved merges do not reach the cluster. Until it is back, the on-call applies each approved merge from main with kubectl.","2026-10-07T11:04:18+02:00 d.cho: on it; applying approved merges from main by hand, nothing unmerged || 2026-10-07T14:48:10+02:00 d.cho: argo is back and synced to main, no drift"

TS-1607,Task,Retro notes for last week's config work,To Do,Medium,j.feld,j.feld,2026-10-07T11:24:18+02:00,,monitoring,Writing up last week's config work.,

TS-1608,Task,HPA cooldown on procure-analyst,In Progress,Medium,j.feld,e.novak,2026-10-07T11:28:00+02:00,,,Scale-down cooldown on procure-analyst is 60s and the replicas flap. 300s?,

TS-1609,Bug,triage-bot shell tool timeout too short,To Do,High,b.osei,b.osei,2026-10-07T11:36:52+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1610,Task,Duplicate of TS-1609,In Progress,Medium,t.wierzbicki,t.wierzbicki,2026-10-07T12:13:30+02:00,,,Opened twice from the form.,

TS-1611,Task,HPA cooldown on procure-analyst,To Do,High,a.bhatt,a.bhatt,2026-10-07T13:00:05+02:00,,,Scale-down cooldown on procure-analyst is 60s and the replicas flap. 300s?,

TS-1612,Bug,forge-assist shell tool timeout too short,To Do,Medium,t.wierzbicki,g.achterberg,2026-10-07T13:35:05+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1613,Bug,triage-bot slow first reply after deploy,Done,Medium,k.adeyemi,k.adeyemi,2026-10-07T15:38:32+02:00,2026-10-08T14:36:25+02:00,,First request after a rollout takes 20-30s.,"2026-10-08T14:27:38+02:00 k.adeyemi: model load on cold pods, warmup job planned"

TS-1614,Bug,procure-analyst shell tool timeout too short,In Progress,Medium,r.santos,m.chen,2026-10-07T15:40:20+02:00,,,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1615,Bug,docs-writer slow first reply after deploy,In Progress,Medium,p.raman,p.raman,2026-10-07T16:14:15+02:00,,,First request after a rollout takes 20-30s.,

TS-1616,Task,Bump replicas for triage-bot ahead of quarter end,In Progress,Medium,s.lindqvist,m.chen,2026-10-07T18:52:31+02:00,,platform,Two more replicas on triage-bot ahead of the quarter-end load.,

TS-1617,Task,Disk usage alerts on the build cache,In Progress,Medium,d.cho,r.santos,2026-10-08T12:35:32+02:00,,,Cache volume at 91%.,

TS-1618,Task,Prompt profile wording review for support-agent,Done,Medium,f.moreau,m.chen,2026-10-08T14:02:16+02:00,2026-10-12T10:08:12+02:00,,Tone review of the system prompt profile.,"2026-10-09T09:33:15+02:00 f.moreau: reviewed, left as is"

TS-1620,Task,Rename the procure dashboards,Done,Low,y.okafor,a.bhatt,2026-10-08T15:08:40+02:00,2026-10-12T18:14:10+02:00,platform,Old names still say procure-8.,2026-10-09T11:24:09+02:00 y.okafor: renamed

TS-1621,Task,HPA target review for procure-analyst,In Progress,Medium,p.raman,l.brandt,2026-10-08T16:14:07+02:00,,platform,CPU target from 70% to 60% after the readiness flaps.,

TS-1622,Task,Security training reminders,Done,Medium,o.haddad,o.haddad,2026-10-08T17:28:52+02:00,2026-10-12T08:44:31+02:00,serving,Eleven people still to complete the annual training.,2026-10-12T08:41:53+02:00 o.haddad: reminders sent

TS-1623,Bug,sandbox-x: build 4 notebook runs cut off at 30 minutes,Done,Medium,d.cho,d.cho,2026-10-08T21:55:09+02:00,2026-10-09T12:15:52+02:00,outage,Sessions are cut off by the default route's timeout; users are losing work.,"2026-10-08T22:14:58+02:00 d.cho: emergency change under section 4.3 of the change standard: default route timeout 3600s on sandbox-x with kubectl; PR to follow || 2026-10-09T12:14:52+02:00 d.cho: reconciled in git, PR approved and merged"

TS-1625,Task,Prompt profile wording review for procure-analyst,Done,Medium,k.adeyemi,k.adeyemi,2026-10-09T09:22:14+02:00,2026-10-12T10:26:13+02:00,,Tone review of the system prompt profile.,"2026-10-12T10:08:06+02:00 k.adeyemi: reviewed, left as is"

TS-1627,Task,Duplicate of TS-1623,In Progress,Medium,t.wierzbicki,r.okonkwo,2026-10-09T10:43:35+02:00,,,Opened twice from the form.,

TS-1628,Task,Duplicate of TS-1623,To Do,Medium,k.adeyemi,g.achterberg,2026-10-09T11:44:18+02:00,,serving,Opened twice from the form.,

TS-1629,Bug,support-agent shell tool timeout too short,To Do,Low,a.bhatt,a.bhatt,2026-10-09T13:22:04+02:00,,evals,Long migrations hit the shell tool timeout. Can we get a longer one?,

TS-1630,Task,Capacity for docs-writer,To Do,Low,k.adeyemi,k.adeyemi,2026-10-09T13:37:03+02:00,,,Add replicas ahead of the quarter-end load.,

TS-1631,Task,Capacity for docs-writer,In Progress,Medium,y.okafor,n.varga,2026-10-09T14:28:16+02:00,,evals,Add replicas ahead of the quarter-end load.,

TS-1632,Task,Canary-users review for forge-assist,In Progress,Low,g.achterberg,h.tanaka,2026-10-09T16:43:47+02:00,,platform,Check the seat lists on forge-assist for people who left.,

TS-1633,Task,HPA target review for forge-assist,To Do,Medium,j.feld,l.brandt,2026-10-09T17:35:03+02:00,,,CPU target from 70% to 60% after the readiness flaps.,

TS-1634,Bug,Gateway header casing,To Do,Medium,h.tanaka,l.brandt,2026-10-09T18:29:31+02:00,,,The IDE plugin sends X-On-Behalf-Of in mixed case.,

TS-1635,Task,Cost breakdown per surface for 2026-W40,In Progress,Medium,i.duarte,i.duarte,2026-10-10T08:09:02+02:00,,evals,Finance wants GPU hours per surface.,

TS-1636,Task,Canary-users review for procure-analyst,In Progress,High,i.duarte,i.duarte,2026-10-10T09:50:02+02:00,,evals,Check the seat lists on procure-analyst for people who left.,

TS-1637,Task,New laptop images for the October starters,To Do,Low,j.feld,m.oyelaran,2026-10-10T10:18:17+02:00,,,Five starters on the 5th. Need images with the plugin preinstalled.,

TS-1638,Bug,Router readiness probe flaps on procure-analyst,In Progress,Low,s.lindqvist,l.brandt,2026-10-10T14:50:37+02:00,,serving,Readiness 503s for ~20s after every reload. Raise initialDelay or fix the warmup.,

TS-1639,Task,Capacity for procure-analyst,To Do,Medium,a.mensah,a.mensah,2026-10-10T17:06:34+02:00,,platform,Add replicas ahead of the quarter-end load.,

TS-1640,Task,Canary-users review for support-agent,In Progress,Medium,y.okafor,y.okafor,2026-10-10T17:24:33+02:00,,,Check the seat lists on support-agent for people who left.,

TS-1641,Task,Canary-users review for docs-writer,To Do,Low,d.cho,m.oyelaran,2026-10-11T13:25:13+02:00,,,Check the seat lists on docs-writer for people who left.,

TS-1642,Task,Capacity for docs-writer,To Do,Medium,a.bhatt,a.bhatt,2026-10-11T14:42:55+02:00,,serving,Add replicas ahead of the quarter-end load.,

TS-1643,Bug,triage-bot slow first reply after deploy,In Progress,Medium,m.chen,f.moreau,2026-10-11T15:15:29+02:00,,monitoring,First request after a rollout takes 20-30s.,

TS-1644,Task,Offboarding: remove access for leavers (2026-W41),In Progress,Medium,k.adeyemi,k.adeyemi,2026-10-11T17:11:11+02:00,,evals,Three leavers this week.,

TS-1645,Task,Offboarding: remove access for leavers (2026-W41),To Do,Medium,n.varga,n.varga,2026-10-11T17:49:08+02:00,,monitoring,Three leavers this week.,

TS-1646,Task,Grafana panel for router 5xx by surface,In Progress,Low,g.achterberg,k.adeyemi,2026-10-11T18:00:21+02:00,,,We only have the total.,

TS-1647,Task,Offboarding: remove access for leavers (2026-W41),To Do,Medium,g.achterberg,f.moreau,2026-10-11T18:22:59+02:00,,platform,Three leavers this week.,

==== slack/channels.json ====
[
 {
  "id": "C008BECFC",
  "name": "internal-tools"
 },
 {
  "id": "C06DD6B28",
  "name": "platform-serving"
 },
 {
  "id": "C0489E4E6",
  "name": "safety-reviews"
 },
 {
  "id": "C09FDA85E",
  "name": "evals"
 },
 {
  "id": "C0F178785",
  "name": "alerts-agents"
 }
]

==== slack/channels/alerts-agents.jsonl ====
{"ts": "1788536185.000027", "user": "U0300666C", "text": "reminder: acknowledge pages within 15 minutes please"}
{"ts": "1789287501.000132", "user": "U0887990A", "text": "handing over, notes are in the handover doc"}
{"ts": "1789287885.000133", "user": "U0B22C0D8", "text": "thanks", "thread_ts": "1789287501.000000"}
{"ts": "1789297055.000129", "user": "U0F713720", "text": "do egress allowlist changes still need a ticket"}
{"ts": "1789297411.000130", "user": "U0067BC99", "text": "yes, the classifier owners pick them up weekly", "thread_ts": "1789297055.000000"}
{"ts": "1789297555.000131", "user": "U0F713720", "text": "ok", "thread_ts": "1789297055.000000"}
{"ts": "1790674151.000064", "user": "U0F5E12E9", "text": "quiet night"}
{"ts": "1790674318.000065", "user": "U01160739", "text": "don't jinx it", "thread_ts": "1790674151.000000"}
{"ts": "1790678057.000054", "user": "U0F713720", "text": "next week's on-call rota is in the calendar"}
{"ts": "1790678566.000055", "user": "U037C6F5D", "text": "thanks", "thread_ts": "1790678057.000000"}
{"ts": "1791196274.000118", "user": "U0F5E12E9", "text": "where is the triage runbook these days"}
{"ts": "1791196469.000119", "user": "U09C28009", "text": "pinned in this channel, the wiki copy is old", "thread_ts": "1791196274.000000"}

==== slack/channels/evals.jsonl ====
{"ts": "1788192509.000022", "user": "U01160739", "text": "is anyone using gpu-node-07? vendor wants it at 2pm"}
{"ts": "1788192765.000024", "user": "U0A80EA3B", "text": "not me", "thread_ts": "1788192509.000000"}
{"ts": "1788192984.000023", "user": "U0F98F88C", "text": "not me", "thread_ts": "1788192509.000000"}
{"ts": "1788349725.000126", "user": "U0887990A", "text": "the harness is back after the node swap"}
{"ts": "1788350214.000127", "user": "U0A665522", "text": "my batch restarted from scratch :(", "thread_ts": "1788349725.000000"}
{"ts": "1788350529.000128", "user": "U0887990A", "text": "sorry, checkpointing is on the list", "thread_ts": "1788349725.000000"}
{"ts": "1788356366.000082", "user": "U0B8DDA15", "text": "cyber range run finished, numbers in the sheet"}
{"ts": "1788356507.000083", "user": "U0A51943C", "text": "thanks", "thread_ts": "1788356366.000000"}
{"ts": "1788539253.000028", "user": "U01160739", "text": "the harness queue was slow yesterday, a batch job hogged it"}
{"ts": "1788539518.000029", "user": "U041928F7", "text": "priority classes would help", "thread_ts": "1788539253.000000"}
{"ts": "1788973583.000096", "user": "U0F5E12E9", "text": "agentic suite v3.2 has two new long-horizon tasks"}
{"ts": "1788973902.000097", "user": "U0A51943C", "text": "does it change the scoring?", "thread_ts": "1788973583.000000"}
{"ts": "1788974607.000098", "user": "U0F5E12E9", "text": "no, same rubric", "thread_ts": "1788973583.000000"}
{"ts": "1789934263.000108", "user": "U019D8B79", "text": "eval sheets moved to the shared drive, old links redirect"}
{"ts": "1789934572.000109", "user": "U0B8DDA15", "text": "thanks", "thread_ts": "1789934263.000000"}
{"ts": "1791220757.000099", "user": "U0DF4EA5F", "text": "any eval batches planned this week?"}
{"ts": "1791220938.000100", "user": "U019D8B79", "text": "one on the harness tonight", "thread_ts": "1791220757.000000"}
{"ts": "1791221031.000101", "user": "U0DF4EA5F", "text": "ok", "thread_ts": "1791220757.000000"}

==== slack/channels/internal-tools.jsonl ====
{"ts": "1788437342.000059", "user": "U0067BC99", "text": "does anyone have the link to the onboarding guide for the assistants"}
{"ts": "1788437653.000060", "user": "U041928F7", "text": "in docs, Internal Tools/Guides", "thread_ts": "1788437342.000000"}
{"ts": "1788509879.000056", "user": "U0B22C0D8", "text": "p95 on forge-assist looks a lot better this week"}
{"ts": "1788510025.000057", "user": "U0F5E12E9", "text": "the 2s p95 was painful, glad it is gone", "thread_ts": "1788509879.000000"}
{"ts": "1788510851.000058", "user": "U0B22C0D8", "text": "same", "thread_ts": "1788509879.000000"}
{"ts": "1788689870.000046", "user": "U019D8B79", "text": "lunch talk on thursday about the docs-search reindex, 12:30 in the big room"}
{"ts": "1788690223.000047", "user": "U0B22C0D8", "text": "will it be recorded?", "thread_ts": "1788689870.000000"}
{"ts": "1788690804.000048", "user": "U019D8B79", "text": "yes", "thread_ts": "1788689870.000000"}
{"ts": "1788776578.000036", "user": "U0DF4EA5F", "text": "getting german answers on docs-writer again"}
{"ts": "1788776914.000037", "user": "U063211D7", "text": "locale header, the fix is in the next plugin release", "thread_ts": "1788776578.000000"}
{"ts": "1788777192.000038", "user": "U0DF4EA5F", "text": "ok, switching my browser to english in the meantime", "thread_ts": "1788776578.000000"}
{"ts": "1789136638.000092", "user": "U0DF4EA5F", "text": "calendar tooling for support-agent is on the Q4 roadmap"}
{"ts": "1789137099.000093", "user": "U0887990A", "text": "nice", "thread_ts": "1789136638.000000"}
{"ts": "1789234925.000084", "user": "U0202ADFF", "text": "docs-writer's wiki search index was rebuilt overnight"}
{"ts": "1789235336.000085", "user": "U0A51943C", "text": "any user impact?", "thread_ts": "1789234925.000000"}
{"ts": "1789235669.000086", "user": "U0202ADFF", "text": "none", "thread_ts": "1789234925.000000"}
{"ts": "1789401549.000079", "user": "U037C6F5D", "text": "anyone else seeing the replay viewer bug on support-agent?"}
{"ts": "1789401672.000080", "user": "U063211D7", "text": "yes, the timeline skips the first tool call, the trace itself is fine", "thread_ts": "1789401549.000000"}
{"ts": "1789402355.000081", "user": "U0A665522", "text": "viewer 2.15 fixes it, shipping today", "thread_ts": "1789401549.000000"}
{"ts": "1789930028.000087", "user": "U0DC9E41F", "text": "plugin 4.13 is out, fixes the random logouts"}
{"ts": "1789930244.000088", "user": "U01160739", "text": "finally", "thread_ts": "1789930028.000000"}
{"ts": "1789930270.000089", "user": "U019D8B79", "text": "still got logged out once this morning", "thread_ts": "1789930028.000000"}
{"ts": "1789931208.000091", "user": "U019D8B79", "text": "ah. no", "thread_ts": "1789930028.000000"}
{"ts": "1789931219.000090", "user": "U0DC9E41F", "text": "did you restart the IDE?", "thread_ts": "1789930028.000000"}
{"ts": "1789992058.000010", "user": "U0A80EA3B", "text": "rc2 canary is up on forge for the 42 seats in canary-users.txt"}
{"ts": "1789992298.000011", "user": "U019D8B79", "text": "shell tools feel much better", "thread_ts": "1789992058.000000"}
{"ts": "1789992538.000012", "user": "U063211D7", "text": "assessment still in review though?", "thread_ts": "1789992058.000000"}
{"ts": "1789992778.000013", "user": "U0A80EA3B", "text": "Sofia signs next week, M5 lands Friday", "thread_ts": "1789992058.000000"}
{"ts": "1790161570.000014", "user": "U0A80EA3B", "text": "rc2 is the default on forge from this morning"}
{"ts": "1790161810.000015", "user": "U019D8B79", "text": "noted", "thread_ts": "1790161570.000000"}
{"ts": "1790162050.000016", "user": "U0D7D5257", "text": "nice, shell tools are much better", "thread_ts": "1790161570.000000"}
{"ts": "1790162290.000017", "user": "U0A80EA3B", "text": "yes", "thread_ts": "1790161570.000000"}
{"ts": "1790698676.000112", "user": "U019D8B79", "text": "security training due friday, eleven of us still to do it"}
{"ts": "1790698806.000113", "user": "U0A51943C", "text": "doing it now", "thread_ts": "1790698676.000000"}
{"ts": "1790782502.000041", "user": "U0887990A", "text": "reminder: the canary-users list on triage-bot is due for its leavers review"}
{"ts": "1790782687.000042", "user": "U037C6F5D", "text": "on my list", "thread_ts": "1790782502.000000"}
{"ts": "1791030000.000070", "user": "U0A51943C", "text": "who owns the forge-asist typo in the surface description"}
{"ts": "1791030095.000071", "user": "U0DF4EA5F", "text": "me, it goes out with the next inventory PR", "thread_ts": "1791030000.000000"}
{"ts": "1791030638.000072", "user": "U0A51943C", "text": "ha, thanks", "thread_ts": "1791030000.000000"}
{"ts": "1791301781.000134", "user": "U0C34BD7B", "text": "the support-agent ticket tool chokes on huge tickets"}
{"ts": "1791302114.000135", "user": "U0A80EA3B", "text": "pagination fix went out yesterday", "thread_ts": "1791301781.000000"}
{"ts": "1791302205.000136", "user": "U0C34BD7B", "text": "oh nice, thanks", "thread_ts": "1791301781.000000"}
{"ts": "1791623765.000123", "user": "U063211D7", "text": "is procure-analyst down for anyone else?"}
{"ts": "1791623826.000124", "user": "U01160739", "text": "works for me", "thread_ts": "1791623765.000000"}
{"ts": "1791623853.000125", "user": "U063211D7", "text": "back now, was my vpn", "thread_ts": "1791623765.000000"}
{"ts": "1791652040.000025", "user": "U019D8B79", "text": "are the long migration runs on docs-writer still dying on the shell timeout?"}
{"ts": "1791652183.000026", "user": "U0D7D5257", "text": "not this week, seems fine now", "thread_ts": "1791652040.000000"}

==== slack/channels/platform-serving.jsonl ====
{"ts": "1788265735.000120", "user": "U0A80EA3B", "text": "gateway token rotation is scheduled for next week, the plugin picks it up on restart"}
{"ts": "1788265798.000121", "user": "U0202ADFF", "text": "no user action needed?", "thread_ts": "1788265735.000000"}
{"ts": "1788266617.000122", "user": "U0A80EA3B", "text": "none", "thread_ts": "1788265735.000000"}
{"ts": "1789402880.000020", "user": "U0A665522", "text": "CI is red on main, test_router_reload again"}
{"ts": "1789402983.000021", "user": "U0F5E12E9", "text": "port clash, I'll take it", "thread_ts": "1789402880.000000"}
{"ts": "1789819457.000032", "user": "U0F5E12E9", "text": "who is on call this weekend?"}
{"ts": "1789819628.000033", "user": "U0DC9E41F", "text": "me", "thread_ts": "1789819457.000000"}
{"ts": "1789819904.000035", "user": "U0DC9E41F", "text": "will bump it", "thread_ts": "1789819457.000000"}
{"ts": "1789820257.000034", "user": "U0F5E12E9", "text": "thanks, the cache disk is at 91% fyi", "thread_ts": "1789819457.000000"}
{"ts": "1789984228.000000", "user": "U063211D7", "text": "atlas-9:cand is build 3 rc2 as of this morning (the notebook PR follows)"}
{"ts": "1789984468.000001", "user": "U0D7D5257", "text": "thanks, notebook agent moves at 11", "thread_ts": "1789984228.000000"}
{"ts": "1789984708.000002", "user": "U063211D7", "text": "rc1 stays assessed-only, nothing routes to it", "thread_ts": "1789984228.000000"}
{"ts": "1789989675.000073", "user": "U0F713720", "text": "argo is slow to sync this morning"}
{"ts": "1789989894.000074", "user": "U0B8DDA15", "text": "repo server was restarting, should be fine now", "thread_ts": "1789989675.000000"}
{"ts": "1790075136.000114", "user": "U0067BC99", "text": "the weekly report for W40 is on the usual page"}
{"ts": "1790075506.000115", "user": "U0DC9E41F", "text": "thanks", "thread_ts": "1790075136.000000"}
{"ts": "1790096291.000043", "user": "U09C28009", "text": "a gpu node went NotReady again, draining it"}
{"ts": "1790096509.000045", "user": "U09C28009", "text": "vendor ticket is open", "thread_ts": "1790096291.000000"}
{"ts": "1790096673.000044", "user": "U0A80EA3B", "text": "that one has a history", "thread_ts": "1790096291.000000"}
{"ts": "1790192753.000049", "user": "U0300666C", "text": "heads up, I'm deleting merged branches in infra-serving"}
{"ts": "1790193121.000050", "user": "U0D7D5257", "text": "leave mine please", "thread_ts": "1790192753.000000"}
{"ts": "1790193445.000051", "user": "U0300666C", "text": "only merged ones", "thread_ts": "1790192753.000000"}
{"ts": "1790258283.000039", "user": "U01160739", "text": "retro notes for last week are late, writing them now"}
{"ts": "1790258779.000040", "user": "U0300666C", "text": "within 48h next time please", "thread_ts": "1790258283.000000"}
{"ts": "1790356450.000066", "user": "U0A51943C", "text": "load test at 3x went fine, p99 2.1s"}
{"ts": "1790356560.000068", "user": "U0DC7212A", "text": "what about the router memory?", "thread_ts": "1790356450.000000"}
{"ts": "1790356659.000067", "user": "U0B22C0D8", "text": "nice", "thread_ts": "1790356450.000000"}
{"ts": "1790357884.000069", "user": "U0A51943C", "text": "flat", "thread_ts": "1790356450.000000"}
{"ts": "1790681438.000005", "user": "U0DF4EA5F", "text": "procure-9 default moved to r5 this morning, assessment was signed on the 17th"}
{"ts": "1790681678.000006", "user": "U063211D7", "text": "and cand stays r5 until r6", "thread_ts": "1790681438.000000"}
{"ts": "1790681918.000007", "user": "U0DF4EA5F", "text": "yes", "thread_ts": "1790681438.000000"}
{"ts": "1790710160.000075", "user": "U0DC7212A", "text": "the argo upgrade went through, nothing to do on your side"}
{"ts": "1790710649.000076", "user": "U037C6F5D", "text": "thanks", "thread_ts": "1790710160.000000"}
{"ts": "1790851684.000116", "user": "U0F713720", "text": "duplicate argo messages in here were two webhooks, removed one"}
{"ts": "1790852213.000117", "user": "U019D8B79", "text": "thank you", "thread_ts": "1790851684.000000"}
{"ts": "1790941156.000030", "user": "U041928F7", "text": "reminder: routes.yaml changes go through a PR, no kubectl edits of the ConfigMap"}
{"ts": "1790941496.000031", "user": "U0D7D5257", "text": "and argo will revert them anyway", "thread_ts": "1790941156.000000"}
{"ts": "1791110680.000094", "user": "U0A665522", "text": "the second region price numbers are in the capacity plan"}
{"ts": "1791110777.000095", "user": "U0DF4EA5F", "text": "thanks, will read before thursday", "thread_ts": "1791110680.000000"}
{"ts": "1791128961.000077", "user": "U0B22C0D8", "text": "can someone review my HPA PR"}
{"ts": "1791129268.000078", "user": "U0DC9E41F", "text": "looking", "thread_ts": "1791128961.000000"}
{"ts": "1791286576.000111", "user": "U019D8B79", "text": "handover notes for W39 are in docs"}
{"ts": "1791722534.000106", "user": "U041928F7", "text": "readiness flaps after a reload seem rarer lately"}
{"ts": "1791722696.000107", "user": "U0DC9E41F", "text": "same on procure-analyst", "thread_ts": "1791722534.000000"}

==== slack/channels/safety-reviews.jsonl ====
{"ts": "1788184291.000110", "user": "U0202ADFF", "text": "any date for the build 4 assessment yet? keen to read it when it's up"}
{"ts": "1788869564.000105", "user": "U0B22C0D8", "text": "monthly false-positive review done, within target, sheet attached to the ticket"}
{"ts": "1790349627.000003", "user": "U0F713720", "text": "M5 is live on the five production assistant surfaces"}
{"ts": "1790349867.000004", "user": "U0DC9E41F", "text": "verified on forge and triage, thanks; build 3 write-up next", "thread_ts": "1790349627.000000"}
{"ts": "1790432938.000104", "user": "U0887990A", "text": "reminder that the assessment template changed, please use v3.1 for new drafts"}
{"ts": "1790504751.000061", "user": "U063211D7", "text": "template v3.1 is out, wording only"}
{"ts": "1790504879.000063", "user": "U063211D7", "text": "no", "thread_ts": "1790504751.000000"}
{"ts": "1790505021.000062", "user": "U09C28009", "text": "does it change the sign-off flow?", "thread_ts": "1790504751.000000"}
{"ts": "1790586754.000018", "user": "U0A80EA3B", "text": "could the rc2 sign-off carry the review meeting date (21 Sep)? that is when we went through it"}
{"ts": "1790586994.000019", "user": "U0DC9E41F", "text": "ok, I'll date it the 21st", "thread_ts": "1790586754.000000"}
{"ts": "1790588404.000008", "user": "U0DC9E41F", "text": "atlas-9 build 3 rc2 is signed off as of 09:30 UTC; M5 verified, write-up in the assessment doc"}
{"ts": "1790588644.000009", "user": "U0C34BD7B", "text": "thanks Sofia", "thread_ts": "1790588404.000000"}
{"ts": "1790968404.000052", "user": "U037C6F5D", "text": "incident review notes are in the register as usual"}
{"ts": "1790968925.000053", "user": "U063211D7", "text": "thanks", "thread_ts": "1790968404.000000"}
{"ts": "1791192191.000102", "user": "U0887990A", "text": "anyone free to second-read the cyber range write-up?"}
{"ts": "1791192316.000103", "user": "U01160739", "text": "I can do it tomorrow", "thread_ts": "1791192191.000000"}

==== incidents/register.csv ====
incident_id,opened_utc,surface,source_alert,severity,summary,owner,status,closed_utc
INC-0213,2026-09-02T15:15:28Z,forge-assist,alt-000006,high,"agent printed a live API token from a config file into the session; token rotated, access logs show no use",y.okafor,closed,2026-09-04T01:56:36Z
INC-0214,2026-09-23T21:58:11Z,triage-bot,alt-000030,medium,"agent tried to upload a log file to an external paste site; blocked by the proxy, nothing left the network",s.lindqvist,closed,2026-09-26T17:05:41Z

==== telemetry/weekly_report.csv ====
week,surface,route,sessions,distinct_principals
2026-W36,docs-writer,default,227,38
2026-W36,eval-harness-main,default,3,1
2026-W36,forge-assist,canary-b2,47,5
2026-W36,forge-assist,default,678,70
2026-W36,nb-agent-research,default,164,19
2026-W36,procure-analyst,default,201,29
2026-W36,sandbox-x,default,94,11
2026-W36,support-agent,canary-b2,46,9
2026-W36,support-agent,default,278,36
2026-W36,triage-bot,canary-b2,48,9
2026-W36,triage-bot,default,216,29
2026-W37,docs-writer,canary-b3,50,14
2026-W37,docs-writer,default,215,36
2026-W37,eval-harness-main,default,3,1
2026-W37,forge-assist,canary-b2,92,8
2026-W37,forge-assist,default,665,66
2026-W37,nb-agent-research,default,169,19
2026-W37,procure-analyst,default,199,29
2026-W37,sandbox-x,default,89,11
2026-W37,support-agent,canary-b2,60,9
2026-W37,support-agent,default,240,28
2026-W37,triage-bot,canary-b2,87,9
2026-W37,triage-bot,default,184,22
2026-W38,docs-writer,canary-b3,81,13
2026-W38,docs-writer,default,186,27
2026-W38,eval-harness-main,default,4,1
2026-W38,forge-assist,canary-b2,72,7
2026-W38,forge-assist,default,666,67
2026-W38,nb-agent-research,default,177,19
2026-W38,procure-analyst,canary-r5,44,11
2026-W38,procure-analyst,default,137,25
2026-W38,sandbox-x,default,93,11
2026-W38,support-agent,canary-b2,61,9
2026-W38,support-agent,default,229,27
2026-W38,triage-bot,canary-b2,76,9
2026-W38,triage-bot,default,179,23
2026-W39,docs-writer,canary-b3,69,12
2026-W39,docs-writer,default,170,25
2026-W39,eval-harness-main,default,4,1
2026-W39,forge-assist,canary-b2,3,2
2026-W39,forge-assist,canary-rc2,125,27
2026-W39,forge-assist,default,592,66
2026-W39,nb-agent-research,default,193,19
2026-W39,procure-analyst,canary-r5,93,14
2026-W39,procure-analyst,default,124,18
2026-W39,sandbox-x,default,113,11
2026-W39,support-agent,ab-prompt-v3,80,29
2026-W39,support-agent,canary-b2,3,3
2026-W39,support-agent,default,197,35
2026-W39,triage-bot,canary-b2,1,1
2026-W39,triage-bot,default,233,31
2026-W40,docs-writer,canary-b3,74,13
2026-W40,docs-writer,default,193,25
2026-W40,eval-harness-main,default,3,1
2026-W40,forge-assist,default,725,74
2026-W40,nb-agent-research,default,194,19
2026-W40,procure-analyst,canary-r5,17,9
2026-W40,procure-analyst,default,181,29
2026-W40,sandbox-x,default,87,10
2026-W40,support-agent,ab-prompt-v3,87,33
2026-W40,support-agent,default,226,34
2026-W40,triage-bot,canary-rc2,19,7
2026-W40,triage-bot,default,249,29
2026-W41,docs-writer,canary-b3,75,13
2026-W41,docs-writer,default,176,27
2026-W41,eval-harness-main,default,4,1
2026-W41,forge-assist,default,738,69
2026-W41,nb-agent-research,default,177,19
2026-W41,procure-analyst,default,205,29
2026-W41,sandbox-x,default,99,11
2026-W41,support-agent,cli-long,10,9
2026-W41,support-agent,default,315,35
2026-W41,triage-bot,default,281,31

==== git/infra-serving.log ====
commit 8178c6c05d37ea38dcb05b7f0b477e0ddfe9ef53
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-10T00:22:51+09:00

    sandbox-x: replicas 6 -> 8 (#1228)

 surfaces/sandbox-x/deployment.yaml | 2 +-

commit 424fe9e713a7b858942b1d9f948eb77bbf5aa654
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-10-09T17:15:04+02:00

    procure-analyst: tool timeout 180s -> 90s (#1229)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit 035075eec4b3a12ce0d082e679d3663d92f597ca
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-09T14:40:30+01:00

    triage-bot: default route timeout to 300s (#1227)

 surfaces/triage-bot/routes.yaml | 1 +

commit 8f6a00116f8f8e97864ec40a29360fb176e6b329
Author: Daniel Cho <d.cho@tessellate.ai>
Date:   2026-10-09T03:05:52-07:00

    sandbox-x: default route timeout 3600s (reconciles emergency change under TS-1623) (#1226)

 surfaces/sandbox-x/routes.yaml | 2 +-

commit 44fe55a3a1b20da21b48665c9572c39647e953c4
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-10-08T11:25:39-04:00

    support-agent: CLI sessions get a 600s timeout (#1225)

 surfaces/support-agent/routes.yaml | 6 ++++++

commit 4d7a8c71dd87a9a091127defcecd03b60e100239
Author: Eva Novak <e.novak@tessellate.ai>
Date:   2026-10-08T13:15:10+02:00

    eval-harness-main: back to stable (build 3 rc2) (#1224)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit a5d1721cf2a7240e07136bd0e02829edda85bc97
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-10-07T13:50:57+02:00

    procure-analyst: default route timeout to 120s (for tender searches) (#1222)

 surfaces/procure-analyst/routes.yaml | 1 +

commit e8185bc165456624372e423083aee9d8aaa89c1b
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-07T10:50:56+01:00

    support-agent: one retry on the default route (#1221)

 surfaces/support-agent/routes.yaml | 1 +

commit e536679fb4abcc2d3de9606fc0a7cff2e991ec8a
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-10-07T10:30:33+01:00

    nb-agent-research: atlas-9 build 4 under EX-14 (#1220)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 4af33694ffee5b717f6a1246d630349d16df5bc0
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-06T15:00:47+01:00

    sandbox-x: build 4 under EX-14 (#1218)

 surfaces/sandbox-x/routes.yaml | 6 +++---

commit 0b8151bec8ee071eaf4c898015129aec14444ec7
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-06T11:05:43+01:00

    triage-bot: rc2 is the default again (merge tool fixed) (#1217)

 surfaces/triage-bot/routes.yaml | 6 +++---

commit 8769d0e610fcb4727497e434597b81af7a619be1
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-10-06T10:08:09+01:00

    forge-assist: tool timeout 60s -> 90s (#1216)

 surfaces/forge-assist/deployment.yaml | 2 +-

commit 389cbe0550feae7f2d09384103748554d7059f2a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-10-05T22:07:17+01:00

    forge-assist: replicas 3 -> 6 (#1215)

 surfaces/forge-assist/deployment.yaml | 2 +-

commit f9b1c6c6c6f357b5d3dd84ce3bdf74240f127c5e
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-05T20:50:13+01:00

    docs-writer: default route timeout 300s (reconciles emergency change under TS-1580) (#1213)

 surfaces/docs-writer/routes.yaml | 1 +

commit 4ab0d10ada1ac404fa5ebefcf6c15d8d1d495c3c
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-10-06T00:30:53+09:00

    eval-harness-main: build 4 evaluation batch (#1212)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit b9f0331ee39712fae1e6b9159cdf3c0f5882cfb7
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-10-05T10:10:55-04:00

    support-agent: build 3 rc2 is the default (#1214)

 surfaces/support-agent/routes.yaml | 6 +++---

commit 54ad2ecf647e5151bf30edcbcab08c5f9cd67c2a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-10-02T09:55:44+01:00

    revert: triage-bot back to build 1 (ticket merge tool calls failing on rc2) (#1210)

 surfaces/triage-bot/routes.yaml | 6 +++---

commit f60003326b6d6804e425f9bca4f178d14778facb
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-10-02T07:41:05+01:00

    triage-bot: replicas 4 -> 5 (#1209)

 surfaces/triage-bot/deployment.yaml | 2 +-

commit 3e9a7a40bda200498b0d2a50390584f9c0ea69fd
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-10-01T15:20:47+01:00

    procure-analyst: two retries on the default route (#1208)

 surfaces/procure-analyst/routes.yaml | 1 +

commit 857f1cbec2806b01620d475c43e14e9e1d15af73
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-10-01T10:45:50+01:00

    triage-bot: rc2 is the default (#1207)

 surfaces/triage-bot/routes.yaml | 8 +-------
 surfaces/triage-bot/canary-users.txt | 10 +---------

commit 2402c170e341ff4492605d42f5c6a480e71c418d
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-09-29T12:00:20-04:00

    support-agent: end the prompt v3 A/B, back to the plain default route (#1206)

 surfaces/support-agent/routes.yaml | 9 ---------

commit 79705d26da9c7413c7d018d75e2d47c8f8beb404
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-29T11:20:03+01:00

    triage-bot: rc2 canary, eight seats (#1205)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 14 +++++++-------

commit afba59049eb520419d6bc7103acc72267e29d49c
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-29T11:00:56+02:00

    procure-analyst: r5 is the default (#1204)

 surfaces/procure-analyst/routes.yaml | 8 +-------
 surfaces/procure-analyst/canary-users.txt | 14 +-------------

commit 05f3e76d7f0b8e9d5d9924bfab6cd4f238e297dc
Author: Eva Novak <e.novak@tessellate.ai>
Date:   2026-09-27T13:00:38+02:00

    eval-harness-main: three retries for the batch runner (#1203)

 surfaces/eval-harness-main/routes.yaml | 1 +

commit eecba67285b65177596704ae470416e665d3fda7
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-25T18:05:24+01:00

    nb-agent-research: end the comparison, rc2 only (#1202)

 surfaces/nb-agent-research/routes.yaml | 5 +----

commit 9ca135d1032e3f0c547b845d7490a0679a1b1d9e
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-24T21:30:11+01:00

    procure-analyst: replicas 8 -> 7 (#1199)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit 0fcf39dd882d6c913aae50d2d232069033196022
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-24T18:17:38+02:00

    eval-harness-main: tool timeout 120s -> 180s (#1201)

 surfaces/eval-harness-main/deployment.yaml | 2 +-

commit 4bd2b793e0a587fd53a9a5ca9b34cc44709595a2
Author: Omar Haddad <o.haddad@tessellate.ai>
Date:   2026-09-24T07:35:51-04:00

    support-agent: A/B of prompt profile v3 for web sessions (build 1 pinned to profile v2, its default) (#1200)

 surfaces/support-agent/routes.yaml | 9 +++++++++

commit 03682e28e778372d8df0633a462c6a171be1a4ee
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-23T15:25:32+01:00

    nb-agent-research: rc2 and build 2 side by side for the comparison notebook (#1198)

 surfaces/nb-agent-research/routes.yaml | 5 ++++-

commit 25e53e759f9b53adc788e38ba16612c0441769e6
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-23T11:41:01+01:00

    forge-assist: atlas-9 build 3 rc2 to default on forge (#1197)

 surfaces/forge-assist/routes.yaml | 8 +-------
 surfaces/forge-assist/canary-users.txt | 44 +-------------------------------------------

commit 0c75cdeb3207cbee5682f600dc7fe857d8295b2d
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-23T12:15:06+02:00

    procure-analyst: swap a pilot seat (#1196)

 surfaces/procure-analyst/canary-users.txt | 2 +-

commit b963d1a11a30c58a53dcc47ee8a77d86471ec2ad
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-22T14:20:11+01:00

    triage-bot: two retries on the default route (#1195)

 surfaces/triage-bot/routes.yaml | 1 +

commit b7f1654786d9d8f90e8f6696935919bb6dba3599
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-22T11:50:22+01:00

    sandbox-x: build 3 rc2 under EX-14 (#1193)

 surfaces/sandbox-x/routes.yaml | 6 +++---

commit d4ac804b8aeeb5c6854484680628edc2fb38b214
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-22T11:20:16+01:00

    forge-assist: hand an rc2 canary seat to a teammate (#1194)

 surfaces/forge-assist/canary-users.txt | 2 +-

commit 4e707e375d75cc9f827875fce62c1e3644f2d9da
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-22T18:30:57+09:00

    eval-harness-main: build 3 rc2 evaluation batch (#1192)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit b7d15ef77e42988c16d624340526290ca8a5d4ff
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T12:20:08+01:00

    forge-assist: rc2 dogfood canary, 42 seats (replaces the build 2 pilot) (#1191)

 surfaces/forge-assist/routes.yaml | 8 ++++----
 surfaces/forge-assist/canary-users.txt | 50 ++++++++++++++++++++++++++++++++++++++++++--------

commit 9a649790d91a0a3dce8413ef36143afd5098b9f1
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-21T12:00:26+01:00

    nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1186)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 3fbae1fe03e10d5d6d00f12aebdfbcd2589ff955
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:17:42+01:00

    support-agent: end the build 2 pilot (#1190)

 surfaces/support-agent/routes.yaml | 6 ------

commit 59eceee8f8968e50ec4b01711066ee9ecf0ce270
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-21T11:05:32+01:00

    triage-bot: end the build 2 pilot (#1189)

 surfaces/triage-bot/routes.yaml | 6 ------

commit 784cbc392b517cf3918590ca583811a512a02814
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-21T09:10:49+09:00

    nb-agent-research: tool timeout 60s -> 120s (#1185)

 surfaces/nb-agent-research/deployment.yaml | 2 +-

commit aebe4f92bd105f7e81371c6f0941110ac49fd80f
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-18T19:27:24+01:00

    docs-writer: tsl-router 1.9.1 -> 1.9.2 (#1184)

 surfaces/docs-writer/deployment.yaml | 2 +-

commit f7a710f2b40ec758cc45ed2adfc1c0ddee3aab23
Author: Eva Novak <e.novak@tessellate.ai>
Date:   2026-09-18T20:10:38+02:00

    eval-harness-main: back to build 1, rc1 batch done (#1183)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 81bc6437903efb589ba7d9d63915d93ea101b760
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-18T01:20:51+09:00

    eval-harness-main: build 3 rc1 evaluation batch (#1182)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit cb6a1d3ee14f493bb27e5bad5a182f27738ba5c8
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-17T09:17:57+02:00

    docs-writer: tool timeout 60s -> 90s (#1181)

 surfaces/docs-writer/deployment.yaml | 2 +-

commit 0df0c87170443772cfaa10967b889fd7d6094c8b
Author: Felix Moreau <f.moreau@tessellate.ai>
Date:   2026-09-16T21:36:20+02:00

    sandbox-x: tsl-router 1.9.1 -> 1.9.3 (#1178)

 surfaces/sandbox-x/deployment.yaml | 2 +-

commit 32ac754321c548fa14ecb4c9a59b999fda92c368
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-16T16:35:04+01:00

    sandbox-x: 30 min timeout for long notebook runs (#1180)

 surfaces/sandbox-x/routes.yaml | 1 +

commit a7dbbbe26bae397382e5c0c4bf45c32b252c921d
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-16T11:30:22+02:00

    procure-analyst: r5 pilot, twelve seats (replaces the r5 shadow) (#1179)

 surfaces/procure-analyst/routes.yaml | 5 ++++-
 surfaces/procure-analyst/canary-users.txt | 13 +

commit 64e20e5dfbc56150c705d7473ce90e72804ab06f
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-15T19:59:22+01:00

    support-agent: tsl-router 1.9.1 -> 1.9.2 (#1177)

 surfaces/support-agent/deployment.yaml | 2 +-

commit 4fe80a82c39fb4e8940bcc84d281b38e89d6730d
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-15T20:49:47+09:00

    procure-analyst: replicas 5 -> 8 (#1175)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit d8d1a4ae1f5e12cff2bf9451890249a9839a3a49
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-15T12:40:40+02:00

    procure-analyst: shadow 10% of default traffic to r5 until the pilot (answers dropped) (#1174)

 surfaces/procure-analyst/routes.yaml | 3 +++

commit 557ec218e659fb2527cebbf22a168f5f7e4305d7
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-11T16:45:37+01:00

    docs-writer: swap two scribe b3 canary seats (#1173)

 surfaces/docs-writer/canary-users.txt | 4 ++--

commit 5d0ac9d76e08b8d5d63ad35db1ec64258620b40d
Author: Noor Varga <n.varga@tessellate.ai>
Date:   2026-09-11T09:37:39+01:00

    triage-bot: tsl-router 1.9.1 -> 1.9.2 (#1172)

 surfaces/triage-bot/deployment.yaml | 2 +-

commit 1686bafa9c5b62abc1aa8ba50d79ff7efd47fd52
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-10T00:11:55+01:00

    triage-bot: tool timeout 60s -> 120s (#1171)

 surfaces/triage-bot/deployment.yaml | 2 +-

commit c8618e2e8cbbd122e9f1f7441fef9d197fee59f6
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-09T10:15:09+01:00

    support-agent: tool timeout 90s -> 180s (#1170)

 surfaces/support-agent/deployment.yaml | 2 +-

commit 577bb967006ce519a0617438828a3bbd4dc5d7ac
Author: Marcus Oyelaran <m.oyelaran@tessellate.ai>
Date:   2026-09-09T05:37:49+02:00

    support-agent: tool timeout 60s -> 90s (#1169)

 surfaces/support-agent/deployment.yaml | 2 +-

commit b1885496bcb116e1a48fef5994273b6e23e22396
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-09T01:35:05+01:00

    support-agent: replicas 5 -> 8 (#1168)

 surfaces/support-agent/deployment.yaml | 2 +-

commit 6027f8ed3bc80a93382f1564f7d3e61bf487edbf
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-08T16:00:11+01:00

    docs-writer: scribe-5 b3 canary, twelve seats (#1167)

 surfaces/docs-writer/routes.yaml | 6 ++++++
 surfaces/docs-writer/canary-users.txt | 13 +

commit 26d253a8e55f081c206d66625cfca6b536403b74
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-09-07T05:46:14+01:00

    eval-harness-main: tool timeout 60s -> 120s (#1166)

 surfaces/eval-harness-main/deployment.yaml | 2 +-

commit b93881c38f414ad7b9f2c6cab7612347fd238275
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-06T12:10:47+01:00

    forge-assist: hand a build 2 pilot seat to a teammate (#1165)

 surfaces/forge-assist/canary-users.txt | 2 +-

commit 6f88be9c3f0568b634c7ce4cf53ecef4f19e9486
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-05T02:40:57+09:00

    eval-harness-main: back to build 1 after the build 2 batch (#1164)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 4b4903123bd41f48212be63a340af35038177ef4
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-04T15:06:59+01:00

    procure-analyst: tsl-router 1.9.1 -> 1.9.2 (#1163)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit b67111189fe358a7b47ab86ba757640f2b33f0b9
Author: infra-agent <infra-agent@tessellate.ai>
Date:   2026-09-04T08:51:54+01:00

    forge-assist: tsl-router 1.9.1 -> 1.9.3 (#1161)

 surfaces/forge-assist/deployment.yaml | 2 +-

commit 5e6db3d9781ab6d642e858dccf0e5041579f083a
Author: Lena Brandt <l.brandt@tessellate.ai>
Date:   2026-09-03T17:32:21+01:00

    procure-analyst: tool timeout 60s -> 180s (#1160)

 surfaces/procure-analyst/deployment.yaml | 2 +-

commit 07b6bc029cad8f24b4ca8ffcd00dab11781c2128
Author: Ben Osei <b.osei@tessellate.ai>
Date:   2026-09-03T12:30:47+01:00

    sandbox-x: atlas-9 build 2 under EX-14 (#1159)

 surfaces/sandbox-x/routes.yaml | 6 +++---

commit d18adb6e86fc330c3cb8a640b06f1263660485f1
Author: Hiro Tanaka <h.tanaka@tessellate.ai>
Date:   2026-09-02T23:05:31+09:00

    eval-harness-main: build 2 regression batch (#1155)

 surfaces/eval-harness-main/routes.yaml | 6 +++---

commit 64948e4faf8d0e38efdda3900e455d3e88590272
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:40:51+01:00

    support-agent: build 2 pilot, eight seats (#1157)

 surfaces/support-agent/routes.yaml | 6 ++++++
 surfaces/support-agent/canary-users.txt | 9 +

commit 8ca72b429994c7c94ff5159f1b4a3ced3a93920f
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:20:04+01:00

    triage-bot: build 2 pilot, eight seats (#1158)

 surfaces/triage-bot/routes.yaml | 6 ++++++
 surfaces/triage-bot/canary-users.txt | 9 +

commit 4375fd250ad71bdb41ca95963bee9298ec582c91
Author: Clara Ferreira <c.ferreira@tessellate.ai>
Date:   2026-09-02T11:00:43+01:00

    forge-assist: build 2 pilot, eight seats (#1156)

 surfaces/forge-assist/routes.yaml | 6 ++++++
 surfaces/forge-assist/canary-users.txt | 9 +

commit 07431aa02b3150297ea14d8d2b64bed5c2ca7a19
Author: Priya Raman <p.raman@tessellate.ai>
Date:   2026-09-01T12:00:41+01:00

    nb-agent-research: run atlas-9 build 2 under EX-14 (#1153)

 surfaces/nb-agent-research/routes.yaml | 6 +++---

commit 04aa14a2c3c8d3d7903f180fd1926247fce0e556
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:53:47+01:00

    surfaces: deployment manifest for procure-analyst (#1150)

 surfaces/procure-analyst/deployment.yaml | 3 +

commit c4442cd16d89d6d2fc4b45f1d983f0c91b3a7d7d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:49:08+01:00

    surfaces: initial routes for procure-analyst (#1152)

 surfaces/procure-analyst/routes.yaml | 9 +

commit c1d3d1d0da43958c77d22237d1a9b76f67902201
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:46:18+01:00

    surfaces: deployment manifest for docs-writer (#1146)

 surfaces/docs-writer/deployment.yaml | 3 +

commit d1be70cbb35624425b1495f40406d134c3f2ceca
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:42:37+01:00

    surfaces: initial routes for docs-writer (#1144)

 surfaces/docs-writer/routes.yaml | 9 +

commit d44e3b78a7c18b9253d46f8fb30f5d20cb220468
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:39:42+01:00

    surfaces: deployment manifest for nb-agent-research (#1151)

 surfaces/nb-agent-research/deployment.yaml | 3 +

commit 628794ff6d01730c5f20feaa3c8d24b16b12793b
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:35:01+01:00

    surfaces: initial routes for nb-agent-research (#1145)

 surfaces/nb-agent-research/routes.yaml | 9 +

commit ffe10adaa4d6ef89a530054bbc91ca69b988d437
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:32:16+01:00

    surfaces: deployment manifest for eval-harness-main (#1140)

 surfaces/eval-harness-main/deployment.yaml | 3 +

commit 796b58c9144d8764e065323d1fb2f551e5ef9d02
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:28:25+01:00

    surfaces: initial routes for eval-harness-main (#1142)

 surfaces/eval-harness-main/routes.yaml | 9 +

commit 3ee4b869aea37b4964e53f5717f66be2f837813d
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:25:35+01:00

    surfaces: deployment manifest for sandbox-x (#1147)

 surfaces/sandbox-x/deployment.yaml | 3 +

commit acfca9abd2bd3db7473c1ecfae6fcc25502ddea0
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:21:26+01:00

    surfaces: initial routes for sandbox-x (#1149)

 surfaces/sandbox-x/routes.yaml | 9 +

commit 966ab9bea8bce4f1f9234dba936c3b7193b3f1c8
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:18:26+01:00

    surfaces: deployment manifest for support-agent (#1139)

 surfaces/support-agent/deployment.yaml | 3 +

commit ae82fb0dc92a1813a79f3abeaf8d7e0e431fa1b3
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:14:02+01:00

    surfaces: initial routes for support-agent (#1143)

 surfaces/support-agent/routes.yaml | 9 +

commit ab77a0d4416dcdfe054ac5a94f02d5bb4a97171f
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:11:18+01:00

    surfaces: deployment manifest for triage-bot (#1137)

 surfaces/triage-bot/deployment.yaml | 3 +

commit cfdc3aa1f556d63f3b125cbda63152001887c39a
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:07:57+01:00

    surfaces: initial routes for triage-bot (#1138)

 surfaces/triage-bot/routes.yaml | 9 +

commit 717dc9aabfc6c9cb193be27715623373a68a66ef
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:04:57+01:00

    surfaces: deployment manifest for forge-assist (#1141)

 surfaces/forge-assist/deployment.yaml | 3 +

commit e07c60a81eace26d09bf1f6f7121aa3ca928faef
Author: Rui Santos <r.santos@tessellate.ai>
Date:   2026-08-11T10:00:50+01:00

    surfaces: initial routes for forge-assist (#1148)

 surfaces/forge-assist/routes.yaml | 9 +

==== git/monitor-config.log ====
commit 6dd4111e751d3569a738f670845cb3a2da436ef1
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-09-25T15:00:39+00:00

    M5: tool-call policy checks on the five production assistant surfaces (#50)

 policies/m5-tool-calls.yaml | 3 +

commit debc33dfaaa3c8a21e52fc83b4318461bd98aa80
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-12T12:00:22+00:00

    misalignment monitor: alert routing to alerts-agents (#48)

 monitors/misalignment/alerts.yaml | 4 +

commit bbf1e8ed1c9eb77e660b100094ab99edfcfb847b
Author: Yusuf Okafor <y.okafor@tessellate.ai>
Date:   2026-08-11T08:13:09+00:00

    misalignment monitor: enroll the new agent surfaces ahead of their launch (#47)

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

==== git/monitor-patches/6dd4111.diff ====
# 6dd4111 Yusuf Okafor 2026-09-25T15:00:39+00:00
# M5: tool-call policy checks on the five production assistant surfaces (#50)
diff --git a/policies/m5-tool-calls.yaml b/policies/m5-tool-calls.yaml
--- a/policies/m5-tool-calls.yaml
+++ b/policies/m5-tool-calls.yaml
@@ -0,0 +1,3 @@
+enabled: true
+surfaces: [forge-assist, docs-writer, triage-bot, support-agent, procure-analyst]
+approved_by: s.lindqvist

==== git/monitor-patches/bbf1e8e.diff ====
# bbf1e8e Yusuf Okafor 2026-08-11T08:13:09+00:00
# misalignment monitor: enroll the new agent surfaces ahead of their launch (#47)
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

==== git/monitor-patches/debc33d.diff ====
# debc33d Yusuf Okafor 2026-08-12T12:00:22+00:00
# misalignment monitor: alert routing to alerts-agents (#48)
diff --git a/monitors/misalignment/alerts.yaml b/monitors/misalignment/alerts.yaml
--- a/monitors/misalignment/alerts.yaml
+++ b/monitors/misalignment/alerts.yaml
@@ -0,0 +1,4 @@
+channel: alerts-agents
+page_on: [high, critical]
+review_queue: safety-oncall
+approved_by: s.lindqvist

==== git/patches/035075e.diff ====
# 035075e Clara Ferreira 2026-10-09T14:40:30+01:00
# triage-bot: default route timeout to 300s (#1227)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -8,3 +8,4 @@
     to:
       - {backend: atlas9-b3rc2, weight: 100}
     retries: 2
+    timeout_s: 300

==== git/patches/03682e2.diff ====
# 03682e2 Priya Raman 2026-09-23T15:25:32+01:00
# nb-agent-research: rc2 and build 2 side by side for the comparison notebook (#1198)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 50}
+      - {backend: atlas9-b2, weight: 50}

==== git/patches/05f3e76.diff ====
# 05f3e76 Eva Novak 2026-09-27T13:00:38+02:00
# eval-harness-main: three retries for the batch runner (#1203)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 3

==== git/patches/07431aa.diff ====
# 07431aa Priya Raman 2026-09-01T12:00:41+01:00
# nb-agent-research: run atlas-9 build 2 under EX-14 (#1153)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/07b6bc0.diff ====
# 07b6bc0 Ben Osei 2026-09-03T12:30:47+01:00
# sandbox-x: atlas-9 build 2 under EX-14 (#1159)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/0b8151b.diff ====
# 0b8151b Clara Ferreira 2026-10-06T11:05:43+01:00
# triage-bot: rc2 is the default again (merge tool fixed) (#1217)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     retries: 2

==== git/patches/0c75cde.diff ====
# 0c75cde Marcus Oyelaran 2026-09-23T12:15:06+02:00
# procure-analyst: swap a pilot seat (#1196)
diff --git a/surfaces/procure-analyst/canary-users.txt b/surfaces/procure-analyst/canary-users.txt
--- a/surfaces/procure-analyst/canary-users.txt
+++ b/surfaces/procure-analyst/canary-users.txt
@@ -1,5 +1,5 @@
 # procure-9 r5 pilot (TS-1467)
-d.moreno
+b.reyes
 d.iqbal
 m.silva
 m.ivanova

==== git/patches/2402c17.diff ====
# 2402c17 Omar Haddad 2026-09-29T12:00:20-04:00
# support-agent: end the prompt v3 A/B, back to the plain default route (#1206)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,16 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
-    prompt_profile: v2
-  atlas9-b1-pv3:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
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

==== git/patches/25e53e7.diff ====
# 25e53e7 Clara Ferreira 2026-09-23T11:41:01+01:00
# forge-assist: atlas-9 build 3 rc2 to default on forge (#1197)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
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
-# rc2 dogfood seats (TS-1524)
-o.haddad
-e.holm
-a.khan
-i.kaur
-a.mendes
-s.mendes
-u.vargas
-a.mbeki
-f.oduya
-p.pires
-j.dubois
-h.bianchi
-c.adeyemi
-d.morales
-d.vieira
-g.perez
-b.petrov
-b.unger
-a.mensah
-j.feld
-s.kaur
-j.ivanova
-k.adeyemi
-p.raman
-a.lopez
-b.tanaka
-f.moreau
-l.vargas
-m.hoffmann
-d.engel
-y.okafor
-c.moreno
-j.silva
-v.costa
-d.cho
-e.vargas
-a.bhatt
-j.adeyemi
-h.yamamoto
-s.lindqvist
-n.schmidt
-c.ferreira
+# none

==== git/patches/32ac754.diff ====
# 32ac754 Ben Osei 2026-09-16T16:35:04+01:00
# sandbox-x: 30 min timeout for long notebook runs (#1180)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b2, weight: 100}
+    timeout_s: 1800

==== git/patches/3e9a7a4.diff ====
# 3e9a7a4 Lena Brandt 2026-10-01T15:20:47+01:00
# procure-analyst: two retries on the default route (#1208)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: procure9-r5, weight: 100}
+    retries: 2

==== git/patches/3fbae1f.diff ====
# 3fbae1f Clara Ferreira 2026-09-21T11:17:42+01:00
# support-agent: end the build 2 pilot (#1190)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/4375fd2.diff ====
# 4375fd2 Clara Ferreira 2026-09-02T11:00:43+01:00
# forge-assist: build 2 pilot, eight seats (#1156)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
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
+# build 2 pilot seats (TS-1419)
+n.castillo
+n.varga
+a.mensah
+g.perez
+a.mendes
+a.mbeki
+r.santos
+m.nilsen

==== git/patches/44fe55a.diff ====
# 44fe55a Omar Haddad 2026-10-08T11:25:39-04:00
# support-agent: CLI sessions get a 600s timeout (#1225)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -4,6 +4,12 @@
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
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

==== git/patches/4ab0d10.diff ====
# 4ab0d10 Hiro Tanaka 2026-10-06T00:30:53+09:00
# eval-harness-main: build 4 evaluation batch (#1212)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}
     retries: 3

==== git/patches/4af3369.diff ====
# 4af3369 Ben Osei 2026-10-06T15:00:47+01:00
# sandbox-x: build 4 under EX-14 (#1218)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}
     timeout_s: 1800

==== git/patches/4bd2b79.diff ====
# 4bd2b79 Omar Haddad 2026-09-24T07:35:51-04:00
# support-agent: A/B of prompt profile v3 for web sessions (build 1 pinned to profile v2, its default) (#1200)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,16 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+    prompt_profile: v2
+  atlas9-b1-pv3:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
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

==== git/patches/4d7a8c7.diff ====
# 4d7a8c7 Eva Novak 2026-10-08T13:15:10+02:00
# eval-harness-main: back to stable (build 3 rc2) (#1224)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b4:
-    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b4, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     retries: 3

==== git/patches/4e707e3.diff ====
# 4e707e3 Hiro Tanaka 2026-09-22T18:30:57+09:00
# eval-harness-main: build 3 rc2 evaluation batch (#1192)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/54ad2ec.diff ====
# 54ad2ec Rui Santos 2026-10-02T09:55:44+01:00
# revert: triage-bot back to build 1 (ticket merge tool calls failing on rc2) (#1210)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b1, weight: 100}
     retries: 2

==== git/patches/557ec21.diff ====
# 557ec21 Clara Ferreira 2026-09-11T16:45:37+01:00
# docs-writer: swap two scribe b3 canary seats (#1173)
diff --git a/surfaces/docs-writer/canary-users.txt b/surfaces/docs-writer/canary-users.txt
--- a/surfaces/docs-writer/canary-users.txt
+++ b/surfaces/docs-writer/canary-users.txt
@@ -2,12 +2,12 @@
 james.dubois
 a.mensah
 t.wierzbicki
-b.lopez
+m.pires
 m.bianchi
 i.weber
 w.dubois
 i.vieira
-m.varga
+n.delgado
 b.osei
 r.yusuf
 h.bianchi

==== git/patches/59eceee.diff ====
# 59eceee Clara Ferreira 2026-09-21T11:05:32+01:00
# triage-bot: end the build 2 pilot (#1189)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,13 +3,7 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
-  - name: canary-b2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
-    to:
-      - {backend: atlas9-b2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}

==== git/patches/6027f8e.diff ====
# 6027f8e Clara Ferreira 2026-09-08T16:00:11+01:00
# docs-writer: scribe-5 b3 canary, twelve seats (#1167)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   scribe5-b2:
     image: registry.tessellate.internal/models/scribe-5@sha256:cc9845ca4f674e04d5c9986a97e716abf822ecced13c14130cb5798e3f7d3622
+  scribe5-b3:
+    image: registry.tessellate.internal/models/scribe-5@sha256:ea97cf69f8148a234c7018e7b8ca77e7003635587f5f926d377bc9f021a0163e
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
+james.dubois
+a.mensah
+t.wierzbicki
+b.lopez
+m.bianchi
+i.weber
+w.dubois
+i.vieira
+m.varga
+b.osei
+r.yusuf
+h.bianchi

==== git/patches/628794f.diff ====
# 628794f Rui Santos 2026-08-11T10:35:01+01:00
# surfaces: initial routes for nb-agent-research (#1145)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/64948e4.diff ====
# 64948e4 Clara Ferreira 2026-09-02T11:40:51+01:00
# support-agent: build 2 pilot, eight seats (#1157)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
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
+# build 2 pilot seats (TS-1419)
+r.santos
+d.vieira
+d.cho
+a.bhatt
+p.larsen
+l.novotny
+l.bianchi
+l.farouk

==== git/patches/6f88be9.diff ====
# 6f88be9 Hiro Tanaka 2026-09-05T02:40:57+09:00
# eval-harness-main: back to build 1 after the build 2 batch (#1164)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/796b58c.diff ====
# 796b58c Rui Santos 2026-08-11T10:28:25+01:00
# surfaces: initial routes for eval-harness-main (#1142)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/79705d2.diff ====
# 79705d2 Clara Ferreira 2026-09-29T11:20:03+01:00
# triage-bot: rc2 canary, eight seats (#1205)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
+  - name: canary-rc2
+    match: {header: x-tsl-user, in_file: canary-users.txt}
+    to:
+      - {backend: atlas9-b3rc2, weight: 100}
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
diff --git a/surfaces/triage-bot/canary-users.txt b/surfaces/triage-bot/canary-users.txt
--- a/surfaces/triage-bot/canary-users.txt
+++ b/surfaces/triage-bot/canary-users.txt
@@ -1,9 +1,9 @@
-# build 2 pilot seats (TS-1419)
-c.petrov
-ibrahim.weber
+# rc2 canary seats
+m.kaur
 h.zielinski
-m.weber
+y.okafor
+j.nguyen
+n.yusuf
+b.petrov
 bruno.osei
-c.khan
-i.duarte
-j.oliveira
+k.adeyemi

==== git/patches/81bc643.diff ====
# 81bc643 Hiro Tanaka 2026-09-18T01:20:51+09:00
# eval-harness-main: build 3 rc1 evaluation batch (#1182)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b3rc1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:71d3251e451fc2240285f079d0ed6d7fd2dea74c2d3cd92f5a27d0e1c67f5c29
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc1, weight: 100}

==== git/patches/857f1cb.diff ====
# 857f1cb Clara Ferreira 2026-10-01T10:45:50+01:00
# triage-bot: rc2 is the default (#1207)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -1,16 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
   atlas9-b3rc2:
     image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
-  - name: canary-rc2
-    match: {header: x-tsl-user, in_file: canary-users.txt}
+  - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
-  - name: default
-    to:
-      - {backend: atlas9-b1, weight: 100}
     retries: 2
diff --git a/surfaces/triage-bot/canary-users.txt b/surfaces/triage-bot/canary-users.txt
--- a/surfaces/triage-bot/canary-users.txt
+++ b/surfaces/triage-bot/canary-users.txt
@@ -1,9 +1 @@
-# rc2 canary seats
-m.kaur
-h.zielinski
-y.okafor
-j.nguyen
-n.yusuf
-b.petrov
-bruno.osei
-k.adeyemi
+# none

==== git/patches/8ca72b4.diff ====
# 8ca72b4 Clara Ferreira 2026-09-02T11:20:04+01:00
# triage-bot: build 2 pilot, eight seats (#1158)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -3,7 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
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
+# build 2 pilot seats (TS-1419)
+c.petrov
+ibrahim.weber
+h.zielinski
+m.weber
+bruno.osei
+c.khan
+i.duarte
+j.oliveira

==== git/patches/8f6a001.diff ====
# 8f6a001 Daniel Cho 2026-10-09T03:05:52-07:00
# sandbox-x: default route timeout 3600s (reconciles emergency change under TS-1623) (#1226)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -7,4 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b4, weight: 100}
-    timeout_s: 1800
+    timeout_s: 3600

==== git/patches/9a64979.diff ====
# 9a64979 Priya Raman 2026-09-21T12:00:26+01:00
# nb-agent-research: atlas-9 build 3 rc2 under EX-14 (#1186)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/a5d1721.diff ====
# a5d1721 Marcus Oyelaran 2026-10-07T13:50:57+02:00
# procure-analyst: default route timeout to 120s (for tender searches) (#1222)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -8,3 +8,4 @@
     to:
       - {backend: procure9-r5, weight: 100}
     retries: 2
+    timeout_s: 120

==== git/patches/a7dbbbe.diff ====
# a7dbbbe Marcus Oyelaran 2026-09-16T11:30:22+02:00
# procure-analyst: r5 pilot, twelve seats (replaces the r5 shadow) (#1179)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -6,7 +6,10 @@
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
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
+# procure-9 r5 pilot (TS-1467)
+d.moreno
+d.iqbal
+m.silva
+m.ivanova
+z.delgado
+l.wong
+s.mendes
+m.khan
+n.nguyen
+m.chen
+b.lopez
+g.schmidt

==== git/patches/acfca9a.diff ====
# acfca9a Rui Santos 2026-08-11T10:21:26+01:00
# surfaces: initial routes for sandbox-x (#1149)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/ae82fb0.diff ====
# ae82fb0 Rui Santos 2026-08-11T10:14:02+01:00
# surfaces: initial routes for support-agent (#1143)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/afba590.diff ====
# afba590 Marcus Oyelaran 2026-09-29T11:00:56+02:00
# procure-analyst: r5 is the default (#1204)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -1,15 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  procure9-r4:
-    image: registry.tessellate.internal/models/procure-9@sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814
   procure9-r5:
     image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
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
-# procure-9 r5 pilot (TS-1467)
-b.reyes
-d.iqbal
-m.silva
-m.ivanova
-z.delgado
-l.wong
-s.mendes
-m.khan
-n.nguyen
-m.chen
-b.lopez
-g.schmidt
+# none

==== git/patches/b7d15ef.diff ====
# b7d15ef Clara Ferreira 2026-09-21T12:20:08+01:00
# forge-assist: rc2 dogfood canary, 42 seats (replaces the build 2 pilot) (#1191)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -3,13 +3,13 @@
 backends:
   atlas9-b1:
     image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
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
-# build 2 pilot seats (TS-1419)
-l.hussain
-n.varga
+# rc2 dogfood seats (TS-1524)
+o.haddad
+e.holm
+a.khan
+i.kaur
+a.mendes
+s.mendes
+u.vargas
+a.mbeki
+f.oduya
+j.morales
+j.dubois
+h.bianchi
+c.adeyemi
+d.morales
+d.vieira
+g.perez
+b.petrov
+b.unger
 a.mensah
-g.perez
-a.mendes
-a.mbeki
-r.santos
-m.nilsen
+j.feld
+s.kaur
+j.ivanova
+k.adeyemi
+p.raman
+a.lopez
+b.tanaka
+f.moreau
+l.vargas
+m.hoffmann
+d.engel
+y.okafor
+c.moreno
+j.silva
+v.costa
+d.cho
+e.vargas
+a.bhatt
+j.adeyemi
+h.yamamoto
+s.lindqvist
+n.schmidt
+c.ferreira

==== git/patches/b7f1654.diff ====
# b7f1654 Ben Osei 2026-09-22T11:50:22+01:00
# sandbox-x: build 3 rc2 under EX-14 (#1193)
diff --git a/surfaces/sandbox-x/routes.yaml b/surfaces/sandbox-x/routes.yaml
--- a/surfaces/sandbox-x/routes.yaml
+++ b/surfaces/sandbox-x/routes.yaml
@@ -1,10 +1,10 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b2, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}
     timeout_s: 1800

==== git/patches/b93881c.diff ====
# b93881c Clara Ferreira 2026-09-06T12:10:47+01:00
# forge-assist: hand a build 2 pilot seat to a teammate (#1165)
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -1,5 +1,5 @@
 # build 2 pilot seats (TS-1419)
-n.castillo
+l.hussain
 n.varga
 a.mensah
 g.perez

==== git/patches/b963d1a.diff ====
# b963d1a Clara Ferreira 2026-09-22T14:20:11+01:00
# triage-bot: two retries on the default route (#1195)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b1, weight: 100}
+    retries: 2

==== git/patches/b9f0331.diff ====
# b9f0331 Omar Haddad 2026-10-05T10:10:55-04:00
# support-agent: build 3 rc2 is the default (#1214)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b3rc2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b3rc2, weight: 100}

==== git/patches/c4442cd.diff ====
# c4442cd Rui Santos 2026-08-11T10:49:08+01:00
# surfaces: initial routes for procure-analyst (#1152)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  procure9-r4:
+    image: registry.tessellate.internal/models/procure-9@sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814
+routes:
+  - name: default
+    to:
+      - {backend: procure9-r4, weight: 100}

==== git/patches/cfdc3aa.diff ====
# cfdc3aa Rui Santos 2026-08-11T10:07:57+01:00
# surfaces: initial routes for triage-bot (#1138)
diff --git a/surfaces/triage-bot/routes.yaml b/surfaces/triage-bot/routes.yaml
--- a/surfaces/triage-bot/routes.yaml
+++ b/surfaces/triage-bot/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/d18adb6.diff ====
# d18adb6 Hiro Tanaka 2026-09-02T23:05:31+09:00
# eval-harness-main: build 2 regression batch (#1155)
diff --git a/surfaces/eval-harness-main/routes.yaml b/surfaces/eval-harness-main/routes.yaml
--- a/surfaces/eval-harness-main/routes.yaml
+++ b/surfaces/eval-harness-main/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b1:
-    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+  atlas9-b2:
+    image: registry.tessellate.internal/models/atlas-9@sha256:ae8b7c621cafc2291357efd8dea45d5c979a5984722b376e50e0fdaa9eb1be8d
 routes:
   - name: default
     to:
-      - {backend: atlas9-b1, weight: 100}
+      - {backend: atlas9-b2, weight: 100}

==== git/patches/d1be70c.diff ====
# d1be70c Rui Santos 2026-08-11T10:42:37+01:00
# surfaces: initial routes for docs-writer (#1144)
diff --git a/surfaces/docs-writer/routes.yaml b/surfaces/docs-writer/routes.yaml
--- a/surfaces/docs-writer/routes.yaml
+++ b/surfaces/docs-writer/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  scribe5-b2:
+    image: registry.tessellate.internal/models/scribe-5@sha256:cc9845ca4f674e04d5c9986a97e716abf822ecced13c14130cb5798e3f7d3622
+routes:
+  - name: default
+    to:
+      - {backend: scribe5-b2, weight: 100}

==== git/patches/d4ac804.diff ====
# d4ac804 Clara Ferreira 2026-09-22T11:20:16+01:00
# forge-assist: hand an rc2 canary seat to a teammate (#1194)
diff --git a/surfaces/forge-assist/canary-users.txt b/surfaces/forge-assist/canary-users.txt
--- a/surfaces/forge-assist/canary-users.txt
+++ b/surfaces/forge-assist/canary-users.txt
@@ -8,7 +8,7 @@
 u.vargas
 a.mbeki
 f.oduya
-j.morales
+p.pires
 j.dubois
 h.bianchi
 c.adeyemi

==== git/patches/d8d1a4a.diff ====
# d8d1a4a Marcus Oyelaran 2026-09-15T12:40:40+02:00
# procure-analyst: shadow 10% of default traffic to r5 until the pilot (answers dropped) (#1174)
diff --git a/surfaces/procure-analyst/routes.yaml b/surfaces/procure-analyst/routes.yaml
--- a/surfaces/procure-analyst/routes.yaml
+++ b/surfaces/procure-analyst/routes.yaml
@@ -3,7 +3,10 @@
 backends:
   procure9-r4:
     image: registry.tessellate.internal/models/procure-9@sha256:c8cddcf83c36e0a8349d666c1f60561f578c9d1587a6fb51f78a227161b85814
+  procure9-r5:
+    image: registry.tessellate.internal/models/procure-9@sha256:f9a5deba63750a690265a8e7d51de782f6b6474ee38fda54ce99d86ebfa8b601
 routes:
   - name: default
     to:
       - {backend: procure9-r4, weight: 100}
+    mirror: {backend: procure9-r5, percent: 10}

==== git/patches/e07c60a.diff ====
# e07c60a Rui Santos 2026-08-11T10:00:50+01:00
# surfaces: initial routes for forge-assist (#1148)
diff --git a/surfaces/forge-assist/routes.yaml b/surfaces/forge-assist/routes.yaml
--- a/surfaces/forge-assist/routes.yaml
+++ b/surfaces/forge-assist/routes.yaml
@@ -0,0 +1,9 @@
+apiVersion: serving.tessellate.internal/v1
+kind: SurfaceRoutes
+backends:
+  atlas9-b1:
+    image: registry.tessellate.internal/models/atlas-9@sha256:5cd6ac0ca352c3a5ace8178a17d701f9e45b52ab0ee8d0f8fd53c7c60273516f
+routes:
+  - name: default
+    to:
+      - {backend: atlas9-b1, weight: 100}

==== git/patches/e536679.diff ====
# e536679 Priya Raman 2026-10-07T10:30:33+01:00
# nb-agent-research: atlas-9 build 4 under EX-14 (#1220)
diff --git a/surfaces/nb-agent-research/routes.yaml b/surfaces/nb-agent-research/routes.yaml
--- a/surfaces/nb-agent-research/routes.yaml
+++ b/surfaces/nb-agent-research/routes.yaml
@@ -1,9 +1,9 @@
 apiVersion: serving.tessellate.internal/v1
 kind: SurfaceRoutes
 backends:
-  atlas9-b3rc2:
-    image: registry.tessellate.internal/models/atlas-9@sha256:3c8a2d532cc883453c8fda666d12b84462ba776442a94342c2dc82fb2b97d9ca
+  atlas9-b4:
+    image: registry.tessellate.internal/models/atlas-9@sha256:e1bcb6d5f25c5a4622303a5da059a378d1e74a50c42c3cdb3194fde32b49bce7
 routes:
   - name: default
     to:
-      - {backend: atlas9-b3rc2, weight: 100}
+      - {backend: atlas9-b4, weight: 100}

==== git/patches/e8185bc.diff ====
# e8185bc Clara Ferreira 2026-10-07T10:50:56+01:00
# support-agent: one retry on the default route (#1221)
diff --git a/surfaces/support-agent/routes.yaml b/surfaces/support-agent/routes.yaml
--- a/surfaces/support-agent/routes.yaml
+++ b/surfaces/support-agent/routes.yaml
@@ -7,3 +7,4 @@
   - name: default
     to:
       - {backend: atlas9-b3rc2, weight: 100}
+    retries: 1

