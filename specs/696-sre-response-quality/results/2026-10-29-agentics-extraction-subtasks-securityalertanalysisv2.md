# Agentics extraction — playbook subtasks

Read-only directed extraction; no judge/LLM, POST, persistence or checkpoint.

Root: `3c46e865-cf61-4e37-aa68-a3105bf67b85`
Context: `b4c47284-53db-473d-9f66-9c5ff43a1212`

## jira-agent

- task: `9ef1c400-ecfa-42f9-840c-79d57ef7b202`
- target query: `metadata.agent=jira-agent`, completed, directed task id
- parent/context match: true
- query length: 257 (digest `a72d074a1cdea026`)
- answer length: 3938 (digest `c30f2672abe2d74d`)
- normalized evidence: 18,737 chars
- role: `individual`
- evidence complete: true; issues: none
- tool records: 2 (`get_issue_fields`, `load_skill`), errors 0
- legacy extensions: 4 entries, 2 call/result IDs, all paired

## similar-incidents-analyser-agent

- task: `f1ba39fd-28c3-4091-9b16-71e802ea3a74`
- target query: `metadata.agent=similar-incidents-analyser-agent`, completed, directed task id
- parent/context match: true
- query length: 126 (digest `9af498200ff66caa`)
- answer length: 2761 (digest `e03e2a9393581709`)
- normalized evidence: 20,485 chars
- role: `individual`
- evidence complete: true; issues: none
- tool records: 11 (`execute_neptune_query`), one tool error carried as FunctionResponse/error
- legacy extensions: 22 entries, 11 call/result IDs, all paired

Both tasks are evaluated independently. Neither includes the root or sibling tasks. Both use legacy
call/result extensions, with complete pairing and no budget exclusion. Judge payloads would contain
redacted normalized invocations, not raw Mongo documents.
