# Evaluación en el portal existente — síntesis de API102/frontend101

2026-11-04. Architecture discussion only, not approved feature/spec/plan/tasks. CR-013 remains paused before Gate3. All facts from committed-code analysts; no dynamic validation/model/DB/service/code changes.

## Verified bases

- API97d806a: `results/2026-11-04-api-102-eval-ui-backend-gap.md`.
- Frontend73f8812: `results/2026-11-04-frontend-101-eval-ui-gap.md`.
- Agenticsf42d5f1: existing ETL/scoring/automatic-eval feasibility in results201–207.

## Correct architecture interpretation

Use existing portal + FastAPI + Agentics ADK engine. No separate ADK Web required and no evidence that its SPA is a drop-in component. Adding equivalent eval functionality to our frontend is feasible; SDK evaluator interfaces and Web application are not the same integration surface.

## Reconcile frontend/backend inventory

Frontend currently consumes only Quality catalog/history/metric descriptors, with graph/table in drawer. API ALREADY exposes evaluation detail R3 and paginated cases R4. Therefore their absence in UI is a frontend integration gap, not absent backend endpoints. Those APIs expose scores/rubric IDs/availability flags, NOT literal judge rationales/prompts/full ADK result/evidence. Such content requires new authorized/redacted read semantics; do not bypass allowlist via generic task/log APIs.

## Increment options (not approved scope)

| Option | Reuse | Additional work / limitation |
|---|---|---|
| A Read-only evaluation inspector | Existing Quality detail/cases + profile/version/model fields; current drawer/UI patterns. | Frontend detail/case clients and presentation; only currently exposed fields. Does not yield full judge explanations/prompts. |
| B Evaluate a historical execution on demand | Monitoring UUID/task selection/inspector; generic SystemAgent command transport/task polling; existing historical ADK scoring. | Explicit validated source-task selection/eligibility/ownership/non-rerun contract, source↔evaluator task↔eval IDs, safe run status and permissions, rationale exposure if desired. Could reuse transport but cannot promise semantics from arbitrary passthrough. |
| C Manage profiles/automation/datasets | Existing React forms/gates, engine profiles, generic invocation. | No existing CRUD/workbench/automatic-eval configuration backend; needs versioned contracts/jobs/budgets. Datasets with new inference differ from historical scoring and can have real effects. Not a frontend toggle alone. |

## Minimum coherent UX proposed for discussion

Keep Quality as aggregate history. Add evaluation inspection by eval_run_id; optionally contextual Evaluar esta ejecución from Monitoring/SearchID creating a separate evaluator job without reinvoking target. UI reads server evidence/results; browser does not reconstruct graph/simple evidence or fabricate scores. Follow evaluator task independently from source task; distinguish evaluator completed vs persisted vs scored vs failed/no_activity.

API Quality filter only shows v4 offline_log rows with both headline metrics numeric: not a jobs/progress ledger, excludes some unscored outcomes. Existing task polling can be reused if acceptance/result shape is explicitly defined. Viewer capability quality.view is not executor capability system_agent.sre_quality_eval and does not automatically grant evidence access; JWT Quality vs X-Api-Key Monitoring transports must be handled coherently without broadening rights.

## Limits / next decision

- Literal judge prompts, every sample/segmenter/validator response and full ADK result are not all stored in existing histories. UI cannot recreate them. CR-013 optional capture remains a distinct paused capability and private file sink, not automatically a public portal backend.
- Automatic evaluation, if requested, must execute in backend even with browser closed; no flag inspected activates universal per-call eval today. Runner supports reused task IDs; raw snapshot polling cannot prove every invocation.
- Choose desired scope (read inspector, manual historical evaluation, automation/config, or evalsets) with user before spec/implementation. No gates approved for any new UI increment, no workers assigned IMPLEMENT and no ADO/commit/delivery action authorized.
