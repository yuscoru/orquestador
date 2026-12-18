[ASSIGN id=696-agentics-226]
mode: IMPLEMENT
feature: 696-sre-response-quality
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
branch: feature/696-sre-response-quality
ado_task: null
spec_tasks: [T125, T126, T127, T128, T129, T130]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

# CHANGE envelope — CR014 approved Agentics-only native replacement

protocol_version: 1.0
worker: agentics
repository: soarplus-agentics
repository_path: /root/soarplus-agentics
change_ref: changes/CR-014.md
baseline_HEAD: f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e
approval: user2026-11-05 explicitly confirmed T125–T130 and evaluator INTERNAL selected-source reads including other owners; see final gate in CR/spec/plan/tasks. API/CLI/Quality tasks131–134 DEFERRED. No authority/proof of original caller claimed.
ado_tracking: no new CR Task created or authorized for update; null is intentional, NEVER invent/reuse unrelated Task number. Local code/offline tests only; no commit trailer/delivery needed now. If repo governance truly blocks absent ADO item, report before writes, do not create/update one or fake success.

## Read before work

- Own AGENTS.md, constitution, scoped instructions, feature-delivery/implementation skills (where available), current product specs/checkpoint. Follow stricter repository constraints, no regeneration.
- GLOBAL spec.md current CR014/FR-N01–N12/SC-N01–N03; plan.md CURRENT reduced CR014/C07; tasks.md Phase22 **T125–T130 only**; contracts.md C01/C03/C05/C07/C08.
- Exact physical retirement/reuse/tests: changes/CR-014-retirement-map-draft.md; design changes/CR-014-plan-draft.md. Latest canonical final reduced gate/policy OVERRIDES older API/actor-blocker proposal text. DO NOT reimplement old whole-tree-readonly/localstats/subclass workarounds.
- Source223 inventory, source224 current transport/CLI limits, source225 UNSELECTED auth option; reduced consistency report results/2026-11-05-cr014-reduced-approved-artifact-analysis.md. ISS017 identity hardening explicitly DEFERRED by user, not secretly fixed.

ACK before starting; one DONE or BLOCKED at termination, same id. Project ONLY approved delta to local spec/plan/tasks preserving all IDs/history and binding. Export GIT_BRANCH_NAME and SPECIFY_FEATURE_DIRECTORY before any Spec Kit command. No /specify/plan/tasks regeneration; if capability absent report, never claim command ran. Existing branch correct: no pull/switch/reset/clean/stash/merge.

## Objective / acceptance

Implement T125→T126→T127→T128→T129→T130 to the EXACT criteria in global tasks/spec/contracts/retirement map; this envelope does not soften them. New evaluation business logic is in agents/system-agent/tools_sre_quality.py, fixed adjacent sre_quality_eval_config.json. Use native persisted Events→official converter→fixed EvalConfig→fresh registry evaluators(expected=None), no root/Runner/target inference/tools/replay, no AppDetails gate, no synthetic reconstruction or permanent legacy fallback. Current2metrics/current explicit LiteLLM openai/gemini-3.1-pro-preview/options/example preserved. Core SDK dispatch small; do not copy841lines into host/another package or build parallel framework.

Same selection capabilities: heterogeneous source Task IDs OR real typed targets+period+N; one case per Task/all actual invocations/coverage, current aggregates/distributions/counts/cursor safeguards and canonical v4. Explicit IDs from/to null/no resample/no checkpoint; explicit historical window no checkpoint. Type+subject+SERVER-FIXED service-scope checkpoint; legacy marker only verifiably compatible, no silent reset/defaults. Subject/source attribution not app_name/first-part/name pairing; missing/ambiguous evidence→unavailable, never invented0. Reject unknown/unsupported legacy mode/override inputs BEFORE judges, no incomplete selection means ALL.

### Current AUTHORITY policy (IMPORTANT user decision, not a bypass flag)

Existing command/agent EXECUTION permission boundary grants the evaluator SERVICE INTERNAL reads of selected Task sources, INCLUDING another owner's Tasks. Therefore NO new per-user owner/read_all checks, /user/me HTTP request, credential-principal model, actor carrier, new auth client/dep, original-caller validation or API/runner work in this assignment. Do not block on absence of original caller binding (known deferred ISS017), and do not pretend it has been solved.

Do not trust session_state username/user_id/is_admin/capabilities/scope as authority or use them to manufacture filtering/cursor identity. Full state already contains legitimate user/config fields; normalize command-specific selectors without treating inherited claims as verified principal. Server-fixed scope only. Resource-owner metadata may disambiguate actual homonymous subjects, not authorize reads; preserve no mixing of proven unrelated subjects/no fabricated target IDs. Resolve superseded hops/cycles/dedupe/source validation, no stale source selection or unrelated session leak.

NO new end-user Task/API/view permission: current API/Quality routes/ACL stay as-is. No proof of original caller/TaskB owner/fine-grained source-owner enforcement claimed by tests/docs. No selected credential revalidation/fallback or service key misuse to simulate one. Preserve existing runtime/entrypoint execution gates; do not add new public launcher or API endpoint.

### Observability / useful reuse

