# Agentics extraction — securityalertanalysisv2 root

Read-only directed extraction; no judge/LLM, POST, persistence or checkpoint.

- target: `securityalertanalysisv2`
- target_type: `playbook`
- task: `3c46e865-cf61-4e37-aa68-a3105bf67b85`
- context: `b4c47284-53db-473d-9f66-9c5ff43a1212`
- effective query: `metadata.playbook_name=securityalertanalysisv2`, `metadata.source=playbook_invoke`, `status.state=completed`, directed task id
- projection: task id/context/status/message parts/timestamp/history role/parts/extensions/model/start timestamp

## Extraction

- scanned: 1
- discarded: missing request 0; short response 0; reported failure 0; duplicate 0
- evidence role: `playbook`
- query length: 16,722 (digest `b005b23f296b5382`)
- answer length: 4,002 (digest `ade2388a38c502c7`)
- normalized evidence: 93,155 chars; under 400,000 budget
- evidence complete: true
- issues: none
- normalized events: 13
- normalized subagent records: 13
- record kind/name: `subagent` / `call_sub_agent`
- errors: 0
- normalized argument keys: `agent_name`, `user_query`
- external deliverable: none

## Correlation

- raw extensions: 27
- legacy-shaped entries: 26
- v1 entries: 0
- call/result IDs: 13
- every ID had exactly one call and one result
- one auxiliary unnamed extension remained outside the 13 pairs

## Judge payload (not executed)

Both Hallucinations and Rubric Quality would receive one normalized invocation with the redacted
query/answer and 13 FunctionCall/FunctionResponse pairs. The playbook root was evaluated root-only;
no context child task was traversed. This matches the intended playbook semantics. Payload content is
not copied into this artifact.
