# Simplificación: evaluación ADK nativa dentro del portal SOAR+

FINAL USER GATE2026-11-05: «si confirmo, se pueden leer task incluso de otro propietario» approves Agentics T125–T130 and INTERNAL service reads of selected sources incl other owners under existing execution boundary. ISS017/original caller/per-user owner hardening DEFERRED, no /user/me/new auth design. API/CLI/Quality T131–T134 deferred and user Task-view rules unchanged. targets.json incl local changes authorized, other dirty protected. Generic transport/null profile compatible; no new CLI/HTTP422 claim. Local code/offline tests only, no live data/models/delivery.

Status: reviewed native scope/technical plan+map ACCEPTED by user2026-11-05 («OK, seguimos con esta implementacion»). In-place spec/plan/contracts amended; new tasks T125–T135 and final delta pending approval. No IMPLEMENT assignment or code execution.
User direction: the portal is the product surface; ADK Web was a laboratory for understanding native evaluation. Web bootstrap/Runner replacement is not a prerequisite. CR-013 tracing remains paused.

## Latest clarification — legacy code AND obsolete tests must disappear

User explicitly corrects prior interpretation: new implementation in agents/system-agent/tools_sre_quality.py REPLACES old engine; log_eval.py/ETL/config/profile/manifest dependencies and tests dedicated to retired code must be removed, not left intact. Whole-tree read-only/two-test exception request was admiral misinterpretation, now superseded (ISS016 scope resolved). Adapt tests to new native flow and preserved useful behavior, not keep old facade identity assertions or silence failures. No841line relocation/new framework/parallel fallback.

Preserve genuine observability/timing/usage bridge/canonical sink/contexts, auth/cost/cancel, statistics and v4 data compatibility. These useful pieces may be decoupled/reused at proper project home; do not force local copies/subclass workarounds solely because of now-removed read-only constraint. Source222/107 remains current-state evidence (stats parent imports manifest, usage sink identity, nullable writer branch), not final retirement design. Source223/108 inventory COMPLETE and preserved in results/2026-11-05-agentics-223-legacy-retirement-inventory.md + results/2026-11-05-api-108-legacy-retirement-api-consumers.md. Proposal changes/CR-014-retirement-map-draft.md: delete motor/ETL/config/profiles/wrappers and obsolete tests; reuse only actual stats/obs/persistence/Env/probe at current homes with clean imports, direct canonical nullable field (no duplicate stats/subclass).37tests mapped20retire/10migrate/6helpers/1dispatch. Dirty targets.json conflicts need reconciliation before deletion; rootREADME/untracked/ignored/localpilots notpurged. No deployment or universal source attribution proof. Fixed JSON adjacent SystemAgent; other two-selector/backend-only/current-judge/no-AppDetails/no-frontend/no-runner scope unchanged. TimedCursor/failure latch/safe telemetry required. No product implementation/test/deletion/delivery performed or newly gated.

## Earlier functional refinement — accepted direction WITH amendments2026-11-05

CURRENT scope supersedes earlier point-only/new-result/UI proposals below: NO frontend now; ONE fixed repository EvalConfig, no caller config or profiles. Keep two selectors on SAME native core: explicit task_ids (possibly heterogeneous) OR real agent/playbook + period + number of execution samples. No targets.json registration. Backend infers actual evaluated subject per Task; proposed grouping by subject preserves current per-target result/persistence, no mixed mean and distinct record IDs. User requests CURRENT result/persistence model, not default new variant/schema; historical reads remain compatible. Keep necessary window selection/sampling/statistics; remove only obsolete configuration/reconstruction, not capability. Judge numSamples differs from number of source Tasks. Threshold/verdict/effective config must support future colors, but no frontend or public allow-list expansion silently now. AppDetails not required for current2 metrics; source220/106 will refine subject inference/grouping/compatibility. User accepted direction with these changes, not approved implementation/full contract delta.

## Earlier user change request2026-11-05

User now explicitly requests removing evaluation target/profile control, supplying native EvalConfig with three metrics (adds rubric_based_tool_use_quality_v1), num_samples1 and direct evaluate-only dispatch, genuinely simplifying log_eval.py. This supersedes earlier discussion recommending mandatory profiles/default sample3 in the new route. CR014 DRAFT records requested delta and pending decisions; no implementation or judge calls approved. Scheduled/window workflow retirement versus separate consumer, native model routing, missing AppDetails and signature-safe judge egress still need scope/plan decisions. Source-only analyses219/105 requested. Do not implement a second permanent framework or preserve fictitious targets/profiles to appease legacy writer.

## AppDetails runtime capture requested by user (2026-12-02)

