# ---- chunk/common.py: the lines every chunking program shares ------------------------------
# The files in harness/chunk/ are the code of a chunked audit's Python steps. chunking.py pastes
# into each step: one line that sets SETTINGS_TEXT (the step's settings as JSON), these lines, and
# then the program itself (split.py, read.py, discuss.py, final.py or combine.py). So all of this
# is in the signed plan, and it runs inside the box. The harness runs the very same text outside
# the box when it checks sizes and writes trace files, so the prompt it checks is the prompt the
# box will send. Design and reasons: docs/EXTENDING.md, "Chunked audits".
#
# Rules for everything in this folder (do not "improve" them away):
# - only the standard library: nothing is installed into the box;
# - a program sets `result` and prints nothing;
# - its whole body is inside one try, and any error sets `result` to STEP_FAILED. A Python step
#   that throws counts as a success in the box, so without this a broken step would not fail the
#   stage;
# - every model call goes through call() below, which applies the size rule first;
# - a place in a wording text is filled once, in a single pass, and what was put in is never
#   looked at again, so a piece or an agreement that contains [[PIECE]] or {data1} reaches the
#   model as written. No prompt of a chunked audit passes through the box's own filling;
# - nothing is ever cut to make a prompt fit.
import json, re
from concurrent.futures import ThreadPoolExecutor

# The five ways plan code ends a case (each starts with INVALID, so the stage fails and nothing is
# released). This is the one place they are written; the intake compares step outputs against this
# list and passes on nothing else, so no word a model wrote can reach the result of a case.
NO_REPORT = "INVALID_CHUNKING: no reader returned a report"
TOO_LARGE = "INVALID_CHUNKING: too large for the final reader"
FINAL_BUDGET = "INVALID_CHUNKING: the final reader ran out of budget"
FINAL_NO_ANSWER = "INVALID_CHUNKING: the final reader gave no answer"
STEP_FAILED = "INVALID_CHUNKING: step failed"
FIXED_STRINGS = [NO_REPORT, TOO_LARGE, FINAL_BUDGET, FINAL_NO_ANSWER, STEP_FAILED]

# Small fixed wording that is not a file of its own (the nine files are in chunk/wording/).
NOT_READ = "NOT READ. The reader of this piece failed. Nothing is known about this part\nof the records."
HINTS_HEADING = "ADVICE FROM THE AUTHOR OF THIS AUDIT, FOR AN AUDIT THAT IS READ IN PIECES"
MARKS = ("- Your piece holds parts from all over the records, not one stretch of them.\n"
         "  A line such as [source lines 120-135] was added by the audit software to\n"
         "  show where the part below it comes from. It is not part of the records.\n")
WHAT = {   # the sentence that tells the final reader what kind of thing the readers handed forward
    "evidence": ("Readers supplied observations and excerpts. Only QUOTE: lines with a software check were compared "
                 "with source text. A match establishes occurrence only. A mismatch can be a copying error. "
                 "Treat claims about sources and any other marks as unverified."),
    "findings": "Each reader reported what its piece shows.",
    "own task": "Each reader was given a task written by the author of this audit. What each reader wrote is below.",
    "answer": "Each reader answered for the events in its piece, using any case references.",
    "passages": ("Each reader copied passages from its piece or the case references. "
                 "Under each passage the audit software says where the words were found, ignoring whitespace differences."),
    "summary": "Each reader retold its piece in fewer words.",
    "notes": "The readers worked in order and kept one set of notes, rewritten after every piece.",
}


def fill(text, places):
    """A wording text with its [[NAME]] places filled, in one pass. What is put in is not scanned again."""
    return re.sub(r"\[\[([A-Z_]+)\]\]", lambda m: places.get(m.group(1), m.group(0)), text)


def fits(S, prompt):
    """The size rule: may this prompt be sent? Bytes stand in for tokens (a text has, as a rule, no
    more tokens than bytes), so the rule errs on the careful side and needs no tokenizer."""
    return len(prompt.encode("utf-8", "replace")) + S["frame_tokens"] + S["max_tokens"] <= S["window"]


def hints_block(S):
    return "\n%s\n\n%s\n" % (HINTS_HEADING, S["hints"].strip("\n")) if S["hints"].strip() else ""


