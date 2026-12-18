# Tasks: Evolución de calidad por target — contrato de lectura en soarplus-api (fase 1)

**Input**: [spec.md](spec.md) (approved Gate 1), [plan.md](plan.md) (approved Gate 2), [contracts.md](contracts.md)

**Current status after256**: **ALL3SERVICES_UP**: frontend3000/PID18572, monitoringAPI8000/PID16661, SystemDev8080/PID1369007/cardHTTP200/15actualmoduleorigins. Gastmanifest2.7.0/7506B/hash7a9c…/19total18enabled/newexecafterconfig; baseline103OTHERf42+authorizedtargetfile/native111stashsafe. T141–T146recovery/config/reloadscopesacceptedLOCALLY/CR017+CR018closed. USERmayrelaunchGastviaDEVAPIlegacystringselectorandprovideNEWTaskID; no teamactualeval/model/functional-score-accounting-persistenceacceptance/T135closure/nativeCR01415/16resume. Leaveall3running/no unassignedfollowon.

**Historical recovery progression**: NativeCR014/015/016 PAUSED.242closedBLOCKED partialSUCCESS: ONEstash5dab7… exact111/nativeworkpreserved, active104legacy=f42/new13absent independentlyVERIFIED. ONErestartfailedrunner_reference_unverified;8080DOWN,3000/8000originalUP. FullT142incomplete, no retry/package/guard fix/rollback. 243diagnosis complete/independentlyverified: unchangedpilot requires096commit; installedlocalrunner0.1.2hasnoVCScommitAND2different+3extraPythonfiles. 244reviewcomplete; user APPROVESexactCR017delta2026-11-10 «si apruebo». FIX246independentlyACCEPTED/76PASS, T143OFFLINEcriterion nowcomplete; no package/profile/pilot/legacychangebyfix. ActualNEWdirectown-Agenticsgate247 «si autorizo ese arranque» received;248T144ONEactualstartup1199907exited1/refusednewguardunknown_import_routing beforelistener/card.8080DOWN/frontAPIUP, T144incomplete; 249identifieswrongstandardclosurequalname/helperfixturecopybug; FIX250independentlyACCEPTED78PASS+actualreadonlycomponentverifiedTRUE/noRunnerImport; pilot/profile/pkg/legacyunchanged. No moreverifierworkassigned. ActualNEWOWNuser251gate«si autorizo ese arranque» received; separateASSIGN252/T144ONEnewstart/readiness assignedawaitACK/evidence, no successclaimed. T144startupNOTassigned/gatependingafteracceptedT143; noactualruntimeimports/services/evals/models/installed270change orordinarydelivery. Bnotchosen/nofalsemetadata/bypass.236237239242/stash/legacy104/protectedworkintact.

> Gate: approved by user on 2026-10-15. Approved with T001 and T002 withdrawn (spec C2 amendment).

**Numbering authority**: this file. Ids are never renumbered downstream. The `soarplus-api` projection of
`tasks.md` preserves them.

**ADO Task**: #801 ("T-Q · API: contrato de lectura de evolución de calidad por target"), child of US #696,
state Active. Commits use `Refs: #696 #801`.

**Worker**: original API phase uses api-engineer in /root/soarplus-api. Later phases name their own repository/worker. CURRENT CR-014 split is explicit per T125–T135; do not apply old API-only ownership to Agentics/orchestration tasks.

**Tests**: mandatory and written first (repository TDD rule). Test tasks precede the implementation they
cover and must fail before it exists.

## Format: `[ID] [P?] [Story] [worker] Description`

- **[P]**: can run in parallel (different files, no dependency on an unfinished task)
- **[Story]**: US1 catalog · US2 history · US3 detail · US4 access and data exposure

---

## Phase 1 — WITHDRAWN (generic collection-read routes)

T001 and T002 are withdrawn by the user on 2026-10-15 (spec C2). The ids are **kept and not reused** so that
references in conversation and artifacts stay valid. Nothing in this repository changes for these routes.

- [~] T001 *(withdrawn)* Test that the debug GET routes require admin.
- [~] T002 *(withdrawn)* Switch the debug GET routes to `admin_authenticate`.

**Accepted risk**: `agent_eval_results`, including judge prose, remains readable by any authenticated user
through `GET /db/collections/{collection_name}`. Recommended as a separate security task.

---

## Phase 2 — Capability and default grant (US4, FR-010)

**Goal**: `quality.view` exists, is granted to the `user` role on new and existing deployments, and admins
are never locked out.

- [ ] T003 [P] [US4] [api-engineer] Write tests (new file under `tests/`, pattern of `tests/test_sre_eval_capability.py` and `tests/test_llm_config_override_agent_pin_backfill.py`): `quality.view` is in `CAPABILITIES`; it is in the predefined `user` seed; the new backfill is flagged, idempotent (second run is a no-op) and does not override a role from which an admin removed the capability; the backfill is invoked **last** in the `DatabaseService.__init__` startup block.
- [ ] T004 [US4] [api-engineer] Add capability `quality.view` to `api/rbac_capabilities.py` and add its id to the `user` baseline tuple used by `ensure_predefined_roles_seeded` in `api/AWS/documentdb.py`. Depends on T003.
- [ ] T005 [US4] [api-engineer] Add `ensure_quality_view_capability_backfilled()` to `api/AWS/documentdb.py` following the one-shot flagged pattern of `ensure_llm_config_override_agent_pin_capability_backfilled`, and call it **last** in the startup `try` block. Depends on T004.
- [ ] T006 [US4] [api-engineer] Run `tests/test_rbac_capabilities.py` and `tests/test_predefined_roles_seeding.py` and fix any fallout caused by the catalog change. Depends on T005.

**Checkpoint**: T003 and T006 green.

---

## Phase 3 — Foundation: models, data access, shared mapping (blocks US1–US3)

**Goal**: one valid-point predicate, allow-list projections, typed response models.

- [ ] T007 [P] [US4] [api-engineer] Write tests for the data-access layer and the predicate: documents that are rescore, validation, uncommitted, `judge_unavailable`, `schema_version` ≠ 4 or `mode` ≠ `offline_log` are excluded; `rescore`/`validation` markers handled both **absent** and **explicit null**; the projections contain **none** of the FR-009 fields (judge text, construction trace, published deliverable, tracking, root task ids, execution trees, fingerprint, source reference, `passed`, `thresholds`, `invocations`, baseline comparability) and use inclusion paths only.
- [ ] T008 [P] [US4] [api-engineer] Add Pydantic response models for every type in plan.md §3 to `api/utils/models.py`: `MetricValue`, `EvaluationPoint`, catalog item, `Distribution`, rubric result, `Case`, detail, metric descriptor, and the `{items,total}` envelopes. No inline models in routes. `metrics` is a typed object with one property per metric id; both always present.
- [ ] T009 [US4] [api-engineer] In `api/AWS/documentdb.py` add the `agent_eval_results_collection` attribute (database `a2a_tasks`) and read-only methods embedding the single valid-point predicate and the allow-list projections: history page + count, catalog source, detail, cases source. Create **no** index on this collection. Depends on T007.
- [ ] T010 [US4] [api-engineer] Verify the exact nested path of the per-rubric `rationale_available` flag in the writer model and fixtures (`/root/soarplus-agentics/tools/sre-response-quality/sre_eval/agent_eval_result.py`, `judge_diagnostics.py`, tests) and confirm it can be projected as an inclusion path **without** the sibling `rationale` text. If it cannot, **stop and return a blocker to the Captain**; do not widen the projection and do not drop the indicator silently. Depends on T009.
- [ ] T011 [US4] [api-engineer] Create `api/controllers/control_quality.py` with shared document→DTO mapping (absent metric → `value: null`; `unavailable` from `summary.unavailable_metrics` key presence only, never the free text) and strict input validators (`target_type` and `eval_profile` enums, `order` enum, `target` conservative pattern, `eval_run_id` 32-hex). User input is only ever an equality literal. Blocking pymongo calls go through `asyncio.to_thread`. Depends on T008, T009.

**Checkpoint**: T007 green; T010 resolved (or blocker returned).

---

## Phase 4 — US1: catalog of evaluated targets (P1) 🎯

**Goal**: R1 `GET /quality/targets`.

**Independent test**: with mixed seeded documents each target appears once with its latest valid point;
targets whose documents are all invalid do not appear.

- [ ] T012 [P] [US1] [api-engineer] Write controller and route tests for R1: one row per `(target_type, target)`; `eval_profile` and `latest` from the most recent valid point; `evaluations` counts valid points only; filters `target_type` and `eval_profile`; order by `target_type`, `target`; bounds `limit` 1–500 default 100, `offset` ≥ 0 (422 outside); route declares the `quality.view` gate; operator-injection strings are literals or rejected.
- [ ] T013 [US1] [api-engineer] Implement the catalog in `api/controllers/control_quality.py` and its data method. Preferred: aggregation (valid points → latest per key + count). If the dev DocumentDB does not support it, use the fallback (`distinct` per `target_type` + one indexed query per target). **State in the checkpoint which was used and why.** Depends on T011, T012.
- [ ] T014 [US1] [api-engineer] Create `api/routes/quality.py` (prefix `/quality`, tag `Quality`, `response_model` on every route, gate `authorize_capability_or_admin(controller, "quality.view")` defined once at module level) with R1; register the router and the tag in `api/api.py`. Depends on T013.

**Checkpoint**: T012 green.

---

## Phase 5 — US2: history of one target (P1) 🎯

**Goal**: R2 `GET /quality/targets/{target_type}/{target}/evaluations`.

