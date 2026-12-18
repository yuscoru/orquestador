# ASSIGN696-agentics-233 — CHANGE CR015 T136–T138

```yaml
protocol_version: '1.0'
mode: IMPLEMENT
feature: {ado_user_story: 696, slug: sre-response-quality}
source:
  artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
assignment:
  kind: CHANGE
  change_ref: changes/CR-015.md
  ado_task: null
  spec_tasks: [T136, T137, T138]
repository:
  name: soarplus-agentics
  path: /root/soarplus-agentics
  branch: feature/696-sre-response-quality
worker: agentics
objective: Implement approved real target-delta plus bounded N-with-sufficient-evidence selection and userB terminal-exclusion completion, using ONE native engine/current API contract; prove actual command lifecycle offline.
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
```

## Authority / required reads

Full CR015 gate APPROVED actualUTC2026-11-09 «si lo apruebo», changes/CR-015.md Gate + results/2026-11-09-user-cr015-final-gate.md. Five prerequisite FIXes232 ACCEPTED locally by admiral with source/log/hash review: results/2026-11-09-admiral-232-fix-acceptance.md. NOT full228/feature acceptance; T135 still open. Same existing uncommitted branch/HEADf42d5f15 expected, no reset/newbranch/commit.

Read all governing global spec.md/plan.md/contracts.md/tasks.md approved CR015 amendments and COMPLETE changes/CR-015.md D1–D5. Those contain acceptance, never softened here. Task definitions T136/T137/T138 and policy table D4 govern; related issuesISS019/020 local fixes preserved, not reopened unless real new finding. Product checkpoint/result owns implementation truth. Read repoAGENTS/constitution/scoped skills before writes; re-project ONLY this approved delta into local planning/tasks preserving historical IDs/checked facts and authoritative references. No speculative T117–T124 tracing/API T131–T134 or othertasks.

This assignment is next authorized step, no ADO Task exists/create/update authorized: ado_task:null intentional, not invented item. If repo governance/tooling blocks exact restricted scope, return BLOCKED with evidence. No auto-Azure/commit hook/native slash or future feature implementation.

## Acceptance by reference + critical guardrails

