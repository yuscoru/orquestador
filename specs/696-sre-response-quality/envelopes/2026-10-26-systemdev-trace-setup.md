# 696-agentics-46 — temporary trace wrapper and SystemDev-only restart

User explicitly approved creating/validating temporary capture wrapper and restarting SystemDevAgent to prepare capture; evaluation remains separately unauthorized. Scope follows results/2026-10-26-agentics-45-trace-plan.md, spec/contracts/tasks and runtime runbooks. Operational-only, no product-code/refactor/deletion/branch changes, ADO/commit/push/PR.

## Allowed

- Create temporary local wrapper/tests/reports outside product repo (dedicated /tmp paths, no collisions). Use existing clean Python3.12 runtime, no dependency upgrades.
- Validate with synthetic no-network/no-DB/no-LLM fixtures: file/function/line capture, imported-vs-executed separation, asyncio context inheritance and isolation, startup/unattributed separation, truncation/deadline/error handling. No real task data or credentials in synthetic fixtures.
- sys.monitoring allowlisted code only: tools/sre-response-quality/**/*.py plus SystemAgent dispatch/tools_sre_quality. Metadata only (relative filename/qualname/line/counter and request/tracker IDs), never frame locals/arguments/values/exception messages/return values/source text/prompts/payloads/credentials. No per-line I/O or arbitrary object serialization; keep callbacks simple and fail safe. Check tool ID availability and avoid interfering profilers. Be precise about executed-line coverage vs all executable branches; no dead-code proof from absence.
- Bounded memory unique sets/counters <=50k keys, capture deadline <=30min; overflow stops capture, not evaluation. ContextVar token and existing tracker run_id; missing context marked unattributed. Avoid broad permanent global capture; a single eligible sre_quality_eval request only after future explicit invocation, start fresh request capture then. Arm timeout must be reported and rearming cannot happen silently.
- Write final sanitized metadata report only to root-owned0600 local files outside Git, no per-line event stream. Define request completion flush + behavior for cancellation/error/empty runs; signal handling must not serialize unsafe data.
- After all synthetic checks PASS, graceful restart ONLY verified current PID62635. Verify PID/argv/listener first, no broad kill/SIGKILL/delete. Preserve runtime and script semantics, --serve --api-authorization-verified exactly; no user-key/manual-pilot/original-agent, evaluation subprocess or separate runner. Load only established approved0600 process secret without output. Existing normal startup bootstrap/logging permission preserved.
- GET local/Service-DNS AgentCard, inspect sanitized argv, check unaffected API49358/frontend47888. Report exact installed instrumentation/control and startup vs request capture state; if monkeypatch/coroutine wrapping required, preserve iterator semantics/context cleanup and validate no usage sink/cancellation breakage.

## Not allowed

No POST/invoke/evaluation/judge/target execution, DB lookup/changes beyond inherent authorized runner startup, permission grants, API/frontend restart or code changes, product edits, speculative live attach, broad trace of libraries or sensitive contents. Historical range/sample1 is proposed only, NOT permission to evaluate. Capture implementation limitations/blockers must be reported rather than weaken privacy or silently alter behavior. Do not claim functional scoring validated from synthetic tests or card health.

## Acceptance / delivery

One DONE/BLOCKED id696-agentics-46 after ACK and explicit continuation if needed. Evidence: temp paths/hash (wrapper only, not secrets), synthetic tests run/pass counts, tracers/tool IDs/callback allowlist/bounds/async attribution/import inventory method, whether coverage captures full lifecycle, current PID/flags/card checks, effective sample0/scan300/seed7/min_sample1 preserved, unaffected API/frontend PIDs, output/flush/arming and rollback instructions. No evaluation output should exist. Explain capture removal requires future authorized restart. No new commit/push/ADO.

feature696-sre-response-quality; ado_task821 reference; spec_tasks=[]; delivery update_ado=false,commit=false,push=false,create_pr=false. Status dispatched pending evidence.