**Independent test**: a seeded target returns ordered, bounded pages with no invalid points; an unknown
target returns 404.

- [ ] T015 [P] [US2] [api-engineer] Write tests for R2: order by `timestamp` then `eval_run_id` (deterministic with equal timestamps) for `desc` and `asc`; bounded pages (`limit` 1–200 default 50, `offset` ≥ 0, else 422); `total` matches; points carry both metrics with explicit `null` when unscored, `n`, `status`, `window`, `evaluator` (profile, profile version, judge model); two points with different profile version or judge model are distinguishable; zero valid points → 404 in Spanish; gate declared.
- [ ] T016 [US2] [api-engineer] Implement R2 in `api/controllers/control_quality.py` and add the route to `api/routes/quality.py`. Depends on T011, T014, T015.

**Checkpoint**: T015 green. US1 + US2 together are the deliverable MVP of the evolution view.

---

## Phase 6 — US3: detail, cases, metric descriptors (P2)

**Goal**: R3, R4, R5.

**Independent test**: the detail of a seeded evaluation carries distributions, per-rubric rates and
`case_count`; the cases route pages the evaluated cases; none exposes judge text.

- [ ] T017 [P] [US3] [api-engineer] Write tests for R3: header + `distributions` per metric (`n, mean, stdev, sem, min, max, p10, p50, p90`, `null` when the metric has no distribution), `rubrics` list from the per-rubric rates, `case_count`; invalid-point id → 404; malformed id → 422; gate declared.
- [ ] T018 [P] [US3] [api-engineer] Write tests for R4: cases merged by `eval_id` from the per-case scores and the per-case diagnostics (a case present in only one source still renders); `rubrics` with `score` and `explanation_available`; `unscored_rubrics`; `unavailable_metrics` with reason `evidence_unavailable`/`judge_unavailable`; paging bounds (`limit` 1–200 default 50); **no judge text in any field**; unknown evaluation → 404.
- [ ] T019 [P] [US3] [api-engineer] Write tests for R5: static descriptors for both metric ids with scale 0–1, `higher_is_better` true for both, label «Fidelidad a la evidencia» for `hallucinations_v1`; no database access; gate declared.
- [ ] T020 [US3] [api-engineer] Implement R3 and R4 in `api/controllers/control_quality.py` and add the routes. Paging of cases is done after the merge. Depends on T010, T011, T014, T017, T018.
- [ ] T021 [US3] [api-engineer] Implement R5 as a static table and add the route. Depends on T014, T019.

**Checkpoint**: T017–T019 green.

---

## Phase 7 — Contract verification, documentation, handoff evidence

- [ ] T022 [US4] [api-engineer] Write and run the contract test over the new router alone (`FastAPI()` + `include_router` + `app.openapi()`, stubbing as in existing route tests): asserts the five paths, parameters and bounds, `response_model` presence, and that **no response schema contains any FR-009 field name**. If this approach needs heavy stubbing, return a blocker instead of skipping it. Depends on T016, T020, T021.
- [ ] T023 [US4] [api-engineer] Add cross-cutting tests not yet covered: every new route requires the gate; unauthenticated and capability-less callers are rejected; an administrator without the capability in an existing role document is accepted. Depends on T021.
- [ ] T024 [api-engineer] Update the `soarplus-api` README (or the documentation location the repository uses for routes) with the new routes and the `quality.view` capability. Depends on T021.
- [ ] T025 [api-engineer] Run the complete `soarplus-api` unit suite and record the result. Depends on T022, T023.
- [ ] T026 [api-engineer] Write `IMPLEMENTATION-CHECKPOINT.md` in the `soarplus-api` feature directory with: what was implemented, the catalog strategy chosen (T013), the outcome of T010, the **`cassdk` impact assessment** (`YES` — additive client addition needed), test evidence, what was **not** verified (live indexes, real data, DocumentDB operator support if not exercised), and the accepted risk that the generic collection-read routes still expose `agent_eval_results`. Depends on T025.

---

## Dependencies and execution order

```text
Phase 1 (T001-T002)            withdrawn
Phase 2 (T003-T006)            independent of Phase 3
Phase 3 (T007-T011)            T010 gates T018/T020
Phase 4 (T012-T014)            needs Phase 2 + T011
Phase 5 (T015-T016)            needs Phase 4 (route module T014)
Phase 6 (T017-T021)            needs T010, T011, T014
Phase 7 (T022-T026)            needs Phases 4-6
```

Phases 2 and 3 can proceed in any order. Within `api-engineer` there is a single worker, so [P] marks
file independence, not concurrency.

## Not assigned to a worker (cannot be done by the registered workers)

| Item | Owner | Why |
|---|---|---|
| Check whether custom roles exist (`GET /rbac/roles`) | user / ops | live data (plan O-1) |
| Confirm writer indexes exist in the target environment | user / ops | no network for workers (plan R-6) |
| Smoke test on `dev` with real DocumentDB documents | user / ops | no network; closes R-3 and R-4 |
| `cassdk` client addition and version bump | unresolved — no registered worker, repository absent | return to Admiral for routing |
| Create the ADO Task and link the branch | user / Admiral | the Task does not exist yet |

## Phase 8 — CR-001 (added 2026-10-19, delta gate pending; do not start before approval)

- [ ] T027 [CR-001] [api-engineer] Redefine the single quality predicate in the data-access layer: schema_version 4 + mode offline_log + both headline metrics scored (handle absent vs null). Apply to all quality queries and counts (catalog, history, detail, cases). Unit tests for inclusion/exclusion of: uncommitted checkpoint, judge_unavailable, rescored, validation-run and unscored documents.
- [ ] T028 [CR-001] [api-engineer] Reshape R2 to `GET /quality/targets/{target}/evaluations`: no target_type path param, no paging params; returns last 5 scored points by timestamp desc (tie-break eval_run_id), `{items, total}`; 404 when zero scored points; 409 (Spanish detail) when matches span more than one target_type. Depends on T027.
- [ ] T029 [CR-001] [api-engineer] New R6 `GET /quality/targets/history`: paginated by targets (documented default and hard max, deterministic order by (target_type, target)), no filters; item `{target_type, target, eval_profile, history: last-5 EvaluationPoint desc}`; capability gate `quality.view` as the other routes; reuse the full-series fetch, reduce latest-5 per key. Depends on T027.
- [ ] T030 [CR-001] [api-engineer] Update the contract and gate tests for the amended surface (paths R1–R6, 409 guard, no FR-009 field in R6 schemas) and the README/OpenAPI documentation. Depends on T028, T029.
- [ ] T031 [CR-001] [api-engineer] Run the complete soarplus-api unit suite, record the result, and update IMPLEMENTATION-CHECKPOINT.md with the CR-001 delta (what changed, evidence, what was not verified live). Depends on T030.
- [ ] T032 [CR-001] [api-engineer] (user-requested 2026-10-19) Version the local quality integration tooling into the repository and update it to the R1–R6 surface: `scripts/integration/quality_integration_check.py` (from /root/quality_integration_check.py) and `scripts/integration/postman/build_quality_collection.py` (from /root/postman/build_quality_collection.py), plus the two regenerated Postman JSONs. New R2 (type-less URL, ≤5 items desc, total = full series, no paging params, conditional 409 collision check), new R6 folder (pagination by targets, 422 at limit=501, full gate), restore the R3/R4 loop (currently silently vacuous), R1 stable order by (target_type, target), fix the generator's request counter. Validate by running the updated script and the generated collection against the read-only local API (run_api_local_quality.py). /root originals left untouched as deprecated copies. Depends on T031.

- [ ] T033 [CR-002] [api-engineer] Make `status` (and `sample_sufficient`) nullable in QualityEvaluationPoint and the DTO mapping: null when the persisted document lacks raw_eval_history.monitoring / its fields; no value invented; applies to R2, R6, catalog latest and detail. Tests first: serialization of a legacy document (no monitoring block) through every route returns 200 with status null; documents with the block keep their literal status; OpenAPI schema shows status nullable. Depends on T031.

## Phase 9 — Frontend quality view (spec-frontend.md, plan-frontend.md; gates 1-2 approved 2026-10-19)

> Gate 3: tasks approved by user on 2026-10-19 (admiral session), with the added instruction to
> pull main before branching (folded into T034).