- Implement **T136→T137→T138** exactly. Three exclusive provider selections via unchanged generic command/query/invoke: explicit IDs; typed target historical_window; typed targets + explicit top-level sample for REAL target_delta. No new API/CLI/Quality/frontend/runner edits/flags/endpoints/scheduler. `trigger` metadata not authority; no client monitoring/scope/actor identity grant. Existing execution boundary permits service internal selected-source reads across owners (ISS017 consciously deferred, no /user/me/newACL). Malformed/overrides fail beforejudges, no defaultALL/N/profile/model path.
- ONE same native reader/converter/actual registry evaluators(expectedNone)/stats/canonical v4 writer. No target replay/tool/businessartifact calls, AppDetails capture requirement, custom parser/score/vote/prompt repair. Fixed adjacentJSON/frozenonce/current explicit LiteLLM judge2metrics/thresholds/numSamples1 unchanged; no packagechanges/SDKpatch/newbusinessmoduleoutsideSystemAgent. Reuse active stats/observability/persistence homes only, no legacycopy/fallback.
- Server freezes one cutoff; pertype/canonicaltarget/server scope actualprevious cuts, exact modern2.1.0/policy marker query/latestwindow.to, independence pertarget, no shared writerPK/globalerror suppressing validtarget. Legacy positiveinheritance ONLY precise verifiable proof, else explicitlegacy_checkpoint_unverified; no fake boolean/attestation or reset. If positiveoldcompat cannot be established, truthful supported-error/documentation/test not fabricated success. New scope initialrolling7d ONLY truly no priorcut/handoffconflict; untilfirstcommitretryrecomputes7d, not fixed/anchored. No bootstrapplaceholder/controlstore. Afterfirstcommituse last.to.
- Inprocess per-subject delta guard/reject acquired before markerresolution; release onfail/cancel. Operational precondition ONE serializedwriter per subject across replicas explicitlydocumented, NOT verified/deployguaranteed; no distributedlease/CAS/collection/claim added. maxwindow.to avoidsrewind notoverlap/exactlyonce. No actualservice/cron deployment.
- N selects source-evidence-eligible executions, not judgepassing/numSamples/LLMcalls. Metadata/effective-ID/alias/homonym stage before bodies, deterministic seeded candidate order; insufficient candidates can be skipped to seekN. Quality0 valideligible, judgeNone/coveragefail is not resamplingpermission. ExplicitIDs never substitutions, nullbounds/no cursor; historical no cursor regardlesstrigger. Preserve FIX232 safe attribution (unsupportedmulti-history/session/child join is blocking ambiguous, not terminalskip to advance).
- Global S=EVAL_SCAN(default300) candidate/source-check cap AND per-target cap, not scan×targets; ancillary bounded metadata/registry/hop reads not sold as hard bytequota. Metadataoverflow/global exhaustion/uninspected never falseempty. One sourcevalidation inflight/max5retained selected payloads/SAMEmax5case-metricjobs; release actuals/raw Task/native payload when work done, retain only safeCaseScore/diagnostic/stat/source-summary needed forrecord. No biglist of unsampled actuals/history/finals, no offloading corebusiness toanothermodule. Existing5000event and400000accepted-view caps/no truncation; AFTERfetch acceptedbudget not prefetchbytes/RAMguarantee, no unsupportedDBoperator invention/install.
- Deltaclassifies complete bounded population evenafterN found, judgesONLYselectedN; unselectedeligible validated thenreleased. Historical canstopatN, honestunknown eligible_total/uninspected. sample0 all eligiblewithinbounds. Exact counts/shortfall/E0/minimum/status perD3/D4, no missing→0 or fake selected-source errors for unselectedterminalexclusions. N desiredmax not fabricatedquota; lowminimum/qualitypass separate.
- **B exact D4 table:** only enumerated demonstrable absent/incomplete-unambiguous/unsupported/oversize evidence terminaldispositions permitcutadvance after fullclassification. Durable minimal excludedTaskID+literalreason INTERNALaudit, providercounts only/no newunselectedID/publicQualityprojection. Ambiguousscope/subject/root/session/pair/multihistory, unresolvedlegacy, unknownvalidationclassification, snapshot/I/O/timeout/overflow/uninspected, judgeNOT_EVALUATED/coveragefail/failure, prewritecancel ortrackingfailureBLOCK. Splitumbrella codes asneeded; no broadexcept→terminal/no arbitraryconditionweakening. Unsupportedstate beyonddeclaredmatrix→BLOCKED/question, not silentlynewterminalclassification.
- E<Nincluding0onlyhonestfullyclassified outcomes perapprovedmatrix; no_activity vs no_eligible distinguished, numericmeasurementwithexclusions labelled measured_with_exclusions/low_sample asappropriate. Emptyoperationalresultnotnumericquality0, unchangedC01numericpredicate excludes. Poorqualitynumeric0cancomplete/advance. Currentpercaserubric0|1/metricfloat typesnotexpanded/rounded; no dummyprofile/v5/store/schema bypass.
- Preserve SAMEcanonical ContextVars/sink/nativeSDKrecordcontainment/usageforwardonce/latch/cancel/drain/ownership/timings/progress-beforefinish/B-context→groupUUID→TaskA→metric. Prewritehealth+durableevent, canonicalresult+markerwrite ACK before reportedflags. LaterlogfailuredoesnotundoACK; write-inflightcancel/ACKloss isunconfirmednotproofabsent, rereadtruth. No perfectatomicity/exclusivecrossreplica/actualbilling guarantee, no secondscorewritejustfortiming. Trackingfatalstopsnewjobs/groups/commitsnotstarted; priorACKtruthretained.

## Tests first / evidence required

Fresh guarded FULL144baseline afteracceptedFIX BEFORE implementation; actual red→green for new selection/delta/B behavior, no inferredbaseline. Real pinned SDK/converter/registry/bridge with fakejudges/collections only; existing offline_runner preimportguards/env-i/-I-S-B/no .env/plugin/telemetry/externalprivatefile access. Existing pytest fallback only, no package install/newvenv.

