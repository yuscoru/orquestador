# Tasks: Evolución de calidad por target — contrato de lectura en soarplus-api (fase 1)

**Input**: [spec.md](spec.md) (approved Gate 1), [plan.md](plan.md) (approved Gate 2), [contracts.md](contracts.md)

**Status**: Approved at Gate 3

> Gate: approved by user on 2026-10-15. Approved with T001 and T002 withdrawn (spec C2 amendment).

**Numbering authority**: this file. Ids are never renumbered downstream. The `soarplus-api` projection of
`tasks.md` preserves them.

**ADO Task**: #801 ("T-Q · API: contrato de lectura de evolución de calidad por target"), child of US #696,
state Active. Commits use `Refs: #696 #801`.

**Worker**: every task below is executed by `api-engineer` in `/root/soarplus-api`. Paths are relative to
that repository.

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

## Implementation strategy

1. **MVP of the feature**: Phases 2, 3, 4, 5 (catalog + history behind the gate).
2. **Complete**: Phase 6, then Phase 7.
3. **CR-003**: T039 then T040, only after its delta gate.
4. **CR-004**: T041 API first, then T042–T043 frontend, only after its delta gate.