- [ ] T034 [FE] [frontend-engineer] Materialize the feature in soarplus-frontend-app1: update main first (`git checkout main && git pull --ff-only origin main`, abort and report if not fast-forward), then create branch feature/696-sre-response-quality from the updated main, project the frontend artifacts (spec-frontend.md, plan-frontend.md, this phase of tasks.md) into the local specs/696-sre-response-quality/, run `npm ci` from the lockfile and record baseline `npm run lint` + `npm run build` results before any change.
- [ ] T035 [FE] [frontend-engineer] Types and API client: add Quality types to src/lib/types.ts (TargetItem, EvaluationPoint with status: string|null and sample_sufficient: boolean|null, MetricValue with explicit-absence semantics, {items,total} envelopes, MetricDescriptor) and extend UserDetails with effective_capabilities: string[]; add getQualityTargets(limit,offset), getQualityTargetEvaluations(target), getQualityMetrics() to src/lib/api.ts via apiFetch. Types mirror the OpenAPI of soarplus-api f34bf9c. Depends on T034.
- [ ] T036 [FE] [frontend-engineer] Quality page and components: src/app/quality/page.tsx ("use client", master-detail per plan §1) plus quality-catalog-table.tsx, quality-evolution-chart.tsx (recharts, 2 series 0-1, legacy points distinct marker, status+n in tooltip), quality-points-table.tsx (authoritative detail; status null → "unknown (legacy)"; absent metric rendered as absence, never 0). States: empty catalog, target 404, collision 409 (API Spanish detail), backend 403 "no access", load-more only when items.length < total (R1), total visible in the detail (R2). R5 descriptors drive metric labels/scale/polarity. Depends on T035.
- [ ] T037 [FE] [frontend-engineer] Navigation and gating: conditional "Quality" entry in sidebar.tsx navItems and redirect-to-"/" on direct navigation without access, rule is_admin || effective_capabilities.includes("quality.view") (admin pattern, admin/page.tsx:29-31). No credential field from /user/me is read or displayed (spec FR-F05). Depends on T036.
- [ ] T038 [FE] [frontend-engineer] Validation and delivery: `npm run lint` and `npm run build` pass; manual pass against the read-only local API with real dev data (checklist: catalog renders ordered with total; selection shows ≤5 desc points; legacy status-null point visible as unknown; metric absence ≠ 0; 404 target state; 403 state with a no-access token; nav hidden without access — record evidence per item in IMPLEMENTATION-CHECKPOINT.md, screenshots or equivalent); commit(s) with explicit paths, trailer "Refs: #696 #<ado_task>"; no push. Depends on T037.

## Phase 10 — CR-003 Quality Evolution modal drawer

> Gate: delta approved by user on 2026-10-20 (CR-003).

- [ ] T039 [CR-003] [frontend-engineer] Replace the inline Evolution card in `src/app/quality/page.tsx` with a Quality-specific right-side, full-height drawer built from `src/components/ui/dialog.tsx`, following the visual overlay pattern of `PlaybookEditorDrawer` without importing/reusing its Playbook-coupled component. Preserve the existing history query, title/total, loading, empty, 403/404/409/unexpected-error states, `QualityEvolutionChart` and `QualityPointsTable`. Row selection opens the drawer; close control, Escape and outside click close it and clear selection. Add correct Dialog title/description semantics, vertical scroll and horizontal containment for the points table; no inline Evolution block remains. No API/type/RBAC change.
- [ ] T040 [CR-003] [frontend-engineer] Validate the delta: `npm run lint` at no worse than recorded baseline and `npm run build` pass; manual checks at desktop and narrow viewport cover row-open, row replacement, close control, Escape, outside click, focus restoration, chart/table rendering, table overflow and unchanged loading/empty/403/404/409 states. Update the frontend `IMPLEMENTATION-CHECKPOINT.md` with evidence and commit with the CR ADO Task trailer. No push unless separately authorized. Depends on T039.

## Phase 11 — CR-004 forward-compatible Quality status

> Gate: revised delta approved by user on 2026-10-22. Implementation awaits one ADO Task id per
> affected repository.

- [x] T041 [CR-004] [api-engineer] Tests first: change `QualityEvaluationPoint.status`/OpenAPI from closed enum to nullable unrestricted string; document known values and future literal preservation. Add synthetic scored fixtures for known `judge_unavailable`, arbitrary future string, missing/key-null legacy, and malformed bool/int/object/array. Prove R1/R2/R3/R6 return 200; known/future strings survive exactly; null stays legacy; malformed types become fixed `invalid_status` with structured type/identity-only logging and no raw value; metrics/totals/latest remain intact; R4/R5 unchanged; OpenAPI has no enum. Update docs/checkpoint and run targeted plus complete API suites. No persisted-data rewrite or predicate exclusion.
- [x] T042 [CR-004] [frontend-engineer] After T041, change Quality status typing to `string|null` and central classification: measured normal; null legacy; judge_unavailable known degraded; invalid_status invalid degraded; every other unknown string generic degraded. Render accessible distinct text/badges, tooltip and chart marker/note/legend while preserving numeric scores, metric-null gaps and legacy behavior. Do not change page/query/drawer/RBAC/endpoints or add dependencies/test framework.
- [x] T043 [CR-004] [frontend-engineer] Validate T042: type/build and lint at no worse than accepted baseline; use the temporary browser interception/evidence approach with numeric known-degraded, arbitrary future string, invalid sentinel, metric-null unavailable, and legacy status-null fixtures at desktop/narrow viewport. No unknown/sentinel becomes measured/green/zero and the list remains available. If safe read-only local data exists, confirm the two known runs render after T041. Update checkpoint/evidence; no push unless separately authorized. Depends on T042.

## Phase 12 — CR-006 Batch A: standalone leaf-tool retirement

> Gate: delta approved by user on 2026-10-26. Only Batch A authorized, no later cleanup batches.
> Numbering: existing Agentics historical T044–T107 are preserved, not reused or renumbered;
> T108 is newly allocated here and projected with this exact ID. No assertion that historical
> product tasks are completed or waived by this allocation.

- [x] T108 [CR-006] [agentics] In soarplus-agentics, withdraw standalone rank/report CLIs only.
  Seven allowed paths: delete tools/sre-response-quality/rank_targets.py and
  report_eval_results.py; first preserve percentile100/singleton/empty shared-stat assertions
  from tests/test_report_eval_results.py in tests/test_window_stats.py, then delete report-only
  test host; update specs/696-sre-response-quality/{quickstart.md,IMPLEMENTATION-CHECKPOINT.md,tasks.md}
  for approved retirement and project T108, retaining historical T065 facts. Baseline offline
  report/stat and full retained feature/SystemAgent suites before changes; after changes run
  retained suites, no new skips/xfails, verify collection delta only intentionally retired
  report assertions, and AST/reference checks show no live imports of removed modules. No
  producer/config/fixture/schema/judge/recovery/usage changes, no later-tool removals or T100/T107
  waiver. No paid evals/restarts/commit/push/ADO; preserve unrelated dirty tree. If baseline or
  hidden-consumer issues block acceptance, report rather than loosen criteria.

## Phase 13 — CR-006 Batch B: manual tracking reader retirement

> Gate: exact eight-path Batch B delta approved by user on 2026-10-26. No further batch authorized.

- [x] T109 [CR-006] [agentics] In soarplus-agentics delete only tools/sre-response-quality/track_eval.py;
  remove its import and only test_inspection_stale_signal_is_not_a_failure_verdict and
  test_inspection_exposes_transport_warning_without_raw_secret_or_url from tests/test_eval_tracking.py.
  Retain all ten producer tests unchanged. Update agents/system-agent/README.md and feature
  {integration-pilot/TRACKING.md,integration-pilot/OBSERVABILITY-PENDING.md,CLOSURE-PENDING.md,
  IMPLEMENTATION-CHECKPOINT.md,tasks.md} for reader retirement, preserving historical facts and T108.
  Baseline guarded offline full/tracking expected457/12; after455/10, exact two named nodes removed,
  no skips/xfails; static/live-consumer check and unchanged producer/schema/usage/config assertions.
  Preserve BatchA and unrelated dirty files. No other tooling retirement, runtime changes/restarts,
  paid eval/DB calls, installs, ADO/commit/push. If baseline/hidden dependencies block, stop, do not
  shrink retained coverage or broaden paths. Depends on T108.

## Phase 14 — CR-006 Batch C: manual binary/S3 pilot retirement

> Gate: exact six-path Batch C delta approved by user on 2026-10-26. No further batch approved.

- [x] T110 [CR-006] [agentics] In soarplus-agentics delete only tools/sre-response-quality/
  {artifact_inspection.py,pilot_docx_artifacts.py,tests/test_artifact_inspection.py}; update only
  feature{docx-artifact-pilot-2026-10-06.md,IMPLEMENTATION-CHECKPOINT.md,tasks.md} for manual pilot
  retirement and superseded integration proposal, retain dated T093results/T108/T109/open tasks.
  Baseline guarded offline455full/28artifact+construction expected; after443full/16construction,
  exactly12exclusive artifact nodes removed, none added/skipped/xfail. Keep16construction tests
  byte-identical including absent-reader import guards, output/native/usage/schema/configs/fixtures
  and production DOCX assets untouched. Static importer checks distinguish retained absence guard
  from live dependency. Preserve A/Bandunrelateddirty files. No runtime edits/restart, paid eval,
  S3/DB/network access, installs, delivery/ADO. Stop baseline/governance/dependency issues without
  widening scope or reducing retained assertions. Depends on T109.

## Phase 15 — CR-007 Batch D: manual e2e evidence audit retirement

> Gate: exact five-path Batch D delta (CR-007) approved by user on 2026-10-27. No further batch approved.

- [ ] T111 [CR-007] [agentics] In soarplus-agentics delete only tools/sre-response-quality/
  {e2e_evidence_audit.py,tests/test_e2e_evidence_audit.py}; migrate exact role correlation
  (orchestrator/individual/playbook) and playbook status.message deliverable tests into
  tests/test_evidence_contract.py; retire only the two tool-exclusive privacy/fail-closed tests;
  update IMPLEMENTATION-CHECKPOINT.md (Batch D evidence, t077 labelled historical, not edited or
  deleted) and this file. Baseline offline 443 full / 15 targeted (host+contract+catalog); after
  expected 443 full. Keep fixtures/production/t077 untouched. No commit/push/ADO/eval/restart.
  Depends on T110.

## Phase 16 — CR-008 Batch H: comparability/gate/reference retirement

> Gate: CR-008 approved by user on 2026-10-27 (five confirmations). No restart, evaluation, push, ADO or deploy approved.

