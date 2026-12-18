# Propuesta de integración nativa ADK — respuesta a «cómo lo harías»

2026-11-04. Architecture proposal only, not approved spec/plan/tasks or IMPLEMENT authorization. CR-013 remains paused. Basis: source analyses211/212; no live native sample verified yet.

## Objective

Preserve actual SOAR agent execution and reuse ADK representation/evaluation/configuration rather than custom reconstruction. Distinguish DEV Web chat from no-reexecution scoring of recorded actuals. Keep canonical v4 writer and API/UI; do not recreate judge formulas or silently redefine stock Web RunEval.

## Phase0 — smallest data proof, before runtime refactor

Select one ALREADY COMPLETED CallAgent task with explicit read authorization and known source identity. Project only required native Event fields from matching adk_sessions.sessions document; no session.state/auth/actions/private reasoning dump or writes through patched get_session. Attribute one invocation, validate request/final/call-result IDs and ordering, compare against root-observed task evidence. Missing/completeness unknown is reported, not guessed by author/current prompt.

Convert selected native Event objects with existing EvaluationGenerator.convert_events_to_eval_invocations (including AppDetails only if genuinely captured). Serialize safe input for inspection. No target/root_agent load, A2A/tool/model/CLI eval calls in this structural proof. Prefer one real export over a synthetic session to verify deployment data; synthetic contracts may follow without DB/model access.

Acceptance: identify what original info survives native route, no fabricated IDs/authors/ordering; identify task↔invocation and AppDetails gaps. No claim code source proves live collection completeness. No scoring until separately authorized judge budget.

## Phase1 — native evaluate-only service, not another inference pipeline

Take actual Invocations + typed native EvalConfig. Use SDK metric criterion/evaluator machinery for existing quality/hallucinations (expected=None where reference-free). No perform_inference/AgentEvaluator.evaluate/Web RunEval/CLI adk eval. Captured actual answers are not golden references. Existing approved SOAR profile/policy semantics are not silently removed or changed; any migration to native config preserves texts/parameters or is an explicit experiment.

Return full public EvaluationResult, keep raw judge/native statuses separate from SOAR aggregation, use existing AgentEvalResult v4 writer. Replace only Task.extensions→synthetic InvocationEvents path when native source is verified; retain legacy fallback for old data with explicit source. No parallel canonical score store or new per-agent evaluators.

API/UI: explicit authorize-and-run/inspect operation on an existing task/invocation, UI distinction from rerun/invoke target. Existing Quality R3/R4 reused where sufficient, richer public rationale/evidence/native result requires deliberate permission/redaction contract. Operational job state independent from scored-point history filter.

## Phase2 — minimal common-runtime capture additions, only if needed

If sample lacks durable task↔invocation link/AppDetails: add central RunConfig.custom_metadata stamp and official BasePlugin safe effective instruction/declaration snapshot in runner. Keep SDK invocation IDs, per-author scope, fresh per-user factory and normal state services. Do not copy whole LlmRequest/session secrets; distinguish multiple instruction versions. No edits to every agent.py and no fabricated historical context.

Installed runner source revision currently unknown despite0.1.2 label; pin legitimate source before any shared runner change. Requires runner owner/write authorization (no worker currently assigned to that repo).

## Phase3 — optional DEV Web client of the same runtime

For exact native Web chat behavior plus inner Events: separate common async execution/eventstream from server startup in SOAR. Keep A2A executor as current consumer; add a version-pinned thin AdkWebServer chat adapter consuming same authorized runtime/native events. Do not call main inside Web or implement a second SDK Runner around runtime, which would duplicate execution/persistence.

Preserve permission/config/guards/per-request factory, identity, terminal Task vs ADK response distinctions, single native persistence, safe session views, close/cancel and supported text-only capabilities. Web cache stores stateless adapters/services, not another user's concrete agent/prompt. No credentials in UI/session/evalset. Do not claim same services alone reproduce SOAR envelope.

Native Web RunEval has independent inference Runner: changing chat adapter does not change it. Leave stock Run semantics explicit. Initial evaluate-existing action belongs in our API/UI; reusing/modifying stock evaluation UI for it is separate optional surface and not assumed a ready plugin. No SDK/site-packages patch or compiled frontend mutation.

## Validation and ordering

0 data proof (no models) →1 minimal SDK evaluate-only prototype/contracts (synthetic tests; real judges only separately approved) →2 capture metadata gaps if required →3 full Web runtime integration if still desired. This is risk-first sequencing, not mandatory commitment to build all phases.

Decisions still needed: exact task/source and read authorization, selected metrics/approved profile/config, data exposure/retention, judge budget for any real scoring, whether full Web experience is required vs portal inspector, source owner/pin for runtime changes. No task/ADO item/branch changes, code, install, runtime/model execution, commit/push/deploy authorized by this architecture question. CR-013 not resumed.
