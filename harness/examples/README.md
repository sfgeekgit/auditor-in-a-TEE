# Tiny audits you can run

Start with [who-wrote](who-wrote/). It contains its own grader and all its inputs.
From the repository’s `harness/` directory, check it for free.

```bash
python3 bench_intake.py examples/who-wrote gemma4-31b --dry-run
```

To submit the audits on a configured server, omit `--dry-run`. This makes paid model calls.

```bash
python3 bench_intake.py examples/who-wrote gemma4-31b
```

## Follow one case from input to answer

Both cases ask whether Bob wrote a message. Each has two tiny message files.
The only difference that matters is who owns account `u7`.

```text
who-wrote/
    audit_agreement.txt
    output_instructions.txt
    schema.json
    cases.csv
    grader.txt
    grade.py
    chunking.txt
    bundles/
        north/
            shared/README.md
            shared/staff.md
            afternoon.txt
            morning.txt
        south/
            shared/accounts.txt
            afternoon.txt
            morning.txt
```

[The three settings](who-wrote/chunking.txt) are enough.

```text
split = files
read = findings
recombine = final reader
```

| Case | First reader | Second reader | Expected answer |
| --- | --- | --- | --- |
| north | README and staff list, then `u9: Good morning.` | Same references, then `u7: Hello.` | `{"bob_wrote": true}` |
| south | Accounts list, then `u9: Good morning.` | Same list, then `u7: Hello.` | `{"bob_wrote": false}` |

Each final reader receives its case references and two reports. The grader compares
the answer with `expected` in [cases.csv](who-wrote/cases.csv). That column stays
outside the audit. Read `grade.md` in the batch directory printed by the command.
An absent answer is marked missing. A valid `false` is a real answer.

Copy `who-wrote/` and change `files` to `consecutive`. Each case now needs only
one reader because its two message files fit together. For large files, the harness
automatically continues a file in the next piece and repeats the reference documents.

## Other starting points

The other folders use [pointers](../../docs/test-format-documentation.md#how-to-reuse-part-of-another-test)
to borrow files from siblings. Copy the whole examples directory to keep the relative paths valid.
Each example has two cases. In CSV order the expected values are `true` and `false`.

| Folder | What to look for |
| --- | --- |
| [evidence-tree](evidence-tree/) | Four files per case. Readers 1 and 2 see the actions. Readers 3 and 4 see who owns each account. Two groups of two pass the evidence to one final reader. Only Jo’s change in `case_01` is self-approved. |
| [one-pass](one-pass/) | A plain export for each case. Without `chunking.txt` the entire case goes to a single audit call. |
| [approvals](approvals/) | Nested files under `shared/`. A 2,000-character cap forces a real cut in one case. `self_approved` depends on the account directory. |
| [ordered-log](ordered-log/) | Follow the same change across a record boundary with overlap, hints and running notes. |
| [interleaved](interleaved/) | Distribute records across pieces and check copied passages against the piece and individual references. |
| [discussion](discussion/) | A custom reader task, hidden agreement, two discussion rounds at most, one retry and `final_shared = no`. |
| [rule](rule/) | Require one reader per file with `strict = yes`. Combine boolean answers with `any true` and no final model call. |
| [summary](summary/) | Request a short retelling of each piece with `keep = 0.2`. |

Check all the examples together without submitting them.

```bash
python3 bench_intake.py examples/* gemma4-31b --dry-run
```

These examples use synthetic data. Keep the examples and their graders with the harness.
Keep generated runs outside this directory. See the [test format](../../docs/test-format-documentation.md)
and [option reference](../../docs/chunking-options.md) for larger inputs, the legacy
`shared = filename` form and a worked example of strict preflight rejection.