- [ ] T112 [CR-008] [agentics] Amend Agentics specs/696-sre-response-quality/spec.md and plan.md (FR-007–009, FR-014–016a, US2, US4 withdrawn from #696; FR-010–012 kept; T100 open with no reuse of gate/is_comparable/significant_change); delete gate.py, sre_eval/fingerprint.py, reexecution_reference.py, their tests, last_window_end/assert_disjoint and significant_change/DEFAULT_Z with their tests; migrate contract assertions; edit reexports and smoke lists per CR-008. Expected about 400 tests (exact count from baseline). Depends on T111.

## Phase 17 — CR-009 Batch E: manual recovery, session context, rescore and fingerprint retirement

> Gate: CR-009 approved by user on 2026-10-27, exact delta. No commit, push, ADO, evaluation or restart approved.

- [x] T113 [CR-009] (done 2026-10-27: 400→358 full PASS, see results/2026-10-27-agentics-68-batch-e-done.md) [agentics] Copy `_author` into native_evidence with unit tests; delete historical_recovery, session_context, rescore_eval, target_fingerprint and their exclusive tests; keep log_eval task_ids branch with a comment; remove FR-028d and 'session_context' from smoke list; label historical scripts. Depends on T112.
- [x] T107 [CR-006/CR-009] CLOSED AS WITHDRAWN (not completed) by user decision 2026-10-27: re-scoring by fixed IDs is no longer a supported capability; tool retired by CR-009.
- [x] T063 [CR-009] CLOSED AS WITHDRAWN (not completed) by user decision 2026-10-27: rescore by IDs retired; dependent use case removed.
- [x] T096 [CR-009] CLOSED AS WITHDRAWN: manual orphan overlay control retired by user decision; native recovery remains.

## Phase 18 — CR-010 Batch F: launch_eval CLI retirement

> Gate: CR-010 approved by user on 2026-10-27, exact delta. No commit, push, ADO, evaluation or restart approved.

- [x] T114 [CR-010] (done 2026-10-27: 358→336 full PASS, see results/2026-10-27-agentics-71-batch-f-done.md) [agentics] Delete launch_eval.py, test_cli_delta.py, test_eval_cli_ownership.py; remove CLI-only nodes from test_historical_dry_run.py (6) and test_historical_validation.py (2); migrate owned-client validation and write-error API tests; remove 'launch_eval' from smoke list; label CLI docs historical; keep tools_sre_quality dry-run branch unchanged. Depends on T113.

## Phase 19 — CR-011 Batch G: judge-backed dimension control CLI retirement

> Gate: CR-011 approved by user on 2026-10-27, exact delta. No commit, push, ADO, evaluation, judge call or restart approved.

- [x] T115 [CR-011] (done 2026-10-27: 336→335 full PASS, see results/2026-10-27-agentics-74-batch-g-done.md) [agentics] Move compare_control/CONTROLS to tests/dimension_controls_support.py; delete validate_dimension_controls.py and 12 orphan fixtures; remove the CLI-only node; amend FR-028f last sentence; annotate T107 withdrawn in Agentics; update system-agent README. Depends on T114.

## Phase 20 — CR-012 Batch I: structural closure (minimal)

> Gate: CR-012 approved by user on 2026-10-27, exact delta. No commit, push, ADO, evaluation or restart approved.

- [x] T116 [CR-012] (done 2026-10-27: 335→326 full PASS, see results/2026-10-27-agentics-77-batch-i-done.md) [agentics] Delete root __init__.py, unused symbols (METRIC_SAFETY, DELEGATION_TOOL, safe_input_for_call + re-export), unused imports; retire extract_tool_records/tool_calls_from_task (7 nodes) and distinct_measured_cases (2 nodes); update gate comments; label gate docs historical. writer.py untouched. No restart. Expected 326. Depends on T115.

## Phase 21 — CR-013 private functional ADK/judge trace

> Gate1 scope S1–S7 approved2026-11-04. Gate2 technical plan approved2026-11-04, including24h enabled-only cleanup/crash-off limitation. **Gate3 tasks/final delta PENDING: do not implement.**
>
> Repository/worker for every T117–T124: **soarplus-agentics / agentics**, branch feature/696-sre-response-quality. Requirements: TRACE-REQUIREMENTS-DRAFT.md S1–S7. Approved design: TRACE-PLAN-DRAFT.md; contract C-06. These are new task IDs; prior tasks remain intact. No test/model/runtime result claimed by task generation.

- [ ] T117 [CR-013] [agentics] Materialize only this delta in Agentics feature artifacts preserving all existing IDs/checkpoint facts and unrelated dirty files. Prove repository/branch/HEAD; inspect repo constitution/skills and current product feature reality. Confirm SDK1.27.5/classes/source compatibility without upgrades. Run guarded existing feature+SystemAgent no-network baseline with model/client/DB/network blocked; record actual collection and failures, no removed assertions/new skip/xfail. No live imports/services that start connections. Missing runtime/dependency or incompatible SDK is BLOCKED, not install/upgrade or test weakening. Acceptance: explicit baseline evidence and narrow allowlist before product changes. Covers S7; dependency: gates only.

- [ ] T118 [CR-013] [agentics] Tests first, then implement C-06 typed schema/config/public serializer under observability/functional_trace. Config parsed once per run: off/files, absolute operator root, one target, JSON list1–3 exact case IDs; modeoff has no trace I/O/serialization/wrapping, no session/client path/config channel. Preserve full public Invocation/EvaluationResult fields, enum name+value, None/unset/empty and materializable refs. Bound serializer during traversal (depth64/nodes100000/2MiB-record), not dump-then-filter. Exclude credentials/auth/headers/env/state/private thoughts/signatures/unknown client extras, redact/pseudonymize known sensitive functional fields with stable aliases and pointer/reason manifest; no raw/repr fallback or alias-map export. No universal PII-detection guarantee: bundle remains sensitive before sharing review. Acceptance: typed roundtrips, canary/unknown-field/error/bounds tests and trace-only config failure does not change evaluation selection/result. Covers S1,S2,S4,S5,S6,S7. Depends on T117.

- [ ] T119 [CR-013] [agentics] Tests first, then bounded private file writer/run context/cleanup. Operator-provisioned root outside repos; verify private ownership/perms/no-symlink; dirs0700/files0600 exclusive/no-follow. Enforce3cases/20calls-per-case/2MiB-record/16MiB-case/64MiB-run/256MiB-root/8MiB-queue/64MiB-process trace buffer, including pending source/projection and manifest reservation. Root exclusive OS ownership plus in-process reservations prevents cross-process/run quota races; unsupported/locked/unsafe root declines trace only. Expiry24h from start, sweep only active/files-init or operator cleanup; never modeoff I/O, unrelated path deletion or expired-run recreation. Safe incomplete manifest on overflow/write/sanitizer/flush failure, bounded close/no detached tasks, no exception into score path. Test fake clock, unsafe roots, lock competition, concurrent runs, cancellation, expiry mid-run and stale partials with harmless temporary fixtures; no real root provisioning/cleanup or sweeper install. Covers S1,S5,S6,S7. Depends on T118.

- [ ] T120 [CR-013] [agentics] Tests first, then source/projection lifecycle hooks. Create target trace context before existing tracking supervisor with same run identity; finally reset/close independently. For <=3 requested IDs buffer already-sanitized functional snapshots from docs already read, role-filter decisions/call links/coverage and overlay/proof; confirm after unchanged budget/sample selection, discard pending excluded content and record skipped metadata. Unknown IDs get not_observed_in_existing_selection, not inferred cause. For native recovery observe only already-attributed call/result fields before existing sanitizer, never whole sessions/state/new reads. Capture actual quality/hallucinations Invocation arguments separately immediately before evaluate_invocations. Acceptance: original documents/selection/sample/cutoff/queries/projections/I/O unchanged; no source invented for unobserved/filtered/skipped cases; bounded sanitized pre-sample memory and coverage lineage tests. No repair to extraction/correlation defects. Covers S1,S2,S5,S6,S7. Depends on T118,T119.

- [ ] T121 [CR-013] [agentics] Tests first, then per-instance ADK/model/client observation. Snapshot actual stock/custom/composed policies and effective profile/rubrics/options before/after configuration, without extra evaluator formatting/parsing. A captures actual LlmRequest pre-mutation; B installs typed feature-local LiteLLMClient subclass composing original client BEFORE outer proxies, capturing permitted normalized completion_args and doing exactly return await delegate.acompletion with same object/kwargs/ownership. No global monkeypatch/SDK copy/model reroute; register actual resolved class/source compatibility. Link A→B with logical call ContextVar. Quality samples plus hallucinations segmentation/validation classified by verified actual request/template/context; unknown stage marked incomplete, not guessed by timing/order. Return only consumed public responses/usage/model/finish status; no draining/streaming activation/double accounting. Blocking acceptance: offline real SDK A→B conversion/typed assignment/two-instance isolation/return identity, exact requests+public policies/roles, generator close/cancel/count parity. If current route cannot support B, BLOCKED; do not substitute A/hashes. Covers S2,S3,S5,S6,S7. Depends on T118,T119,T120.

- [ ] T122 [CR-013] [agentics] Tests first, then public parsing/votes/full ADK result capture. Observe native+normalized rubric parser output once (before in-place property normalization), each public sample score/vote and actual majority result; preserve hallucinations segmenter output, actual validator sentence input, labels/excerpts/detail including non-JSON/no-sentences/errors. Capture complete public EvaluationResult immediately on return BEFORE [0]/CaseScore reduction: overall score/status/rubric scores, all per_invocation actual/expected objects, score/status/rubrics/rationales and nulls. Refs must fully materialize sanitized public schema, never only digest. Exceptions/skips have no invented result. Acceptance: fake judges yielding different votes/None/NOT_EVALUATED/multiple responses, source-object immutability, exact roundtrip, no duplicate parsing/model calls; public Rationale/Evidence retained, private thought content excluded with manifest. Do not fix existing null-score/parser behavior. Covers S3,S4,S5,S6,S7. Depends on T121.

- [ ] T123 [CR-013] [agentics] Tests first, then SOAR postprocessing provenance and integration parity. Separately observe metric/CaseScore mapping, deterministic override before/after or explicit no_op, actual window aggregation, v4/command and persistence observation; trace is diagnostic, never a second canonical score store and never claims persisted/checkpoint from trace flush. Trace metadata only may use operational tracking, no functional content in emit/stdout/generic logs/v4. Acceptance: traceOFF vs ON using actual fixed SDK with deterministic fake models/clients compares effective requests, calls/yields/closes, full ADK result, CaseScore/aggregate/command, existing usage exactly once and checkpoint; only existing random IDs/timestamps normalized. Include sink/config failure, two concurrent runs/cases/metrics, no-sentences, error/cancel and no extra DB/network/read. Keep preexisting evaluator/policies/selection behavior, including recorded defects. Covers S1–S7. Depends on T120,T121,T122.

- [ ] T124 [CR-013] [agentics] Documentation and retained-suite validation. Update SystemAgent README (docs only), new tools/sre-response-quality/README-tracing.md, Agentics projected tasks/checkpoint with activation selectors, file roles/materialization, native/custom/public-vs-private scope, both request boundaries (not HTTP wire), limits, safe sharing, trace failures, usage coverage and24h physical-deletion limitation. Clearly state env stays enabled until changed, expired files may remain after death/off and strict external sweeper/real root/restart/pilot are separately authorized ops. Run full retained feature+SystemAgent no-network suites and import/compile/static checks; no new skips/xfails, no installs, no fewer retained assertions. Provide C-06 fixture schema/readback evidence with synthetic harmless inputs, permissions/quotas/expiry/concurrency and explicit OFF/ON+typed A→B results. Product checkpoint is implementation truth; return exact changed paths, baseline/after counts and what was not run. No real models, DB, service restart, API/frontend, commit/push/ADO/deploy. Covers S1–S7 closure. Depends on T123.

### CR-013 write scope and constraints (pending task gate)

Allowed product code only under tools/sre-response-quality/: new sre_quality/observability/functional_trace/{__init__,config,context,serialization,files,adk}.py (schema/version there); sre_quality/command/{runner,log_eval}.py; sre_quality/evaluation/{adk_scoring,judge_diagnostics}.py; sre_quality/extraction/{evidence_projection,native_evidence}.py; sre_quality/observability/eval_tracking.py (metadata/composition only). Small new modules may be merged, not spread into unrelated packages.

Allowed tests: new tests/test_functional_trace_{config,serialization,files,adk,parity}.py; existing tests/test_{judge_policy,judge_diagnostics,eval_tracking,native_evidence,log_eval}.py for behavioral seams. Additive fixtures must contain synthetic non-sensitive data and live within these test modules or tests/fixtures/functional_trace/; no historical real payload copied. Run existing other tests but do not edit them without reporting need.

Allowed docs/artifacts: agents/system-agent/README.md; tools/sre-response-quality/README-tracing.md; Agentics specs/696-sre-response-quality/{spec.md,plan.md,tasks.md,IMPLEMENTATION-CHECKPOINT.md} for scoped projection/progress only. Do not regenerate prior feature specs/tasks or modify root dirty README/targets.json.

Excluded: SystemAgent agent.py/instructions/tools_sre_quality facade, shared runner/installed SDK/protected boilerplate, profiles/targets/config bytes, canonical v4 model/writer, API/frontend/infra, all general audit bug fixes, live trace/DB/model execution, runtime logging/restart/deploy. No new launcher CLI/session activation/cloud store/collection. Stop and report any incompatible assumption/needed path beyond allowlist; do not widen or weaken acceptance.

Order: T117→T118→T119→T120→T121→T122→T123→T124. One worker/repository; no parallel assignments or cross-repo merge dependency. Task gate does not grant commit/push/PR/ADO/live operations. Baseline/test runs under a future assignment are offline/synthetic only; execution authorization awaits Gate3/final delta and handoff.

## Phase 22 — CR-014 native replacement and physical legacy retirement

> FINAL GATE2026-11-05: user confirms «si confirmo, se pueden leer task incluso de otro propietario» in response to explicit T125–T130/INTERNAL service-read policy question. **Agentics T125–T130 APPROVED**; T135 orchestration read-back against UNCHANGED API. **T131–T134 API/CLI/Quality DEFERRED**. Existing execution boundary permits service reads of selected Tasks incl other owners; no individual owner ACL, /user/me or trusted-principal work now. ISS017 remains deferred debt, not claimed fixed or implementation blocker. No new Task-view permission to end users. targets.json deletion INCLUDING local changes approved, other dirty protected.

> Gate1 reviewed scope/Gate2 technical plan and retirement map accepted by user2026-11-05 («OK, seguimos con esta implementacion»). **Gate3/tasks/final delta APPROVED for reduced Agentics-only slice2026-11-05; no API or delivery approval.** Exact design: plan.md CR-014 section + changes/CR-014-plan-draft.md; retirement allowlist/coverage: changes/CR-014-retirement-map-draft.md. Contracts C-01/C-03/C-05/C-07/C-08. Next free numbering T125; historical IDs/checkboxes not renumbered/erased.
>
> Delivery is NOT granted: no commit/push/PR/ADO/deploy, installs, real DB/model/artifact/service access. Offline synthetic testing/build check with existing tools only under future assignment. New ADO items not created; #801 above is historical, not an invented new CR Task. CR-013 T117–T124 remains PAUSED and old hook references require future re-plan, not implementation now.

### Agentics — repo soarplus-agentics, worker agentics, branch feature/696-sre-response-quality

- [ ] T125 [CR-014] [agentics] Materialize/re-project ONLY delta into local spec/plan/tasks/checkpoint preserving original IDs/history and dirty work; prove repo/branch/HEAD, read AGENTS/constitution. Inventory baseline feature+SystemAgent tests/refs under no-network/no-provider/no-live-DB guards BEFORE product change; record actual failures/collection, no invented green. Record exact targets.json state (retirement incl local changes expressly authorized by user2026-11-05); preserve root README/untracked/ignored/local pilot consumers; do not read keys/env/private captures or remove user work. Missing dependencies/tooling/required operational tracking context→BLOCKED, no install/upgrade/scope weakening. Original-caller binding explicitly deferred, not required for current service-read policy. FR-N10,N12. Depends: Gate3/final delta only.

- [ ] T126 [CR-014] [agentics] TDD reuse/decouple active helpers at current homes per map: evaluation init exports only pure stats; explicit global min fallback1/no profile/security gate; canonical AgentEvalResult profile Optional=None with inherited validation/schema4/identity/fingerprint and writer objects+mappings tested incl historical data. Same canonical ContextVars/ADK sink; add operation-shared durable-failure latch/TrackedJudge guard even SDK swallows error, aggregate→TimedCursor timing, client lifecycle/usage no duplication. Remove unnecessary obsolete wrappers/factories only within map. No local stats duplicate/base+subclass or native prompt/score modification. FR-N06–N10,C03,C05,C08. Depends T125.

- [ ] T127 [CR-014] [agentics] TDD small selector/source/egress functions IN agents/system-agent/tools_sre_quality.py: task IDs OR typed target/window/N; existing command execution grants SERVICE internal selected-source reads incl other owners (user-approved). No new /user/me/auth carrier/per-user owner filter or role/read_all from state. Resolve superseded with hop/cycle caps/dedupe/completed-source checks, correct root playbook vs child/agent/preproc subject identity and unrepresentable-homonym rejection; owner metadata only disambiguates subjects where applicable, not caller authority. Preserve (from,to], status.timestamp, seed/sample0/cap/min/counts/no truncation, IDs null bounds/no cursor/historical no cursor, type+subject+SERVER-FIXED-service-scope delta checkpoint and verifiable legacy inheritance (not state.scope). Direct attributed native Events/all multipart/pairs/units; no patched get_session writes, app_name attribution, overlay/first-part reconstruction or fallback. Versioned safe aliases without signatures/credentials/private state; ambiguity→safe unavailable/zero judges, no guessed source. Test other-owner internal reads allowed, forged identity/scope has no effect, selected-root isolation still enforced. Original caller proof remains deferred, no claim implemented. FR-N01–N03,N05,N09,N11. Depends T126.

- [ ] T128 [CR-014] [agentics] TDD replace facade with native core/operation in tools_sre_quality.py and add adjacent fixed sre_quality_eval_config.json matching approved example. Load/typed-validate/freeze once per operation, only2 metrics/current explicit LiteLLM judge/thresholds/samples, reject overrides/code/simulators. Event validation→official converter→fresh registry evaluator(expected=None), same one TrackedJudge per evaluator, no target Runner/tools/inference/AppDetails gate or custom parser/policy. One case per Task preserving all invocations/coverage/native statuses, reuse stats→ONE typed v4 result per subject UUID; persist safe config/status provenance only. Complete actual operation lifecycle/progress before finish, B-context/group/A/metric identities, semaphores/cancel/drain/close, partial results/errors, truthful persistence and checkpoint flags, global fatal latch across groups. No score0 invented or hardcoded case passed=True. FR-N03–N09,N11,C03,C07,C08. Depends T127.

- [ ] T129 [CR-014] [agentics] Physically retire exact obsolete engine/ETL/config/profile/manifest/builders/policies/parsers/wrappers/snapshots/dependency recipe and exclusive tests per retirement map, not merely disconnect/rename/move800lines. Reexpress10 functional test families in SystemAgent native/selection/observability tests; keep/adapt6 active-helper modules, move dispatch test, preserve test_tools.py ADK→rollup coverage. User expressly authorized targets.json retirement INCLUDING local changes2026-11-05; deletion limited to that mapped file, no blanket dirty reset or other work loss. Update agent README/obsolete comment/probe as mapped; package deps use existing evaluation extra. No recursive removal of untracked/ignored/root dirty README, no DB/history purge, no skips/xfails/fake compatibility aliases. FR-N10,N12 and map acceptance. Depends T128; targets.json specific dirty-file authorization already resolved.

- [ ] T130 [CR-014] [agentics] Run full retained/new feature+SystemAgent offline suites and exact test-retirement/reference/import/compile checks. Prove removed motor files/exports gone and host fresh import independent of manifest/profiles/command; numeric stats/nullable writer validation and historical fixtures, both selectors/multi-invocation/alias safety, real ADK usage bridge/fake judges, latch even swallowed/parallel/cancel/partial/close/timings/persist flags. Verify JSON resource/wheel+MONOREPO helper resolution using existing tools only; report missing tooling/unchecked packaging, no fabricated build pass. Persist product checkpoint/progress with actual baseline/after counts, old-only node retirement vs coverage migrations, changed paths, limitations/unresolved consumers and what was NOT run. Include current service-read policy fixtures (other owner permitted; state identity ignored), NOT claims of new owner authorization/original caller binding. No /user/me or API tests/changes. No live integration/delivery. FR-N01–N12,SC-N01–N03. Depends T129.

### API — DEFERRED BY USER; no implementation/CLI/Quality change now

Following T131–T134 are preserved proposals, NOT current executable scope. Existing transport/read-model/code/docs stay unchanged. No API assignment, not even test/doc-only updates from these tasks.

- [ ] T131 [CR-014] [P] [api] Project delta/read repo rules/prove HEAD+dirty, guarded offline baseline then TDD typed command-specific canonical C07 input for existing invoke: task_ids XOR eval_targets+historical_window, bounds/types/no implicit ALL/only unambiguous legacy-name normalization. Reject config/profile/model/path/criteria and reserved actor/scope overrides; retain run-capability/aliases/admin gates independent from quality.view/source access. Propagate real authenticated authority through existing trusted backend mechanism without trusting user params; source missing/unauthorized never leaks metadata. No ADK runtime/new service/tracking endpoint. Regression tests of unrelated invoke commands. FR-N01,N02,N11,N12,C07. Depends Gate3/final delta, PARALLEL with Agentics T125–T130 using frozen C03/C07.

- [ ] T132 [CR-014] [api] TDD adapt scripts/sre_response_quality/run_eval.py canonical selections/--source-task-id repeated vs --task-id resumeB, target type/period/N and safe normalization. Preserve submit-once/poll/no resubmit on timeout/resume, valid mixed-group results before nonzero partial exit, type/target or source refs, per-group UUID/status/n/persisted/checkpoint fields. Adjust test_sre_response_quality_job/test_sre_eval_capability expectations not delete useful transport/auth coverage; document explicit selection/fixed backend config instead of manifest/profile/default-ALL in client README. Preserve CLIENT cassdk requirements. FR-N01,N11,N12,C07. Depends T131.

- [ ] T133 [CR-014] [api] Add offline current C01 read-model/DTO/OpenAPI regressions for native-null profile/version alongside historical applied profiles, v4/two numeric-score predicate and per-target identity/no-score operational exclusion from trends. Preserve existing legacy-applied-profile filter semantics (latest native null not orchestrator), target name collision handling, distributions/cases/status and strict allow-list; no thresholds/config/rationale/actuals expansion. Keep historical fixtures/enums/routes/tools and usage/auth/log-contextB contracts, no SDK imports/store/DB writes/new owner-filtered Quality API. FR003,FR005,FR009,FR-N08,N12,C01,C03,C08. Depends T131; may precede T132 within single API worker.

- [ ] T134 [CR-014] [api] Run targeted and full retained offline API/CLI/auth/history/contract suites with synthetic mixed results/errors and historical/native nullable fixtures; no network/provider/DB/deploy. Validate frozen C07 fixture compatibility and single-submit/resume/partial behavior; generated OpenAPI only within guarded local tests. Update product tasks/checkpoint/docs with actual baseline/after/results/paths and unresolved cassdk/external scheduler/deployment limits, preserve dirty .gitignore/agent_discovery/requirements/registry test and unrelated untracked. Do not execute integration scripts against live data or claim tracking/accounting billing parity beyond existing guarantees. FR-N11,N12,SC-N03. Depends T132,T133.

### Orchestration — repo soarplus-dev-orchestration, role admiral (no product-code assignment)

- [ ] T135 [CR-014] [admiral] Record Agentics result BEFORE judgment; read back provider implementation/test evidence and unchanged API source compatibility vs C03/C07/C08/map/FR-N01–N12. Separate written/run/passed/persisted/committed/pushed; no inference from DONE alone. Verify native engine removed, preserved coverage/sink/context/partial/null behavior and dirty resolution; challenge gaps and route findings through issues/CR, no criterion relaxation. Record source/evidence closure and unperformed live deployment/DB/judge checks in orchestration; product checkpoints remain implementation truth, not copied here. No Gate4 action authorized. Depends T130 only in current Agentics-only slice; T134 DEFERRED. Review unchanged API source compatibility without writing/running that repository.

### CR-014 execution order and blocked scope

APPROVED reduced Gate3/final delta2026-11-05: ONE Agentics assignment T125→T126→T127→T128→T129→T130, T135 after provider vs existing API. NO API assignment; T131–T134 deferred. Source224 JSON/null-profile compatibility source-verified; original caller gap consciously DEFERRED by user-approved service internal cross-owner read policy, not silently solved. Existing handoff historical unchanged; CR014 execution_order used. No new ADO Task or commit/push/PR/deploy authority. Dirty targets.json retirement incl local changes explicitly authorized by user2026-11-05; other dirty work still protected. Live integration/deployed cron/local ignored pilot migration requires separately scoped approval. Public Quality metadata permission remains current global capability, not source-owner isolation; dynamic subjects remove previous curated-target exposure bound (spec risk note).

## Phase 23 — CR015 target delta / bounded N-eligible / B dispositions (APPROVED)

> FINAL DELTA GATE APPROVED2026-11-09 «si lo apruebo», replying to explicit full CR015 Agentics-only approval request incl rolling7d/shortfall-E0/global300/serialized-writer details. Requirements FR-N01/N09/N11/SC-N01 amended in place; design changes/CR-015.md D1–D5 + plan.md CR015. Execute only scoped envelopes, FIX result accepted before CHANGE. Same Agentics repo/worker/feature branch; no API/CLI/Quality/frontend/runner/ops scope. Existing IDs/checkboxes untouched. New task IDs T136–T138 reserved here; no ADO Task/Bug created (delivery allfalse). No new handoff.

**Separate FIX before these tasks:** ISS019 R1/R3/R6/R7 + ISS020, spec_tasks=[]; regression-first red→green for original criteria. No spec/contract amendments from FIX, no bug ID invented. Applied judge-slot, exact alias sets, scoped SDK logger containment, genuine unit rationale presence and unsupported cross-Task multi-root attribution. Same protected source/environment/dirty/delivery restrictions. Do NOT silently replace these with new task completion claims.

- [ ] T136 [CR015/CR016] [agentics] Project only approved delta after final gate; implement real three-form provider normalization IN agents/system-agent/tools_sre_quality.py: IDs; typed targets+historical_window; typed targets+explicit top-level sample target_delta. Metadata intent never authority; server canonical aliases/type/scope, fixed cutoff/per-target concrete windows, same engine, existing generic transport/query/poll. Scope-exact protocol2.1.0/policy markers/latestwindow.to; only demonstrably verified legacy inheritance else block/no reset. Preserve rolling7d bootstrap when no marker/conflict (retry recomputes until firstcommit); no early anchor/newstore. Inprocess per-subject reject/lock and explicit serialized-writer deployment precondition/no distributed guarantee. Independent groupACK/cursor flags, shared fataltracking and cancel/late-log uncertainty truth table. Red→green command→marker→window→ACK→nextcut tests, two distinct cuts/type/scope collisions/bootstrap/legacy/parallel/cancel/ACKcases. FR-N01,N09,N11; C03,C07,C08. Depends: final CR015 gate AND scoped FIX result accepted.

- [ ] T137 [CR015/CR016] [agentics] TDD bounded thin-metadata/effective-ID/alias/homonym stage then deterministic seeded N evidence-eligible candidate traversal; AppDetails/qualitypass not source eligibility, score0 not replaced, judgeNone not newcandidate search. Delta fully classify bounded frame, historical may stop atN and reportunknown total; sample0boundedall. Global S=EVAL_SCAN candidate/sourcecheck cap plus per-target caps, no scan×targets fullactuals; one validation in flight/max5 retained selected payloads/SAME max5 case-metric jobs, release after native metrics. Implement EXACT terminal-exclusion vs blocking matrix CR015D4; unknown/ambiguous/mixedcodes split or block, no broadexcept→complete. Internal durable minimal excluded-ID+reason audit/public counts, no new C01projection. E<N/0 truthful shortfall/eligible_total/minimum/status/no0, successful target mayadvance underB only with full dispositions andselectedjobs complete; errors/uninspected/scopeuncertainty block. Test terminalabsence/unsupported/oversize vs root/pair ambiguity/I/O/snapshot/overflow/judgeNone, N sufficient, badquality0, exactIDsno replacements, streaming memory retention/counters/unselectednative nojudges and nofakeitemerrors. FR-N01,N03,N05,N06,N09,N11; C03,C05,C07,C08. Depends T136.

- [ ] T138 [CR015/CR016] [agentics] Run guarded full retained/new feature+SystemAgent native suites, actualSDK/converter/fake judges/collections/usagebridge only; integrate three input forms, B commit/exclusion/shortfall/empty, alias/homonyms/unsupportedmultiroot, actualsink/latch/cancel/timing/ACK/late-log invariants. Source/native/log canaries no raw business captures, tests/regressions no skip/xfail weakening. Compile/import/reference/JSON resource checks and83exactretirements stay absent, protectedREADME/270envpins/corehashes unchanged; existingmissingbuildtool explicitlynotbuilt/noinstall. Docs/checkpoint/tasks actual red/green/full outcomes, changedpaths, rollingbootstrap/single-writerprecondition/afterfetchbudget limitations, no realdeployment/DB/judge/atomicity/origin claim; no copied implementation truth toorchestration. FR-N01–N12,SC-N01–N03. Depends T137. T135 admiral read-back follows this result, not extra API work.

**Execution after gate:** FIX(empty spec_tasks, issues only)→CHANGE T136→T137→T138→T135 read-back. Exactly one active implement perworker; no API assignments. No ADO/commit/push/PR/packages/realenv/DB/provider/artifact/network/services/cron/deploy. Preserve initialdirty/untracked/ignored/rootREADME/localpilots andoldretirements, no broad cleanup. Current API types retained, no native rounding/DTO expansion. CR013 paused/ISS017deferred. Final gate approved; only assigned step executable, no implicit later-step/runtime/delivery permission.

## Phase 24 — CR016 minimality plan/evidence (APPROVED2026-11-10; recoveryprecondition pending)

> GateAPPROVED2026-11-10 «si apruebo el refinamiento» WITH mandatory Python code comments/docstrings and verified prior-code recovery readiness. No code until read-only235audit/gaps reconciled. CR015 functions/wire/criteria unchanged,233supersededBEFOREACK/no baseline/code/projection. NewSC-N04/spec +planCR016/changes/CR-016.md A–E areinternaldesign/validation amendments ONLY. No API/Quality/runner/sourceFK/newstore/criteriaretirement, no restoredlegacy. FIX232acceptedretained. IDs/checkboxesneverrenumbered; T139/T140nextnewAgenticsIDs, noADOitemcreated/nullTaskIDs/all deliveryfalse.

- [ ] T139 [CR016] [agentics] Afterread-onlyrecovery235readiness/newassignment236, prove repo/branch/protections andprojectONLYapprovedinternalrefinement preservinghistory. Capture currentguarded144fullbaseline and replayable comparableproductioninventory (same moduleboundary/physical/NB/AST/discloseddecisionproxy as234, no tests/docs/externalSDKorSourceexecutionclaim). Writefirstregressions for strict nativeconfigdelegation/extras/alias/coercion policyparity, operation-localverifiedaliascache+snapshot/bothnames+collision+no crossopstaleness, preparedbounds/correlationbothsnapshotsvalidated, nativeunit-null/R7/ACKprojection preservation. Tests actualquery/counter/representation behavior, not hardfunctionnames/facadeidentity orminifiedLOC. Recordactualreds/passingpreservation beforecode; no package/runtimeops. First verify documented recoverybaseline/fullSHA/pathmanifest/currentownednativepreservation and explicit dirtytargets/runtime-dependencylimitations from235; NOactualrestore/commits/privatebackup implied. Establish meaningful code-comment/docstring checklist for all changedPython inclhelpers/tests. Covers SC-N04,retainedFR-N03–N09. Depends: approvedCR016/FIX232accepted/recoveryreadiness; no233implementation.

**T136–T138 internal approved amendment (functional acceptance unchanged):** T136 normalize3intents/realresolverREPLACESdormantplaceholder; A strictnativevalidation+smallSOARchecks/B oneopalias snapshot/preparedbounds and D one result/ACK authority; T137 ONE boundedeligibility→disposition/selectedcase iterator replacingcohortmaterialization+pseudounavailablemetricjobs, SAMEengineallmodes, no bolted secondpipeline; T138retains fullCR015suiteandSC-N04preservation/call/retentiontests. Full details CR016A–E; no weakening unknownextras/nativecoverage/privacy/pairs/aliases/fataltracking/minimum/cursorblocks/legacyverification to reducecode. BusinesslogicstaysSystemAgent, no code-relocation-as-proof. A necessaryunremovablecheckneedsevidence/review, notdeletedtosatisfycount.

- [ ] T140 [CR016] [agentics] AfterT138code/testscomplete, publish replayableproductioninventory/removalmap forfeature-completeCR015 vsaccepted232andoldbaseline, showingA–E exactfunctions/queries/loops/representationsremoved/reused/delegated. Separate legitimateNEWdelta controlcostfromunchanged-core simplification; no <844LOCpromise/latencyRAMclaimfromAST or green-count/deletedtestproof. Assertactualsuccessfuloneagentresolution≤2verifiedregistryfinds/operationunderbothaliases, cachedpreparedsource/windowdatawithBOTHsnapshotschecked, ineligible0metricjobs, onenativeunitreduction and trackerACKauthority, no parallel/deadresolver/cohortflow; preserveallnegative/sink/coverage/privacytests. Fullretainedsuite rerunifanycodeafterT138; missingtoolingBLOCKED/reportednotinstalled. Productcheckpoint/docs/limitationsaccurate, only assignedtaskcompletionfacts. Audit meaningful module/function/class docstrings andinvariant/SDK-vs-SOAR/error/privacy/cursor/ACK comments across all new/modifiedPython incltests/helpers; not linepadding, no realdata/secrets. Include exact rollback readiness/reference/update of managedpaths and no-nativecommit proof; no claim restoringcode alone restoresdirtyconfig/runtime. CoversSC-N04,SC-N01–N03. DependsT138; T135admiralreadbackafterT140.

**Approvedorder:** read-onlyASK235recoveryaudit first, then conditional NEWCHANGE236 T139→T136→T137→T138→T140→admiralT135.233closedSUPERSEDED_BEFORE_ACK/no work; noIDreuse. Audit doesn'tauthorizebackup/restore/reset/clean/checkout/tag/package/service/commit; gaps explicit beforecode. OneAgenticsimplementation/worker; approved270pins/83retirements/rootREADME/otherdirtyuntrackedignoredprotected, all delivery/runtimefalse. No implementation before recoveryprecondition/newassignment despite gateapproval. CurrentAPI/Quality/ISS017deferred/CR013paused unchanged.

## Phase 25 — User-requested legacy return (operational, no native refactor)

> User wants legacy working before replanning. HEADalreadyf42, neverHEAD~1; nativeT136–T140paused. Initial236gate allowed non-destructive prep ONLY. Later actual direct Agentics-own-session gates explicitly allowed selective111stash/internalGit objects and fullONLY8080stop/restart/bootstrap window; new239scope governs, not an admiral relay. Ordinary branch commits/push/remote/ADO/deploy remain false, no other services/packages/models/private backups. Known automatic checkpoints are not deleted/hidden.

- [x] T141 [RECOVERY — package236 independentlyverified/accepted2026-11-10; NOTrestored] [agentics] NON-DESTRUCTIVE ONLY: proveownrepo/branch/currentHEADf42/unchangedmanagedstate, createunique0700hiddenownrepo source-recoverypackage under specs/696-sre-response-quality/.recovery/legacy-return-236/. Explicit98tracked15M+83D/13new/104baselineallowlists,28currentrawcopies+83absence/hash/mode/state records, safe98pathbinarydiff/fullSHAs/protectedexclusions; per-fileexport104f42legacycode/config/synthetictests only withhashverify, nowholearchive/checkpoint/privateenv/data/pilots/rootREADME. Targetsf42committed7182B, candidate7608metadataONLYnotbody. Rejectsymlink/traversal/collision/unexpectedstatus/secret/privatecapture. Readbackverifyallcopies/current111 andold104, patchpathset; activecodediffs/index/HEAD/READMEunchanged. Comment/docstringanyPythonutility. Safecheckpoint/result notes no restore/noimport/test/venv/package/service/model/DB/commit. User-requestedstage1protection, notT139businessimplementation. Depends:userlegacyreturnrequest and audited235scope; assigned236ONLY.

- [x] T142 [RECOVERY —SOURCE242+252AVAILABILITY independentlyACCEPTED;104legacyf42/stashnative111/8080UP; NOTlegacyfunctional/evaluationacceptance] [agentics] Revalidate actual direct local gates, current111/236seal143/closed237evidence, HEADf42/index/protectedwork/Gitsemantic-filter safety, exact PID26738SystemDev ownership and faithful same-launcher/flags/config/current270venv relaunch BEFOREstop. Graceful stop ONLY8080, ONE selective111literalNUL include-untracked stash (98tracked15M+83D plus13new), no manualrestore/reset/checkout/clean/apply/quarantine/globalstash/pop/drop. InternalLOCALstash commits/refs/index narrowly allowed, no featurebranchcommit/push. Verify stash mainEXACT98/untrackedEXACT13/savedownedblobs, active104legacy=f42/new13absent/targets7182, HEAD/index/protectedfiles/existingstashes/236/237 unchanged. Restart ONLY8080 SAME approved launch/config/venv and bounded publiclocalcard/listener readiness; necessaryMongo startupconnections/indexes disclosed/accepted. Preserve frontend3000/API monitoring8000 running/unchanged; no env/pilot/pkg edits, rawcredential/privatebody/logdump, eval/model/DEV API invocation. New239workspace0700/0600 and documentedPython ONLY. Failure/drift/unknownlaunch => STOP/BLOCKED, no broadfallback/forcekill/unsafe partialtree start; exact recovery availability rules in envelope. Readiness/source proof NOT evaluator tests/provider/store acceptance. Gate results/2026-11-10-agentics-own-lifecycle-238-gate.md; exact envelope envelopes/2026-11-10-agentics-239-legacy-recovery-service-window.md. Source/lifecycle task ONLY; actualevals viaDEVAPI later, T135/nativefeatureopen.

No nativefurthercodeuntillegacybaselinevalidated+userreplanning. No API/frontend/sourceRootCodechangesfromT141; all current270pins/old254manifest remain, no envrollback. Current.native144testcoveragepreservedinpackage, notpromisereallegacyruntimeworks. T135notclosedbycodebackup; committedlegacyrecovery≠exactdirty/deployedstate. Allmanualdeliveryfalse.

## Phase 26 — CR-017 exact local runner reference (APPROVED2026-11-10 «si apruebo»)

UserselectedA/currentruntimepreservation,244reviewcomplete. Exactmanifest/policy/edit/offlinefixture+stagedstartup delta nowAPPROVED2026-11-10 «si apruebo» (results/2026-11-10-user-cr017-delta-approval.md). NEWCHANGE245/T143onlynow, NOTactualT144start. Authority changes/CR-017.md, FR-O01/SC-O01/C09; no C01–C08functionaldelta. Nohandoffrewrite/taskrenumber/nativecode/packages/ordinarydelivery/actualevals.

- [x] T143 [CR017 APPROVED /245+FIX246 independentlyACCEPTED76PASS OFFLINEONLY; results/2026-11-10-admiral-246-fix-t143-acceptance.md] [agentics / soarplus-agentics] ONLYafterconcretedeltagate: preservelegacy104f42/stash5dab7/236237239242/protected270/rootREADME/3000and8000. BeforewritesrecordcurrentpilotSHA/packageprofilehash. RegressionFIRST red forcurrentreviewedlocalprofile/old096guard, stdlibsyntheticfixturematrix perCR017; modifyONLYnameddev_pod.pyguard/order/postimportorigins; NEWstdlibrunner_reference.py/fixedbyteexactprofile/one documentedtestmodule/privateevidenceworkspace. Candidate `changes/CR-017-runtime-reference.candidate.json`7482B/rawSHA256df2f603688cb562dd13d03047ce8b1d21cdd7c22942132fb4b38d76c835ff00b, notuntransmittedd145workerJSON. Expectedfixedbindingneverlivegenerated; exactpayload30+publicmetadata/limitedloader/interpreter/path/source-cachepolicy;NoVCSclaim/unknownfailsafe/codeunchangedrunner_reference_unverified. Runactualred→green/fullnewfixturecoverage/nodehashlogs, Pythoncomments/docstringsaudit, nokey/URL/bodyoutput/noactualSDK/runner/.pth/pilot/runtime/network/DB/providerimportsor evalcalls. No installedfile/cache/config/env/pkgchange/noactualstartup. Returnphaseevidence/NEWcheckpoint-supplement forindependentacceptance, no broadverifierframework/LOCproof/claimruntimecompatibility. CoversFR-O01/SC-O01offline/C09. DependsUSERexactCR017gateAPPROVED/read-only244reviewcomplete; assigned245ONLY, noT144operations.

- [x] T144 [252independentlyACCEPTED actualONEstartup/PID1222580/cardHTTP200/15postimportorigins/protections; results/2026-11-10-admiral-252-startup-acceptance.md] [agentics / soarplus-agentics] ONLYafteracceptedT143evidence AND actualUSERdirectown-Agenticsexplicitnextstartup/changedverifierpolicygate ANDseparateboundedassignment: ONEsameexistingvenv/namedpilot/twoflags/cwd/approvedkeymemory-only/config startup, necessaryMongo/indexesdisclosed, noeval/model/invoke. Verifyactual8080PID/listener/publiclocalcard/postimportrunnerorigins/currentprofiledigest;3000/8000originalunchanged;legacy104/stash/270/closedrecoveryevidencestable. Unknown/failureSTOP,no retry/configfix/pkginstall/broadkill/sourceundo. Newprivate0700workspace/logs0600/safediagnostics, no keybodycopy/URLhash. Reportavailabilitydistinctfromfunctionalvalidation andwholefeatureacceptance; onlythencompleteT142servicecriterion,notT135. CoversSC-O01startup/C09. DependsT143accepted+actualownroleusergate,notassignednow.

## Phase 27 — CR-018 Gast explicit legacy target (APPROVED2026-11-10 «si apruebo»)

UserrequestsGastadd/restartthenUSERretry;253source+boundedTaskBevidence inresults/2026-11-10-agentics-253-gast-target-analysis.md. Exactproposal changes/CR-018.md/FR-O02/SC-O02/FR-O01baselineexception; Exactdelta nowAPPROVED2026-11-10/results/2026-11-10-user-cr018-approval.md. Currentall3UP/7182oldmanifestunchanged untilactualCHANGE254/T145tools; no restart/evalfromapprovalalone. No publicAPI/metrics/profile/SDK/nativecode/deliverychange. EnabledGastalsoincludedfuturedefaultALL-enabledrequests; noautoJob/eval fromthiswork.

- [x] T145 [CR018/254INDEPENDENT_ACCEPTED26PASS_NEW7506B_7a9c…_103OTHERF42_LIVEoldcache; results/2026-11-10-admiral-254-config-acceptance.md] [agentics / soarplus-agentics] ONLYafterconcretedeltagate provebranch/HEAD/protectedstate; regressionfirstoldmanifestlacksGast/actuallegacyselectorrejectsstringGast, no missingharnesserror. ModifyONLYtargets.jsonmanifest2.6.0→2.7.0/appendexactgast-agent/agent/generic/enabledtrue/approvedshortnote,19total18enabled; preserveold18objects/order/content+allmetadataexceptversion/newentry. NEWprivate0700workspace/stdlibrunner/AST-extractedrealconfigloader+selectorfixtures/docsaudit+metadata/results0600 ONLY. Actualnewentryadmitted/defaultALLenabledmembership, unknown/duplicates/typedobjects/logicalaliasstillreject,existinggeneric2.8/nooverride/hashunchanged. No SDK/runner/evaluator/pilot/currentguard/model/DB/network/imports/calls/codeedits. Preserve103OTHERlegacybyte/modef42+newtargetsactualhash/version (notall104f42), installed270/profile/pilot/helper/tests/stash/sealedclosedresults/live252logmetadataONLY/frontAPI. Newhash/safediff/nodes/red-green/exits/protections/NEWcheckpoint-supplement forindependentreview. Pythoncomments/docstringsallnewhelpers. No serviceoractualGastinvocation/eval permission. CoversFR-O02/FR-O01exception/SC-O02offline. Assigned254ONLYafterrecordedgate; actualrestartNOTauthorizedbythisT145assignment.

- [x] T146 [256INDEPENDENT_ACCEPTED_ONLY8080restart/newPID1369007/card200/15origins/newGastconfig7506v2.7.0+103baselineprotected; results/2026-11-10-admiral-256-gast-ready-acceptance.md; USERmayrelaunch_NOteam_eval] [agentics / soarplus-agentics] ONLYafteracceptedT145/actualdirectown-AgenticsnewONLY8080restartwindowusergate+separateassignment: revalidateSystemDev1222580/start76601552/ownership/newtargetshash/wholeprotection/faitfulrelaunchBEFOREstop; disclose/acceptinterruption. ONEgracefulTERM exact8080PID/boundedexitfreeportthenONEsamevenv/namedpilot/twoflags/documentedconfig/keyRAM/normalMongoindexstart. BoundedlocalcardHTTP200/actualnewPID-start-listener/postimport15sourcecacheprofileproof/newmanifesthash/freshcachedconfigloader evidence,103otherlegacyf42/270runtime/stash/closedresults/rootREADME/front3000/API8000unchanged. No unknownstop/forcekill/retry/pkgconfigguardfix/hotreload/debugendpoint/DEVAPI/model/eval/rowwrites/operatorDB/source replay. Newprivateworkspace/log0600/actualstate-evidence; failureSTOPtruthful/sourceconfigrollbacknotautomatic. USERrelaunchesafterreadiness, teamNOautoinvoke. CoversSC-O02restart/FR-O02; nolegacyfunctional/cost/accounting/persistenceacceptancefromcard. Notassigned/actualown-roleNEWrestartpermissionpendingafteracceptedT145.

## Implementation strategy

1. **MVP of the feature**: Phases 2, 3, 4, 5 (catalog + history behind the gate).
2. **Complete**: Phase 6, then Phase 7.
3. **CR-003**: T039 then T040, only after its delta gate.
4. **CR-004**: T041 API first, then T042–T043 frontend, only after its delta gate.
