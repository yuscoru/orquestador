# Hybrid runtime reconstruction — 2026-10-26

User explicitly approved reconstructing and starting the previously described safe hybrid stack, without evaluations. This is operational recovery, not product implementation or feature approval changes.

## Scope / assignments recorded before dispatch

- `696-agentics-41`: reconstruct temporary standard in-process SystemDevAgent runtime and start on 8080 only after approved process secret and API authorization evidence are available. Runbook local-systemdev-api-frontend sections 4/5/19; no local granted API.
- `696-api-23`: start audited local read-only Quality API on 127.0.0.1:8000. Independently check existing DEV route/capability using non-invoking authorized read-only checks if approved credentials already exist. Never disclose credentials or create permission grants.
- `696-frontend-24`: prepare/start local frontend on 3000 against read-only Quality API on 8000; preserve existing files and caches, no silent deletion or replacement.

Artifacts: spec.md, contracts.md, tasks.md, RUNBOOK-local-quality-ui.md, RUNBOOK-local-systemdev-api-frontend.md in this feature directory.

Delivery for all: update_ado=false, commit=false, push=false, create_pr=false. No product-code/config changes, branch switching, DB writes, index creation, seeds/backfills, evaluations, retries of evaluations, production deploy or existing-service restart authorized. Temporary local runtime files/dependency downloads and startup of the three absent services authorized. Respect repository ownership and existing dirty trees. No root secrets/config copies to Git; never reuse or reproduce credential pasted in chat.

Acceptance: report actual HEAD/dirty state, precise runtime versions/import and dependency checks, PID/listen address, sanitized log/AgentCard/health or HTTP UI evidence, limitations and blockers. No claim of readiness or authorization without evidence. No evaluation POST. If startup inherently writes to DB, blocks on secrets, cannot verify API authorization, or requires destructive cache changes, stop that part and report. Frontend browser functionality separate from HTTP 200. Agentics must omit --user-judge-key and --manual-dev-pilot; coherent OTEL 1.38 family; preserve adk_events; historical pilot defaults must not be silently asserted as requirements.

State: assignments issued; startup/validation not yet confirmed. Results to be recorded under results/ upon receipt.
