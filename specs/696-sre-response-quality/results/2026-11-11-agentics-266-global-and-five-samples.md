# ANSWER696-agentics-266 — persisted global and all5 sample scores

Worker ANSWER266 saved before acceptance judgment. ANALYZE only; actual evaluation USER-launched, no re-evaluation/source replay/model/judge/agent calls. Actual target **dev-alopezfranco-agent** (not assumed Gast). RepoHEADf42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e/feature/696-sre-response-quality/indexempty; preexistingUSERMREADME+Dotheragent.env+Mtargets metadata preserved; no other-env body access. Source operational results not private source cases/rationale/capture contents.

## Worker actual4 bounded reads, clients closed

DirectMongo/maxTimeMS5000/connect-selection-socket5s/connectFalse/retryReadsWritesFalse; no wrappers index writes/SDKimports.

1. 2026-11-11T13:39:41.655026Z exact a2a_tasks.tasks{id:b3e411a2-120c-4910-a0b0-5692e973d47d}, projectionid/status.state/timestamp/metadata.agent. Proveddev-jcorujo-agent/A2Acompleted/timestamp2026-11-11T11:39:06.956579Z BEFOREterminalread.
2. 13:39:41.658359Z sameID+expectedagent boundedfirstterminalstatus.message.parts.text server$substrCP<=65536chars/inmemoryoperationalwhitelist/discardunknowns/no bodyfile/hash. BuiltinSRE/target_history/comparisondeferred/ONEresult/dev-alopezfranco-agent/agent/generic2.8.0/**measured,n5,sample_sufficienttrue,persistedtrue,checkpoint_committedtrue,selectionmonitoring_delta**. duration188.653s/~3m9s, errorTargets0/blocked0/no unavailablemetricIDs. Provenrun**44ea35672e5e458b94bf095744d8e700**.
3. 13:39:41.670395Z strictcanonicalagent_logs{task_id:TaskB,logger:sre_quality.tracking,tracking.version:1}, operationalnestedprojection/timestamp+sequenceDESC/limit100. **100rowsCAPREACHED, notexhaustive**. ObservedtargetsubsetONLYactualtarget/run; terminalONEresultindependentlyprovesreportedrun scope. Seq134/target_finished11:39:06.924195Z/measured,seq133/persistence_finished11:39:06.914512Z/persistedtrue/checkpointtrue. Cumulativecase_metricstarted10/finished10/failed0/quality5+hallu5; wrapperLLM25started/25finished/0failed, notexactproviderrequest/retryguarantee. ALL10case_finished eventswithinboundedsubset/score_availabletrue.
4. 13:40:20.236119Z exacta2a_tasks.agent_eval_results$match{eval_run_id:44ea35672e5e458b94bf095744d8e700,target:dev-alopezfranco-agent},limit25,explicitglobal+numericnestedprojection. ONEv4document/stored_ui_case_count5/bothmetricdistributionn5/profilegeneric2.8/offline_log/timestamp_iso11:39:06+00:00/window2026-11-04T11:35:58.282880Z→2026-11-11T11:35:58.282880Z/min_sample1. Server$map+$slice25ui_detail.cases->ONLYeval_id+two numericmetrics; separate$mapcase_diagnostics->ONLYeval_id/fiveknownnumericrubricIDs/missing-unavailableIDs/knownper-metriceval_status. NOwholecases/raw_eval_history/ui_detail/actuals/config/rationale/judge_diagnostics blob/SourceTask/Session/Event/artifactquery.

## Actual persisted values

Global rubric_based_final_response_quality_v1=0.8800000000000001; hallucinations_v1=0.813876669925057. Matchterminal; fmeanall5matchesbothglobalswithin1e-12/denominator5each. No saved rounding or new grades.

Ordinal is stored UIarrayorder, NOTchronologicalfinishing/sourceTaskquery. UUID is explicitalready-persisted eval_id=c.task_id mapping, no universalInvocationFKclaim.

| # | stored SOURCE_TASK_UUID | Q | H | fidelidad_a_evidencia | storedSDKstatusQ/H |
|---|---|---:|---:|---:|---|
|1|36b03724-95d3-4f72-bcf0-68b34ed36f37|0.8|0.4375|0.0|1/2|
|2|c4a4fe4d-afe8-4ce8-b673-b542f16422a8|1.0|0.967741935483871|1.0|1/1|
|3|0ffdf75d-bbfa-48e8-91b2-828aa6afbc18|0.8|0.9166666666666666|0.0|1/1|
|4|c65f6f5a-3e15-4a49-8ac4-31c4881805f0|1.0|0.9696969696969697|1.0|1/1|
|5|4a25870f-0ab8-4a22-a056-2191249e91fa|0.8|0.7777777777777778|0.0|1/2|

ALL5remainingfourrubricsrespuesta_relevante/seleccion_herramientas_adecuada/suficiencia_de_evidencia/manejo_errores_dependencias=1.0each. Missingrubrics/evidence_unavailable/judge_unavailableEMPTYeach. Allnumeric/status/rubricsstored, notLLM-generatedexplanations. No privatecontent/rationalewhyread.

## Source semantics / decision caution

Q+H0..1/HIGHERBETTER. InstalledSDKHallucinationsV1Evaluator259–268 describesSUPPORTEDorNOT_APPLICABLEsentenceaccuracy;541–576positive1/negative0+means. H0.8139 isNOT81.39%responseswithhallucinations/notglobalprobability/no inferredliteralclaimcounts. RubricBasedFinalResponseQualityV1Evaluator232–254 defines0..1/1completeadherence. Legacyjudge_policy197–209changespromptpolicyonly/notformula.

SDKeval_metrics37–40enum1PASSED/2FAILED,get_eval_statusllm_as_judge_utils53–56score>=threshold. ActualstoredthresholdsQ0.7/H0.8: Hcase1+5below0.8, allQ>=0.7. BUTbothmetricsareobservation_metrics inthispersisteddoc/profile/calibration/deferredcomparison, notvalidproduction/globalcaseverdict/benchmark. SDKthresholdFAILED is notexecutionerror/unavailability. Currentmin_sample1explainsn5sufficient, notstatisticalrepresentativeness.

**KnownISS010R10:** legacyto_eval_resultui_detail.cases.passedhardcodedTrue794–797, deliberatelynotfetched/treatedasgrade. OverallDTOpassedalsoobservation-onlynotdecision. Do nottellall5approved. This limitation was previously recorded; notnewfeaturecodebugfixauthorization.

Sourcepaths relativetools/sre-response-quality:
- sre_quality/command/log_eval.py416–425asyncgather/taskpairing;500–624score_executions nativeCaseScore+metrics/status/rubrics;723–757mean/globalwriter/c.task_idmapping;776–827summary/thresholds/observation/UIcaseeval_id/metrics/diagnostics;794–797passedplaceholder.
- sre_quality/evaluation/window_stats.py65–86CaseScoreidentity;132–145fmean;216–247aggregate_window AVAILABLEmetricvaluesONLY/NoneomittedNOTzero;149–165rubricmeans.
- sre_quality/command/runner.py154–174measuredstatus/n/sample;230–258persist+selectioncheckpoint;396–407terminalshape. monitoring_delta checkpointtrueexpected, unlikepriorTaskIDsfalse.
- sre_quality/observability/eval_tracking.py37–42TaskBcorrelation/136–159canonicaldocschema;log_eval435–477casefinish/score_available+SDKstatus.
- sre_quality/evaluation/adk_scoring.py33–45observationmetricsexcludedverdict;eval_profiles/generic.jsonrubricdefinitions/thresholds/observation/calibrationnote. InstalledSDKsourcesreadtextONLY/noimports/execution.

No new source/file/model/SDK/eval/agent/judge/replay/API/auth/discovery/provider/resume/cancel/retry/index/operatorDBwrite/service/Git/pkg/config/cache/cleanup/ADO/deliveryactions or costquery/cost0claim. No rawcase/resulthelpersfileswrittenworkerrepo. NativeCR01415/16PAUSED/T135OPEN; numericalanalysisofUSERexistingrunonly. ANSWERthenSTOP.
