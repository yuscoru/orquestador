# 696-agentics-43 — operational SystemDevAgent restart

User explicitly directs startup with `--serve --api-authorization-verified` after clarifying that calls go through DEV API, which according to the user does not implement the local-source capability gate. Record this as operator verification/authorization, not independent proof of deployed version or entitlement. Prior api26 proved authentication, not actual rejection of invoke by deployed API. No POST/evaluation authorized to test that.

Scope: gracefully stop only the verified assignment42 SystemDevAgent PID52299 (verify PID/argv/listener before signal; do not kill unrelated process), restart same validated clean runtime and script with `--serve --api-authorization-verified`. Existing startup bootstrap/logging authorized as before. Preserve sample0/scan300/seed7/min_sample1 unless independently approved existing config says otherwise; report explicitly. Load approved process secret silently from established0600 source. No secret output, no user-judge-key/manual-dev-pilot/original-agent, no separate runner service or product changes.

Do not restart API8000 or frontend3000. No permissions/grants, local integrated API, extra DB operations, evaluation POST, retry of evaluation, ADO, commit, push, PR, cluster deployment or branch change authorized. Graceful shutdown then single restart; report blocker if safe termination/start cannot be confirmed.

Acceptance: actual old-PID termination/new PID, sanitized argv flags, local and Service-DNS AgentCard200/nameSystemDevAgent, runtime/preflight validation, effective sample/scan, service ports of unaffected components. No claims of successful evaluation/usage/checkpoint. API-catalog visibility and actual invocation remain untested unless existing read-only evidence available. Worker result to be recorded under results/.

Assignment: mode IMPLEMENT operational only; feature696-sre-response-quality; ado_task821 reference; spec_tasks=[]; delivery update_ado=false,commit=false,push=false,create_pr=false.
