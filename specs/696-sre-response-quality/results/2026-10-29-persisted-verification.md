# Persisted result and parity verification

Read-only verification of `a2a_tasks.agent_eval_results`; no judges/LLM/POST/writes.

## Persisted results

All three directed evaluations exist with summary, monitoring history, directed selection and one case diagnostic:

- `84693c0616954c1e9b5bf6e9629fe029` jira-agent: hallucinations 1.0, rubric 1.0, task `9ef1c400...`, selection task_ids, checkpoint false.
- `a44659016a7a494fa6c514c2d1aa7f53` securityalertanalysisv2: hallucinations 1.0, rubric 1.0, task `3c46e865...`, selection task_ids, checkpoint false.
- `5baea329c2784dc0905b28b011de1ac1` similar-incidents: hallucinations 0.625, rubric 0.8, task `f1ba39fd...`, selection task_ids, checkpoint false; fidelity 0.

All are measured, sample sufficient, comparison deferred, fingerprint unused, both judges present.

## Payload parity evidence

Persisted documents do not contain `judge_payload_prepared`, payload digests or tool-event IDs. The playbook dry-run `5dcb...` has local trace: payload digest `9bb334...`, input 16,722 chars digest `fb596...`, output 4,002 chars digest `6dba...`, 13 ordered call_sub_agent pairs. No content printed.

The requested local trace artifacts for persisted jira/similar runs were not available to the verification worker, so parity against their dry-runs is not asserted. `agent_eval_results` proves persisted metrics/diagnostics and directed selection, not payload parity.
