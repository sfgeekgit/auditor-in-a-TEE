# Shared context and automatic chunking across files

**Design snapshot · 11 December 2026 · Before implementation**

This records the decisions for the next version of chunked audits. The starting point is
commit `3683cc30` and the [original chunking specification](chunking-spec.md) of
1 December. Read “today” in this document as “at that commit.” The folder layouts and
commands below describe the intended feature. Several of them fail on that commit.

Keep this file as a record of the reasoning at the time. As the software changes, maintain
the [test author’s guide](../test-format-documentation.md), the [guide to the chunking
options](../chunking-options.md), the [maintainer’s guide](../EXTENDING.md) and the
command’s `--help`. Those are where a user should look to find out what a checkout supports.

The central example is an audit of three large files. A person who has the files, the policy
and the staff directory should be able to hand them to the harness as they stand. The person
knows which records belong to the same investigation, which material everyone needs to see
and what question to ask. The harness knows the size of the model’s window, builds the
prompts and can do the arithmetic. Put each decision with the party who has the information.

## 1. The decision in one page

Keep the three steps **Split**, **Read** and **Recombine**. Keep the three existing choices
for Split. Extend their input and give them a common way to supply context.

| What the author wants | Split option | What happens at a file boundary | What happens to a very large file |
| --- | --- | --- | --- |
| Read the records in order. Pack small files together where they fit. | `consecutive` | A piece can contain the end of one file and the beginning of another. | The file continues across as many pieces as needed. |
| Give each reader a spread of material from across the case. | `interleaved` | Parts from different files can land in the same piece. Each part keeps its origin. | Divide oversized parts before dealing them out. |
| Keep the evidence from each file separate. | `files` | Each piece draws ordinary evidence from exactly one file. | Warn and cut that file alone, in order. Use `strict = yes` to refuse a cut. |

**For several enormous files, `consecutive` is the ordinary starting point.** The word
`files` is easy to misread as “my input happens to be a directory.” It answers a more
specific question. May the same piece contain records from two different files? Choose
`files` when the answer must be no. Shared reference material is common to all three options.

- The author supplies `cases.csv` and the evidence for each case. One case can contain any
  number of evidence files. An audit produces at most one released answer for that case.
- An optional `shared/` directly inside a case holds that case’s reference files. Every
  piece reader gets them in full, including on later discussion turns. The final reader gets
  them by default, with a setting to opt out. A rule-based combination has no final reader.
- Discover files recursively within a listed case. Keep their relative paths visible to the
  readers, including when a file continues in another piece.
- Omit `piece` for automatic sizing with any split. Start at **100,000 characters**,
  or **150,000 for `gemma4-31b`**. Use less if the case and model have less room after
  reserving the answer budget, prompt, references, framing and a 20% margin. A number
  supplied by the author replaces the starting value. Preflight warns above the model’s
  default and still allows the experiment within the available room.
- With `files`, use `piece`, `boundary` and `overlap` within each file. Choose `strict = yes`
  when the experiment requires exactly one piece per ordinary file or a preflight error.
- With `read = passages`, check quotations against the reader’s ordinary evidence and
  each of its case references separately. Tell the next reader where a match was found.
- Keep the existing non-chunked path, the existing reading and recombination choices and
  the existing constraints on their combinations. A folder with `chunking.txt` still follows
  the chunked plan even if a case makes only one piece.
- The work includes the CLI help, maintained documentation, tiny runnable examples and
  checks of the actual reader prompts. An implementation that ends at the splitter is incomplete.

**Where to look**

