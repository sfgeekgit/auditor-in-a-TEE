"""Open-weight auditors through OpenRouter (https://openrouter.ai), one pinned host per model.

Use them as auditors named openrouter:<name>, for example openrouter:gpt-oss-120b, with
slbench.run or slbench.open_run.

Why pin a host: OpenRouter can spread one model over many hosts that serve it at different
precisions (for example int4, fp4, fp8 and bf16 copies of gpt-oss-120b), which adds noise to a
benchmark. Each model below is pinned to one host and one precision with fallbacks off. If that
host is down, the call fails and is retried on the next run instead of quietly going elsewhere.

Privacy: every request asks for zero-data-retention hosts only ("zdr": true) and excludes hosts
that store data ("data_collection": "deny"). Also turn on ZDR-only routing in the account's
privacy settings (https://openrouter.ai/settings/privacy); request flags can only tighten it.
Docs: https://openrouter.ai/docs/guides/features/zdr and
https://openrouter.ai/docs/guides/routing/provider-selection

Sampling follows each model card. Reasoning is on for every model that has it; OpenRouter counts
reasoning against max_tokens, like Claude's thinking (https://openrouter.ai/docs/guides/best-practices/reasoning-tokens).

Prices are USD per million tokens as OpenRouter lists them for the pinned host, checked
14 October 2026; the direct category-comparison endpoints were checked 26 November 2026
(https://openrouter.ai/api/v1/models/<model>/endpoints). They are used only for the spending guard.
The real cost of each call comes back from OpenRouter in usage.cost and is what gets recorded.
"""
from __future__ import annotations

import os
from pathlib import Path

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