Supersedes the section below. The user now asks the runner to capture AppDetails per `(invocation_id, ADK agent author)` inside the existing ADK session document (`eval_app_details`, no new collection) and to store `metadata.adk_invocation_ids` on A2A Tasks. Task definitions for the runner (R1/R2) and the evaluation side (E1–E7): [APPDETAILS-CAPTURE-TASKS.md](./APPDETAILS-CAPTURE-TASKS.md). Still a proposal; no implementation is approved yet.

## AppDetails scope clarified by user (2026-11-05, superseded)

User now explicitly says AppDetails is NOT required for evaluations currently in use and future trajectory/context work can wait. It is not a blocker, capture requirement, reason to touch runner or reason to substitute custom prompts. Earlier unknown-catalog/observation-mode proposals are NOT the current requirement. Use available native evidence and SDK behavior; no fabricated historical instructions, no absence-only zero/unavailable. Proposed first increment retains CURRENT two metrics; whether the earlier tool-use example joins now or later must be confirmed, not silently chosen. Overall CR014 gates remain pending.

## Evidence and uncertainty

Verified by repository workers, source-only:
- Agentics213: `results/2026-11-04-agentics-213-native-eval-simplification.md` (HEAD f42d5f15…; installed ADK1.27.5/runner SHA80b077…, origin commit unknown).
- API103: `results/2026-11-04-api-103-native-eval-existing-command.md` (HEAD97d806a…; existing invoke/tasks/Quality contracts).
- Frontend102: `results/2026-11-04-frontend-102-native-eval-existing-ui.md` (HEAD73f8812a…; existing navigation/components).
- Native producer/converter semantics211 and distinct Webchat/RunEval paths212 remain source evidence, not a live persisted sample.

Admiral directly re-read native_evidence.py160-206, log_eval.py440-496, installed registry45-109 and hallucinations_v1.py726-759 to check the central redundancy/result/catalog claims. ISS-010/R16 records the redundancy before selecting a correction.

Empirical216 now COMPLETED under explicit user authorization: real projected DocumentDB read + exact Web SDK conversion,22 Events validated→1 Invocation/20 intermediates/10 complete native-ID function pairs; final15882 characters matches published A2A final. Additional1073-character native user part retained. Unique functional source correlation observed, not a stored FK. Immutable result: results/2026-11-05-agentics-216-native-conversion-proof.md; bounded acceptance: results/2026-11-05-native-conversion-proof-review.md.

Independent second capture217 also PASSED: userTask e5096653-c428-46d1-a286-181dc7262f86→native invocation e-0cbe7233-218c-43b9-9f23-af7d842b7cac;20 Events→1 Invocation/18 intermediates/9 complete pairs, final27886 characters exact match, native input parts10832+2198. Shared Session47 Events/5groups, AppDetails=None. Full safe structural display in results/2026-11-05-agentics-217-native-conversion-proof.md; bounded review in results/2026-11-05-native-conversion-proof-217-review.md. New privacy finding ISS014: function IDs embed opaque thought signatures, not safe public metadata merely because Part.thought_signature was excluded. Original opaque IDs kept only in conversion memory, no suffix printed/decoded/persisted; presentation refs are not invented native IDs.

Still UNVERIFIED: universal historical source mapping/availability/completeness, genuinely historical AppDetails, exact provider requests, judge/scoring/persistence and Web UI runtime.216 used selected-root projection, not complete shared Session. No models/tools/judges/services/product changes authorized or run; existing dirty trees preserved.

## Decision proposed

Keep actual SOAR execution unchanged. Use native ADK data/model/evaluation APIs inside existing Agentics evaluator command, expose native configuration and safe results through FastAPI, and compose an evaluation flow inside existing frontend.

Do not replicate stock Web's new-inference behavior for historical evaluation. Do not replace Runner, import __main__, launch CLI adk eval, mount another Web backend, create another score store/jobs framework or port Python evaluators into TypeScript.

## Real simplification, not moving lines

Today native recovery can take this path:

```
Persisted ADK Events
  → Task overlay/history.extensions
  → correlated tool_records
  → synthetic ADK InvocationEvents
  → native SDK evaluator
  → score/rubric reduction
  → reconstructed CaseScore/result dictionaries
```

Proposed native path:

```
Authorized, attributed native Events
  → SDK convert_events_to_eval_invocations + genuine captured AppDetails
  → effective typed EvalConfig
  → SDK metric registry/evaluate_invocations(actuals, expected=None)
  → native EvaluationResult kept intact in-memory
  → ONE explicit safe v4/API projection
```

log_eval.py has841 physical lines. The broader audited code selection has4620 including documentation/__init__; neither number is an elimination estimate. Prompts/base parsing/quality samples/votes already run in SDK. The meaningful reduction is removing transformations and destructive result reduction, not claiming to newly delegate those algorithms.

## Native core and irreducible adapters

