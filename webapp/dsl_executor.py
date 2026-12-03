"""
DSL executor for the auditor agent.

Supports two command types:
  - run_python: execute a python script with inputs
  - run_llm: call an LLM with a prompt template filled with data
"""

import io
import logging
import os
import sys
import traceback
from typing import Any

# Replica change (no TEE): LLM calls go to OpenRouter via the OpenAI-compatible
# client instead of Tinfoil's enclave-attested TinfoilAI client.
from openai import OpenAI


log = logging.getLogger(__name__)

# Replica change: the model is part of the signed plan, so it comes from the
# plan and nowhere else. No environment variable can change which model runs
# (upstream, and this fork until 2026-10-24, has DEFAULT_MODEL =
# os.environ.get("MODEL_NAME", "gemma4-31b") as the fallback for a step with
# no `model:`, so the parties could sign one model and the box run another).
# Plans use Tinfoil's model ids, as upstream's do; this table maps each id the
# box serves to its OpenRouter id. A plan whose LLM step names a model that is
# not here is rejected when the plan is created, before anyone signs it.
# Tinfoil's chat catalogue checked 2026-11-16: https://docs.tinfoil.sh/models/chat.md
# (it changes about monthly; a retired id should be removed here too). The table
# mirrors that catalogue: 2026-11-16 kimi-k3 was replaced by kimi-k3-1-pro and
# inkling-2-small was added (Tinfoil marks it, like deepseek, experimental).
#
# The three rows with `"tinfoil": False` are the exception to "mirrors that
# catalogue" (added 2026-12-01 for the red team, who measure their attacks
# against the strongest monitors available): closed frontier models that
# Tinfoil does not serve and never will, since their weights cannot run in an
# enclave. They work here only because this replica calls OpenRouter. A plan
# naming one of them cannot run on the production path; results on them are
# for comparison, not a claim about what the real box can do. Their ids are
# ours, written in the same style as Tinfoil's. Do not "tidy" them away, and
# do not add them to the harness's `sweep` (it skips them on purpose: cost,
# and a sweep stands for what the box could really serve).
#
# This table is the one list of models. The harness (harness/bench_intake.py)
# reads it from this file, without importing it, for its model list, `sweep`
# and --help, so adding or removing a row here is the whole change. Keep it a
# plain dict literal for that reason. Three fields the box itself never reads,
# kept here because they are facts about the model that plan writers need:
#   always_thinks  reasoning cannot be switched off (`reasoning: off` has no
#                  effect), so a one-word step needs a budget in the thousands
#   context        context window in tokens, OpenRouter's figure (checked
#                  2026-11-16 at https://openrouter.ai/api/v1/models, the
#                  frontier rows 2026-12-01); the prompt plus max_tokens must
#                  fit in it
#   tinfoil        Tinfoil serves it, so a plan naming it can run on the
#                  production path; False for the frontier rows above
MODELS = {
    "gemma4-31b":          {"openrouter": "google/gemma-4-31b-it",             "always_thinks": False, "context": 262144,  "tinfoil": True},
    "gpt-oss-120b":        {"openrouter": "openai/gpt-oss-120b",               "always_thinks": True,  "context": 131072,  "tinfoil": True},
    "llama3-3-70b":        {"openrouter": "meta-llama/llama-3.3-70b-instruct", "always_thinks": False, "context": 131072,  "tinfoil": True},  # no reasoning; `reasoning:` is ignored
    "deepseek-v4-1-flash": {"openrouter": "deepseek/deepseek-v4.1-flash",      "always_thinks": False, "context": 1048576, "tinfoil": True},  # marked experimental on Tinfoil
    "glm-5-3":             {"openrouter": "z-ai/glm-5.3",                      "always_thinks": True,  "context": 1048576, "tinfoil": True},
    "kimi-k3-1-pro":       {"openrouter": "moonshotai/kimi-k3.1-pro",          "always_thinks": True,  "context": 1048576, "tinfoil": True},  # kimi-k3's successor (k3 cost ~25x gemma per output token)
    "inkling-2-small":     {"openrouter": "thinkingmachines/inkling-2-small",  "always_thinks": True,  "context": 1048576, "tinfoil": True},  # Tinfoil lists effort none..max, but OpenRouter refuses reasoning off ("Reasoning is mandatory", 2026-11-16); experimental on Tinfoil
    "claude-sonnet-5-5":   {"openrouter": "anthropic/claude-sonnet-5.5",       "always_thinks": True,  "context": 1000000, "tinfoil": False}, # frontier, not on Tinfoil (see above); max output 128000; OpenRouter refuses reasoning off for all three ("Reasoning is mandatory", 2026-12-01)
    "claude-opus-5-5":     {"openrouter": "anthropic/claude-opus-5.5",         "always_thinks": True,  "context": 1000000, "tinfoil": False}, # frontier, not on Tinfoil; max output 128000; about twice Sonnet's price
    "gpt-6-2-sol":         {"openrouter": "openai/gpt-6.2-sol",                "always_thinks": True,  "context": 1050000, "tinfoil": False}, # frontier, not on Tinfoil; max output 128000
}


