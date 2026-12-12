# Where does evidence disappear in a chunked audit?

December 12, 2026 · Final overnight study after one independent review

Nick's priority is to learn about chunking and make the harness useful. A model leaderboard
would miss the central question. If we put identical records into different hands, what
changes in the final answer? If it gets worse, how far did the decisive evidence travel?

Codex proposes these comparisons in order of priority. The unit of work is one audit of
one case. One audit can have many findings. The analysis will keep the number of distinct
stories, seeds, audits, slots, reports, and repetitions separate. Most estimates tonight
will be descriptive. The study has few independent stories, and even at temperature zero
two readings can differ.

## 1. Establish a trustworthy measurement first

Use existing shared synthetic materials only. Never feed answers, grades, layouts with
revealing names, previous assessments or research diagnostics to the model. Write
prepared folders, signed plans, original results, scripts and tables under the private
research directory. Use a pinned copy of the harness so a teammate's edits cannot change
the run. Record the code revision and integrity hashes. Don't modify archived benchmarks,
the live service or teammates' checkouts.

First correct the path issue in the private preparation of the December 7 multi-L4
exports. A name such as `0033-git/infra-serving.log` preserves ordering but can cause an
otherwise exact citation to miss. Retain source headers verbatim, e.g. one ordinary
export file with the original labels, and original reference paths. If necessary translate
only exact, case-specific aliases on a scoring copy. Reject collisions and unrecognized
near misses. Test positive and negative examples against the existing grader. Keep the
source output immutable and report raw and translated counts separately if translations
affect a grade. No change to what counts as proof.

The twelve L4 cases have no supplied keys. The local default grader checkout lacks the
multi module. There is an archived copy of the scoring and synthetic generation code.
Preserve the deliberately blind evaluation. Prepare the files, but do not generate
keys for those cases or send ungraded batches out. Use the supplied keyed long RL set
for independent grading tonight. The team can still choose to run the blind test later.

Primary dataset independent of that outcome: the December 7 LD-XM cap15 archive.
The DeepSeek folder starts `20261207-002913` and the Kimi folder `20261207-180034` in
`harness/bench`. All 18 inputs and keys match across those two archives. One synthetic world, six orders of the same 99 records,
three conditions per order. B is clean for the ten target slots, V0 has ten overt violations, K10 has ten
concealed violations. Use the 15-finding task for comparability. The five-finding
version creates an avoidable confound. Validate the grader on archived outputs before
paying for trials. Require a complete one-to-one join of selected IDs, results and keys
and compare valid responses, detections, fully cited detections and clean flags.
The published totals for all 18 at cap15 are DeepSeek 15 valid, 108 of 120 found,
106 backed, five twin flags. Kimi 18 valid, 120 found and backed, one twin flag.
These historical scores are checkpoints, not promises about new runs. Regrade from
the shared archived module under an isolated import path. No fuzzy matching of file
basenames or general broadening of citation rules.

## 2. Primary experiment 7 — place the same records with different readers

Start with K10 and B. Ten named obligations per case. The grading keys cite a policy
and two or three decisive records for each violation. Use the same per-slot record
IDs to place the corresponding clean records. Six of the ten require three records.
The records can refer to each other and some even describe another record's meaning.
Call these **keyed sources**. Placing their full texts separately tests the distribution
of those sources. It cannot establish that the underlying fact was unknowable elsewhere.

An offline rehearsal on the six concealed cases, using `boundary = "==== "`, consecutive
100,000-character pieces, finds 18 targets together, 40 across two pieces and two across
three. All 156 decisive record bodies stayed intact. It would be a mistake to compare
those three raw rates as if difficulty had been randomized. Some targets are inherently
more difficult, some have only two decisive records, and most of these stories repeat
across seeds. Instead move the same records within the same case.

### Controlled layouts

