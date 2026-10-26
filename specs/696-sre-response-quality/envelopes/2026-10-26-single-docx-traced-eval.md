# 696-api-28 — one historical DOCX evaluation with trace

User explicitly approved one historical DOCX evaluation on2026-10-26 between09:00 and10:00UTC with sample1, judge costs and result/tracking/usage writes, subsequent sanitized trace/result review, no normal checkpoint advancement and no automatic retries. This is one operation total, not one per worker. Only API worker is sender; Agentics must NOT invoke.

Exact approved body (agreed window from metadata report45):
```json
{"query":"Validar una muestra DOCX de la ventana indicada.","command":"sre_quality_eval","eval_targets":["docx-generator-agent"],"trigger":"scheduled","eval_historical_validation":true,"eval_historical_window":{"from":"2026-10-26T08:59:59.999999Z","to":"2026-10-26T10:00:00.000000Z","sample":1}}
```

Target URL http://soarplus-api.soarplus.svc.cluster.local:80/agents/dev-jcorujo-agent/invoke. Use only approved existing root0600whois-agent/.env OPENAI_API_KEY credential, user confirms same API credential; load silently in memory not argv/output/file. No credential copy/payload logging of auth properties. Normal TLS/remote behavior unchanged; no grants or auth bypass.

Before POST: verify current SystemDev PID72735 and exact wrapper flags, trace marker/reports and expiry2026-10-26T13:20:31.792763Z; arm must still unused/not expired, no final trace file yet. No invocation if expired/claimed/mismatched/unreachable, report BLOCKED rather than rearm/restart. Review source polling route/identity contract and response sanitization. Capture one claim is any next SRE command; do not send probe invoke. GET AgentCard and read-only auth/discovery checks allowed if needed. Remote mapping unknown: if cannot resolve dev agent safely, do not broaden routing or alter config.

Send EXACTLY ONE POST to approved target. Do not follow redirects that can resend POST or leak authorization; no curl/HTTP retry defaults. Record task ID/HTTP status safely; if timeout/ambiguous acceptance DO NOT resubmit. Poll accepted task using source-defined GET and same genuine identity, bounded timeout/poll schedule, return metadata/status and redacted error types only. Polling is permitted read-only, not evaluation retry. No unbounded tool polling loops. Persist sanitized transport/task evidence in approved temporary0600file, no raw credentials/user properties/prompt/evidence responses. Expected evaluation final JSON may be reduced to runID/status/metrics/selection/window/persistence/accounting identifiers, never sensitive cases/payloads.

If HTTP failure/schema error/missing target/capability failure, report outcome and one-attempt status; do not switch local API or send another evaluation. No restarts, product edits, permission changes, DB bespoke commands, ADO/commit/push/PR/deploy. Local8000andfrontend3000unchanged. spec_tasks=[]; feature696-sre-response-quality; ado_task821reference; delivery allfalse.

After transport completes, report task/run identifiers and trace filename to admiral for separate Agentics read-only analysis. If result finishes validation_refused/fails, preserve evidence, do not loosen acceptance/range/sample or retry. Source metadata candidate is not proof of eligibility.

Status issued, zero POSTs confirmed at dispatch. Existing reports45/46 and wrapper README relevant. User approval does not authorize code cleanup or general future evaluations.
