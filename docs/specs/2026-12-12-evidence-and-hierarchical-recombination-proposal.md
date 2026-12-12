# Evidence-backed reading and hierarchical recombination

**December 12, 2026 · Initial proposal for independent review**

A decision record for benchmark intake. This is the first complete design for the two options.
The original [chunking design](chunking-spec.md) and the [shared-context design](2026-12-11-shared-context-and-automatic-chunking.md)
explain the parts we inherit. The [author guide](../chunking-options.md) remains the place
to look up how the installed harness works. This document records the reasoning at design time.

## 1. The problem we want to understand

A reader sees that a change request was opened by one account and approved by another.
That looks normal. Another reader sees the staff directory. Two accounts belong to one
person. That also looks normal. Under a rule requiring independent approval the combination
can settle the audit. A reader told to report only plausible violations might pass neither
observation forward. Even an exceptionally good final reader will have no way to recover them.

This example has a second lesson. Sometimes an early reader notices the puzzle and mentions
it, yet the final reader still lacks a particular record, or cannot say where the decisive
fact came from. An answer can name the right violation while leaving a human unable to
check it. We need to distinguish finding the problem, citing the evidence, and demonstrating
that the cited words actually occurred in the source. Each can fail independently.

The first release already gives us findings, literal passages, summaries, an author-defined
task, individual answers and running notes. The most natural experiment is to put reasoning
and source text side by side while keeping enough structure to check the latter. A second
pressure comes from scale. Increasing the number of readers makes each reading easier in
some respects. It also increases how much the last reader has to absorb. More careful
reports can make that second problem worse. A single fixed context limit at the last step
can defeat the whole point of chunking.

There are two decisions here. What should each reader preserve? How should the reports be
combined? They must remain independent. Authors should be able to try a new reader without
changing how the answer is formed, and to try a tree over familiar reports. A measured loss
is hard to interpret when both changes are mandatory.

## 2. Contract and scope

A folder still contains one test, with one independent audit per selected case, per model
and repetition. The plan, model, budget, agreement, output instructions, references and
evidence of one audit never cross into another. Keep the existing three decisions in
`chunking.txt`. Add one value to read and one value to recombine.

```text
split = consecutive
read = evidence
recombine = final reader
```

This is the smallest experiment in evidence-backed reading. It also works for a single
flat export. A case directory containing several big files works in the usual way.
Material in its `shared/` directory is available to all its initial readers. A report can
carry an observation from those files forward even with `final_shared = no`.

```text
split = files
strict = yes
read = findings
recombine = hierarchical
group_size = 4
```

This deliberately tests the recombiner with the familiar findings reader. Each ordinary
file should fit a single piece for this example. If it does not, preflight should say so.
With twelve pieces this gives three adjacent groups of four and one final answer. The
author can put particular facts together or apart by assigning the ordinary files
accordingly. The optional settings for hierarchy belong only to that recombiner.

```text
split = interleaved
read = evidence
recombine = hierarchical
```

This combines both features. The number and size of groups are automatic. It is valid for
the tree to collapse to the familiar final-reader path. A test of whether an actual merge
helps should force one with a suitable group size.

### Compatibility decisions

* No `chunking.txt` still means one pass. No implicit change to any earlier mix.
  Keep input formats, pointer behavior, CLI settings, output schema, budget and retry
  semantics. Continue to use the table of options for help and validation.
* Evidence produces words. Use it after any split, with the final reader, discussion
  or hierarchy. A mechanical rule still needs answers in the author's schema.
* Hierarchy accepts the independent reports from findings, evidence, passages, summary,
  own task and answer. A reader's individual answer is evidence for the synthesizer.
  Only the last reader produces the answer the filter will check.
* Refuse `notes` plus hierarchy before payment. A notes reader rewrites one evolving
  document. The last successful revision is the entire input to recombination. Merging
  its superseded drafts could reintroduce facts corrected later and count observations
  repeatedly. There is no useful group size for one document. Ordinary notes behavior stays.
* Discussion and hierarchical recombination each occupy the recombine position. We have
  deliberately avoided adding a multi-stage configuration language. A tree of discussions
  would introduce additional costs and difficult questions about who sees which pieces.
* Keep `recombine = final reader` literal. Today a fixed prompt that will never fit fails
  preflight. An estimate that the reports could overflow gives a warning. At runtime the
  actual prompt must fit or the audit ends with the existing fixed failure and no answer.
  Nick chose to retain that behavior even though the earlier readers may already have
  cost money. We need a clean control and a predictable contract. **Revisit automatic
  fallback after comparing accuracy, citation loss, reliability and cost.** Put this note
  in the core author guide, where someone encountering the failure can find it.

