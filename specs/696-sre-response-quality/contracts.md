# Contract registry — 696-sre-response-quality

References only. A contract has exactly one authoritative source; nothing here duplicates a shape.

**Status**: C09/CR017operationalverification+actualstartup252acceptedLOCALLY; currentevidence LOCAL-SERVICES.md / results/2026-11-10-admiral-252-startup-acceptance.md. C01–C08functional/API/evalpermissionsunchanged; noactualevaluation/featureacceptance/delivery, nativeCR01415/16PAUSED.

**CR016 implementation-only refinement approved2026-11-10:** plan/SC-N04/T139–T140 make native delegation/singlepipeline/removal evidence explicit, WITH mandatory Python code-level documentation/recoveryreadiness before morecode. C01–C08 functional shapes/permissions/limits/ACK semantics unchanged; no driver/runner/sourceFK/API/Quality changes. CR015 approved/unchanged;233supersededbeforeACK, source-only235recoveryaudit beforefuture236. No restore/reset/privatebackup/package/service/commit implied. CurrentcodeGitbaseline recovery vs lostdirtyconfig/runtime distinguished. Details changes/CR-016.md.

## C-09 dev-local-runner-reference (CR-017 approved2026-11-10; implemented/verified252LOCALLY)

Actualnormal252startup verifiedapprovedlocalprofile+15loadedsource/cacheorigins before serving, publicLOCALcardHTTP200; independentacceptance results/2026-11-10-admiral-252-startup-acceptance.md. NoVCS096claim/packagechange/legacyfunctionalorAPIevaluationproof. ReferencepolicyappliedonlythisDEVpilot, existingC01–C08unchanged.

- **Provider:** Agentics DEV-only `specs/696-sre-response-quality/integration-pilot/runner_reference.py` plusfixedreviewedprofile (proposed).
- **Consumer:** Agentics existing `integration-pilot/dev_pod.py` startup/operatorreadiness ONLY. No API/frontend/runnerSDK/businessproviderconsumerchange.
- **Authority:** changes/CR-017.md FR-O01/SC-O01; candidate `changes/CR-017-runtime-reference.candidate.json`,7482B/rawSHA256df2f603688cb562dd13d03047ce8b1d21cdd7c22942132fb4b38d76c835ff00b.
- **Private protocol:** fixedexternallyapprovedlocalcontentprofile/version012, noVCSoriginclaim; exact30payloadsource+cache/resource membership+publicmetadata/interpreter/limitedloaderSOURCEmetadata/path policy; rejectunknown/changed/ambiguouspreloaded/loader/origin before serving. ExpectedNOTcomputedfromlivepackage. Publicstartupfailurecode stays `runner_reference_unverified`, safeinternalreasonsonly. Success reports referencekind/profileid/versionwithVCSnull,not096. No profileapprovedjustbyeditableflag/version/directURLRECORDlabel. ExactUSERdelta approvalrecord results/2026-11-10-user-cr017-delta-approval.md; noactualstartupfromgatealone.
- **Limits:** localstartupcomponentattestation only,notwholedependency/hostsecurity/raceproof/buildprovenance/behaviorcompatibility. Python site/pth alreadyrunbeforeguard; sourcehashes notfullhook-executionclosure. Postimportoriginevidence required. No secret/URLbody/hash exposure, pkg edits/model/real eval permission. Exactscope/offlinesyntheticfixtures/gatedONEstartup inCR017, T143beforeT144.104legacyfiles/stash/270env/protectedservicespreserved.

### CR018 target-configuration baseline exception (APPROVED2026-11-10 user «si apruebo»)

