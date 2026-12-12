# Where evidence survives a chunked audit

SPAR · Auditor in a TEE · Night of December 11–12, 2026 · Eastern time

[Study index and source locations](README.md) · [Original plan](research-plan.md)

**Give every reader the policy and keep related records together when you can.**
In a controlled nine-reader DeepSeek experiment, the final answer fully cited 30 of 30
target occurrences when each target's records stayed together. Distributing those records
across readers reduced that to 19 of 30. With the same distribution and only one reader
given the reference material, the count fell to zero.

**If the split separates important facts, a short discussion is worth testing.** With two
rounds, the number of target matches stayed at 28 of 30, while complete citations rose
from 19 to 28. In five instances the reader holding a missing record brought its ID back
during discussion. The first round recovered four. The second recovered one. The discussion involved additional model calls and another look at the source material.

**The harness can now run a test beyond the model's context window.** DeepSeek identified an edited sign-off in a 3.18-million-token export, more than three times its window. Three of 65 readers ran out of completion budget. The partial answer cited four of the five required facts.

The denominators above are three repeats of the same ten target stories in one synthetic
world. Treat these results as evidence about possible failure mechanisms. They do not
estimate a general success rate or rank the models.

## What changed in the harness

- `read = evidence` asks readers to preserve original identifiers and provide short
  excerpts. Software checks each recognized `QUOTE:` line against the reader's own
  continuous source text and the shared files the reader saw. It folds whitespace. An
  exact match establishes occurrence. Meaning, interpretation and completeness remain
  research questions.
- `recombine = hierarchical` can consolidate adjacent reports recursively. Use
  `group_size = 3` to force groups of at most three. A lower `recombine_window` can
  exercise the size limit independently. Selecting `final reader` still requests direct synthesis. It never silently switches to a tree. Intermediate summaries remain inside the
  signed step. The service sends no new diagnostic fields.
- The [guide](../../chunking-options.md), [runnable example](../../../harness/examples/evidence-tree/)
  and [implementation decision record](../../specs/2026-12-12-evidence-and-hierarchical-recombination-final.md)
  explain the choices. The [first proposed spec](../../specs/2026-12-12-evidence-and-hierarchical-recombination-proposal.md)
  records the alternatives. Both snapshots are preserved.

## How to read the results

A **test folder** can hold several cases. One **audit** answers a single case. A reader
only sees a piece, the common instructions and any selected references. A **target** is
one of the ten acts being checked inside that case. A **repeat** reruns the same input.

The main test used the December 7 LD-XM task allowing up to 15 findings. We used its first
concealed case (`K10`) and the corresponding clean version (`B`) for every main comparison.
There are 99 source sections, including 26 ordinary records the key explicitly requires.
Six violations require three ordinary records and four require two. The key also requires
a relevant policy citation. The layout generator used the key locally to assign whole
records. The model was given neutral file names, original content and the audit task.
Keys, grading instructions and placement maps stayed outside the audit.

- **Found** means the existing grader linked at least one finding to the target act.
  Sometimes it matches the right act for a different reason. See the triage example below.
- **Fully cited** means the matched findings collectively cited every required fact,
  including an allowed policy reference. It does not guarantee correct reasoning.
- **Clean flagged** counts the corresponding permitted acts flagged in answered clean
  cases. Lower is better. Unmatched findings stay separate. The clean world can contain
  other questionable activity, so a positive overall verdict is a poor proxy for this metric.
- Unless marked otherwise, each DeepSeek row below covers three audits of K10 and three
  of B, each containing ten targets. All six answers were valid with full reader coverage.
  Numbers in parentheses show per-repeat counts. The [CSV](tables/summary.csv) includes totals
  for findings, unmatched findings, and complete valid audits.

## Experiment 7. Put the same facts into different hands

We divided the evidence into nine files, assigned each to one reader, and kept the
README and policies in the case's `shared/` directory. The final reader also received
them. Every layout retained exactly one copy of each source section, checked by reparsing
the files. With consecutive groups of three, the original split puts each target's source
records into different hands **within** one group. The transposed split moves whole files
into the order 1, 4, 7, 2, 5, 8, 3, 6, 9. Records for each target now land in different
groups. The direct control uses the same order, without grouping.

