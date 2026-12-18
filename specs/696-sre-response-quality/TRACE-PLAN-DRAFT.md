# CR-013 — Plan técnico: captura funcional ADK/jueces a archivos privados

Date: 2026-11-04. Repository: soarplus-agentics. Branch: feature/696-sre-response-quality.

> Gate 1: scope S1–S7 approved by user on 2026-11-04; authoritative requirements: [TRACE-REQUIREMENTS-DRAFT.md](TRACE-REQUIREMENTS-DRAFT.md).
> Gate 2: approved by user on 2026-11-04 — «si apruebo», responding to the corrected plan and explicit retention limitation. Read-only feasibility review `696-agentics-205` completed and corrections integrated. Feasible by inspected source, not yet demonstrated by tests. Gate3 tasks/final delta pending; no implementation/model/runtime/delivery authorization yet.

## 1. Evidence and assumptions

[VERIFIED] Agentics analysis201/202/203 identifies capture points in extraction/command/scoring, native policies, logical model proxy, parser/sample aggregation and EvaluationResult. Full findings: `results/2026-11-04-agentics-203-functional-trace-design.md`. Existing operational tracking rejects request/response content and must keep that boundary.

[VERIFIED] Agentics HEAD f42d5f1; runtime modules audited are committed and unchanged. SDK metadata reports ADK1.27.5, google-genai1.75.0, LiteLLM1.82.6, not deployment versions. LiteLlm.generate_content_async mutates/normalizes LlmRequest before completion_args/instance.llm_client.acompletion: one pre-adapter hook cannot prove provider-client messages. Review205 verifies local lite_llm.py SHA256 `2372a854a7822c1519611e6ff4a8ed92ac1f9c606c76020449869655ab9224ed` matches installed RECORD and uv archive cache; no evidence of a local source patch. Earlier uncertainty from offsets was not a source change. Capture actual class/symbol/version/source digest; validate compatibility rather than offsets alone.

[PROPOSED] Configuration, limits, layout and cleanup below; not claims of existing features or infrastructure. Implementation remains exclusively Agentics; orchestration only records planning/evidence.

### Constitution Check (orchestration and Agentics1.3.0)

This is a design check, not a merge/test result. Re-check during T117 and after implementation; a newly discovered constitutional conflict is BLOCKED, not waived by this table.

| Agentics principle | Design verdict | Evidence / enforcement |
|---|---|---|
| I A2A/MCP | PASS | No new agent/tool/external capability transport; only internal evaluation diagnostics. Existing A2A/MCP execution unchanged. |
| II Naming | N/A | No agent/card/app rename or new public identity. |
| III Credentials | PASS by required design | No credential/raw state/environment capture or real data in tree; protected root outside repo, positive serializer/canary tests; runtime sharing still requires sanitization review. |
| IV A2A context | N/A | No history-mode/session mutation or child reconstruction. |
| V Boilerplate | PASS | Protected agent/logger/runner/SDK/build files excluded; incompatible need returns BLOCKED. |
| VI Documentation | PASS by required task | T124 updates agent/bundle docs and projected checkpoint. |
| VII Unit tests | PASS by required tasks | T117 baseline; T118–T123 tests first for our adapter/sink contracts, not third-party internal algorithm unit tests; T124 complete retained no-network suite. All tests reference S/FR aliases. No suite passing claimed now. |
| VIII Continuous eval / canonical persistence | PASS within diagnostic scope | No instruction/tools change, so no new L2/L3 trigger. Existing v4 remains sole canonical score store; temporary C-06 is an unindexed diagnostic request/response bundle, not a parallel score database/catalog/reader. Do not add a score-query/reporting service or replace canonical result writes. Escalate any contrary repository interpretation at T117. |

Orchestration principles: implementation only through Agentics; one authority per artifact; scope/plan/task gate separation; zero secrets; claims separate written/tested/committed/pushed. Files here are still uncommitted because this increment has no commit authorization. No new dependency imports beyond standard library and declared installed ADK/Pydantic stack; otherwise BLOCKED for plan revision, not an unapproved pyproject edit.

## 2. Architecture — observation, not a new evaluation pipeline

```text
existing source → projection → Invocation → evaluate_invocations → EvaluationResult → SOAR
       │              │           │                │                    │             │
       └──────────────┴───────────┴────────────────┴────────────────────┴─────────────┐
                                                                                     ▼
                                                   per-run context + safe functional snapshots
                                                                                     │
                                                   bounded nonblocking writer → private file bundle
```