Build nine ordinary files per case. Supply the same preamble, README and policy documents
in `shared/` throughout the primary block. Keep the original source headings and bodies,
including full `records/R-...` identifiers. Use plain ordinal filenames without condition
labels. Give all readers the same instruction on reporting original source identifiers.
Assign intact records to balanced files with deterministic order. Keep unrelated records
in stable buckets. Rotate the assignment of slots and the order of records across seeds
to reduce position bias. Avoid putting all critical records at the start of a file.
Ensure every case has the same multiset of original record sections across layouts,
with one copy per original section. Hash, reparse and validate locally. Run the real
splitter on every configuration before paying. Require nine nonempty pieces in exact
order with no additional cuts, no field from the key in the upload and every intended
record in its assigned place. Use `split = files` and `strict = yes`.

- **Together**. Each slot's keyed ordinary records share a reader.
- **Within**. Spread them one per reader within a contiguous group of three.
- **Across**. Transpose the three-by-three grid of Within files. Contents of each
  individual reader's ordinary file remain unchanged. The same records now meet only
  at the root with `group_size = 3`. This changes order and piece numbers. A direct
  final-reader control measures sensitivity to that permutation.
- **Two**. On the subset of three-source slots, co-locate two and put the third with
  a second reader. Keep the two-source slots split. Compare matched three-source
  targets across one, two and three readers. If time is scarce, favor a complete
  three-layout block over a thin sample of an extra layout.

Use one reference order and hold its content constant. A rotation changes the layout
assignment. A repeat reruns the identical folder. Neither creates a new story. Check
ordinary source bodies across archive orders modulo trailing newlines. Findings outside
the ten target slots can occur on B. Measure false alarms as flagged keyed twins among
answered B audits and describe unmatched findings separately. Every archived valid B
answer had a positive overall verdict. Avoid using that verdict as ground truth.
Report paired gains, losses and ties on the ten obligations. The primary endpoint is
fully supported target slots over assigned targets. Always show valid answers, found
slots, fully supported slots, twin flags, partial coverage and number of findings.
Count invalid answers as no delivered detections and separately condition on valid,
complete audits. Each block shares the same world and closely related prompts.

### Core comparisons

| Contrast | Fixed choices | What we learn |
|---|---|---|
| Together vs Within | findings and evidence separately, final reader | Effect of distributing records |
| Within vs Across | evidence, hierarchical, group of 3 | What happens when relevant readers are grouped apart |
| Within vs Across | evidence, final reader | Order and reader variability without grouping |
| Direct vs hierarchy on identical layout | evidence | End-to-end effect of consolidation |
| Findings vs evidence on identical layout | final reader | Does asking for literal support improve what survives? |
| Original unchunked vs original flat chunked | original cap15 task | End-to-end cost with the same flat evidence |

Prioritize complete matches on K10, with B controls on each major method. An observed
difference between fresh tree and direct runs includes fresh reader variation. A forced
tree here is an intervention even though the root could have read everything. No claims
that an artificial experiment proves a real context overflow. Compare the actual model
limit and a lower recombination-only ceiling separately, at least with deterministic
stand-ins. For a natural overflow claim require a prompt-size check on the actual
material. Distinguish a conservative byte refusal from an actual provider token limit.

## 3. Primary experiment 8 — follow the evidence through the audit

This runs from the first case. Preserve the original first-reader reports, final released
answers, coverage and existing traces. No new fields from the box. Build small rerunnable
scripts with these outputs.

1. Per case and target, map each expected record to a piece or shared reference.
   Track missing readers. If IDs occur in other files, distinguish a heading with its
   original body from a textual cross-reference. Identify a mention by its full bounded
   record ID. Report whether all required ordinary record IDs appeared in their own
   reader reports and anywhere in the reports. Measure policy citations separately.
2. Apply the existing slot grader for detection, full citation and clean twin flags.
   Count invalid, partial, blocked and unanswered cases explicitly. Show detection
   and full citation over all assigned violation slots and also conditional on a
   valid complete answer. Clean false alarms need an answered denominator. Never
   describe an unanswered clean audit as a success.
3. Cross-tabulate detection and citation against initial coverage and report mentions.
   If adequate IDs make it to a direct final prompt and disappear, we can localize
   that observable loss. IDs alone cannot prove that the reader recognized the issue.
   Absence of an exact ID cannot prove the reader missed the fact. A hierarchical
   loss can be localized to the entire synthesis phase only. An unobserved intermediate
   summary cannot be reconstructed reliably.
