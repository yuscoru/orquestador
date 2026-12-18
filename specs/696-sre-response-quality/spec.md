# Feature Specification: Evolución de calidad por target — contrato de lectura en soarplus-api (fase 1)

**Feature Branch**: `feature/696-sre-response-quality`

**Created**: 2026-10-15

**Status**: NativeCR014/15/16PAUSED. Legacy source return and local service availability accepted after252; CR017closedLOCALLY/T141–T144done for their recovery scopes. Current services/proofs: LOCAL-SERVICES.md and results/2026-11-10-admiral-252-startup-acceptance.md. NOactualevaluation/legacyfunctional/featureacceptance;T135open/no delivery. Nextworkrequiresboundeduserdirection, notautomaticnativecoding.

> Gate: approved by user on 2026-10-15. Clarifications C1, C2, C3, D4 and D5 resolved by the user in the same session.
>
> Amendment 2026-10-15 (user, after Gate 1): C2 withdrawn; FR-011, SC-004 and US4 scenario 3 withdrawn. The
> generic collection-read routes stay out of scope. Ids are kept so existing references remain valid.
>
> Amendment accepted: the user explicitly accepted this amendment of the approved spec on 2026-10-15.

**Parent User Story**: Azure DevOps #696 (SRE de Calidad de IA — Capa 1 / Response Quality)

**ADO Task**: #801, child of #696 (created 2026-10-15).

**Input**: "Construir una vista de evolución de calidad por target (agente, playbook, orquestador). En esta fase se planifica únicamente el contrato en soarplus-api, que lo publica para el front y para cassdk."

## Scope of this global spec

This directory is keyed by the User Story (`696-sre-response-quality`). The producer side of #696
(evaluator, persistence in `a2a_tasks.agent_eval_results`) is already specified and implemented in
`soarplus-agentics/specs/696-sre-response-quality/` and is **not** re-specified here, except the
explicit CR-006 cleanup and current CR-014 native-evaluation amendment below. CR-014 supersedes the old producer engine; historical phase text is not permission to keep it.

This spec covers one increment: **making the persisted evaluations readable by consumers through a
stable, safe REST contract published by `soarplus-api`.**

| In scope (phase 1) | Out of scope (later) |
|---|---|
| Contract and API implementation in `soarplus-api`: target catalog, per-target history (last-5, CR-001), all-targets history, detail of one evaluation | Portal view (`soarplus-frontend-app1`) |
| Access control and data-exposure rules for that contract | `cassdk` client update (repo not present in this environment; impact assessment still required) |
| Impact assessment on `cassdk` and the frontend | Automatic comparison between periods, alerts, explanation of differences between periods |
| | Changes to the evaluator or to the persisted document (`soarplus-agentics`) |

> Scope note: `soarplus-agentics/specs/696-sre-response-quality/PLAN-CIERRE-Y-CONSUMO.md` §5 describes
> consumption as a feature separate from #696, while `cross-repo-branches.md` lists a trend endpoint
> inside #696. The user has decided this work is a task **within** #696. Recorded here so the
> inconsistency is visible; the agentics documents are not corrected from this repository.

## User Scenarios & Testing *(mandatory)*

The "users" of this contract are its consumers: the portal (via `soarplus-frontend-app1`) and SDK
users (via `cassdk`). The end user behind them is an SRE or platform owner who wants to know whether
the quality of an agent, playbook or orchestrator is improving or degrading over time.

### User Story 1 - Discover which targets have quality measurements (Priority: P1)

A consumer asks which targets have been evaluated and gets one entry per target with enough context
to choose one: type, name, evaluation profile, whether it is an orchestrator, when it was last
evaluated and the status of that last measurement.

**Why this priority**: Without a catalog no consumer can offer a target selector; the history is
unreachable.

**Independent Test**: Call the catalog with an authorized identity against a collection seeded with
evaluations of several agents and playbooks; each target appears once, with its latest-measurement
summary, and targets that are not valid series points do not distort it.

**Acceptance Scenarios**:

1. **Given** evaluations exist for agents and playbooks, **When** the catalog is requested, **Then**
   every target with at least one valid evaluation appears exactly once with its type, name,
   evaluation profile and last-measurement timestamp and status.
2. **Given** a target whose scored point has monitoring status `judge_unavailable`, **When** the
   catalog is requested, **Then** that target appears and its latest status is preserved so the
   consumer can identify it as degraded. *(amended by CR-004; delta approved 2026-10-22)*
3. **Given** the consumer filters by target type or by orchestrator profile, **When** the catalog is
   requested, **Then** only matching targets are returned.

---

### User Story 2 - See how the two quality metrics evolve for a target (Priority: P1)

*(amended by CR-001: last-5 scored points, no paging, type-less URL)*

A consumer asks for the history of one target and receives a time-ordered, paginated series. Each
point carries the two headline metrics, the sample size behind them, the measurement status, the
evaluated period and the evaluator context (profile, profile version, judge model), so a change in
how quality is measured is visible next to a change in quality.

**Why this priority**: This is the core of the feature — the evolution view.

**Independent Test**: Request the history of a seeded target; at most the 5 most recent scored
points arrive ordered by evaluation time descending, each with both metrics, `n`, status, period
and evaluator context; no point without both metric scores appears.

**Acceptance Scenarios**:

1. **Given** a target with many scored evaluations, **When** the history is requested, **Then** at
   most the 5 most recent points are returned in descending evaluation-time order.
2. **Given** a point where a metric has no score, **When** histories are computed, **Then** that
   point is excluded (FR-004); every returned point carries both metric values.
3. **Given** two consecutive points with different evaluator profile version or judge model,
   **When** they are returned, **Then** the difference is observable from the point data alone.