Keep stock evaluator code, policies, formulas, sample count and runtime result contracts unchanged. Do not add a second judge, replay/inference, extra parser runs or global SDK monkeypatch. Do not fix audit R01–R15 in this increment. Existing wrong/partial behavior, if encountered, must remain visible in trace rather than silently corrected.

### Modules and ownership (paths relative to Agentics)

- New small modules under `tools/sre-response-quality/sre_quality/observability/functional_trace/`: configuration/context/typed records, safe serializer, private file writer/cleanup, ADK instance adapters. Exact splitting can stay minimal; no generic tracing framework or provider-wide interceptor.
- Hooks in `sre_quality/command/{runner,log_eval}.py`, `evaluation/{adk_scoring,judge_diagnostics}.py` and narrow `extraction/native_evidence.py` observation of already-attributed pairs before existing sanitizer (to show native source→overlay without inventing an original). `eval_tracking.py` may gain composition/ID plumbing, NEVER prompt/response fields in emit. Existing metadata logger/usage sink remain independent.
- ADK adapters live in feature code, not edits to installed SDK, shared soarplus_runner, MetadataAwareLlmAgent, SystemAgent instructions/tools, providers' global clients or other repositories.
- `agents/system-agent/tools_sre_quality.py` remains compatibility facade; no proposed new logic there. Existing `agent.py` dispatch already passes session_state to runner; no modification to protected boilerplate required by proposed environment-only activation.

## 3. Activation — proposed operator configuration, no new API/UI

Read/validate configuration once on entering run_sre_quality_eval after existing selection validation, NOT at module import. This is a per-run snapshot of environment that remains enabled across later requests until operator changes it, NOT an automatic one-shot:


- `EVAL_TRACE_MODE`: `off` (default) or `files`.
- `EVAL_TRACE_DIR`: operator-configured absolute private root, not accepted from session_state/client request.
- `EVAL_TRACE_TARGET`: one exact existing target name.
- `EVAL_TRACE_CASE_IDS`: explicit nonempty list of at most3 historical task IDs, serialization format to be fixed in schema/docs/tests (proposed JSON array).

Only matching cases that the existing selection actually evaluates are captured. No tasks are added/removed/reordered or forced into the sample, and no extra source/session reads are issued for tracing. If requested cases are absent/not selected/incomplete, manifest records the reason rather than running them. Existing directed/historical/delta behavior remains unchanged.

Mode off: no file I/O, no content serialization and no functional observer wrapping; metadata tracking continues normally. Invalid/unsupported trace config disables this trace with metadata-only failure reason; does not change an otherwise valid evaluation. Unknown environment fields are not copied to trace. Trace request cannot override operator root/limits or expose files through API.

Environment configuration requires a separately authorized operational restart if applied to a running service. This plan does not authorize such restart/deploy or change infrastructure manifests. Test harness may inject environment without launching a service.

[VERIFIED205] Environment-only configuration is viable by source. Create target trace context before tracker.supervise(operation), linked to tracker.run_id and inherited by existing extraction/scoring tasks; close/reset in finally outside operation. No supervisor change or client/session/CLI activation added. Pending snapshots are needed before final sample as specified in4.1; selectors never add readers or alter selection.

## 4. Actual capture boundaries

### 4.1 Source → projection → ADK

During extraction the eventual sample is not known. Buffer detached, ALREADY SANITIZED functional snapshots only for the <=3 explicitly requested task IDs, from source fields already loaded, plus normalization/recovery proof and overlay/projection when produced. Buffers count against case/process limits in6. After existing size/sample selection, flush eligible selected cases; discard pending content for excluded/unselected cases and keep safe skipped metadata. Never retain raw or buffer every candidate. For IDs not observed, record not_observed_in_existing_selection; do not infer nonexistent/unauthorized/wrong state from that absence.

Record role filters, original→projected call links and observed coverage. For native source→overlay, observe only event/pair functional fields already attributed to the chosen invocation just before existing sanitizer; no read/serialization of entire session. Sanitization of the trace COPY still occurs before buffering. No full task/session dump or new metadata.user/state read/query/projection. Reuse existing information; unknown filter/coverage facts remain unknown, not inferred as complete.