C09runtimeprofile/provider/helper/shape andC01–C08API/evaluationcontractsUNCHANGED. ProposedproviderAgentics`tools/sre-response-quality/targets.json` -> consumersconfiguration.load_targets/EVAL_TARGETS+commandrunner/SystemAgent gainsONEenabledgast-agent/agent/genericentry/version2.7.0 underCR018. ThisdataextensionalsojoinsdefaultALLenabledlist(nonewjob/invocation),notalias/unknownvalidationchange. AfterUSERgate/implementationprotect103otherlegacyf42+explicitnewtargetfilehash/version instead ofassertingall104baseline; completedCR017/252104proofshistoricalunchanged. 270runtime/profile/pilot unchanged; no newC10/RESTfield/metrics/auth/SDKprotocol. Exactscope/gatechanges/CR-018.md/results/2026-11-10-user-cr018-approval.md; T145254config/offline26andT146256actualfreshrestart/card/origin/protectionnowacceptedLOCALLY; CR018closed/results/2026-11-10-admiral-256-gast-ready-acceptance.md. New7506Bhash7a9c…/manifest2.7.0/19_18/103OTHERf42baseline, currentPID1369007. USERmayretrylegacystringselectorGastviaDEVAPIandprovideNEWTaskID, teamnoevalcalls; no actualGastfunctional/cost/accounting/persistenceoroldTaskerrorcauseproof.

## C-01 quality-read-api

*(amended by CR-001, DRAFT: surface R1–R6; R2 becomes `GET /quality/targets/{target}/evaluations`
with last-5 scored points and 409 collision guard; new R6 `GET /quality/targets/history`;
scored-point predicate replaces the valid-point predicate — see plan.md §3 and changes/CR-001.md)*

*(amended by CR-002: `EvaluationPoint.status` and `sample_sufficient` are nullable — null for legacy
documents without the monitoring block; see changes/CR-002.md)*

*(amended by CR-004; revised delta approved 2026-10-22: change `EvaluationPoint.status` from a closed enum to
nullable open string. R1/R2/R3/R6 preserve known/future writer strings; null remains legacy-only;
malformed non-string metadata becomes API sentinel `invalid_status` with safe type-only logging.
Consumers need known branches plus a generic degraded default.)*

```yaml
name: quality-read-api
type: REST
provider: soarplus-api
consumers:
  - soarplus-frontend-app1   # future phase
  - cassdk                   # future phase; not present in this environment
authoritative_source: >
  Before implementation: plan.md §3 (design input). After implementation: generated OpenAPI of
  soarplus-api (/api/v1/openapi.json) from the response models in api/utils/models.py in
  soarplus-api. From that moment plan.md §3 is superseded.
compatibility: >
  Amended by CR-001 before any consumer exists: R2 URL and semantics change (breaking versus the
  unreleased previous shape), R6 added. CR-004 proposes changing status from enum-or-null to
  string-or-null; existing JSON values remain compatible but exhaustive/generated consumers must
  add a default branch. No existing route outside this feature changes shape. Metric ids are stable;
  new metrics are added as new properties.
```

CR-014 final Agentics-only gates approved2026-11-05: no C-01 shape/exposure widening. User2026-11-06 explicitly retains current API/Quality: metric/rate floats where currently supported, per-case rubric verdict0|1, no DTO widening/rounding/native score rewrite. Profile/version may be null because no profile was applied; legacy filter matches actual latest profile, not inferred role. Current globally readable metadata contract remains; original curated-manifest exposure bound no longer applies to dynamic subjects (spec CR-014 risk note). Historical read fixtures/enum are NOT runtime profile configuration to delete.

## C-02 quality-view-capability

```yaml
name: quality.view
type: capability / permission
provider: soarplus-api
consumers: [soarplus-frontend-app1, cassdk]
authoritative_source: api/rbac_capabilities.py in soarplus-api
compatibility: >
  Granted by default to the predefined user role (new and existing deployments); admin bypass.
  Restricting access later is a permission change, not a contract change. Users on custom roles do
  not receive it by default (accepted, plan.md O-1).
```

## C-03 agent-eval-result-document