4. **Given** a point whose status is low sample, no activity, no eligible cases, incomplete
   evidence or judge unavailable, **When** it is returned, **Then** the consumer can distinguish it
   from a normal measurement without interpreting free text. *(amended by CR-004; delta approved 2026-10-22)*
5. **Given** a target name that does not exist, **When** the history is requested, **Then** the
   consumer receives a defined "not found" or empty result according to the contract.

---

### User Story 3 - Inspect one evaluation in depth (Priority: P2)

A consumer opens a single evaluation and sees: the evaluated period and the executions it speaks
about; per metric the sample size, median, percentiles and dispersion; the fulfilment rate per
rubric; the measurement state; the evaluated cases with their scores; and per case the rubric
outcomes and which explanations exist — without the explanations' text.

**Why this priority**: Explains *why* a point moved, but the evolution view is useful without it.

**Independent Test**: Request the detail of a seeded evaluation; all listed groups are present and a
payload scan finds none of the excluded fields (see FR-009).

**Acceptance Scenarios**:

1. **Given** a valid evaluation id, **When** the detail is requested, **Then** distributions per
   metric, rubric fulfilment, measurement state, period, evaluator context and evaluated cases are
   returned.
2. **Given** an evaluation with up to several hundred cases, **When** the detail is requested,
   **Then** the response is bounded in size (cases paginated or capped by contract).
3. **Given** a case with rubric outcomes, **When** it is returned, **Then** it exposes each rubric's
   outcome, the rubrics that could not be scored, and a flag per rubric stating whether an
   explanation exists, but no explanation text.
4. **Given** an evaluation id that is not a valid series point, **When** requested, **Then** it is
   treated as not found.

---

### User Story 4 - Only authorized consumers read quality data, and only safe fields leave the API (Priority: P1)

Quality evaluations are internal operational data. The contract applies authorization and publishes
only an explicit allow-list of fields.

**Why this priority**: The source documents contain judge prose with excerpts of responses and tool
output, not anonymized for PII. A contract that is correct but leaks them is a defect.

**Independent Test**: Call every new route with an unauthenticated identity, an authenticated
identity without permission, and an authorized one; and attempt to read the same collection through
every other API route.

**Acceptance Scenarios**:

1. **Given** an unauthenticated or unauthorized identity, **When** any new route is called, **Then**
   access is denied.
2. **Given** an authorized identity, **When** any new route is called, **Then** no response contains
   any field listed in FR-009.
3. *(Withdrawn 2026-10-15, see C2.)* The generic collection-read debug routes are **not** changed by
   this task; they remain a known exposure outside this contract.

---

### Edge Cases

- A target has documents of several schema versions or modes (legacy designs coexist in the
  collection): only the current valid kind appears.
- Overlapping windows: rescores repeat the cases of a source run; windows of uncommitted runs overlap
  the next one. They must not create duplicate or overlapping points.
- A metric key is absent in a document (no score): returned as explicit absence, never `0`.
- A `hallucinations_v1` value of `0` can be structural (no tool evidence in the trace), not proof of
  hallucination; the contract must let consumers surface that caveat (see FR-006).
- `target` is a free string and is not unique across types or across owners: the contract must key
  targets by `(target_type, target)` and never by name alone.
- The same playbook name may belong to different users, and a window may mix executions of several
  users; the persisted document carries neither owner nor playbook id.
- A target that was renamed or deleted keeps its documents and keeps appearing in the catalog.
- Targets never evaluated are absent from the catalog; the catalog is *evaluated targets*, not a
  directory of all agents and playbooks.
- Documents can reach a few hundred cases; projections must bound payload.
- Filter inputs containing query operators must be treated as literals or rejected.
- Historical orchestrator grouping uses actually applied profile, not a third target_type. CR-014 native runs have no profile: a CallAgent/playbook root must be classified from historical source metadata, not auto-labeled by those old profiles.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** *(amended by CR-001)*: `soarplus-api` MUST publish a read-only contract with four
  capabilities: a catalog of evaluated targets, a per-target history, an all-targets history, and
  the detail of one evaluation. It MUST NOT
  write to `agent_eval_results`.
- **FR-002** *(amended by CR-001)*: A target MUST be identified in persistence and in catalog items by the pair
  `(target_type, target)`, using
  the values persisted by the evaluator. `target_type` MUST be limited to the persisted values
  (`agent`, `playbook`). The API MUST NOT invent a third `target_type`. The per-target history
  route addresses a target by `target` alone (cross-type name uniqueness asserted by the user,
  CR-001); if documents of more than one `target_type` match, the route MUST answer 409 instead of
  mixing series.
- **FR-003** *(amended by CR-014)*: Consumers select agents/playbooks by persisted subject. Legacy orchestrator filter selects the profile actually applied in the latest scored point. New fixed-native runs have profile=null and MUST NOT be mislabeled orchestrator/generic to match that filter; they remain accessible by target/type and histories. Existing profile histories remain readable; no frontend/category expansion in CR-014.
- **FR-004** *(amended by CR-001)*: The histories and the catalog MUST include only scored series
  points: schema version 4, offline-log mode, and both headline metrics carrying a score. The
  previous committed-window / status / rescore / validation conditions no longer restrict
  inclusion. The predicate MUST stay defined once and shared by every route of this contract.
- **FR-005** *(amended by CR-001)*: Each history point MUST expose: evaluation timestamp; evaluated period (from/to);
  the two metrics `hallucinations_v1` and `rubric_based_final_response_quality_v1` on a 0–1 scale
  (both always scored — unscored points are excluded by FR-004); the sample size per metric and for the window; measurement
  status; evaluation profile/profile version (nullable when none was applied, CR-014) and judge model.