Small core: scoped native Events + fixed effective native EvalConfig → result keyed by metric ID. AppDetails is not a current requirement. Convert once; create a fresh evaluator per case/metric where concurrent state demands it. Use get_eval_metrics_from_config and DEFAULT_METRIC_EVALUATOR_REGISTRY.get_evaluator, then evaluate_invocations with expected=None for the two initial reference-free metrics. No target loading/inference.

SOAR adapters retained:
1. Authenticated source selection, read-only projection of our custom embedded-events Mongo schema, immutable/correlated source identity and missing/coverage handling. Never call patched get_session as reader or infer identity solely from mutable app_name/author/text.
2. Native config validation plus allowed metric/model/cost policy. Latest user requests no profile dependency and proposes sample1 in native config; exact scope and persistence compatibility are in CR014. Existing approved policy/parser/diagnostic behavior and model routing need explicit assessment, not silent deletion or an unapproved provider switch. Prior mandatory-profile recommendation for the new route is superseded.
3. Operation lifecycle, concurrency/cancellation/accounting. Explicit task_ids bypass resampling/cursor movement. User RETAINS real target+period+sample selection as a separate selector feeding SAME native core; required current aggregation/statistics remain.
4. One projection of native statuses/scores/rubric rationale/provenance into existing AgentEvalResult v4 and public API. Missing/error is not0; no-score operation status remains visible even when excluded from Quality numeric series.

Monitoring and manual evaluation consume the same core. Legacy Task fallback remains explicit and isolated only where justified; ambiguous native attribution must not silently become trusted synthetic evidence. Deprecation/deletion requires a separate compatibility decision.

## API/executor ownership — reuse the existing path

- CURRENT backend accepts explicit Task IDs or dynamic target/period/sample selection through existing command transport; native config is fixed in repository. Future UI selection/config editing is OUT OF SCOPE now.
- FastAPI authorizes both command and selected source scope; browser IDs/quality.view alone are insufficient.
- Agentics/SystemAgent resolves Events, validates actual criterion types/model allow-list, calls SDK and remains sole canonical writer.
- UI follows the returned evaluator task using existing task transport; source task ID and evaluator task ID remain distinct.
- Existing Quality detail/cases/history and collection remain the read surface where applicable. New safe result/rationale/config fields require explicit contract delta, not opening raw_eval_history. A no-score operation can be read through evaluator-task result; 404 from Quality does not mean not executed.
- No API SDK runtime duplication required: one versioned Python authority derives metadata/schema; exact transport/cache/projection is to be contracted. Existing R5 catalog can be extended rather than duplicated.

## Empirical proof completed2026-11-05

User authorized projected native read/local SDK conversion, completed216. Selected native invocation e-ae9a9bf4-51e0-464e-a260-583e5f65209f:22 Events (1user+21root), native pairs10/10, final exact match, all events validated by ADK1.27.5 and passed to cli.utils.evals.convert_session_to_eval_invocations. AppDetails=None. No byte-identical/full model-visible prompt claim.

The shared native session has55 Events/7 groups, including preprocessing/children; current app_name is data-mining-agent. Only22 selected-root Events were converted. Web SaveSession ordinarily converts its entire supplied Session, so do not equate the filtered proof with whole-session save. SDK Invocation intermediates retain author/content/function IDs, not all Event IDs/timestamps/actions/usage. Only safe structural results/hashes retained.

Stock Web still separates save-session (Events→Invocation→EvalCase) from RunEval (NEW inference+fresh AppDetails→evaluators). Neither EvalCase persistence nor scoring/Web startup was performed. A real CallAgent Web lab remains optional and unapproved;215 found no ready safe prepared-agent helper, requiring effective configuration and private tool-auth bridge, not full eventstream212. Conditional native image/PDF request-only input (ISS010/R18) remains unverified for this sample; Events alone cannot certify all model-visible input. CR013 paused; portal remains delivery direction.

## Contextual UX — clarified by user2026-11-05

Direct action from an OWNED Monitoring execution detail, without targets/tags/targets.json registration. Input is selected source_task_id + effective native EvalConfig, not Task/graph/state. Backend derives target attribution for v4; a canonical target field is not a mandatory global target catalog. Current command task_ids selection still requires one active target spec/profile, so the contextual seam must bypass scheduled selection, not pretend arbitrary IDs/config work already.

User-pasted full Task contains expanded historical playbook and actual skill/resource replies, but no native Event/invocation pointers. Root scope includes its own10 apparent tool pairs/4 delegation results, not all child internals. fields=graph truncates text and includes preprocessing/placeholders/duplicates. Installed translator mints non-native call UUIDs and pairs by last author/name; do not claim direct native conversion or repair null/mismatched pairs by appearance. Compare original Events before migration, and native final vs published A2A final.

