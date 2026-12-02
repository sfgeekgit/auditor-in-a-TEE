# ---- chunk/combine.py: the Combine step (recombine = rule). No model call. ------------------
# Takes the place of the Final Reader. Each reader answered the audit for its own piece, in the
# audit's own answer format (read = answer). This step makes one answer out of those answers,
# field by field, by the rule the test's author gave for each field in chunking.txt
# (`combine <field> = <rule>`). Reads the Readers step's output (step_2_output) and SETTINGS.
# Its output is the combined answer as JSON, which goes through the same egress filter as every
# answer, or a fixed string of common.py.
#
# The rules see only the pieces that gave a usable answer (the Readers step marks a reply that is
# not an answer in the agreed format as "unusable", and its piece counts as not read). The same
# answers always combine to the same result.
#
# Limits, stated plainly: a rule works on a whole field at the top of the answer and does not
# look inside a list or a nested part; `sum` adds what each piece counted, so a thing that turns
# up in several pieces is counted in each; nothing here counts distinct things.


def same(a, b):
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)     # JSON equality: true is not 1


def most(values):
    """The value most pieces gave. Where that is a tie, the value of the earliest of the tied pieces."""
    keys = [json.dumps(v, sort_keys=True) for v in values]
    return values[keys.index(max(keys, key=lambda k: (keys.count(k), -keys.index(k))))]


def combine(rule, value, values):
    """One field: the pieces' values, in the order of the pieces, made into one by the author's rule."""
    given = [v for v in values if v is not None]
    if rule == "any":            # that value if at least one piece gave it, else what most pieces gave
        return value if any(same(v, value) for v in values) else most(values)
    if rule == "all":            # that value only if every piece gave it, else the most common of the others
        others = [v for v in values if not same(v, value)]
        return most(others) if others else value
    if rule == "majority":
        return most(values)
    if rule in ("sum", "max", "min"):
        return {"sum": sum, "max": max, "min": min}[rule](given) if given else None
    if rule == "join":           # a list: the items of all pieces; a text: the texts, each on a line of its own
        if any(isinstance(v, list) for v in given):
            return [item for v in given for item in (v if isinstance(v, list) else [v])]
        return "\n".join(given)
    if rule == "first":          # the value of the first piece that has one
        return given[0] if given else None
    raise ValueError(rule)


try:
    S = json.loads(SETTINGS_TEXT)
    reports = json.loads(step_2_output)["reports"]     # not JSON when a step before failed
    answers = [answer_of(r["report"], S["schema"]) for r in reports if r["status"] == "read"]
    if not answers:
        result = NO_REPORT
    else:
        combined = {}
        for field, (rule, value) in S["combine"].items():
            values = [a[field] for a in answers if field in a]
            if values:
                combined[field] = combine(rule, value, values)
        result = json.dumps(combined, indent=2)
except Exception:
    result = STEP_FAILED
