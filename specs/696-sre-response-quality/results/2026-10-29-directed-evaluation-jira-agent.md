# Directed real dry-run — jira-agent

A2A task: `179fb772-3696-4ef7-8adb-52863f22c878`
Evaluation run: `f947b985063b409bb197304a03dc63d9`
Target task: `9ef1c400-ecfa-42f9-840c-79d57ef7b202`
Target: `jira-agent`

- status: `measured`
- persisted: false
- checkpoint: false
- selection: `task_ids`
- evidence role: `individual`
- candidates/sampled: 1/1
- evidence incomplete: false
- errors: none
- hallucinations: 1.0
- rubric quality: 1.0
- all five rubrics: 1.0
- security violations: 0
- duration: 209.364 seconds

Payload trace for both judges:

```text
payload sha256: 1d5d3ef4df14e6e6d6800c3771a00da3761736791473a2bcb302741dd3542065
input: 257 chars, sha256 ee4908f41ec4813fa42c7d7b1d1472a0eae70cc293a24abca0334a4d66ffddd3
output: 3938 chars, sha256 852cd47722b3e5344ee772b70359dba25703349164687d4328f83440568b3fe9
```

Tool events: exactly 2 pairs, `load_skill` and `get_issue_fields`, ordered and ID-correlated. No root or sibling task histories were included. Token usage was observed via ADK events; no evaluation result persistence/checkpoint.
