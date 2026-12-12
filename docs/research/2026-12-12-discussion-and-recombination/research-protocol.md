# When does a conversation recover lost evidence?

**Research protocol · December 12, 2026 · SPAR auditor harness**

Freeze this file at its first published revision, before the first paid call for this study.
**Append changes, observations and decisions to the [research journal](research-journal.md).**
The working journal on the server is
`/opt/loyalty/auditor-in-a-TEE/docs/research/2026-12-12-discussion-and-recombination/research-journal.md`.
If the repository moves, use the relative link. Keep the original protocol intact even if a
prediction is wrong, a benchmark fails or we decide to change direction. Write a dated
amendment in the journal before running a changed design. A materially new experiment
can have its own protocol. This is an internal plan, with the earlier pilot already known.

## The question behind this study

Suppose one auditor reads a request to use a model in production. Another reads the approval
record. Neither sees the combination. If both write accurate summaries, a final reviewer
might reconstruct what happened. But neither auditor knows which tiny detail in their
own file the other one will need. If the second auditor omits the timestamp, for example,
the final reviewer may know both events happened without knowing which came first.

There are at least three places to intervene. Put related events together before reading.
Give everyone the policy and other reference documents. Or allow a reader to reopen its
own file after seeing what others found. This study concentrates on that last intervention.
Can seeing someone else's report help a reader find a fact that went unmentioned on its
first pass? Can a reader answer a direct question? Or does another opportunity to look,
even in isolation, produce most of the benefit?

This distinction matters to an author choosing how to run a large audit. A second local
reading is relatively simple. A conversation requires every participating reader to process
everyone else's reports and an increasingly long transcript. A short discussion may be a
good trade when ten people hold complementary evidence. The same design at sixty-five
readers may be an expensive way to circulate irrelevant observations.

The practical goal is to give the December 14 PDF and the team's later write-up a defensible
account of **what the harness does, how to tell whether it helped, and how it failed**.
A negative result that rules out a tempting design is useful. A higher raw score with no
explanation of what actually reached the final reader is less useful.

## What we knew when choosing these comparisons

The [overnight study](../2026-12-11-overnight-chunking/results-report.md) used the same
ten concealed acts and ten permitted counterparts three times. With the policy shared and
related evidence separated, a direct synthesis matched 28 of 30 concealed target occurrences
and supplied all required citations for 19. Two discussion rounds also matched 28 but fully
cited 28. The flagged clean acts went from six to three out of 30. Putting each act's
required records in one reader's hands yielded 30 complete citations without discussion.
That last placement used the key, making it an informative upper reference and impractical
as a deployment strategy.

The pilot's five absent ordinary record IDs all reappeared in discussion, four in its first
round and one in its second. Three of the five observations concerned the same lineage
record. It would be very easy to tell an overconfident story about five independent rescues.
The traces support a narrower observation. In each instance the reader holding that record
supplied the ID later and the final answer cited it. We do not know what an independent
second reading would have done.

The [review of the six chats](../2026-12-11-overnight-chunking/discussion-analysis.md)
identified explicit requests in 41 of 54 first-round messages and 40 of 53 final-round
messages. Some requests were answered elsewhere in that very round. Others concerned
background issues. The two missed target occurrences concerned the same alert-triage story,
which nobody directly asked about in those two audits. A reader can still be confused at the
end of a successful audit. Conversely, a quiet conversation can omit a crucial issue.

One striking approval example also warns against a simple timing explanation. A late request
could receive no answer in the next round, yet another reader had asked for that approval
earlier as well. In another trial a reader supplied the timestamp from the beginning. We need
to distinguish an unanswered question from a fact missing from the whole final prompt.

These observations determined the questions below. They are pilot results. Preserve them
separately from the new data and identify comparisons that reuse them.

## Data, units and common settings

- The small controlled study uses the first December 7 LD-XM cap15 export order.
  `case_81e28c067c` contains ten concealed violations (K10). `case_0a934f14ad`
  contains their ten permitted counterparts (B). The task permits 15 findings.
  Six targets require three ordinary records, four require two. Each also requires an
  appropriate policy citation. All 99 sections are accounted for in the overnight layout.
