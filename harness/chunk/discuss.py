# ---- chunk/discuss.py: the Discussion step (recombine = discussion). The group chat. --------
# Before the final reader, the readers talk. Reads the Split step's output (step_1_output), the
# Readers step's output (step_2_output), SETTINGS and ask. Gives every turn of every round:
#   {"ended": "quiet", "rounds": [[{"n": 1, "status": "said", "said": "..."},
#                                  {"n": 2, "status": "nothing", "said": null}], [...]]}
# A turn's status is "said", "nothing" (the reader replied NOTHING), "out of budget", "failed" or
# "too large". `ended` is "quiet", "limit" or "full".
#
# How it goes:
# - It is held in rounds. In a round a reader is called once more, with its own piece again, all
#   the reports, and everything said so far. The readers of a round run side by side and see each
#   other's messages of that round only in the next one. A reader keeps nothing between calls; no
#   model does. Its "context" is rebuilt for each turn: the same piece, then what was said since.
#   Only that reader's piece is sent, never the whole data.
# - Every reader whose first reading succeeded takes part. One whose first reading failed takes no
#   turn: its piece stays "not read", and nothing it might have said is used.
# - A missed turn (the call failed, the budget ran out, or the prompt was too large) is not an
#   answer. A reader that replied NOTHING has looked and has nothing; a reader that missed its
#   turn has not looked. The final reader is told about every missed turn.
# - A reader is not asked again while nothing has changed for it. One that replied NOTHING is left
#   alone until something new is said. One whose call failed or ran out of budget is asked again
#   in the next round. One whose prompt was too large takes no further part: the chat only grows.
# - It ends in one of three ways. QUIET: every reader still taking part has replied NOTHING to the
#   chat as it stands. A round in which a reader missed its turn is not quiet. LIMIT: `rounds`
#   rounds were held. FULL: the reports and the chat have come so close to what the final reader
#   can hold that one more round might not fit. That is an estimate (readers can write more than
#   they are asked to), so the final reader's own prompt is still checked before it is sent.
#
# Deliberately not here: sending a question only to the readers it concerns (every reader hears
# everything, which is the simple meaning of a group chat and costs a full round each time), a
# second chance for a reader whose first reading failed, and running every round regardless of
# what was said (the number of calls then would not depend on the data; that is for production).

try:
    S = json.loads(SETTINGS_TEXT)
    pieces, shared = pieces_and_shared(step_1_output)
    pieces = {piece["n"]: piece for piece in pieces}
    reports = json.loads(step_2_output)["reports"]       # not JSON when a step before failed: no call
    if S["read"] in ("passages", "evidence"):
        reports = marked_reports(S, data1, reports)
    state = {r["n"]: "ask" for r in reports if r["status"] == "read"}    # per reader: ask, quiet or out
    rounds, ended = [], None
    while ended is None:
        asking = [n for n in state if state[n] == "ask"]
        taking_part = [n for n in state if state[n] != "out"]
        room = S["window"] - S["max_tokens"] - S["frame_tokens"] - len(
            final_prompt(S, reports, {"rounds": rounds}, shared).encode("utf-8", "replace"))
        if not asking:
            ended = "quiet"
        elif len(rounds) >= S["rounds"]:
            ended = "limit"
        elif room < len(taking_part) * S["message_chars"]:
            ended = "full"
        else:
            turns = []
            prompts = [turn_prompt(S, pieces[n], len(reports), reports, rounds, shared) for n in asking]
            for n, (reply, status, tries) in zip(asking, call_all(S, ask, prompts)):
                again = {"tries": tries} if tries > 1 else {}       # how many times the call was made, when more than once
                if status == "ok" and re.sub(r"[^A-Za-z]", "", reply).upper() == "NOTHING":
                    turns.append({"n": n, "status": "nothing", "said": None, **again})
                    state[n] = "quiet"
                elif status == "ok":
                    turns.append({"n": n, "status": "said", "said": reply, **again})
                else:
                    turns.append({"n": n, "status": status, "said": None, **again})
                    if status == "too large":
                        state[n] = "out"
            rounds.append(turns)
            if any(turn["status"] == "said" for turn in turns):     # something new: everyone still taking part is asked again
                state = {n: ("out" if state[n] == "out" else "ask") for n in state}
    result = json.dumps({"ended": ended, "rounds": rounds})
except Exception:
    result = STEP_FAILED
