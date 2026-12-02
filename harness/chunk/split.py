# ---- chunk/split.py: the Split step. Cuts the lab's data into pieces. No model call. --------
# Reads data1 and SETTINGS (split, piece, overlap, boundary). Gives a JSON list, one entry per
# piece: {"n": 1, "where": "source lines 1 to 640", "text": "..."}.
#
# With split = files nothing is cut: the author handed the case over already in pieces, one file
# per piece. The upload is then a JSON list of {"name": ..., "text": ...}, made by the intake from
# the case's folder in the order of the file names; each file is one piece, exactly as written,
# and its `where` is "file <name>". A file that is too large for the model is refused before any
# paid call and never cut further: the author asked for exactly these pieces. No marker line
# stands between the files in the upload, so nothing a file contains can be taken for a boundary.
# With `shared`, the file of that name is not a piece: it is the material every reader is given
# beside its own piece, and it is handed on as one more entry with the number 0.
#
# The size of a piece is everything the reader is given as its piece, in characters. Lines are
# what a text editor counts: split at "\n", numbered from 1 over the whole of the data.
# With no overlap the pieces joined together are exactly the data: nothing dropped, added or
# changed. Empty data gives no piece.
#
# Deliberately not here: a model that chooses the cuts, cutting by tokens (nothing on the server
# can count them, and each model counts differently), and numbering the lines inside a piece
# (it would change how the data looks to the reader).


def units_of(data, room):
    """The data as units that each fit `room` characters: (source line number, starts a line, text).
    A unit is a line. A line longer than `room` is cut into parts that fit it; this is rare, and
    without it a piece could not keep to its size."""
    lines = data.split("\n")
    lines = [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines[-1] else [])
    return [(number, at == 0, line[at:at + room])
            for number, line in enumerate(lines, 1) for at in range(0, len(line), room)]


def consecutive(units, piece, overlap, boundary):
    """Pieces in the order of the data, as lists of units. A piece is filled until the next unit would
    not fit, and then the cut moves back to the best place in the second half of the piece: the last
    line that starts with the boundary text, or else the last line after a blank line. Looking only
    in the second half keeps a piece from becoming very small. With an overlap, every piece after
    the first starts with a repeat of the last whole units of the piece before it."""
    pieces, start = [], 0
    while start < len(units):
        repeated, size = [], 0
        if pieces and overlap:
            for unit in reversed(pieces[-1]):
                if size + len(unit[2]) > overlap:
                    break
                repeated.insert(0, unit)
                size += len(unit[2])
        room = piece - overlap if pieces else piece          # the room for fresh text
        end, size = start + 1, len(units[start][2])          # every piece takes at least one fresh unit
        while end < len(units) and size + len(units[end][2]) <= room:
            size += len(units[end][2])
            end += 1
        if end < len(units):                                  # the size ended this piece: look for a better cut
            at_boundary = at_paragraph = None
            seen = 0
            for i in range(start + 1, end + 1):               # a cut before unit i
                seen += len(units[i - 1][2])
                if seen * 2 < size or not units[i][1]:
                    continue
                if boundary and units[i][2].startswith(boundary):
                    at_boundary = i
                if not units[i - 1][2].strip() and units[i][2].strip():
                    at_paragraph = i
            end = at_boundary or at_paragraph or end
        pieces.append(repeated + units[start:end])
        start = end
    return pieces


def split(S, data):
    if S["split"] == "files":
        files = json.loads(data)
        return ([{"n": 0, "where": "file " + f["name"], "text": f["text"]} for f in files if f["name"] == S["shared"]]
                + [{"n": n, "where": "file " + f["name"], "text": f["text"]}
                   for n, f in enumerate([f for f in files if f["name"] != S["shared"]], 1)])
    room = S["piece"] - S["overlap"]                          # the smallest room for fresh text
    return [{"n": n, "where": "source lines %d to %d" % (units[0][0], units[-1][0]),
             "text": "".join(unit[2] for unit in units)}
            for n, units in enumerate(consecutive(units_of(data, room), S["piece"], S["overlap"], S["boundary"]), 1)]


try:
    result = json.dumps(split(json.loads(SETTINGS_TEXT), data1))
except Exception:
    result = STEP_FAILED