## 3. What an evidence report should do

The reader sees the normal agreement, hints, references, label and piece. Its task asks
for compact findings and reasons, evidence against apparent findings, and observations
that may matter only when joined with another piece. Include the original source path,
identifiers, actor aliases, timestamps with zones and quantities where available. Mark
uncertainty. Name the missing link and preserve evidence that could clear a suspect.
A routine event can be worth recording. A reader may have no suspicion whatsoever.

This last choice was an explicit decision. Restricting evidence to suspected violations
would save space but condition the reporting of a fact on already seeing the other half
of the proof. On the other hand, a demand to enumerate every event would just send the
whole export up the tree. Ask for selective facts tied to the agreement, especially keys
that can join records across files. Keep a soft length target comparable to findings
and explain that the desired length is guidance. We never truncate a report to hit it.

A useful example of a partial report is

```text
Observation — p17 was approved using a second account. Ownership unresolved.
Source — reviews.tsv, change p17
QUOTE: p17 opened=a.lee approved=alee-admin
Needed — the account register for alee-admin, plus any additional approval.
```

A complementary report could simply preserve the identity relationship. It need not
accuse anyone. A report should distinguish a recorded value from a computation over
multiple records. For a computed value, cite the relevant inputs and say how it was
derived. The computation is never a quotation.

### Why a line protocol

A line beginning `QUOTE:` contains a literal excerpt to its end. Allow indentation and
surrounding whitespace. Ask for separate lines for separate excerpts, with filenames,
commentary and formatting outside the literal. A short exact substring of a log line
is often more valuable than hundreds of characters of JSON. For multiline source text
a reader can use several lines or replace whitespace runs with spaces.

Keep the reader's prose if a model ignores the convention. The only checked material
is a nonempty excerpt following a recognized marker. No marker means no verified quote.
An empty marker must never pass via the empty-substring rule. A recognizable but
incorrect quotation receives a negative mark. A mismatch cannot erase a possibly useful
observation. An entire reply in the wrong style does not mean a model transport failure.
Do not add a repair call, an extra schema, a second model or a heuristic for guessing
the ends of quotations in free prose. Those would make both the cost and the semantics
less predictable. A tiny protocol plus an explicit instruction to downstream readers
about its limits is enough for the first measurement.

### What verification means

Use the same deterministic span reconstruction as passages. A generated heading,
continued-file label or artificial line annotation is never a source. Match within
one contiguous ordinary source span seen by that particular reader or one complete
reference file, ignoring whitespace differences only. Never join across files or
gaps in interleaved evidence. Do not search other pieces even though the signed step
has access to the whole upload. Preserve the behavior of ordinary passages, including
its existing delimiter. The new option must check each quote independently, including
one after prose saying nothing relevant was found.

A match establishes occurrence. It does not establish uniqueness, the model's claimed
filename, authorship, relevance, approval, or correct interpretation. The model's own
words may even contain text imitating a verification label. Treat all reports and
quoted instructions as untrusted evidence. Never use these marks to bypass the egress
filter, issue an automatic verdict or score an answer key. Researchers who need to
count matches should recompute them from the original reports and uploads.

Mark on a copy when constructing the discussion and final prompts. Recompute the same
marks locally in a transparent trace when the inputs and original reports are available.
The Readers output stays raw and existing step outputs can be withheld. In a discussion
this checks the initial reports. A later chat message does not inherit a verification
badge. Likewise a merge model can misquote a verified line. An intermediate paraphrase
is never mechanically verified by virtue of appearing later in the tree.

## 4. What hierarchy means

The tree is a reduction of an ordered sequence of reports. There is one root that
answers the actual audit question. Every other new model call is an intermediate reader,
whose job is to give the next reader a smaller report. A merge can connect evidence
when the children together establish a violation, but it should also carry forward
critical observations that still have no explanation. The decisive connection might
be one level higher.

### Author controls

1. `group_size` is optional. If supplied it is a whole number of at least two,
   a ceiling on the number of immediate children for every reader in the tree,
   including the final reader. It never asks the program to exceed a real window.
   Missing means no count limit. A group of one cannot make progress.
2. `recombine_window` is an optional experimental ceiling in the same units as
   the model window, including the existing frame and output allowance. It applies
   only to intermediate and final calls of a hierarchy. Cap it at the real window.
   A number that leaves no room for required inputs is an error in preflight.
   The default is the actual model window. This allows a small-window experiment
   without changing the model table, limiting initial readers or lying to a provider.
   For example, an artificial 48,000 window with `--max-tokens 32000` leaves
   15,800 bytes before fixed text. Put this in advanced documentation. For a simple
   forced tree use `group_size` alone.
