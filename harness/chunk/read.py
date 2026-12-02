# ---- chunk/read.py: the Readers step. One model call per piece. -----------------------------
# Reads the Split step's output (step_1_output), SETTINGS and ask. Gives
# {"reports": [{"n": 1, "where": "...", "status": "read", "report": "..."}, ...]}, one entry per
# piece in the order of the pieces, also when every reader failed. The status is "read",
# "out of budget", "failed" or "too large"; a reader without a report has "report": null.
# With recombine = rule there is a fifth status, "unusable": the reply is not an answer in the
# audit's own format, so the rules cannot combine it. Its piece counts as not read, and the reply
# is kept under "reply" so that the trace shows what the reader wrote.
#
# With read = notes the readers work one after another, in the order of the pieces: each is given
# the notes written so far and its piece, and rewrites the notes. The report of a piece is the
# notes as rewritten after that piece, so every revision is kept, and the notes that go forward
# are the last revision that exists. If a reader in the chain fails, the notes go on to the next
# reader unchanged. These readers cannot run side by side.
#
# A reader that fails does not fail the case: its piece is named to the final reader as not read
# and the case is partial. The code never looks at what a report says, only whether there is one:
# a reader that writes "nothing relevant" has done its job.

try:
    S = json.loads(SETTINGS_TEXT)
    pieces, shared = pieces_and_shared(step_1_output)     # not JSON when the Split step failed: then this step fails too, with no call
    if S["read"] == "notes":
        replies, notes = [], None
        for piece in pieces:
            replies.append(call(S, ask, reader_prompt(S, piece, len(pieces), shared, notes)))
            notes = replies[-1][0] or notes
    else:
        replies = call_all(S, ask, [reader_prompt(S, piece, len(pieces), shared) for piece in pieces])
    reports = [{"n": piece["n"], "where": piece["where"], "status": "read" if status == "ok" else status, "report": reply,
                **({"tries": tries} if tries > 1 else {})}       # how many times the call was made, when more than once
               for piece, (reply, status, tries) in zip(pieces, replies)]
    if S["read"] == "passages":      # each copied passage is looked up in the piece and marked as found or not
        for piece, r in zip(pieces, reports):
            if r["status"] == "read":
                r["report"] = mark_passages(r["report"], piece["text"])
    if S["recombine"] == "rule":
        for r in reports:
            if r["status"] == "read" and answer_of(r["report"], S["schema"]) is None:
                r.update(status="unusable", reply=r["report"], report=None)
    result = json.dumps({"reports": reports})
except Exception:
    result = STEP_FAILED
