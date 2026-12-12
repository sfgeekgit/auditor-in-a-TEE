# The signed splitter and the local rehearsal use these same functions. Only the rendered
# pieces and the optional shared block (entry zero) are step output. Keep source spans
# separately in memory for checking quotations. A heading in evidence is always just text.


def is_reference(name, shared):
    return name.startswith("shared/") or name == shared


def heading(name, continued=False):
    return "==== %s%s ====\n" % (name, " (continued)" if continued else "") if name else ""


def prefix(text, start, chars, room):
    """Take at most chars characters and room UTF-8 bytes, ending on a character boundary."""
    if min(chars, room) <= 0:
        return ""
    candidate = text[start:start + min(chars, room)]
    encoded = candidate.encode()
    return candidate if len(encoded) <= room else encoded[:room].decode("utf-8", "ignore")


def cut(text, boundary):
    """Prefer a record or paragraph start in the second half, then the last complete line."""
    half = len(text) // 2
    if boundary:
        at = text.rfind("\n" + boundary, max(0, half - 1))
        if at >= 0:
            return text[:at + 1]
    paragraph = text.rfind("\n\n", max(0, half - 2))
    if paragraph >= 0:
        return text[:paragraph + 2]
    return text[:text.rfind("\n") + 1] or text


def ordered(files, cap, room, boundary, overlap):
    """Pack in order. Each span points at a single source. File labels consume both budgets."""
    index = start = repeated = 0
    while index < len(files):
        chars, space = cap, room
        spans, rendered = [], []
        while index < len(files):
            name, text = files[index]
            label = heading(name, start > 0)
            if rendered and not rendered[-1].endswith("\n"):
                label = "\n" + label
            part = prefix(text, start, chars - len(label), space - len(label.encode()))
            if len(part) <= repeated:
                if repeated:
                    raise ValueError(f"overlap leaves no fresh text in {name or 'the export'}. Reduce overlap")
                if spans:
                    break
                raise ValueError(f"no room for evidence in {name or 'the export'}. Check references and --max-tokens")
            more = start + len(part) < len(text)
            if spans and more and (chars <= cap // 2 or space <= room // 2 or "\n" not in part):
                # Prefer a file boundary to breaking the first record of a new file.
                break
            if more:
                natural = cut(part, boundary)
                if len(natural) > repeated:
                    part = natural
            repeated = 0
            spans.append((name, start, part))
            rendered.append(label + part)
            start += len(part)
            if more:
                # Repeat only whole trailing lines and never stall on a long record.
                if overlap:
                    tail = part.find("\n", max(0, len(part) - overlap - 1)) + 1
                    if 0 < tail < len(part):
                        repeated = len(part) - tail
                        start -= repeated
                break
            index += 1
            start = 0
            chars -= len(rendered[-1])
            space -= len(rendered[-1].encode())
        yield "".join(rendered), spans


def interleaved(files, cap, room, boundary):
    """Divide individual records before dealing every kth part to the same reader."""
    parts = []
    for name, text in files:
        # Keep line origins relative to the original file, even when one line needs many cuts.
        pattern = "^" + re.escape(boundary) if boundary else "^"
        if not boundary and re.search(r"\n[ \t\r]*\n", text):
            pattern = r"^[ \t\r]*\n(?=[ \t]*\S)"
        starts = [0]
        for m in re.finditer(pattern, text, re.M):
            pos = m.start() if boundary else m.end()
            if 0 < pos < len(text):
                starts.append(pos)
        starts.append(len(text))
        line = 1
        digits = len(str(text.count("\n") + 1))
        for start, stop in zip(starts, starts[1:]):
            while start < stop:
                label = heading(name, start > 0)
                # Allow a terminal newline and the line-number annotation, even on a cut.
                cost = len("[source lines -]\n\n") + 2 * digits
                part = prefix(text, start, min(stop - start, cap - len(label) - cost),
                              room - len(label.encode()) - cost)
                if not part:
                    raise ValueError(f"no room for a labeled part of {name or 'the export'}")
                if start + len(part) < stop:
                    part = cut(part, boundary)
                end = line + part.count("\n") - int(part.endswith("\n"))
                body = label + f"[source lines {line}-{end}]\n" + part + ("" if part.endswith("\n") else "\n")
                parts.append((line, end, body, (name, start, part)))
                line = end + int(part.endswith("\n"))
                start += len(part)
    if not parts:
        return
    k = max(1, -(-sum(len(p[2]) for p in parts) // cap), -(-sum(len(p[2].encode()) for p in parts) // room))
    while True:
        dealt = [parts[i::k] for i in range(k)]
        if all(sum(len(p[2]) for p in group) <= cap and sum(len(p[2].encode()) for p in group) <= room
               for group in dealt):
            break
        k = min(len(parts), k + max(1, k // 10))
    for group in dealt:
        where = ("%d part%s between source lines %d and %d" % (len(group), "" if len(group) == 1 else "s",
                                                              group[0][0], group[-1][1]) if not files[0][0]
                 else f"{len(group)} labeled parts")
        yield where, "".join(p[2] for p in group), [p[3] for p in group]


def split(S, data, sources=None):
    """Budget the fully worded reader before packing. Repack if piece numbering grows."""
    files, refs = [], []
    if S["directory"]:
        for item in json.loads(data):
            name = item["name"]
            target = refs if is_reference(name, S["shared"]) else files
            target.append((name, item["text"]))
        if not files or (S["shared"] and not refs):
            raise ValueError("missing ordinary evidence or a required reference")
    elif data:
        files.append(("", data))
    shared = None
    if refs:
        shared = {"n": 0, "where": "file " + S["shared"] if S["shared"] else "case references",
                  "text": "\n".join(heading(name) + text for name, text in refs)}
    cap, overlap, boundary = S["piece"], S["overlap"], S["boundary"]
    empty = reader_prompt(S, {"n": 1, "where": "", "text": ""}, 1, shared)
    fixed = len(empty.encode()) + S["max_tokens"] + S["frame_tokens"]

    def capacity(where):
        # The initial wording includes the piece number once and total twice.
        remaining = S["window"] - fixed - len(where.encode()) - 3 * (width - 1)
        room = remaining * (100 - S["buffer"]) // 100
        if room <= 0:
            raise ValueError(f"reader prompt for {where} does not fit. Check shared references and --max-tokens")
        if 2 * overlap > min(room, cap):
            raise ValueError("overlap exceeds half the available piece capacity. Reduce overlap")
        return room

    def pack():
        # A line or part number has at most as many digits as the input length.
        digits = str(len(data))
        if S["split"] == "files":
            for name, text in files:
                where = "file " + name
                for i, (body, spans) in enumerate(ordered([(name, text)], cap, capacity(where), boundary, overlap)):
                    if i and S["strict"]:
                        raise ValueError(f"{where} needs subdivision. strict = yes requires one piece per file")
                    yield where, body, spans
        elif S["split"] == "interleaved":
            where = f"{digits} labeled parts" if S["directory"] else f"{digits} parts between source lines {digits} and {digits}"
            yield from interleaved(files, cap, capacity(where), boundary)
        else:
            line = 1
            previous = 0
            where = "case files" if S["directory"] else f"source lines {digits} to {digits}"
            for body, spans in ordered(files, cap, capacity(where), boundary, overlap):
                if not S["directory"]:
                    start = spans[0][1]
                    line += data.count("\n", previous, start)
                    previous = start
                    end = line + body.count("\n") - int(body.endswith("\n"))
                    where = f"source lines {line} to {end}"
                yield where, body, spans

    width = 1
    while True:
        pieces = []
        if sources is not None:
            sources.clear()
            sources.append(refs)
        for n, (where, body, spans) in enumerate(pack(), 1):
            pieces.append({"n": n, "where": where, "text": body})
            if sources is not None:
                sources.append(spans)
        if len(str(len(pieces))) <= width:
            return ([shared] if shared else []) + pieces
        width = len(str(len(pieces)))


def mark_evidence(report, sources):
    """Only marked lines are literals. An occurrence does not validate a reader's interpretation."""
    lines = []
    for line in report.splitlines():
        if re.match(r"^\s*(?:[-*+]\s+)?\[\s*quote check\b", line, re.I):
            continue  # never pass a model's imitation or copy of our check through as a new check
        lines.append(line)
        quote = re.match(r"^\s*(?:[-*+]\s+)?([*_]{0,2})QUOTE(?:\1:|:\1)\s*(.*)$", line, re.I)
        if quote:
            words = " ".join(quote[2].split())
            hits = dict.fromkeys(name for name, text in sources if words and words in text)
            lines.append("[Quote check: " + ("found in " + ", ".join(hits) if hits else "not found as written") + "]")
    return "\n".join(lines)


def marked_reports(S, data, reports, evidence=None):
    """Replay contiguous spans locally or in the consuming step. Keep sources for rechecking merges."""
    sources = []
    split(S, data, sources)
    refs = [(name, " ".join(text.split())) for name, text in sources[0]]
    if evidence is not None and S["final_shared"]:
        evidence[0] = refs
    marked = []
    for report in reports:
        if report["status"] == "read":
            n = report["n"]
            spans = []
            previous = None
            for name, start, text in sources[n]:
                if (name, start) != previous:
                    spans.append((name, []))
                spans[-1][1].append(text)
                previous = name, start + len(text)
            if S["read"] == "evidence":
                local = [(f"piece {n}" + (f" ({name})" if name else ""), " ".join("".join(parts).split()))
                         for name, parts in spans]
                if evidence is not None:
                    evidence[n] = local
                copy = mark_evidence(report["report"], local + refs)
            else:
                copy = mark_passages(report["report"], ("".join(parts) for _, parts in spans), refs)
            report = dict(report, report=copy)
        marked.append(report)
    return marked