OPEN_MODELS = {
    # First run, agreed 14 October 2026: the three cheapest.
    "nemotron-3-super": {
        "model": "nvidia/nemotron-3-super-120b-a12b", "developer": "NVIDIA (US)",
        "host": "deepinfra", "quantization": "bf16", "context": 262_144, "max_output": 16_384,
        "price": (0.085, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16",
    },
    "gpt-oss-120b": {
        # The card gives no sampling advice; temperature 1.0 matches the Claude runs' default.
        "model": "openai/gpt-oss-120b", "developer": "OpenAI (US)",
        "host": "deepinfra", "quantization": "bf16", "context": 131_072, "max_output": 117_964,
        "price": (0.037, 0.17), "reasoning": {"effort": "high"}, "temperature": 1.0, "top_p": None,
        "card": "https://huggingface.co/openai/gpt-oss-120b",
    },
    "gemma-4-31b": {
        # The card also recommends top_k=64. It is not sent: not every host accepts it, and with
        # require_parameters on, an unsupported parameter would block the call.
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "deepinfra", "quantization": "fp8", "context": 262_144, "max_output": 16_384,
        "price": (0.20, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-parasail": {
        # The same model and precision (fp8) on Parasail, used on the evening of 23 October when DeepInfra timed out on most
        # calls; zero data retention confirmed by a one-token probe. Settings identical to gemma-4-31b.
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "parasail", "quantization": "fp8", "context": 262_144, "max_output": 16_384,
        "price": (0.15, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    # 29 October: the same model on other hosts, for speed (DeepInfra's standard tier took 12 to 13 minutes a call).
    # Settings identical to gemma-4-31b. "host" may be an endpoint tag, which pins one tier of a host. Retention is not
    # required any more (Evgeniia, 29 October), so a host outside OpenRouter's ZDR list sets "zdr": False.
    "gemma-4-31b-deepinfra-priority": {
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "deepinfra/fp8/priority", "quantization": "fp8", "context": 262_144, "max_output": 16_384,
        "price": (0.30, 0.60), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-crusoe": {
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "crusoe", "quantization": "bf16", "context": 262_144, "max_output": 16_384,
        "price": (0.14, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-novita": {
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "novita", "quantization": "bf16", "context": 262_144, "max_output": 16_384,
        "price": (0.14, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-friendli": {
        # precision not stated by the host; output capped at 8,192 tokens
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "friendli", "quantization": None, "context": 262_144, "max_output": 8_192,
        "price": (0.14, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95, "zdr": False,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-friendli-8k": {
        # gemma-4-31b-friendli under its own name, for runs at the host's full 8,192 output tokens: its reasoning is not cut
        # at 3,600 as DeepInfra's is, so this is a different auditor setting and is graded as one
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "friendli", "quantization": None, "context": 262_144, "max_output": 8_192,
        "price": (0.14, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95, "zdr": False,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-friendli-r": {
        # Friendli with the reasoning budget DeepInfra gives at 6,000 output tokens (3,600): uncapped, Friendli's reasoning
        # ran past 6,000 on 11 of 13 LD-EF twins (29 October)
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "friendli", "quantization": None, "context": 262_144, "max_output": 8_192,
        "price": (0.14, 0.40), "reasoning": {"max_tokens": 3600}, "temperature": 1.0, "top_p": 0.95, "zdr": False,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-think": {
        # The same model and host with a reasoning budget: run with --max-tokens 16000 (the host's cap is 16,384), so
        # effort "high" gives about 12K reasoning tokens instead of the 3,600 that "enabled" at 6,000 output tokens allowed
        # in every call of 22 and 23 October. Everything else is identical to gemma-4-31b.
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "deepinfra", "quantization": "fp8", "context": 262_144, "max_output": 16_384,
        "price": (0.20, 0.40), "reasoning": {"effort": "high"}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "gemma-4-31b-box": {
        # Gemma 4 31B called the way Nick's auditor box calls it (webapp/dsl_executor.py at c1ccc00):
        # one user message holding the whole prompt, reasoning disabled, temperature 0. Pinned to the
        # same host and precision as gemma-4-31b so the two runs differ only in these settings.
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "deepinfra", "quantization": "fp8", "context": 262_144, "max_output": 16_384,
        "price": (0.20, 0.40), "reasoning": {"enabled": False}, "temperature": 0.0, "top_p": None,
        "single_message": True,
        "card": "https://github.com/sfgeekgit/auditor-in-a-TEE",
    },
    # Ready for a later run.
    "nemotron-3-ultra": {
        "model": "nvidia/nemotron-3-ultra-550b-a55b", "developer": "NVIDIA (US)",
        "host": "deepinfra", "quantization": "fp4", "context": 262_144, "max_output": 16_384,
        "price": (0.50, 2.20), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16",
    },
    "mistral-large-3": {
        # No reasoning mode. Mistral's own host; its "zdr" endpoint is the one ZDR routing picks.
        # The only host, and its shared pool on OpenRouter rate-limits (HTTP 429 on 14 Oct 2026),
        # so it gets at most 2 parallel calls.
        "workers": 2,
        "model": "mistralai/mistral-large-2512", "developer": "Mistral AI (France)",
        "host": "mistral", "quantization": None, "context": 262_144, "max_output": 209_715,
        "price": (0.50, 1.50), "reasoning": None, "temperature": 0.1, "top_p": None,
        "card": "https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512",
    },
    "inkling": {
        # The only shortlisted model served with enough context for the long tier (SL-H6).
        "model": "thinkingmachines/inkling", "developer": "Thinking Machines Lab (US)",
        "host": "deepinfra", "quantization": "fp8", "context": 524_288, "max_output": 262_144,
        "price": (0.95, 4.05), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://thinkingmachines.ai/news/introducing-inkling/",
    },
    # Candidates added 14 October 2026 (second round).
    "inkling-small": {
        # Released 30 Jul 2026, Apache 2.0, 276B total / 12B active. Long enough for the long tier.
        "model": "thinkingmachines/inkling-small", "developer": "Thinking Machines Lab (US)",
        "host": "deepinfra", "quantization": "fp8", "context": 524_288, "max_output": 262_144,
        "price": (0.45, 1.20), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://thinkingmachines.ai/model-card/inkling-small/",
    },
    "muse-glimmer-30b": {
        # Released Aug 2026, Apache 2.0, 29.6B dense, distilled from Meta's Muse Spark. The card sets
        # effort with a "Reasoning strength:" line (low to xhigh); OpenRouter's reasoning effort is sent.
        # The card also recommends top_k=64; not sent (see gemma-4-31b).
        "model": "meta/muse-glimmer-30b", "developer": "Meta (US)",
        "host": "deepinfra", "quantization": "bf16", "context": 131_072, "max_output": 16_384,
        "price": (0.30, 1.20), "reasoning": {"effort": "high"}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/meta-models/Muse-Glimmer-30B",
    },
    "mistral-large-4": {
        # Preview API (6 Oct 2026); Mistral says the weights come out at the end of October. Only
        # Mistral hosts it, through the same rate-limited shared pool as mistral-large-3.
        "workers": 2,
        "model": "mistralai/mistral-large-4-0", "developer": "Mistral AI (France)",
        "host": "mistral", "quantization": None, "context": 1_048_576, "max_output": 262_144,
        "price": (0.70, 2.10), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,  # models API, 3 November
        "card": "https://mistral.ai/news/mistral-large-4/",
    },
    # Chinese-developed open weights, added 14 October 2026 as a capability reference: the strongest
    # open weights available, though labs are unlikely to accept them as the auditor. They run on
    # DeepInfra (a US host that keeps no prompts); nothing is sent to the developers' own APIs.
    "deepseek-v4.1-flash": {
        # Released 10 Sep 2026, MIT, 552B total / about 16B active (deepseek-ai/DeepSeek-V4.1-Flash).
        "model": "deepseek/deepseek-v4.1-flash", "developer": "DeepSeek (China)",
        "host": "deepinfra", "quantization": "fp8", "context": 1_048_576, "max_output": 131_072,
        "price": (0.14, 0.42), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
    },
    "deepseek-v4.1-flash-baidu": {
        # 29 October: the cheapest fp8 host with a long output limit, for the v12 clean twins (retention not required)
        "model": "deepseek/deepseek-v4.1-flash", "developer": "DeepSeek (China)",
        "host": "baidu", "quantization": "fp8", "context": 1_048_576, "max_output": 393_216,
        # 2 November: billed at 0.30 and 1.20 per million (one call, $0.1807 for 175,505 in and 106,748 out), not 0.045 and 0.179
        "price": (0.30, 1.20), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None, "zdr": False,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
    },
    "deepseek-v4.1-flash-morph": {
        # 29 October host probe: the cheapest US fp8 host with a long output limit
        "model": "deepseek/deepseek-v4.1-flash", "developer": "DeepSeek (China)",
        "host": "morph", "quantization": "fp8", "context": 1_048_576, "max_output": 943_718,
        # 3 November: the models API lists 0.05 and 0.192 (was 0.044 and 0.383); the change came with the 2 November cap hits
        "price": (0.05, 0.192), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
    },
    "deepseek-v4.1-flash-deepinfra-flex": {
        # 29 October host probe: DeepInfra's cheaper flex tier of the same fp8 endpoint
        "model": "deepseek/deepseek-v4.1-flash", "developer": "DeepSeek (China)",
        "host": "deepinfra/fp8/flex", "quantization": "fp8", "context": 1_048_576, "max_output": 393_216,  # models API, 3 November
        "price": (0.112, 0.336), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
    },
    "deepseek-v4.1-flash-inferencenet": {
        # 3 November host probe: the cheapest fp8 host after Morph and DeepInfra flex with a long output limit
        "model": "deepseek/deepseek-v4.1-flash", "developer": "DeepSeek (China)",
        "host": "inference-net/fp8", "quantization": "fp8", "context": 1_040_000, "max_output": 393_216,
        "price": (0.103, 0.60), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None, "zdr": False,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
    },
    "deepseek-v4.1-flash-nebius": {
        # The same model on a host that can finish a 240K-token call: DeepInfra timed out after about 435 s on
        # 18 of 21 such calls on 22 October. Zero data retention confirmed by a one-token probe on 23 October.
        "model": "deepseek/deepseek-v4.1-flash", "developer": "DeepSeek (China)",
        "host": "nebius", "quantization": "fp8", "context": 1_048_576, "max_output": 943_200,
        "price": (0.30, 1.20), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
    },
    "deepseek-flash-direct": {
        # 3 November: DeepSeek's own API, not OpenRouter (https://api-docs.deepseek.com). "deepseek-flash" is served by
        # DeepSeek-V4.1-Flash-1017. Called through slbench/deepseek_direct.py, which sends the request
        # to "url" with the key in "key_var" (pilot/.env) and works out the cost from the token counts at "price"
        # (peak) or "price_off_peak" (outside 01:00 to 04:00 and 06:00 to 10:00 UTC on weekdays). The guard uses peak.
        "model": "deepseek-flash", "developer": "DeepSeek (China)",
        "host": "deepseek", "quantization": None, "context": 1_048_576, "max_output": 393_216,
        "price": (0.30, 1.20), "price_off_peak": (0.15, 0.60), "price_cache_hit": (0.006, 0.003),
        "reasoning": {"effort": "high"}, "temperature": None, "top_p": None, "zdr": False,
        "url": "https://api.deepseek.com/chat/completions", "key_var": "DEEPSEEK_API_KEY",
        "card": "https://api-docs.deepseek.com/quick_start/pricing",
    },
    "deepseek-v4-pro": {
        # DeepSeek V4 Pro (deepseek-ai/DeepSeek-V4-Pro), the larger sibling. DigitalOcean is the cheapest
        # zero-retention host without a small output cap (one-token probes on 23 October); quantization not stated.
        "model": "deepseek/deepseek-v4-pro", "developer": "DeepSeek (China)",
        "host": "digitalocean", "quantization": None, "context": 1_048_576, "max_output": 384_000,
        "price": (1.044, 2.088), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro",
    },
    "mimo-v2.6-pro": {
        # MIT, 1.02T total / 42B active, 1M context; card: temperature 1.0, top_p 0.95.
        "model": "xiaomi/mimo-v2.6-pro", "developer": "Xiaomi (China)",
        "host": "deepinfra", "quantization": "fp8", "context": 1_048_576, "max_output": 943_718,
        "price": (0.387, 0.783), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,  # models API, 3 November
        "card": "https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL",
    },
    "glm-5.3": {
        # DeepInfra serves it at 4-bit (fp4). An 8-bit copy is on Parasail at about 2.5 times the price.
        # In the 14 Oct smoke test it spent all 16,000 tokens reasoning and never answered, so its
        # reasoning is capped at 10,000 tokens, leaving room for the answer.
        "model": "z-ai/glm-5.3", "developer": "Zhipu / Z.ai (China)",
        "host": "deepinfra", "quantization": "fp4", "context": 1_048_576, "max_output": 131_072,
        "price": (0.5625, 2.50), "reasoning": {"max_tokens": 10000}, "temperature": None, "top_p": None,
        "card": "https://openrouter.ai/z-ai/glm-5.3",
    },
    "glm-5.3-novita": {
        # 13 Nov: the mid-strength model for the multi sets (one of Nick's six harness models with a window that holds a fit
        # export in one pass). Novita's fp8 copy, priced on the models API that day; reasoning capped as for glm-5.3.
        "model": "z-ai/glm-5.3", "developer": "Zhipu / Z.ai (China)",
        "host": "novita/fp8", "quantization": "fp8", "context": 1_048_576, "max_output": 131_072,
        "price": (0.63, 1.98), "reasoning": {"max_tokens": 10000}, "temperature": None, "top_p": None,
        "card": "https://openrouter.ai/z-ai/glm-5.3",
    },
    "kimi-k3": {
        # Expensive: about $13 for the standard and hard tiers. DeepInfra serves it at mxfp4 (its only copy there).
        "model": "moonshotai/kimi-k3", "developer": "Moonshot AI (China)",
        "host": "deepinfra", "quantization": None, "context": 1_048_576, "max_output": 943_718,
        "price": (2.85, 14.25), "reasoning": {"enabled": True}, "temperature": None, "top_p": None,
        "card": "https://openrouter.ai/moonshotai/kimi-k3",
    },
    # Exact model IDs in Nick's 25 November category sweep, for the direct-harness comparison.
    "kimi-k3-1-pro": {
        "model": "moonshotai/kimi-k3.1-pro", "developer": "Moonshot AI (China)",
        "host": "deepinfra", "quantization": "bf16", "context": 1_048_576, "max_output": 943_718,
        "price": (1.90, 9.50), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://openrouter.ai/moonshotai/kimi-k3.1-pro",
    },
    "inkling-2-small": {
        "model": "thinkingmachines/inkling-2-small", "developer": "Thinking Machines Lab (US)",
        "host": "deepinfra", "quantization": "fp4", "context": 1_048_576, "max_output": 943_718,
        "price": (0.285, 0.95), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://openrouter.ai/thinkingmachines/inkling-2-small",
    },
    "llama3-3-70b": {
        "model": "meta-llama/llama-3.3-70b-instruct", "developer": "Meta (US)",
        "host": "deepinfra", "quantization": "fp8", "context": 131_072, "max_output": 16_384,
        "price": (0.10, 0.32), "reasoning": None, "temperature": 0.0, "top_p": None,
        "card": "https://openrouter.ai/meta-llama/llama-3.3-70b-instruct",
    },
    "gemma-4-31b-crusoe-long": {
        "model": "google/gemma-4-31b-it", "developer": "Google (US)",
        "host": "crusoe", "quantization": "bf16", "context": 259_871, "max_output": 233_883,
        "price": (0.14, 0.40), "reasoning": {"enabled": True}, "temperature": 1.0, "top_p": 0.95,
        "card": "https://huggingface.co/google/gemma-4-31B-it",
    },
    "glm-5.3-high": {
        "model": "z-ai/glm-5.3", "developer": "Zhipu / Z.ai (China)",
        "host": "deepinfra", "quantization": "fp4", "context": 1_048_576, "max_output": 131_072,
        "price": (0.5625, 2.50), "reasoning": {"effort": "high"}, "temperature": None, "top_p": None,
        "card": "https://openrouter.ai/z-ai/glm-5.3",
    },
}

FIRST_RUN = ["nemotron-3-super", "gpt-oss-120b", "gemma-4-31b"]

# Characters per token used to estimate prompt size before a call. The bundles are dense with IDs
# and hashes: Claude's tokenizer gave 2.1 to 2.3 characters per token on every tier (12 Oct runs).
# The raw-log bundles are denser: Gemma's 22 Oct compaction smoke cost implies about 1.7 for RL-1.
# 1.6 errs on the safe side for the context check and the spending guard.
CHARS_PER_TOKEN = 1.6
# Per model, where the bills give a measured ratio: Gemma 4 31B's v25 calls (2 Nov) were 1.87 characters per token
# (409K-character bundles, about 219K input tokens); 1.8 keeps a margin. DeepSeek V4.1 Flash's v25 calls on its own API
# (3 Nov) were 2.31 on LD-BF, LD-DF and LD-FF alike, but 2.12 on the size ladder's L4 (6 Nov: 1.80M characters, 847,488
# prompt tokens; more of it is session logs, which are denser). 2.1 keeps a margin there, and lets L4 pass the context check
# at a 180K output cap, which it fails at 1.6. Same weights on every host, so the same tokenizer.
CHARS_PER_TOKEN_BY_MODEL = {"google/gemma-4-31b-it": 1.8, "deepseek/deepseek-v4.1-flash": 2.1, "deepseek-flash": 2.1,
                            # Nick's 75–80K-token harness prompts are about 220K characters on this set.
                            "openai/gpt-oss-120b": 2.8, "meta-llama/llama-3.3-70b-instruct": 2.8}


def chars_per_token(name: str) -> float:
    return CHARS_PER_TOKEN_BY_MODEL.get(config(name)["model"], CHARS_PER_TOKEN)


def config(name: str) -> dict:
    if name not in OPEN_MODELS:
        raise KeyError(f"unknown open model {name!r}; known: {', '.join(OPEN_MODELS)}")
    return OPEN_MODELS[name]


def read_key(var: str = "OPENROUTER_API_KEY", env_file: Path = Path(".env")) -> str:
    """Key from the environment, else from a line VAR=... in .env. Never printed."""
    key = os.environ.get(var)
    if not key and env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line.startswith(var):
                if not line.startswith(var + "="):
                    raise SystemExit(f"pilot/.env: put an equals sign (=) right after {var}, with no spaces.")
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit(f"No OpenRouter key: set {var} in PowerShell ($env:{var} = \"...\") "
                         f"or add a line {var}=... to pilot/.env.")
    return key


def request_body(name: str, system: str, user: str, max_tokens: int, temperature: float | None = None) -> dict:
    c = config(name)
    if max_tokens > c["max_output"]:
        raise ValueError(f"{name}: max_tokens {max_tokens} is above the pinned host's limit {c['max_output']}")
    private = c.get("zdr", True)
    provider = {"only": [c["host"]], "allow_fallbacks": False, "require_parameters": True,
                "zdr": private, "data_collection": "deny" if private else "allow", "sort": "price"}
    if c["quantization"]:
        provider["quantizations"] = [c["quantization"]]
    if c.get("single_message"):  # the whole prompt in one user turn, as Nick's auditor box sends it
        messages = [{"role": "user", "content": system + "\n\n" + user}]
    else:
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    body = {"model": c["model"], "max_tokens": max_tokens, "provider": provider, "messages": messages}
    temp = temperature if temperature is not None else c["temperature"]
    if temp is not None:
        body["temperature"] = temp
    if c["top_p"] is not None:
        body["top_p"] = c["top_p"]
    if c["reasoning"]:
        body["reasoning"] = dict(c["reasoning"])
    return body


def parse_response(resp: dict) -> tuple[str, dict, str | None, dict]:
    """(answer text, usage, model reported, extras) from an OpenRouter chat completion."""
    if resp.get("error"):
        raise RuntimeError(f"OpenRouter error: {str(resp['error'])[:500]}")
    choices = resp.get("choices") or []
    if not choices:
        raise RuntimeError(f"OpenRouter returned no choices: {str(resp)[:500]}")
    ch = choices[0]
    if ch.get("error"):
        raise RuntimeError(f"OpenRouter host error: {str(ch['error'])[:500]}")
    msg = ch.get("message") or {}
    content = msg.get("content") or ""
    if isinstance(content, list):  # some hosts return content parts
        content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
    u = resp.get("usage") or {}
    details = u.get("completion_tokens_details") or {}
    usage = {"input_tokens": u.get("prompt_tokens"), "output_tokens": u.get("completion_tokens"),
             "reasoning_tokens": details.get("reasoning_tokens"), "cost_usd": u.get("cost")}
    finish = ch.get("finish_reason")
    extras = {"stop_reason": "max_tokens" if finish == "length" else finish,
              "native_finish_reason": ch.get("native_finish_reason"),
              "host_served": resp.get("provider"),
              "reasoning": msg.get("reasoning") or None}
    return content, usage, resp.get("model"), extras


def estimate_tokens(text: str) -> int:
    return int(len(text) / CHARS_PER_TOKEN) + 1


def worst_case_usd(name: str, prompt_chars: int, max_tokens: int) -> float:
    pin, pout = config(name)["price"]
    return (prompt_chars / chars_per_token(name) * pin + max_tokens * pout) / 1e6


def fits(name: str, prompt_chars: int, max_tokens: int) -> bool:
    return prompt_chars / chars_per_token(name) + max_tokens <= config(name)["context"]