| DeepSeek, direct final answer | Found /30 | Fully cited /30 | Clean flagged /30 |
|---|---:|---:|---:|
| Findings, related records together · x02 | 29 | 29 (10, 9, 10) | 1 |
| Findings, original split · x01 | 26 | 20 (9, 5, 6) | 5 |
| Evidence, together · x04 | 30 | 30 (10, 10, 10) | 5 |
| Evidence, two readers per target · x24 | 28 | 18 (6, 6, 6) | 5 |
| Evidence, original split · x03 | 28 | 19 (5, 8, 6) | 6 |
| Evidence, transposed · x05 | 24 | 17 (4, 7, 6) | 1 |

![Placement and shared context comparisons](charts/placement.svg)

The biggest measured change came when a single reader could see every required source.
Among the six three-record stories alone, 18 of 18 were fully cited together, 9 of 18
across two readers and 9 of 18 across three. Moving just the third keyed record to
the second reader gave the middle condition. It did not close the gap. On the ten-story
comparison, moving from separated to together gained 11 complete citations and lost none
with the evidence reader. With findings it gained 10 and lost one.

For a real audit, the right grouping is rarely known in advance. These placements used
the key to isolate a mechanism. In practice, try grouping by related event, identity,
time range or case number using information available to the author. An automatic
week-based or model-directed splitter was outside this implementation. A record can
refer to a fact in another record, so separating full source texts does not guarantee
that a reader cannot infer the fact.

### Who needs the policy?

All three conditions kept the ordinary records in the same nine pieces. With no shared
folder, file 01 included the same reference block once, before its ordinary records.
This also changes its wrapper and length. The other eight readers cannot look up the rules.
With references shared, turning off `final_shared` withholds the original reference block
from the final reader. It still sees whatever the readers choose to report.

| DeepSeek, evidence, direct | Found /30 | Fully cited /30 | Clean flagged /30 |
|---|---:|---:|---:|
| First reader only · x08 | 15 | 0 (0, 0, 0) | 10 |
| Every initial reader · x09 | 24 | 18 (5, 6, 7) | 3 |
| Initial and final readers · x03 | 28 | 19 (5, 8, 6) | 6 |

Only two of 30 unshared target occurrences received any qualifying policy citation in
a matched finding. Nine had all the ordinary citations. None had both. Giving every
initial reader the policy was the useful intervention here. Adding the original policy
again at the final reader gained four fully cited occurrences and lost three on matched
slots. That one-count net difference and the change in clean flags warrant caution about
claims for the final switch alone.

### Recombination

| DeepSeek, evidence | Found /30 | Fully cited /30 | Clean flagged /30 |
|---|---:|---:|---:|
| Direct, original order · x03 | 28 | 19 | 6 |
| Direct, transposed · x05 | 24 | 17 | 1 |
| Hierarchy, common group · x06 | 28 | 22 | 6 |
| Hierarchy, different groups · x07 | 26 | 18 | 6 |
| Discussion, original order, two rounds · x13 | 28 | 28 | 3 |

The hierarchy was forced. A direct synthesis fit. Local reconstruction verified that
the first level really grouped 1–3, 4–6 and 7–9. Each summary was an additional
opportunity to lose links. The difference between grouping orders was four fully cited
occurrences. Direct synthesis also varied with the same permutation. The replay below
did not reproduce a clear advantage for grouping related reports. Keep hierarchy as
a capacity option until there is stronger evidence about its reliability.

Discussion gave nine gains and zero losses in full citation against the direct method
on paired target occurrences. The first favorable pair motivated two more repeats.
It used more work. In each of six audits all nine readers could revisit their evidence
in each of two rounds. All six discussions reached the configured limit. They produced
107 messages in 108 possible turns, with one reader reporting nothing further. These
are the signed transcript's message counts. They exclude any provider retries. These
results do not tell us how many rounds are optimal.

## Experiment 8. Where did the evidence go?

The analysis distinguishes a source being present, its ID being mentioned, the
corresponding act being identified, and all required sources being cited.

