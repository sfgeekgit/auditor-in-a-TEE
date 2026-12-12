# ---- chunk/final.py: the Final Reader step. One model call, which gives the audit's answer. --
# Reads the Readers step's output (step_2_output), with recombine = discussion also the
# Discussion step's (step_3_output), SETTINGS and ask. Its output is the model's
# reply as plain text, which the egress filter then checks as it checks a one-pass reply, or one
# of the fixed strings of common.py.
#
# Why this is plan code and not an ordinary model step: the prompt is put together in one pass
# (the box fills an LLM step's prompt name after name, so a {data1} inside an agreement would pull
# in the whole of the lab's data); its size is checked before it is sent; and it makes no call
# after a failure before it (the box runs every step of a stage even after one has failed).
# The final reader can also receive this case's shared references.

try:
    S = json.loads(SETTINGS_TEXT)
    reports = json.loads(step_2_output)["reports"]     # not JSON when a step before failed: no call
    _, shared = pieces_and_shared(step_1_output)
    if S["read"] == "passages":
        reports = marked_reports(S, data1, reports)
    discussion = json.loads(step_3_output) if S["recombine"] == "discussion" else None
    if not any(r["status"] == "read" for r in reports):
        result = NO_REPORT
    else:
        reply, status, tries = call(S, ask, final_prompt(S, reports, discussion, shared))
        result = {"ok": reply, "too large": TOO_LARGE, "out of budget": FINAL_BUDGET, "failed": FINAL_NO_ANSWER}[status]
except Exception:
    result = STEP_FAILED