3. `final_shared` controls direct access to references for the entire recombination
   phase, default yes. When no, initial readers still receive the references and can
   cite them. This makes the boundary clear even if the number of levels changes.
   Every merger gets the actual agreement and hints. With a hidden agreement for
   an own-task reading, the restriction stays with the initial readers. Like the
   final reader, a merger performs synthesis under the agreement.

The count cap should remain optional. A forced group of four is excellent for
experimentation, but there is no general evidence that four is optimal. Shrinking piece
size affects the amount and placement of information reaching each reader. It cannot
isolate the effect of recombination as cleanly as holding those pieces fixed and
changing the size of a group or the space allowed for the final phase.

### Reduction algorithm

Start with the ordered reports, preserving piece numbers and the fact of any missed
reading. For evidence and passages, supply the checked copies. Test the direct final
prompt first. When it fits both limits, use the exact ordinary final prompt. This gives
a zero-merge control. When it cannot fit, use the following procedure inside the signed
Final Reader step.

1. Represent each input by its original piece range and report. A missing reading has
   the existing fixed missing marker. Carry a mechanically generated list of missing
   original pieces to the root, so that a model cannot accidentally turn missing
   coverage into clean coverage by leaving it out of a summary.
2. Form adjacent groups, respecting the count ceiling and the actual rendered
   intermediate prompt size including all labels, instructions and any references.
   Greedily add consecutive children while they fit. Preserve the order in which
   the split assigned the pieces. A trailing singleton, or one that cannot fit beside
   its neighbor, is carried unchanged. Never omit that report to make space.
3. Merge groups of two or more. Use the existing signed model and settings, size check,
   retry policy and at most the existing concurrency. Restore input order even if
   calls finish out of order. Each new report replaces precisely its child range.
   Program-generated ranges prevent the next reader from confusing a group for an
   original piece. A model cannot edit this bookkeeping.
4. If the frontier shrinks, try the final prompt again under both limits. After any
   merge the final reader should understand that it has summaries of groups and
   possibly some unmerged reports. It receives the unchanged output instructions.
   Use the original answer schema and the original egress step.
5. If no pair can be merged and the final prompt cannot run, fail with the existing
   size failure. A failed merge after permitted retries fails the audit through an
   existing fixed failure. A blank merge counts as a failed call. Do not convert
   missing groups into silent partial coverage or quietly fall back to an unrelated
   method. A failed initial reader keeps the existing partial-reading treatment.
   No initial reports means no synthesis calls at all.

For 64 reports and groups of four, when space permits, the tree uses 16, then four,
then one final call. For five reports with a cap of four, the first four are merged
and the last is carried. Sixteen reports with a cap of four need only four merges
and one root. With only one large report and no room to send it to the final reader,
there is no rescue attempt that repeatedly rewrites that one report. A model can
also produce a summary longer than its inputs. Convergence is guaranteed by the
decreasing count of reports. Success still depends on size and model reliability.

### Prompt and evidence discipline

A merger receives its own children only. It does not see the raw pieces, siblings
outside the group, hidden answer keys, grading scripts or previously discarded reports.
Ask it to retain source identifiers, exact short excerpts where useful, connections,
competing explanations, timing details, caveats and unresolved questions. Ask for a
bounded-length synthesis without cutting a response programmatically. Distinguish
a claim about an account from evidence of ownership. Never infer that absence of a
report clears a case. A chronological conclusion can depend on keeping both time zones.
Deduplicate identical assertions conservatively. Two similar actors or two versions
of one policy might be the distinction the audit turns on.

Do not present an intermediate model's statement about a checked quotation as a new
software check. Preserve the separation between the words an original reader copied,
the annotation added by code, and what a merger reported about them. This proposal
does not promise independently verified chains through generation. Rechecking claims
against arbitrary earlier pieces could accidentally validate an invented link using
a fact outside the group. A more formal chain of source references is a separate design.

### Cost, preflight and failure cases

Keep the existing conservative UTF-8 byte rule for every actual prompt. The separate
20 percent buffer is for cutting evidence into pieces. It does not license sending
oversized reports or increasing the output budget. Repeated references, prompt wording,
piece ranges and coverage all cost space. Avoid a refusal just because a flat list
of all report headings does not fit when the tree is intended to solve that problem.
Check the fixed final text and minimum viable intermediate envelope locally. Estimates
for generated text are uncertain. Dry runs cannot promise the number of levels or
the future success of a merge.