def pieces_and_shared(split_output):
    """The Split step's output as (the pieces, the shared material or None). The shared material is the
    entry numbered zero, containing all the references given to each reader."""
    entries = json.loads(split_output)
    return [e for e in entries if e["n"] > 0], next((e for e in entries if e["n"] == 0), None)


def shared_block(shared):
    if not shared:
        return ""
    return "\nMATERIAL THAT EVERY READER IS GIVEN (%s)\n\n%s\n" % (shared["where"], shared["text"])


def reader_start(S, piece, count, shared=None):
    """The start of every prompt a reader gets, up to the end of its piece. The same text in each of its calls.
    With `agreement = hidden` (only possible when the author wrote the readers' task) the readers are not
    shown the agreement; the final reader always is."""
    return fill(S["wording"]["reader_start"], {
        "AGREEMENT": S["agreement"].rstrip("\n") if S["agreement_shown"] else "", "COUNT": str(count), "NUMBER": str(piece["n"]),
        "WHERE": piece["where"], "MARKS": MARKS if S["split"] == "interleaved" else "", "HINTS": hints_block(S), "PIECE": piece["text"],
        "SHARED": shared_block(shared),
        }).lstrip("\n")


def reader_prompt(S, piece, count, shared=None, notes=None):
    """A reader's first prompt: the start, then the task of this way of reading. With `read = own task`
    the task is the author's own text (reader_task.txt), word for word, under a heading that says so."""
    return reader_start(S, piece, count, shared) + fill(S["wording"]["task"], {
        "TASK": S["task"], "OUTPUT_INSTRUCTIONS": S["output_instructions"].rstrip("\n"),
        "KEEP_PERCENT": "%g" % (S["keep"] * 100),
        "NOTES": notes.strip("\n") if notes else "(There are no notes yet. You are the first reader.)"})


def mark_passages(report, spans, references):
    """Match only within a source the reader saw. Never search generated labels or join unrelated spans."""
    squeeze = lambda text: " ".join(text.split())
    if squeeze(report).startswith("Nothing relevant in this piece"):
        return report
    sources = [("the piece", squeeze(text)) for text in spans] + references
    marked = []
    for passage in re.split(r"(?m)^[ \t]*-{3,}[ \t]*$", report):
        if passage.strip():
            words = squeeze(passage)
            matches = dict.fromkeys(name for name, text in sources if words in text)
            mark = ("found word for word in " + ", ".join(matches) if matches else
                    "NOT found word for word in the piece" + (" or references" if references else ""))
            marked.append(passage.strip("\n") + "\n[" + mark + "]")
    return "\n---\n".join(marked)


def answer_of(reply, schema):
    """A reader's reply as an answer in the audit's own format, or None when it is not one (recombine =
    rule). The JSON object is found as the egress filter finds it. What is checked is the top of the
    answer, which is what the rules combine: the fields the schema names and no others, each of an
    allowed type and value. The inside of a list or a nested part is left to the egress filter, which
    checks the combined answer in full."""
    def is_type(v, t):
        if t == "null":
            return v is None
        if t == "boolean":
            return isinstance(v, bool)
        if isinstance(v, bool):
            return False
        if t == "integer":
            return isinstance(v, int) or (isinstance(v, float) and v.is_integer())
        if t == "number":
            return isinstance(v, (int, float))
        return isinstance(v, {"string": str, "array": list, "object": dict}.get(t, ()))
    found = re.search(r"\{.*\}", str(reply), re.S)
    if not found:
        return None
    for text in (found.group(0), re.sub(r",\s*([}\]])", r"\1", found.group(0))):
        try:
            answer = json.loads(text)
            break
        except ValueError:
            answer = None
    fields = schema.get("properties", {})
    if not isinstance(answer, dict) or any(k not in fields for k in answer) or any(k not in answer for k in schema.get("required", [])):
        return None
    for field, value in answer.items():
        types = fields[field].get("type")
        if types is not None and not any(is_type(value, t) for t in (types if isinstance(types, list) else [types])):
            return None
        if "enum" in fields[field] and json.dumps(value) not in [json.dumps(e) for e in fields[field]["enum"]]:
            return None
    return answer


