# How to write an audit test

Create one named folder per test. A test can cover several cases that use the same audit agreement and answer format.

**Status:** The harness supports `pointers.txt` for sharing files between tests. The name `chunking_hints.txt` is reserved for future use. You may include it now, but the harness ignores it until chunking is available. Both files are optional. Existing tests work as they are.

## What goes in the folder

Supply these six parts, either directly or by pointer:

- `audit_agreement.txt` — Give the auditor its question, the scope of the audit, and the rules for deciding what counts as a violation.
- `output_instructions.txt` — Describe what the auditor should include in its final answer.
- `schema.json` — Define the same answer as a JSON object using the schema features the harness supports.
- `cases.csv` — Include a header with a `case_id` column and at least one case. Give each case its own ID.
- `bundles/<case_id>.md` — Supply one text file of evidence per case. Its filename must match the case ID, including spelling and capitalization, followed by `.md`.
- `grader.txt` — Give the command that grades the answers. Omit `--out`; the harness adds it with the batch path. Include any answer keys or other files your grader needs. Only the grader sees those files.

## How to reuse part of another test

To try a different audit question on the same data, create a second folder with its own agreement. Point to the parts it shares with the first test. Each variation is then a test you can name and run separately.

For example, if the original folder is a sibling named `baseline`, the new folder can reuse its case list and all its evidence with these two lines in `pointers.txt`:

```text
cases.csv = ../baseline/cases.csv
bundles = ../baseline/bundles
```

Each line reads `destination = source`. Use forward slashes on both sides.

- The **destination** is where the part belongs inside this test. It can name a whole folder or one file, such as `bundles/case_07.md`. Absolute paths and `..` are invalid here. Supply each destination once, either in the folder or by pointer.
- The **source** is a path relative to the original folder containing `pointers.txt`. It may use `..` to reach a sibling. Absolute paths are invalid. Point directly to an existing file or folder. The harness does not follow a second test's pointer to find it.
- Blank lines and lines starting with `#` are ignored. The harness checks pointers before any paid call. A mistake stops the run and the error names the line to fix.

The harness copies shared parts into the batch folder under their destination names and keeps `pointers.txt` there as a record of their sources. Use that complete batch copy if your own tool needs all the inputs together. A folder used only to store shared parts can stay out of the list of tests to run.

## Optional guidance for chunking

Use `chunking_hints.txt` for plain-English advice that will help when the evidence is read in pieces. For example: “An exception may appear in a later thread. Keep the thread ID and effective date with the passage it explains.”

Write hints that apply however the evidence is chunked. How a test is chunked will be declared in the test folder, in one more optional file that is not defined yet. A folder without that file runs in one pass, as today. If a rule changes the verdict, put it in `audit_agreement.txt` so it applies to every run.
