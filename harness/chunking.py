#!/usr/bin/env python3
"""Chunked audits: everything the harness does about chunking outside the box.

A test folder may hold one more optional file, chunking.txt. It names one choice each for how to
SPLIT the data into pieces, how the readers READ their pieces, and how the results are RECOMBINED
into the audit's answer. bench_intake.py runs such a folder as a chunked audit: still one signed
plan per case, in which the one query step of plan_bench.yaml is replaced by the steps that this
file writes (Split, Readers, Final Reader). A folder without the file runs in one pass, as before.

This file holds: the table of options and the fit check; the reading of chunking.txt
(read_method); the size checks made before any paid call (check_sizes); the plan steps
(audit_steps); and what is read back from the box afterwards for the records (read_trace,
write_trace, totals). The code that runs inside the box is in chunk/ (see chunk/common.py). The
design, the reasons and what is deliberately not here: docs/EXTENDING.md, "Chunked audits". The guide
to the options: docs/chunking-options.md. The spec this was written from: docs/specs/chunking-spec.md.

THIS BUILD IS THE TRANSPARENT MODE. The coverage, the chat summary, the failure reasons and the
trace files exist only because this replica returns every step's raw output. On private data none
of them may exist; production must close the step outputs, and then read_trace finds nothing and
everything else still works (the intake never needs the trace).

Not here, on purpose, do not add: a command-line flag for anything about the mix (one setting
would have two sources), named methods that bundle the three choices, a guess at tokens per
character, or silently dropping evidence to make a prompt fit.
"""
import json, textwrap
from collections import Counter
from pathlib import Path

CHUNK = Path(__file__).resolve().parent / "chunk"
COMMON = (CHUNK / "common.py").read_text(encoding="utf-8")
PIECES = (CHUNK / "pieces.py").read_text(encoding="utf-8")
common = {}                                  # the functions of chunk/common.py, the same text the box runs
exec(compile(COMMON, "chunk/common.py", "exec"), common)
exec(compile(PIECES, "chunk/pieces.py", "exec"), common)
TREE = (CHUNK / "hierarchy.py").read_text(encoding="utf-8")
exec(compile(TREE, "chunk/hierarchy.py", "exec"), common)
FIXED_STRINGS = common["FIXED_STRINGS"]      # the five ways plan code ends a case; written once, in chunk/common.py

# How many model calls one chunked audit keeps open at once. Why four: OpenRouter sets the worst-case
# cost of every call in flight against the account's credit, and twelve calls at once on an expensive
# model once used it up (docs/EXTENDING.md, "Twelve folders at once"). Four at once on one model has been
# safe. One chunked batch therefore loads the shared key about as much as four ordinary batches.
READERS_AT_ONCE = 4
# The size rule's allowance, in tokens, for what a provider adds around a message.
FRAME_TOKENS = 200
# Starting points from a few runs. A reader can exhaust its reasoning budget even when its input fits.
DEFAULT_PIECE = 100_000
MODEL_PIECES = {"gemma4-31b": 150_000}
# What the wording asks the readers to write, in characters. Used only for the estimates printed
# before a run (and, from the group chat on, for deciding when a chat is full). If a wording file
# changes the number of words it asks for, change the matching number here.
REPORT_CHARS = 3000        # about 400 words (read_findings.txt); for `own task` the same number is a plain guess
MESSAGE_CHARS = 1000       # about 150 words (discuss.txt): one message in a group chat. Decides when a chat is "full".
NOTES_CHARS = 10000        # about 1500 words (read_notes.txt): the running notes