def call(S, ask, prompt):
    """One model call through the box's ask. Returns (reply or None, status, tries); the status is
    "ok", "out of budget", "failed" or "too large" (the prompt did not pass the size rule, no call made).
    A call that failed or ran out of budget is made again only as often as the folder's `retries` line
    allows, which is not at all unless the folder says so. A prompt that is too large is not tried again."""
    if not fits(S, prompt):
        return None, "too large", 0
    for tries in range(1, S["retries"] + 2):
        reply, word = ask(prompt)
        if not word and reply and reply.strip():
            return reply, "ok", tries
    return None, "out of budget" if word == "budget" else "failed", tries


def call_all(S, ask, prompts):
    """call() for each prompt, S["at_once"] at a time; the results come back in the order of the prompts."""
    with ThreadPoolExecutor(S["at_once"]) as pool:
        return list(pool.map(lambda prompt: call(S, ask, prompt), prompts))


def reports_text(S, reports):
    """What a model is shown of the reports: one line that counts, then every report under its heading.
    A piece that was not read is named in the first line and marked NOT READ in its place."""
    count = len(reports)
    read = [r for r in reports if r["status"] == "read"]
    first = "%d piece%s. %d %s read." % (count, "" if count == 1 else "s", len(read), "was" if len(read) == 1 else "were")
    if len(read) < count:
        first += " Not read: " + ", ".join("piece %d" % r["n"] for r in reports if r["status"] != "read") + "."
    parts = [first]
    if S["read"] == "notes":     # one report in all: the notes as they stood after the last piece that was read
        return first + "\n\n=== THE NOTES AFTER THE LAST PIECE ===\n" + ([r for r in reports if r["status"] == "read"] or [{"report": NOT_READ}])[-1]["report"].strip("\n")
    for r in reports:
        parts.append("=== REPORT %d of %d (%s) ===\n%s" % (r["n"], count, r["where"],
                                                       r["report"].strip("\n") if r["status"] == "read" else NOT_READ))
    return "\n\n".join(parts)


def discussion_text(rounds):
    """What a model is shown of the discussion: under each round, the messages with the number of the
    piece whose reader wrote them, and one line for every reader that could not take its turn. A reader
    that replied NOTHING is not listed."""
    parts = []
    for number, turns in enumerate(rounds, 1):
        lines = ["Reader of piece %d:\n%s" % (t["n"], t["said"].strip("\n")) for t in turns if t["status"] == "said"]
        lines += ["The reader of piece %d could not take its turn in this round." % t["n"]
                  for t in turns if t["status"] not in ("said", "nothing")]
        parts.append("--- Round %d ---\n\n%s" % (number, "\n\n".join(lines) or "(Nothing was said in this round.)"))
    return "\n\n".join(parts)


def turn_prompt(S, piece, count, reports, rounds, shared=None):
    """A reader's turn in the discussion: the same start as its first prompt (so its piece again), then
    all the reports, everything said so far, and what a turn is for."""
    return reader_start(S, piece, count, shared) + fill(S["wording"]["discuss"], {
        "REPORTS": reports_text(S, reports), "NUMBER": str(piece["n"]),
        "DISCUSSION": discussion_text(rounds) or "(Nothing has been said yet. This is the first round.)"})


def final_prompt(S, reports, discussion=None, shared=None, *, summaries=None, what=None):
    """The final reader's prompt: the agreement, what the readers handed forward (with the whole
    discussion, when there was one), the output instructions."""
    said = ""
    if discussion is not None:
        said = ("\nWHAT THE READERS THEN SAID TO EACH OTHER\n\n"
                "A line saying that a reader could not take its turn means that this reader\n"
                "did not look. It does not mean that it had nothing to add.\n\n%s\n"
                % (discussion_text(discussion["rounds"]) or "(The readers said nothing to each other.)"))
    return fill(S["wording"]["final"], {
        "AGREEMENT": S["agreement"].rstrip("\n"), "WHAT": what or WHAT[S["read"]], "HINTS": hints_block(S),
        "SHARED": shared_block(shared) if S["final_shared"] else "",
        "REPORTS": summaries or reports_text(S, reports), "DISCUSSION": said,
        "OUTPUT_INSTRUCTIONS": S["output_instructions"].rstrip("\n")})
# ---- end of chunk/common.py ----------------------------------------------------------------
