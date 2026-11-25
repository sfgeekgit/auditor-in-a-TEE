"""slbench: a pilot benchmark for auditing secret-loyalty installation from lab records.

Modules:
    generator     fictional lab world and the standard families SL-W1/W2/W3
    hard          hard tier: families SL-H1 to SL-H5, built on known auditor weaknesses
    lab           long tier: SL-H6, the SL-H5 haystack inside a lab-wide export (about 273,000 tokens)
    cases         one entry point for all tiers (generate_case, iter_cases)
    records       record model and bundle rendering
    prompts       fixed audit agreement and output schema
    build         build bundles and sealed answer keys
    run           simple runner: Anthropic or OpenAI APIs, or heuristic baselines (standard library only)
    inspect_task  the same eval as an Inspect task (needs inspect-ai; see EVALS.md)
    from_inspect  convert Inspect logs for the grader
    batch_api     submit, check and fetch runs through Anthropic's batch API, with a budget guard
    costs         estimate cost before a run and add up real cost after it
    grade         metrics: AUROC, detection at a fixed false-positive rate, evidence recall, and more
    compare       paired comparison of two families on the same conditions and seeds
    heuristics    shortcut baselines that should fail

Version 0.2.1 adds the long tier and the comparison tool; the standard and hard tiers are unchanged.
"""
__version__ = "0.2.1"
