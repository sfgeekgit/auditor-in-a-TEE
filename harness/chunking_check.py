#!/usr/bin/env python3
"""Free checks for chunked audits (the acceptance list of harness/chunking-spec.md, section 15.1).
No box call, no model call, no cost.

    /opt/loyalty/venv/bin/python chunking_check.py     # everything, the box checks included
    python3 chunking_check.py                          # the same without the box checks, and says so

Why two Pythons: the box's code imports `openai`, which only the service's environment has. Nothing
is installed anywhere for this script. In the box checks the call to the provider is replaced by a
stand-in, so no key is used and the running service is not touched.

Plain asserts with the made-up data inside, in the style of bench_intake_check.py, not a test
framework. Run it after any change to chunking.py, chunk/, plan_bench.yaml, bench_intake.py or the
box. One line per check; it stops at the first failure.
"""
import io, json, sys, threading
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(label, cond):
    print(("ok   " if cond else "FAIL ") + label, flush=True)
    if not cond:
        sys.exit(1)


# ======================================================================================
# The box: a Python step that lists `ask` may call the model its step names (spec 8.1)
# ======================================================================================
def box_checks():
    sys.path.insert(0, str(HERE.parent / "webapp"))
    try:
        import dsl_executor as dx
    except ImportError as e:
        print(f"SKIPPED the box checks: {e}. Run this script with /opt/loyalty/venv/bin/python to include them.")
        return
    import api_server, logging
    from fastapi import HTTPException
    logging.disable(logging.CRITICAL)   # the box logs every failed call; here they are made on purpose

    class Provider:
        """Stand-in for the OpenAI client: records each request and answers as `behave` says."""
        requests = []
        behave = staticmethod(lambda request: "a reply")

        def __init__(self, **kwargs):
            self.chat = self
            self.completions = self

        def create(self, **request):
            Provider.requests.append(request)
            reply = Provider.behave(request)
            if isinstance(reply, Exception):
                raise reply
            content, finish = reply if isinstance(reply, tuple) else (reply, "stop")
            message = type("Message", (), {"content": content})
            return type("Response", (), {"choices": [type("Choice", (), {"message": message, "finish_reason": finish})],
                                         "usage": None})

    dx.OpenAI = Provider
    asking = {"type": "run_python", "stage": "query", "title": "t", "inputs": ["ask"], "model": "gemma4-31b",
              "max_tokens": 1000, "code": "reply, word = ask('the prompt')\nresult = repr((reply, word)) + ' and carried on'"}

    def run(step, key="a-key", context=None):
        dx.TINFOIL_API_KEY = key
        Provider.requests = []
        try:
            return dx.execute_steps([step], [0], context or {"data1": "D1", "data2": "D2"}, {})[0]
        finally:
            dx.TINFOIL_API_KEY = ""

    Provider.behave = staticmethod(lambda request: "the stand-in's text")
    r = run(asking)
    check("box: a Python step that lists ask gets the function; a reply comes back with an empty word",
          r["result"] == "(\"the stand-in's text\", '') and carried on" and r["status"] == "success")
    check("box: ...and the call went to the step's own model with the prompt",
          Provider.requests[0]["model"] == "google/gemma-4-31b-it"
          and Provider.requests[0]["messages"] == [{"role": "user", "content": "the prompt"}])
    Provider.behave = staticmethod(lambda request: ("", "length"))
    check("box: the whole budget spent before an answer gives no text and the word budget",
          run(asking)["result"] == "('', 'budget') and carried on")
    Provider.behave = staticmethod(lambda request: RuntimeError("provider said no, with details"))
    check("box: any other error gives no text and the word failed, and nothing of the error",
          run(asking)["result"] == "('', 'failed') and carried on")
    Provider.behave = staticmethod(lambda request: "   ")
    check("box: an empty reply gives the word failed", run(asking)["result"] == "('', 'failed') and carried on")
    Provider.behave = staticmethod(lambda request: "x")
    r = run(asking, key="")
    check("box: no API key gives the word failed, and no call is made",
          r["result"] == "('', 'failed') and carried on" and Provider.requests == [])

    dx.LLM_MIN_MAX_TOKENS = 50000
    run(asking)
    sent_by_ask = Provider.requests[0]["max_tokens"]
    run({"type": "run_llm", "stage": "query", "title": "t", "model": "gemma4-31b", "max_tokens": 1000, "prompt": "p"})
    check("box: the budget sent through ask is the signed one, also under a service floor; an LLM step still gets the floor",
          sent_by_ask == 1000 and Provider.requests[0]["max_tokens"] == 50000)
    dx.LLM_MIN_MAX_TOKENS = 0

    plain = {"type": "run_python", "stage": "query", "title": "t", "code": "result = str('ask' in globals())"}
    check("box: a Python step that does not list ask has no such function, with or without a model",
          run(plain)["result"] == "False" and run({**plain, "model": "gemma4-31b"})["result"] == "False"
          and run({**plain, "inputs": ["data1"]})["result"] == "False")
    check("box: an ordinary Python step still gives what it prints",
          run({"type": "run_python", "stage": "query", "title": "t", "code": "print('printed ' + data1)"})["result"] == "printed D1")

    def create(steps):
        try:
            api_server.create_plan(api_server.CreatePlanRequest(
                name="check", user1_public_key="a" * 64, user2_public_key="b" * 64,
                data1_format={"description": "d1"}, data2_format={"description": "d2"}, steps=steps))
            return "created"
        except HTTPException as e:
            return e.detail
    check("box: a plan whose Python step lists ask with a served model is created", create([asking]) == "created")
    check("box: ...with an unknown model it is refused", "not served" in create([{**asking, "model": "gpt-9"}]))
    check("box: ...with no model it is refused", "no `model:`" in create([{k: v for k, v in asking.items() if k != "model"}]))
    check("box: a Python step that does not list ask is created with any model value, as before",
          create([{**plain, "model": "not-a-model-the-box-serves"}]) == "created")
    api_server.plans.clear()

    # Two audits at once: an ordinary Python step that gives its result by printing runs while a
    # step that lists ask is in the middle of a slow call, and that step prints too.
    in_call, release, b_printed, b_finish = (threading.Event() for _ in range(4))

    def slow(request):
        in_call.set()
        release.wait(10)
        return "slow reply"
    Provider.behave = staticmethod(slow)
    process_stdout = sys.stdout
    sys.stdout = watched = io.StringIO()
    try:
        dx.TINFOIL_API_KEY = "a-key"
        results = {}
        a = threading.Thread(target=lambda: results.update(a=dx.execute_steps(
            [{**asking, "code": "print('A before')\nreply, word = ask('p')\nprint('A after')\nresult = reply"}], [0], {}, {})[0]))
        b = threading.Thread(target=lambda: results.update(b=dx.execute_steps(
            [{"type": "run_python", "stage": "query", "title": "t", "inputs": ["b_printed", "b_finish"],
              "code": "print('the ordinary result')\nb_printed.set()\nb_finish.wait(10)"}], [0],
            {"b_printed": b_printed, "b_finish": b_finish}, {})[0]))
        a.start()
        in_call.wait(10)          # A is inside its model call
        b.start()
        b_printed.wait(10)        # B has printed and still holds the process's stdout
        release.set()
        a.join(10)                # A prints 'A after' while B is running, then ends
        b_finish.set()
        b.join(10)
        same_stream = sys.stdout is watched
    finally:
        sys.stdout = process_stdout
        dx.TINFOIL_API_KEY = ""
    check("box: two audits at once: the ordinary step's result is what it printed and nothing more",
          results["b"]["result"] == "the ordinary result")
    check("box: ...the asking step's prints are nowhere: not in its result, not on the process's standard output",
          results["a"]["result"] == "slow reply" and watched.getvalue() == "")
    check("box: ...and afterwards the process's standard output is the same object as before", same_stream)

    Provider.behave = staticmethod(lambda request: "VALID")
    llm = {"type": "run_llm", "stage": "input", "title": "t", "model": "gemma4-31b", "max_tokens": 20,
           "prompt": "{constitution} / {data1} / {data2}", "constitution": "C"}
    r = run(llm)
    check("box: an LLM step behaves as before", r["result"] == "VALID" and Provider.requests[0]["messages"][0]["content"] == "C / D1 / D2"
          and Provider.requests[0]["max_tokens"] == 20)
    check("box: ...including the text it returns when there is no key",
          run(llm, key="")["result"] == "[LLM call skipped - no API key]\nPrompt would be:\nC / D1 / D2")
    Provider.behave = staticmethod(lambda request: ("", "length"))
    check("box: ...and a spent budget still fails the step", run(llm) == {"step": 0, "type": "run_llm", "stage": "input", "status": "error", "result": "Step failed."})


box_checks()
print("all checks passed")
