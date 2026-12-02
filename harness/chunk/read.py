# ---- chunk/read.py: the Readers step. One model call per piece. -----------------------------
# Reads the Split step's output (step_1_output), SETTINGS and ask. Gives
# {"reports": [{"n": 1, "where": "...", "status": "read", "report": "..."}, ...]}, one entry per
# piece in the order of the pieces, also when every reader failed. The status is "read",
# "out of budget", "failed" or "too large"; a reader without a report has "report": null.
#
# A reader that fails does not fail the case: its piece is named to the final reader as not read
# and the case is partial. The code never looks at what a report says, only whether there is one:
# a reader that writes "nothing relevant" has done its job.

try:
    S = json.loads(SETTINGS_TEXT)
    pieces = json.loads(step_1_output)     # not JSON when the Split step failed: then this step fails too, with no call
    replies = call_all(S, ask, [reader_prompt(S, piece, len(pieces)) for piece in pieces])
    result = json.dumps({"reports": [
        {"n": piece["n"], "where": piece["where"], "status": "read" if status == "ok" else status, "report": reply}
        for piece, (reply, status, tries) in zip(pieces, replies)]})
except Exception:
    result = STEP_FAILED
