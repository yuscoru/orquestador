# ASK696-agentics-267 — ANALYZE only: persisted human-facing judge explanations × policies

USERasks extend developer report to interpret existing scores using our judge policies, detailed rubrics and stored judge explanations. Report: /root/soarplus-dev-orchestration/specs/696-sre-response-quality/reports/2026-11-11-dev-alopezfranco-agent-informe-developer.md. Existing266readback accepted; this is a NEW bounded text-diagnostic permission, not new scoring/replay/agent/pod/sourceTask access.

## Identity / allowed scope

Already-provenTaskB b3e411a2-120c-4910-a0b0-5692e973d47d / run44ea35672e5e458b94bf095744d8e700 / targetdev-alopezfranco-agent / generic2.8 / fivepersistedcases. Read exactsameONEresult only. SourceUUIDs inordinalstoredorder:
1.36b03724-95d3-4f72-bcf0-68b34ed36f37
2.c4a4fe4d-afe8-4ce8-b673-b542f16422a8
3.0ffdf75d-bbfa-48e8-91b2-828aa6afbc18
4.c65f6f5a-3e15-4a49-8ac4-31c4881805f0
5.4a25870f-0ab8-4a22-a056-2191249e91fa
GlobalQ.88/H.813876669925057;Q[.8,1,.8,1,.8],H[.4375,.967741935483871,.9166666666666666,.9696969696969697,.7777777777777778];R2fidelity0rows1,3,5/other4criteria1all5. No changinggrades/labels/statuses.

ANALYZEonly/ownAGENTSconstitution/HEADbranchdirtyprovenance(no privateotheragent.envbodyread/hash/diff/export/source/restore). All deliveryfalse, no implementationACKneeded;returnANSWER267andSTOP. No files/rawdiagnosticcaptures writtenworkerrepo, no private-content hash/outputlogs.

## New explicit read allowance and privacy boundary

Read only persisted **human-facing evaluation justifications**, verdicts/labels and limited supporting/contradicting evidence excerpts attached to these exact5cases in raw_eval_history.case_diagnostics[].judge_diagnostics. NOwholeblob/Taskhistory/sourceTask/session/Event/artifact/privateAPI/provider/debug/agentlogs/credentials. No chain_of_thought/reasoning_content/internalmodelthoughts/signatures/rawprompts/deliberation transcripts toread/transmit/persist. Existing rationale fields are permitted as evaluation explanations, but return **brief high-level evidence-based summaries**, not raw rationale chains or wholesale quotations. If a text includes step-by-stepprivate/internalreasoning, omit thatportion andsummarizeonlystatedconclusion/criteria/evidence.

The USERrequestsinterpretation, notsourcebusinesspayloadsharing. Credentials/keys/emails/customer/IP/host/entityidentifiers/businessquotedcontent mustnotleaveworkingmemory; minimize/anonymizeexamples. PublicAPI/schema/toolpropertynamesmayberetainedonlyifnecessaryandnonsensitive,notassumedcontext. Use SampleN+storedsentenceindex references, not businessidentities. Keep actual recorded verdict vs policy-based analystinterpretation vs unresolveddisagreement distinct. Don't inferagent.py/domain/architecture/functionalityfromnamesorjudgeprose.

Ifonlygenericaggregateboilerplate/noauthoredrationale isstored, SAYSO; neverreplaceitwithinventedjudgeexplanation. Especiallyverify qualityper-invocationrubricrationale mayitselfbeSDKmeanboilerplateafter3judgesamples. Human-facingtextmaycontainsourcequotes;returnno raw payload/capture/files orrawLLMoutput. No new SourceTaskquerieseven toresolvecontradicting_excerpt/referenceambiguous. No new scores or automaticcorrectedclassifications.

## Source-first policy / schema evidence

Admiralreadtextverifiedcommittedf42unchanged:
- sre_quality/evaluation/judge_policy.py JUDGE_POLICY_VERSION1.12.0. Hsegmenter=SEGMENTATION_POLICY+OUTPUT_POLICY+native;Hvalidator=VALIDATION_POLICY+RELIABILITY_POLICY+OUTPUT_POLICY+native. Qprompt=OUTPUT_POLICY+RELIABILITY_POLICY+base+QUALITY_REVIEW_POLICY. Promptinjectionperinstance, no relabel/scoreformula change.
- sre_quality/extraction/output_evidence.py OUTPUT_POLICY / OUTPUT_EVIDENCE_VERSION1.0.0: finalstatusmessagevsagent-authoredpublicationrequestvsactualpublicationresult,echo/metadata notindependentsupport.
- judge_diagnostics.py rubric_diagnostics containsrubric_id/score/rationale_available/rationale. Hcapture containsversion2.0.0/text_policy/span_unit/judge_policy_version/steps[{index,score,status,labels,sentences[{index,label,sentence,rationale,supporting_excerpt,contradicting_excerpt,...availabilityflags}]}]. Ignore ALLhashes/spans/unneededpayloads.
- log_eval.py416–477 captured[index] {version,text_policy,eval_status,rubrics,hallucinations};535–609 evaluatorpolicy+capture+percaseaggregation;814+serializecredentialredacteddiagnostics. Sourcecodeonlynotexecution.

