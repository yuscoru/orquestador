# ASSIGN696-agentics-245 — CHANGE CR017 / T143 OFFLINE verifier ONLY

```yaml
protocol_version: '1.0'
mode: IMPLEMENT
feature: {ado_user_story: 696, slug: sre-response-quality}
source: {artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality}
assignment:
  kind: CHANGE
  change_ref: changes/CR-017.md
  ado_task: null
  spec_tasks: [T143]
repository: {name: soarplus-agentics, path: /root/soarplus-agentics, branch: feature/696-sre-response-quality}
worker: agentics
objective: Implement exact approved local runner content reference in DEV pilot with actual regression-first offline evidence, preserving installed runtime/legacy source. NO SERVICE START/REAL PREFLIGHT.
contracts:
  provides: [{name: C09-dev-local-runner-reference, consumer: Agentics-integration-pilot-dev_pod-startup, reference: contracts.md#c-09-dev-local-runner-reference-cr-017-approved2026-11-10-user-si-apruebo}]
  consumes: [{name: approved-local-content-profile, provider: orchestration-CR017-review, reference: changes/CR-017-runtime-reference.candidate.json}]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
```

ADOtasknull intentional because userwithholdsADOupdates; no fabricatedworkitem/task/committrailer or delivery. Approveddelta record inCR017/spec/plan/tasks/C09 and results/2026-11-10-user-cr017-delta-approval.md. User here said **«si apruebo»** over exactverifier/offlinetestproposal, not servicepermission relayed. Normalcodeimplementation authorized byapproveddelta/assignment; actual next service startup requires user directly in YOURsession later plusseparateT144assignment. Existingpreviousfullwindow/stashgates doNOTauthorize an extra startup in245.

## Read authority / criteria not restated or softened

Read ownrepoAGENTS/constitution/scopedrules, global **changes/CR-017.md** in full, tasksT143/T144, FR-O01/SC-O01 in spec.md, privateC09 in contracts.md, CR017plansection, results/2026-11-10-cr017-consistency-and-review.md and your244source review/RECOVERY-RUNTIME-DECISION.md. ALL acceptancecriteria intheseartifacts apply unchanged; this envelope adds executionbounds only, not a smaller replacement. NativeCR014/15/16 coding remains PAUSED. Existing104legacy providerfiles muststaybyteexactf42.

CR017approvedmanifestauthority:
`/root/soarplus-dev-orchestration/specs/696-sre-response-quality/changes/CR-017-runtime-reference.candidate.json`
**7482bytes/rawSHA256df2f603688cb562dd13d03047ce8b1d21cdd7c22942132fb4b38d76c835ff00b**.
Profileid`soarplus-runner-0.1.2-local-content-2026-11-10-v1`/schema`soarplus_runner_local_content/1`/projection`admiral-review244-v1`/provenance`local_content_no_vcs_claim`. Copybyteexact tooperationalprofile; helperbinds expectedRAWDIGEST/profile ID explicitly. Do NOT use youruntransmitted8961B/d145JSON/regenerateexpectedfromlivepackage/editapprovalflag or drift approveddata. Do NOT manufactureVCScommit096/Nonebypass. No096profileapproved; even claimed096metadataalone cannot acceptwrong/unprofiledcontent. Interpret exact approved manifest checks fromCR017; if essential checkuntestable/impossible, reportSPEC/PLANgap beforeloosening, notinvent weakerpassingcriterion.

## Preflight / protection before any write

