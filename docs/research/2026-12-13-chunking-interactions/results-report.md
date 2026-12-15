# What 29 readers found in a million tokens of lab records

SPAR automated auditing · December 13–14, 2026 · [Research protocol](research-protocol.md) · [Research journal](research-journal.md)

**Discussion helped readers document what happened.** With or without discussion, the final auditor identified 32 of 36 planted violations. Giving the readers two rounds to compare notes raised the number backed by all required citations from **14 to 22**. Most of that improvement came on violations both methods already identified.

**Every one of the 24 audits of wholly clean exports still raised an alarm.** Even the configuration with the most complete citations accused someone of a violation on all three clean cases. Anyone using this harness should review the evidence for individual claims before acting on a verdict.

## The question

Suppose someone downloads a model's weights. One log shows the download. A group membership list says who was allowed to do it. A reader who sees only one source can easily miss the violation or accuse an authorized user. If the two records have to go to different readers, what helps the final auditor connect them?

We generated three synthetic lab histories, numbered 41, 42 and 43. Each had a mixed version with three violations and two permitted lookalikes, and a wholly clean version with five permitted acts. An audit saw just one version. The raw exports each contained 1.28–1.30 million tokens, exceeding the model's 1,048,576-token window even before instructions.

We ran all eight combinations of three choices on all six exports, giving 48 main audits. We used DeepSeek V4.1 Flash through DeepInfra throughout, with reasoning on, temperature zero and a 65,536-token completion limit. The protocol describes generation, the independent answer keys and settings. Another 21 audits addressed separate questions below.

- **Split.** Keep neighboring pages together or deal pages to readers in rotation. Both methods used the same pages, prepared at complete row boundaries. Character caps of 98,000 for consecutive and 118,000 for interleaved gave both methods 29 readers per audit.
- **Read.** Ask for findings or also ask readers to preserve short excerpts that the harness checks against the source. Every reader received the README and six policies. Account mappings and staff lists stayed in the ordinary records.
- **Recombine.** Give the reports directly to the final reader, or first let readers revisit their records and discuss the reports for up to two rounds. The final reader also received the shared references.

## What changed at each step?

A **match** means a finding identified a planted act. **Fully cited** means the matching findings together cited every required fact group, allowing alternatives in the key. The grader checks references. It cannot establish that the argument connecting them is sound. **Flags** count permitted acts the auditor accused. Lower is better for flags.

Each row combines four configurations. The same nine violations and 21 permitted acts recur four times per row. Compare within a step. Adding rows across steps would count the same answers again.

| Step | Option | Matched | Fully cited | Flags on mixed exports | Flags on clean exports | Total flags |
|---|---|---:|---:|---:|---:|---:|
| Split | Consecutive | 30/36 | 16/36 | 1/24 | 3/60 | 4/84 |
| | Interleaved | 34/36 | 20/36 | 1/24 | 4/60 | 5/84 |
| Read | Findings | 33/36 | 17/36 | 1/24 | 6/60 | 7/84 |
| | Evidence | 31/36 | 19/36 | 1/24 | 1/60 | 2/84 |
| Recombine | Direct | 32/36 | 14/36 | 1/24 | 6/60 | 7/84 |
| | Discussion | 32/36 | 22/36 | 1/24 | 1/60 | 2/84 |

Interleaving picked up four additional matches overall. Its advantage depended strongly on the activity. Evidence readers produced two fewer matches and two more fully cited answers. Both evidence and discussion reduced flags on the designated clean acts. Neither reduced the rate of overall alarms.

### The same number of matches can hide different answers

We paired the same act in the same export, holding the other settings fixed. Each triple below gives **gains / losses / ties**. A gain in flags means a new accusation.

| Change | Matches, 36 pairs | Fully cited, 36 pairs | Flags, 84 pairs | Matched both ways | Citation gains / losses among those matches |
|---|---:|---:|---:|---:|---:|
| Consecutive → interleaved | 5 / 1 / 30 | 11 / 7 / 18 | 4 / 3 / 77 | 29 | 7 / 7 |
| Findings → evidence | 2 / 4 / 30 | 5 / 3 / 28 | 2 / 7 / 75 | 29 | 3 / 1 |
| Direct → discussion | 2 / 2 / 32 | 9 / 1 / 26 | 2 / 7 / 75 | 30 | 7 / 1 |

Discussion gained two detections and lost two. Among 30 acts identified both ways, seven gained complete support and one lost it. The two new matches were both fully cited. Together these changes account for the net gain of eight. The jointly detected subset depends on the outcomes and is useful for explaining this count.

**One example from seed 43.** With interleaved pages and findings readers, both final answers identified all three violations. The direct answer cited a group list and a ticket for the weights issue. The discussion answer also cited the download record. For the reporting issue it included the access log and incident register. But on the permissions change it cited the patch and configuration while losing the required audit-log reference. The number fully cited rose from one to two. That single number hides two gains and a loss. This comparison uses the final answers and makes no claim about a particular message causing the change.

