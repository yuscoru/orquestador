# Draft — traza funcional de ADK y jueces

Requested by user: 2026-11-04. Status: PLAN / scope S1–S7 and technical plan approved; tasks/final delta not yet approved. Latest user clarification supersedes historical recovery as next action: add opt-in capture capability for future evaluations, temporary files acceptable. Do not request/access DB to recover older traces for this work. Related intake: ISS-010; architecture discussion `results/2026-11-04-delegation-adk-representation.md`.

## User request

Tener una traza de todo lo que llega a ADK y al juez, incluidas políticas custom y por defecto, y de la respuesta completa de la evaluación ADK.

## Minimal capability — approved scope

User clarification: «tener la posibilidad de persistir o al menos sacar temporalmente a archivos la entrada a ADK, todo lo que le llega a ADK, saber exactamente qué prompt le llega al juez y tener también EvaluationResult completa».

> Gate 1 (scope/specification): approved by user on 2026-11-04 — «si lo apruebo», responding to the explicit S1–S7 scope approval request. This approval does not authorize implementation, model execution, deployment, commits, push or ADO. Gate 2 (technical plan) approved on 2026-11-04 («si apruebo»), including the retention limitation; Gate 3 (tasks/final delta) remains pending.

Traceability aliases only (no requirement change): S1–S7 map one-to-one to FR-TRACE-001–FR-TRACE-007, respectively; tests/product projections reference these IDs to meet repository constitution. Acceptance is defined by each S requirement and its mapped tasks.

- **S1 / On-demand files:** add an explicitly enabled capture mode, off by default, scoped to selected targets/cases. First implementation is a temporary private local file bundle outside repositories, not a new DB collection/API/UI or cloud storage service. Destination is operator-configured, not an arbitrary client-supplied path.
- **S2 / ADK input:** capture the actual arguments/Invocation passed to each evaluator immediately before `evaluate_invocations`; all functional parts, roles, events, calls/responses, declarations/instructions/rubrics, expected=None, empty/null values. Capture quality and hallucinations inputs independently. Source/projection lineage, filters, transformations and coverage remain sidecars as requested earlier; this is not a dump of arbitrary task/session state.
- **S3 / Judge calls:** capture effective logical model requests at the actual call boundary, not a later template reconstruction: system instruction/messages/roles/parts and permitted model/generation config, plus all public responses actually consumed. Include quality samples and hallucinations segmentation AND validation, linked to parsing/labels/votes. Capture stock/custom/composed policies and defaults with versions/provenance. If LiteLLM transforms roles/messages before the provider client, identify that boundary explicitly: observe the sanitized transformed public request as well where safely supported or mark it unobserved, never call pre-adapter input an exact provider wire payload.
- **S4 / ADK result:** serialize the entire public EvaluationResult returned by each evaluator immediately on return, before selecting `[0]` or mapping to CaseScore/v4. Include all overall/per_invocation scores/statuses/rubrics/rationales, actual/expected invocations, null/NOT_EVALUATED. Public nested inputs may be materialized through lossless refs to captured sanitized objects. Failure before return is recorded as failure, not an invented result.
- **S5 / Traceability:** link everything by run/task/case/metric/call/sample/stage; manifest states versions, observed usage by call, redactions, missing/skipped data, closure/completeness and expiry. Keep SOAR post-processing/overrides separately identified so they cannot be mistaken for native ADK scores.
- **S6 / Safety:** exclude credentials/auth channels, private reasoning/signatures; redact/pseudonymize sensitive functional content and mark those changes. Protected access, bounded size and finite retention (concrete values in plan). No sensitive content in stdout/general agent_logs/v4/Git. No indiscriminate model_dump of SDK clients/config extras.
- **S7 / Noninterference:** tracing does not alter prompts, formulas, samples, model calls, streaming consumption, usage accounting, task selection, result contract or checkpoint. A trace sink failure marks trace incomplete rather than changing evaluation outcome. Test enabled vs disabled with synthetic judges/no network, including concurrency/cancellation, errors/nulls and credential canaries. No SDK upgrade, unrelated refactor, existing defect correction or live evaluation bundled into this increment.