- **FR-006**: The contract MUST convey, for each metric, its scale and polarity so consumers cannot
  misread a high `hallucinations_v1` as bad. `hallucinations_v1` MUST be presented to users as
  «Fidelidad a la evidencia». The contract MUST also carry enough information for a consumer to tell
  that a low value may reflect missing evidence rather than hallucination (reason available when the
  evaluator reported the metric as unavailable or evidence as incomplete).
- **FR-007** *(amended by CR-002 and CR-004; CR-004 delta approved 2026-10-22)*: Measurement status
  MUST be machine-readable as `string | null`, not a closed enum. Known writer strings are measured,
  low sample, no activity, no eligible cases, evidence incomplete and judge unavailable; every future
  writer string MUST be preserved literally and MUST NOT make a complete list/detail fail. Null is
  reserved for a persisted document without monitoring status (legacy point). A persisted non-null
  non-string status MUST be projected as the fixed API sentinel `invalid_status`, with type-only safe
  server logging and no raw value exposure. Consumers MUST render unknown strings and the sentinel as
  degraded, never measured/green/zero; null remains "status unknown (legacy point)".
- **FR-008**: The detail of an evaluation MUST expose: period; per-metric distribution (count, mean,
  standard deviation, standard error, min, max, p10, p50, p90); per-rubric fulfilment rate;
  measurement state; evaluated cases with their per-metric scores; per-case rubric outcomes,
  unscored rubrics and an indicator per rubric of whether an explanation exists.
- **FR-009**: No response of this contract MUST contain: judge-generated text (sentences, rationales,
  supporting or contradicting excerpts), the internal construction trace, published-deliverable
  provenance, tracking/telemetry, root task ids lists, execution trees, evaluator fingerprint or
  source reference, or vestigial fields (`passed`, `thresholds`, `invocations`, baseline
  comparability). Field exposure MUST be an allow-list, not a deny-list.
- **FR-010**: Access MUST require authentication and an explicit authorization decision for these
  routes, through a dedicated capability that administrators always hold implicitly. The capability
  MUST be granted by default to every authenticated user (base role) on new and existing
  deployments, so that today any authenticated user can read. Administrators MUST NOT be locked out
  by a missing grant. Restricting access later (for example to a specific role) MUST be a permission
  change only, with no change to the contract or the routes. *(Resolution: C1.)*
- **FR-011**: *(Withdrawn 2026-10-15, see C2.)* This task does not change the generic collection-read
  debug routes. The allow-list guarantee of FR-009 applies to the routes of this contract only.
- **FR-012**: Lists MUST be bounded: page size has a documented default and hard maximum; invalid
  paging inputs are rejected; the history order is deterministic and stable across pages.
- **FR-013**: User-supplied filters (target name, type, profile, dates) MUST be validated against
  allow-lists or treated as literals; operator injection MUST NOT alter the query.
- **FR-014**: Data access MUST use bounded projections and MUST NOT block the API event loop.
- **FR-015**: The contract MUST be stable and documented as its single authoritative description
  (published OpenAPI schema of `soarplus-api`) so that `soarplus-frontend-app1` and `cassdk` consume
  it without redefining shapes. Field naming and date formats MUST follow the existing API
  conventions.
- **FR-016**: The change MUST include an explicit `cassdk` impact assessment recorded in the
  `soarplus-api` implementation checkpoint.
- **FR-017**: The contract MUST NOT carry automatic period comparison, alerts or explanations of
  differences between periods in this phase. It MUST be extensible to add them without breaking
  existing fields.

### Clarifications and decisions

- **C1 — RESOLVED (user, 2026-10-15): open to every authenticated user, prepared for a role and a
  capability.**
  - One new dedicated capability for reading quality data (catalog, history, detail), with admin
    bypass, granted by default to the base user role. Restricting later is a permission change.
  - **Accepted risk (owner: user)**: the catalog lists `target` names; for playbooks that is a
    `call_name` that is not globally unique and has no owner (observed), so the name of a private
    playbook that is evaluated could be visible to users who cannot see the playbook. The per-case
    `eval_id` also exposes task ids of other users' executions (task read access itself stays enforced
    by the existing task route). Today only curated targets are evaluated (analyst evidence: 14 entries
    in the evaluator manifest, 4 playbooks), which bounds the exposure.
  - **No per-target scoping**: a faithful scoping needs owner/playbook id, which the document does
    not carry, and one evaluation window may mix executions from several users.
  - Follow-up noted, not part of this task: review the general API behaviour regarding routes gated
    only by authentication.
- **C2 — WITHDRAWN by the user on 2026-10-15 (amends the Gate 1 decision): the generic collection-read
  routes are NOT closed in this task.**
  - Reason given by the user: the routes affect the whole API, and closing them abruptly is not
    wanted now.
  - **Accepted risk (owner: user)**: `GET /db/collections` and `GET /db/collections/{collection_name}`
    (tag "DB Debug", `api/routes/agents.py`, `api/controllers/control_agents.py`) read any collection of
    the database or of `a2a_tasks.*` with `find({})` and no projection, gated only by authentication.
    Any authenticated user can therefore read the whole of `agent_eval_results`, **including the judge
    prose** (excerpts of responses and tool output, not anonymized for PII) that this contract
    deliberately does not expose. The allow-list contract does not protect that data while the routes
    stay open.
  - Observed context kept for whoever later decides: the matching DELETE already requires admin
    (`api/routes/info.py`); the only known consumer of the GETs is the admin-only DB Viewer tab of
    `soarplus-frontend-app1`; callers outside the three repositories were not verified.
  - Recommended follow-up, **separate from this task**: a dedicated security task for those routes, with
    its own impact analysis on the whole API.
- **C3 — RESOLVED**: runs whose judge was unavailable produce no result and no point in the series.
  They are excluded from catalog, history and detail.
- **D4 — RESOLVED**: no judge text in this phase. The detail exposes rubric outcomes and an
  "explanation exists" indicator per rubric only.