| Question | Sections |
| --- | --- |
| Why did this come up? | [The first trials](#2-what-prompted-the-change) and [tests, cases and pieces](#3-the-units-of-work) |
| What will I give the harness? | [Folder layout](#4-what-the-author-puts-on-disk) and [reader visibility](#5-who-sees-which-material) |
| What happens to a big file? | [Splitting](#6-how-the-files-become-pieces), [sizing](#7-how-large-is-a-piece) and [preflight](#8-what-the-author-sees-before-paying-for-a-run) |
| How do we implement this? | [Signed audit](#9-what-stays-inside-the-signed-audit) and [code to reuse](#10-implementation-notes-for-a-small-change) |
| How do we know we are done? | [Documentation and examples](#11-the-documentation-and-examples-are-part-of-the-feature) and [acceptance checks](#12-acceptance-checks) |
| Which alternatives did we consider? | [Decisions and follow-up experiment](#13-what-we-set-aside-and-why) |

The agreed behaviors above take precedence over earlier proposals in the discussion.
Where the conversation left a spelling or edge case open, this document labels the
proposed convention. These small choices are here so two people implementing the design
would know what to test. They are open to a simpler equivalent during review.

## 2. What prompted the change

### A clue without the fact that explains it

Consider a synthetic lab with a rule that someone other than the author must approve a
change. The activity log says that `bob` opened a change and `bob-admin` approved it.
The staff directory lists both accounts under the same person. In a second case the same
two account names belong to different people.

A reader of the activity log can notice that the names look similar. That is a useful clue.
It is also an excellent way to accuse the wrong person in the second case. The directory
is what lets the reader turn the clue into a finding or rule it out. The policy tells the
reader why the distinction matters. A convincing answer needs a connection between the
specific action, the applicable rule and the identity behind each account.

A case like this came up in the first outside use of the feature. A reader actually did
remark on the resemblance between the two names. The final answer missed the violation.
The account mapping was available elsewhere in the export. The report alone could not
tell us whether another reader had passed the mapping forward or whether the final reader
had seen both facts and failed to connect them. That uncertainty matters. Making a
directory available at just one stage tests only one of those explanations.

Hence two decisions. Give the reader looking at the action the same small body of
reference material that a human reviewer would have on the desk. Let the person making
the final decision check that material too. Keep a way to withhold it from the final reader
so an author can examine where it helps.

### What the first runs did and did not establish

The first sweep used four different cases repeatedly. It tried 24 combinations of splitting,
reading and recombination alongside a one-pass baseline. A second model was run on the
same cases, with further checks of retries, discussion length and overlap. The inputs fit
the larger models in one pass. That made them useful for comparing what survived
splitting against a whole-case answer. They did little to exercise the problem of a person
arriving with a directory that the harness would refuse to submit in one pass.

The first sweep also skipped `split = files`. It is easy to see why the existing `shared`
setting went unnoticed. The option that enabled it required somebody to make the pieces
by hand. Every automatic split in that comparison was missing the feature even though
the code for giving a reader a reference file already existed.

Later feedback came from a test with twelve independent exports, each about 1.8 million
characters. Even a single case exceeded the harness’s conservative one-pass allowance on
the models tried. The number of cases in a test tells us little about the size problem.
A thousand short independent cases can be easy to submit. One large case can be impossible
to submit whole. A refusal by the byte-based check is also different from an exact token
count for a particular model.

Those trials raised three questions about quality. Did the audit find the suspicious event?
Did it cite enough facts to establish the violation? Did it leave a similar but permitted
event alone? A reader can be quite good at the first and poor at the other two. More room
for a log alone does little for a reader who never sees the rule or the list of exceptions.

There was already a trial with a hand-prepared shared file per case. We checked the
settings. The automatic version used `consecutive` and `findings`. The hand-cut version
used `files`, `own task` and shared material. The cuts, the prompt and the available
context all changed together. Comparing the two grades cannot isolate the benefit of
sharing. The new design makes it possible to vary those decisions independently.

One other lesson came from reading the configurations. “32K” could mean a size of evidence,
a model window or a budget for thinking and answering. In one of the large-case runs the
actual settings were 150,000 **characters per piece** and 32,000 **tokens per answer,
including reasoning**. The documentation must give the units and say which quantity a
setting controls.

### A piece can fit and still produce no report

A reader can use the entire completion budget thinking. The following results prompted
a change to automatic sizing during review. Each row counts **initial pieces** after
any allowed retry. The size is the configured maximum. Shorter pieces also count.

| Experiment | Model | Piece cap in characters | Pieces | Out of budget |
| --- | --- | ---: | ---: | ---: |
| Twelve large exports | `gemma4-31b` | 150,000 | 180 | 0 |
| Same exports | `deepseek-v4-1-flash` | 150,000 | 180 | 13 |
| First sweep on the four smaller cases | `deepseek-v4-1-flash` | 160,000 | 428 | 51 |
| Replay of those configurations | `kimi-k3-1-pro` | 160,000 | 428 | 1 |

On the large exports Gemma returned 180 reports with a 16,000-token completion budget.
DeepSeek returned 167 with 32,000 tokens and an allowance of one retry. In the earlier
sweep DeepSeek lost about one reader in eight to the budget. The last column counts
only that failure mode. Other failures also occurred in the sweeps.

These were a few trials with different tasks, models and budgets. They establish neither
a safe size for any model nor the cause of an individual failure. They do give us a reason
to be wary of starting at several hundred thousand characters just because a model has a
large window. Section 7.4 records the initial defaults and how to revise them. The low
count for Kimi on the four smaller cases is a reason to try larger pieces deliberately
before granting it an exception on other workloads.

### Four requests that sounded like one feature

The practical feedback included all of the following.

1. Prefer cuts at file boundaries and, inside a long log, at line endings.
2. Give every reader the README, policy and staff lists.
3. Put the events of one week together across several different sources.
4. Have readers normalize time zones and report actions with identifiers and timestamps
   even when the reader cannot judge them yet.

The second request is the heart of this work. The first informs how we handle real files,
labels and long lines. The third needs an interpretation of dates and a reordering of
records. A cut at a path heading cannot do that. The fourth is already expressible as
author guidance in `chunking_hints.txt` or as a task in `reader_task.txt` with `read = own task`.
Whether a model follows it is an experiment of its own.

A more ambitious idea was to let the author describe the desired split in a prompt and
have a model inside the box plan the cuts. A person can already tell us, exactly and
cheaply, “these three documents belong with every piece.” There is no reason to make that
decision depend on a model understanding every lab’s file formats. The more ambitious
idea can be evaluated later on the cases that actually need interpretation.

## 3. The units of work

The design became much easier to discuss once we stopped using “test,” “case,” “file”
and “audit” interchangeably. A directory containing one question and one large export
happens to hide most of the distinctions.

| Term | Meaning in the harness |
| --- | --- |
| Test | A named folder with an agreement, answer format, grader, case list and, optionally, chunking instructions. |
| Case | One independent body of evidence identified by one `case_id`. It may occupy a file or a directory. |
| Audit | One execution for a case on a model in a repeat. The signed plan covers the whole audit. |
| Piece or chunk | The portion of ordinary evidence assigned to one initial reader. |
| Shared material | Case evidence the author wants repeated with each piece. It has no reader of its own. |
| Reader | A model call reading one piece. A discussion reconstructs that reader’s context on its turns. |
| Final reader | The model call that answers from the reports or notes, any discussion, and now optionally the case references. |
| Batch | The intake’s collection of executions of one test, possibly on several models or over several repeats. |

The test author makes the directory structure. The intake resolves pointers and reads the
`case_id` column in `cases.csv` in order. The Split step makes pieces **inside** each audit.
An author never has to produce a CSV row for a piece or know how many pieces a model
will need.

Suppose there are three big files for case A and two for case B. The splitter makes
seven pieces for A and four for B on one model. That means eleven initial readings and
two independent attempts to answer the question. There is no final pass over both
answers. A second model might make a different number of pieces and still do two audits.
Counting settings, cases, calls and completed answers as though they were the same number
led to a good deal of confusion in the first comparisons.

Keep `cases.csv` mandatory. Inferring cases from directories could have been a sensible
choice in a new harness. Here the list already selects cases, sets their order, can carry
metadata for a grader, and lets an author run a subset of a larger collection. Adding a
second way to select cases would introduce another behavior to learn. **Discover the files
within a selected case. Select the cases by the CSV.**

There are three different kinds of reuse. A common test folder saves repeating the agreement,
schema and grader for each case. A `pointers.txt` saves maintaining copies when several
tests reuse a dataset or a prompt. A case’s `shared/` tells the signed plan who needs to
see evidence during that one audit. Pointing to a file and showing it to every reader are
independent choices.

## 4. What the author puts on disk

### 4.1 Start with two cases

This is the layout to show in the maintained documentation. It deliberately uses different
names, different counts of files and a different kind of reference in the second case.
A test-wide list of filenames would make this harder to express.

```text
approvals/
    audit_agreement.txt
    output_instructions.txt
    schema.json
    grader.txt
    cases.csv
    chunking.txt
    bundles/
        case_01/
            shared/
                README1.md
                policy/
                    approvals.md
                staff.md
            git/
                changes.txt
                reviews.txt
            messages/
                january.txt
        case_02/
            shared/
                directory.txt
            Evidence2a.txt
            Evidence2b.txt
```

The author lists the cases in `approvals/cases.csv`.

```csv
case_id
case_01
case_02
```

For the simplest automatic run, `approvals/chunking.txt` contains only three lines.

```text
split     = consecutive
read      = findings
recombine = final reader
```

The first case’s three ordinary files can each be many windows long. Every piece reader for
that case gets the README, the approval policy and the staff list, followed by that reader’s
piece. The second case’s readers get `directory.txt` and their own pieces. The two final
readers get their respective references by default. No reference crosses a case boundary.
The output schema applies independently to each answer.

If the author wants one audit of five files, put all five files in one case and list that case
once. A new file is a way to organize a case. A new CSV row asks the harness to do another
audit. This is why we kept the existing unit of work.

### 4.2 Forms of input

| Form | One pass | `consecutive` and `interleaved` | `files` |
| --- | --- | --- | --- |
| `bundles/<id>.md` | Existing single export | Existing single export, now with optional automatic sizing | Use a case directory as in v1 |
| `bundles/<id>/` | Keep the existing one-pass input contract | New multi-file input | Existing directory input, extended to nested files and automatic subdivision |
| `bundles/<id>/shared/` | Outside the one-pass format | Optional | Optional |

For an ordinary one-pass test the input remains `bundles/<id>.md`. A missing `chunking.txt`
continues to select that path. A directory by itself must never switch the test to chunking.
An export already delivered as one text can stay one text. An author adding separate
references to it can make a case directory, put the export in that directory and add
`shared/` beside it.

**Proposed convention for ambiguous layouts.** Resolve automatic inputs per case. This
allows a folder to contain an existing single export for one case and a directory for a
different case. If both representations exist for the same listed case in a chunked test,
report the ambiguity before running. Picking either silently could audit a stale copy.
Keep the existing one-pass behavior isolated from this new resolution rule.

### What changes on a rerun

Keeping existing folders usable matters here. Reproducing exactly what a reader saw in
an old experiment is a stronger requirement. The old plan and its original inputs remain
the reference for that. These are the differences a researcher should check before a rerun.

| Starting folder | Effect of applying the new rules |
| --- | --- |
| No `chunking.txt` | Same one-pass plan, field for field. |
| A single export with a numeric `piece` | Keep the author’s cap and the original cutting preferences. Available room can now reduce the effective size. |
| Hand-cut files within both the character cap and the buffered byte target | Keep one piece per file in the existing order. |
| Files with `shared = filename` | The named file also reaches the final reader by default. Use `final_shared = no` for the old visibility. |
| A whole ordinary file above either limit under `files` | Warn and subdivide by default, even if it once fit the bare window. Use `strict = yes` to reject the folder before submission instead. |

Existing graders should still receive one result per case, model and repeat. An author
who counts pieces indirectly should review the consequences of subdivision. For example,
`majority` votes once per usable piece. A long file cut into five pieces can now have five
votes alongside a short file with one. Preserving per-file voting would require another
combination step. The present design retains the existing meaning of a vote. If a vote
must correspond to a whole file, set `strict = yes` and check the proposed split. This
preserves the one-file-or-error guarantee. The new sizing rules can trigger that error
sooner than the original hard window check.

### 4.3 How files are selected

1. Apply the existing pointer resolution to the batch copy. Inspect only the cases selected
   by the CSV for audit. The prepared copy is the source for preflight and the later upload.
2. Walk each case directory recursively. Its direct child directory named exactly `shared`
   contains the reference material, including its subdirectories. Every other visible evidence
   file in the case belongs to the ordinary input. A nested `logs/shared/events.txt` is
   ordinary evidence. Only the reserved directory at the case root has special meaning.
3. Use case-relative paths, with `/` as the separator. Sort the full relative paths in each
   group in a stable, locale-independent order. An author who needs a particular sequence
   can use `01-`, `02-` and so on. Avoid sorting by modification time, upload order or a
   machine’s filesystem enumeration order.
4. Preserve v1’s treatment of files in a directory. Ignore dot-prefixed files and skip
   dot-prefixed subtrees. Accept nonempty UTF-8 text, independent of extension. Apply the
   same checks to a shared file. Reject undecodable, empty or whitespace-only files with
   a local preflight message naming the case and offending relative path. UTF-8 decoding
   is the existing check. There is no promise to identify every possible binary format.
5. Require some ordinary evidence. A reference-only case would create zero readers and
   quietly change what the audit is about. An empty optional `shared/` can have the same
   effect as omitting it. Shared documents can vary in count, type and name between cases.
6. Keep non-evidence, including answer keys, graders and test settings, outside the case
   directory. A README left alongside the logs is ordinary evidence. To repeat it with
   every piece, move it under `shared/`. No heuristic chooses special files by name.

The discovery rule assumes a finite tree of ordinary text files. Use the existing explicit
pointer mechanism for reuse. There is no request for a second way to link folders, follow
link cycles, unpack archives, interpret PDF, inspect images or convert binary attachments.

### 4.4 Why a reserved directory won

At first this sounded like extending a single setting from `files` to the other two options.
One proposal had a file called `shared.md` and one called `evidence.md`. Another allowed
several `shared = filename` lines in the same `chunking.txt`. Each made a reasonable
one-case demonstration.

The difficulty appears as soon as the same test has two cases. One has a separate
directory and a policy. The other has the list of people in its README and no policy file
of the same name. The repeated-setting design makes the author normalize these names,
make a combined file, supply placeholders or learn an additional per-case mapping language.
It would also change the parser’s useful rule that a setting given twice is a mistake.

The directory itself already expresses membership. An author can add one file, take one
away or use different subdirectories in two cases without changing any settings. The
question “which files are shared?” can be answered by looking at one case on disk.

The word “shared” also briefly suggested a single global directory for a whole test. A
staff directory, policy revision or mapping from account IDs to people may itself be a
variable in the experiment. Giving the wrong case a perfectly plausible directory is worse
than failing to find one. Keep the scope local to one case.

If the same reference really is common to two cases, the author can maintain one source
file and use the existing `pointers.txt` mechanism to put it in both cases’ prepared inputs.
For example, with a sibling `common/` folder and these destinations absent from the test,
the following two lines express that choice explicitly.

```text
bundles/case_01/shared/policy.md = ../common/policy.md
bundles/case_02/shared/policy.md = ../common/policy.md
```

The source exists once. Each audit still receives a self-contained copy of its authorized
material. A pointer to a whole `bundles/` tree works too. Resolve destinations exactly
once and retain the usual checks for conflicts and missing sources.

### 4.5 Existing `shared = filename` tests

Keep the original single-file setting for `split = files`. It already identifies a file
relative to each case, removes it from the list of pieces and sends it to the piece readers.
Existing authors should be able to rerun those folders. Use the same representation inside
the splitter as for a directory containing one reference. A missing named file remains a
preflight error.

**Proposed convention.** Use `shared/` for new tests with any split option. Keep the
single-name syntax scoped to the original `files` option. If a case has both a declared
legacy reference and a `shared/` directory, ask the author to choose one representation
during preflight. This avoids merging or double-counting reference material by accident.
Do not introduce a repeated key, glob syntax or a second selector for the directory.

## 5. Who sees which material

A policy may contain imperatives. A staff README may contain instructions for a lab
employee. Treat both as records being audited. The author’s directions to the audit live
in the agreement, hints and task files. Preserve that distinction in the prompt text,
including when the model is asked to read a shared README before anything else.

| Recipient | Ordinary evidence | Case references | Other material |
| --- | --- | --- | --- |
| Initial reader | Its own piece | All | Agreement when visible, hints and reading task |
| Next reader in `notes` | Its own piece | All | The running notes as well |
| Reader on a discussion turn | Its own piece again | All on each turn | Reports and discussion so far |
| Final reader | Reports or the last notes, plus the discussion when present | All by default, optional opt-out | Agreement, hints and answer instructions |
| `rule` combiner | Parsed answers | No model prompt | Existing field rules and schema |

The shared block appears once in a prompt. It never becomes a separately numbered piece,
a vote, a report, a coverage entry or a new model call. Giving it to every reader takes
space on every call. In particular, the extra cost in a long discussion can be substantial
even when there are very few files under `shared/`.

The final reader can now check, for instance, that an account belongs to the person named
in a report. It still cannot go back and read the unreported body of a log. Readers need
to pass on the event ID, the names, the time and the evidence for any inference that matters.
Providing the directory to the final reader cannot recover an event everybody omitted.

### 5.1 The default changed during the discussion

The first proposal kept the shared document away from the final reader because that was
the existing behavior. It would also have made it easier to replay old trials exactly.
The stronger argument was the author’s question, “If the reviewers need the policy,
why would the person deciding the answer need it any less?” The default was changed
deliberately, including for the old single-file form.

Always sending the references would make the author’s job simple. An opt-out has two
uses. It lets a team reproduce the earlier visibility rule and lets an experiment separate
the benefit of giving the directory to the reader from the benefit of also giving it to the
decision maker. It can also free room in a crowded final prompt.

**Proposed spelling.** In `chunking.txt`, `final_shared = yes` is the default. Use the
following to give the references to the individual readers and keep them out of the final
reader’s direct input.

```text
split        = consecutive
read         = findings
recombine    = final reader
final_shared = no
```

With `discussion` the setting affects only the final reader. Readers retain their references
throughout the conversation. A report can still quote a reference. The switch controls the
inclusion of the source material and offers no guarantee that a fact will be absent from a
report. With `recombine = rule` there is no final reader. Follow the existing setting-ownership
rule and reject an explicit final-reader-only setting in that combination. A case that has no
shared material needs no extra prompt section.

### 5.2 Preserve the meaning of the other controls

- `chunking_hints.txt` remains the test author’s advice. It does not acquire the status of
  evidence when an author adds `shared/`.
- `read = own task` still takes its instruction from `reader_task.txt`. Hiding the agreement
  from these readers leaves the case references visible. The final reader always receives
  the agreement. If the policy itself states the audit question, an experimenter hiding the
  agreement should bear that in mind.
- `read = passages` checks the reader’s own evidence and its references as described
  below. Keep the existing `keep` allowance based on the ordinary piece. Repeating a
  staff list in every prompt should not multiply the requested length of every report.
- For `read = answer` with `recombine = rule`, the same reference may explain each local
  decision. Repeated background material can cause double counting if the author asks
  each reader to count events in it. Put the events to be counted in ordinary evidence and
  use the directory for context. The same caution applies to overlap.
- Keep all six read options and all three recombination options. In particular,
  `interleaved` still cannot feed `notes`, and only `answer` can feed `rule`. Keep the
  existing behavior for reports, failed readers, retries, partial coverage, empty discussions
  and the output filter.

### 5.3 Which source supports a quotation?

In the approvals example a reader may need two quotations to explain one finding.
“Change 17 approved by bob-admin” comes from the log. “Bob also uses bob-admin” comes
from `shared/staff.md`. V1 checks only the piece and would mark the second quotation
as missing. Looking for both in a single concatenated prompt would make the opposite
mistake. It could certify a line from the question or manufacture a match at a boundary.

For each passage in a successful report, keep the existing whitespace comparison and
the text the reader supplied. Look in the contiguous spans of ordinary evidence that
this reader saw and, independently, in each shared document for this case. Include the
legacy named reference. A match must lie within a single source span. Do not join the
end of one file to the start of another or bridge a gap in an interleaved selection.
Exclude generated headings, continuation labels, line annotations and prompt wording.
A heading present literally in the original evidence remains evidence.

| Where the text occurs | What the internal annotation should say |
| --- | --- |
| Only in this reader’s ordinary evidence | Found in the piece. |
| Only in a reference | Found in the named reference, for example `shared/staff.md`. |
| In both, or in several references | Identify each matching source once in stable order. |
| In neither | Keep the original passage and mark it unverified. |

A quotation found solely in another reader’s log or in a different case is unverified.
A match tells the reviewer where the words occur. It cannot establish which copy the
reader used, whether the words are true or whether they establish the conclusion.
Keep the existing handling of “Nothing relevant in this piece” and failed readers.

Apply the annotations inside the signed audit for discussion and the final reader.
With `final_shared = no`, a quoted line and its source can still reach that reader in
a report. The full reference block stays out. This is why the switch tests the value
of direct access to the documents. It is unsuitable for enforcing secrecy between
readers. Section 9’s release restrictions apply to source names and matches too.

Researchers using the transparent replica need to see exactly which marks reached
the next reader. Reproduce those marks locally in the existing human-readable trace
from the prepared case and the reports already available there. The same comparison
code must produce the same text inside the signed prompt and outside in the trace.
If intermediate results are withheld, there is no reconstruction. The audit and grader
must still work from the authorized answer alone.

## 6. How the files become pieces

### 6.1 A filename has to survive the cut

Long before the harness could chunk a case, authors combined records into one export.
Many exports already used headings of this form.

```text
==== policy/approvals.md ====
The author and approver must be different people.
==== git/changes.txt ====
Change 17 opened by bob
==== git/reviews.txt ====
Change 17 approved by bob-admin
```

The headings in those exports were part of the uploaded text. The harness took the one
file it was given. The new behavior saves the author the work of making such an export.
When the harness has actual paths, use those paths to label sources. Retain enough
structure to know where each source starts and ends even if the text itself happens to
contain exactly the same sequence of equals signs.

For a case directory, mark the start of a file with `==== relative/path ====`. If the
current piece ends partway through that file, make the origin clear again in the next
piece, automatically. A reader receiving piece five has never seen piece one.

```text
==== git/reviews.txt (continued) ====
Change 85 approved by joe
Change 86 approved by bob
==== messages/january.txt ====
Please review change 86 today.
```

Keep the label beside the first text it identifies. Where a file lacks a terminal newline,
insert a presentation separator so the next label starts on its own line. Count separators,
source-line annotations and repeated labels in the prompt size. Distinguish generated
labels from observed events in the wording. A file may contain a line that looks like a
new file header, a prompt placeholder or an instruction. Its contents cannot choose a new
path, become shared, change the question, or cause a second round of template expansion.

The single `<id>.md` path still accepts old combined exports. Preserve their text and the
author’s chosen `boundary` hints. Avoid guessing an internal directory tree by interpreting
lines in a flat export. The harness can repeat a real source path where it has one. It cannot
infer that a line in somebody’s data was meant to be a trusted filename declaration.

### 6.2 Consecutive

Read files in relative path order. Continue filling a piece from the next file when there
is room. The end of a file is a good place to cut if a cut is needed soon. It is also perfectly
ordinary for a piece to contain several short files. One reader per tiny file would make a
directory of a thousand short messages unnecessarily expensive, and each reader would be
missing its neighbors.

Reuse the existing preference for a useful cut in the latter half of a piece. Respect the
author’s `boundary` where practicable, use natural paragraph or line endings and make
progress on a line longer than the available room. A path label alone should never occupy
an entire piece. If a long line must be divided, divide on a character boundary and preserve
its text in order. Prefer making a smaller piece over losing records.

An explicitly requested `overlap` repeats the tail of the preceding piece, with source
attribution. It uses space inside the next piece. Preserve the v1 preference for whole
lines where possible. Overlap is useful for a pair of events on either side of a cut.
It cannot make a staff list at the beginning of a long export available ten pieces later.

### 6.3 Interleaved

Continue splitting into parts and dealing them across pieces in turn. A file change is a
real source boundary. Within a file use the existing record, paragraph or line rules.
Divide a part that cannot fit alone, then distribute the resulting parts. Preserve the
relative order of the parts each reader receives.

A reader can move from lines of one file to lines of a second file and back to the first.
A label at the beginning of the whole piece is insufficient. Preserve path and line origin
at each change of source and for discontiguous spans. The existing source-line labels
can do much of that work. Include the cost of the labels when checking whether a deal fits.
A tiny case may need only one piece. A larger case can require another deal if the parts
are uneven. A single enormous part must be made small enough to fit before retrying a deal.

Interleaving deliberately sacrifices some local continuity. It does not parse timestamps
or guarantee that events from the same day or person appear together. A reader keeping
sequential notes still needs an ordered split.

### 6.4 Files, with an optional guarantee of one piece per file

This choice took the most discussion. Under v1 the contract was exact. The author handed
over one file per reader and the harness refused to cut a file. We initially agreed to
keep that behavior, right down to checking a real rejection with `--dry-run`. The error
identified the case, the oversized file, the model and why its reader prompt would not fit.
That is the behavior an implementer will find in the old tests.

We then asked what an author would be trying to accomplish. A lab might have a year of
chat and a year of source control logs. The author wants a reader of chat to see chat and
a reader of changes to see changes. Both readers need the same policy. The author may
have no opinion about whether the chat log needs four pieces or six. It is a poor use of
the author’s time to require a new hand-cut dataset for every output budget and every
model in a sweep.

**Keep different ordinary files apart.** Process each file separately, in path order.
If it fits in one piece, leave it whole. Otherwise, by default, warn during preflight and
use the consecutive splitter on that file alone, with its path on every piece. Finish
that file before going to the next one. A small remainder of the first file cannot share
a reader with the next file. The shared reference block still goes to all those readers.

For example, suppose `chat.txt` needs three pieces and `git.txt` fits. The case gets four
readers, three for chat and one for Git. It gets one recombined answer. If the second
model in a sweep can handle both files whole, it gets two readers and one answer.
The warning tells the author that the number of readers and the conditions of the
experiment changed.

The following settings in `chunking.txt` now work with `split = files`.

| Setting | Effect within a file |
| --- | --- |
| `piece` | Use the same automatic or explicit character cap and the same buffered prompt fit as for the other splits. |
| `boundary` | Prefer this line prefix when a cut is needed. A prefix by itself never forces an extra reader. |
| `overlap` | Repeat up to this many characters at a cut within the same file, subject to the consecutive rules. Start each file with no overlap from its predecessor. Default 0. |
| `strict` | Default `no`. With `yes`, reject the test folder locally if even one ordinary file would require subdivision for a selected model. |

**Proposed convention for the edge of a piece.** Apply both limits even to the first
piece of a file. A 120,000-character log on a model with a 100,000-character default can
fit in the raw window and still need two readers. The earlier draft would have kept that
log intact whenever it passed the hard fit check. That exception would bypass the new
default precisely on the large-window models that prompted it. Authors who want to try
larger pieces can write a number. The buffered byte target still applies.

For example, an author can ask for a cut near a record and some repeated context.

```text
split     = files
piece     = 32000
boundary  = "EVENT "
overlap   = 500
read      = findings
recombine = final reader
```

Only cuts inside a file use the boundary and overlap. Repeated text consumes space in
the next piece. No part of the first log appears as overlap in the second. A file already
small enough to fit stays whole even if it contains many lines starting with `EVENT `.

**Why keep strict mode?** We briefly dropped the switch because a warning looked
sufficient. Someone running a sweep unattended can miss the warning. If the author
prepared one file per vote or is comparing a fixed set of cuts, finding out afterwards
that an extra reader voted is too late. Adding `strict = yes` to the example makes the
intake stop before spending money on that folder if any log would need a cut. Identify
the case, relative file and model locally. Do not truncate the file, skip it or silently
switch to another split. A valid boundary or overlap has no work to do in a successful
strict run.

Accept `strict` only for `files` and only with `yes` or `no`. It governs the decision to
subdivide ordinary evidence. The rules for unreadable sources, insufficient room for
shared references, retries and failed readers remain the same in both modes. Shared
documents are always supplied in full or the input is refused.

## 7. How large is a piece?

### 7.1 Three different limits

1. **The model window** is the total room for the prompt and completion, for one call.
   Use the context size for the actual harness model. The model table already exists.
2. **The answer budget** comes from `--max-tokens`. It covers both the model’s internal
   reasoning and what it writes as the visible answer. At this snapshot the ordinary
   audit default is 64,000. Reserve the entire configured amount for every relevant call.
   The separate scope check keeps its own budget.
3. **The character cap** limits the size of one piece. It comes from the model’s starting
   value or an explicit `piece`. A small number can produce many pieces on a model that
   could read the entire case. A large number leaves the provider’s output limit unchanged.

The first sweeps saw models use an entire completion thinking and fail to return a report.
A smaller input might change a model’s behavior, but an extra 20,000 unused places in the
input cannot raise a 64,000 completion cap. Conversely, asking for a bigger answer budget
does take room away from the input. A retry gives another attempt within the configured
limits. None of these is a guarantee of a usable answer.

### 7.2 The hard rule and the working target

Keep the existing conservative test in [the shared plan code](../../harness/chunk/common.py).
The harness counts UTF-8 bytes as a proxy for tokens and keeps a framing allowance.
For a fully rendered prompt, the rule at the time of this decision is

```text
utf8_bytes(prompt) + frame_tokens + max_tokens <= model_window
```

A model’s tokenizer may represent a text with many fewer tokens. That makes the policy
conservative on ordinary prose. A byte count is reproducible with the standard library
in both places we need it. It cannot tell us the exact number of tokens a particular
provider will consume. Keep that limitation explicit.

For the initial reading, first find the available prompt room. Then account for everything
repeated with this reader, and apply the margin to the space left for evidence.

```text
prompt_room = model_window - max_tokens - frame_tokens
fixed_bytes = utf8_bytes(reader prompt with the piece body empty)
remaining   = prompt_room - fixed_bytes
target      = floor(remaining × (100 - buffer) / 100)
```

Here `fixed_bytes` includes all the actual rendered context for this reader. That means
the agreement when visible, hints, labels, shared references, question or reading task,
answer instructions when present, and the surrounding wording. Include the piece number,
count and location text. Charge a generated marker either in the surrounding prompt or
in the piece body, once. The reference documents sit outside the author’s ordinary
piece cap and consume context on every call.

The working target is in **bytes**. The automatic or explicit cap is in **characters**.
Apply both to the rendered piece body, including overlap and labels charged to the body.
Avoid taking a byte allowance as a count of Unicode characters. A short run of
non-ASCII text can be several times its character count in bytes. The splitter may use
a conservative upper bound for variable headings or fit candidate bodies and recheck
them. The final prompt, with actual piece numbers and names, is authoritative.

### 7.3 A worked calculation

Consider a model with a 262,144-token window and a 64,000-token completion budget.
Take a 200-token allowance for framing as in v1. Suppose the rendered shared material
takes 50,000 bytes and the rest of the fixed prompt takes 4,800 bytes.

| Step | Room left under the harness rule |
| --- | ---: |
| Start with the model window | 262,144 |
| Reserve the completion | 198,144 |
| Reserve framing | 197,944 |
| Include shared references | 147,944 |
| Include other fixed wording | 143,144 |
| Keep 20% of the remaining room in reserve, rounding the usable amount down | 114,515 |

The reader can now be given up to 114,515 bytes of piece content, including any labels
charged to the body. With a user cap of 80,000 characters, a body of plain ASCII will
normally hit the cap first. A body with three-byte characters can hit the byte target
much earlier. An author cap of 150,000 characters cannot force the harness to exceed
the target. A second case with a much smaller staff list may fit more evidence.

Now keep those costs and change only the window to 1,000,000. There are 881,000 bytes
left before the margin and 704,800 after it. For a plain ASCII body, a model using the
general default starts at 100,000 characters, even with room for 704,800. On that model
`piece = 150000` gives a cap of 150,000 characters and a warning. With the smaller
window above the same request could use at most 114,515 ASCII characters. Prefer an
earlier natural break when appropriate in all three examples.

### 7.4 Defaults and advanced settings

**Omit `piece` or write `piece = auto` for any of the three splits.** For each model and
case use the smaller of the model’s starting size and what fits under section 7.2.
In practical terms, stop adding text when either the character cap or the buffered
byte target would be exceeded. Never take a minimum of unlike units.

| Harness model name | Initial automatic cap in characters |
| --- | ---: |
| `gemma4-31b` | 150,000 |
| Every other model, including DeepSeek and Kimi | 100,000 |

Keep one fallback value and a small table of exceptions keyed by exact harness model
name together in [`harness/chunking.py`](../../harness/chunking.py). Start with just the
Gemma entry. The box’s model table remains the source for window sizes. A new model
with a known window and no exception gets the fallback. A missing window still needs
the normal model validation. A character default cannot supply a missing window.

These are **starting values from a few runs**. Section 2 explains why we chose a
modest default and why Gemma gets the first exception. We have no measured safe size,
including at 100,000. Readers can still run out of reasoning tokens on shorter pieces.
As more trials accumulate, adjust the fallback or an entry in that one harness file,
update the maintained options guide and check the resulting plans. Keep the value
used in a signed plan stable when the table later changes.

**A number replaces the model default.** Keep the existing minimum of 2,000 characters
for an explicit whole number. `piece = 150000` means 150,000 even on a model whose
default is 100,000. Only the available prompt room after the existing reserves and
margin can lower that limit. Natural breaks, a last piece or a short file can of course
give a smaller piece. There is no padding. Automatically calculated capacity may also
be below 2,000. Never clamp an explicit request to the model default.

Warn locally when the number the author wrote is strictly greater than the default for
that model, as described in section 8. The author can proceed. There is no second
setting to override a recommendation. The existing `piece` setting does that job.

**Other controls**

- **Advanced reference only.** The optional `buffer` setting defaults to 20 percent of
  the remaining capacity. Proposed spelling and range are a whole percent from 0 through
  99, with 20 meaning twenty percent. Zero still enforces the hard rule. Reject values
  that cannot express a usable fraction. Keep it out of the starter templates and the
  standard examples. Include it in the detailed settings reference so a careful reader
  can discover it without reading source. Preserve the CLI’s complete reference while
  keeping the introductory help short.
- Allow `boundary` on all three splits and `overlap` on `consecutive` and `files`.
  Retain the v1 half-piece bound on explicit `overlap`. With automatic or reduced sizes,
  the effective character capacity must also support the requested overlap and leave
  room for fresh text. Proposed handling is to reject an impossible setting in local
  preflight with a suggestion to reduce overlap. Never enter a loop making pieces
  consisting entirely of repeated text.

The old implementation deliberately required a size because a very small piece can mean
many paid calls. The decision here trades that requirement for per-model sizing, a
visible preflight estimate and a prominent dry-run recipe. A person who wants to hold
the cap constant across models can still supply one. Models may produce different cuts
if a cap is too large for one of them. Check the resulting pieces before treating the
experiment as a comparison at fixed boundaries.

### 7.5 When the arithmetic is only an estimate

The prompt for an initial independent reader is known before a call. The exact notes
from an earlier reader, discussion turns, reports and final answer are unknowable in
advance. The margin gives some headroom for later context. Rebuild and check each
actual prompt as v1 does. Never truncate a shared document, report, turn or answer to
pass the check.

Account for the shared block in all three places that consider the final reader’s room.
These are the estimate in preflight, the discussion’s decision about starting another
round, and the actual call. Honor the opt-out in all three. The fixed part of the final
prompt can itself be too large. Where that is certain from the local inputs, fail early.
Where only the estimated length of reports threatens the limit, keep the current warning.
One attempt to solve final overflow by making pieces smaller could create more reports
and make the problem worse.

If fixed material leaves no capacity for evidence, or even the smallest unit with its
necessary heading cannot fit, stop during preflight. A README that is itself larger than
the window cannot be given in full to every reader. Tell the author which local input
needs attention. The choices include moving material to ordinary evidence, shortening
the reference, choosing a larger window or revisiting the completion budget. Automatically
summarizing that README would change the terms of the audit.

## 8. What the author sees before paying for a run

### Preflight and the dry run

Use the normal intake. From the harness directory, with the example folders described
in section 11 installed, an author should be able to start with

```bash
python3 bench_intake.py --help
python3 bench_intake.py examples/approvals gemma4-31b --dry-run
```

The second command should resolve pointers, read the selected cases, prepare the same
input representation and signed step code the real run will use, check the initial prompts
and describe the work. The dry run stops before submission. The ordinary run performs
the same checks before spending money. If a user starts several test folders together,
retain the intake’s existing policy of skipping a bad folder and continuing with the good
ones after preflight.

### Two warnings with different meanings

**The requested cap is above the model default.** Compare the author’s number with
each selected model’s recommendation before any case-specific reduction. Warn once
per affected model in that folder, in both `--dry-run` and regular preflight. For example,
`piece = 150000` in a sweep of DeepSeek and Gemma produces this warning for DeepSeek
alone.

```text
WARNING: piece = 150000 exceeds the 100000-character default for deepseek-v4-1-flash.
Readers have exhausted their reasoning budget on large pieces in previous runs.
Larger pieces may increase that risk. Continuing subject to the prompt size limit.
```

This warning concerns the requested setting. Show it even for short inputs or when
the buffered window would force smaller pieces. Suppress it for automatic sizing and
at or below the model’s default. Avoid claiming that this particular model failed at
this exact size. A model may have no history here at all. The warning alone never
blocks a run, even in strict mode.

**An ordinary file needs more than one reader.** For `files` with the default
`strict = no`, use the intake’s existing local warning path. Suggested wording, with
illustrative names and counts only, follows.

```text
WARNING: case_01, logs/chat.txt on example-model needs 3 pieces.
split = files will keep those pieces separate from the other evidence files.
```

Name the case, relative path and model. Let the author see the consequence for the number
of pieces before choosing whether to proceed. In a sweep it may concern just one model.
Emit the warning once per affected file and model for a preflight, including in `--dry-run`.
A repeated validation pass inside the intake should not produce a stream of duplicates.
With `strict = yes` the same need for subdivision is a local error. Explain that the
author can supply smaller files, adjust the size if room permits, or allow subdivision.
The above-default warning and the decision to cut a file are independent. A large file
can trigger subdivision at the default size. Conversely, a high cap can produce a
warning on a case where every file fits whole. There is no new confirmation prompt.

| What preflight observes locally | What the author gets |
| --- | --- |
| Explicit `piece` above a model’s default | Warn about reasoning risk for that model. Continue with the requested cap subject to fit. |
| A file needs several pieces with `files` and `strict = no` | Warn and continue. Count the actual pieces. |
| A file needs several pieces with `files` and `strict = yes` | Name case, file and model. Reject the test folder before any paid call. |
| Several ordinary files in `consecutive` or `interleaved` | Normal operation. Large inputs are the reason to use it. |
| A directory contains an invalid UTF-8 file or an empty file | Identify the input and reject the test folder. Skipping evidence could change the verdict. |
| The CSV names a missing case, a declared shared file is missing, or a case has only references | Reject the folder and identify the local problem. |
| The required common material leaves no usable room | Reject the folder. Repeating a shorter, silently edited reference would defeat the author’s request. |
| Expected reports might be too long for the final reader | Warn using the existing estimate. The actual reports may be shorter. |
| A later prompt really is too large inside the box | Apply the existing signed-plan behavior for that step. It never gets sent over the limit. |

There was a good reason to ask whether transparency settings affected this. The person
with the incoming files can see the file sizes. That person can compute the split and
the capacity of a known model without learning a single thing from a live audit. A party
who sees only the released answer has a different view. Sending that party a list of paths,
sizes, skipped records or warnings learned during the audit would change the release.

### Counts when the model changes

At the starting commit, `check_sizes` can use the smallest model window to check a fixed
split once. Using just the smallest model to select the pieces for everyone would defeat
automatic sizing. Compute the split for the actual case and model in preflight and in its
audit. Preserve the existing estimates, including the effects of repetitions, retries and
discussion, with the new counts. Do not multiply one model’s answer by the number of
models when the underlying counts differ.

For one execution let `p` be the number of pieces, `r` the maximum discussion rounds
(zero without discussion), `f` one for a final reader and zero for rules, and `t` the
configured additional retries. The existing upper bound for planned calls is

```text
1 + (p + p × r + f) × (1 + t)
```

The leading one is the scope check. Sum over the requested model/case pairs and repeats.
For a case with four pieces on one model and two on another, a final reader, zero retries
and no discussion, the upper bound is six plus four, or ten. A shared block consumes
room but adds no independent call. A quiet chat can stop early. This arithmetic describes
what the local input could require, without measuring calls inside the box.

## 9. What stays inside the signed audit

The box accepts one string from each party. A directory of 400 files still supplies one
lab input. The auditor’s request still occupies its own slot. The intake can assemble the
files and perform a local rehearsal. The agreed Split program inside the box makes the
actual pieces. The parties sign the plan, including its code, wording, settings and model.
The submission carries the evidence under the existing binding to that plan.

- Keep the scope check and the existing output filter. Route the answer through the same
  schema and release rule for a single piece, many pieces, a discussion or a rule.
- Encode directory membership and path names unambiguously in the lab input. Keep the
  policy, staff list and other evidence out of public plan descriptions, embedded settings
  and source templates. The signed rule can say “the files under `shared/`” without
  recording the directory’s actual contents in the plan.
- Use the model and context settings carried by the plan. Keep prompt construction in the
  shared plan code and use it in local preflight. The remote steps need neither access to
  the author’s filesystem nor access to environment variables to guess a window.
- Preserve the existing failure and partial-reading rules, including the case where no
  reader returned a usable report. A final reader with a directory and no reports still
  cannot make an audit of the missing evidence. Dynamic notes and discussion inputs
  continue through the existing per-call fit check.
- Add no outward signal from the box. That includes response fields, a more specific
  remote error, a public ledger entry, new logging, counts, timings and diagnostic
  callbacks. Derive both warnings and the strict-mode error entirely from information
  already available to the intake. There is no need for a new step output containing
  an explanation of a cut or a list of matches for a quotation.
- The research replica already exposes intermediate results in transparent operation.
  Existing internal step data must suffice. Avoid expanding that interface or copying
  raw shared material into other result fields. An audit and its grading must still work
  when the harness has only the permitted final answer and intermediate coverage is
  unknown. Use synthetic examples for any demonstration of the transparent replica.

The distinction between a local warning and a diagnostic from a running plan is part of
the design. A separate project concerning transparency and production can revisit which
existing signals to close. This feature requires no new box endpoint, model capability,
CLI protocol, signing key, approval step or server-side logging facility.

## 10. Implementation notes for a small change

The specification carries the discussion so the implementation can stay short. There is
already a way to carry files, a way to put shared material into the reader prompt, a way
to execute the very same Split step in preflight and a way to print a warning. Start there.
An early guess of a few dozen lines applied to adding one named shared file to two split
options. The discussion subsequently added directory input, per-model sizing, continuation
labels, a final-reader choice and subdivision. That estimate is a poor reason to compress
ordinary Python or skip the checks.

The following is a suggested route through the code at the starting commit. Prefer a
smaller change if it passes the same behavioral checks.

**Suggested order of work.** First make directory input, per-case references and the
final-reader switch work together for every split, including the quotation checks.
Next add model defaults, prompt sizing, the within-file cuts and their strict alternative.
Then finish the end-to-end checks, maintained guides, help, examples and grading. Check
each change offline as it lands. The first stage alone would let a researcher start
testing shared context with explicit small pieces. That is a useful milestone. The
feature is complete only when the rest works too. Preparing the twelve existing exports
for a comparison is a separate data task described in section 13.

### 10.1 Read the case once in one well-defined form

In [`bench_intake.py`](../../harness/bench_intake.py), `chunking_of` currently decides whether to
expect a directory from `split == "files"`. `case_data`, `fill_plan` and `audit_lane` also
make assumptions tied to that choice. Change those assumptions together. A test passing
preflight and subsequently trying to open an absent `<id>.md` in the real run would be
an easy partial implementation.

Keep a plain export on the plain path. For a directory, reuse the existing ordered JSON
list of names and texts from `case_files` and `upload_of` in [`chunking.py`](../../harness/chunking.py).
Relative paths can express both nested membership and the reserved directory. Make the
input form explicit to the signed code. A plain text export that happens to be valid JSON
must still be read as an export. A per-case flag in the existing settings or an equivalent
unambiguous encoding is sufficient. No heuristic should inspect the first character of
somebody’s evidence to decide its format.

The batch copy, actual upload, artifact reference, plan’s data description and dry-run plan
must agree on that form. V1’s directory description promises one piece per file. It needs
new wording. Keep the batch and ordinary one-pass records usable. Preserve older saved
plans, logs, answers and ledgers as historical records.

### 10.2 Adapt the existing Split program

In [`chunk/split.py`](../../harness/chunk/split.py) separate the references from ordinary sources
before assigning piece numbers. The existing convention reserves entry zero for a shared
block. A deterministic rendering of several labeled references in that block is enough.
Ordinary pieces start at one. A single shared document and the equivalent one-document
directory should travel through the same downstream code.

Carry provenance while cutting. A label can be rendered from the relative path of a
source span. Reconstructing provenance later by parsing the combined human-readable
text breaks on exactly the exports that already have similar headings. Reuse the existing
line, boundary, overlap and interleaving logic. The fallback for an oversized separate file
can call the same consecutive splitter on that one source. Start with a fresh overlap
state per file. Test the whole file against both limits before cutting. In strict mode
enforce the same one-piece requirement in the signed rule and the local rehearsal.
Keep any detailed diagnostic local. A failure inside the box follows the usual path.

Keep the sizing calculation in the existing executable plan code. Calculate the case’s
fixed prompt cost and then cut against the available budget. A practical way to avoid a
circular dependency on the eventual piece count is to reserve conservative heading widths
and verify the actual prompts after numbering. Another is to refine only a candidate
that does not fit. Either approach must terminate, leave room for fresh text and produce
the same result for the same input in both executions. Avoid repeated full re-encoding
of the entire export for every line.

### 10.3 Reuse the prompt builders

[`chunk/common.py`](../../harness/chunk/common.py) already extracts entry zero and supplies it to
`reader_start`. [`read.py`](../../harness/chunk/read.py) and [`discuss.py`](../../harness/chunk/discuss.py)
already use that path. Keep the material in one place. Give [`final.py`](../../harness/chunk/final.py)
access to the shared block from the existing Split output and use the same formatter when
the option allows it. There is no need to append the directory to each reader’s report.
Doing that would send the final reader a staff list once per piece and quickly consume
the very room we were trying to conserve.

Check `final_prompt` at all its call sites, including the preflight estimate and the chat’s
room calculation. Check the prose in [the reader wording](../../harness/chunk/wording/reader_start.txt),
[the final wording](../../harness/chunk/wording/final.txt), the reading tasks and the step descriptions.
Several statements that the reader sees only its piece or that the final reader has no
records become misleading in the presence of reference material. Preserve single-pass
template filling. A literal `[[PIECE]]` or `{data1}` in a reference should reach the reader
as written.

For `passages`, adapt `mark_passages` and the [passage task](../../harness/chunk/wording/read_passages.txt).
Today [`read.py`](../../harness/chunk/read.py) passes only `piece["text"]` and writes the
marks back into the report. The transparent replica can copy that report into a trace.
Keep the new source-specific annotations local to prompt construction in the signed
discussion and final steps. Use the original structured inputs and deterministic cuts
to identify the spans in section 5.3. Never reconstruct them by trusting a heading in
a text string. Compute the marked copy once per consuming step and include it in that
step’s fit checks. Keep new matches and source names out of returned step data and
box logs. This needs no extra model call.

In the transparent harness, use the same function on the same sources and reader
reports when formatting the existing trace. Preserve the underlying results. Never
request another field or recover evidence by parsing a model’s words as source labels.
Check trace and prompt annotations against one another, including with the final
reference block withheld. Production must close access to intermediate results along
with the other transparent-mode facilities described in the maintainer’s guide.

### 10.4 Keep the configuration small

Use the existing options and settings tables and the preflight checks. Extend ownership
of `piece`, `boundary` and `overlap` to `files`. Scope `strict` to `files`. Handle `auto`
before numeric arithmetic on `piece`. V1 checks half the piece size while parsing a test.
With automatic sizing the actual size depends on the model and case. Do the part of
that check which needs the real capacity when the capacity is known.

In [`chunking.py`](../../harness/chunking.py), let `check_sizes` and `audit_steps`
use the same lookup when building `settings` for a model. Window size alone cannot
identify the model. Two models with identical windows can have different defaults.
Keep the author’s original choice for the local warning and resolve the numeric cap
for each model separately. Include that cap and the buffer in the signed settings.
Compute the case-dependent byte allowance inside the same Split code run in both
places. The box needs no copy of the recommendation table. A change to a future
default must have no effect on the execution of an already signed plan.

Retain one source of settings in `chunking.txt`. The CLI already supplies the model and
output budget. Avoid a parallel set of flags, a format version on every folder, a special
wrapper for experiments, a new dependency or a separate planning service. Keep the
test’s choices visible in the existing locally prepared configuration. Older records
may lack newer settings. Reading a historical record must not retroactively describe a
v1 final reader as having received the references.

The smallest implementation is the one someone can read from the folder through the
prompt and recognize in a check. Short, ordinary functions are preferable to an elaborate
set of abstractions or a few lines that hide the behavior in complicated expressions.

## 11. The documentation and examples are part of the feature

### 11.1 Help a person choose before teaching the file format

The confusion about `files` arose repeatedly even among people building the system.
Lead the CLI help and both user guides with the author’s decision. The following is
suggested copy for the short help.

```text
Have several large evidence files for one audit? Put them in bundles/<case_id>/.
List the case once in cases.csv. Put the reference documents for that case in
bundles/<case_id>/shared/ so every reader can use them.

consecutive   Read in order. Pack files together and split long files automatically.
interleaved   Spread parts from across the case among the readers.
files         Keep different evidence files apart. An oversized file is split on
              its own, with a warning before the audit. Set strict = yes to
              require exactly one piece per file or fail preflight.

Omit piece to use the model default or less if space is tight. A number overrides
the default. With files, piece, boundary and overlap apply within each file.
Try --dry-run with the model and settings you will use. Shared documents reach
the final reader by default.
```

The choice of split, read and recombine still belongs in `chunking.txt`. Show a copyable
three-line file near the beginning. Include the two-case directory tree from section 4,
a `cases.csv`, a drawing or worked explanation of what two different readers get, the
expected answers and the exact dry-run and run commands. Let an author hand the example
to a teammate without needing the design discussion.

In the [test-format guide](../test-format-documentation.md), teach the folder, cases,
pointers, presentation of references and preflight. In the [options guide](../chunking-options.md),
teach each option’s consequences, the detailed settings, sizing, interaction with discussion,
what can still fail and how to interpret an incomplete answer. In [`EXTENDING.md`](../EXTENDING.md)
explain the input representation and the common execution path. Update the relevant README
entry point, CLI descriptions and code comments. Retire claims that a size must always be
provided, that a directory requires `files`, that files are never cut, that nested folders
are always refused, or that the final reader can never see a reference.

In the detailed reference include the starting values, their limited evidence, where
maintainers can change them in `harness/chunking.py` and a mixed-model warning example.
Explain how to recognize a strict rejection, how overlap resets between files and how
`passages` distinguishes an event quotation from a reference quotation even when
`final_shared = no`. Explain why an input that fits can still exhaust the reasoning budget.

Leave the [December 1 spec](chunking-spec.md) intact. Its rejection rule is valuable
history. Someone should be able to understand why an old test asserted that rejection and
why the corresponding check changed. Keep the advanced margin out of the normal walkthrough.
The point of the first example is that someone can run an audit without first studying
the arithmetic.

### 11.2 Tiny enough to read, complete enough to run

Ship self-contained synthetic tutorials under `harness/examples/` as part of the reusable
harness. The example source, tiny data, staff lists, questions, schemas, grader and expected
answers belong together. Keep generated runs, traces, model outputs and research inputs in
the results workspace. A user should be able to copy a tutorial from the code checkout,
edit two lines and have a new test.

A first question can be almost comically easy. Ask “Did Bob write at least one line?”
Two lines of input are quite enough for somebody to see what the audit is supposed to do.

```text
Bob: Hello.
Joe: Good morning.
```

The author’s `audit_agreement.txt` defines an authored line and what counts as Bob.
The `output_instructions.txt` asks for a JSON object with the single boolean field
`bob_wrote`. Here is the entire `schema.json`.

```json
{
  "type": "object",
  "properties": {
    "bob_wrote": { "type": "boolean" }
  },
  "required": ["bob_wrote"],
  "additionalProperties": false
}
```

The expected answer is `{"bob_wrote": true}`. Include a second tiny case with only Joe
and check `{"bob_wrote": false}`. A dry run can establish that the files and prompts fit.
It cannot establish that the example grades a positive, a negative and a missing answer
correctly. Check the grader separately and exercise a complete run with a stand-in.

For the shared-context version, give the model an actual reason to consult the reference.
Here is a proposed example called `who-wrote`.

```text
who-wrote/
    audit_agreement.txt
    output_instructions.txt
    schema.json
    grader.txt
    grade.py
    cases.csv
    chunking.txt
    bundles/
        north/
            shared/
                README.md
                staff.md
            morning.txt
            afternoon.txt
        south/
            shared/
                accounts.txt
            morning.txt
            afternoon.txt
```

The agreement asks whether Bob wrote a message in the ordinary message files. Only the
author ID at the start of a message counts. A mention of Bob in a staff directory is
insufficient. Both cases have the same two ordinary files. For this demonstration make
`morning.txt` contain `u7: Hello.` and `afternoon.txt` contain `u9: Good morning.`

| Case | Contents of the case references | Expected `bob_wrote` |
| --- | --- | --- |
| `north` | README explains the ID convention. Staff list maps `u7` to Bob and `u9` to Joe. | `true` |
| `south` | Accounts list maps `u7` to Alice, `u9` to Joe and `u8` to Bob. | `false` |

Use `split = files` with `read = findings` and `recombine = final reader` to demonstrate
two real pieces per case with just two lines. Both north readers get both north references.
Both south readers get just their own accounts list. The final reader for each case gets
its own references. Four initial readers and two answers are enough to make the concepts
visible. A second variation can use `consecutive` to show that two input files may share
a single piece. A third can use the final-reader opt-out with otherwise identical inputs.

Keep several examples that a person can run, rather than one example containing every
possible setting. The following is a suggested way to cover the interface with little data.
The exact tutorial names and grouping are implementation choices.

| Tutorial | What a reader can learn from it |
| --- | --- |
| Two-line one-pass audit | Required parts, a positive and a negative, one output schema, grading. |
| `who-wrote` | Two independent case folders, multiple references, `files` and the final reader. |
| `approvals` | Automatic consecutive packing across nested files, per-case references, a continued file, a staff lookup and an allowed twin. |
| Ordered log variation | An explicit small `piece`, record boundaries, overlap, a reading task or sequential notes and optional hints. |
| Interleaved variation | Which parts reach the same reader, line origins, `summary` or `passages` and `keep`. |
| Discussion variation | A small number of rounds, a shared directory on each turn, retries and the final-reader opt-out. |
| Rule variation | `read = answer`, a boolean question, `combine bob_wrote = any true` and no final reader. |

Use a small index that tells authors where to find each setting, including `own task`,
agreement visibility, pointers and the original single shared file in the compatibility
reference. A few variants can point to common sources. Explain which sibling folders a
person should copy along with a variant. Keep at least one introductory example complete
on its own. Teach the difference between a reusable input and an example of an output.

A two-line file rarely triggers automatic subdivision. To demonstrate a real cut with
`consecutive`, a few kilobytes of harmless synthetic lines and `piece = 2000` suffice.
Keep a meaningful event near the cut and make the continuation visible. Use a small
simulated window or the same small `piece` to show an oversized file under `files`.
Run that fixture again with `strict = yes` to demonstrate the local error. There is no reason to
check a multi-megabyte filler dataset into a tutorial just to cross a real model’s window.

### 11.3 The grader is part of an example

A complete example needs a working `grader.txt` and the files its command uses. It should
be possible to explain the expected answer without a separate research checkout. Keep
answer keys outside `bundles/`. Read answers through the usual batch interface, handle
both true and false correctly, and preserve the distinction between a negative answer and
a missing one.

There is a concrete integration detail to check here. At the starting commit the intake
appends `--out <batch>` and runs the grader with `SLBENCH_REPO` as the working directory.
A line reading `python3 grade.py` does not automatically run a file beside `grader.txt`.
An early multi-file experiment produced answers while the local grading command could
not find its module. That is why merely demonstrating `--dry-run` is insufficient.

Make the documented example grade from the standard entry point. Use a small portable
grader and the simplest way to resolve it from the copied example. Preserve existing
research graders’ working-directory assumptions. For example, an explicitly local
script path such as `python3 ./grade.py` could resolve against the prepared test when
the script is supplied there, with the ordinary legacy commands retaining their behavior.
That is an implementation suggestion to check against existing callers, not a decision
to add a general grader configuration system. Keep a machine-specific absolute path out
of tutorial files. The examples should be usable wherever the harness itself is set up.

## 12. Acceptance checks

Use the existing offline checks and a stand-in for model replies. A passing run of the
old suite alone would demonstrate the old contract. Several current assertions encode
choices that were expressly reconsidered. Change those expectations deliberately and keep
the surrounding regression coverage.

Run the relevant checks from `harness/` in an environment with the project dependencies.

```bash
python3 bench_intake_check.py
python3 chunking_check.py
```

The chunking check reports when the box dependencies are unavailable. Exercise its full
offline box path with those dependencies installed before treating that part as covered.
The normal offline path uses a stand-in. The separate service check creates a plan on a
running service and serves a different purpose.

### 12.1 Start at the author’s folder

- Run the original one-pass fixture and compare the filled plan field for field. A folder
  with `chunking.txt` must still pass the guard against accidental one-pass execution.
- Exercise an old flat `.md` test and the existing hand-cut, named-reference form. Preserve
  the ability to read old batches. Show the changed final-reader default and the opt-out
  restoring the earlier visibility. Existing valid settings should be accepted.
- Use the two cases in section 4. Check the CSV order and selection, an unlisted third
  directory, unequal counts of references, a case with no references, a reference in a
  subdirectory and ordinary paths that share a basename. Verify no evidence appears
  in a different case. Repeat with sources provided through `pointers.txt`.
- Cover a missing listed case, a missing legacy file, ambiguous inputs, only shared
  files, an empty visible file, an undecodable file in a nested directory and one under
  `shared/`. Verify dot-prefixed files and directories are ignored. Check the local
  diagnostic and that no paid call starts for a rejected test folder.
- Inspect the upload the real intake would send, not just the list in the file walker.
  Exercise the ordinary run path with a stand-in, a dry run and the multi-folder path.
  A directory run must use the prepared input and matching plan for every case.

### 12.2 Check the evidence that actually reaches readers

- With enough room, two tiny files make one consecutive piece, with both relative paths.
  They make two distinct `files` pieces. With one enormous file and one short one, the
  former continues and the latter stays separate under `files`. Check the preflight
  warning and the actual number of readers.
- Put distinct short IDs in every record. Check every ID reaches the intended piece.
  For a consecutive split with zero overlap, recover all source text in order, accounting
  for generated labels and separators. For interleaving, check complete coverage, origins
  and ordering within each reader. With overlap, only the requested overlap can repeat
  ordinary evidence. Shared content is never an extra piece.
- Include a very long unbroken line, a file without a final newline, multibyte text, a
  source line imitating `==== another/file ====`, literal template placeholders, and two
  files of the same name at different relative paths. Verify continuing readers can tell
  which source they have. The algorithm must finish even at a tight limit.
- Capture every initial reader prompt, a reader’s second discussion turn, the revised
  notes prompt and the final reader prompt. Count each reference once per intended
  prompt. With the final-reader opt-out, check the raw reference block is absent there.
  Use reports that do not quote it so the assertion measures the correct thing.
- Check the rules path makes no final model call. Keep rejection of `notes` after an
  interleaved split and of `rule` with readers other than `answer`. Retain the fit matrix
  across all three split, six read and three recombination options.
- For `passages`, check quotations found only in the piece, only in a reference,
  in more than one source and nowhere. Include a legacy named file, whitespace changes,
  a paraphrase, a generated heading, a passage across two files, a gap between spans,
  another reader’s evidence and another case’s staff list. Inspect the discussion and
  final prompts for correct attribution. Keep unmatched text. With `final_shared = no`
  verify that a quoted line can be forwarded without the rest of the file.
- With `files`, use `piece = 2000`, a preferred boundary and a short overlap in two
  oversized files. Check that both sources start fresh, both are cut in order and no
  overlap crosses a file boundary. A short third file stays whole. Reject `strict` on
  the other splits, invalid yes/no values and `overlap` on `interleaved`.

### 12.3 Check the size calculation and the failure boundary

- Compare omitted `piece` with explicit `auto` and with a smaller numeric cap. Check the
  worked arithmetic in section 7, small and large configured margins, invalid values,
  multibyte inputs, overhead from labels and the change from nine to ten pieces.
- On all three splits check the 100,000 fallback, including a model without an entry,
  and the 150,000 Gemma exception. Give two models the same generous window. Check
  that `piece = 150000` replaces the fallback, produces one risk warning for that model
  and none for Gemma. Repeat with a small window that reduces the actual capacity.
  Check omission, equality, one character above the default and a tiny case. Compare
  dry-run and ordinary preflight warnings, including repeated validation of the folder.
  Verify a high cap alone passes strict mode. Verify the signed cap remains fixed if
  the recommendation later changes.
- Use two model windows, two different reference sizes and a sweep. Verify the actual
  split for each model matches that model’s rehearsal. Test the estimate with a repeat,
  a discussion and a retry. Never count the reference block as a reader.
- Under `files` check equality and one unit over each limit independently, including
  a file above the buffered byte target that would pass the bare window check. At
  equality keep it whole. Over either limit, verify subdivision and one warning per
  affected case, file and model with `strict` omitted or set to `no`. With `strict = yes`,
  check rejection before any paid call for the folder, even if a different model fits.
  Exercise the v1 rejection fixture both ways. An oversized reference that leaves no
  space fails in both modes. Check the hard prompt boundary with `buffer = 0` too.
- Confirm a bigger output reservation reduces the available input. Exercise an impossible
  overlap, fixed text that consumes the whole window and a final prompt whose fixed
  section alone is too big. Test an unexpectedly long generated answer separately.
- Leave the existing handling of `out of budget`, failed calls, retries, missing reports,
  discussion limits and partial results intact. No call with a prompt beyond the hard
  limit may reach the model. No earlier failure should turn into a confident answer
  derived solely from the common policy.
- Exercise the same audit with transparent step results present and withheld. The
  permitted answer must agree. Reproduce both warnings and the strict error without a
  submission. Inspect plan outputs, results, traces, logs and the ledger for any new
  information crossing the box boundary, including quotation matches and source names.
  Compare the local transparent trace with the annotated reports actually supplied to
  the discussion and final reader. With reports withheld, verify there is no trace
  reconstruction and no new request for intermediate data.

### 12.4 Check the teaching material as a user would

- Follow the documented commands from the stated directory. Exercise the examples with
  the same parser, intake, plan and grader paths used by ordinary authors. Check that the
  sample data are sufficient, pointers resolve, both expected answers grade correctly
  and a missing answer is reported as missing.
- Confirm the CLI and guides explicitly explain how several large files work with
  `consecutive` and how `files` isolates and subdivides them. Someone should be able to
  answer “which option do I use for a directory?” from `--help` alone.
- Check that the example tree contains only tiny reusable inputs and supporting files.
  Validate the example grader without relying on somebody’s private benchmark modules.
  Keep the examples in the harness distribution when code and run results live separately.

## 13. What we set aside, and why

| Idea considered | Why it was set aside or limited |
| --- | --- |
| A fourth split option devoted to shared context | The same reference material is useful with all three ways of splitting. A fourth option would force the author to choose between two independent decisions. |
| One mandatory shared document per case | Authors already have separate files. Concatenating policies, lists and a README by hand is unnecessary work. The old single-file syntax remains useful for existing tests. |
| A list of names shared by all cases | The files and their names vary by case. A local directory expresses the scope directly. |
| Inferring the case list as well as the files | The CSV already lets an author order and select cases. Implicit case discovery would add a second convention. |
| Giving only the first reader the policy | Readers far from the beginning of the export would have to guess the rule or hope another reader passed it on. Overlap near a cut rarely solves that. |
| Always withholding the references from the final reader | It can need the same mapping to justify a decision. Preserve the old visibility as an explicit experiment. |
| Always requiring the final reader to take the references | Some comparisons deliberately test what survived the reports alone. Space in the final prompt also matters. |
| Beginning a new consecutive piece at every file | A collection of tiny files would force a reader per file. The `files` option already offers that separation. |
| Always refusing an oversized ordinary file | Source separation alone is useful. Warn and subdivide by default. Keep refusal available with `strict = yes` for hand-cut experiments. |
| Relying on a warning alone for hand-cut experiments | An unattended run could finish and tally several votes for one file before anyone sees the warning. |
| Treating a reference quotation as missing or searching the entire prompt | The former loses supporting evidence. The latter can validate the question, generated headings or text spanning different sources. |
| Silently skipping unreadable inputs | A missing record could reverse a finding. Preserve rejection of unsupported evidence. |
| Giving the model an approximate tokens-per-character ratio | The mix of scripts, source code and logs varies. Use the same conservative byte rule on both sides of the boundary. |
| Filling the window after the 20% margin | A million-token window can still yield several hundred thousand characters per reader. Readers have exhausted their completion budgets on much smaller pieces. |
| Increasing the percentage alone | It would shrink already tight inputs while letting the starting size grow with the largest windows. The margin reserves prompt room. The character cap limits the initial workload. |
| Deriving a character ceiling from the completion budget | Gemma read all 180 pieces at a 150,000-character cap with 16,000 completion tokens. DeepSeek lost 13 with twice that token budget. These trials give no reliable ratio across models. |
| Enforcing recommendations on explicit requests | Large pieces are legitimate experiments. Warn locally and let `piece` override the recommendation within the prompt limits. |
| Making the margin another introductory decision | Most authors should be able to choose three options and start. Document tuning in the detailed reference. |
| A model-directed splitter or a calendar-aware merge | Both require semantic decisions about the evidence. A deterministic folder convention solves the immediate problem with much less machinery. |
| A new hierarchy of final readers | A very large number of reports can still exceed the final reader’s window. This needs its own design for what is preserved at each stage. |

### Preparing the twelve existing exports for a comparison

The twelve large cases came as twelve flat exports. In each, lines such as
`==== policy/approvals.md ====` are part of the text. Putting the original export
beside an empty `shared/` directory would give readers no references. Copying just
the policy into `shared/` while leaving it in the export would show it twice to some
readers and change the evidence being compared.

**Prepare a separate, one-time conversion script for these exports before running
the comparison.** Keep it with the research inputs. The general harness continues to
accept a flat export literally. It must never interpret arbitrary text as a trusted
path or decide by filename that a document belongs in `shared/`.

1. Work from copies into a new test tree. Keep the original exports and the earlier
   hand-cut trial intact. Preserve the twelve case IDs, CSV order, agreement, schema
   and grading arrangement. Keep answer keys outside the inputs.
2. Recognize the known export headings in this script only. Review the sections for
   each case and explicitly select its README, applicable policies and staff lists.
   Cross-check against that case’s previously prepared `00-shared.md` where available.
   The combined reference is a check on the selection. Do not add it as a second copy.
3. Write those documents once under that case’s `shared/`. Write the remaining evidence
   in original order under the same case, using ordered names if needed. Preserve the
   source identity and account for any preamble. Reject ambiguous headings, unsafe
   paths and collisions before writing over a file. Never pool cases.
4. Verify that each original section is accounted for exactly once. Reconstruct the
   source order and compare the text, accounting explicitly for any replaced headings.
   Confirm local dry runs include all twelve cases, each reference once per intended
   prompt and no reference in the ordinary pieces. Match the baseline cuts as closely
   as possible and record any differences before comparing grades.

This preparation belongs to the comparison. Keep the converted data and script out of
the tiny public tutorials. A person starting with real files needs no conversion.

### An experiment this design makes possible

Hold the question, model, answer budget, ordinary evidence, reading task and recombination
choice steady. Try one condition with the directory available only at its ordinary place
in the evidence, a second with the same material available to all piece readers, and
a third with it also supplied to the final reader. Keep the facts available in the first
condition. Deleting the staff directory would test whether the answer is knowable at all.

Use a cap small enough to keep the relevant log boundaries stable where possible. Moving
a reference out of the ordinary stream can change the cuts. Automatic sizing can also
change them as the fixed prompt grows. Check the actual assignments before claiming
only one variable changed. A particularly clean comparison is the second condition
against the third with the same initial reader inputs. Separate runs can still produce
different reports, so repetitions are useful.

Count detections, supporting facts and false alarms on the allowed twins separately.
Report partial and failed audits alongside the completed ones. An answer can look good
because the reader holding the exception never returned. A comparison that hides those
cases is of little help to a person deciding how to set up a real audit.

That is the reason to keep the machinery small and the examples explicit. The person
with a new collection of records should be able to decide what belongs together, place
the few documents everyone needs under `shared/` and see the proposed split before
paying for it. The interesting work then becomes finding out whether the resulting
audit can demonstrate what happened.
