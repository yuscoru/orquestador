# Runtime cleanup study — one historical DOCX evaluation

## Scope and evidence

Read-only review by Agentics, HEAD3858b4018949127d6a979bc2115c6b6be4756363, feature branch. Existing dirty general files preserved, evaluator/SystemAgent unchanged. No further evaluations, restarts, instrumentation changes or DB writes. One authorized POST total; budget exhausted. PID72735 untouched.

Evaluation task d95741b0-1b9a-4178-b72f-b01998e76dcc, run b8bc5c118c014ed38fe6cdb0a0fc161a. Trace /tmp/sre-trace-696-46/reports/trace-4336d5b984054ab6a5c96e295e78c417.json root0600,545300bytes. Source paths in tables relative to /root/soarplus-agentics/tools/sre-response-quality.

## Independently verified persistence/accounting

Narrow indexed metadata projections confirmed schema4/offline_log record, DOCX agent target, generic2.8.0+docx-trace.1, scheduled, window(2026-10-26T08:59:59.999999Z,2026-10-26T10:00:00.000000Z],sample1/n1,measured/sample_sufficient. Quality1.0,hallucinations1.0. historical_persistence1.0.0/excluded_from_monitoringtrue, checkpoint_committedfalse.

Tracking/account/task IDs agree, taskcompleted/usage_recordedtrue. accounting.path=adk_events;5LLM calls started/finished,0failed/without_usage;2case-metric calls completed.44tracking events unique sequences1..44,5distinct callIDs,5usage rows/5finished rows. Sum tracking usage equals5task token_usage_details rows: input48697,output19575,total68272,cached21008,reasoning8922. Cached/reasoning are subsets, not additions. No exact duplicate numeric/timestamp task rows or observed cross-run contamination. This verifies observed usage propagation, not provider billing or all future dedup. Coverage partial_adk_responses; hourly usage_metrics bucket not independently queried.

Current normal DOCX cursor run3013cb399a1d4978982ec3eed503073f,to2026-10-21T10:10:38.683966Z; reviewed run excluded. No retained before snapshot in transport/trace, so no independent before/after comparison possible. Source/runtime lines for historical readback/cursor equality were executed and task measured, consistent with successful checks, not substitute for independent snapshot evidence.

## Trace integrity / limits

Completed, coverage_complete within defined bridge scope,2206unique metadata keys below50k cap,65494counted events,27276line hits; no truncation/deadline/callback failure reported. Exactly1request token851e5a0a8a8d44238c7d34895b835eb0 and one nonnull runID matching persisted run. Null runIDs cover pre/post-tracker work.18callbacks without selected context ignored.15modules imported during request; preloaded modules tracked separately.

Captures bridge producer/evaluation/usage drainage/final forwarding/cleanup; excludes API routing, dispatcher prefix before bridge and runner consumption after yield. SystemAgent._run_async_impl one resume but zero body lines: not full dispatch coverage. Python line events not branch coverage/C internals/provider retry transport. Instrumented timings have unknown overhead. Minor monitor caveat: completed reason alone does not prove every cleanup operation; cleanup failure fallback reason may not overwrite earlier reason. No cleanup modification performed.

## Exhaustive39 production Python modules

20 functionally executed,5 imported-only/conditional not taken,14 not imported.41test files excluded. Functions counted are authored functions/methods, not class bodies/lambdas/genexpr. Unique lines may include initialization.

| Functionally executed module | Functions observed | Unique lines |
|---|---:|---:|
| adk_scoring.py |14|136|
| argument_evidence.py |3|49|
| construction_trace.py |7|105|
| eval_environment.py |2|25|
| eval_timing.py |10|60|
| eval_tracking.py |12|192|
| evidence_catalog.py |4|51|
| evidence_projection.py |5|151|
| extract_evalset_from_mongo.py |10|71|
| judge_diagnostics.py |5|58|
| judge_policy.py |2|27|
| log_eval.py |15|436|
| output_evidence.py |6|44|
| sre_eval/agent_eval_result.py |2|12|
| sre_eval/evidence.py |3|54|
| sre_eval/profiles.py |5|26|
| sre_eval/writer.py |4|10|
| sre_usage_events.py |3|27|
| target_history.py |2|15|
| window_stats.py |6|110|

