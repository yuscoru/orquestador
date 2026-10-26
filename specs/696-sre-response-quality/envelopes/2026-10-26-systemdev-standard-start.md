# 696-agentics-42 — SystemDevAgent standard startup

User clarified and explicitly requested executing SystemDevAgent startup script per runbook, as previous starts, on this pod for DEV discovery under dev-jcorujo-agent. No independent runner service, no local integrated/granted API, no evaluations.

This supersedes the startup-index prohibition for this assignment only: ordinary bootstrap index commands inherent to the pinned standard SystemDevAgent startup, described to the user immediately before this instruction, are included in the requested habitual startup. No bespoke DB modifications, grants, seeds, migrations or evaluation writes authorized. Normal runner logging may occur during startup; do not claim strict read-only startup. No deleting/rebuilding indexes, no startup code bypass/patch.

Use existing validated `/tmp/sre-system-dev-venv-696-41-clean`, pinned runner0.1.2/ADK1.27.5/OTEL1.38. Read RUNBOOK-local-systemdev-api-frontend.md sections5/8/19 and related approved prior envelopes for the exact launcher. Standard in-process only, omit --user-judge-key and --manual-dev-pilot; no separate runner daemon. Preserve current branch and dirty tree. Verify port absent before startup, no restart/kill of existing processes.

Approved process secrets may be loaded only from already approved root-owned0600 storage established by prior runbooks/envelopes; do not search arbitrary credentials, print values, use chat key, or invent a path/placeholder secret. If none available report missing path precisely. Actual API authorization and any wrapper assertion must be truthful; do not simulate grants. This assignment does not require GRANT_USER_ID or local granted API.

Validation allowed: dependency/preflight checks, local AgentCard GET, listener/PID/version/argv inspection (sanitized). Read-only discovery verification using existing approved access if available, no invoke. Report service startup separately from DEV discovery verification; missing remote evidence does not permit false authorization assertions. Effective sample/scan must be explicit in report; retain prior clean preparation defaults unless existing approved configuration proves otherwise.

Delivery: update_ado=false,commit=false,push=false,create_pr=false. spec_tasks=[] operational only, ado_task821 reference only. No product edits or evaluation.

Result pending. Refer to results/2026-10-26-agentics-41-runtime-preparation.md for completed preparation and prior blockers.
