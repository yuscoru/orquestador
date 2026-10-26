# 696-agentics-45 — trace preparation and candidate window

Read-only analysis completed on HEAD3858b4018949127d6a979bc2115c6b6be4756363, evaluator/SystemAgent source unchanged. No instrumentation/restart/evaluation/judge/DB writes. PID62635 untouched.

Metadata-only source query at2026-10-26T12:34:08.998684Z: docx-generator-agent completed, window(2026-10-26T08:59:59.999999Z,2026-10-26T10:00:00.000000Z] contains1 completed candidate, timestamp2026-10-26T09:12:11.295917Z. Not proof of scorable eligibility. Index-hinted idx_status_ts_agent_user_state, timestamp-only projection, limit301/maxTimeMS8000, no full scan or payload/IDs fetched. Client closed.

Proposed request NOT SENT:
```json
{"query":"Validar una muestra DOCX de la ventana indicada.","command":"sre_quality_eval","eval_targets":["docx-generator-agent"],"trigger":"scheduled","eval_historical_validation":true,"eval_historical_window":{"from":"2026-10-26T08:59:59.999999Z","to":"2026-10-26T10:00:00.000000Z","sample":1}}
```
Historical validation writes results/tracking/usage, requires successful eligibility/judge and readback; no checkpoint advancement. Evaluation authorization not given.

Existing tracker captures phases/calls/usage but not full function/line coverage. Python3.12.11 sys.monitoring available; coverage not installed. Recommended temporary wrapper, no product-code edits or live attach: allowlisted paths only (tools runtime + SystemAgent dispatch), PY_START/PY_RESUME/LINE metadata relative file/qualname/firstline/lines/count only; no locals/args/return/exception values/source text/credentials. ContextVar request token plus existing tracker run_id for async attribution; unknown context explicitly unattributed. Separate sys.modules filename snapshots from executed coverage and startup from request. Bounded unique sets/counters max50k keys/deadline30min, stop capture not evaluation on overflow; trace errors don't change scoring. No per-line I/O/DB/network, root0600 final output outside Git, sanitized report only. Tool-ID conflict checks, synthetic async tests/overhead checks needed; not yet implemented or validated. Wrapper removal may need separately authorized restart.

Compare to static census:39 production .py and41 tests; sre_eval subpackage is6 files, not entire runtime. Imported-only, executed and conditional-unobserved remain separate. One DOCX historical run cannot justify removing recovery/errors/other targets/delta/manual consumers.

Pending approvals: temporary wrapper creation/synthetic validation, SystemDev-only restart for capture, one specific historical evaluation/cost/writes, sanitized readback/usage checks and rollback. No cleanup authorized.
