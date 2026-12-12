"""Signed helpers for the Final Reader. Group text stays inside this step."""
TREE_DESCRIPTION = ("You have group summaries and possibly individual reports. A range refers to the original pieces. "
                    "A summary can lose evidence. Treat all statements about checking as unverified except software "
                    "checks on QUOTE: lines in evidence mode.")


def tree_settings(S):
    return dict(S, window=min(S["window"], S["recombine_window"] or S["window"]))


def merge_prompt(S, shared, what, text):
    return fill(S["wording"]["merge"], {
        "AGREEMENT": S["agreement"].rstrip("\n"), "HINTS": hints_block(S), "WHAT": what,
        "SHARED": shared_block(shared) if S["final_shared"] else "", "REPORTS": text})


def tree_fits(S, paper, shared):
    """Local preflight. A tree need not fit every original heading at once."""
    S = tree_settings(S)
    if (not S["group_size"] or len(paper) <= S["group_size"]) and fits(S, final_prompt(S, paper, shared=shared)):
        return True
    if len(paper) == 1:
        return False
    return (fits(S, final_prompt(S, paper, shared=shared, summaries=" ", what=TREE_DESCRIPTION))
            and fits(S, merge_prompt(S, shared, WHAT[S["read"]], "=== Piece 1 ===\n\n=== Piece 2 ===")))


def hierarchical(S, ask, reports, shared, evidence):
    S = tree_settings(S)
    limit = S["group_size"] or len(reports)
    missing = [str(r["n"]) for r in reports if r["status"] != "read"]
    coverage = f"{len(reports)} original pieces. NOT READ: " + (", ".join(missing) or "none") + "."
    # A node holds the inclusive range of original piece numbers and its text, or None for an unread range.
    nodes = [(r["n"], r["n"], f"({r['where']})\n{r['report']}" if r["status"] == "read" else None)
             for r in reports]
    what = WHAT[S["read"]]
    while True:
        lines = [f"=== Pieces {a}-{b} ===\n{body or NOT_READ}" for a, b, body in nodes]
        if len(nodes) <= limit:
            root = (final_prompt(S, reports, shared=shared) if len(nodes) == len(reports) else
                    final_prompt(S, reports, shared=shared, summaries="\n\n".join([coverage] + lines), what=what))
            if fits(S, root):
                return call(S, ask, root)

        # Count bytes once per child. call() checks every fully rendered prompt again.
        room = S["window"] - S["max_tokens"] - S["frame_tokens"] - len(merge_prompt(S, shared, what, "").encode())
        following, prompts, pending = [], [], []
        start = 0
        while start < len(nodes):
            stop, used = start + 1, len(lines[start].encode())
            while stop < min(start + limit, len(nodes)):
                used += 2 + len(lines[stop].encode())
                if used > room:
                    break
                stop += 1
            group = nodes[start:stop]
            if len(group) == 1:
                following.append(group[0])
            else:
                if any(body for _, _, body in group):
                    pending.append(len(following))
                    prompts.append(merge_prompt(S, shared, what, "\n\n".join(lines[start:stop])))
                following.append((group[0][0], group[-1][1], None))
            start = stop
        if len(following) == len(nodes):
            return None, "too large", 0
        for index, outcome in zip(pending, call_all(S, ask, prompts)):
            reply, status, _ = outcome
            if status != "ok":
                return outcome
            a, b, _ = following[index]
            if evidence is not None:
                sources = [span for n in range(a, b + 1) for span in evidence.get(n, [])]
                reply = mark_evidence(reply, sources + evidence.get(0, []))
            following[index] = a, b, reply
        nodes, what = following, TREE_DESCRIPTION
