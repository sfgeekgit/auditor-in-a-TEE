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