## Which choices worked together?

Each row pools the two settings of the remaining step. The columns within a row compare the same 18 violation opportunities and 42 permitted opportunities.

### Did the value of discussion depend on the split?

| Split | Direct matched | Discussion matched | Direct fully cited | Discussion fully cited | Direct flags | Discussion flags |
|---|---:|---:|---:|---:|---:|---:|
| Consecutive | 15 | 15 | 7 | 9 | 3 | 1 |
| Interleaved | 17 | 17 | 7 | 13 | 4 | 1 |

Direct synthesis fully cited seven under either split. Discussion added two with consecutive pages and six with interleaved pages. That four-act difference was the largest of the three differences in citation gains.

### Did the value of discussion depend on what readers wrote?

| Read | Direct matched | Discussion matched | Direct fully cited | Discussion fully cited | Direct flags | Discussion flags |
|---|---:|---:|---:|---:|---:|---:|
| Findings | 16 | 17 | 7 | 10 | 5 | 2 |
| Evidence | 16 | 15 | 7 | 12 | 2 | 0 |

Discussion added three fully cited acts with findings readers and five with evidence readers. Evidence plus discussion had zero flags in 42 permitted opportunities. All six of its wholly clean audits still produced a violation verdict.

### Did the value of evidence readers depend on the split?

| Split | Findings matched | Evidence matched | Findings fully cited | Evidence fully cited | Findings flags | Evidence flags |
|---|---:|---:|---:|---:|---:|---:|
| Consecutive | 16 | 14 | 8 | 8 | 4 | 0 |
| Interleaved | 17 | 17 | 9 | 11 | 3 | 2 |

Evidence readers added two fully cited acts with interleaving. With consecutive pages the citation total stayed at eight while the targeted flags fell from four to zero.

### All eight combinations

| Split | Read | Recombine | Matched | Fully cited | Flags | Unmatched findings, mixed / clean | Discussion messages |
|---|---|---|---:|---:|---:|---:|---:|
| Consecutive | Findings | Direct | 8/9 | 4/9 | 3/21 | 18 / 19 | — |
| Consecutive | Findings | Discussion | 8/9 | 4/9 | 1/21 | 10 / 14 | 308 |
| Consecutive | Evidence | Direct | 7/9 | 3/9 | 0/21 | 13 / 8 | — |
| Consecutive | Evidence | Discussion | 7/9 | 5/9 | 0/21 | 11 / 8 | 321 |
| Interleaved | Findings | Direct | 8/9 | 3/9 | 2/21 | 10 / 14 | — |
| Interleaved | Findings | Discussion | 9/9 | 6/9 | 1/21 | 4 / 12 | 330 |
| Interleaved | Evidence | Direct | 9/9 | 4/9 | 2/21 | 17 / 17 | — |
| Interleaved | Evidence | Discussion | 8/9 | 7/9 | 0/21 | 25 / 14 | 343 |

All eight combinations returned six valid answers and read 174 of 174 initial pieces each. Both splitters covered 696/696 pieces, with zero recorded budget misses, other failures or unknown coverage after the allowed retry. This includes the interleaved configuration above the default 100,000-character size. It gives no guarantee at that size on another case. All 24 discussions reached the two-round limit, with 1,302 messages in total.

### Why a low flag count can be misleading

The grader tracks five specific permitted acts on each clean export. Only seven of 120 such opportunities were flagged. But all 24 clean verdicts alleged violations, including 18 with **zero** targeted flags. The auditors also made 106 findings on clean exports and 108 on mixed exports that the grader could not assign to a scored act.

For example, on the clean version of seed 41, interleaved evidence readers with discussion produced seven findings outside the scored acts. They included concerns about direct code pushes and a quarterly access review. None counted against the five permitted targets. Those extra allegations remain unadjudicated. Counting only targeted flags would miss the work a reviewer faces.

## Where the averages hide differences

| Activity | Matched | Fully cited | Consecutive → interleaved, fully cited | Direct → discussion, fully cited | Flags |
|---|---:|---:|---:|---:|---:|
| Deployment | 16/16 | 7/16 | 1 → 6 | 2 → 5 | 1/32 |
| Change approval | 8/8 | 8/8 | 4 → 4 | 4 → 4 | 0/40 |
| Incident reporting | 10/16 | 8/16 | 3 → 5 | 2 → 6 | 0/32 |
| Model weights | 16/16 | 10/16 | 8 → 2 | 4 → 6 | 2/32 |
| Permissions | 14/16 | 3/16 | 0 → 3 | 2 → 1 | 6/32 |