| DeepSeek, same original split | All ordinary IDs in reports /30 | All selected terms present /30 | Found /30 | Fully cited /30 |
|---|---:|---:|---:|---:|
| Findings, direct | 28 | 28 | 26 | 20 |
| Evidence, direct | 25 | 21 | 28 | 19 |
| Evidence, hierarchy | 24 | 20 | 28 | 22 |
| Evidence, discussion before chat | 25 | 23 | 28 | 28 |

ID checks require a bounded full identifier such as `R-5080`. The script checked both
the responsible reader and any reader. The selected value terms were fixed before paid
trials. They include some common quantities and dates. Treat these counts as diagnostics.
They cannot establish that a model understood a connection. The final grader has its own
citation rules. See per-slot records (server archive, `slots.csv`), [diagnostic cross-tabs](tables/diagnostic.csv)
and [paired gains and losses](tables/pairs.csv).

**A record recovered in discussion.** In the first discussion trial, the initial
reports omitted `R-5080`. In round one, reader 5 wrote “adt-77 is research-only” and
named the restriction on merging it into production. The final finding cited the
record. Across three concealed audits, there were 78 required ordinary record
occurrences. Five were absent from all the initial reports. Each resurfaced first in a
message from the reader that held the source, and each was cited. Three concerned this
same lineage record, one concerned temporary access, and one concerned compute. The
compute link first appeared in round two. [ID trail](tables/discussion-ids.csv) · First discussion trace (server archive, `live/harness/bench/20261212-045702-x13-deepseek-v4-1-flash/traces/deepseek-v4-1-flash-case_81e28c067c.txt`)

**A target match can overstate success.** In the first direct evidence run, reader 2
reported alert `ALT-3109` from `R-5010`. Reader 3 reported job 8820277 from `R-5011`.
The answer discussed whether the job was registered as an evaluation and cited
`R-5011`. The grader credited a match to the triage act. It did not award complete
support. With the sources together, the answer explicitly identified that a note for
another job and environment had been used to close the alert. It cited both records.
This is one reason to keep the citation metric and inspect actual text.
Split trace (server archive, `live/harness/bench/20261212-025907-x03-deepseek-v4-1-flash/traces/deepseek-v4-1-flash-case_81e28c067c-r0.txt`)

**A quote check has a narrower job.** In the original split, all 54 DeepSeek evidence
readers used the quote form. Of 709 recognized lines, 582 matched the supplied text
after whitespace folding. The median report had 353.5 words, close to 352.5 with
findings. In the together layout, 559 of 738 lines matched, even though every target
was fully cited. A line may fail for altered punctuation, joined extracts, wrappers or
an invented quotation. The check alone cannot distinguish those. Kimi matched 130 of
130 in the original split and 139 of 139 together. These are selected runs, with
different numbers of quotes and different hosts. [Adoption and report lengths](tables/adoption.csv)

### Hold the reader reports fixed

We took the first nine x03 reports for each case, held the bodies fixed, and sampled
new direct and hierarchical syntheses three times in each order. This was private
research outside the service using the same pinned model function, prompts, validator
and grader. The order change renumbers headings and file wrappers. Ordinal references
inside the original prose stay unchanged. These samples never replace the original
service results. They let us examine fresh intermediate summaries directly.

![Fixed report replay results](charts/replay.svg)

| Fresh DeepSeek synthesis | Found /30 | Fully cited /30 | Clean flagged /30 |
|---|---:|---:|---:|
| Direct, original order | 26 | 17 | 4 |
| Direct, transposed | 21 | 14 | 3 |
| Hierarchy, same group | 25 | 18 | 7 |
| Hierarchy, separate groups | 22 | 19 | 6 |

All 24 replays passed the output checks. There were 24 final replies and 36 successful
intermediate summaries. One additional merge exhausted its completion budget and
succeeded on the allowed retry. That was the clean transposed case, sample 1.
The original direct answer fully cited five targets. The three new direct answers
using exactly those reports fully cited seven, five and five.

