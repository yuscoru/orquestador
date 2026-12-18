# ASSIGN696-agentics-254 — CHANGE CR018/T145 Gast config + offline validation ONLY

```yaml
protocol_version: '1.0'
mode: IMPLEMENT
feature: {ado_user_story: 696, slug: sre-response-quality}
source: {artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality}
assignment: {kind: CHANGE, change_ref: changes/CR-018.md, ado_task: null, spec_tasks: [T145]}
repository: {name: soarplus-agentics, path: /root/soarplus-agentics, branch: feature/696-sre-response-quality}
worker: agentics
objective: Add ONE explicitlyapproved enabledGastagent/generictarget tolegacyconfig/version2.7.0, prove offline selector/loader compatibility, preserveallothercode/runtime. NOrestart/evaluation.
contracts:
  provides: [{name: legacy-target-configuration, consumer: Agentics-configuration.load_targets-EVAL_TARGETS-commandrunner-SystemAgent, reference: changes/CR-018.md}]
  unchanged: [C01,C02,C03,C04,C05,C06,C07,C08,C09]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
```

ADOtasknullintentional/updatefalse/no fabricateditem/trailer/manualcommit. UserapprovedconcreteCR018delta **«si apruebo, cuando me diga que esta levantado yo lanzare la evaluacion de nuevo»**, record results/2026-11-10-user-cr018-approval.md. This grants T145normalconfigurationimplementation ONLY, NOT relayedown-rolepermission tostop/startservice or triggeractualevaluation. UserwillrelaunchAFTERexplicitactualreadinessnotice. NativeCR01415/16codingPAUSED.

ReadFULLapprovedchanges/CR-018.md, FR-O01exception/FR-O02+SC-O02/spec, CR018plan/tasksT145T146/contractsbaselineannotation,253analysis/ISS030/manualconsistency, ownrepoAGENTS/constitution/scopedrules. ALLacceptancecriteriainthoseartifactsapplyunchanged; thisenvelopeadds executionbounds, not shortened/softenedacceptance. No newprofiles/judge/metric/alias/allowall/hotreload/API/SDK/runner/attestation changes.

## Exact delta / source baseline

Onlyexisting `tools/sre-response-quality/targets.json` modified:
- manifestversion2.6.0→2.7.0.
- AppendONEexactentry specifiedbyapprovedCR018 (includingitsliteralnote): targetgast-agent,target_typeagent,profilegeneric,enabledtrue. Use canonicalreal/app_namegast-agent,NOTlogicalGastAgentalias.
-19total/18enabled,all18oldentryobjects/order/content unchanged, alloldmetadataexceptversion unchanged. Minorversiondocumentarynotruntimeparserrule. Existinggenericprofile2.8/5rubrics/noGastoverride unchanged; no newprofile/override/model/threshold/min_sample.
- EnabledGastalsojoinsnormaldefaultALL-enabledlistwhenrequestomitseval_targets; test/disclose that ratherthanfalselyclaimonlydirectGastaffected. No scheduler/Job/cron/deployment/actualevalstartedhere.
- ApprovedFR-O01exception means **103OTHERlegacyfilesremainbyte/mode exactf42+ONEauthorizedtargets.jsonnewconfigversion/hash**. DoNOTclaimall104stillf42afteredit. Old2367182baseline/stash5dab7…/252104proofshistoricalimmutable; no7608candidatebody/recoverypackageoverwrite. C09profiledoesNOTincludeAgenticstargetsJSON, so installedprofile/routing/helper/pilotunchanged.

## Preflight BEFORE write

Proveownrepo/branch/HEADf42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e/indexempty/onlytrackedrootREADMEdirty(hash29bcc25…untouched), targetscurrent2.6.0/7182B/SHA857128d0acc24627ff575fdb9bda09abdd5b780b5a2f05c10434465d3d6644e7/exactf42/18entries17enabled/Gastabsent. Stopifdrift/unexpectededit/collision, don'treset/snapshotoverit.

Preserve103otherlegacybyte/modef42/currentnative13additionsabsent/stash5dab7ec9b6b2bade605f3ede39bfab79417431c7/priorentries/sealed236143/closed237239242245246248250+252frozenresultfiles. **252startup.log isLIVEprivateappoutput andmayappend; METADATAONLY, no bodyread/hash/copy/no falsemtimefreeze.** Oldstoppedstartup.log(s)metadataONLY. No privatekey/.env/procenv/argv/capture/rawlogs/sourceTask/session/Event/businessbody read/probe.

Read-onlycurrent270pins/core4/package30/publicmetadata5/loader7/C09profile7482df2f603688cb562dd13d03047ce8b1d21cdd7c22942132fb4b38d76c835ff00b/pilotcccbd46479d60a2d6bce36135d750a8fcec94eebf3eef21e07f6f2d49432b652/helper605fd7745b4f405679c7492ebe7f2c8789e781770514c01c6ce3187ac65f2f79/testsb4363cfe2ebf627bc1f113f21680364b726ccb3c595ebe97d434659ce0316ae9 unchanged. No actualcurrentverifier/context/probe/SDK/pilot/runner imports required/allowedforconfigtest.

Read-onlyservicemetadata expectedSystemDev8080PID1222580/start76601552, frontend3000PID18572/start13401168/API8000PID16661/start13344945UPunchanged. NoHTTP/DB/userrequest replay/stop/start/signal. SourceJSONchangewon'trefreshcachedoldEVAL_TARGETS inliveprocess; usermustnotbetoldnewGastavailableuntilT146actuallyrestarts/readinessaccepted.