# The options. Each says what it needs from the step before it and what it gives to the step after
# it, including "reports" (independent reports) and "pieces" (one text per piece), "in order" (the pieces follow the order of the
# data), "words" (text a reader can read), "answers" (per piece, an answer in the audit's own
# format). The fit check, the reading of chunking.txt and --help are all made from this table, so
# they cannot disagree. To add an option: an entry here, its code or wording in chunk/, a check in
# chunking_check.py, and its entry in docs/chunking-options.md. Nothing else changes.
OPTIONS = {
    "split": {
        "consecutive": {"needs": [], "gives": ["pieces", "in order"],
                        "says": "pack one or many files in order and split long files automatically, with optional overlap"},
        "files": {"needs": [], "gives": ["pieces", "in order"],
                  "says": "keep files separate. Warn and subdivide an oversized file unless strict = yes"},
        "interleaved": {"needs": [], "gives": ["pieces"],
                        "says": "every k-th part of the data goes to the same piece, so each piece is a spread of the whole"},
    },
    "read": {
        "findings": {"needs": ["pieces"], "gives": ["reports", "words"],
                     "says": "each reader reports what its piece shows, for and against, and its open questions"},
        "evidence": {"needs": ["pieces"], "gives": ["reports", "words"],
                     "says": "findings, open links and contrary evidence with checked QUOTE: lines"},
        "own task": {"needs": ["pieces"], "gives": ["reports", "words"],
                     "says": "each reader does the task that the test's author wrote in reader_task.txt"},
        "answer": {"needs": ["pieces"], "gives": ["reports", "words", "answers"],
                   "says": "each reader answers for its piece using any case references, in the audit's own format"},
        "passages": {"needs": ["pieces"], "gives": ["reports", "words"],
                     "says": "each reader copies out, word for word, the passages that matter most; check copies against its piece and case references"},
        "summary": {"needs": ["pieces"], "gives": ["reports", "words"],
                    "says": "each reader retells its whole piece in fewer words"},
        "notes": {"needs": ["pieces", "in order"], "gives": ["words"],
                  "says": "the readers work one after another and keep one set of notes, rewritten after every piece"},
    },
    "recombine": {
        "final reader": {"needs": ["words"], "gives": [],
                         "says": "one final reader answers the audit from what the readers handed forward"},
        "hierarchical": {"needs": ["reports"], "gives": [],
                         "says": "merge adjacent reports only as needed to fit or meet group_size, then one final reader"},
        "discussion": {"needs": ["words"], "gives": [],
                       "says": "group chat: the readers talk in rounds, each with its own piece again, then a final reader answers"},
        "rule": {"needs": ["answers"], "gives": [],
                 "says": "no model: the pieces' answers are combined field by field, by `combine <field> = <rule>` lines"},
    },
}
STEPS = ["split", "read", "recombine"]

# The settings. `of` lists the options a setting belongs to as (step, option); None means every mix.
# A setting given for a mix that does not use it is an error, not ignored, so that nobody believes it
# is in effect.
# A setting is a whole number with `low` and `high`, or one of `choices`, or a `share` (a number above 0
# and below 1), or a `text`. `default` None means required; a text that is not given is "".
SETTINGS = {
    "piece": {"of": None, "default": "auto", "low": 2000, "high": None,
              "says": "auto (default) or a cap in characters, at least 2000. Limited by available room"},
    "strict": {"of": [("split", "files")], "default": "no", "choices": ["yes", "no"],
               "says": "yes requires one piece per ordinary file or fails preflight. Default no"},
    "group_size": {"of": [("recombine", "hierarchical")], "default": 0, "low": 2, "high": None,
                   "says": "optional maximum reports per group and at the root (at least 2). Omit for automatic fit"},
    "recombine_window": {"of": [("recombine", "hierarchical")], "default": 0, "low": 1, "high": None,
                         "says": "advanced, smaller total window for hierarchy only, including the output budget"},
    "final_shared": {"of": [("recombine", "final reader"), ("recombine", "discussion"), ("recombine", "hierarchical")],
                     "default": "yes", "choices": ["yes", "no"],
                     "says": "send references to the final reader and any mergers (default yes)"},
    "overlap": {"of": [("split", "consecutive"), ("split", "files")], "default": 0, "low": 0, "high": None,
                "says": "how many characters of the piece before are repeated at the start of each piece, 0 to half of piece; default 0"},
    "boundary": {"of": None, "default": "", "text": True,
                 "says": 'a text that starts a line wherever a new record or section begins; cuts are placed at such lines where the '
                         'size allows. Written in double quotes if it ends in a space: boundary = "### ". Default none'},
    "shared": {"of": [("split", "files")], "default": "", "text": True,
               "says": "legacy single filename for split = files. For any split use a shared/ folder instead"},
    "keep": {"of": [("read", "passages"), ("read", "summary")], "default": 0.1, "share": True,
             "says": "the share of its piece that a reader hands forward, above 0 and below 1; default 0.1 (a request, not enforced)"},
    "rounds": {"of": [("recombine", "discussion")], "default": 10, "low": 1, "high": 50,
               "says": "the largest number of rounds of a group chat, 1 to 50; default 10 (a chat may end before it)"},
    "agreement": {"of": [("read", "own task")], "default": "shown", "choices": ["shown", "hidden"],
                  "says": "shown or hidden: whether the readers are shown the audit agreement (the final reader always is); default shown"},
    "buffer": {"of": None, "default": 20, "low": 0, "high": 99,
               "says": "advanced, percent of remaining input space to reserve (0 to 99, default 20)"},
    "retries": {"of": None, "default": 0, "low": 0, "high": 3,
                "says": "for every mix: how many more times a model call is made when it failed or ran out of budget, 0 to 3; default 0"},
}


# The rules of `recombine = rule`, one for every field at the top of the answer: `combine <field> = <rule>`.
RULES = {"any": "any <value>: that value if at least one piece gave it, else the value most pieces gave",
         "all": "all <value>: that value only if every piece gave it, else the most common of the other values",
         "majority": "majority: the value most pieces gave (a tie goes to the earliest piece)",
         "sum": "sum: for a number", "max": "max: for a number", "min": "min: for a number",
         "join": "join: for a list, the items of all pieces in order; for a text, the texts, each on its own line",
         "first": "first: the value of the first piece that has one"}


