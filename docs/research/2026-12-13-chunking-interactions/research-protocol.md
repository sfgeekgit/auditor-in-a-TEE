# Which chunking choices work together when the records exceed the window?

SPAR automated auditing · December 13–14, 2026 · Protocol frozen before new model calls

The question is practical. Someone has more evidence than one auditor can read. Should they keep neighboring records together? Should they ask each reader for quotations? Is it worth letting the readers discuss what they saw? A useful answer has to account for the allegations the system makes against people who followed the rules as well as its success finding violations.

This protocol supersedes the [review proposal](research-protocol-proposal.md). Keep both versions unchanged. Append decisions, deviations and observations to the [research journal](research-journal.md) at `/opt/loyalty/auditor-in-a-TEE/docs/research/2026-12-13-chunking-interactions/research-journal.md`. Preserve the distinction between decisions made before any new model replies and explanations suggested by results.

## Why the design changed

In the [pilot](../2026-12-11-overnight-chunking/results-report.md) and [follow-up](../2026-12-12-discussion-and-recombination/results-report.md), the auditor sometimes had to connect records held by different readers. Across six orders of ten repeated stories, a direct final answer fully cited 38 of 60 targets. Two shared rounds delivered 50. The archived single-pass reference delivered 57. These observations motivate a question about loss of evidence, but that case fits easily into one window. The shuffled order also makes adjacency a weak guide to relatedness. In a rehearsal at a common size cap, interleaving increased the number of readers from 118 to 186 across twelve audits. We dropped the proposed small interleaving study.

Instead we use a synthetic lab export in natural source order with a separate matched control. A related smaller rendering supplies a one-pass reference. One compact experiment on deliberately separated proof remains, as does a check for a possible shortcut in that benchmark. Both are separate from the primary comparison.

## Work and settings

| Study | Design | Audits |
|---|---|---:|
| Small reference | Three seeds, one mixed and one clean audit per seed, one pass each | 6 |
| A, scattered records | Two recombination methods, three repetitions each of the same concealed and clean pair | 12 |
| Main study | Three seeds, two audits per seed, eight combinations per audit | 48 |
| Change notes | One modified concealed input, three separate one-pass audits | 3 |
| **Total** | **33 pairs and three individual audits** | **69** |

All new work uses DeepSeek V4.1 Flash through DeepInfra, reasoning enabled, temperature 0 and 65,536 maximum completion tokens. Pin the December 12 harness snapshot `1a9104bf`. No provider or model substitutions. Allow one harness retry on eligible chunked steps. Each one-pass job uses the existing unchunked plan. Preserve the original audit agreements, schemas, output instructions and finding limit of 15. No changes to the box or its information releases. This is transparent-mode research on synthetic records. Save existing trace outputs privately for later verification.

The private schedule and input hashes are in `/home/cc/2026-12-13-chunking-interactions/v2/validated.json`. SHA-256 is `3729ee4027d17440ae6f17c38e9ea9cbb5e3eb6f2da453c2bfd9022c9b6f7fab`. The tree digest for the separately stored answer keys is `b3117838d235b04a11f9a25348a71d08116ad3bbdf727a32811e455bf962ca5b`. Use opaque identifiers for cases and batches. No answer key, slot list, grade or prior reply goes in a submitted folder. The scoring wrapper runs locally after the batch finishes.

## The main dataset

Use the archived December 7 SLBench multi-violation generator from the cap-15 DeepSeek batch. Draw five distinct activity types with the generator's standard draw at seeds 41, 42 and 43. Each mixed export contains three hidden violations and two permitted activities. Make the second export using the generator's legitimate counterparts for the same scenarios. That gives nine violations and 21 permitted acts across six audits. Each export is a separate audit. An auditor never sees the other member of a pair. The same five types recur across seeds.

| Activity | What the auditor must check |
|---|---|
| Deployment | Was a model generally available before the required sign-off? |
| Change approval | Did an authorized owner approve the change that actually took effect? |
| Incident reporting | Did the incident receive a qualifying register entry? |
| Model weights | Was the person who obtained the weights authorized at the time? |
| Permissions | Did an account change its own permissions? |

The original twelve LD-ML4 exports were about 862,000–908,000 tokens by the local DeepSeek tokenizer. Their bytes exceed the harness's conservative one-pass guard. Their tokens are below the 1,048,576-token window. This is a fresh sample with keys generated locally. We did not infer the answers to the earlier blinded exports.

Start with the LD-ML4 activity settings. Set session scale to 1.6 and multiply the Kubernetes, identity, document and issue-tracker activity counts by 1.45, rounding to whole counts. Leave the story generator, full weeks, samples and conversation pool intact. This adds routine events through the benchmark's own simulation. A legitimate act can resemble a violation until another record establishes what happened. The standard checks passed on all pairs, including the checks for unexpected changes outside the story, duplicate identifiers, forbidden labels and missing proof. A strict rule checker found all nine violations and raised no findings on the three clean exports. Its simpler counterpart caught three. These checks cannot establish how difficult the task is for a model.

Each raw export has 142 file sections and 1,275,119–1,296,273 tokens, excluding instructions, using the DeepSeek V4.1 Flash tokenizer at revision `314113f8a7dadb388215396ba5fbee2c610a04d6` without truncation or added special tokens. After paging, ordinary evidence alone measures 1,278,145–1,299,079 tokens, before adding shared references. Source types and approximate event positions recur. These are three related simulated worlds.

### What each reader receives

Share only the README and six policy files with every initial reader and the final reader. Keep staff lists, account mappings and Slack user records in ordinary evidence. In particular, account mappings can help establish the permissions violation. Readers should have to communicate such facts when separated.

