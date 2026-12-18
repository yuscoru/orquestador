# Remove extract_evalset_from_mongo adapter

Deleted only `tools/sre-response-quality/extract_evalset_from_mongo.py` after confirming it was a re-export shim for `sre_quality.extraction.mongo`.

Migrated five versioned tests to canonical imports: `test_extract.py`, `test_extraction_boundary.py`, `test_grounding.py`, `test_evidence_contract.py`, `test_log_eval.py`.

Validation: relevant tests 79 passed; global suite 333 passed with the same 3 pre-existing failures in `test_similar_incidents_evidence.py`; 3 ADK experimental warnings. `git diff --check` passed and `rg` found no remaining imports/references to the wrapper.

No canonical extraction, evidence contracts, evaluation, `log_eval`, runtime files or persistence changed. No commit/push/evaluation/LLM/POST/persistence. Working tree only; pre-existing dirty README/untracked files preserved.