def read_rules(lines, schema):
    """The `combine` lines of chunking.txt checked against the test's schema.json. `lines` is
    {field: (rule text, line number)}. Returns {field: [rule, value]} in the order of the schema's fields,
    or one line naming the problem."""
    fields, combine = schema.get("properties", {}), {}
    for field, (text, number) in lines.items():
        where = f"chunking.txt line {number}: combine {field} = {text}: "
        if field not in fields:
            return where + f"the answer has no field {field}; its fields are {', '.join(fields)}"
        rule, _, value = text.partition(" ")
        value = value.strip()
        types = fields[field].get("type") or []
        types = types if isinstance(types, list) else [types]
        if rule not in RULES:
            return where + f"{rule} is not a rule; the rules are any <value>, all <value>, {', '.join(list(RULES)[2:])}"
        if (rule in ("any", "all")) != bool(value):
            return where + (f"{rule} needs a value, as in `{rule} <value>`" if not value else f"{rule} takes no value")
        if rule in ("sum", "max", "min") and not ("integer" in types or "number" in types):
            return where + f"{rule} stands on a number, and {field} is not one"
        if rule == "join" and not ("array" in types or "string" in types):
            return where + f"join stands on a list or a text, and {field} is neither"
        if rule in ("any", "all"):
            # The value as written, or as JSON (true, 3, null) when the field does not allow the text itself.
            candidates = [value]
            try:
                candidates.append(json.loads(value))
            except ValueError:
                pass
            allowed = fields[field].get("enum")
            if allowed is not None:
                candidates = [c for c in candidates if json.dumps(c) in [json.dumps(a) for a in allowed]]
                if not candidates:
                    return where + f"{value} is not a value that {field} allows ({', '.join(json.dumps(a) for a in allowed)})"
            elif "string" not in types and len(candidates) == 2:
                candidates = candidates[1:]
            value = candidates[0]
        combine[field] = [rule, value if rule in ("any", "all") else None]
    for field in fields:
        if field not in combine:
            return f"chunking.txt: no combine line for the field {field}; recombine = rule needs one line for every field of the answer"
    return {field: combine[field] for field in fields}


def needs(method):
    """The settings this mix uses."""
    return [name for name, s in SETTINGS.items() if s["of"] is None or any(method[step] == option for step, option in s["of"])]


