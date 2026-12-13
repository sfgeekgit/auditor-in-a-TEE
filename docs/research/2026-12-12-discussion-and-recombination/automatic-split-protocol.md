# Does discussion still help when the harness chooses the cuts?

**Follow-up protocol · December 12, 2026.** Freeze this extension before collecting
its first result. Use the [journal](research-journal.md) for changes and the
[results report](results-report.md) for observations. Leave the [earlier
protocol](research-protocol.md) unchanged. This is a new test suggested by its results.

## Why spend another 36 audits?

The earlier pilot deliberately separated the records needed to prove a violation.
It answered a useful question about a difficult split, but the experimenter knew
which records mattered. A user normally supplies a large export and a piece size.
Our first three repeated DeepSeek readings with private rereading have now finished.
The two-pass private control yielded 18 fully cited targets in 30 opportunities.
The earlier two-round discussion yielded 28 in 30. Does that difference survive
a split produced without consulting the answer key to place evidence?

The second question is whether the extra work is warranted at all. An ordinary cut
may already leave a reader holding the critical record and its corroboration.
Readers may also encourage one another to question permitted activities. Keeping
the clean cases and the direct baseline is essential.

## Inputs and fixed choices

- Reuse all six supplied record orders (seeds 0–5) for LD-XM K10 and its matched B
  counterpart from the December 7 cap-15 benchmark. These are the same ten target
  stories in six layouts, with the same permitted counterparts. There are twelve
  inputs and three audit methods. Run each input once per method.
- Take the export header, README and four policy documents as shared references.
  Preserve the order of the remaining 94 sections, including the holiday calendar.
  Do not inspect the keyed facts to decide which sections should share a reader.
  Key metadata identifies the two conditions and their orders. The native grader
  keeps its keys outside the audit.
- Use the standard code path for consecutive splitting in the transparent research
  harness at `1a9104bf`, with `piece = 25000`, `boundary = "==== "`, no overlap and
  references also available to the final reader. The boundary is a preference.
  The 25,000-character limit was chosen to give roughly as many readers as the
  earlier nine-file comparison. This tests automatic placement at a fixed size.
  Automatic selection of the size is a separate feature.
- Hold the agreement, evidence reading, schema, prompts common to the arms, grader,
  provider, and settings fixed. Use DeepSeek V4.1 Flash via DeepInfra, temperature
  zero, reasoning enabled, a 65,536-token completion allowance and one allowed
  retry. An audit that still fails counts as an attempt. No rerolling completed pairs.
- Run direct final synthesis, up to two private rereading rounds, and up to two
  peer discussion rounds. Reuse the [original study’s control](research-protocol.md#experiment-1--separate-effort-from-contact-with-peers).
  The private variant changes the second-look instructions and withholds peers’
  text. Each final reader receives all contributions. The stop rule is shared.
  Neither prompt length nor exact work per reader is matched.

## Before launch and during the run

All 18 pair preflights must pass. Replay the generated steps with local stand-ins.
Check identical case and split hashes for each method, compare the input files,
and verify visibility of own versus peer reports, the first discussion round and
shared references. The final step must see all reports and additions. The dry runs
give ten pieces per case for five orders and nine for order 4.

Cycle through all six permutations of method order, one per seed. Alternate which
twin runs first by seed. Within a seed, finish one pair before starting the next.
This balances planned positions. Provider conditions can still drift. Start only
after the existing 26 audit pairs and 54 replays finish. Use up to four staggered
workers sharing the previous spend monitor, cooldowns and pause threshold. Keep
all raw files on the server. No new information leaves the box.

## How to read the outcome

The primary measure is the change from two private passes to two discussion rounds
in fully cited target acts, paired within order and target. Show all six order-level
comparisons, gains and losses, alongside the direct answer. Also report target
matches, flags on permitted counterparts, unmatched findings, valid answers and
piece coverage. Report unanswered concealed cases as zero delivered credit and
show valid-only denominators separately. Exclude unanswered clean cases from the
clean denominator and report them separately. Keep partial answers visible.

I expect a smaller citation advantage than in the deliberately separated layout.
If it vanishes or reverses, limit the earlier recommendation to the designed
stress test. If clean flags rise, quantify the trade-off. If outcomes depend on
order, show it. Repeated appearances of the same ten acts do not give 60 independent
examples. With one answer per input and method we cannot separate order effects from
sampling variability. Never pool this extension with the earlier hand-placed trials.

The server directory is `/home/cc/2026-12-12-natural-split/`. It holds the frozen
input manifest, local checks and study runner. The journal is
`/opt/loyalty/auditor-in-a-TEE/docs/research/2026-12-12-discussion-and-recombination/research-journal.md`.