- **D5 — RESOLVED**: no third `target_type`. Orchestrators are selected by the persisted evaluation
  profile; how that is expressed in the contract remains a Gate-2 decision.

### Key Entities

- **Evaluated target**: an agent or playbook with at least one valid evaluation, identified by
  `(target_type, target)`; carries its evaluation profile and latest-measurement summary. An
  orchestrator is an evaluated target whose profile is `orchestrator`.
- **Evaluation (series point)**: one measurement of a target over a window of historical executions.
  Has a unique run id, an evaluation timestamp, a period, headline metrics, sample sizes, a status and
  evaluator context.
- **Metric**: `hallucinations_v1` (evidence fidelity, higher is better) and
  `rubric_based_final_response_quality_v1` (quality by applicable rubrics), both 0–1.
- **Distribution**: statistics of one metric over the evaluated cases of one evaluation.
- **Rubric result**: fulfilment rate of one rubric across an evaluation; per-case outcome in the detail.
- **Evaluated case**: one historical execution scored in an evaluation, referenced by its task id.
- **Evaluator context**: evaluation profile, profile version and judge model.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001** *(amended by CR-001)*: For every evaluated target, a consumer can retrieve its last 5 scored points in
  one request, ordered by evaluation time descending, with no point repeated, omitted or out of order.
- **SC-002**: In 100% of automated checks over responses of all new routes, none of the fields in
  FR-009 appears.
- **SC-003**: 100% of the new routes deny unauthenticated and unauthorized callers; an administrator
  can use them on an existing deployment without a manual role migration.
- **SC-004**: *(Withdrawn 2026-10-15, see C2.)*
- **SC-005**: A consumer can render both series, sample size and status per point using only this
  contract, without reading the database or any legacy field.
- **SC-006**: Invalid paging, filters and operator-injection attempts yield rejection or literal
  handling in 100% of tested cases.
- **SC-007** *(proposed, to be validated against real data before it becomes a gate)*: a history page
  for a target with a few hundred evaluations is returned in a time compatible with interactive use.

## Assumptions

Marked by evidence class. Source: analyst reports of 2026-10-15 (`agentics-analyst`, `api-analyst`);
they are not persisted separately, so the facts that matter are restated here by reference.

**Observed (analyst evidence)**

- `soarplus-agentics` is the only writer of `a2a_tasks.agent_eval_results` and needs no change for
  this task. Model: `tools/sre-response-quality/sre_eval/agent_eval_result.py`; builder:
  `tools/sre-response-quality/log_eval.py`.
- Persisted `target_type` values are only `agent` and `playbook`; orchestrator is the evaluation
  profile `orchestrator` (`sre_eval/agent_eval_result.py`).
- Only `eval_run_id` is unique. Index `ix_target_ts` (target_type, target, timestamp desc) is declared
  by the writer (`sre_eval/writer.py`).
- `summary.metrics` never contains null; a metric without score has no key. Metric scale 0–1.
- `raw_eval_history.monitoring.status` values: `measured`, `low_sample`, `no_activity`,
  `no_eligible_cases`, `evidence_incomplete`, `judge_unavailable`.
- Judge prose (`raw_eval_history.case_diagnostics[].judge_diagnostics`) is not anonymized for PII
  (`specs/696-sre-response-quality/IMPLEMENTATION-CHECKPOINT.md` in agentics, around line 3105).
- No code in `soarplus-api` references `agent_eval_results`; the generic route
  `GET /db/collections/{collection_name}` is gated only by authentication and can dump it
  (`api/routes/agents.py`, `api/controllers/control_agents.py`).
- `soarplus-api` has no versioned OpenAPI file and no contract tests (`api/api.py` serves OpenAPI).
- Existing patterns to follow: `api/routes/mta.py` + `api/controllers/control_mta.py` (list + detail
  with explicit projection) and `api/routes/usage.py` (validated `Query` bounds).

**Inference (Captain)**

- A global-capability model (C1) is the only one implementable without new data the evaluator does not
  persist.
- Allow-list projection is required because exclusion-based projection would silently expose any
  field the writer adds later.

**Not verified (carried as risks into the plan)**

- Real documents in DocumentDB: nothing was read (no network or credentials); sizes, schema mix and
  indexes in the live database are unknown.
- Whether the evaluation CronJob is deployed and what `EVAL_MIN_SAMPLE` it uses; the effective
  low-sample threshold may be 1.
- `cassdk` structure and publishing process (repository absent).

**Open decisions deferred to the plan (Gate 2)**: orchestrator representation in the contract,
pagination style, time axis for the series, metric descriptor ownership, error format, route prefix,
index ownership, treatment of free-text `unavailable_metrics` reasons.

**Unresolved orchestration requirements**

- `cassdk` has no registered worker and is not present in this environment. Whatever it needs is
  returned to the Admiral, not assigned.
- `soarplus-kubernetes` may be affected only if index creation or a role/capability migration needs
  deployment configuration; not established.

## Affected repositories

| Repository | Affected | Role |
|---|---|---|
| `soarplus-api` | **yes** | Provider of the contract (owner) |
| `soarplus-agentics` | **yes, CR-014 native replacement/retirement**; CR-013 paused | New SystemAgent native flow, old engine/tests retired, useful helpers and v4 preserved. No CR-013 trace activation. |
| `soarplus-frontend-app1` | no (this phase) | Future consumer; must not define shapes |
| `cassdk` | not verifiable | Future downstream consumer; impact assessment required |

## CR-006 — API-oriented cleanup, Batches A/B/C

> Gate: Batches A, B (eight paths) and C (six paths) separately approved by user on 2026-10-26. No later batch approved.