```yaml
name: agent_eval_results document v4 (schema_version 4, mode offline_log)
type: persistence schema
provider: soarplus-agentics
consumers: [soarplus-api]
authoritative_source: tools/sre-response-quality/sre_quality/persistence/agent_eval_result.py in soarplus-agentics (canonical type; old sre_eval reexport retired by CR-014)
compatibility: >
  API is read-only. CR-014 adjusts surviving typed eval_profile to Optional=None and new profile_version=None, preserves schema4/offline_log/collection/fields/validators and historical records. No subclass/fake profile/new store/v5 or validation bypass. Per-subject group UUID remains sole writer upsert key. Internal thresholds/config/native-status snapshots use existing safe slots; no actuals/signatures or C-01 exposure expansion. Both numeric headline metrics still gate series inclusion. NOT_EVALUATED/missing is not0; operational results can exist without a scored series point.
```

CR-006 Batches A/B/C scope note (each delta approved by user 2026-10-26): retiring Agentics standalone
rank/report/tracking-reader CLIs and optional manual binary/S3 pilot does not change C-03 wire schema/provider ownership or any C-01/C-02/C-05
consumer contract. Support for these specific manual tools/pilot is intentionally withdrawn only;
REST reporting/target selection/persisted distributions and runtime tracking/usage remain. DOCX stays trace-only without binary certification; provenance/native recovery remain unchanged. No data migration or re-indexing.

**CR015 C03 note — gate approved2026-11-09 «si lo apruebo»:** canonical v4 schema/nullable profiles/UUID/writer invariants unchanged. Private raw monitoring protocol2.1.0/policy eligible_sampling_terminal_exclusions_v1 contains cutoff/eligibility counts and minimal terminal-disposition audit; no native bodies/rationale/signatures. Source shortfall/E0 not fabricated scores; no-score remains operational outside numeric Quality predicate. New measured_with_exclusions uses already-open status string; no C01 projection or field expansion. No new anchor/control/coordination collection. Details CR015D2–D4, final gate approved2026-11-09; implementation/validation remain to be assigned/proven.

## C-06 functional-evaluation-trace (CR-013, scope/plan approved; tasks/final delta pending)

```yaml
name: sre-functional-trace/1
type: private diagnostic file artifact and operator configuration
provider: soarplus-agentics
consumers: [authorized-local-operator, authorized-auditor]
authoritative_source: >
  Approved Gate2 design: TRACE-PLAN-DRAFT.md sections3-7 (2026-11-04).
  After implementation: typed trace schema/config and tests in
  tools/sre-response-quality/sre_quality/observability/functional_trace/ in Agentics.
compatibility: >
  Additive opt-in private local files; not exposed by API/frontend, generic agent_logs
  or agent_eval_results v4. Scope S1-S7 and activation/retention/layout design approved
  2026-11-04; tasks/final delta not approved yet. Diagnostic bundle is not canonical score storage. No model/evaluator behavior or C-01-C-05 changes.
```

## C-07 native-evaluation-operation (CR-014; CR015 approved amendment)

**CR015 gate APPROVED2026-11-09 «si lo apruebo»:** authoritative operation details plan.md CR015 + changes/CR-015.md D1–D4. Three forms through unchanged generic API: IDs; typed targets+historical_window; typed targets+explicit top-level sample→server-resolved delta. No sample default/implicitALL, no caller authority boolean. Server resolves per-target scope-exact cuts and freezes cutoff once; IDs/historical nevercursor. B permits only enumerated durable evidence exclusions with full bounded classification, never ambiguous/technical/judge-incomplete/uninspected windows. Global scan cap/streaming N-eligible selection, explicit shortfall/empty outcomes; rolling7d bootstrap only without prior marker/conflict; one serialized writer per subject operationalprecondition, no distributed exclusion claim. Exact ACK/cancel/late-log semantics unchanged/honest. Prior two-form contract below is historical where conflicting; approved three-form delta above governs. No CLI updates or HTTP422 promise. See CR015D4 for full blocking matrix; do not interpret broad source_unavailable as automatic terminal.

