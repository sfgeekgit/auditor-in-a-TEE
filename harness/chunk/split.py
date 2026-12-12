# The signed splitter in pieces.py also runs in local preflight. Only preflight explains errors.
try:
    result = json.dumps(split(json.loads(SETTINGS_TEXT), data1))
except Exception:
    result = STEP_FAILED