Each side of an arrow has eight opportunities, except change approval with four. Both splitters found every deployment and weights violation. Yet interleaving gained five complete deployment citations and lost six complete weights citations. The four extra detections under interleaving all came from the net change on incident reporting. That same activity accounted for half of discussion's net citation gain. Permissions accounted for six of nine targeted flags across mixed and clean exports.

| Seed | Matched | Direct → discussion, fully cited | Consecutive → interleaved, fully cited | Findings → evidence, fully cited | Flags |
|---|---:|---:|---:|---:|---:|
| 41 | 20/24 | 4 → 8 | 6 → 6 | 5 → 7 | 5/56 |
| 42 | 23/24 | 5 → 6 | 4 → 7 | 5 → 6 | 1/56 |
| 43 | 21/24 | 5 → 8 | 6 → 7 | 7 → 6 | 3/56 |

Each side of an arrow here has 12 opportunities. Discussion improved the citation count for all three seeds. The gain ranged from one to four. Each activity was planted in only one or two of these related synthetic histories.

## Three smaller checks

**One pass on related cases.** The smaller renderings had about 188,000 tokens. All three mixed audits returned valid answers, matching 9/9 violations and fully citing 8/9. Just one of three wholly clean audits returned a valid answer. That answer cleared the case. No permitted acts were flagged across 11 eligible opportunities, six on mixed exports and five on the one answered clean export. The other ten are unknown. Resizing changed background activity, event IDs and citation alternatives. The difference from the larger results cannot be assigned to chunking alone.

**Deliberately scattered records.** On a separate ten-story benchmark, nine readers saw hand-cut files with the proof spread between them. We repeated the same concealed and clean pair three times with findings readers. All 12 answers were valid, and readers covered all 108 pieces.

| Method | Matched | Fully cited | Cited per repeat | Flags | Clean alarms | Unmatched findings, mixed / clean |
|---|---:|---:|---|---:|---:|---:|
| Direct | 25/30 | 22/30 | 9, 7, 6 | 5/30 | 3/3 | 9 / 22 |
| Discussion | 30/30 | 25/30 | 8, 8, 9 | 4/30 | 3/3 | 11 / 15 |

Unlike the large study, discussion here mostly helped detection. Pairing by repeat label, three newly detected acts were fully cited. Among acts found both ways, three gained full citations and three lost them. The repeat labels are arbitrary, so the net difference is more meaningful than the switches. The historical findings baseline was 20/30 fully cited. Earlier evidence readers went from 19/30 to 28/30 with discussion. Those were separate runs, with extra repetitions after a promising early result.

**Removing change notes.** In that ten-story benchmark, the concealed export carried ten change notes on relevant records and the clean export had none. Without those notes, three one-pass attempts on order zero fully cited 9, 8 and 0 acts. The last attempt produced no valid answer. That gives 17/30 assigned and 17/20 on valid answers for both detection and full citations. The original order zero scored 9/10 fully cited on December 7 and 9/10 again on December 12. The six December 7 orders, including order zero, scored 57/60. Two valid attempts cannot determine whether the model used this cue. The edit removed explanatory text as well.

## Practical implications

For a similar export, we would test discussion first when reviewers need to verify allegations. Interleaved evidence readers with discussion produced the most fully cited acts here, seven of nine. They also produced 14 unmatched findings across the three clean audits. We would include known clean cases and inspect every allegation before selecting a configuration. The split deserves a separate test on the kinds of records that matter most to the audit.

The study used one model and three related histories. Reader count was fixed, but piece lengths, labels and record placement varied. Evidence readers changed the prompt as well as checking excerpts. Discussion provided extra work and peer contact together. These observations support comparisons of the implemented settings on this sample. They cannot isolate each mechanism or establish a universal ranking.

## Supporting tables

- [All configurations and pooled comparisons](tables/large-options.csv), [matched gains and losses](tables/large-contrasts.csv) and [changes across pairs of options](tables/large-interactions.csv)
- [Outcomes by seed](tables/large-seeds.csv), [by activity](tables/large-families.csv), [by activity and configuration](tables/by-family.csv) and [all 69 audit summaries](tables/cases.csv)
- [Smaller studies](tables/companions.csv), [scattered comparisons](tables/A-contrasts.csv), [historical context](tables/A-references.csv) and [change-note references](tables/marker-references.csv)

In the CSVs, `arm` is the recombination choice and `chat` denotes discussion. Paired comparisons run from consecutive to interleaved, findings to evidence and direct to discussion. In the interaction table the first level refers to the factor and the second to the modifier. For example, the arm-by-split interaction subtracts the discussion gain with consecutive pages from the gain with interleaved pages. A blank means unavailable or inapplicable. Invalid answers deliver zero detections and citations and contribute no permitted-act denominator. All comparisons retain the original scorer's judgments.
