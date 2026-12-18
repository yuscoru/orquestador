# Post-cleanup evaluation (696-api-79) and read-only verification (696-agentics-80)

User-authorized single historical DOCX evaluation after cleanup A–I (Agentics HEAD 0a01b33).

- POST count 1, HTTP 200. Task a20372e0-5516-423d-bbfd-677765018261, run 6d6ad4c098e14377933b8d54ced590d2.
- SystemDev PID 192219 standard mode; first and only evaluation of this process; lazy modules loaded at 08:34 from tree 0a01b33 (inferred, strong). sre_eval/__init__ and evidence in memory are pre-batch-I (unused export only).
- Persisted v4 document matches reference run b8bc5c118c014ed38fe6cdb0a0fc161a field by field: historical_persistence, excluded_from_monitoring, measured, n=1, quality 1.0, hallucinations 1.0, accounting adk_events, 5/5 LLM calls, case_metric 2/2.
- Tokens: input 48697 and cached 21008 identical; output 19877 (+302), reasoning 8926 (+4); total 68574 (ref 68272).
- Cursor not advanced: checkpoint remains run 3013cb39..., window.to 2026-10-21T10:10:38.683966Z; cursor_unchanged=true, read_back_matches=true.
- Tracking 44 events, contiguous, pid 192219, same distribution as reference. Task usage 5 entries sum to totals; no rollup duplicates.
- No errors attributable to this evaluation. Other-task warnings/401 belong to cluster system-agent (assumed).
- Conclusion: evaluator behaviour after cleanup equals the pre-cleanup reference.
