# Agentics code inventory

Source: Agentics HEAD `67ebf2e4bd962c3281f69983aa65355f4ecdca3e`; worker reported pre-existing dirty tree. Read-only audit; no evaluations, LLM, POST, persistence or edits.

## Conclusions

- Canonical implementation is under `tools/sre-response-quality/sre_quality/{command,configuration,evaluation,extraction,observability,persistence}`.
- `log_eval.py` remains active runtime implementation: `sre_quality/command/runner.py` imports `measure` and `to_eval_result` from it.
- `check_eval_runtime.py` and `eval_environment.py` are active diagnostics/runtime support.
- Most root-level modules (`adk_scoring.py`, `argument_evidence.py`, `eval_timing.py`, etc.) are legacy adapters re-exporting canonical modules. They are still consumed by versioned tests and may have external consumers.
- Root `sre_usage_events.py` has a confirmed production consumer in `agents/system-agent/agent.py`; do not delete before migrating that import and validating runtime.
- `sre_eval/__init__.py` and `sre_eval/agent_eval_result.py` are compatibility API. `sre_eval/evidence.py` is still a real implementation imported by canonical extraction modules; it is not removable now.
- No immediate safe deletion was identified.

## Safe cleanup order

1. Migrate tests from flat adapter imports to `sre_quality.*`, retaining deliberate boundary tests for compatibility where needed.
2. Migrate SystemAgent's flat `sre_usage_events` import to canonical path; run preflight/runtime checks.
3. Search scripts, docs and deployment artifacts outside the repository for flat imports.
4. Remove root adapters in one explicit compatibility cleanup, only after validation.
5. Keep `log_eval.py`, runtime support, `sre_eval` public contracts, and all canonical modules.