Illustrative early layout (non-normative; approved concrete configuration/layout in TRACE-PLAN-DRAFT.md supersedes these example names):

```text
<private-trace-root>/<run>/<case>/<metric>/
  adk-input.json
  policies-and-config.json
  calls/<call>/request.json
  calls/<call>/public-responses.jsonl
  parsing-and-votes.jsonl
  adk-evaluation-result.json
<private-trace-root>/<run>/
  source-projection.jsonl
  soar-transformations.jsonl
  manifest.json
```

This scope replaces DB recovery as the next proposed action. It does not authorize instrumentation, production restarts or model execution; after scope approval, prepare concrete plan/tasks (or existing-feature CR delta as required) and obtain remaining gates before assigning IMPLEMENT.

## Verified current gap

`tools/sre-response-quality/sre_quality/observability/eval_tracking.py:1-4,245-258` explicitly excludes request/response content; TrackedJudge observes usage/logical calls only. `evaluation/adk_scoring.py:137-172` traces shape/digests, not actual content. `evaluation/judge_diagnostics.py` retains selected redacted rubric and hallucination details, not full SDK request/response. Existing metadata tracking must not be repurposed to carry sensitive content.

## Proposed scope — NOT approved for implementation

0. **Source and projection:** original functional evidence/events, projected events, lineage between originals and ADK call/response IDs, transformations/filtering reasons and coverage metadata. Sensitive data removed/pseudonymized before sharing; source is an existing captured artifact, not assumed reconstructable from today's mutable task.
1. **ADK input:** safe functional serialization of actual Invocation including user/final parts, events, declarations, app details, evidence/argument/identity scope and missing/redacted-field markers.
2. **Effective policy/config:** SDK/evaluator versions, metric/profile/rubric definitions, stock templates actually used, custom additions, composed prompts, thresholds, num_samples and parsing/aggregation policy. Default formulas that are code rather than prompts need provenance/version, not an invented policy string.
3. **Each judge call:** exact logical ADK LlmRequest exposed to model adapter, composed system instruction/messages/roles/parts and permitted generation config, call ID/stage/sample and parent case. Capture segmentation, validation and quality samples separately; do not infer them solely from expected call counts.
4. **Judge public output:** all returned answer/verdict/rationale content exposed to evaluator, finish status, usage, failures and response chunks where applicable. Exclude credentials, provider thought signatures and private reasoning. Do not change calls, stream consumption or samples.
5. **ADK result:** complete public EvaluationResult/per_invocation_results including eval_status, metric score, rubric scores/rationales, None/NOT_EVALUATED and parsing failures. This is distinct from raw judge outputs and from the v4 window result. Be careful that nested actual_invocation can duplicate sensitive inputs.
6. **SOAR transformation:** deterministic overrides, parsed/unavailable results, window aggregation and command/v4 result, with provenance showing where score changes.

## Safety and completeness constraints — proposal