Retire standalone `rank_targets.py` and `report_eval_results.py`, plus report-only tests, from
Agentics. Preserve shared percentile assertions in `test_window_stats.py`; update quickstart,
checkpoint and projected task only. No runtime/config/schema/REST/auth/scoring/accounting behavior
changes, no other tool retirement. Delta/historical/all-target/recovery/error behavior and open
T100/T107 remain unchanged. Exact seven-path scope: changes/CR-006.md; implementation task T108.
Batch B withdraws only standalone track_eval.py reader CLI and its two exclusive reader tests;
update six operator/tracker docs per CR006/T109. Keep all ten tracking producer tests, runtime
eval_tracking/usage/heartbeat/privacy/cancellation and contracts unchanged. Previous scope excluded
all Agentics changes; these narrow exceptions add tool retirement only.

Batch C withdraws only manual S3/OOXML inspection and its12exclusive tests, per CR006/T110.
API remains trace-only DOCX, not binary file certification;16native construction tests, provenance,
native recovery, profiles/configs/production templates and FR029b/c obligations remain unchanged.
Retire prospective binary-pilot integration proposal, preserve dated T093 evidence and all other tasks.

## CR-014 — Native evaluation replaces the legacy engine (current increment)

> **CR015 amendments APPROVED2026-11-09:** user «si lo apruebo» approves FR-N01/N09/N11/SC-N01 and technical delta in [changes/CR-015.md](changes/CR-015.md), including rolling7d/globalcap/serialized-writer/shortfall-E0 details. N WITH sufficient evidence, target delta included, current API retained and B recorded terminal exclusions. Execute ONLY scoped Agentics envelopes/fake offline tests, no runtime/delivery. Unaffected CR014 criteria retained.

> Gate: final Agentics-only scope/plan/tasks/delta APPROVED by user2026-11-05 («si confirmo, se pueden leer task incluso de otro propietario»), replying explicitly to advancing T125–T130 with evaluator INTERNAL selected-source reads under existing run boundary. API/CLI/Quality T131–T134 DEFERRED. No new identity /user/me design, no individual owner ACL added to evaluator now; original caller proof remains deferred ISS017. This does NOT grant new user-facing Task API/view access. targets.json deletion incl local changes authorized, other dirty work protected. Offline implementation/tests only; no real reads/models/delivery authorized.

> Gate1/Gate2 accepted2026-11-05 («OK, seguimos con esta implementacion»); final Agentics-only Gate3/delta APPROVED2026-11-05 («si confirmo, se pueden leer task incluso de otro propietario») on explicit T125–T130/internal-read scope confirmation. No API/CLI/Quality task approval or delivery/live-operation authorization. Approved design: changes/CR-014-plan-draft.md and CR-014-retirement-map-draft.md. This section amends original producer-excluded scope; no regeneration of prior requirements/history.

Evidence [V]: source Agentics219–223/API105–108; proofs216/217 establish two attributed native conversions, NOT universal Task→invocation FK/full request parity. Requirements below are reviewed design [D], not implementation facts.

