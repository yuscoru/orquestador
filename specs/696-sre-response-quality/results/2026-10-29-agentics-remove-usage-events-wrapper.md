# Remove sre_usage_events legacy adapter

Migrated `agents/system-agent/agent.py:75` from flat `sre_usage_events` import to `sre_quality.observability.sre_usage_events`, preserving API and semantics. Deleted `tools/sre-response-quality/sre_usage_events.py`.

Validation: Agentics observability/usage/tracking tests 18 passed; SystemAgent `tests/test_tools.py` 1 passed with 1 pre-existing environment failure (`soarplus_runner.runner` lacks `_build_usage_rollup`); global Agentics suite 333 passed with the same 3 pre-existing Similar Incidents failures. `rg` found no legacy imports. Read-only preflight: google-adk 1.27.5, motor 3.7.1, pydantic 2.13.4; not ready only because `OPENAI_API_KEY_missing`; no DB/judge/target invoked.

Canonical `sre_quality.observability.sre_usage_events.sre_quality_events` unchanged. No commit/push/evaluation/LLM/POST/persistence.
