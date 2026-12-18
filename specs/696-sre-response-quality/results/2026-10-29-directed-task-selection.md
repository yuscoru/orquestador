# Directed task selection

Implemented in Agentics working tree without commit/push, judges, LLM, POST or real persistence.

## Contract

`run_sre_quality_eval` now accepts:

```json
{
  "command": "sre_quality_eval",
  "trigger": "manual",
  "eval_targets": ["securityalertanalysisv2"],
  "eval_task_ids": {
    "securityalertanalysisv2": ["3c46e865-cf61-4e37-aa68-a3105bf67b85"]
  }
}
```

The field is transported by `dev_eval_worker`, validated as target→non-empty unique string list, requires exact keys for one selected target, and propagates runner→evaluate_target→measure→extract_window(task_ids). Exact selection reports `selection=task_ids`, preserves root-only/no child traversal, rejects historical bounds, and records IDs in window/directive history.

Explicit guard blocks real evaluation without injected `eval_fn`; persistent writers are rejected and dry-run writers do not upsert/checkpoint. Normal historical-window behavior remains unchanged when field is absent. No targets.json/profile/frontend/API changes.

Validation: directed tests 10 passed; relevant runner/history/historical tests 60 passed; full suite 347 passed with 3 pre-existing `test_similar_incidents_evidence.py` failures. Integration-pilot transport is in ignored working-tree path; no task/checkpoint persisted.