Gate: final reduced C07 approved2026-11-05 («si confirmo, se pueden leer task incluso de otro propietario»): existing execution permission authorizes evaluator INTERNAL selected-source reads INCLUDING other owners. Original-caller/source-owner hardening ISS017 deferred, no /user/me or new per-user ACL. Does NOT grant user-facing Task/API access. Provider validates canonical fields and source attribution; generic invoke/poll unchanged. API/CLI/Quality tasks/typed HTTP422/new CLI flags DEFERRED. C01 untouched.

```yaml
name: sre_quality_eval native source selection and group operation
type: existing A2A invoke command and CLI/poll contract
provider: soarplus-agentics SystemAgent
consumers: [soarplus-api, soarplus-api/scripts/sre_response_quality/run_eval.py]
authoritative_source: >
  Before implementation: plan.md CR-014 C-07 canonical operation input/output section.
  Current intended Agentics-only slice: SystemAgent run_sre_quality_eval provider validation/tests over unchanged generic API invoke;
  future typed API input/CLI changes DEFERRED. User-approved server-fixed service read scope; no original-caller guarantee claimed.
compatibility: >
  Existing command/query/invoke/operation TaskB polling and --task-id resume retained.
  New task_ids XOR typed eval_targets+historical_window, no implicit ALL, caller config/profile/actor overrides rejected.
  Current execution boundary grants service internal evaluation reads across owners, not general Task view or Quality permissions.
  No identity/role/scope from session_state used to authorize or filter sources; finer caller/source-owner binding remains deferred.
  Mixed-subject group UUIDs and safe partial results/errors retain valid successes without shared writer PK.
  Runtime profiles/manifest and legacy injection hooks intentionally withdrawn; consumers adapt, no new API runtime/store.
```

## C-08 evaluation-process-observability (CR-014)

```yaml
name: sre_quality.tracking version1 and native judge usage bridge
type: operational log events / ADK usage stream
provider: soarplus-agentics surviving sre_quality.observability
consumers: [soarplus-api log-context and usage readers, soarplus_runner existing accounting, authorized-operator]
authoritative_source: >
  tools/sre-response-quality/sre_quality/observability/{eval_tracking,eval_timing,sre_usage_events}.py and retained tests in Agentics;
  design constraints: plan.md CR-014 and changes/CR-014-plan-draft.md section7.
compatibility: >
  Same canonical ContextVars/sink, log envelope/version/lifecycle/heartbeat/sequence/timing/counts and B-context/group/A/metric correlation.
  Add native phases, aggregate timing and operation fatal tracking guard without prompt/score changes or duplicate usage totals.
  Persist/checkpoint flags reflect actual writer/marker outcomes, not log flush. Received-only usage, configured Task-model attribution,
  opaque retries and abrupt termination limits retained; no exact billing guarantee, new runtime, raw prompts/state/signatures or CR-013 trace.
  Log route owner/redaction uncertainty ISS015 is separate, not repaired by safe-origin metadata.
```

## C-04 debug-collection-read-routes (withdrawn)

Not changed by this feature (spec amendment C2, 2026-10-15). Kept as a registry entry so the decision is
visible.

```yaml
name: GET /db/collections, GET /db/collections/{collection_name}
type: REST
provider: soarplus-api
consumers: [soarplus-frontend-app1 admin DB Viewer tab]
authoritative_source: api/routes/agents.py in soarplus-api
compatibility: >
  No change in this feature. Currently gated by authentication only. Known consumer is the admin-only
  DB Viewer. Callers outside the three repositories were not verified.
```

## C-05 evaluator-minimum-sample (deployment configuration, not owned here)

```yaml
name: EVAL_MIN_SAMPLE global operational minimum (manifest per-target overrides retired by CR-014)
type: deployment/configuration contract
provider: soarplus-agentics (code), soarplus-kubernetes (CronJob env)
consumers: [soarplus-api]   # only as context for the low_sample status
authoritative_source: agents/system-agent/tools_sre_quality.py in soarplus-agentics
compatibility: CR-014 global fallback1 source-verified; actual deployment value unverified. Preserve sampling controls, no manifest/profile scoring policy or hidden stats MIN_SAMPLE15 gate.
```