- **FR-N01** *(amended by CR015; gate approved2026-11-09 «si lo apruebo»)*: ONE native engine supports source task_ids, typed real agent/playbook targets+explicit historical UTC window/N, OR typed targets+explicit sample N for server-resolved target delta. No manifest/profile/defaultALL. Stable effective-ID dedupe; explicit IDs never replace/resample. Target N selects executions with sufficient evidence, independent of judge/quality result; deterministic bounded eligibility and honest shortfall/unknown counts per CR015 D3. AppDetails absence is not ineligibility.
- **FR-N02** *(user final scope2026-11-05)*: Preserve existing command/agent execution permission boundary. Permission to execute evaluation authorizes the evaluator SERVICE to read the explicitly selected source Tasks internally, INCLUDING another owner's Tasks; do NOT add a per-user owner filter/read_all check or /user/me reauthentication in this iteration. User-facing Task/API/Quality access rules remain unchanged. Scope/cursor are fixed server-side service-evaluation scope, never client username/is_admin/capabilities/scope claims. Original-caller binding and finer source-owner authorization remain deferred ISS017, not claimed implemented. Group by proven actual subject (owners help disambiguate homonymous subjects where applicable, not authorize reads); distinct eval_run_id, no averaging unrelated subjects. Root playbook vs child/preprocessing uses reliable metadata/lineage, not inherited name or mutable session app_name.
- **FR-N03**: Read native Events through bounded read-only Tasks/session projections, no patched get_session or target replay/tools/inference. Attribute selected root/invocations, preserve all multipart/order/pairs, validate Event and use official SDK converter→fresh metric evaluator.evaluate_invocations(expected_invocations=None). No native→Task overlay→tool_records→synthetic Events fallback. Missing/ambiguous attribution is unavailable, not guessed.
- **FR-N04**: ONE fixed repository native EvalConfig adjacent to SystemAgent, loaded/typed-validated/frozen once per operation for all groups; no caller config/path/profile/model overrides or custom code/simulators. Initially quality+hallu, explicit openai/gemini-3.1-pro-preview via existing LiteLLM, thresholds0.8/0.9, numSamples1 and rubric/settings from approved example. Credentials/backend routing stay outside config. AppDetails absent stays absent and is NOT a blocker/capture requirement/prompt rewrite.
- **FR-N05**: Private opaque signature-bearing IDs only transient for pair validation; declared versioned safe projection aliases calls/responses consistently before any judge serialization. No decoding/private thoughts/credentials/state/signatures in prompts/logs/results. Preserve actual evidence meaning and unavailable provenance, no fabricated call IDs/answers. Synthetic canary tests and safe errors required, no raw historical captures copied to fixtures.
- **FR-N06**: One case per source Task, preserving ALL attributed invocations. Native overall score/rubrics only after per-unit coverage check; no [0], missing→0 or duplicate turn weighting. Reuse pure statistics/distributions/rubric aggregates with explicit operational minimum and honest counts. Native NOT_EVALUATED and partial coverage remain distinguishable from numeric quality/verdict.
- **FR-N07**: Preserve durable phase/case/metric/call progress, heartbeat, timing (including aggregate cursor I/O), concurrency, cancellation/drain, ownership/close, agent_logs v1 and same canonical ContextVars/ADK usage sink. Correlate operation TaskB/contextB→group run→source TaskA→metric. Failed durable tracking prevents new judges/jobs/groups even if SDK swallows exception. Usage forwarded once, limitations/Task-model attribution and received-only coverage explicit; heartbeat is not evidence of model progress.
- **FR-N08**: Preserve canonical collection a2a_tasks.agent_eval_results/schema4/offline_log/current output/cases/distributions/historical reads. Make applied profile nullable in surviving typed model, no fictitious profile/subclass workaround/validation bypass. One UUID per group. Snapshot safe config/digest/thresholds/native status internally for future colors, no actuals/signatures/public C01 expansion. passed is documented no-go (True only complete required criteria passed), never neutral quality0 or promotion.
- **FR-N09** *(amended by CR015; gate approved2026-11-09 «si lo apruebo»)*: Preserve status.timestamp UTC(from,to], deterministic evidence-eligible sampling/sample0 bounded-all, global scan/source limits, minimum fallback1/no truncation. IDs bounds null/no cursor; historical never cursor regardless trigger. Real target-delta command resolves each type+canonical-target+server-scope window to one frozen server cutoff through SAME engine; scope-exact committed markers/verifiable legacy only, no silent reset. Per CR015 D2 preserve rolling7d only before first committed cut, explicitly not fixed retry; serialized writer operational precondition/inprocess guard, no distributed exclusivity claim. User B permits explicitly enumerated terminal evidence exclusions with durable dispositions after entire bounded population classification; uninspected/overflow/ambiguous/technical/judge-incomplete/cancel-before-write windows NEVER complete. Exact exclusion/shortfall/empty/ACK rules and marker protocol2.1.0 in CR015 D4; no failed-quality→processing-failure confusion.
- **FR-N10**: NEW business logic in agents/system-agent/tools_sre_quality.py replaces old motor. Physically delete log_eval.py/command/ETL/configuration/profile/manifest/builders/policies/parsers/wrappers and exclusive tests per retirement map; no renamed800line engine/dead parallel copy/fallback. Reuse only active stats/obs/persistence/Env/probe, clean imports. Adapt functional coverage; do not keep facade-identity assertions/skip failures to claim green. Preserve unrelated dirty/untracked/ignored files; reconcile dirty targets.json before deletion.
- **FR-N11** *(amended by CR015; gate approved2026-11-09 «si lo apruebo»)*: Preserve existing command/query/generic invoke/poll/TaskB resume. Three exclusive forms: task_ids; typed eval_targets+historical_window={from,to,sample}; typed eval_targets+top-level sample for target delta (no caller window). No implicitALL/defaultN; trigger metadata is not selection or authority. Malformed/conflicting/evaluator-config overrides fail before judges; caller identity/role/scope never authorize/filter sources. Delta intent does not authenticate caller: server builds scope/windows/commit decision under existing execution boundary. Explicit-ID failures remain item errors; target-search terminal evidence exclusions are durable dispositions/counts, not fake selected-source errors. Ambiguity/technical/judge failures are errors. Valid groups/independent commits preserved under partial batch; truthful ACK/uncertain-write flags per CR015/C08. No API/CLI/Quality implementation/new flags/endpoints/scheduler/service. Existing CLI --task-id remains exclusively TaskB resume; source-ID CLI flags still deferred.
- **FR-N12**: Tests first, offline synthetic/fake SDK judges/in-memory DB only until separately authorized. Preserve source authorization/security/observability/statistical/history coverage when old tests retire. No installs/upgrades/real provider/DB/artifact access, services/cron/deploy, commits/push/PR/ADO granted by local implementation approval. Frontend/runner unchanged; CR-013 paused and must be re-planned against new seams before future activation.

**Acceptance SC-N01** *(amended by CR015; gate approved2026-11-09 «si lo apruebo»)*: Guarded offline tests exercise all THREE real command selectors, target→marker→per-subject concrete window→same SDK jobs→ACK→nextcut; 7d rolling-bootstrap behavior, strict scope/type/legacy blocks and B disposition/cursor truth table. Prove N-evidence selection/shortfall/global caps/streaming retention, alias/homonym/effective-ID handling, no unsupported session/root join, no scoring-driven replacement, fixed config/no replay. SDK multi-invocation helper coverage never substitutes for producer binding. Current API contract unchanged; actual outcomes recorded, no source-only/runtime extrapolation.

**Acceptance SC-N02**: Offline real bridge+fake SDK fixtures prove tokens forwarded once before final, same context/sink, durable progress/error/heartbeat/cancel/drain/latch even swallowed errors, DB ownership/timing and truthful persist/checkpoint flags.

**Acceptance SC-N03**: Old motor paths/exports/imports absent per exact map; active helper/statistics/typed v4 readers and public C01 allow-list remain covered; no hidden legacy fallback, discarded dirty user work or historical-data purge. Packaging JSON/monorepo resolution checked if tooling permits; missing tooling reported, not installed or claimed passed.