Imported-only/conditional:
- check_eval_runtime.py: loaded preflight, no request functions/lines.
- sre_eval/__init__.py: preloaded reexports, no request lines/functions.
- sre_eval/fingerprint.py: preloaded reexport, no functional calls.
- native_evidence.py:25initialization lines, no recover_native_task call.
- historical_recovery.py:12initialization lines, no _author/recover_orphan_result call.

Not imported/executed:
`__init__.py`(folder root),`artifact_inspection.py`,`e2e_evidence_audit.py`,`gate.py`,`launch_eval.py`,`pilot_docx_artifacts.py`,`rank_targets.py`,`reexecution_reference.py`,`report_eval_results.py`,`rescore_eval.py`,`session_context.py`,`target_fingerprint.py`,`track_eval.py`,`validate_dimension_controls.py`.

These include manual CLIs, diagnostics and tested references, not confirmed dead files. check_eval_runtime differs from prior static request classification because process preflight loaded it, not because request called it.

## Specific sre_eval subpackage (6files)

Four functional modules: agent_eval_result (fingerprint_components_for/canonical validator), evidence(infer/correlate/sanitize), profiles(load/load_for_target/merge/judge_for/threshold validator), writer(init/canonical conversion/ensure_indexes/upsert). Two imported only: __init__,fingerprint. Fingerprint result model remains actively validated in agent_eval_result; removing persisted schema would be incorrect.

## Concrete cleanup candidates and preservation requirements

- log_eval.py652-676 last_window_end/assert_disjoint: unexecuted, committed refs definition/tests518-545; strong legacy deprecation candidate, external manual/notebook use not exhausted.
- target_fingerprint legacy builder/gate/significant_change(window_stats214-228): outside run, tested deferred comparability/reference behavior. Decide T100/public compatibility before removal.
- adk_scoring.extract_tool_records50-90 /extract_evalset tool_calls_from_task188-217: unexecuted but grounding tests and historical scripts use them; isolate legacy adapters only after compatibility decision.
- target_history.delta_window23-40: MUST KEEP, absent because test historical, used in normal delta. distinct_measured_cases43-60 used by reports/tests.
- native recovery/historical _author: MUST KEEP conditional evidence fallback, not exercised because evidence complete.
- writer factories/legacy helpers, profiles.enforced_thresholds, evidence.semantic_request_outline/safe_input_for_call: public/tested/other-path consumers; absence not removal proof.
- evidence_catalog._identifier/_outline: other argument shapes/targets use them.
- config error construction, rotating file logging, delegation/cursor adapters: error/optional paths, not dead.
- JSON hallucination fallback, bullet tolerant parser, DOCX construction audit, provenance and credential redaction WERE exercised; do not remove as historical glue.

Descriptive source-bytecode universe: tools1696/4328line hits(~39.2%),120/236authored functions; sre_eval102/500lines(~20.4%),14/32functions. Not coverage.py branch coverage/requirements score; denominator includes declarations/preloaded initialization/CLIs/errors and entry lines not always emitted. Does NOT imply remaining code disposable. Whole41path allowlist1906/4909lines(~38.8%),128authored funcs, separate24genexpr/7classbody/2lambda/15module-init units.

## Recommended cleanup stages, not authorized implementation

1. Previously verified3unused imports plus current stale comments/architecture map, with offline tests. No safe-delete whole files established.
2. Formal legacy deprecation decision and repository/manual/API/infra caller inventory for window helpers/fingerprint/gate/reexecution adapters; preserve aliases until consumers resolved.
3. Separate runtime core, CLI tools, diagnostic/reference areas with compatible wrappers; reduce eager package imports and extract common helpers.
4. Split log_eval behind stable interfaces and tests; preserve v4 schema,10canonical indexes, fail-closed behavior, historical/delta separation and adk_events async lifecycle.

Require synthetic delta/recovery/error/cancel/other-target coverage before deleting branches; no automatic paid evaluations. No code deletion/refactor authorized by this study. Raw trace stays private/tmp; this sanitized findings document is durable orchestration evidence.
