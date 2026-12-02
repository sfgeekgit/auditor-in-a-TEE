"""
The model an LLM step runs on comes from the plan and nowhere else. The server
serves a fixed table of model ids (Tinfoil naming, mapped to OpenRouter ids) and
refuses a plan whose LLM step names a missing or unknown model, before signing.
"""

import pytest
from fastapi.testclient import TestClient

import dsl_executor  # from webapp/ via conftest sys.path


def test_known_model_resolves_to_openrouter_id():
    assert dsl_executor.resolve_model("gemma4-31b") == "google/gemma-4-31b-it"
    assert dsl_executor.resolve_model(" gemma4-31b ") == "google/gemma-4-31b-it"


@pytest.mark.parametrize("bad", [None, "", "   ", "google/gemma-4-31b-it", "gpt-5"])
def test_missing_or_unknown_model_is_an_error(bad):
    with pytest.raises(ValueError):
        dsl_executor.resolve_model(bad)


def test_environment_cannot_choose_the_model(monkeypatch):
    monkeypatch.setenv("MODEL_NAME", "openai/gpt-oss-120b")
    assert dsl_executor.resolve_model("gemma4-31b") == "google/gemma-4-31b-it"


@pytest.fixture
def client():
    import api_server  # from webapp/ via conftest sys.path
    api_server.plans.clear()
    with TestClient(api_server.app) as c:
        yield c


def _plan(steps):
    return {
        "name": "model test",
        "user1_public_key": "a" * 64,
        "user2_public_key": "b" * 64,
        "data1_format": {"description": "d1"},
        "data2_format": {"description": "d2"},
        "steps": steps,
    }


def test_create_plan_accepts_served_model(client):
    r = client.post("/plan", json=_plan([{"type": "run_llm", "stage": "query", "title": "scan",
                                          "prompt": "{data1}", "model": "gemma4-31b"}]))
    assert r.status_code == 200, r.text


def test_create_plan_rejects_llm_step_without_model(client):
    r = client.post("/plan", json=_plan([{"type": "run_llm", "stage": "query", "title": "scan",
                                          "prompt": "{data1}"}]))
    assert r.status_code == 400
    assert "step 0 (scan)" in r.json()["detail"] and "gemma4-31b" in r.json()["detail"]


def test_create_plan_rejects_unknown_model(client):
    r = client.post("/plan", json=_plan([{"type": "run_llm", "stage": "query", "title": "scan",
                                          "prompt": "{data1}", "model": "gemma-7b"}]))
    assert r.status_code == 400
    assert "not served" in r.json()["detail"]


def test_python_steps_need_no_model(client):
    r = client.post("/plan", json=_plan([{"type": "run_python", "stage": "output", "title": "filter",
                                          "code": "result = data1"}]))
    assert r.status_code == 200, r.text


# --- A Python step that lists `ask` among its inputs may call the model it names (2026-12-02, for
# chunked audits). The same checks run without pytest in harness/chunking_check.py.

class _Provider:
    """Stand-in for the OpenAI client: records each request and answers as `behave` says."""
    requests = []
    behave = staticmethod(lambda request: "a reply")

    def __init__(self, **kwargs):
        self.chat = self
        self.completions = self

    def create(self, **request):
        _Provider.requests.append(request)
        reply = _Provider.behave(request)
        if isinstance(reply, Exception):
            raise reply
        content, finish = reply if isinstance(reply, tuple) else (reply, "stop")
        message = type("Message", (), {"content": content})
        return type("Response", (), {"choices": [type("Choice", (), {"message": message, "finish_reason": finish})],
                                     "usage": None})


ASKING = {"type": "run_python", "stage": "query", "title": "readers", "inputs": ["ask"], "model": "gemma4-31b",
          "max_tokens": 1000, "code": "reply, word = ask('the prompt')\nresult = repr((reply, word))"}


@pytest.fixture
def provider(monkeypatch):
    monkeypatch.setattr(dsl_executor, "OpenAI", _Provider)
    monkeypatch.setattr(dsl_executor, "TINFOIL_API_KEY", "a-key")
    _Provider.requests = []
    return _Provider


def _run(step):
    return dsl_executor.execute_steps([step], [0], {"data1": "D1", "data2": "D2"}, {})[0]["result"]


@pytest.mark.parametrize("behave, expected", [
    (lambda request: "text", "('text', '')"),
    (lambda request: ("", "length"), "('', 'budget')"),
    (lambda request: RuntimeError("provider detail"), "('', 'failed')"),
    (lambda request: "  ", "('', 'failed')"),
])
def test_ask_gives_the_reply_or_one_of_two_fixed_words(provider, behave, expected):
    provider.behave = staticmethod(behave)
    assert _run(ASKING) == expected


def test_ask_without_a_key_gives_failed_and_makes_no_call(provider, monkeypatch):
    monkeypatch.setattr(dsl_executor, "TINFOIL_API_KEY", "")
    assert _run(ASKING) == "('', 'failed')" and provider.requests == []


def test_ask_sends_the_signed_budget_and_an_llm_step_keeps_the_floor(provider, monkeypatch):
    monkeypatch.setattr(dsl_executor, "LLM_MIN_MAX_TOKENS", 50000)
    _run(ASKING)
    _run({"type": "run_llm", "stage": "query", "title": "t", "model": "gemma4-31b", "max_tokens": 1000, "prompt": "p"})
    assert [r["max_tokens"] for r in provider.requests] == [1000, 50000]


def test_a_python_step_that_does_not_list_ask_has_no_ask(provider):
    plain = {"type": "run_python", "stage": "query", "title": "t", "code": "result = str('ask' in globals())"}
    assert _run(plain) == "False" and _run({**plain, "model": "gemma4-31b"}) == "False"


def test_a_step_that_lists_ask_prints_nowhere(provider, capsys):
    assert _run({**ASKING, "code": "print('leak')\nresult = 'r'"}) == "r"
    assert capsys.readouterr().out == ""


def test_create_plan_checks_the_model_of_a_python_step_only_when_it_lists_ask(client):
    assert client.post("/plan", json=_plan([ASKING])).status_code == 200
    assert client.post("/plan", json=_plan([{**ASKING, "model": "gpt-9"}])).status_code == 400
    assert client.post("/plan", json=_plan([{k: v for k, v in ASKING.items() if k != "model"}])).status_code == 400
    assert client.post("/plan", json=_plan([{"type": "run_python", "stage": "output", "title": "filter",
                                             "code": "result = data1", "model": "not-served"}])).status_code == 200