Verify exactauthoritativefieldpaths/sourceSDKlabelsetsandaggregationbeforequeries. QualitypolicyversionmaybeNOTpersisted;don'tclaimitissnapshottedifonlycurrentcodeprovesit. Hstoredjudge_policy_versionmustbequeriedsohistoricalrunvs1.12currentmismatchnotassumedaway. Rawstoredlabelsremainasrecorded, no silentpolicy-basedrelabel.

## Bounded Mongo reads (<=8, exactprovenrun+target, maxTimeMS5000)

1.Structural/scalarprojectionfirstfromONEexactdoc,server$filterfiveUUIDallowlist+$map. Only metric/rubricIDs,numerics,version/text_policy/rationaleavailability+textlength(nottextyet),Hstepscount/storedlabelcounts/sentencecounts/score/knownstatus/storedpolicyversion. Serverexplicitprojectionneverwholecase_diagnostics/judge_diagnostics/ui_detail/raw_eval_history. Arraycounts firstdetectcapneeds, no unboundedrawprivateblob.
2.Afterstructureproof readboundedselectedtextfields ONLY. Q:5knownrubrics/case, rationale substr<=6000chars each/max5cases. H: perstepmetadataALLstepswithinreportedboundedcount; select atmost8negative/contradictory/disputedlabelsentences+atmost2supported/NAcontext examples percase, whitelistedfields index/label, sentence<=1200chars,rationale<=3000,supporting/contradicting_excerpt<=1200each. Needselectionserver-sidebeforeclient,no wholesalealltext. Total projectedtextbudget<=1MiB; enforce/reporttruncation/caps. Canuseadditionalexact-casequeryfornecessaryselectedcandidatewithin8querycap, notreadallsourceclaims. Reasons notresolvedbytextcap mustremainUNKNOWN.
3.Score arithmetic use ALLstoredmetadata labelcounts/step scores, notpartialtextsample. ExplainHsampledenominator/steps/positiveSUPPORTED+NA vsunsupported/contradictory/disputed/unknownsourceSDKhandlingandnativeaggregation, verifyequalsalready-storedH withoutchangingit. Ifmetadataavailabilitypreventsreconstructexplainlimitation.
4. Return onlysafeconcisehigh-levelsummaries+smalloperationaltables(no rawrationale dump),actualquerycounts/UTC/caps/truncations. No watcher/poll/model/judge/SDK/runner/agentimports/networkAPI/auth/discovery/Taskinvoke/replay/resume/cancel/retry/index/operatorDBwrite/env/key/DBURIoutput/tests/pkg/source/config/Git/services/cleanup/deliveryactions. ExistingdirectreadonlyMongo bootstrapas266, no wrappingensureindexes.

## Needed ANSWER267

A. Policyprovenance: actualstoredHversion/output-diagnosticsversion/availabilityforQ; source/currentvsrunexactproofdistinguished. Explainpolicyblocksoperationalcriteria withoutclaimingallrelevantclausestriggeredineverycase.
B. Five-case table: Qrubricrationale authored/aggregate/absent; shortcriterion-specificfailure/successgroundsforR2(andother4onlywhenrelevant/possiblejudgepolicyissue); Hsteps/ALLlabelcounts/nativecountdenominator+scorematch. No infercountsfromfractionsalone.
C. Per-case brief example mapping **whatjudgeexplicitlyrecorded → applicablepolicyclause → analystinterpretation → limits**. Prioritizecases1,5,3/contrast2,4. High-level conclusion/evidence only, no chain-of-thought orfullsentence/rationale/sourcepayload. Includeifjudgerationaleusesunsupportedvscontradictorywrongunderpolicy asPOTENTIALdisagreementNOTprovedwithoutfullcontext. No claimingcauseofQfromHwhereQrationaleunavailable;independentcorroboratingsignalclearlylabelled.
D. ExplainwhyQfidelity0can coexistHhighlegitimately/differentgranularity, andwhetherqualitystoredexplanationsactuallysufficienttosayWHY0here. Ifonlyboilerplate, distinguishnativeboilerplate/rationale_availableflagfromgenuinecaseexplanation. Honestlimitsnotinventedreason.
E. Developerquestions/specificrubricrefinementspromptedbyactualsafeexplanations, conditionalnotnewrequirements/sourcecodefix. No inspection/reconstructionactualagent.pyorpodversion.

Ifasurprise/defectafterplan emergesrecordsafeissuefindingFIRSTtoadmiralANSWER(no workerwrites) forclassification;doNOTpatch/reportcorrectedscore/re-eval. KnownISS010R10passedTrueplaceholder+historicalSDKaggregateexplanationriskalreadyrecorded,no duplicatebugassumption.