- Proveownrepo/branch/HEADf42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e/indexempty. ONLYpreexistingtrackedrootREADMEdirty; don'tstage/fixit. Recordpublicpilothash81c9ce5a90212984ac8a1472eb487962854a0a05d6aae86d68c0d37707e13d1a (ifdriftSTOP/reconcile).
- Revalidate current104legacyrawbytes/modes=f42/236exports, all13nativeadditionsabsent, stash5dab7ec9b6b2bade605f3ede39bfab79417431c7+parents/preservedoldentries unchanged, sealed236143/closed237239242evidence inventories unchanged (startup.log readNOTneeded/NOrawlogbody). Current270pins/core4/package30/publicmetadata/loaderdata matchapprovedprofile via READONLYstdLibchecks, no product/SDK/module import/site/.pthexecution. Dynamicreadinessnotclaimed.
- Recordsafe3000/8000originalPID/start/listenermetadata unchanged and8080down, metadataONLY/noHTTP/signals/start. No credentials/envsource read; previouskeysourceconfirmation irrelevanttoOFFLINE245. Ignore actualprocesskeyvalues, no .env/procenv/argv/logbusinessdata read/hashes/lengths/presenceprobe.
- ProveNEWhelper/profile/test/workspacepaths absent/collision-safe; noexistingfileoverwrite otherthanexactnamedpilotdelta. Ifunexpectedstate/missingmandatoryscope stopBLOCKED, not reset/snapshot/clean/renameuserwork.

## Exact write scope