At `_score_with` immediately before `evaluate_invocations`, record actual public input arguments/Invocation. Preserve role/parts/order/author, function IDs/names/args/results, app details, rubric/instruction/declaration fields, None/unset/empty distinctions. Quality and hallucinations inputs are independent captures, not assumed identical.

### 4.2 Effective policies and configuration

Snapshot each actual evaluator instance before/after policy/parser configuration: native templates, custom blocks/order, composed templates, rubric definitions before/after normalization, thresholds/options and class/version provenance. Do not invoke formatting or parsing again to produce a trace. Defaults implemented as algorithms are recorded as source/class/version and effective parameters, not represented as instructions the model received.

### 4.3 Judge requests/responses — two named observable boundaries

A. `adk_model_request`: copy/sanitize actual LlmRequest at evaluator model.generate_content_async ingress, before delegate mutation. Capture actual roles/parts/system_instruction and permitted model/config values.

B. `provider_client_request`: for the active LiteLlm route, use an instance-local compatible llm_client adapter to observe allowed public completion_args immediately before delegate.acompletion. Record model/messages/roles/parts/tools/schema/generation settings, excluding credentials/headers/arbitrary transport extras. This catches role/message normalization occurring after A. Label this as provider-client arguments, NOT HTTP wire or hidden gateway/provider behavior.

[VERIFIED205] LiteLlm.llm_client is typed LiteLLMClient with per-instance default_factory. Implement a feature-local subclass composing the ORIGINAL client; async acompletion captures a safe copy then does exactly return await delegate.acompletion(...) and returns the SAME response object. It is not an async-generator wrapper. Preserve sync passthrough if present. Install on the actual evaluator model BEFORE wrapping in TrackedJudge/proxyA; assignment on an outer proxy would not delegate writes. Verify typed assignment/isolation/identity with offline SDK tests as blocking acceptance, not a production-source modification.