- Keep the original nine files, their order, the same shared block, audit agreement,
  output instructions, schema, reader wording and final reference access. Use
  `split = files`, `strict = yes`, `read = evidence`, one retry and the ordinary
  final reader or discussion as specified below. Test authors supply the cases. The
  harness supplies the readers. One case run once is one audit and has one final answer.
- A pair is one K10 and one B audit. Three pairs in an arm give three concealed answers
  and three clean answers. This yields 30 graded occurrences per condition, with ten
  underlying target stories. Pair by target and repetition index for descriptive changes.
  Identical indices across newly sampled audits do not imply identical reader reports.
  Preserve the per-audit distribution. Do not claim a sample of 30 independent worlds.
- The main model is DeepSeek V4.1 Flash on DeepInfra. Kimi K3.1 Pro on Wafer MXFP4 is
  the replication. Pin reasoning on, temperature zero and a 65,536-token completion limit
  for the research calls. Keep the standard scope step and schema check. Temperature zero
  did not make the pilot deterministic. Record any host or model change as a distinct block.
- Use the archived LD-XM scoring module that reproduced the two earlier cap15 archives.
  The raw-log family uses its own native monitoring grader. The grader, answer keys, placement
  maps, previous scores and filenames describing the expected outcome must stay out of
  model inputs. Only synthetic records are in scope. Do not reconstruct the withheld keys
  for the team's blind exports.
- The pinned source for ordinary runs is `1a9104bf2a96f4bdb4c155f28b0d8695e0a0567c`.
  The independent-reading control is an experimental plan variant in a separate copy.
  Retain its patch, dry runs and isolation checks. Do not change the deployed box or add
  signals to its output, errors, counters, timing or logs. Use only already available
  transparent-mode artifacts to analyze the audits.

## Round 1 · What does communication add?

### Experiment 1 · Separate effort from contact with peers

The main comparison is a new, independent opportunity to review the same sources versus
a review with access to peers' information. Match the number of opportunities and the
approximate 150-word allowance per extra turn. Record when a reader declines, fails or
cannot take a turn. Every condition uses a final synthesizer.

| Arm | Reader's extra access | Pairs on DeepSeek | What it can tell us |
|---|---|---:|---|
| Direct, x03 | None after initial reading | 3 existing | Starting point |
| Independent, one extra pass | Own report, own piece and references | 3 new | Benefit of another look |
| Shared, one round | All initial reports, own piece and references | 3 new | Benefit of seeing peers' reports |
| Independent, two extra passes | Own report and own prior additions only | 3 new | Control for two more reading opportunities |
| Discussion, two rounds, x13 and x27 | All reports, then the first round of messages | 3 existing | Ability to answer a preceding message |
| Discussion, four rounds | Same access with up to three rounds of replies | 3 new | Whether more exchanges are useful |

In one discussion round every reader sees the initial reports and can answer a question
already written there. The readers speak concurrently. They see messages from the same
round only in a subsequent round. The final reader receives every available message,
including the last round. In the independent conditions the final reader also receives all
the original reports and additions. Otherwise a difference in its access to the work
would be confused with a difference in how readers did that work.

**Primary contrast.** Compare one shared round with one independent pass on fully cited
K10 slots, alongside clean flags. It is a new-versus-new comparison controlling for the
opportunity to look again. The shared prompts contain more information and are longer.
We are matching reading opportunities, not exact compute or prompt length.

Compare two shared rounds with two independent passes next. As a diagnostic, compare
the change from one to two shared turns with the change from one to two isolated turns.
The two-round discussion arm is historical and helped motivate this study. Flag possible
time, provider and selection effects. A reader can supply a fact on a second turn simply
because it looked again. Claim evidence of a particular exchange only after checking the
first message, the later response, the underlying record and the final answer.

**Prediction.** Extra reading alone will recover some citations. Shared access should
help most on facts whose importance is apparent only in another file. If isolated reading
does equally well, recommend the simpler approach on this workload and investigate
whether the extra messages mostly repeat information.

### Experiment 2 · Stop the same conversation at different points

Fresh end-to-end runs change which details the initial readers notice. To isolate what
the final reader can use, freeze all six original DeepSeek transcripts from x13 and x27.
For each, make three inputs for a new synthesis.