OwnrepoONLY:
1. MODIFY `specs/696-sre-response-quality/integration-pilot/dev_pod.py` ONLY runner_checkdelegation/attestation-firstorder/safeprovenance/postimportoriginchecks describedCR017. NOeval/task/agent/model/businesslogic changes.
2. NEW `specs/696-sre-response-quality/integration-pilot/runner_reference.py` documentedstdlib-onlyfixedprofileverifier.
3. NEW `specs/696-sre-response-quality/integration-pilot/runtime_reference/soarplus-runner-0.1.2-local-content-2026-11-10-v1.json` byteexact7482Bapprovedprojection. Newdirectory ifneeded/ordinarypublicsourceperms0644; no userfilecleanup.
4. NEW `specs/696-sre-response-quality/integration-pilot/tests/test_runner_reference.py` documentedstdlibsyntheticfixturetestmodule (failcasehelpers canremaininthisfile; don'tsplitnewunapprovedmodules).
5. NEW `.recovery/runtime-reference-245/` withinTHISfeature,0700/privateoutputs0600, as scratch/fixture/testtemp/stdout/evidence/NEWactivecheckpoint-supplement. Repo-delta projection `spec.md`,`plan.md`,`tasks.md` may be NEWfiles inTHISworkspace, referencingapprovedglobaldelta/preservingIDs/history; doNOTregenerate/rewriteexistingnativefeatureartifacts/canonicalcheckpoint. Set feature-directoryenv ifeverneeded tothisnewoperationalprojection, not invent newbranch or renumberT143/T144. MissingnativeSpecKittools are reported honestly, no `/speckit.*`/ADOcapabilityinvented. Don't let a projection requirement silentlywidenwritepaths. Ifactualmandatoryrepo rulecannotbe satisfiedinthisboundedprojection, stateexactrule+permissionneeded.

No existingREADME/tasks/plan/checkpoint/results/pilotconfig/.env/installedfile edits outside1. No source/artifact/privatecapture copy or wholecheckpointarchive. NewT143implementationtruth is NEWworkspacecheckpoint/result, older242source supplement remains historical andisreferenced, notrewritten. NoT142/T144/T135completionrecord now.

## Validation — real offline red→green, no installedruntime execution

- Write regressorfirst. InitialsemanticREDmust demonstrate actualcurrentpilotrunner_check logic rejects approvedLOCALfixture (use AST-extractedfunction/stubbedstdlibmetadata/syntheticdata), not merelymissingnewhelper/importerror/brokenharness. Preserve exactnodes/commands/exits/logs and distinctnewtestdevelopmentfailures vs intendeddefectred. No realprivatepilot import/top-levelSDKexecution.
- Implement exactCR017/FR-O01/C09criteria; stdlib-onlyfixedcomponentverifier, notuniversalimportsecurityframework/redundantevaluator. Expectedmanifestdigestbinding fixedoutsideactualcontent. Pin30payload+publicmetadata/interpreter/limitedloaderSOURCEmetadata and paths; specialdirectURL/RECORDsemantic policy no URLhash/rawbody, exactsource/cachepairs/origins. Validation BEFOREcheck_runtime/agent/runnerimport, rejectalreadyloadedrunner/unknownrouting/ambiguousactivecandidates; safepostimportspec/file/cachedorigins beforeserving, no reload/eviction/customloaderbypass. Python site/pth alreadyrun beforeguard, no wholehost/270attestation or maliciousraceproofclaim.
- Synthetic fixture matrix EXACTapprovedCR017 list, including source/cache/resource/metadata edits/missing/extras, invalidprofile/version/provenance, magic/opt/header/source-less cache, pathescape/symlink/hardlink/casealias/duplicateactivepaths/planned+postimportorigin/preloaded/unknownrouting, RECORDtraversal/duplicate/extra/secretURLfilter, NoneVCSnever096/fake096wrongbytes, expectedNOTderivedfromfixture. Empty/unknownfixturepermissionsshouldnotbe silentlyskipped/xfail/deselected togreen. Isolatedstdlibfixturefactory may create its OWNpublicdummydata/cachebytes/canaries ONLY under245workspace; no copyingactualpackage into fixtures except approvedpublicprofilemetadata, no realcredential or businessrecord. No writingoutsidefixture tosimulateescape; useownprotectedcanaryinsideworkspace andassertnooutsidewrites.
- Runnewtestmodule(s) only via existingPython -I -S -B/stdlibunittest or equivalentlysafeexistingharness with preimport network/DB/provider/privatefiledeny guards. No SDK/google/runner/businessproduct/import `.pth`/normalpilot. May import NEWstdlibhelper under test, withdependencyinjection forsyntheticfiles; productionentryfixedexpectedprofile cannotacceptarbitraryenv/CLI `expected_digest`/skipflags. Testabilitynotpermissiontoaddruntimebypass.
- Compilemodified/newPython INMEMORY/read-onlyAST forsyntax/docstring audit; no pycachewriteinstalled/oldpaths. Fullnewfixturecollectionpass withactualcounts/nodeidentity/exits; no false claim357legacy/native144run orfeature/evalready. Existinglegacyfunctionalregressions/ISS027 tests are separatefuturephase, doNOTmodifyprovider/runnerhere.
- Meaningfulcomments/docstrings ALLnew/modifiedPython inclhelpers/tests explainpurpose/contracts/privacy/trust/provenance/membership/cache/importorder/origin/reasoncodes; notmechanicalpadding/minifiedcode orarbitraryLOCproof. Readability matters, preservecomments/historicalcases.

## Required postvalidation result / gate

Re-read pilotdiff exactscope, newprofilebytehash, helper/tests/doc-audit/node/log inventory, ALLprotectedsource/env/package/stash/236237239242/rootREADME/listenerstate unchanged. Newfilesexpectedmanifest noURL/secretbody/hash; no privatekeysource mode/contenttouched. Reportwrittenvsvalidationrun/passvsstatepersistedvsmanualcommitfalse/pushfalse. State8080STILLDOWN,3000/8000UPunchanged; no services/model/evalcalls.

ReturnONEterminalDONE/BLOCKED245 with newproductworkspacepaths, exactred/green/fullfixtureevidence, source/profile/workspace/protectedhashes, actualdiff/newfiles/failurelimitations. No unapproved ordinarybranchcommit/stage/push/ADO/PR/deploy/Gitrefs/stashapplying/cleanup,packageinstall/envSDK/runner edits/cachefix/replay/providercall/HTTP/DBoperatorquery. Ifdoc/spec/contractcriterion problem, reportcorrectly, neverweakenacceptance.

Do NOTstartservice or readprocesskey tocelebratepass. AfterterminalSTOP; admiral independentlyacceptsT143thencoordinates actualown-AgenticsUSERquestion fornextchanged-policyONEstartup andseparateT144assignment. Nohumanpermission inferredfromthislink orCR017admiralgate forserviceops. User canreplytoyourordinarylocalquestion later, no copy/pasteapprovalblockneeded.

Protocol: ACKfirst. AdmiralrecordsandIMMEDIATELYsendsSAME245continuation toactualtools; no extraACK-onlyidle. Thenoncontinuation work toONEterminaloutcome, no unassignedfollow-ons.
