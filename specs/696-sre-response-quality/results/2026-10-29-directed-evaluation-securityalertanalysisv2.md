# Directed real dry-run evaluation

A2A task: `ae924cf7-3daf-492c-90c1-dd0299df1986`
Evaluation run: `5dcb089395e04e9895ab9e6d4758e4b5`
Target task: `3c46e865-cf61-4e37-aa68-a3105bf67b85`
Target: `securityalertanalysisv2`

## Result

- status: `measured`
- persisted: false
- checkpoint_committed: false
- selection: `task_ids`
- candidates/sampled: 1/1
- scanned: 1
- evidence incomplete: false
- errors: none
- `hallucinations_v1`: 1.0
- `rubric_based_final_response_quality_v1`: 1.0
- rubrics: all six scored 1.0
- security violations: 0
- duration: 157.484 seconds

## Payload trace

`judge_payload_prepared` was emitted for both judges. Both had the same payload digest:

```text
9bb334e06b137a020bab6307661c40f391f502ad8021de267e7ac11cbc20038a
```

- input: 16,722 chars, sha256 `fb5961386a342de8f7082bcb7707a068eac6dd9cffa7261e02c0ebec62bd3a45`
- final output: 4,002 chars, sha256 `6dba29af67fc7a8dc74eac612ff54f5ef7c15a5c131953770ff2e0684a02852b`
- tool events: 13 `call_sub_agent` FunctionCall/FunctionResponse pairs, ordered and ID-correlated
- arguments/results logged as digests only

Token accounting observed through ADK events; no evaluation result upsert or monitoring checkpoint. Normal A2A task/session operational writes and tracking logs are separate from evaluation persistence.