1. Preserve only the original marked reports and the references.
2. Add the first round verbatim, including any silent or missing turns.
3. Add the whole two-round discussion.

The first version uses the direct final-reader wording. The others use the ordinary
discussion rendering without reporting the future stopping outcome. Reuse the same
evidence bytes, reader reports, source order, settings, final answer instructions,
validator and scorer. Check that a truncated prompt cannot include future messages.
Run **three new syntheses per transcript per version**, rotating presentation order.
Six transcripts times three stopping points times three samples gives 54 expected
syntheses. Score all three stops afresh. Keep the six historical final answers separate.

This is an offline reconstruction with fresh paid synthesis on already visible synthetic
material. It adds no output from an audit. The service does not release a new trace.
Preserve private prompt digests, original source links, fresh replies and validation
outcomes. Treat samples from one transcript as a cluster. Report the spread within a
stop as well as differences between stops. Check whether four first-round ID recoveries
and one second-round recovery coincide with improved citation credit. Look for cases
where a new message worsened an answer or a complete prompt still lost a citation.
This tests the effect of appending a whole round. It cannot prove which exact sentence
caused a particular verdict.

**Prediction.** More of the useful citation gain will appear at the first stop than
the second. If outcomes vary as much between samples of an identical prompt as between
stops, make that variability a headline limitation.

### Experiment 3 · When should readers stop?

Reuse experiment 1 for the zero, one, two and four round comparison. Measure the actual
rounds reached and the reason for stopping. An upper bound is not a guarantee that all
readers contributed. For each round, count newly mentioned required record IDs, messages
with concrete requests, replies supplying checkable evidence and information that was
available elsewhere by the end of that same round. Distinguish an open suspicion from an
explicit request. Use the pilot's coding rules on a comparable subset and state its size.

Check both sides of the trade. Extra turns can recover a detail, introduce a false
allegation or persuade a group to repeat a mistaken inference. Examine fully cited
findings, clean alarms and coverage together. A longer transcript or many outstanding
questions is insufficient evidence to recommend more discussion.

**Prediction.** Diminishing returns after the first two rounds. Consider eight rounds only
after reviewing four-round results and recording a reason in the journal, such as a
specific unresolved factual question with an identifiable reader who can answer it.
No automatic escalation to longer discussions.

## Round 2 · Does the pattern travel?

### Experiment 4 · Kimi replication

Start this lane early because Kimi took longer per audit in the pilot. Use the identical
nine-reader cases. Collect three new two-round pairs and two more direct pairs, keeping
the first existing direct pair identifiable. Also run a one-round pair, a matched
independent one-pass review pair and a direct findings pair as exploratory controls.
These make eight new pairs. The comparison of interest is the change within Kimi, then
its direction relative to the change within DeepSeek. Different hosts and ceilings
complicate any between-model comparison.

Kimi already fully cited nine of ten on its first direct split. A ceiling leaves little
room to improve. A drop, a new clean alarm or an unchanged result is as informative as a
gain. Report the small sample, especially for the one-pair controls. Defer a complete
repetition of the older parameter sweep until there is a specific unanswered question.

### Experiment 5 · Twenty-two and sixty-five readers

Use both seed-zero RL-3L pairs from the earlier study. The 22-piece pair is about
962,000 tokens per export, close enough to the window that one-pass answers were possible.
The expanded pair was generated by multiplying routine session traffic by four. Each
export alone exceeds 3.17 million tokens on the published DeepSeek tokenizer. The
pinned DeepSeek window is 1,048,576. This second pair genuinely requires partitioning.

Compare the existing evidence/direct answers (r02 and r08) with fresh two-round
discussion on the identical positive and clean exports. Keep consecutive 100,000-character
pieces, original section boundaries, shared references, the same instructions and native
grader. Preserve the native sign-off allegation, the five distinct evidence groups,
the overall verdict on B, any insufficient-evidence answer, partial coverage and missing
turns. Check specifically whether a reader recovers the missing registry citation.
In the pilot the reader responsible for that record had completed even in the
65-reader case. The known coverage shortfall alone could not account for the loss.

Sixty-five participants can produce up to 130 discussion turns in two rounds before
retries. Every participant may see the combined reports, then the preceding messages.
The amount of repeated text can grow roughly with the square of the reader count. A
full transcript, missing turns, lost coverage, additional false positives or an unusable
answer are informative outcomes. Do not silently shrink the input or remove a hard case.