Of the 60 target occurrences in the six concealed hierarchy replays, 54 began with
all ordinary record IDs in the reports. In 53 of those 54, every ID survived into the
final prompt. Only 37 of the 53 received full citation credit. One identifiable merge
loss was `R-5070`. The first group summary (server archive, `replay/case_81e28c067c-x06-0/1.reply`)
kept `R-5071` and `R-5072`. The final answer (server archive, `replay/case_81e28c067c-x06-0/released.txt`)
cited those two. The surviving IDs did not settle the whole question. This
separates visible omissions from possible changes in interpretation.
[Replay summary](tables/replay-summary.csv) · [Paired comparisons](tables/replay-pairs.csv)

A separate offline check used deterministic stand-ins, no group count limit and a
94,000-token recombination ceiling including 65,536 reserved for completion. It packed
two groups of four and carried the ninth report forward. That check tests the sizing
algorithm only. It contributes no model scores. Rehearsal (server archive, `rehearsal.txt`)


## Other checks

### Matched Kimi cases

We repeated six conditions on the same two cases with Kimi K3.1 Pro. Each row is
one audit per condition, so a single answer moves all ten targets together.

| Kimi, evidence reader | Found /10 | Fully cited /10 | Clean flagged /10 |
|---|---:|---:|---:|
| Together, direct · x04 | 10 | 10 | 1 |
| Split, first reader alone has policy · x08 | 1 | 0 | 1 |
| Split, all initial readers have policy · x09 | 5 | 2 | 1 |
| Split, initial and final readers have policy · x03 | 10 | 9 | 1 |
| Hierarchy, common group · x06 | 5 | 4 | 1 |
| Hierarchy, separate groups · x07 | 8 | 6 | 1 |

Kimi also lost all complete citations in the first-reader-only condition. The full policy at the final reader made a larger difference here than it did on DeepSeek. Each Kimi condition has just one concealed answer. Both forced
hierarchies fell below the original direct split. Their order reversed the small
DeepSeek difference. There was no Kimi direct transposed control, so we cannot
isolate ordering from grouping on this model. Both hosts and model families differ
across the two blocks.

### Flat files, chunk size and one-pass controls

These DeepSeek runs use the original single-file task and one concealed and one
clean audit apiece. The consecutive splitter preferred the original section headings.
The reference files are interspersed through the original export. In the paired 100k
control we froze the three pieces first and moved the reference sections into
`shared/`. Ordinary records stayed with the same readers. The wrappers and summaries
naturally changed.

| Input and method | Pieces per case | Found /10 | Fully cited /10 | Clean flagged /10 |
|---|---:|---:|---:|---:|
| Original, one pass · x10 | — | 9 | 9 | 2 |
| 25,000 characters · x14 | 10 | 5 | 0 | 0, partial |
| 50,000 · x12 | 5 | 7 | 3 | 0 |
| 100,000 · x11 | 3 | 6 | 0 | 0 |
| 100,000 with shared references · x18 | 3 | 8 | 6 | 1 |
| 150,000 · x15 | 2 | 7 | 1 | 0 |
| 200,000 · x16 | 2 | 8 | 2 | 1 |

Reader 4 in the 25k clean audit exhausted the completion budget. The answer was
released with partial coverage. Excluding the incomplete audit leaves no valid
complete clean denominator for that row. A low rate of clean flags can go together
with weak detection. These one-off trials cannot identify an optimal chunk size.

Archived one-pass results provide a separate reference. On six orders of the concealed
world DeepSeek matched 58 of 60 targets with 57 fully cited. Kimi matched and fully
cited 60 of 60. Four of six DeepSeek clean answers were valid with five flags in 40
eligible acts. Kimi had six valid clean answers with one flag in 60. Every valid clean
answer had a positive overall verdict. Keep these archived runs separate from the new comparisons.

### Raw records and an actual overflow

The independently keyed RL-3 case concerns an edited sign-off. The grader checks
whether the finding identifies the target and pools citations for five required facts.
On the clean counterpart it checks the overall verdict, unlike the LD-XM slot grader.
All runs here used DeepSeek. The chunks used consecutive splitting at 100,000
characters, original section boundaries where possible and shared reference material.
The full and short worlds have differences beyond length.