**Acceptance SC-N04** *(CR016 approved2026-11-10; no functional contract change)*: Demonstrate genuine A–E simplification from changes/CR-016.md, not moving/minifying files or using green/deletion counts as proof. One strict native typed config path plus compact SOAR invariants; one verified operation alias snapshot/prepared bounds/correlation key while both evidence snapshots stillchecked; one eligibility→disposition/selected-case flow without pseudo unavailable metricjobs; one native-unit reduction and tracker-backed ACK projection; replace dormant resolver rather than wrap it. Guarded negative/parity/call-count/retention tests preserve all CR015 criteria and FIX232 protections. Publish replayable comparable production module/physical/NB/AST/disclosed decisionproxy inventory and exact function/representation/query/loop removals, separate feature-complete delta cost from unchanged-core reduction; no unproved latency/RAM/LOCpromise. Every proposed duplicate eliminated OR explicit necessary-retention evidence reviewed; if not feasible, stop fordesignreview rather than weaken protections. New T139/T140 plus internal amendments T136–T138 approved; no implementation until user-required recovery readiness established. All new/modified Python modules/functions/classes/nonobvious blocks (including tests/helpers) require meaningful code-level documentation of intent/contracts/invariants and limits, not mechanical line comments or secret/business examples. T139precheck/T140doc audit; documentation size not simplification regression. No claim exact prior dirty/runtime state restored from Git alone.

**Scope/risk clarification for final delta review:** C01/quality.view remains current global authenticated metadata-read contract, not owner-filtered quality history. Curated-manifest bound cited in original C1 no longer limits newly evaluated dynamic subjects; target names/case IDs may therefore be exposed under SAME current allow-list. User final service policy expressly permits evaluator reads across owners, not a new user-facing Task-view grant or owner isolation. Original-caller/source-owner hardening is deferred ISS017; no raw evidence expansion. targets.json incl local changes explicitly authorized; all other dirty protected.

## CR-013 — Opt-in private functional evaluation trace

> Gate1 scope/spec approved by user2026-11-04 («si lo apruebo»); Gate2 technical plan approved2026-11-04 («si apruebo»). Tasks/final delta gate remains pending; no implementation authorized.

*(Amended by CR-013.)* The approved S1–S7 requirements for future capture of actual public ADK inputs, effective judge requests/responses and complete public EvaluationResult, with source/projection and SOAR provenance, are authoritative in [TRACE-REQUIREMENTS-DRAFT.md](TRACE-REQUIREMENTS-DRAFT.md). This is an additive Agentics scope exception to the original API-oriented phase. First sink is operator-enabled private temporary files, default off; no new DB/API/UI or live model execution. Existing evaluator prompts/formulas/samples/checkpoints, operational tracking and v4/REST contracts stay unchanged. Technical configuration/storage/retention details in TRACE-PLAN-DRAFT.md were separately approved at Gate2 on2026-11-04, including the24h enabled-only cleanup/crash-off limitation.

## CR-017 — local startup reference only (APPROVED2026-11-10 «si apruebo»)

- **FR-O01 (amended by CR-017, gate APPROVED2026-11-10)**: The DEV-only SystemDev pilot may admit the separately reviewed local-content runner profile `soarplus-runner-0.1.2-local-content-2026-11-10-v1` ONLY through its fixed USER-approved manifest digest and fail-closed payload/cache/resource/path/distribution checks, never a fabricated096VCSlabel/version-only/None bypass. Referencechecks precede runtimeprobe/agent/runnerimports and safeoriginchecks precedeserving. CR017completedrecoverypreserved104legacyfiles and270installeddistributions/content unchanged. CR018baselineexception APPROVED2026-11-10/user«si apruebo», scopedimplementationonly:103OTHERlegacyfilesremainbyte/mode exactf42plusONEexplicitauthorizedtargets.jsongast-agent/configversiondelta/newhash. Old236/stash/252proofsremainimmutablehistorical104baseline;270installed/runtimeattestation/pilot/helper unchanged. Private operational C09, no C01–C08 functional/API/evaluation change. Exact candidate `changes/CR-017-runtime-reference.candidate.json` rawSHA256df2f603688cb562dd13d03047ce8b1d21cdd7c22942132fb4b38d76c835ff00b; honestnoVCSclaim, limitedcomponentnotwholehostattestation. Fullboundaries/tests/limits in changes/CR-017.md.
- **SC-O01 (amended by CR-017, gate APPROVED2026-11-10)**: Actual offline synthetic regressions prove an exactapprovedfixture passes and modified/missing/extra/cache/path/metadata/unknownprofile/provenance fixtures reject withoutvalues/URLs/privatebodies. SeparatelyauthorizedONEstartup must show actual8080PID/listener/publiccard+postimportorigin proof and unchanged3000/8000; no successifblocked. Neither stage proves legacyfunctional/provider/DBscoringcompatibility. ISS027staticartifactnote risk disclosed anddeferred to laterguardedfunctionalvalidation. No actualevaluation/modelcall authorized.

## CR-018 — gast-agent legacy configuration extension (APPROVED2026-11-10 user «si apruebo»)

- **FR-O02 (amended by CR-018, gate APPROVED2026-11-10):** Add exactly`gast-agent` asenabled`agent`/existing`generic`profileinlegacytargets.json, manifest2.6.0→2.7.0/new19total18enabled/preserveall18oldentries/content. No newprofile/override/metrics/model/judge/criteria/min_sample/alias/allowall/hotreload/API/runner changes. EnabledGastalsojoinsfuturedefaultALL-enabledrequestswhen`eval_targets`omitted; nojob/cron/evalstartedhere. Sourceidentity/exceptionlimits/proposednoteinchanges/CR-018.md. OnlytargetfilebaselineexceptionfromFR-O01,notgenerallegacycodepermission/nativeCRresumption.
- **SC-O02 (amended by CR-018, gate APPROVED2026-11-10):** Actualstdlibofflineold-missing-Gastred→newconfigadmission/uniqueentry/defaultallmembership+18oldpreserved/version/counts/realASTloader-selectorfixturevalidation, unknown/duplicates/typedobjects/logicalaliasstillreject. NoSDK/eval/DB/models. Afteracceptedconfigactualown-AgenticsnewONLY8080restartgate+separateT146ONEgracefulstop/start/card/origins/103baseline+targethash/current270/frontAPIprotectionproof; USERrelaunchesactualevalafterreadiness. No functionalGast/evidence/cost/accounting/persistenceclaimfromentry/card.

