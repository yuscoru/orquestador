# Exact received ANSWER234 — source-only complexity review

```text
[ANSWER id=696-agentics-234]
mode: ANALYZE ONLY — source review completed;233 remains HELD, no ACK/baseline/projection/implementation.

## Verdict / proposed triage

**There IS substantial removal of custom production layers across the whole path; there is NOT yet a convincingly minimal host.** My earlier local answer comparing844vs841 was incomplete as a whole-system assessment. The converse “83 deletions/144 green means simple” would also be wrong. Current host concentrates MORE decision structure than the old facade+two drivers together, while removing large ETL/policy/config helper families. Also current implementation is functionally incomplete versus approved CR015: missing real delta/N-eligible/B must NOT be counted as simplification. Recommend triageISS021 as a design/minimality concern with concrete within-scope cleanup candidates, not zero change needed and not proof of a copied identical motor solely from LOC.

Provenance: Agentics HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, feature/696-sre-response-quality, dirty accepted232 worktree incl untracked code/tests; current host SHA522ec98d0ce2cd75658f937404b090b6914e875a7605cff325ec82be07aee4d8 unchanged. Old source from git show HEAD; current source explicitly allowed by ASK. Installed SDK SOURCE /tmp ADK1.27.5 verified METADATA, not deployed equivalence. Read full ASK/ISS021/reported concern, current host/helpers, old actual chain and approved CR015/plan context. No product imports/tests/env/private captures/clients/models/network/packages/services/writes/files/branch/commit; only git/read and isolated stdlib in-memory AST/source counts. No new performance/green/runtime claim.

## 1. Comparable production-code inventory (not tests/docs/delete counts)

Method: seed old committed facade/current host; recursively follow Python Import/ImportFrom (including relative imports, package __init__ and function-local imports) ONLY inside this feature’s production modules. Exclude tests, docs, JSON/config data and external SDK/driver/runner libraries from BOTH sides. This is a reproducible **static production import-closure envelope**, not exact dynamic execution/call reachability: imported modules include dormant definitions/compat branches. No whole-runtime/performance reduction claimed from it. Old facade is46 physical lines (38nonblank), not another841.

Metrics: physical=splitlines; NB=nonblank lines not starting# (docstrings/multiline policy strings INCLUDED); AST statements=ast.stmt excluding bare Expr(str) docstrings; decision proxy=sum If/IfExp/For/AsyncFor/While/ExceptHandler + extra BoolOp operands(len(values)-1) +1 per comprehension generator + its if-filters. Not radon/McCabe; no standard cyclomatic claim. Count each module once; semicolon compression does NOT reduce AST counts.

|Production scope|modules|physical|NB|AST stmts|decision proxy|
|old root import closure|34|4938|4171|2229|1082|
|current root import closure|13|2073|1767|1271|616|
|difference|−21|−2865 (~58%)|−2404|−958 (~43%)|−466 (~43%)|

**Where those numbers come from (physical / AST / decisions):**
- OLD facade46 +command/__init__31 +log_eval841 +runner407 =1325/547/347.
- OLD configuration/{init,paths,profiles,targets,triggers}=228/109/23.
- OLD extraction/{init,argument_evidence,construction_trace,evidence_catalog,evidence_projection,history,mongo,native_evidence,output_evidence} +sre_eval/{init,evidence}=1521/776/463.
- OLD evaluation/{adk_scoring,judge_diagnostics,judge_policy}=629/198/85.
- OLD retained functional families (root/evaluation init,stats,env,obs,persistence)=1235/599/164.
- CURRENT host=844/643/444; SAME retained families, with accepted latch/timing/null-profile/logging changes=1229/628/172. They were not eliminated; total2073 includes them. Common-family physical sizes now: stats+evalinit255, obs594, persistence311, env68, rootinit1.

Thus **host844 is denser**, not simpler just because it absorbs old driver roles:643 AST statements vs547 across old entry/drivers,444 decisions vs347. _validate_config alone47source lines/51AST/50decisions; _safe_events53/56/37; _attribute38/32/37; _selected_cases70/70/36; _native_result25/10/34; main78/67/33. Comprehensions hide decisions, particularly25-line result adapter. Numbers do not establish feature parity or executed branch counts.

Unavailable from this review: exact executed-code volume, latency/peak RAM/model cost, branch coverage of real populations or before/after request parity. No runtime was run to infer them. Current closure includes dormant _delta_window155–179 (25lines/16AST/19decisions) and separate probe check_sre_quality_runtime396–413; neither is called by public command. Old closure likewise includes generic imported functions/branches, so cannot call every removed line an executed saving. JSON profiles/catalogs/policies/data not counted as Python LOC.

## 2. Concrete old/new path and ACTUAL removed work

Old committed path:
`SystemAgent facade → command.runner.run_sre_quality_eval/evaluate_target → manifest/profile+override → log_eval.measure/extract_window → Task.extensions/common-v1 OR legacy envelopes → EvidenceProjection/correlated evidence/catalog/argument+output+construction metadata → Execution(query,answer,tool_records,request_parts,...) → build_invocations + observed AppDetails → per-metric factories/policies/parsers → evaluate_invocations → CaseScore → stats → v4 → writer`.

Native recovery was a further roundtrip on incomplete extension data: `native_evidence.recover_native_task57–206` correlates session, converts Event call/result halves to JSON envelope strings, deep-copies Task, replaces history.extensions182–194; `log_eval291–299` then runs project_task_evidence AGAIN. Projection195–274 rebuilds correlated/events/tool records/capability/argument/publication metadata. `_score_executions527–561` builds one Invocation list and ANOTHER grounding Invocation list for hallucinations. Synthetic UUID/AppDetails builders in adk_scoring63–193 reassemble ADK structures.

Current path:
`provider selectors → effective Task/actual subject → native metadata index → attributed root → selected Event bodies → Event schema/pairs/safe aliases → official EvaluationGenerator.convert_events_to_eval_invocations → fresh registry evaluator(expectedNone) → native coverage+safe result adapter → SAME stats/v4 writer`.

**SDK evaluate_invocations was already used:** old log_eval414–456 constructs fresh evaluator, wraps SAME TrackedJudge and calls evaluate_invocations([invocation])454 (await coroutine456). Current core662–666 changes input/protocol/factory, NOT invention of native evaluation. Official converter SDK271–333 only groups SUPPLIED Events by invocation_id/builds Invocation; it does not fetch/select/attribute SOAR Tasks or implement C03/C08/cursors.

Actual eliminated responsibilities:
- Dual common-v1/legacy extension schemas, overlay Task recovery, re-projection and tool_record→synthetic ADK builders; no native→Task→ADK roundtrip, no fabricated observed-tool AppDetails/inventory prompt, no second grounding input builder.
- Per-target profile/override merging/dynamic metric/rubric/observation policy, replaced by one fixed native config.
- Custom prompt additions configure_hallucinations_policy197–209/configure_quality_policy213–223; fenced-JSON parser monkeypatch adk_scoring238–250; bullet/accent repair253–323; private evaluator diagnostic interception. Native parsing/prompts/score formulas now remain SDK-owned.
- Deterministic credential rubric overwrite log_eval623–630, short-answer/apology selection heuristics254–258, role/catalog/publication/construction policy synthesis. Privacy scrubbing REMAINS, but no longer pretends to be a quality rubric override.
- Old injection hooks eval_fn/fingerprint_fn/collection_fn, dryrun-vs-historical-persistence-validation/re-read mode matrix (runner75–257), facade exports and manifest startup configuration. Withheld/withdrawn modes are scope reduction, not all algorithm improvement.

**Work added/still costly:** native-only now always does index+full session reads, whereas old complete Task extension path might avoid native read altogether. Current checks source again, validates projected Events twice then safe Events; aliases currently cause repeated registry queries. New reliable all-unit coverage/privacy/log containment add legitimate checks. No evidence that every operation is faster/cheaper; new prompts/evidence and nullable AppDetails are not old request parity. Missing delta in current public command is a functional gap, NOT an eliminated responsibility to celebrate.

## 3. Current host responsibility map / necessity

Physical bands sum844 (including blanks/defs):
|Block|lines|reason / assessment|
|imports/constants/DTOs/UTC (1–87,312–338)|114|some scaffolding, not all evaluation policy|
|selectors/subject/window+effective aliases+cohort selection (88–181,424–461,543–614)|204|FR-N01/02/09/11; SDK has no equivalent SOAR selector; repeated resolution/dormant cursor branch are candidates|
|privacy/attribution/native read (182–311,462–542)|211|FR-N02/03/05; pair identities/signature aliasing/shape caps/snapshot/root ownership cannot just be removed|
|fixed-config/preflight/store (339–423)|85|FR-N04/12; substantial hand validation can be delegated, not ALL policy checks|
|native coverage/scoring (615–693)|79|FR-N06/07: native overall may ignore unavailable units; fresh evaluators/usage/fatal latch/cancel required|
|provenance/v4/public mapping (694–766)|73|FR-N08/C03/current C01; SDK result contains actuals, cannot dump wholesale|
|operation orchestration (767–844)|78|C07/C08: per-group UUID/partial results/ACK/client ownership/tracking|

Stats244, tracking366, timing95, usage bridge65, safe logger38, model186/writer86 are separate maintained production costs, not a secretly relocated scorer. SDK cannot replace SOAR persistence/accounting/source boundaries. Do NOT remove tracking, call/response matching, native all-unit gate, R7 measured rationale, caps or aliases to achieve LOC.

## 4. Genuine within-criteria simplification candidates (PROPOSALS, not enacted)

A. **Strict native config validation + only SOAR invariants.** Replace manual nested camel/snake field/duplicate checks339–385 with native typed criterion validation/alias handling, explicit extras rejection and a compact fixed-contract check (two metrics, actual route/samples/thresholds, final-only, nonempty unique rubric IDs/text, no custom/simulator). Important source limitation: EvalConfig permits generic criteria; BaseCriterion eval_metrics99–106 has extra=allow and scalar fields can coerce/default. JudgeModelOptions/Rubric inherit common.EvalBaseModel extra=forbid. Therefore “just EvalConfig.model_validate_json and trust it” is NOT equivalent. Candidate strict=True+model_extra checks needs offline negative regression proof before asserting parity. No SDK subclass/patch/custom judge. Benefit: stop maintaining a second parser for native model structure; no promise all50decisions removable. Keep one frozen operation config and R1 slot.

B. **Resolve once, carry small normalized metadata.** Current _selected_cases calls _canonical_subject at558,586,608; each unique registry resolution performs2queries. Cache one verified record/alias-set per operation and reuse both aliases, still reject cross-alias collisions/homonyms. Current _native_pipeline and _attribute each parse Task start/end, called index+full:8UTC parses/source plus two history/final traversals; window boundaries are reparsed inside candidate/failed loops. Prepare bounds/correlation key once; reuse on BOTH snapshots, not skip rechecking returned evidence. Benefit: actual removed queries/parsing/parallel representations, not file movement. Tests: identical alias/collision outputs, multipart/final/root ambiguity, changing snapshot blocks; define operation-snapshot registry behavior rather than assume deployment stability.

C. **One source eligibility→disposition/eligibleCase→measurement flow, not two “unavailable metric jobs”.** Current _native_case returns NativeCase(issue), _score_cases650–659 schedules both metrics to manufacture unavailable tuples, later converts those back to CaseScore/error. With CR015 use ONE code→D4 disposition classifier at source boundary: terminal audit or blocking error, no judge job; only eligible native cases reach evaluator. Explicit IDs remain exact safe item errors, never replacements/0. Historical and delta use SAME reader/firstN eligible order, differing only whether remaining candidates must be classified for commit. Replace current rows→unique→cases→groups→sample materialization with bounded per-target source iterator/selected workers; release actuals after two metrics, keep safe scalar summaries. This removes intermediate state/branches and redundant source-error encoding WHILE satisfying approved N/B/retention. New literal disposition policy is unavoidable but should live in ONE mapping, not exceptions scattered over modes.

D. **One result/ACK projection, one scan of native units.** _native_result currently re-traverses units/rubrics for complete/available/statuses/explanation; combine the scan while retaining every rule/R7/SDK number exactly. _document/public row/status/flags currently repeat sufficiency/reason/pass calculations and persisted flags in tracker+row+exception branch. Derive scalar measurement/status once; use existing tracker as ACK authority and project command success/error from document+actual flags once. Do NOT delete necessary v4/API projections or infer rollback after late log failure. Benefit is fewer mutable sources of truth/loops, not a magic reduced schema. Tests: unit-null/mismatch/NOT_EVALUATED, thresholds, R1/R7, partial writes, cancellation, late-log error.

E. **Replace dormant placeholder, don’t wrap it.** _delta_window155–179 is not wired; legacy_compatible boolean is no verification. CR015 must REPLACE this with one actual scope/protocol/policy resolver and three-form intent normalization, not add another resolver/engine around it. No fake positive legacy migration; explicit legacy_checkpoint_unverified when proof unavailable is approved. _open_store(cfg) has unused cfg argument: trivial cleanup, not meaningful simplification proof. Separate preflight remains a real required probe, not “dead evaluation mode”.

Do NOT simplify by SessionService.get_session/raw whole-session export, [0]/last-root selection, assuming universal1root, dropping extras checks wholesale, SDK parser fixes, rounding, synthetic AppDetails, disabling progress or moving400lines to other files. Data projection and egress scrub defend different boundaries; apparent repeated Event rebuilding needs equivalence/privacy proof before changing. Keeping explicit allowlists may be preferable to another generic projection framework.

## 5. Minimum responsible CR015 path / forecast / gate

Proposed review shape (not architecture enacted):
`normalize three intents → canonical metadata plan + per-target concrete window → ONE bounded candidate iterator → ONE native eligibility/safe converter → disposition OR selected Task → two fresh SDK metric jobs → native coverage/CaseScore → stats + one canonical doc/ACK → result projection`.
Delta adds full-classification completion predicate/internal audit/marker; historical may stop atN; IDs exact. Same contexts/sink/fatal latch/concurrency/ACK semantics around all paths. In-process target guard and server cutoff/scope are operational control, not new judge policy.

**CR015 WILL add custom control decisions** for real delta, rolling bootstrap, scope/legacy blocks, B terminal-vs-blocking classes, global budget/shortfall and serialization. Those are approved SOAR semantics absent from SDK. A smaller host than844 is a candidate outcome after A–E, not a source-proved promise; cannot honestly guarantee an arbitrary LOC target. Streaming should replace current cohort staging, not be bolted on as a second pipeline, or complexity will grow materially.

Recommend keep233 held until own-session user review accepts this minimum responsibility map and concrete deletion/unification plan, with tests linked to each removed representation/control. Release/adjust233 only after that reconciliation; no implicit criterion relaxation/new files. Verification should include call/representation/query counts and max retained payload assertions, not only totalLOC or green144. Retain before/after AST inventory across WHOLE production scope; assess feature-complete CR015 separately from currently missing functions.

**OPTIONAL explicit scope change, NOT authorized:** durable trusted producer Task↔native root binding/sealed capture in runner/storage would remove much heuristic correlation and could eliminate the metadata-index lookup for newly captured Tasks. Needs runner owner/contract/producer writes/schema/capture+historical-migration decisions and another gate; no fabricated state/metadata stamp or blind backfill. Historical Tasks still lack FK and remain heuristic/unavailable. FK alone does not remove privacy, completion/snapshot/final-output checks, selectors/cursors/stats/C03/C08; cannot promise one DB read without capture-completeness proof. A much tinier “SDK-only” operation would otherwise require retiring approved SOAR features, which is an explicit product scope change—not an optimization permitted here.

Source facts/triage proposal only. No new tests/imports/env/data/writes/commits; accepted FIX232 unchanged; CR015 approval remains recorded and233 NOT started.
```