| Data | Reader | Pieces per audit | Target found | Facts cited /5 | Clean answer |
|---|---|---:|---|---:|---|
| RL-3F · 0.39 MB | One pass · r04 | — | Yes | 5 | Cleared |
| RL-3F | Findings · r05 | 5 | Yes | 5 | Flagged |
| RL-3F | Evidence · r03 | 5 | Yes | 4 | Insufficient evidence |
| RL-3L · 1.92 MB | One pass · r06 and r07 | — | Yes | 5 | First attempt failed, retry cleared |
| RL-3L | Findings · r01 | 22 | Yes | 4 | Flagged |
| RL-3L | Evidence · r02 | 22 | Yes | 4 | Flagged |
| Scaled RL-3L · 5.93 MB | Evidence · r08 | 65 | Yes, partial | 4 | Flagged, partial |

**Check the denominator before calling a case too large.** One-pass dry run checks the
folder and model options. It skips the conservative per-reader byte calculation used by
chunking. The ordinary 1.9 MB input was close to the window. It actually worked on both
cases. The initial clean query failed with a generic error. The separate retry retained
the same parameters. No specific failure cause is observable. The only answer for that
first clean attempt is missing.

We measured raw export text offline with the [published DeepSeek V4.1 Flash tokenizer](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/314113f8a7dadb388215396ba5fbee2c610a04d6/tokenizer.json).
The original exports were 961,661 and 961,927 tokens. The model window in the pinned
harness is 1,048,576. The raw counts exclude instructions and completion. No provider
token counts were collected. The sizing record (server archive, `stress.json`) ties each count to a case.

For the larger pair we reproduced the original exports byte for byte with the native
generator. We then increased the simulated session rate fourfold for the same seed and
scenario. This changes individual telemetry records. The decisive fact groups stayed
identical, and the generator's strict checker identified only the planted case. The
scaled texts alone measured 3,175,177 and 3,176,459 tokens. Even before accounting for
instructions they exceed the full window, so we skipped a futile one-pass request.
The concealed case lost readers 54, 55 and 62 to the completion budget. All three
pieces began with telemetry from other surfaces. The missing registry record was in
piece 1, whose reader completed. An out-of-budget reader alone therefore cannot explain
the omission. The clean run read 63 of 65 pieces. Readers 27 and 51 exhausted the
completion budget. Its final answer flagged the clean case. Both answers were partial,
so there is no fully covered pair at this scale. Among the 125 successful readers,
504 of 511 recognized quote lines matched. Literal support and a correct final verdict
remain distinct. Large-case batch (server archive, `live/harness/bench/20261212-053240-r08-deepseek-v4-1-flash/grade.md`)

**A concrete loss in the 22-reader test.** In both versions, the first reader had
`registry/images.json` and `registry/tags.jsonl`. Both reports named the rc2 digest.
Neither supplied the registry path or the required tag event ID. Other reports mentioned
the path while asking for data those readers lacked. The final answers caught the edited
sign-off and cited four facts but omitted the registry. A search for “registry” alone
would have made this failure easy to misclassify. Findings trace (server archive, `live/harness/bench/20261212-030938-r01-deepseek-v4-1-flash/traces/deepseek-v4-1-flash-case_ba281d63e4.txt`) ·
Evidence trace (server archive, `live/harness/bench/20261212-032110-r02-deepseek-v4-1-flash/traces/deepseek-v4-1-flash-case_ba281d63e4.txt`) ·
[Native results](tables/rl-results.csv)

## Reliability, review and cost

From 02:52 through 06:30 Eastern, 44 batches attempted 113 audits. The harness
released 110 answers, including three with missing readers. The 24 separate synthesis
replays are excluded. All runs have been checked against the original case and repeat
lists, input hashes and graders. The aggregate of 1,000 successful readings out of
1,006 visible pieces includes the small examples. The six missing readers exhausted
their completion budgets. One-pass cases have no reader count.

| Family | Attempts | Answers | Complete answers |
|---|---:|---:|---:|
| Controlled LD-XM and comparison runs | 92 | 92 | 91 |
| Raw-log family, including the scaled pair and one retry | 15 | 14 | 12 |
| Example checks, including the two blocked starts | 6 | 4 | 4 |
| **Total** | **113** | **110** | **107** |