Retain ONLY actual stat/obs/typed-model/writer/Env/probe infrastructure at current homes; clean imports so manifest/profile/old motor gone. Direct nullable eval_profile in one canonical validated model, no local stats copy/base+subclass/validation bypass. Preserve C03 schema4/offline_log/collection/history, safe internal config/threshold/native-status provenance, no full EvaluationResult.actuals/signatures.

Same canonical ContextVars/usage sink/bridge and one TrackedJudge per fresh metric evaluator. Durable agent_logs/progress+heartbeat/metric/case/llm/persist lifecycle with B-operation/context→group UUID→A-case→metric, before final output; emit required case/count events (proxy does not do all). Fatal tracking latch across operation/groups even SDK swallows exception; no new judges after tracking fails, cancel/drain initiated work. Aggregate cursor timing, close/ownership, real persist/checkpoint flags, no double aggregate usage. Preserve accounting limits (received usage, TaskB model attribution, opaque retries) and do not claim exact billing. No prompts/raw responses/state/credentials/opaque signatures/private reasoning in logs/results; CR013 trace remains paused.

Privacy/egress: validate original opaque pairs transiently then safe declared/versioned copy with consistent call/response aliases; no decoding/persisting thought signatures, no prefix/name pairing, no raw business capture from216/217/218 reused. Synthetic canaries test non-egress; preserve source meaning/multipart and explicit unavailable reasons. Native SDK prompt/parser semantics reference, no old profile policy/parser repair/score override hidden.

### Retire legacy and tests, not park it

Exact map governs tracked removals: command/log_eval/runner, extraction ETL, obsolete evaluation adk_scoring/judge_policy/judge_diagnostics, configuration/profiles/targets/contracts, wrappers/snapshots/duplicate install recipe and exclusive tests. Keep only active helpers; migrate10 functional test families, retire20 exclusive old ones, adapt6 helper modules and move dispatch coverage. No skip/xfail/deselection/aliases to make obsolete assertions pass. Preserve statistical/privacy/lifecycle/native/history coverage via new tests under SystemAgent and active helpers. No old modules retained just for parity tests.

User expressly authorized DELETE tools/sre-response-quality/targets.json INCLUDING existing local changes. This ONLY permits discarding that dirty file; root README.md and every other dirty/untracked/ignored file must remain untouched. No backup of sensitive files, no recursive git-rm/rm/find-delete/clean or unknown pilot cleanup. Local ignored integration-pilot consumers remain unknown/owner-managed, do not edit/delete/start them or claim migrated.

Allowed normal implementation paths: SystemAgent host+adjacent JSON+new/native/selection/obs/dispatch tests+agent README; retained helper files/targeted mapped tests/fixtures/probe/env and EXACT obsolete tracked files per map; local feature delta spec/plan/tasks/checkpoint and .specify/feature.json binding if needed. No new product business package, protected boilerplate/MetadataAwareLlmAgent/__main__/agent card fields, other agents/MCP/prod DOCX templates, runner/installed SDK changes. No functional agent.py change needed; avoid protected body. Report exact needed scope exception instead of widening.

### Existing API/CLI deliberately UNCHANGED

No API/CLI/Quality code/tests/docs writes or executing its suites. Existing generic invoke can carry top-level canonical params; NOT new CLI flags and NOT HTTP422 before Task creation. Provider safe operation errors only where existing dispatch yields them. CLI --task-id still resumes operation B; old CLI lacks source/type/window flags, drops target_type and may hide partial valid results. Preserve full provider JSON with safe item errors; don't falsify it or invent target names to compensate. No implicit ALL or unapproved named scheduled-delta defaults; incomplete legacy selection errors safely/no judges. New CLI compatibility not part of this assignment. C01 public exposure remains unchanged; native-null profile already tolerated by current readers.

## Validation / delivery limits

TDD/baseline BEFORE product changes using guarded existing environment. Test harness must block network, DB clients, real models/providers and dotenv/runtime-secret loading before imports; use only synthetic config/keys and fake collections/judges with actual pinned SDK/ADK bridge where required. No real DB/API/auth endpoint/provider/judge/artifact calls or reading env/keys/process logs/raw captures. No model install/upgrade/dependency fetching/services/cron/restarts. Runtime evaluation I/O is implemented, NOT exercised against real systems here.

Run full retained/new feature+SystemAgent offline suites/import/compile/static refs, reconcile retired/migrated/new node lists, no unapproved missing coverage/skips. Packaging JSON/monorepo check with EXISTING tools only; if missing, report not run/BLOCKED where criterion cannot be met, no installation or invented pass. If baseline governance/dependency/contract issue prevents work, stop and report exact blocker, never weaken acceptance.

Persist local implementation progress/checkpoint truth (not orchestration files). Report changed/deleted paths, baseline+after commands/results, typed SDK/fake-model/usage/native safety proofs, intentional test-node retirement/migration, source/caller/CLI/packaging/deployed-consumer limits and what was NOT run. Separate code written / validation run / passed / persisted / commit / push. Return DONE only with evidence against all acceptance; otherwise BLOCKED with truthful partial progress. No ADO/commit/push/PR/deploy authorized, no old tasks opportunistically closed.
