# Which chunking choices work well together?

SPAR automated auditing · December 13, 2026 · Review copy, before new model calls

## Why Nick wants this study now

Nick is writing the December 14 report on the auditor harness. An engineering account should tell a test author what the software lets them choose. The experimental account should tell them what happened when we chose differently. Nick wants roughly half the report devoted to evidence and lessons, organized around the same three steps as the engineering account. The short deadline matters. The current draft stands on its own if neither experiment finishes. These comparisons should make practical advice more precise without displacing the writing or Nick's own editing pass.

The [midterm](https://nickshapiro.com/SPARmidtermShapiro.pdf) presented a harness, its early model and training trials, and a proposed split, read and recombine framework. The current draft describes the implemented harness, briefly revisits the early demonstration and then follows a harder problem. An auditor may have to link a ledger entry in one file to a work log in another. Can the final answer identify the violation and give the reader enough evidence to check it? The draft already covers a discussion control against private rereading, real exchanges between readers, missed citations, false alarms and a separate 3.18-million-token test. It does not need another general demonstration that discussion can help.

The new questions come from two gaps in the draft.

1. **Read and recombine.** An author can request a report of findings or add explicit source excerpts with software checks. Should that choice depend on whether the readers can talk? Does it depend on whether one reader already has the whole proof?
2. **Split and recombine.** Most authors cannot use an answer key to group records intelligently. At the same piece limit, should they keep adjacent records together or distribute them round-robin? Would the advice change if they allow two rounds of discussion?

The intended deliverable is two compact comparison tables, useful even if there is no clear winner. Do not tune a new method, change the grader, or select a more flattering case. The project has a deadline and many interesting options will remain untested. We are using the same model to compare harness choices. A comparison between model families, an attack leaderboard, and randomized models inside one plan are outside this study.

For the reviewer, the existing report sources on the server are `/home/cc/spar final draft.md` and `/home/cc/spar final draft.pdf`. The working outline is now a Google Doc. The local outline is an older snapshot. This section supplies the current editorial direction so the review needs no Drive access.

## What we already know

Start with the [pilot results](../2026-12-11-overnight-chunking/results-report.md), [follow-up results](../2026-12-12-discussion-and-recombination/results-report.md), [original follow-up protocol](../2026-12-12-discussion-and-recombination/research-protocol.md), [automatic split protocol](../2026-12-12-discussion-and-recombination/automatic-split-protocol.md) and [option guide](../../chunking-options.md).

On six orders of the same synthetic export, two shared rounds yielded 50 fully cited target occurrences out of 60. Two private passes yielded 36 and direct synthesis yielded 38. Those results used the evidence reader and consecutive splitting. Five of the fourteen net improvements over private rereading came from one repeated story about model lineage. All 18 clean audits alleged some violation. The targeted clean measure flagged 6, 9 and 13 of the 60 permitted counterparts respectively. The grader leaves other allegations unresolved.

In the pilot, giving every initial reader the policy mattered. We keep it shared in all conditions here. A one-round conversation and a private second reading differed even when readers had the same number of opportunities to look again. Full citations rose from 18 to 24 out of 30, but the six net additional complete findings were also six additional detections. A citation total can change because the system found more acts, because it supplied better documentation for the same acts, or both.

**These are follow-ups chosen after seeing earlier results.** The historical rows are fixed observations. The comparisons are descriptive, have common targets and are partly confounded with calendar time. A particularly favorable first discussion pair in the pilot prompted two more repeats. Do not present this as a fresh randomized factorial trial.

## Common material and settings

Use the archived December 7 cap-15 LD-XM benchmark. A pair is two independent audits. K10 has ten planted policy violations. B contains ten matched acts permitted by the rules. Each answer can contain up to 15 findings. In a pair the corresponding acts have similar surface cues. For example, checking a review of the wrong job may require matching both the job identifier and its environment. A reader who sees only the review might have little reason to report it. The same detection challenge recurs in different orders.

Use DeepSeek V4.1 Flash (`deepseek-v4-1-flash`) through DeepInfra, temperature 0, reasoning on, maximum completion 65,536 tokens, and one allowed harness retry where that setting applies. No provider substitutions or fallback to a different model. Use the prior agreement, schema, output instructions, grader and case-specific policy and README references. All readers including the final reader get the shared material. No answer key, grade, target placement map or earlier model answer enters the audit. All inputs are synthetic. Use the existing signed plan and existing outputs only. No changes to the service or new information leaving the box.

Use the December 12 harness snapshot at `1a9104bf` for new runs. A contributes 15 historical pairs and B contributes 12. That gives **27 historical pairs, 54 audits**, across 21 historical batches, plus **21 new pairs, 42 audits**. Count audits, batches, reader pieces, turns and target opportunities separately. A pair is a convenient scheduling and control unit. It is not a single model request.

## A. Does discussion change which reader report is most useful?

### The controlled layout

Keep `split = files`, `strict = yes` and nine readers. The two layouts put identical ordinary source sections into different hands. In **together**, one reader holds all the ordinary records required for each target. Different targets can belong to different readers. In **scattered**, each of the two or three required records for a target goes to a different reader. The nine files, neutral names, filler records and shared reference convention come from the pilot. The layout builder consulted the answer key outside the audit to isolate this mechanism. An ordinary author will rarely know how to do this perfectly. These are two layouts under the same splitter, not two different automatic splitting algorithms.

The `findings` reader describes relevant observations, identifiers and unresolved questions. The `evidence` reader also asks for short literal excerpts, preserves potentially routine facts and marks checked quotations. Both target about 400 words. The two prompts and the way the downstream reader is briefed differ. This contrast tests those complete options, not the isolated effect of quote checking. An excerpt can occur in the source yet support a mistaken conclusion.

Direct means `recombine = final reader`. Discussion means `recombine = discussion`, `rounds = 2`, then the final reader. Each round allows the participating readers to revisit their own material after seeing reports and prior rounds. Readers speak in parallel within a round. The harness can stop early. Extra work and peer contact travel together here.

### The eight combinations

Each historical entry is fully cited K10 occurrences and flagged B counterparts, each out of 30. Each new entry adds three pairs of the same concealed case and its matched control. We will show found, complete citations, clean flags and coverage alongside one another.

| Layout | Read | Direct, historical | Two rounds | Source for new inputs |
|---|---|---|---|---|
| Scattered | Findings | 20, 5 | new | x01 |
| Scattered | Evidence | 19, 6 | 28, 3 historical | no new pair |
| Together | Findings | 29, 1 | new | x02 |
| Together | Evidence | 30, 5 | new | x04 |

The [pilot table](../2026-12-11-overnight-chunking/tables/summary.csv) pools x01 with x17, x02 with x23, x04 with x19, and x13 with x27. The other direct row is x03, with three repeats. Check the underlying batches to avoid counting replica labels twice. The direct findings runs used the earlier snapshot `5d4a2676`. Verify equivalence of the relevant splitter, findings prompts and direct handoff with a local stand-in before relying on those historical comparisons. Wording and routing for the new evidence option are expected to differ from findings. Do not treat the snapshots as identical by assumption.

### Questions and comparisons decided in advance

**First priority, the scattered layout.** With findings alone, how much does chat change complete citations? Compare that gain with the historical evidence gain of 28 minus 19, or nine occurrences. Report the signed difference between these gains, alongside the raw rows. Compare the two reader types within each recombination method. If findings with discussion comes close to evidence with discussion, the practical lesson is that a useful conversation may be possible with either prompt. A small gap in three repeats cannot establish equivalence.

**Second priority, information already together.** Does discussion introduce a clean flag, remove a correct citation or change a verdict when the initial reader has the proof? There is at most one more complete citation available to findings and none to evidence. A smaller numerical gain on this layout is therefore expected even if discussion has identical underlying value. Compare the discussion gain on scattered versus together separately for each reader option. Show losses as well as gains and clean outcomes. A ceiling alone is no reason to recommend disabling discussion.

**Prior expectation.** Codex expects discussion to help scattered findings and to have little opportunity to improve complete citations when records are together. The direction of clean flags and whether checked evidence adds value during chat are open questions.

### Execution

Nine new pairs, 18 audits, 162 assigned initial pieces. Change only the recombination flags on the three archived input folders. Preserve the parent case order within each pair. Prefer x01, x02, x04 for the first repeat, x02, x04, x01 for the second and x04, x01, x02 for the third. Use one batch per new pair. Repeats of identical inputs are fresh model calls, not independent scenarios or matched random draws.

## B. Does the choice of automatic split change the value of discussion?

Use the exact six K10/B pairs from the [automatic follow-up](../2026-12-12-discussion-and-recombination/automatic-split-protocol.md). The records occur in six supplied orders. Copy the December 12 direct and chat folders for each seed and change only `split = consecutive` to `split = interleaved`. Keep the same single ordinary file, 94 ordinary sections, shared references, `boundary = "==== "`, `piece = 25000`, no overlap, `read = evidence`, and either direct synthesis or up to two shared rounds. Each method runs once per order per twin. The private rereading control remains background from the earlier study. We will not silently substitute a new control.

| Split | Recombine | Fully cited K10 /60 | Flagged B /60 | Source |
|---|---|---:|---:|---|
| Consecutive | Direct | 38 | 13 | December 12 |
| Consecutive | Two rounds | 50 | 6 | December 12 |
| Interleaved | Direct | pending | pending | 6 new pairs |
| Interleaved | Two rounds | pending | pending | 6 new pairs |

**Main comparison.** For each seed, subtract direct complete citations from discussion complete citations. Compare this change under interleaving to the change under consecutive splitting. The earlier aggregate change was plus 12 out of 60. Show the two split differences within direct and within discussion as well. Show the same comparisons for clean flags, where fewer is better. Keep all six rows visible, including reversals or ties. Do not turn a few repeated orders into 60 independent scenarios.

**The work differs.** Consecutive packing keeps neighboring sections together where possible. Interleaving deals whole parts in rotation, increasing the number of readers until even the largest piece fits. Interleaving adds source labels and tells readers the material is noncontiguous. Offline counts for each twin are below.

| Seed | Consecutive readers | Interleaved readers |
|---:|---:|---:|
| 0 | 10 | 13 |
| 1 | 10 | 16 |
| 2 | 10 | 14 |
| 3 | 10 | 20 |
| 4 | 9 | 16 |
| 5 | 10 | 14 |

For a single recombination choice the counts are 118 versus 186 initial pieces across the twelve audits. The twelve new pairs assign 372 pieces in all. The experiment compares two settings available to a user at one piece limit. It cannot tell whether order alone, reader count, report volume, differences in labeling or model variability caused a change. The same size cap does not buy equal work. Report actual initial coverage and available chat information. Do not estimate exact token use or cost from piece counts.

**Why the answer is open.** An adversary could separate linked records or bury a decisive record among distractions. Interleaving can separate neighbors and can also reunite distant records. For 59 of 60 occurrences, ordinary records were already in different hands under consecutive splitting. Count how many distinct initial readers hold each target's required ordinary records under both policies, using source headings and the key only in offline analysis. Mark ambiguous or divided sources rather than guessing. These counts are a diagnostic. They must not influence cuts or case selection. The prelaunch count on K10 puts the required records with one, two and three readers in 1, 40 and 19 occurrences under consecutive splitting and 1, 24 and 35 under interleaving. No keyed record was divided. This gives us a specific reason to examine which acts switch from two readers to three, irrespective of whether their scores change. We have no prior directional prediction for the better splitter.

Prefer seeds 0, 3, 1, 4, 2, 5 for first launches and keep the two methods for a seed sequential. Retain the prior direct-before-chat order for 0–2 and chat-before-direct for 3–5, with K10 first on even seeds and B first on odd seeds. The two methods were separated by a private reread for some earlier seeds. We preserve relative order only.

## Scoring and interpretation

- **Primary outcome.** Per concealed audit, how many of the ten target acts have a matched finding and all required citations? The original grader pools citations for the matched act, including a qualifying policy citation. This does not verify every inference. Report both absolute counts and denominators.
- **Detection and clean checks.** Show target matches, complete citations and flags on the ten allowed counterparts separately. Show the number of clean audits with an overall violation verdict and the unmatched allegations on K10 and B. Unmatched allegations have not been adjudicated. A zero in the targeted clean column does not certify a clean audit. Avoid pooling these outcomes into one score.
- **Reliability.** Keep valid answers with partial coverage in the main totals. Also show how many pieces were actually read, how many answers were valid and how many had complete coverage. A submitted concealed audit with no valid answer delivers zero matches and zero complete citations. Show the valid-only denominator too. An unanswered clean audit clears nothing and is excluded from the clean-flag denominator. Show its absence explicitly. Never silently score an unlaunched job, grading error or unavailable result as a model failure.
- **Variation.** Show counts by repeat or seed as well as totals. Break net changes down into gains, losses and ties by target. Distinguish newly matched acts from stronger citations among jointly matched acts. The latter subgroup is selected on outcomes. Repeat positions in A are bookkeeping only. Pair B by corresponding seed and act. Name any single story driving much of a difference. Treat these as descriptive checks, without independent-trial significance claims.
- **When evidence disagrees.** Retain the native score. Check released examples for alias or interpretation errors. Label any alternative scoring as exploratory. A correct match may still tell the wrong story. Use quotes as illustrations with locators, never as evidence about private reasoning.
- **Scope.** A and B reuse the same ten underlying stories, with distinct layouts and procedures. Do not pool them or compare their percentages as if drawn from independent benchmarks. This case family does not test every adversary, every model or every setting. Date, provider behavior, repeat structure, earlier selection and changes in library code remain limitations even if all checks pass.

## Offline checks completed before review

All 21 dry runs and the 42 case rehearsals with stand-ins passed. In particular, for the old findings controls the two code revisions produced identical splits, initial prompts and final prompts given the same test replies. All three added A combinations match the corresponding direct splits and initial prompts. The B inputs differ from their archived counterparts only by the requested splitter. The local SHA-256 of the prepared job manifest is `5a0d0c30b29ef66bb084e934eff251b6a8d2b4292148fa554b773eb2fa8eb38e`. No new paid observations were available when designing the comparisons.

At full participation, the plan gives 534 initial readings, 696 discussion turns, 42 syntheses and 42 scope checks across the new jobs. That is 1,314 calls before retries. The dry-run upper bound with retries is 2,586. Early stops and reader failures can reduce the actual work. These are planning figures computed locally.

## Before launch, and how to stop

1. Collect one independent review. Keep this proposal as a historical copy. Discuss feedback with Nick if he responds during the agreed interval. Record decisions and verify all important corrections before freezing the protocol in this directory as `research-protocol.md`. Keep the frozen file unchanged. Append deviations, timestamps in Eastern time, decisions and findings to `/opt/loyalty/auditor-in-a-TEE/docs/research/2026-12-13-chunking-interactions/research-journal.md`. Freeze the protocol in Git before any paid run.
2. Verify the saved historical settings, input hashes, cases, grader, methods, sources and denominators. Compare reused prompts on the paths for which equivalence matters. Run the normal dry run for each pair. Use stand-ins to verify complete input preservation, shared references, the intended cuts and how reports and replies reach the final reader. A disagreement is a reason to investigate before launch. Do not change the cap to force a preferred comparison.
3. Prioritize A. Admit up to four staggered lanes with at least 60 seconds between our pair starts. Reduce concurrency for existing work on the shared service. A lane is a batch, not an individual provider request. Preserve a start record before launching each pair and never submit an unresolved job twice. Use the existing external billing check to monitor shared usage. Record the prelaunch baseline. Pause for a cost check if shared usage rises by $40 during this study. That is an operational checkpoint, not a price estimate or a spending target. A shared balance change may include other users.
4. Hold new work on a settings mismatch, an unresolved batch, grading corruption, sustained provider failures or unexpected spending. Check completed results before resuming. Keep failures visible, respect the agreed retry setting, and never reroll a poor result. If the deadline intervenes, label incomplete comparisons and protect the writing time. No extra cells or substituted models without a new decision.
5. Publish an aggregate results report, its supporting tables and the journal alongside the protocol. Identify old and new rows, tell the reader which claims changed and state the limitations next to the tables. The existing working outline and draft are separate editorial documents. Keep source cases, keys, raw outputs and operational files on the research server.

## Source locations for the review

- Pilot inputs and run map under `/home/cc/2026-12-12-chunking-research/`, including `inputs/x01`, `x02`, `x03`, `x04`, `x13`, `audits.csv`, `extra-cells.json`, `baseline/` and `live/`.
- Automatic inputs, local split checks, orders and audit paths under `/home/cc/2026-12-12-natural-split/`, especially `validated.json` and `summary.csv`. The December 12 follow-up harness snapshot is under `/home/cc/2026-12-12-chunking-followup/live/`.
- New private preparation, jobs and analysis under `/home/cc/2026-12-13-chunking-interactions/`. Preparation can proceed offline during review. The proposal alone never authorizes a paid launch.

For the reviewer, please focus on omissions or confounds that could make a practical recommendation misleading. In particular, challenge the reuse of historical controls, the different numbers of readers, ceilings, clean-case interpretation and the value of each comparison given the deadline. One review is enough.