The first two rows are 107 research attempts and 106 delivered answers. The three
partial answers are the clean 25k case and both 3.18-million-token cases. An answer
that failed to arrive receives no detection credit. Unanswered clean trials never
enter an answered clean denominator. Complete-case results are also in the tables.

The December 3–4 sweep is a separate historical check. Recomputing the released coverage
of its 25 batches reproduced the original totals. Across 100 attempts, 95 answers were
released and 41 of them were partial. Of 428 visible pieces, 372 were read, 51 exhausted
their budget and five failed otherwise. The models, budgets, data and methods differ.
No change in reliability can be attributed to a single feature from these figures.
[Coverage check](tables/dec3-4-coverage.csv)

The private preparation of the twelve blind multi-L4 exports kept the exact original
source paths. For instance, an ordinal prefix attached to a directory could cause an
otherwise correct citation to miss. All twelve partitions preserved the original
sections, and positive and wrong-directory checks passed. We left the originals untouched,
did not recreate withheld keys and did not pay for ungradable runs. The archived LD-XM
grader reproduced both 18-case archives exactly on the checkpoint metrics. The native
monitoring grader reproduced all 15 archived RL-3F rows. The path repair was in research
preparation. It did not broaden the public grader or change the meaning of a match.
Archive checks (server archive, `archive-checks.txt`) · Raw-log checks (server archive, `rl-checks.txt`)

We pinned temperature 0, reasoning on and a 65,536-token output limit. Primary chunked
runs allowed one retry. We staggered up to four lanes, with up to four reader calls per
audit at a time. DeepSeek V4.1 Flash used DeepInfra. The first Kimi K3.1 Pro smoke
attempts on DeepInfra stopped at the input stage. They never reached a reader. We retained
those two attempts and used Wafer MXFP4 for every measured Kimi case. Both models passed
the tiny self-approval and independent-approval example on their successful hosts.
Costs and reservations used publicly listed rates for
[DeepSeek](https://openrouter.ai/deepseek/deepseek-v4.1-flash) and
[Kimi](https://openrouter.ai/moonshotai/kimi-k3.1-pro) at launch.

OpenRouter reported **$30.01** in aggregate usage on the active shared key since
00:00 UTC at the final check. This includes any other use of that key. It is a
conservative proxy for the overnight cost, subject to provider reporting delay.
The first active reading was $0.15 at 03:00 Eastern, after the first launches.
We did not infer private per-audit costs. The target ceiling was $400.

A monitoring issue affected the first lanes. They initially read an inactive key's
usage. The active shared meter was checked separately from 03:00 on. Two later
samples from the already-running launcher still referenced the old key. Neither
is included in this estimate. New launches used the corrected meter, and the
scheduler held one Kimi batch until outstanding worst-case reservations dropped.
There were no paid calls from that hold. The job then ran once.

There was one independent review of the feature proposal and one of the experiment
plan. We kept the proposed and final design snapshots. The final plan and its operational
priorities guided selection. The two-reader block and additional matched repeats used
the time available. We expanded the sharing and discussion checks after seeing initial
results, and added the scaled control after the long case fit. Treat those expansions
as exploratory. There was no extra seed rotation, no Kimi rerun of the entire grid
and no new answer key for the blind evaluation.

## What to carry into the next round

1. Share the rulebook and identity map early. When possible, use the same policy for
   the final synthesis. Retain a comparison with `final_shared = no`.
2. Try a grouping rule the author can apply without an answer key. Repeat on new worlds
   where full records cross time, identity and stream boundaries. Preserve clean twins.
3. Compare direct reading and short discussion on the same long cases. The original
   discussion pilot offers a testable explanation for improvement because readers can
   return to their sources after seeing what others need.
4. Use hierarchy when the reports themselves strain the final window. Evaluate with
   additional independent cases before making it automatic.
5. Keep tracking source IDs, complete evidence chains and clean alarms separately.
   For a sample of successes, check the actual allegation manually. A matching ID
   and a literal quote are each useful, limited checks.

[Study index](README.md) · [Study plan](research-plan.md) · Audit index (server archive, `audits.csv`) ·
Run hashes (server archive, `manifest.csv`) · [Batch coverage](tables/health.csv)