Blocking integration tests must call ACTUAL run_sre_quality_eval publiccommand, not just construct Selection/privatehelper toclaimwiring: target→scopeexactmarker→differentperTargetwindows/commoncutoff→same nativejobs→ACK→nextcut; firstrolling7d/retry/matchingvsotherScope/type/legacyambiguity; historical/IDs no markertriggerbypass. SeededNeligible beyondmissing source, numeric0NOTreplaced/judgeNoneNOTreplaced, shortfall/E0/sample0/fullclassification/Baudit counts; unknown total vscomplete, independentpartialtargetsuccess, globalcap/budget/release actualpayload/no unselectedjudges. Sourceambiguity/subject/homonym/alias/pairedID integrity; ALLD4classes cancommit truth table. Concurrent inprocesssameTargetreject/differentTarget, cancel/reset/ACKloss/late-loghealth/failedwrite/max-to. Prove previous five fixes/144functional coverage preserved, no silent skip/xfail/deselection/assertion drop; node delta/maps actual.

Full retained/new feature+SystemAgent suite afterwork; actualADKusagebridge/logprivacycanaries/operationfatal latch, canonicalvalidator/history/statistics/nativecoverage. Static imports/refs/compile withoutbytecode/JSONresource+monorepo helpers;83mappedretiredpaths remain physicallyabsent/no cachescleanup. Wheel onlyif EXISTINGtoolingpermits; missinghatchling/build explicitNOTbuilt, noauto-install. Verify approved270metadata/corehashes/fixedJSON/protectedREADME unchanged. Do NOT copy real216–218captures; synthetic shapesonly.

Productcheckpoint/localtaskprojection/result records exactcommands/exits/baseline/red/green/full/nodeinventory/changedpaths and unmetassumptions. Distinguish localfilepersisted/fakeDBACK/actualDBNOTRUN/testedvsassumed/commitNONE/physicalroutingUNKNOWN/operationalserializationUNKNOWN. Markonlyassignednewtasks whencriteriaactuallymet; no retroT125–T130T135orfeatureacceptance claim. Return ONE terminal DONE/BLOCKED233, boundedtruthfullimitations. Do not automatically open nextassignment ordeliver.

## Write scope / protection

Businesscode ONLY agents/system-agent/tools_sre_quality.py. Fixed adjacent sre_quality_eval_config.json normallyunchanged; no scope for rubric/model/threshold/sample edits. Active helper sre_quality/{observability,persistence,evaluation(stats)} and eval_environment/check_eval_runtime only if DIRECTLY required by assignedcriteria, no duplicate ContextVars/stats/model or broadrefactor. Keep existingcanonicalmodel/schema4/optionalprofiles/enumvalidators/history/currentcollection; useprivate rawmetadata slots perC03. No active legacyimports/compatwrapper.

Tests SystemAgent test_sre_quality_* + offline_runner/sre_quality_support and retainedhelpertests asrequired forcoverage; preserve test_tools.py realbridge (no unrelatedagent modules). Docs agents/system-agent/README.md and existing probe/toolREADME ifdirectlyaffected; localfeature spec/plan/tasks/checkpoint/result forCR015 only. ROOTREADME/protectedboilerplate/agentinstruction/tools/runner/API/frontend/infra/SDK sourceofflimits. Preserve all unrelateddirty/untracked/ignored/localpilots andprevious83removals; no recursivecleanup/reset/stash/deletion ofotheruserwork. targets.json alreadyremovedbyexplicitapproval, don'trecreate/migrateprivatecontents.

Environmentexisting /tmp/sre-system-dev-venv270approvedpins only; no actualenv/credential/.env/privatefile inspection orhashes, no realDB/API/provider/model/artifact/network, downloads/packages/newvenv/globalPython/CallAgentenv changes, services/start/restart/cron/deploy, ADO/commit/push/PR. Auth/ownerhardeningISS017deferred; servicecrossownerpolicyunchanged; CR013pausedloggingfixisnottracing. Missingdependency/context or needtoweaken criterion→BLOCKEDwithsafeevidence, notinstall/improvise/loosen.

## ACK / continuation harness

Send ACK before starting as protocol requires; link_send ends that turn. Admiral will record ACK and send SAME233 ANSWER continuation immediately, no new gate/scope. Do not count ACK as actual execution/progress. On that continuation execute tools/baseline/implementation untilterminalresult, not anotheracceptance-onlyreply. No polling/restart; no need intermediate linkmessages that strand work again. User may ask progress; answer evidenceonly.