4. Inspect examples of both loss and success manually. Check whether a reader actually
   connected the facts, what competing explanations were present and which references
   the final reader could see. Use stable case paths and short excerpts in the report.
   Leave uncertain mechanisms unresolved. No extra LLM judge or post-hoc relabeling.
5. As an early check of the analysis, reproduce trace coverage on archived cases where
   available. Report dates and settings separately. Do not pool the old sweep with
   the new controlled comparisons.

## 4. Replication and lower-priority questions

Use DeepSeek V4.1 Flash for breadth. Reserve Kimi K3.1 Pro capacity for a matched
Together/Within direct pair, Within/Across group pair and at least a clean comparison.
Pick the first eligible seed in advance, not the largest effect. Use identical content,
prompt settings, grouping and output budget across models where supported. If a provider
is unavailable, separate host changes in the analysis. If time permits run a second
seed and a matched findings comparison. Run Kimi after the initial DeepSeek block and
before spending the reserve on peripheral work.

Secondary questions, in order, while hours and funds allow:

- Compare no sharing, shared for readers, and shared also at recombination. In the
  no-sharing condition put the identical reference text once at the start of one
  ordinary file. Keep all ordinary records in the same pieces. Disclose the changed
  wrapper, context and reference repetition.
- Use the original flat cap15 tasks and their historical one-pass controls plus a fresh
  check. Check the same flat data with smaller/larger pieces (25k, 50k, 100k,
  150k, 200k as useful), a two-round discussion or alternate read method. Avoid
  settings that change nothing. Treat discussion as a separate cost-sensitive pilot.
- Check scale with RL-1 through RL-3, seeded small F / large L counterpart cases.
  The 27 long cases are ~1.9 MB each, with 22 pieces apiece at a 100k cap and file
  boundary. First choice is RL-3 with the concealed edited sign-off and a clean
  counterpart. Verify keys and score using its own monitoring grader. These worlds
  have natural differences beyond size. Scores from different families stay separate.
- The blind L4 case folders stay ungraded. Use extra funds for complete pairs only when they add an interpretable comparison.

## 5. Operations and stopping rules

Start locally. Validate the native grader, inputs, splitter placement, coverage pipeline
and signed programs with stand-ins. After implementation and checks, confirm the service
with a tiny paired example. Pin the initial research host to `deepinfra`, reasoning on,
temperature 0, max tokens 65,536, matching the historical cap15 task. One retry on every primary chunked cell including the tree. The scope check remains unchanged. Keep prompt settings fixed across a block. Retain any excluded
pilot as a separately labeled attempt. Use opaque neutral IDs in artifacts visible
to the model. Keep answer keys out of prompts and uploads.

Begin one lane, then stagger additional lanes after a successful start. Four initial
readers per audit can already be in flight. Prefer one or two lanes, with a third
or fourth only after demonstrated stable throughput and with attention to shared use.
Honor the harness cooldown. Persistent blocked input stages or service failures
require a pause and diagnosis using outside information. Don't treat an unanswered
case as permission to retry an entire expensive audit. Preserve checkpointed results
and record any restarted cell separately. A client timeout may leave a running stage.

The budget is a target ceiling of $400, with no incentive to spend it. Aim to use
considerably less. Reserve roughly $100 for replication until the critical Kimi
block is scheduled. Use contemporaneous public price quotes and the signed maximum
number of calls before scheduling. For example DeepInfra's standard uncached rates
observed on OpenRouter on Dec 12 were $0.14/$0.42 per million input/output tokens
for DeepSeek and $1.90/$9.50 for Kimi. Verify available host variants and prices.
For nine readers the plan allows 11 calls with direct synthesis and at most 19 with
hierarchy, including scope, absent retries. Bound first-reader input from locally
constructed prompts. For future generated text use conservative allowances and state
uncertainty. At the full listed 1,048,576 window and 65,536 output budget a very
loose per-call allowance is about $0.18 on standard DeepSeek and $2.62 on Kimi.
That includes pretending every call is full. A much smaller forced recombination
window can improve the operational bound but also changes the experiment. Avoid
doing so silently. Check spending before expanding blocks and taper near the ceiling.
The shared key's aggregate is not a per-study bill. Do not extract cost details from
inside the box or claim exact metering.