## Writes/projection ONLY

- Exacttargets.jsondeltaabove, minimaldiff/version+append; no reformatofoldobjects/comments/notes or unrelatedREADME/source/profileedits.
- NEWabsentownrepo0700 `specs/696-sre-response-quality/.recovery/gast-target-254/`, privateoutputs0600. Maystore exactbefore/newpublictargetJSON/hash/scopeddiff+guardedstdlibtestfixtures/runner/auditor/logs/nodes/NEWlocaldelta spec-plan-tasks/checkpoint/result. Existingcanonical/nativeplans/tasks/checkpoints/oldresultsNOTrewritten. NewprojectionkeepsT145/T146IDs/referenceglobalauthority/history, nofakeSpecKit/ADOtools/optionalcommithooks.
- No otherproductionfiles/newprofiles/overrides/SDK/runner/helper/pilot/package/interpreter/cache/.pth/env/requirements/API/frontend changes, no Git/index/refs/stash/mancommits/push/PR/ADO/deploy. ActualexpectedtrackeddirtysetAFTER: preexistingrootREADME+authorizedtargetsONLY.

## Actual offline regression/validation

1. Write meaningfuldocumentedstdlibtest(s) FIRSTshowingold18manifest/actuallegacyloader-selectorpathdoesNOTadmit requestedcorrectlegacystringlist["gast-agent"]. NewregressionexpectedadmissionmustsemanticFAIL(notmissingfile/import/setup), withactualnodes/exit/log BEFOREJSONedit. WrapknownValueErrorintosemanticassertifneeded, no actualSystemAgent/evaluatorSDK/rootcall. Existing18metadataispublicsourceconfig, notsource/userpayload; maycopyintoownedprivatefixtures.
2. ApplyexactapprovedJSONdelta, rerunactualgreen/fullscopedfixturechecks: strictJSONparse/schemafields/uniqueexactenabledidentity/new19/18counts/version2.7.0/newGastagent-generic, old18objects/order/content+allmetadataexceptversionunchanged, no extraentries/oldenableflip. Verifynewnoteexactapprovedliteral/noinventedGastactivity/evidence/calibration.
3. Execute AST-extractedACTUALpure load_targets withcontrolledmanifest andACTUALsource selectorvalidationblock withstdlibcontrolledstate/targetfixtures, not atoyreimplementation. PositiveGast/Jira/existingplaybook/defaultALL18includesGast; negativeunknown/scalar/empty/duplicate/typednativeobjects/GastAgentlogicalalias/disabledoldtargetstillreject peractualoldsemantics. No changingproductionvalidator/configloader/profilebehavior togreen. GenericJSONprofileversion2.8/rubricmetadata/hash/overrideabsence preserved, no model/judgecreation/import.
4. Python-I-S-B/env-i/newguardedstdlibfixtureharnessONLY (network/DB/model/privateenv/outsidewrites/SDKsite imports deniedBEFOREtestcode), existingPython/nodeps. AlltempfixturewritesONLY254workspace, no closedworkspacefixtures/logoverwrite. Inmemorysyntax/docsaudit forALLnewPythonhelpers/tests/auditor: meaningfulpurpose/contracts/privacy/active-sourcevsconfig-cached-at-importprotectioncomments/docstrings. No productPython edits or testingactualapp/preflight/currentguard/SDK/evaluator/pilot/runner. No full357/78suiteclaim unlessactuallyallowed+run(theyaren'tneededhere).
5. Logactualred/green/fullnodes/counts/exits/times/noskip/xfail/deselection/substitutedsetupred; preserveactualoriginalnegativecases. Ifexistinglegacysemanticsdifferentfromplan/criterionuntestable, stop/reportexactgap, NEVERloosencriteria/allowtypedobjects/unknowns/aliases.

## Postreadback / terminal outcome

RecordactualnewtargetfileSHA/bytes/version2.7.0/counts/entry, minimaldiff+old18equality/sourcebaseline103+fileexception, genericprofileunchanged, allprotectedruntime/code/stash/seals/rootREADME/Gitstate/servicemetadatastable. SourceconfigurationUPDATED butlong-livedSystemDevEVAL_TARGETScachedoldlist UNTILT146—don'tclaimactualGastreadiness or functionalscoreevidence. UserfailureTaskBunchanged/nocost0statement/unverifiedexactcausepreserved.

ONEterminalDONE/BLOCKED254with written/validationrun/pass/persisted/mancommitsfalse/pushfalse separated, NEWproductcheckpoint/resultpaths, hashes/nodes/logs/docs/protectionproof. STOPafterterminal; no keyread/DBtrackingagain/actualGastsourceinvoke/model/eval/HTTP/DEVAPI/discovery/service/restart or automaticretry. ActualT146windowrequiresacceptedT145+NEWactualdirectLOCALAgenticsuserpermission+separateassignment; old251startgateconsumed252. Admiralwillcoordinateconciselocalquestionthenexactrestartscope. No longcopyblockneededbyuser.

Protocol ACKfirst; admiralrecordsandIMMEDIATELYsendsSAME254continuation toactualtools; no extraACK-onlyidle. No unassignedfollow-on/revivepausednativefeature. UserawaitsexplicitupnoticeafterlaterT146beforeUSERrelaunch.
