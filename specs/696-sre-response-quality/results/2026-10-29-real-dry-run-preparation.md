# Real directed dry-run preparation

## Phase A

Commit created in Agentics:

```text
f1c1ffa18f91545e0cdc91f19b83edbe5b19c3b4
feat: add complete evidence and directed task selection
```

Only Evidence Parity v2, directed task selection, tests and directly affected docs were included. README dirty/untracked excluded. Not pushed.

## Phase B (working tree, uncommitted)

- Explicit state `eval_task_dry_run=true` authorizes real directed evaluation by `eval_task_ids`.
- Persistent writer is rejected.
- With dry-run/no owned writer, upsert and checkpoint are skipped; tasks collection remains read-only.
- `selection=task_ids`, IDs and `raw_eval_history.directed_selection` recorded; checkpoint false.
- `dev_eval_worker` transports `eval_task_dry_run`.
- `invocation_payload_trace()` emits `judge_payload_prepared` before each judge with digests, roles/parts, text sizes/hashes, function call/result IDs/names/args/output digests and order, without printing text/secrets.

Validation: 44 relevant tests passed; no real evaluation/LLM/POST/persistence. Phase B remains uncommitted by design.