For N positive pieces there can be at most N minus one non-root merges. Each consumes
at least two reports and yields one. Add one root call, N initial readings and the
scope check. With retry setting R the simple safe bound is 1 + 2N(1 + R) calls.
A tighter bound for one or two pieces is fine. These are local upper bounds from
the input, never measured provider usage. Repetition multiplies a full audit. Existing
options keep their estimates. The service stage timeout is another practical limit,
especially with many groups. Avoid overlapping retries of entire audits. Merging
is expensive compared to a single final call and may introduce a new failure at every
level. We want to find out where it earns its keep.

## 5. Why execution stays inside the final step

The harness builds a signed Python program that already has access to earlier step
outputs and the model through `ask`. Keep the tree in memory there. Do not add
steps for each dynamically discovered group, return intermediate texts to the
harness for resubmission, or write them to a journal. The final step returns exactly
what it returns today, one candidate answer or an existing fixed failure. No new
results fields, error strings, output filter exceptions, ledger entries, metrics,
provider calls outside the signed route or model-table changes. The model, prompt
templates, grouping rules, window limits and settings are included in the signed plan.
The existing public model selection and per-call checks still apply.

There is a genuine tradeoff for research here. It would be convenient to save every
intermediate report. The existing synthetic replica already exposes initial reports.
A newly generated group summary is additional information. The existence of a raw
results endpoint does not authorize adding that information to it. Use existing
transparent-mode data to reconstruct verified initial reports and compare them
with the final answer. A local test with a stand-in model can capture each prompt
and reply to test the implementation. It cannot establish what an actual intermediate
model thought. If information disappears after the first reports, attribute that loss
to the recombination phase as a whole. Do not assign it to a particular merge.

There is already observable duration, existing provider traffic and an existing service
failure journal. An adaptive tree can change timing as a function of report sizes.
Do not add any timing or call-count release. This prototype still needs production
work to protect timing and service metadata. The design assumes synthetic research
data on this transparent replica. It makes no new assurance about deployment security.

## 6. Other choices we set aside

* A fourth split or a new bundle format would not solve either problem. We can put
  the same evidence into different known positions with the existing files option.
* Concatenating passages without context gives a source but may lose the significance
  of a timestamp or the fact that an apparent approval was disputed. A findings-only
  reader can preserve that concern while omitting what would allow someone to check it.
  Both remain valuable controls.
* A single overall verdict from each group followed by voting makes a false assumption.
  The groups may each be entirely compatible with innocence when viewed separately.
  We want the final reader to be able to join claims across groups.
* Random or relevance-ranked grouping would make it harder to study where two facts
  first meet. Adjacency is deterministic. It may perform badly when related facts are
  distant. That weakness is testable. Smarter semantic grouping can be studied later.
* Automatically rewriting an oversized prompt, hiding a truncated report, or removing
  an expensive reference changes the evidence or instructions the author supplied.
  The current conservative failure is preferable.
* A general analysis framework, automatic judge or another model inside every audit
  is unnecessary. Small scripts can ask identical questions of existing synthetic
  traces and answer keys. Keep these scripts with the research. Distinguish mentions
  of an identifier from recognition of a violation. Investigate ambiguous examples
  manually and leave them unresolved where the evidence runs out.
* Running a new hierarchy from previously exported reader outputs could isolate
  reader randomness. It would also change the trust boundary. Measure the end-to-end
  audit first. Independent repeats are fresh readings even when every input is identical.

## 7. Criteria for shipping

- Keep changes small and local. Revise option declarations, signed wording, preflight,
  call bounds, how the plan describes the audit, and the signed program. Prefer shared
  prompt construction and existing marking machinery to a second implementation.
- Prove old tests still pass. Exercise all legal joins and forbidden settings, all three
  splits, empty and malformed quote lines, false joins across sources, references,
  and words that resemble placeholders. Test raw reports, locally reproduced marks
  and the absence of any new released fields.
- With a deterministic stand-in check zero, one and several levels, the 64-to-16-to-4
  example, singleton carry, ordering, artificial windows, multibyte inputs, oversized
  unsplittable reports, failed children, lost intermediate calls, retries, coverage
  and the upper bound. Check actual prompts, including the amount of shared context.
- Check end-to-end plan construction and the unchanged filter. Include a tiny runnable
  example in the public examples with a positive case and a benign counterpart.
  Demonstrate configuration and shortcuts in CLI help and the author guide.
- Keep experimental inputs, keys and reports separate from public examples. Verify
  grading against known answers before spending money on a long sweep. Detailed
  measurements, sample selection and contingency decisions belong in a separate
  research plan so that a change to scheduling cannot silently change this contract.
