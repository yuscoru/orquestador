# Migrate log_eval into command package

Moved the 772-line body of `tools/sre-response-quality/log_eval.py` byte-for-byte to `tools/sre-response-quality/sre_quality/command/log_eval.py`; compared against HEAD. Deleted the root `log_eval.py` after repository consumer search.

Updated `sre_quality/command/runner.py:91` to locally import `measure,to_eval_result` from `sre_quality.command.log_eval`. `command/__init__.py` unchanged. Migrated imports and monkeypatches in affected tests and updated internal documentation. No repo consumers remain for `from/import log_eval`.

Validation: targeted command/evaluation/extraction/observability/local-independence tests 151 passed; global Agentics suite 333 passed with 3 pre-existing failures in `test_similar_incidents_evidence.py`; 3 ADK experimental warnings. `git diff --check` passed. No evaluation/LLM/POST/persistence; no commit/push.

Signatures, constants, phases, 400000 budget, filters, root-only/recovery, credential verdict and AgentEvalResult v4 contract unchanged. Pre-existing dirty README/untracked files preserved.
