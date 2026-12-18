# Monitorización/API comparison

Read-only comparison across Mongo `a2a_tasks.tasks`, `agent_eval_results`, API snapshots and local logs.

## Confirmed

All three tasks share context `b4c47284-53db-473d-9f66-9c5ff43a1212`; Jira and similar have parent root `3c46e865-cf61-4e37-aa68-a3105bf67b85`; root has no parent.

- Jira: input 257 chars SHA `ee4908...ffddd3`; output 3938 SHA `852cd4...568b3fe9`; history 5 messages/parts; API context history 5/extensions 6.
- Root: input 16722 SHA `fb5961...bd3a45`; output 4002 SHA `6dba29...a02852b`; history 27 messages/parts; API history 27/extensions 27.
- Similar: input 126 SHA `376dc4...98415c6`; output 2761 SHA `9985fb...87c2f49`; history 23 messages/parts; API context history 23/extensions 24.

These hashes are Mongo serialized first-user/status text, not judge payload hashes. Root and individual tasks intentionally differ; no UI concatenation was found.

## Gaps

The available API/Mongo task snapshots do not expose tool IDs/names/order/pairing as structured function events; they expose only aggregate extension counts. Persisted `agent_eval_results` does not store `judge_payload_prepared` traces. Therefore byte-exact parity between API and judge payload is not provable for persisted Jira/similar/root runs. Structural task/context/parent/history/input/output parity is verified; tool trace parity is only known from the earlier local dry-run trace and must not be attributed to persisted runs.