def read_method(folder):
    """What the folder's chunking.txt says. None when there is no such file (the test runs in one pass);
    the mix as a dict with every default filled in when the file is good; else one line naming the problem."""
    path = Path(folder) / "chunking.txt"
    if not path.exists():
        return None
    values, at, rules = {}, {}, {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, equals, value = (part.strip() for part in line.partition("="))
        name = " ".join(name.split())
        where = f"chunking.txt line {number}: "
        if not (name and equals and value):
            return where + "expected 'name = value'"
        if name.startswith("combine ") and name[8:] not in rules:
            rules[name[8:]] = (" ".join(value.split()), number)
            continue
        if name not in STEPS and name not in SETTINGS:
            return where + (f"{name} is not a line of chunking.txt; the lines are {', '.join(STEPS + list(SETTINGS))}, combine <field>"
                            if not name.startswith("combine ") else f"{name} is given twice (first on line {rules[name[8:]][1]})")
        if name in values:
            return where + f"{name} is given twice (first on line {at[name]})"
        values[name], at[name] = value, number
    for step in STEPS:
        if step not in values:
            return f"chunking.txt: no line for {step}"
        if values[step] not in OPTIONS[step]:
            return (f"chunking.txt line {at[step]}: {step} = {values[step]} is not an option; "
                    f"the options are {', '.join(OPTIONS[step])}")
    method = {step: values[step] for step in STEPS}
    for name, s in SETTINGS.items():
        owners = " and ".join(f"{step} = {option}" for step, option in s["of"] or [])
        if name not in needs(method):
            if name in values:
                step = s["of"][0][0]
                return f"chunking.txt line {at[name]}: {name} belongs to {owners}, not to {step} = {method[step]}"
            continue
        if name not in values or (name == "piece" and values[name] == "auto"):
            if s["default"] is None:
                step = s["of"][0][0]
                return f"chunking.txt: no line for {name} ({step} = {method[step]} needs it)"
            method[name] = s["default"]
            continue
        if "choices" in s:
            method[name] = values[name]
            if values[name] not in s["choices"]:
                return f"chunking.txt line {at[name]}: {name} = {values[name]} must be {' or '.join(s['choices'])}"
            continue
        if "text" in s:      # spaces around a value are dropped, so a text that ends in a space is written in double quotes
            quoted = len(values[name]) >= 2 and values[name][0] == values[name][-1] == '"'
            method[name] = values[name][1:-1] if quoted else values[name]
            continue
        if "share" in s:
            try:
                method[name] = float(values[name])
            except ValueError:
                method[name] = 0
            if not 0 < method[name] < 1:
                return f"chunking.txt line {at[name]}: {name} = {values[name]} must be a number above 0 and below 1"
            continue
        try:
            method[name] = int(values[name])
        except ValueError:
            method[name] = None
        if method[name] is None or method[name] < s["low"] or (s["high"] is not None and method[name] > s["high"]):
            limit = f"at least {s['low']}" if s["high"] is None else f"from {s['low']} to {s['high']}"
            return f"chunking.txt line {at[name]}: {name} = {values[name]} must be a whole number, {limit}"
    if method["piece"] != "auto" and method.get("overlap", 0) > method["piece"] // 2:
        return (f"chunking.txt line {at['overlap']}: overlap = {method['overlap']} must be a whole number from 0 to half of piece "
                f"({method['piece'] // 2})")
    # The fit check: everything an option needs must be among the things the step before it gives.
    for before, step in (("split", "read"), ("read", "recombine")):
        for need in OPTIONS[step][method[step]]["needs"]:
            if need not in OPTIONS[before][method[before]]["gives"]:
                what = {"pieces": "pieces", "in order": "the pieces in order", "words": "text to read",
                        "reports": "independent reports", "answers": "an answer per piece in the audit's own format"}[need]
                return (f"chunking.txt line {at[step]}: {step} = {method[step]} needs {what}; "
                        f"{before} = {method[before]} does not give that")
    # Combining by rule: one `combine` line for every field of the answer, checked against the test's schema.
    if rules and method["recombine"] != "rule":
        field, (text, number) = next(iter(rules.items()))
        return f"chunking.txt line {number}: combine belongs to recombine = rule, not to recombine = {method['recombine']}"
    if method["recombine"] == "rule":
        method["combine"] = read_rules(rules, json.loads((Path(folder) / "schema.json").read_text(encoding="utf-8")))
        if isinstance(method["combine"], str):
            return method["combine"]
    # The author's own task for the readers: there with `read = own task`, and only then.
    task = Path(folder) / "reader_task.txt"
    if method["read"] == "own task" and not (task.exists() and task.read_text(encoding="utf-8").strip()):
        return (f"chunking.txt line {at['read']}: read = own task needs the readers' task in reader_task.txt; "
                + ("that file is empty" if task.exists() else "there is no such file in the folder"))
    if method["read"] != "own task" and task.exists():
        return (f"chunking.txt line {at['read']}: the folder has a reader_task.txt, which only read = own task uses; "
                f"with read = {method['read']} it would not reach the readers")
    return method


def case_files(folder, shared=""):
    """Collect the visible UTF-8 evidence and references in case-relative path order."""
    folder, files = Path(folder), []
    if shared and (folder / "shared").is_dir():
        return f"bundles/{folder.name}/ uses both shared/ and shared = {shared}. Choose one", None
    for path in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        rel = path.relative_to(folder)
        if path.is_dir() or any(part.startswith(".") for part in rel.parts):
            continue
        name = rel.as_posix()
        where = f"bundles/{folder.name}/{name}"
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return f"{where} is not text (the files of a case must be UTF-8 text)", None
        except OSError as e:
            return f"{where} cannot be read ({e.strerror})", None
        if not text.strip():
            return f"{where} is empty", None
        files.append((name, text))
    if shared and shared not in [name for name, text in files]:
        return f"bundles/{folder.name}/ has no file {shared}, which chunking.txt names as the file every reader is given (shared)", None
    if not any(not common["is_reference"](name, shared) for name, _ in files):
        return f"bundles/{folder.name}/ needs at least one ordinary evidence file", None
    return None, files


def upload_of(files):
    """The one text the box is given for a case handed over as files: a JSON list of names and texts,
    which the Split step reads back exactly. The box takes one text from each party."""
    return json.dumps([{"name": name, "text": text} for name, text in files])


def read_texts(folder):
    """The author's texts that a chunked audit uses, as they stand in the folder (never edited)."""
    text = lambda name: (Path(folder) / name).read_text(encoding="utf-8") if (Path(folder) / name).exists() else ""
    return {"agreement": text("audit_agreement.txt"), "output_instructions": text("output_instructions.txt"),
            "hints": text("chunking_hints.txt"), "task": text("reader_task.txt"), "schema": text("schema.json")}


def settings(method, model_window, max_tokens, texts, model=None, directory=False):
    """SETTINGS of the plan's programs: the mix, the numbers of the size rule, the wording and the
    author's texts (`texts`, from read_texts). All of it goes into the signed plan."""
    wording = lambda name: (CHUNK / "wording" / f"{name}.txt").read_text(encoding="utf-8")
    task = {"own task": "read_own"}.get(method["read"], "read_" + method["read"])
    cap = method.get("piece", "auto")
    return {"split": method["split"], "read": method["read"], "recombine": method["recombine"],
            "directory": directory or method["split"] == "files", "strict": method.get("strict") == "yes",
            "buffer": method.get("buffer", 20), "final_shared": method.get("final_shared", "yes") == "yes",
            "piece": MODEL_PIECES.get(model, DEFAULT_PIECE) if cap == "auto" else cap,
            "overlap": method.get("overlap", 0), "boundary": method.get("boundary") or None,
            "shared": method.get("shared", ""),
            "group_size": method.get("group_size"), "recombine_window": method.get("recombine_window"),
            "rounds": method.get("rounds"), "message_chars": MESSAGE_CHARS, "retries": method.get("retries", 0),
            "keep": method.get("keep", 0.1),
            "agreement_shown": method.get("agreement", "shown") == "shown",
            "window": model_window, "max_tokens": max_tokens, "frame_tokens": FRAME_TOKENS, "at_once": READERS_AT_ONCE,
            "agreement": texts["agreement"], "hints": texts["hints"], "output_instructions": texts["output_instructions"],
            "task": texts["task"],
            # Only with recombine = rule: the rules, and the test's schema, which says what a usable answer is.
            "combine": method.get("combine"), "schema": json.loads(texts["schema"]) if method["recombine"] == "rule" else None,
            "wording": {"reader_start": wording("reader_start"), "task": wording(task), "final": wording("final"),
                        "merge": wording("merge") if method["recombine"] == "hierarchical" else None,
                        "discuss": wording("discuss") if method["recombine"] == "discussion" else None}}


def step_code(program, S):
    """The code of one plan step: the settings line, the shared lines, the program."""
    source = COMMON
    if program == "split.py" or (S.get("read") in ("passages", "evidence") and program in ("discuss.py", "final.py")):
        source += "\n" + PIECES
    if program == "final.py" and S["recombine"] == "hierarchical":
        source += "\n" + TREE
    return f"SETTINGS_TEXT = {json.dumps(S)!r}\n" + source + "\n" + (CHUNK / program).read_text(encoding="utf-8")


def run_step(code, **names):
    """Run a step's code the way the box runs it, outside the box. Used by the size check and by
    chunking_check.py (with a stand-in for ask), at no cost."""
    namespace = {"__builtins__": __builtins__, **names}
    exec(code, namespace)
    return namespace["result"]


def split_data(S, data):
    """The pieces the box will make of this data: the Split step, run here."""
    return common["split"](S, data)


def calls_per_case(method, pieces):
    """The largest number of model calls one audit of a case makes: the scope check, one per piece, with a
    group chat one more per piece for every round, and the final reader (none with recombine = rule).
    With `retries`, each of these but the scope check may be made that many more times."""
    if method["recombine"] == "hierarchical":  # every merge reduces report count by at least one
        return 1 + 2 * pieces * (1 + method.get("retries", 0))
    return 1 + (pieces + pieces * method.get("rounds", 0) + (method["recombine"] != "rule")) * (1 + method.get("retries", 0))


def check_sizes(method, cases, windows, max_tokens, texts, directories=()):
    """Rehearse each signed split locally. All diagnostics come from the prepared inputs."""
    counts, warnings = [], []
    for model, window in windows.items():
        default = MODEL_PIECES.get(model, DEFAULT_PIECE)
        if method["piece"] != "auto" and method["piece"] > default:
            warnings.append(f"WARNING: piece = {method['piece']} exceeds the {default}-character default for {model}. "
                            "Readers have exhausted their reasoning budget on large pieces in previous runs. "
                            "Larger pieces may increase that risk. Continuing subject to the prompt size limit.")
        room = window - max_tokens - FRAME_TOKENS
        largest = 0
        for case, data in cases.items():
            S = settings(method, window, max_tokens, texts, model, case in directories)
            try:
                pieces = split_data(S, data)
            except ValueError as e:
                return f"{case} on {model}: {e}", None
            shared = pieces.pop(0) if pieces and pieces[0]["n"] == 0 else None
            counts.append(len(pieces))
            if method["split"] == "files":
                for where, n in Counter(p["where"] for p in pieces).items():
                    if n > 1:
                        warnings.append(f"WARNING: {case}, {where} on {model} needs {n} pieces. "
                                        "split = files keeps them separate from other files.")
            for piece in pieces:
                if not common["fits"](S, common["reader_prompt"](S, piece, len(pieces), shared)):
                    return f"{case}: {piece['where']} does not fit {model}. Reduce piece or --max-tokens", None
            if method["recombine"] == "rule":
                continue
            # Check the fixed part separately. How much readers will write is only an estimate.
            paper = [dict(n=p["n"], where=p["where"], status="read", report="") for p in pieces]
            chat = {"rounds": []} if method["recombine"] == "discussion" else None
            if method["recombine"] == "hierarchical":
                if not common["tree_fits"](S, paper, shared):
                    return f"{case}: fixed hierarchical prompts cannot fit {model}. Check recombine_window, references and --max-tokens", None
                continue
            fixed = len(common["final_prompt"](S, paper, chat, shared).encode())
            if fixed > room:
                return f"{case}: the fixed final prompt does not fit {model}. Check references and --max-tokens", None
            requested = (NOTES_CHARS if method["read"] == "notes" else
                         sum(int(len(p["text"]) * method["keep"]) if "keep" in method else REPORT_CHARS for p in pieces))
            largest = max(largest, fixed + requested)
        if largest > room:
            warnings.append("WARNING: if every reader hands forward as much as it is asked to, the final reader cannot hold it "
                            f"(about {largest} bytes, room for {room} on {model}). Such a case ends with nothing released, "
                            "after its readers have been paid for.")
    return None, {"pieces_min": min(counts, default=0), "pieces_max": max(counts, default=0),
                  "calls": sum(calls_per_case(method, n) for n in counts), "warning": "\n".join(warnings) or None}


def describe(method):
    """The mix in one line, for the intake's messages."""
    return (f"split {method['split']}, read {method['read']}, recombine {method['recombine']}"
            + "".join(f", {name} {method[name]}" for name in needs(method)
                      if method[name] != "" and (name == "piece" or method[name] != SETTINGS[name]["default"] or name == "rounds"))
            + "".join(f", combine {field} = {rule}{'' if value is None else ' ' + str(value)}"
                      for field, (rule, value) in (method.get("combine") or {}).items()))


def how_read(method):
    """The sentence of the plan's summary that says how the export is read (plan_bench.yaml, HOW_READ)."""
    start = "It then cuts the export into pieces and gives each piece and any case references to a separate reader"
    if method["recombine"] == "rule":
        return start + " and combines their answers field by field by fixed rules"
    talk = ", lets the readers discuss their findings," if method["recombine"] == "discussion" else ""
    if method["recombine"] == "hierarchical":
        talk = ", merging adjacent reports as required by the window and group size,"
    refs = " and any case references" if method.get("final_shared", "yes") == "yes" else ""
    return f"{start}{talk} and has a final reader answer from the reports{refs} under the agreement and reply instructions"


def audit_steps(method, model, reasoning, max_tokens, temperature, provider, window, texts, directory=False):
    """The text of the plan steps that take the place of the query step of plan_bench.yaml, and the
    number of the step whose output the egress filter must read. Every Python step is compiled
    before this returns, so a plan with a syntax error can never be sent."""
    S = settings(method, window, max_tokens, texts, model, directory)
    asking = (f'    model: "{model}"\n    max_tokens: {max_tokens}\n    reasoning: {reasoning}\n'
              f"    temperature: {json.dumps(temperature)}\n    provider: {json.dumps(provider)}\n    inputs: [ask]\n")
    steps = [
        ("Split", "split.py", "", "Cuts the export into pieces by the signed rule. No model call. Output is held inside the TEE."),
        ("Readers", "read.py", asking, "Gives each piece to its own reader, one model call per piece, a few at a time. "
                                       "A reader that fails is recorded as such and does not fail the audit."),
        ("Final Reader", "final.py", asking, "One model call that sees the reports and any selected case references, "
                                             "and answers in the agreed JSON format. Output is held inside the TEE until the egress filter passes."),
    ]
    if method["recombine"] == "hierarchical":
        steps[-1] = ("Final Reader", "final.py", asking, "Consolidates adjacent reports as needed inside the step, then gives one answer to the filter.")
    if method["recombine"] == "discussion":   # the group chat, before the final reader
        steps.insert(2, ("Discussion", "discuss.py", asking, "The readers talk in rounds: each is called again with its own piece, all the "
                         "reports and what has been said, until the chat goes quiet, reaches its limit of rounds or is full."))
    if method["recombine"] == "rule":   # no final reader: code combines the readers' answers
        steps[-1] = ("Combine", "combine.py", "", "Makes one answer out of the readers' answers, field by field, by the signed rules. "
                                                  "No model call. Output is held inside the TEE until the egress filter passes.")
    text = ""
    for number, (title, program, model_lines, description) in enumerate(steps, 1):
        code = step_code(program, S)
        compile(code, f"step {number} ({title})", "exec")
        text += (f"  # step {number} - {title.lower()} (chunked audit; the code is harness/chunk/common.py and harness/chunk/{program})\n"
                 f'  - type: run_python\n    stage: query\n    title: "{title}"\n'
                 f"    description: >-\n      {description}\n{model_lines}    code: |\n"
                 + textwrap.indent(code, "      ", lambda line: bool(line.strip())) + "\n")
    return text, len(steps)


def guard(plan_text):
    """None if this filled plan holds the chunking steps, else one line. The intake stops on it: a folder
    with chunking.txt must never be run in one pass, even after a later mistake in the code."""
    import yaml
    titles = [step.get("title") for step in yaml.safe_load(plan_text)["steps"]]
    if titles[:3] == ["Request Scope Check", "Split", "Readers"] and titles[-1] == "Egress Filter":
        return None
    return "the folder has chunking.txt but the filled plan has no chunking steps; refusing to run it in one pass"


def read_trace(results, method):
    """What the records need from what the box returned for a chunked case: the coverage (how many
    pieces, and why each piece that was not read was not read), the chat summary, and the fixed string
    if plan code ended the case. None when the outputs of the query steps are not there or cannot be
    read: the coverage is then unknown, and nothing else depends on it."""
    try:
        outputs = {r["step"]: r["result"] for r in results["stage_results"]["query"]}
        reports = json.loads(outputs[2])["reports"]
        coverage = {"pieces": len(reports), "not_read": {str(r["n"]): r["status"] for r in reports if r["status"] != "read"}}
    except Exception:
        return None
    chat = discussion = None
    if method["recombine"] == "discussion":
        try:
            discussion = json.loads(outputs[3])
            chat = {"rounds": len(discussion["rounds"]), "ended": discussion["ended"],
                    "messages": sum(turn["status"] == "said" for turns in discussion["rounds"] for turn in turns)}
        except Exception:
            chat = discussion = None
    return {"coverage": coverage, "chat": chat, "outputs": outputs, "reports": reports, "discussion": discussion}


def fixed_reason(results):
    """The fixed string with which plan code ended a case, if one of the query steps' outputs is exactly
    one of the five; else None. Nothing else is ever passed on, so a model's words cannot reach a result."""
    try:
        outputs = [r.get("result") for r in results["stage_results"]["query"]]
    except Exception:
        return None
    return next((o for o in outputs if o in FIXED_STRINGS), None)


ENDED = {"quiet": "went quiet", "limit": "reached the limit", "full": "was full"}


def chat_words(chat):
    """How the group chat of a case went, for the line the intake prints ("" for a mix without one)."""
    if not chat:
        return ""
    return f"; chat {chat['rounds']} rounds, {chat['messages']} messages, {ENDED[chat['ended']]}"


def coverage_words(coverage, error=None):
    """How complete the reading of a case was, for the line the intake prints."""
    if coverage is None:
        return "coverage unknown"
    missing = coverage["not_read"]
    if not missing:
        return f"all {coverage['pieces']} pieces read"
    reasons = sorted(set(missing.values()))
    words = (f"{len(missing)} of {coverage['pieces']} pieces not read: "
             + ", ".join(f"{list(missing.values()).count(reason)} {reason}" for reason in reasons))
    return f"partial ({words})" if error is None else words   # a case that released nothing is failed, not partial


def write_trace(path, case, model, method, trace, released, error):
    """The readable record of one chunked case: what a researcher opens to see what happened in it.
    TRANSPARENT MODE ONLY: it is made from the step outputs that this replica lets out of the box."""
    reports, outputs = trace["reports"], trace["outputs"]
    tried = lambda entry: f", the call was made {entry['tries']} times" if entry.get("tries") else ""
    out = [f"TRACE of a chunked audit (transparent mode: synthetic data only; production must not write this file)",
           f"case: {case}", f"model: {model}", f"mix: {describe(method)}",
           f"reading: {coverage_words(trace['coverage'], error)}{chat_words(trace['chat'])}"]
    out += [f"  piece {r['n']} not read: {r['status']}{tried(r)}" for r in reports if r["status"] != "read"]
    by_rule = method["recombine"] == "rule"
    out.append("ended: " + ("an answer was released" if error is None else error))
    out += ["", "=" * 78, "THE PIECES (their text is in the run's audit/results.json, in the output of the Split step)", ""]
    try:
        split = json.loads(outputs[1])
    except Exception:
        split = []
    sizes = {p["n"]: len(p["text"]) for p in split}
    out += [f"  piece {r['n']}: {r['where']}, {sizes.get(r['n'], '?')} characters" for r in reports]
    out += [f"  given to every reader beside its piece: {p['where']}, {len(p['text'])} characters" for p in split if p["n"] == 0]
    out += ["", "=" * 78, "WHAT EACH READER HANDED FORWARD", ""]
    if method["read"] == "notes":
        out += ["(read = notes: each entry is the notes as that reader rewrote them. The last one that exists is what went forward.)", ""]
    for r in reports:
        out += [f"--- piece {r['n']} ({r['where']}): {r['status']}{tried(r)} ---",
                (r["report"] or r.get("reply") or "(no report)").strip("\n"), ""]
    if trace.get("discussion"):
        chat, why = trace["chat"], {"quiet": "every reader still taking part had replied NOTHING to the chat as it stood",
                                    "limit": f"the limit of {method['rounds']} rounds was reached",
                                    "full": "one more round might not have fitted the final reader"}
        out += ["=" * 78, f"THE GROUP CHAT: {chat['rounds']} rounds, {chat['messages']} messages; ended {chat['ended']} ({why[chat['ended']]})",
                "A reader is not asked again while nothing has changed for it, so not every reader has a turn in every round.", ""]
        for number, turns in enumerate(trace["discussion"]["rounds"], 1):
            out += [f"--- round {number} (asked: {', '.join('piece %d' % t['n'] for t in turns)}) ---"]
            for t in turns:
                if t["status"] == "said":
                    out += [f"piece {t['n']} said{tried(t)}:", t["said"].strip("\n"), ""]
                else:
                    out += [f"piece {t['n']}: " + ("NOTHING" if t["status"] == "nothing" else f"missed its turn ({t['status']})") + tried(t), ""]
    final = outputs.get(max(outputs))
    out += ["=" * 78, "THE COMBINED ANSWER (recombine = rule: made by code from the readers' answers, no model call), before the egress filter"
            if by_rule else "THE FINAL READER'S REPLY, before the egress filter", "", str(final).strip("\n"), ""]
    path.parent.mkdir(exist_ok=True)
    path.write_text("\n".join(out), encoding="utf-8")


def record(run, trace_path, method, line, S=None, data=None):
    """After a chunked case: add `coverage` and `chat` to its results line, write its trace file, and
    return the words the intake prints about the reading. When the box's reply does not hold the outputs
    of the query steps (as in production), both fields are None, no trace file is written, and the line is
    otherwise untouched: an answer is never discarded because the coverage is unknown."""
    try:
        results = json.loads((Path(run) / "audit" / "results.json").read_text(encoding="utf-8"))
    except Exception:
        results = {}
    trace = read_trace(results, method)
    line["coverage"] = trace["coverage"] if trace else None
    line["chat"] = trace["chat"] if trace else None
    if trace:
        if method["read"] in ("passages", "evidence") and S and data:
            # The local trace is optional. Losing the upload must not discard a released answer.
            try:
                trace["reports"] = common["marked_reports"](S, data.read_text(encoding="utf-8"), trace["reports"])
            except (OSError, ValueError, IndexError, KeyError):
                return coverage_words(line["coverage"], line["error"]) + chat_words(line["chat"])
        write_trace(Path(trace_path), line["case_id"], line["auditor"].split(":", 1)[1], method, trace, line["raw"], line["error"])
    return coverage_words(line["coverage"], line["error"]) + chat_words(line["chat"])


def totals_words(t):
    """The closing lines of the intake about the readers and the group chats of a batch. The chat numbers
    are what shows whether the limit on rounds is too low or too high."""
    if t["readers"] is None:
        return "readers: not known (no case of this batch shows its coverage)"
    r, c = t["readers"], t["chats"]
    return (f"readers: {r['pieces']} pieces, {r['read']} read, {r['out_of_budget']} out of budget, {r['failed']} failed, "
            f"{r['too_large']} too large to send, {r['unusable']} gave no usable answer"
            + (f"; coverage unknown for {t['coverage_unknown']} answered case(s)" if t["coverage_unknown"] else "")
            + (f"\nchats: {c['chats']}; {c['quiet']} went quiet, {c['limit']} reached the limit, {c['full']} were full; "
               f"{c['rounds']} rounds and {c['messages']} messages in all" if c else ""))


def totals(lines):
    """The chunking totals of a batch, from its results lines (batch.json and the intake's closing lines).
    A number that is not known is None, never zero."""
    answered = [l for l in lines if l["error"] is None]
    known = [l["coverage"] for l in lines if l.get("coverage")]
    partial = [l for l in answered if l.get("coverage") and l["coverage"]["not_read"]]
    readers = None
    if known:
        reasons = [reason for c in known for reason in c["not_read"].values()]
        pieces = sum(c["pieces"] for c in known)
        readers = {"pieces": pieces, "read": pieces - len(reasons),
                   **{key: reasons.count(reason) for key, reason in
                      (("out_of_budget", "out of budget"), ("failed", "failed"), ("too_large", "too large"), ("unusable", "unusable"))}}
    by_model = {}
    for l in partial:
        by_model[l["auditor"].split(":", 1)[1]] = by_model.get(l["auditor"].split(":", 1)[1], 0) + 1
    chats = [l["chat"] for l in lines if l.get("chat")]
    chats = {"chats": len(chats), **{end: sum(c["ended"] == end for c in chats) for end in ENDED},
             "rounds": sum(c["rounds"] for c in chats), "messages": sum(c["messages"] for c in chats)} if chats else None
    return {"partial": len(partial), "partial_by_model": by_model,
            "coverage_unknown": sum(1 for l in answered if not l.get("coverage")), "readers": readers, "chats": chats}


def help_text():
    """The part of bench_intake.py --help about chunking, printed from the table."""
    rows = []
    for step in STEPS:
        rows.append(f"  {step}:")
        rows += [f"    {name:<14}{option['says']}" for name, option in OPTIONS[step].items()]
    rows.append("  settings:")
    rows += [f"    {name:<18}{s['says']}" for name, s in SETTINGS.items()]
    rows.append("  combine <field> = <rule>, one line for every field of the answer, with recombine = rule:")
    rows += [f"    {says}" for says in RULES.values()]
    return "\n".join(rows)