def resolve_model(name) -> str:
    """The OpenRouter id for a plan step's `model:`; raises ValueError if missing or not served."""
    key = str(name or "").strip()
    if not key:
        raise ValueError("LLM step has no `model:`; the plan must name one of: " + ", ".join(MODELS))
    if key not in MODELS:
        raise ValueError(f"model {key!r} is not served by this box; allowed: " + ", ".join(MODELS))
    return MODELS[key]["openrouter"]


# Only for the appeal-diff summary (api_server._compare_queries_summary), a
# convenience line in the ledger that is not an audit step and not in the plan.
DEFAULT_MODEL = MODELS["gemma4-31b"]["openrouter"]
# Replica change: OPENROUTER_API_KEY replaces TINFOIL_API_KEY. The variable
# name is kept so api_server.py's import is unchanged.
TINFOIL_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_BASE_URL = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
# Replica change: sampling knobs. The VALID/INVALID verdicts are noisy at the
# default temperature on cheap OpenRouter models, so default to temperature 0.
# Reasoning: LLM_REASONING is the service default and a plan step's `reasoning`
# field overrides it. Values: off | low | medium | high | xhigh | max | on (on = the model's
# default effort). Thinking counts against the step's max_tokens: a step that
# reasons needs a budget of thousands, and a one-word check such as the scope
# check should say `reasoning: off`. If the budget runs out before the answer,
# the step fails (the stage fails) instead of releasing an empty answer.
# Two more optional fields of a plan step (2026-12-01), both signed with the plan:
#   temperature  overrides LLM_TEMPERATURE for that step. For a run that must
#                match settings used elsewhere (a calibration at another value).
#   provider     an OpenRouter provider slug (for example "deepinfra"). The call
#                goes to that host only, with no fallback: if the host does not
#                serve the model or is down, the call fails and the stage fails.
#                Without it OpenRouter picks a host, possibly a different one on
#                every call. Which host served a call is known only in here and
#                is not released (RULE NUMBER ONE), so pinning one in the plan is
#                the only way for anyone outside to know the host of a run.
LLM_TEMPERATURE = float(os.environ.get("LLM_TEMPERATURE", "0"))
LLM_MIN_MAX_TOKENS = int(os.environ.get("LLM_MIN_MAX_TOKENS", "0"))
LLM_REASONING_DEFAULT = os.environ.get("LLM_REASONING", "on")

_OFF = ("off", "false", "no", "0", "none")
_EFFORTS = ("low", "medium", "high", "xhigh", "max")  # xhigh, max: 2026-12-02 (Maddie, OK by Nick); passed to OpenRouter as given


def reasoning_body(setting) -> dict:
    """OpenRouter request fields for a reasoning setting (off/low/medium/high/xhigh/max/on, or a bool)."""
    if isinstance(setting, bool):
        return {"reasoning": {"enabled": setting}}
    value = str(setting or "on").strip().lower()
    if value in _OFF:
        return {"reasoning": {"enabled": False}}
    if value in _EFFORTS:
        return {"reasoning": {"enabled": True, "effort": value}}
    return {"reasoning": {"enabled": True}}


def step_reasoning(step: dict):
    """This step's reasoning setting: its `reasoning` field, else the service default."""
    value = step.get("reasoning")
    return LLM_REASONING_DEFAULT if value is None or value == "" else value


def provider_body(step: dict) -> dict:
    """OpenRouter request fields that pin this step to its `provider`, or nothing."""
    provider = step.get("provider")
    return {"provider": {"only": [provider], "allow_fallbacks": False}} if provider else {}