General-purpose native source attribution remains unproven;216 has a unique functional correlation for this selected Task, not a recorded FK. Header/message/task contexts may differ in other cases and API rewrites grouping IDs. Durable source pointers/stamp may be needed centrally for future runs, not a Web runtime refactor. Security issue in supplied Task detail separately registered ISS012; alias destination authorization edge ISS013. Existing read permission does not automatically grant current costly-eval command capability; product own-eval rule/budget needs explicit agreement, not global/admin grants or trust in pasted session.state.

Evidence: results/2026-11-05-user-monitoring-task-evidence.md, results/2026-11-05-api-104-contextual-eval-task-redaction.md and results/2026-11-05-agentics-214-contextual-task-native-source.md. Only sanitized structural inventory/results retained, not pasted credentials or raw business/native payloads.216 subsequently completed authorized native retrieval and SDK conversion; no scoring.

## Native catalog/config in the portal

SDK get_registered_metrics gives MetricInfo name/description/range; stock Web uses the same method. Native criterion classes supply typed validation and JSON Schema. Small known binding for initially enabled quality/hallucinations metrics is sufficient; do not inspect private registry fields or hardcode another copy of all SDK metrics.

Limits: MetricInfo does not provide criterion schema/reference/evidence requirements or UI widget definitions. EvalConfig generic BaseCriterion with extra fields is insufficient by itself: validate against each supported evaluator's actual criterion_type. Some generation config is excluded from JSON Schema. SOAR adds enabled/prerequisites/allowed models/budget/defaults. Reject user custom_metrics/Python function paths/code config/user simulators here; listing an SDK metric is not enabling it.

Frontend composes existing Monitoring/Search/tree/StepInspector and contextual gates/dialog primitives. Add native-unit selector only as needed, one config document with simple form + advanced JSON Textarea, and shared dynamic detail/case result panel. No generic JSON Schema editor exists currently; do not introduce a large schema-form platform as prerequisite. Backend owns validation/errors/effective config. Preserve advanced fields across views. No invoke on open/validate/change.

Quality aggregate may retain legacy two-headline contract. New config/results should not extend its hardcoded two-metric enum to every metric. Existing detail/cases client integration is missing, not the routes themselves.

## Results/privacy and SDK limits

Public SDK EvaluationResult is not automatically safe data: PerInvocationResult contains full actual_invocation.217 also empirically found signature-bearing FunctionCall/Response.id values (ISS014); safe output/judge-egress review must account for identifier VALUES, not only thought/signature field names. Do not silently rewrite original IDs or expose opaque suffixes. Keep native object in memory; persist/return a declared authorized projection, not a blind model_dump of conversations/tools/prompts. Durable full public result changes privacy/retention/size contract and is not authorized here.

Quality provides public rubric rationale, often representative rather than every vote. Hallucinations public result discards validator detail/rationale: existing safe diagnostic sidecar remains necessary for sentence/supporting_excerpt detail. Do not fabricate those from score or claim all desired UI evidence is in public EvaluationResult.

Exceptions and NOT_EVALUATED/None remain distinct; SDK aggregation may ignore some None scores, so inspect per-invocation coverage. Native score, threshold verdict, SOAR monitoring policy and operation state remain separate.

## Scope and proof before implementing

Initial route: one explicitly selected historical native invocation. Latest CR014 request adds rubric tool-use to quality/hallucinations, removes profile dependency and uses native EvalConfig; scope/coverage and result contracts pending, not already approved profile semantics. Expected/golden cases, datasets/suites, target reruns and Web runtime integration are separate future scopes. No observed answer is auto-golden.

First evidence step completed216: one native selected-root view attributed uniquely in the observed snapshot, converted without models, compared to actual published input/tool pairs/final. Generic durable linkage and historical AppDetails remain unresolved. Any bounded judge run requires separate authorization if wanted. If source links/instructions are missing, propose central task metadata/AppDetails capture only; old unknown data stays unknown. Shared runtime eventstream refactor212 is not required.

Acceptance for a future approved implementation:
- Native path does not call recover_native_task/project_task_evidence/build_invocation_events or manufacture IDs/authors.
- One conversion preserves scoped events/multipart/order and all selected result units, with gaps explicit.
- No target inference/tool replay; judge calls only after authorized submit/budget.
- Profile/policy/model/default/parser behavior preserved or changes expressly approved.
- No zero fabricated from missing/failed scoring, no discarded units silently included as valid coverage.
- Single canonical persistence with declared privacy projection and compatible identity/summary.
- Existing scheduled/legacy behavior remains regression-tested outside the minimal selected-capture path.

No approved spec/plan/contracts/tasks/handoff amended. No new task IDs, implementation or delivery authorization. Next planning delta requires user scope selection and approval; CR-013 is not resumed by this proposal.