**Prediction.** Larger conversations will have more difficulty selecting the relevant
links. The comparisons within each size are strongest. The datasets differ in traffic
as well as reader count and the nine-reader case uses another rubric entirely. Never
combine these as points on a single causal scaling curve.

### Experiment 6 · Transfer beyond the original stories

After the primary large comparison, test the distinct RL-1L and RL-2L scenarios, starting
with seed zero, concealed violation and matched clean version. Use direct evidence reading
and two-round discussion per pair. Verify native key alignment and positive and negative
grading controls before launch. If a family fails validation, record it as a blocked
comparison and retain the other results. Use only labels and facts supplied for those
cases. Record each scenario separately. These add scenarios, without establishing
population-level independence. New seeds or a different generator can follow if they
supply meaningfully different events. A new order of old records is not a new story.

## Measurement and interpretation

1. Reconcile each selected case, condition and repeat with one result and its key.
   Preserve the submitted parameters, a hash of the case folder, model, provider, source
   revision, released output and any failures. Keep private run artifacts off GitHub.
2. In LD-XM, the primary endpoint is targets with every required citation credited
   by the original grader divided by all assigned concealed targets. A matched finding
   without the full citation chain counts as found only. The grader can match the right
   act for the wrong allegation. Manually inspect successes and failures, especially
   alert triage, rather than treating a match as proof of understanding.
3. Report clean acts flagged over answered clean slots. Also show answered versus
   assigned audits, incomplete answers and unmatched findings. Give an unanswered K10
   audit zero delivered detections in the assigned denominator, then show complete
   valid cases separately. Never treat an unanswered clean trial as cleared.
   The raw-log grader instead judges the clean case's overall verdict.
4. Show counts per repeat, gained and lost target slots and ties, with the full
   denominators. Keep actual service audits, replay samples, historical baselines and
   experiments added after looking at results in distinct tables. Avoid significance
   claims from repeated correlated observations.
5. For a concrete example, start with the underlying source, identify the reader
   who received it, locate the first relevant mention or request, check subsequent
   replies and follow the citation into the answer. Record negative evidence such as
   an unanswered request for a fact already supplied elsewhere. A literal quote match
   does not verify a count, an attribution or an inference. Never infer a model's private
   thoughts from the words it returned.

## Operations, cost and handoff

The work runs on the server in `/home/cc/2026-12-12-chunking-followup/`. Its sibling
`/home/cc/2026-12-12-chunking-research/` holds the original evidence, control results,
replay sources and scoring checks. Keep these separate. Preserve the isolated harness
even if the main checkout changes. See the journal for actual launch details.

Use staggered lanes. Start Kimi, then the small DeepSeek comparisons, then the large
cases, then the single-synthesis replay lane. A lane may already issue four reader
requests in parallel. Preserve cooldowns and investigate repeated provider errors.
Do not automatically rerun an entire batch after an ambiguous timeout. Validate the
preflight, stand-ins and scoring paths before spending on the corresponding arm.

The target is on the order of a few hundred dollars in total including the previous
night's roughly $30. Spend less if possible. Use the outside shared-key aggregate and
pause new work near $270 for review of outstanding jobs. This is a scheduling checkpoint.
Usage can include other people's requests and charges can arrive late. No per-audit
provider billing, internal service logs or new diagnostic fields are required.

Append dated checkpoints and deviations to the journal. Link to compact research
summaries and identify server-only artifacts by relative name. Use the [results
report](results-report.md) for the evolving synthesis. Capture a time-stamped snapshot
for Nick's editing window even if slower comparisons are pending. Mark every incomplete
cell as pending, blocked or partial. Deliver the complete results when available.

## Questions reserved for a subsequent protocol

Could an author group records by week, account or incident without seeing a key?
Could a targeted question recover a citation more cheaply than a broadcast round?
Would an extra answer-only turn reduce unfinished requests? Does hierarchical synthesis
work when the reports themselves exceed the final context? These are promising design
questions. We have held them back to avoid changing the method while measuring it.
Decide which deserves a separate test after seeing the first two rounds.