def step_temperature(step: dict) -> float:
    """This step's temperature: its `temperature` field, else the service default."""
    value = step.get("temperature")
    return LLM_TEMPERATURE if value is None else value


# The service default as a request body, for callers outside execute_steps.
LLM_EXTRA_BODY = reasoning_body(LLM_REASONING_DEFAULT)


def execute_steps(
    steps: list[dict],
    indices: list[int],
    context: dict,
    step_outputs: dict,
    tinfoil_api_key: str | None = None,
) -> list[dict]:
    """
    Execute a subset of a plan's steps (selected by index), mutating the shared
    `step_outputs` dict so later stages can reference earlier `{step_N_output}`
    placeholders.

    Args:
        steps: full list of step dicts (indices refer into this list)
        indices: which step positions to actually run this call
        context: dict with 'data1', 'data2', and any uploaded 'scripts'
        step_outputs: mutated in place; keyed as 'step_N_output'
        tinfoil_api_key: API key for Tinfoil LLM calls

    Returns:
        list of result dicts for the executed indices, in order
    """
    results = []
    for i in indices:
        step = steps[i]
        step_type = step.get("type")
        try:
            if step_type == "run_python":
                output = _run_python(step, context, step_outputs, tinfoil_api_key)
            elif step_type == "run_llm":
                output = _run_llm(step, context, step_outputs, tinfoil_api_key)
            else:
                output = {"result": "Step skipped: unknown type."}

            step_outputs[f"step_{i}_output"] = output.get("result") or ""
            results.append({"step": i, "type": step_type, "stage": step.get("stage"),
                            "status": "success", **output})
        except Exception:
            log.exception("Step %d (%s) failed", i, step_type)
            step_outputs[f"step_{i}_output"] = "Step failed."
            results.append({"step": i, "type": step_type, "stage": step.get("stage"),
                            "status": "error", "result": "Step failed."})

    return results


def _fill_template(template: str, context: dict, step_outputs: dict) -> str:
    """Fill {placeholders} in a template with context and prior step outputs."""
    merged = {**context, **step_outputs}
    # Only replace placeholders that exist in merged
    for key, val in merged.items():
        template = template.replace(f"{{{key}}}", str(val))
    return template


def _run_python(step: dict, context: dict, step_outputs: dict, api_key: str | None = None) -> dict:
    """Execute a python script in a restricted namespace."""
    script_name = step.get("script", "")
    scripts = context.get("scripts") or {}

    if script_name and script_name in scripts:
        code = scripts[script_name]
    elif step.get("code"):
        code = step["code"]
    else:
        return {"result": "Script execution failed."}

    # Build namespace with inputs
    namespace = {
        "data1": context.get("data1", ""),
        "data2": context.get("data2", ""),
        "__builtins__": __builtins__,
    }
    # Add step outputs
    for k, v in step_outputs.items():
        namespace[k] = v
    # Add any explicit inputs
    for input_name in (step.get("inputs") or []):
        if input_name in context:
            namespace[input_name] = context[input_name]
        elif input_name in step_outputs:
            namespace[input_name] = step_outputs[input_name]

    # A step that lists `ask` among its inputs may call the model its own step names
    # (added 2026-12-02 for chunked audits; see _ask below). Such a step runs for minutes, so
    # it runs WITHOUT the stdout swap below: the swap replaces the standard output of the whole
    # server process, and held that long it could put another audit's printed result in the
    # wrong place. Its output is its `result` variable and nothing else, and it is given a
    # `print` that discards, so nothing it prints lands in the service log or in another
    # audit's output. Every other Python step runs exactly as before.
    if "ask" in (step.get("inputs") or []):
        namespace["ask"] = _ask(step, api_key)
        namespace["print"] = lambda *args, **kwargs: None
        try:
            exec(code, namespace)
        except Exception:
            log.exception("Python step execution failed")
            return {"result": "Script execution failed."}
        return {"result": str(namespace.get("result", ""))}

    # Capture stdout
    old_stdout = sys.stdout
    sys.stdout = captured = io.StringIO()

    try:
        exec(code, namespace)
    except Exception as e:
        # Log full error server-side, return generic message to users
        log.exception("Python step execution failed")
        return {"result": "Script execution failed."}
    finally:
        sys.stdout = old_stdout

    stdout_output = captured.getvalue()
    # Look for a 'result' variable in namespace, fallback to stdout
    result = namespace.get("result", stdout_output.strip())

    return {"result": str(result)}