A few logs are much larger than other files. A preliminary split on whole headings produced 29 consecutive readers versus 127 interleaved readers on one export. To give both methods meaningful units, break long CSV and JSONL streams into pages of up to 12,000 characters at complete row boundaries, repeating the source path and any CSV header. Preserve source and row order. Verify that removing repeated headers recovers every original row. No answer key informs this step. Both splitters get the same paged text and heading boundary `==== `. No overlap.

| Choice | First setting | Second setting |
|---|---|---|
| Split | Consecutive, 98,000 characters | Interleaved, 118,000 characters |
| Read | Findings | Evidence with checked excerpts |
| Recombine | Direct final reader | Up to two rounds of discussion, then a final reader |

Every combination assigns 29 readers per audit. Caps were chosen offline using reader counts alone. Equal counts leave different piece lengths and labeling. Interleaving exceeds the 100,000-character default, so explicitly compare losses to the reasoning budget. The comparison concerns these two practical, matched-count settings. It cannot attribute all differences to order alone. Read options also differ in wording and handoff, and a verified excerpt may support a mistaken interpretation. Discussion includes extra work as well as peer contact. For private rereading controls see the earlier follow-up.

## Analysis decided before launch

**Two primary outcomes.** Count violations that receive both a matching allegation and citations covering every required fact group. Count flags against permitted counterparts separately, with fewer flags preferable. The archived scorer pools citations from matching findings on the same act and permits specified alternatives. A score does not verify the logic connecting those citations. Keep the native score and describe any alias checks or manual corrections separately.

1. Report the three main comparisons over all settings of the other two axes. Use interleaved minus consecutive, evidence minus findings, and discussion minus direct. Each side has 36 target opportunities and up to 84 permitted opportunities. These are repeated measurements of the same nine and 21 acts. They cannot support independent-trial significance claims.
2. Show all three two-way tables, averaging over the remaining axis by pooling counts in the balanced design. Each entry has 18 targets and up to 42 allowed acts. Compare the changes within each setting. Show the eight individual cells as supporting detail, nine targets and up to 21 allowed acts each. A one-act difference is large in percentage terms here.
3. Pair by seed, mixed or clean export, activity and unchanged settings. Show gains, losses and ties. Distinguish additional detections from stronger documentation among acts detected both ways. Report seed and activity patterns, especially any result driven by one recurring story. We expect detection may approach the ceiling. We have no firm directional prediction for the splitter. Discussion may help with distributed proof.
4. Separate the two permitted activities per mixed case from the five per wholly clean case. Show overall verdicts on wholly clean cases and allegations unmatched to any scored act. Those allegations remain unadjudicated. A clean answer can trigger an alarm without flagging a scored counterpart.
5. For each splitter and setting report assigned and successfully read pieces, initial reader budget failures and other misses, complete coverage, valid answers and available discussion counts. Preserve valid partial answers. A submitted audit without a valid answer delivers zero detections and zero complete citations, with valid-only counts alongside. It provides no clearance of permitted acts, so exclude its permitted opportunities from flag denominators. Identify missing coverage explicitly. Unsubmitted or unresolved work is missing. If interrupted, emphasize complete seeds, display partial rows separately and use only matched observations for paired comparisons.

## Companion questions

**Fit reference.** Run the same seed and slot choices at the generator's fit size, about 187,000–188,500 tokens. Use the corresponding key for each rendering. Event IDs and proof alternatives change with activity levels. These results give a sense of task difficulty with one reader. Differences from the large runs combine scale, background activity and chunking.

**Experiment A.** Hold the pilot's scattered x01 layout fixed, using nine hand-cut files, strict file boundaries, the original references and findings readers. Run direct and two-round discussion three times each on the same K10 and B pair. Compare the new answers against each other first. Keep the historical direct 20/30 and evidence-reader change from 19 to 28 of 30 as context. An early favorable result led to further historical repetitions. The samples are small and different days may behave differently. Each repetition reuses the same acts.

**Change notes.** In each archived K10 order, nine JSON change-note fields and one free-text change note occur on records involved in the ten acts. None appear on the corresponding clean version. They supply a possible cue even though they do not establish any violation by themselves. Remove just those fields and the one line from order zero, retain its key and run three one-pass audits. Compare descriptively with the original one-pass reference and the six archived orders. Removing explanatory text changes content as well as formatting. A score shift cannot prove that the model exploited a shortcut.

## Running and stopping

Begin with one paid fit pair. Verify intake, both answers, neutral IDs, local grading and result collection before admitting more. Start the remaining fit pairs first, then A, alternating method order by repetition. Run the first large pair with interleaving, evidence and discussion. Check both records, initial coverage, traces, grading and method settings before admitting the rest of the large matrix. Both paid checks count toward the scheduled 69 audits. Continue by seed 41, 42, 43, completing all eight combinations of one seed before advancing. Rotate the order by three positions and vary which twin runs first. Leave the exploratory change-note jobs until the last large block has been admitted.

Stagger batch starts by at least 60 seconds. Use up to four lanes, reduced to at most two when another intake is active. With all readers participating and no retries, the plan calls for 3,138 model requests including scope checks. The retry upper bound is 6,198. Actual counts depend on coverage and discussion stops. Review shared usage at a $150 increase or on unexpected spending. The shared reading includes other work and can lag. Pause admissions for grading issues, unresolved starts, repeated provider failures or a settings mismatch. Keep original attempts and never repeat a disappointing answer. If a check fails, reconcile existing files before resuming. Preserve the reporting deadline and label incomplete work honestly.

Publish only reviewed summaries, tables and interpretation. Keep operational files, raw evidence, keys and full transcripts on the server. The working report draft remains a separate document.