## Amendments

- **CR-018 (APPROVED2026-11-10 «si apruebo»; results/2026-11-10-user-cr018-approval.md)** — userrequestsGastaddition,253confirmsmissingtarget/individualidentity/genericconvention butgenericTaskBValueErrornotuniquelytraced/costunknown. ProposedFR-O02/SC-O02/T145-T146 andFR-O01preservationexception103+authorizedtargetfile; oldclause104unchanged retainedforcompletedCR017history, no rewriteoldproofs. C01–C09functionalshapesunchanged; schema/profile/runtime/SDKunmodified. Exactdelta changes/CR-018.md nowapproved; NEWCHANGE254/T145configofflineonly, actualT146restartstillrequiresacceptedT145/actualown-Agenticsnewgate/separateassignment. USERrelaunchesafterreadinessnotice, no teamauto-eval.

- **CR-017 (APPROVED2026-11-10 user «si apruebo»)** — userselectedA/currentruntime preservation and now exactmanifest/policy/edit/offlinefixture+stagedstartupdelta approved; actualT143onlythenacceptedresults/own-Agenticsnewstartgate/separateT144. Earlier localpilot admitted onlyversion012+VCS096; proposed FR-O01/SC-O01/C09/T143/T144 admit ONLY reviewedexactlocalprofile withnoVCSclaim, keepingfailclosed/runtimeunchanged. No nativeengine restart/contract/sourceFK/SDK edit/eval permission. See changes/CR-017.md; handoff/historynotregenerated.

- **CR016 (approved2026-11-10 with Python-comment/recovery-readiness conditions)** — proposed SC-N04/internal plan requirement makes minimality/removal evidence explicit; prior plan required oneengine/streaming but not A–E elimination/counter proof. Functional FR-N01–N12/C01–C08 unchanged. NewT139/T140 and internaldesignnotes T136–T138, no renumbering/featuresretirement/runnerFK/newstore. CR015 approval retained,233supersededbeforeACK/no work; source-only235recoveryaudit beforefuture236. User demands commentedPython and explicit prior-code recovery/no nativecommits; no restore/commit/runtime permission. Actualinventory reduction doesnot prove minimal host or complete delta.

- **CR015 (2026-11-09 final gate APPROVED «si lo apruebo»)** — FR-N01 previously two forms (IDs OR typed target+UTC period/N); proposed adds explicit target_delta. FR-N09 previously prohibited committing any incomplete/error window without terminal-disposition semantics; proposed B allows only named evidence exclusions and preserves strict blocks. FR-N11 previously treated source unavailability uniformly as safe item error; proposed distinguishes explicit-ID error vs unselected eligibility exclusion. SC-N01 previously said both selectors and synthetic multi-invocation coverage; proposed requires real three-form lifecycle plus supported producer attribution. Exact before/after/risks/technical policy/tasks T136–T138: changes/CR-015.md. No prior IDs/approved facts erased. API/Quality unchanged by user; N eligible/targetdelta/B plus complete technical delta now APPROVED2026-11-09, only scoped local Agentics/offline assignments. No runtime/delivery or acceptance implied.

- **CR-014 (2026-11-05, reviewed scope/technical plan accepted; tasks/final delta pending)** — original scope excluded producer except cleanup; now replaces it natively and retires old code/tests. FR-003 previously required all orchestrators selectable through persisted profile; profile-null native runs are not falsely classified. FR-005 profile/version now explicitly nullable. Old fact tables/producer paths and prior completed tasks remain historical evidence, not current dependency requirements. C01 fields/read permissions unchanged; curated-target risk bound no longer holds. Retirement and valid-feature preservation per CR-014 map.

- **CR-013 (2026-11-04, SCOPE AND PLAN APPROVED; tasks/delta pending)** — original phase scope excluded evaluator changes except cleanup; adds only the private opt-in observation capability referenced above. No prior REST/exposure requirement superseded. Details: changes/CR-013.md.

- **CR-006 Batch A (2026-10-26, APPROVED)** — narrow Agentics scope exception above; no change
  to previous API/Frontend functional requirements or persisted schema.

- **2026-10-15 (pre-CR protocol)**: C2 withdrawn; FR-011, SC-004, US4 scenario 3 withdrawn (see header note).
- **CR-004 (2026-10-22, APPROVED)** — replaces the closed status enum
  with forward-compatible `string|null`: known/future writer strings preserved, legacy-only null,
  and `invalid_status` for malformed non-string metadata. Previous FR-007 allowed only five non-null
  statuses; previous US1 scenario 2 wrongly assumed judge-unavailable runs were excluded. CR-001's
  scored-point predicate admits them, so status metadata cannot make the whole response fail.

- **CR-001 (2026-10-19, status DRAFT, delta gate pending)** — previous wording preserved here:
  - FR-001: "three capabilities: a catalog…, a paginated history per target, and the detail of one evaluation".
  - FR-002: "A target MUST be identified in the contract by the pair (target_type, target)…" (no type-less history route, no 409 guard).
  - FR-004: "only valid series points: schema version 4, offline-log mode, committed measurement window, and not a rescore nor a historical-persistence validation".
  - FR-005: "…with explicit absence when not scored…".
  - SC-001: "…can retrieve its complete valid history by following pages…".
  - US2: paginated history; scenario 1 (page size / next page), scenario 2 (explicit metric absence).
- **CR-002 (2026-10-19)** — previous wording preserved here:
  - FR-007: "…limited to the evaluator's states: measured, low sample, no activity, no eligible
    cases, evidence incomplete. It MUST NOT require parsing free text." (status could not be null).