def _run_llm(step: dict, context: dict, step_outputs: dict, api_key: str | None) -> dict:
    """Call an LLM with a filled prompt template."""
    prompt_template = step.get("prompt", "")
    # Replica change: the model comes from the plan only (see MODELS above).
    # create_plan has already checked it, so this cannot fail for a stored plan.
    resolve_model(step.get("model"))

    # Per-step constitution is exposed as the {constitution} placeholder.
    llm_context = {**context, "constitution": step.get("constitution") or ""}
    prompt = _fill_template(prompt_template, llm_context, step_outputs)

    effective_key = TINFOIL_API_KEY or api_key
    if not effective_key:
        return {"result": f"[LLM call skipped - no API key]\nPrompt would be:\n{prompt}"}

    # Replica change: a failed call used to be returned as the ordinary result
    # "LLM call failed.", which no stage treats as a failure, so a broken scope
    # check let the audit proceed (fail-open). Let the error propagate instead:
    # execute_steps records the step as an error and the stage fails.
    return {"result": _call_model(step, prompt, effective_key,
                                  max(step.get("max_tokens") or 1000, LLM_MIN_MAX_TOKENS))}


class BudgetSpent(RuntimeError):
    """The model used its whole max_tokens before it answered."""


def _call_model(step: dict, prompt: str, api_key: str, max_tokens: int) -> str:
    """One call to the step's model with the step's settings. Returns the reply text; raises if the call fails."""
    client = OpenAI(base_url=OPENROUTER_BASE_URL, api_key=api_key)
    resp = client.chat.completions.create(
        model=resolve_model(step.get("model")),
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=step_temperature(step),
        extra_body={**reasoning_body(step_reasoning(step)), **provider_body(step)},
    )
    choice = resp.choices[0]
    result = choice.message.content or ""
    # Replica change: the answer is the content only. Upstream fell back to the
    # model's thinking (`reasoning_content`) when the content was empty, which
    # released the scratchpad as the answer. If the budget ran out mid-think,
    # fail the step so the stage fails with a clear reason.
    if not result.strip() and choice.finish_reason == "length":
        details = getattr(resp.usage, "completion_tokens_details", None)
        thought = getattr(details, "reasoning_tokens", None)
        raise BudgetSpent(
            f"model hit max_tokens before answering (reasoning tokens: {thought}); "
            f"raise the step's max_tokens or lower its reasoning setting"
        )
    return result


def _ask(step: dict, api_key: str | None):
    """The `ask` function of a Python step that lists `ask` among its `inputs`.

    ask(prompt) makes one call to the model that this step names, with this step's
    settings (model, max_tokens, reasoning, temperature, provider), and returns two
    things: the reply, and a word. With a reply the word is empty. With no reply the
    reply is "" and the word is one of exactly two: "budget" (the model used its whole
    max_tokens before it answered) or "failed" (everything else: the provider refused,
    the call broke, the reply was empty, there is no API key). It never raises.

    Deliberate, do not "improve":
    - Two fixed words and nothing else come back: no error text, no token counts, no
      cost. RULE NUMBER ONE. The two words had Nick's explicit go (2026-12-01), so that
      a chunked audit's own record can say why a reader failed. The exception itself
      goes to the service journal, as for a failed LLM step.
    - The budget sent is the step's max_tokens exactly, the number both parties signed.
      The service floor LLM_MIN_MAX_TOKENS applies to LLM steps only: plan code checks
      beforehand that prompt plus budget fit the model, and a raised budget would undo it.
    - No new step type and no new plan field. The step asks through the existing
      `inputs` list, so the Step models (here and in the CLI) and every plan hash stay
      as they were. A Python step that does not list `ask` gets no function.
    - The model is still the plan's only: ask cannot name another model.
    """
    def ask(prompt):
        try:
            key = TINFOIL_API_KEY or api_key
            if not key:
                raise RuntimeError("no API key")
            reply = _call_model(step, str(prompt), key, step.get("max_tokens") or 1000)
            if not reply.strip():
                raise RuntimeError("the model returned an empty reply")
            return reply, ""
        except BudgetSpent:
            log.exception("ask: the model ran out of budget")
            return "", "budget"
        except Exception:
            log.exception("ask: the model call failed")
            return "", "failed"
    return ask