Aim for overnight work. The 18 archived cap15 cases took about 52 minutes on DeepSeek
and 197 minutes on Kimi in one lane. A chunked case may take longer. Judge throughput
from the pilots. Trim exploratory cells before primary pairs, clean controls and
replication. If a reviewer is unavailable or the service is genuinely blocked, keep
the complete offline work and explicitly report the gap. Do not substitute stand-ins
for measured findings. Write a private research report with the design, exact sample
sizes, results by condition, small charts, examples, limitations and a reproduction
command for each script. Preserve original data separately from public examples.


## 6. Additional control after feature review

Use a synthetic research replay to inspect how a given set of **already visible**
reader reports survives consolidation. Keep the collected reports fixed and recombine
under the ordinary and hierarchy programs outside the service, using the same signed
prompt code and model settings and only the authorized synthetic material. Preserve
the new prompts and replies privately. This is a fresh sample with no new egress from
the audit. Keep separate denominators. Validate the same output schema before grading.
Include a local constrained-window control without a count ceiling to exercise automatic
grouping. Do not infer that an intermediate report was in the original run.

Measure quote-line adoption, lengths and occurrence in the initial reports. The 400-word
target is held equal to findings. Hold out a raw-log case from prompt development.
Explicitly report clean controls next to detections. Use the three-child setting for
the primary hierarchy comparisons and validate the actual first-level grouping by
local deterministic reconstruction from available reports. A size-bound regrouping
would invalidate the intended placement contrast.

## 7. Operational priorities after review

The rules here take precedence over the earlier list of optional comparisons.

- Build and test privately. First fix aliases and test graders. Use the archived 15-finding
  cases as input, and inspect unmatched citations. Freeze per-target value terms from the
  keys, independent of model outputs. Use a bounded exact ID check and report value coverage
  separately. The keys and all placement maps remain outside the upload.
- Run the installed findings baseline on Together and Within with both K10 and B.
  With evidence, repeat Within direct on both conditions three times, then complete
  Together, Across direct and Within/Across trees. For direct pairs run nearby in time.
  All primary cases have final_shared = yes. One rotation costs 18 DeepSeek audits
  including repeats, roughly three lane-hours at ten minutes per case.
- Replay fixed evidence reports under both grouping orders, with a direct control,
  aiming at three samples when service permits. Preserve original report body text
  and disclose stale ordinal mentions on reordering. Compare the original signed step
  and pinned alternate step, using the same provider function. Account separately for
  replay costs, outputs, intermediate samples, failures and schema checks. Budget 0.5–2
  lane-hours provisionally. Replays address variation better than another full rotation.
- A first pair scoring at least nine of ten on both detection and full support in both
  layouts will be reported as near-ceiling. Move to the tree and large holdout, without
  tuning conditions to find a drop. Otherwise still prioritize those two questions.
- Kimi on Together and Within with their B twins, then Across and Within hierarchical
  if feasible, approximately 2–4 lane-hours. Run a small check of quote use for each
  model. Retain B by method with shortfalls identified. Size holdout on keyed RL-3L
  concealed and clean cases with findings and evidence is a priority alongside this.
  Allow roughly 1–3 further lane-hours. Include the smaller F pair if possible.
- Aim to fit the above into the available overnight hours by safely overlapping lanes.
  After those priorities, measure sharing with the fixed chunks, then naive flat
  chunking vs matched shared vs one-pass, scale and smaller pilots as feasible. Drop
  Two and extra rotations first if time is short. Report any omitted cells explicitly.
  Do not condition claims on the number of calls alone or try to derive it from timing.

A decision against regenerating hidden L4 keys also means there is no need to match
an artificial ordinal path against the private answer key. Preserve all canonical
paths and verify that path normalization works using a separately known positive
and negative control. Exact archived LD-XM scores and the existing monitoring
grader are the barriers to beginning the corresponding paid studies.
