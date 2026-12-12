"""Calls to DeepSeek's own API (config deepseek-flash-direct in open_models.py) through the OpenRouter path of
slbench.run, without editing run.py: install() wraps run.py's _post for its own process only.

A request whose model is "deepseek-flash" goes to DeepSeek's URL with DEEPSEEK_API_KEY from pilot/.env (never printed).
OpenRouter's provider block is dropped, the reasoning effort is sent as reasoning_effort, and (by default) thinking is
asked for explicitly with "thinking": {"type": "enabled"}: on 3 November a call with reasoning_effort "high" alone came
back with 0 reasoning tokens, while the docs say that alone selects thinking (https://api-docs.deepseek.com/guides/
thinking_mode). The answer is turned back into OpenRouter's shape: reasoning_content becomes reasoning, the cost is worked
out from the token counts (cache hits; peak or off-peak by the time the call started), and the host is "DeepSeek".
Every other request goes to OpenRouter unchanged.

Each DeepSeek response is also appended to raw_log (one JSON line: time, the request without its messages, a hash of the
user message, finish reason, whether reasoning_content was absent, null or empty, its length, the full usage and the
cost), since run.py keeps only part of it. An answer with 0 reasoning tokens is recorded as a failure when
require_reasoning is on, so the next run retries it instead of grading it; its cost is still billed and is in raw_log.
At most 2 retries of a server error, and a wall-clock limit per call (40 minutes), so a hang is recorded as a failure.
"""
from __future__ import annotations

import hashlib
import json
import threading
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout
from datetime import datetime, timezone
from pathlib import Path

from . import open_models
from . import run as slrun

CONFIG = open_models.config("deepseek-flash-direct")
LIMIT_S = 40 * 60
_pool = ThreadPoolExecutor(max_workers=32)
_lock = threading.Lock()


def off_peak(when: datetime) -> bool:
    """DeepSeek's off-peak hours: everything outside 01:00 to 04:00 and 06:00 to 10:00 UTC, Monday to Friday
    (https://api-docs.deepseek.com/quick_start/pricing; Chinese public holidays are off-peak too, not modelled)."""
    return when.weekday() >= 5 or not (1 <= when.hour < 4 or 6 <= when.hour < 10)


def cost(usage: dict, when: datetime) -> float:
    pin, pout = CONFIG["price_off_peak"] if off_peak(when) else CONFIG["price"]
    hit_in = CONFIG["price_cache_hit"][1 if off_peak(when) else 0]
    hit = usage.get("prompt_cache_hit_tokens") or 0
    miss = usage.get("prompt_cache_miss_tokens", (usage.get("prompt_tokens") or 0) - hit)
    return (hit * hit_in + miss * pin + (usage.get("completion_tokens") or 0) * pout) / 1e6


def deepseek_body(body: dict, thinking: bool) -> dict:
    out = {k: v for k, v in body.items() if k not in ("provider", "reasoning")}
    if (body.get("reasoning") or {}).get("effort"):
        out["reasoning_effort"] = body["reasoning"]["effort"]
    if thinking:
        out["thinking"] = {"type": "enabled"}
    return out


def reasoning_tokens(resp: dict) -> int | None:
    return ((resp.get("usage") or {}).get("completion_tokens_details") or {}).get("reasoning_tokens")


def raw_entry(body: dict, resp: dict, when: datetime) -> dict:
    user = next((m["content"] for m in body.get("messages", []) if m.get("role") == "user"), "")
    ch = (resp.get("choices") or [{}])[0]
    msg = ch.get("message") or {}
    rc = msg.get("reasoning_content", "<absent>")
    return {"time_utc": when.strftime("%Y-%m-%dT%H:%M:%SZ"), "off_peak": off_peak(when),
            "request": {k: v for k, v in body.items() if k != "messages"},
            "user_sha256": hashlib.sha256(user.encode()).hexdigest(), "model": resp.get("model"),
            "finish_reason": ch.get("finish_reason"),
            "reasoning_content": "absent" if rc == "<absent>" else "null" if rc is None else "empty" if rc == "" else "present",
            "reasoning_chars": len(rc) if isinstance(rc, str) and rc != "<absent>" else 0,
            "content_chars": len(msg.get("content") or ""), "usage": resp.get("usage"), "error": resp.get("error"),
            "cost_usd": round(cost(resp.get("usage") or {}, when), 8)}


def to_openrouter_shape(resp: dict, when: datetime) -> dict:
    if resp.get("error"):
        return resp
    for ch in resp.get("choices") or []:
        msg = ch.get("message") or {}
        if msg.get("reasoning_content") and not msg.get("reasoning"):
            msg["reasoning"] = msg["reasoning_content"]
    u = resp.setdefault("usage", {})
    u["cost"] = round(cost(u, when), 8)
    resp["provider"] = "DeepSeek"
    return resp


def install(raw_log: Path, thinking: bool = True, require_reasoning: bool = True, env_file: Path = Path("../pilot/.env")) -> None:
    key = open_models.read_key(var=CONFIG["key_var"], env_file=env_file)
    orig = slrun._post

    def post(url, headers, body, retries=3):
        if body.get("model") != CONFIG["model"]:
            return orig(url, headers, body, retries)
        when = datetime.now(timezone.utc)
        sent = deepseek_body(body, thinking)
        fut = _pool.submit(orig, CONFIG["url"], {"authorization": f"Bearer {key}"}, sent, 3)
        try:
            resp = fut.result(timeout=LIMIT_S)
        except FutureTimeout:
            raise TimeoutError(f"no answer within {LIMIT_S // 60} minutes (client wall-clock limit)")
        with _lock, open(raw_log, "a", encoding="utf-8") as f:
            f.write(json.dumps(raw_entry(sent, resp, when)) + "\n")
        if require_reasoning and not resp.get("error") and not reasoning_tokens(resp):
            raise RuntimeError(f"no reasoning: DeepSeek answered with {reasoning_tokens(resp)} reasoning tokens "
                               f"(thinking {'asked for' if thinking else 'not set'}); billed, see {raw_log.name}")
        return to_openrouter_shape(resp, when)

    slrun._post = post