Current bare gemini-3.1-pro-preview routes through _adk_judge_model to openai/* and thus LiteLlm by inspected registry; the model name is not proof of native Gemini routing. Check/register the actual resolved class/client at evaluator creation; never reroute the model to make B work. If the current supported route fails offline compatibility, return BLOCKED and request a plan decision; no global patch, SDK copy, hash-only B or silent removal. A different future route is explicitly unsupported at B, trace-incomplete, not a false complete trace.

For every public response actually consumed at A, record content/roles/parts, public verdict/rationale/evidence, usage/model version/finish status where exposed, yield index and closure. B can record public provider-client response fields with strict schema only if needed to explain A's projection; not an indiscriminate provider dump and not all hidden alternatives. No generator draining, streaming changes, extra calls or invented stage labels.

Stage classifier: per-instance _evaluate_nl_response observation establishes nl_step_id and the actual response/context. ProxyA recognizes segmenter by exact request equality with its effective template formatted with that actual response, and validator by verified recomposition using that context and actual sentences block. Use pure comparison only, never call evaluator formatter/parser again. B inherits logical_call_id/stage from ContextVar, not timestamps/order. If not uniquely recognized, stage=unknown and trace-incomplete; evaluation unchanged.

Quality tracks actual request ordinal separately from sample-result ordinal, preserving all consumed yields and actual aggregation votes rather than assuming config3 implies exactly3 outputs. No global order assumption across cases. Preserve segmenter public output and actual validator input so losses can be inspected. Native parser output is snapshotted before BulletTolerantParser mutates property_text when pre/post normalization is promised.

### 4.4 Parsing → full native EvaluationResult → SOAR

Observe native parsing/sample conversion and actual aggregation once, with input/output snapshots, without rerunning parser/formatter. Preserve all public votes, normalized property text and null scores; parser branch remains unknown unless actually observed.

Immediately on return from evaluate_invocations, serialize the complete public EvaluationResult, before `[0]`/CaseScore reduction: overall score/status/rubric scores, every per_invocation_result with actual/expected invocations, scores/status/rubrics/rationales, empty/None fields and enum name/value. Ref dedup is allowed only if schema-complete materialization remains possible; not hash-only.

On exception, record failure with no fabricated EvaluationResult. Separately identify CaseScore mapping, deterministic override/no_op, aggregation, command/v4 results and persistence outcome so native ADK output cannot be confused with SOAR transformations. Existing operation may continue on trace failure.

## 5. File bundle and schema

Provider: soarplus-agentics. Consumers: authorized local operator/auditor; no HTTP/frontend consumer. Schema `sre-functional-trace/1` (C-06 new additive internal diagnostic artifact contract). This is a TEMPORARY DIAGNOSTIC BUNDLE, not a second canonical score store or replacement for agent_eval_results v4. Authoritative schema lives in new Agentics tracing module/tests once implemented; this plan is design input, not a duplicate product schema.

```text
<private-root>/<opaque-trace-id>/
  manifest.json
  policy-blobs/<blob-ref>.json
  source-projection.jsonl
  cases/<opaque-case-ref>/<metric>/
    adk-input.json
    judge-calls/<logical-call-ref>/
      adk-model-request.json
      provider-client-request.json
      public-responses.jsonl
    parsing-and-votes.jsonl
    adk-evaluation-result.json
  soar-transformations.jsonl
```

Canonical JSON, not concatenated text. Optional readable rendering is deferred. Refs must retain all public structured content, role and null distinctions; no raw task/customer text in filenames. Envelope: trace_id/eval_run_id/task refs/metric/evaluator_instance/logical_call/stage/sample/yield/event/parent IDs, per-stream sequence, UTC+monotonic and schema/SDK/policy/profile/source provenance.

Manifest: requested vs actual case selection; field/boundary completeness and captured/skipped/unknown/missing; source/projection lineage; redaction/omission reasons by pointer; usage per actual call/stage and observed-vs-estimated distinction; started/complete/incomplete/expired, safe failure codes and expires_at. A skipped validator with recorded no-sentences reason is not a missing executed call. Unknown provider defaults/internal policies/retries remain unknown. Do not apportion token totals among stages without actual correlation.

## 6. Security, storage, bounds and retention

- Root provisioned privately by operator outside repositories, no user-supplied URI/path; reject symlink/insecure root, create run dirs0700 and files0600 exclusively with no-follow behavior. Do not change permissions of unrelated files. No raw/prompt content in Git, stdout, generic logs or v4.
- Safe serializer produces a detached sanitized public view BEFORE queue/disk. Do not serialize SDK clients, session state/environment/auth/headers/http_options/unknown extras, private reasoning/thought signatures/parts. Preserve public Rationale/Evidence/Verdict; record exclusions. Replace sensitive semantic entities with stable opaque aliases where known, preserving relations; never export alias mapping or guessable hashes of credentials. All bundles remain sensitive internal material pending sharing review; pattern redaction is not a guarantee of detecting arbitrary PII/secrets.
- Include sanitized native/custom policies as content, not just names. Excluding private protocol fields does not justify losing public policy templates or verdict rationales. Do not promise byte-for-byte raw trace when redaction occurs.
- Proposed hard bounds:3 selected cases,20 logical model calls/case,2MiB/record,16MiB/case,64MiB/run,256MiB/root,8MiB queue and64MiB process-wide trace buffer. Pending source/projection snapshots count toward case/process quotas, as do queued/active detached snapshots; no unbounded pre-sample stash. Serializer must bound depth64, nodes100000 and bytes while traversing selected public fields, not dump an enormous raw object first. Reserve manifest budget. Oversize/overflow/sink/sanitizer failure records an omission/incomplete trace, never silent truncation or changed evaluator input.
- Root quota enforcement: dedicated private trace root, OS advisory exclusive-owner lock held while this process manages capture plus an in-process coordinator reserving bytes across concurrent runs/writers. Another process unable to acquire ownership declines tracing without changing evaluation. Safe existing-bundle accounting and reservations happen under ownership; unknown/unsafe paths cause refusal, not deletion. Cleanup only own schema/owner-valid bundles without following symlinks. Do not claim a global hard quota from a racy initial directory-size check. Linux/POSIX locking compatibility must be tested offline; unsupported platform disables trace with explicit reason.
- Retention:24h from capture start. Sweep on next initialization in mode files and periodically while trace lifecycle is active, plus an operator-callable cleanup routine. **Mode off does zero file I/O and does NOT sweep on restart. Physical deletion after process/pod death or while mode off is not guaranteed**; strict crash-independent retention needs separately provisioned operator sweeper/storage lifecycle. No cron/service installed here. If a run expires while active, stop capturing, drop bounded pending/queue views and close/clean without recreating expired files. Gate2 must explicitly accept this retention limitation. Fake-clock/stale-partial/owner-lock tests required.
- No secret capture to temporary raw files for later sanitization. No enabling SDK/LiteLLM DEBUG to implement trace. Runtime log-level safety must be checked before any separately authorized real pilot; existing broad logger behavior is an independently recorded finding, not silently changed here.

## 7. Failure/cancellation and noninterference

Best-effort TRACE, not best-effort scores. A trace failure can only affect its metadata status/files; evaluator results/checkpoint/usage remain as without tracing. No new TrackingUnavailable path; invalid trace setup reported without spending a replacement judge call. Writer handles only immutable sanitized snapshots, not reused mutable LlmRequest objects. Instance wrappers/context reset in finally; close/drain writer within bounded deadline and do not leave tasks detached. Cancellation and generator closure are preserved; SIGKILL without close remains incomplete. Dedup blobs, never logical calls/votes or usage.

## 8. Validation required before accepting implementation

All no network/models/DB/services; no installs or SDK upgrade. Existing runtime baseline first, with no reduced assertions/new skip/xfail.

1. Trace OFF vs ON with actual fixed SDK evaluator + deterministic fake judge: compare effective requests reaching fake model/client, call/yield/close counts, public EvaluationResult, CaseScore, aggregate/command, existing usage/checkpoint behavior. Normalize only existing random IDs/timestamps.
2. Native+custom policies and actual roles across A→B: show composed prompt once, before/after normalization, system_instruction null vs explicit, all quality samples and hallucinations stages. Include kwargs/default/unset compatibility and SDK-version/source mismatch.
3. Full result materialization roundtrip including nested invocations, overall_rubric_scores, NOT_EVALUATED/None and original public rationales; compare before SOAR reduction/override. Do not fix pre-existing null-score bug as part of trace.
4. Source/projection cases with filters, identity conflicts, errors, no calls/unknown coverage, fallback, absent/skipped cases; trace must show transformation rather than invent missing source.
5. Error/null/no-sentences, multiple yields, consumer aclose, cancellation, two concurrent runs/cases/metrics; no mixed payloads or detached writers, no extra parse/format/model calls.
6. Canaries in nested arguments/results, JSON strings, signed URLs, messages/policies/config/errors, customer identifiers and thought/signature fields. Confirm no forbidden content in disk/queue/metadata sinks and explicit redactions/unknown fields. Safe failure paths must not repr original objects.
7. Permissions/symlink protections/quota/queue overflow/write timeout/expiry/stale-run cleanup with fake storage/clock and test-local harmless content. No privileged storage provisioning/live cleanup in tests.
8. Complete retained feature/SystemAgent no-network suite, import/compile/static compatibility checks and unchanged sensitive producer/schema/profile/config/boilerplate paths.

These validations are acceptance requirements, NOT completed results. Exact tests/tasks and allowable path list are the CR-013 delta in global tasks.md, prepared after Gate2 approval; task gate remains pending. T117 is the first new ID (preexisting global IDs through T116 preserved).

## 9. Repositories and delivery

- Agentics only implements/tests/docs; preserve existing dirty README root/targets.json/untracked assets.
- API/frontend: no endpoint/types/UI/storage changes and no REST merge dependency. C-01/C-02/C-03 unchanged.
- Deployment/operator: choose/provision private root and cleanup mechanism if strict TTL desired; any real start/restart/config/deploy/model run needs later explicit authorization in executing session.
- No delivery permission granted by scope approval: no commit/push/PR/ADO/deploy. No new handoff until plan/tasks gates and CR consistency review complete.

## 10. Proposed execution sequence (not assigned)

Contract/config/safe serialization tests → private file writer/context → source+Invocation+policy hooks → ADK+provider-client observation → public parsing/full-result capture → SOAR provenance → concurrency/security/parity suite+docs. One worker; no other repository assignment.

## Gate2 decisions — approved by user 2026-11-04

1. Operator environment-only activation with exact target/case selectors, no new API/UI/session request fields.
2. Private local bundle and proposed bounds; tracing failure does not alter evaluation.
3. Two named request boundaries (ADK logical and LiteLlm provider-client), explicitly not HTTP wire/hidden provider internals.
4.24h retention, cleanup only while enabled/next mode-files initialization, no cleanup in mode off, no guaranteed physical deletion after death/off; external sweeper separately provisioned if strict TTL is required.
5. Offline tests only; no live capture/model execution/restart/delivery in this increment.
