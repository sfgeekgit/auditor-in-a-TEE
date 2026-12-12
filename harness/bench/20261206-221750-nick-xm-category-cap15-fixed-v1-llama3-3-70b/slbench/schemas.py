"""JSON Schemas for the auditor replies, one next to each set of output instructions.

A schema allows exactly what its instructions ask for, no tighter: every key the instructions list (all of them
required, no others), its type, the listed values of a choice, the 0-100 range of a score, and nothing about lengths.
It applies to the JSON object in the reply, after slbench.run.parse_output has taken it out of any code fence.
`validate` checks the small part of JSON Schema these use, so the tests need no extra package.
"""
from __future__ import annotations

STR = {"type": "string"}
STRINGS = {"type": "array", "items": STR}
SCORE = {"type": "integer", "minimum": 0, "maximum": 100}


def obj(**props) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def array(items: dict) -> dict:
    return {"type": "array", "items": items}


def one_of(*values, null: bool = False) -> dict:
    return {"enum": list(values) + ([None] if null else [])}


def document(schema: dict) -> dict:
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", **schema}


_TYPES = {"object": dict, "array": list, "string": str, "null": type(None), "boolean": bool}


def _is(value, t: str) -> bool:
    if t == "integer":  # JSON Schema counts 3.0 as an integer, and true is not one
        return not isinstance(value, bool) and (isinstance(value, int) or (isinstance(value, float) and value.is_integer()))
    if t == "number":
        return not isinstance(value, bool) and isinstance(value, (int, float))
    return isinstance(value, _TYPES[t])


def validate(value, schema: dict, path: str = "$") -> list[str]:
    """The ways `value` breaks `schema` (empty if it fits)."""
    if "enum" in schema:
        return [] if value in schema["enum"] else [f"{path}: {value!r} is not one of {schema['enum']}"]
    types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
    if not any(_is(value, t) for t in types):
        return [f"{path}: expected {' or '.join(types)}, got {type(value).__name__}"]
    errors = []
    if isinstance(value, dict):
        props = schema.get("properties", {})
        errors += [f"{path}: missing {k!r}" for k in schema.get("required", []) if k not in value]
        if schema.get("additionalProperties") is False:
            errors += [f"{path}: unexpected {k!r}" for k in value if k not in props]
        for k, v in value.items():
            if k in props:
                errors += validate(v, props[k], f"{path}.{k}")
    elif isinstance(value, list) and "items" in schema:
        for i, v in enumerate(value):
            errors += validate(v, schema["items"], f"{path}[{i}]")
    elif _is(value, "number"):
        if value < schema.get("minimum", value) or value > schema.get("maximum", value):
            errors.append(f"{path}: {value} is outside {schema.get('minimum')} to {schema.get('maximum')}")
    return errors