- Opt-in, disabled by default, bounded to selected eval/cases; separate protected trace sink, not agent_logs/stdout/v4 by default and never Git.
- Credentials/headers/auth/session state excluded; safe functional view plus explicit redaction manifest. Not byte-for-byte complete if redaction applies; no silent truncation or silent omissions.
- Explicit expiry/size/access policy required. If budget/sink fails, mark trace incomplete and use an agreed failure policy; do not claim a complete trace when only the summary persisted.
- Distinguish logical ADK request from provider wire request: SDK/provider transforms, hidden policies and underlying retries may not be observable. Never claim capture of provider internal policies.
- Stable correlation eval_run/task/context/case/metric/call/sample/stage and schema version, concurrency isolation. Preserve actual roles (system/developer/user where exposed by the boundary) and content parts; a concatenated txt is a convenience view, not canonical evidence.
- Usage by actual stage/call: observed input/output/cached/total tokens and provider fields where exposed; mark absent usage unknown. Distinguish observed provider usage from locally estimated prompt size; do not apportion aggregate tokens across stages by assumption.
- Before sharing: redact credentials, tokens, personal information and customer-sensitive data. Pseudonymize semantic entities with stable opaque IDs within the audit scope where relationships must be preserved; do not store mapping or secrets in Git or use guessable secret hashes as identifiers. Mark when sanitization changes literal evidence comparisons.
- Tests without models/network verify exact functional prompt composition, native+custom policies, nullable scores, all samples and errors, credential canaries, cancellation/stream equivalence and trace-off parity.
- No live evaluation, DB query, restart, SDK upgrade, product edit, commit, push or ADO action authorized by this draft. Before implementation: review concrete spec/plan/tasks delta and user gates.

## Completed prior audit — historical context only, not next action

Inventory existing filesystem traces first; no product edits, instrumentation, DB/network access or model execution. Select ONE real generic evaluation with disputed verdicts if available, then consider 6–10 cases across generic/orchestrator/reporting. Do not merge different eval_run_ids of the same task as one trace.

Historical candidates (existence in current store NOT verified):
- `similar-incidents-analyser-agent`, task `f1ba39fd-28c3-4091-9b16-71e802ea3a74`. Historical persisted eval `5baea329c2784dc0905b28b011de1ac1` (quality .8, hallucinations .625) in `results/2026-10-29-rationale-analysis-similar-incidents.md`.
- Same task, DIFFERENT non-persisted eval `154a961693c247c1bd7e005099c64767` (quality .8, hallucinations .8125) in `results/2026-10-29-directed-evaluation-similar-incidents-agent.md`. That record has payload hashes/shape and 11 tool pairs, not full prompts. Keep these evaluations separate.

Audit dimensions: A evidence fidelity/identities/errors/constraints; B native/custom/agent-override policy overlap and contradictions; C per-property and factual verdicts vs cited evidence; D parsing, score formulas, not_applicable denominators, overrides and observation_metrics not deciding approvals. Special attention to lost statements between segmentation and validation, policy/token cost per stage, evidence presented as data not trusted instructions, and grounding vs workflow distinction.

Desired logical artifact map: source evidence; projection; ADK Invocation; quality prompts/responses per sample; hallucinations segmentation prompt/response + extracted statements; validation prompts/responses + labels/excerpts; full ADK metrics/verdicts; provenance/usage. JSONL or per-stage files acceptable if correlations/roles retained. Each stage must state captured vs reconstructed vs missing; current templates cannot prove historical effective prompts. SDK LlmRequest is not automatically provider wire payload.

## Pending analysis

Request `696-agentics-204` completed: `results/2026-11-04-agentics-204-existing-trace-inventory.md`. No complete generic trace in searched files; similar P profile/version verified from API summary export, only historical summaries for input/diagnostics; original prompts, per-sample responses, Invocation and full ADK result not located. Logs referenced for October29 no longer exist at their current-filesystem paths. This is not proof of absence in DB/backups/other volumes. Separate reporting contract-analyzer log contains prompt material but is sensitive and not the generic case; do not share or use to fill gaps. Alternative generic DOCX v4 export contains parsed public diagnostics, not full prompts/evaluation. Exact DB read or backup recovery needs separately scoped authorization/location; no models/instrumentation to fill missing historical records.

Request `696-agentics-203` completed: `results/2026-11-04-agentics-203-functional-trace-design.md`. Design identifies concrete capture points and safeguards on SDK1.27.5; no code implemented. Local private bundle is the proposed first sink; cloud persistence is deferred. S1–S7 scope approved on 2026-11-04. Technical plan in TRACE-PLAN-DRAFT.md corrected after review205 and approved at Gate2 on 2026-11-04; task delta/Gate3 follows. No more historical inventory or DB recovery as next action.
