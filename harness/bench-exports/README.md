# Record exports stored once

This folder holds the record exports (the `bundles/` of a batch) for batches whose
folder in `harness/bench/` has an `exports.txt` and no `bundles/` folder.

Many batches audit the same export under different chunking settings. Keeping a copy
in every batch folder would repeat the same files dozens of times, so each distinct
export is stored here once.

- Each subfolder is named by the first 16 hex digits of a SHA-256 hash of the export's
  contents (for a folder: the hash of the sorted list of relative paths and file hashes).
- A batch's `exports.txt` has one line per case, in the same `name = relative path`
  form as `pointers.txt`:
  `bundles/<case> = ../../bench-exports/<hash>/<case>`
- To see what a batch read, follow those lines. To rebuild a batch's `bundles/`
  folder, copy each named export back under that name.

Older batch folders keep their own `bundles/` and have no `exports.txt`. They were
left as they were. Nothing here is read by the harness when it runs an audit; these
are records of past runs.
