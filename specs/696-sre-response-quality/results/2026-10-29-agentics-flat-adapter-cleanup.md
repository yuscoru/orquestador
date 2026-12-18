# Flat adapter cleanup

Agentics HEAD was `67ebf2e4bd962c3281f69983aa65355f4ecdca3e`; pre-existing dirty tree preserved. No commit/push/evaluation/LLM/POST/persistence.

## Deleted adapters

The following root adapters were deleted one at a time after shim-only verification:

`adk_scoring.py`, `argument_evidence.py`, `eval_timing.py`, `eval_tracking.py`, `evidence_catalog.py`, `evidence_projection.py`, `construction_trace.py`, `judge_diagnostics.py`, `judge_policy.py`, `native_evidence.py`, `output_evidence.py`, `target_history.py`, `window_stats.py`.

Imports were migrated to canonical `sre_quality.*` modules, including one SystemAgent test import for `eval_tracking`.

## Validation

Per-adapter relevant tests passed:

- adk_scoring 87
- argument_evidence 93
- eval_timing 19
- eval_tracking 20
- evidence_catalog 19
- evidence_projection 75
- construction_trace 66
- judge_diagnostics 55
- judge_policy 32 (3 ADK experimental warnings)
- native_evidence 91
- output_evidence 73
- target_history 40
- window_stats 99
- package/orchestration regression 18

Global `tools/sre-response-quality/tests/`: 333 passed, 3 pre-existing failures in `test_similar_incidents_evidence.py`.
System-agent `tests/test_tools.py`: 1 passed, 1 pre-existing environment failure (`soarplus_runner.runner` lacks `_build_usage_rollup`).

Search confirms no imports remain for deleted flat adapters. Untouched: `log_eval.py`, `eval_environment.py`, `check_eval_runtime.py`, `sre_eval/*`, `sre_usage_events.py`, canonical implementations, JSON/contracts and runtime/evaluation behavior.
