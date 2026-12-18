# Return to legacy evaluator — staged operational plan

status: SOURCE_AND_AVAILABILITY_RECOVERY_ACCEPTED252_LOCAL_ALL3SERVICES_UP; nativeworkPAUSED/evaluationsNOTRUN. Currentreference LOCAL-SERVICES.md, closure results/2026-11-10-admiral-252-startup-acceptance.md. T141–T144recovery scopes done, notlegacyfunctional/T135featureacceptance. Earlierstagesbelowremainhistory; no repeatedoperations/autofollowon.
purpose: recover earliercode, validate localstack, then REPLANnative refactor; notcontinueCR015/016
baseline: f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e
branch: feature/696-sre-response-quality (HEADalreadybaseline)
no_feature_branch_commit_push_ADO_PR_deploy: true
exception: Direct user allows ONLY selective-stash internal local commit objects / refs-stash / temporary index handling for237.

## 0. Freeze / truth

Source235recoveryaudit and RECOVERY-READINESS.md governfacts. Currentnative111states(28present+83absent) match separatecheckpoint8558; old104scopeavailableatf42,0e4eebaseline differsONLYtargets7608vs7182. Featurebranchno newcommits, hostcheckpointsDOexist. DoNOTdelete/disable/manipulate/wholeexportthem. No manualdeliveryauthorized; no claimautomaticrefsnotpublished/retained. Oldruntimecurrent270compatibilityunverified.

NativeCR014/015/016 remain paused. Preserve232; no additional A–E/Ndelta/B implementation.233 superseded before ACK,235audit complete,236 preservation accepted. Current237 is source return by user-selected selective stash ONLY, not native coding. Prior native gates remain historical.

## 1. Non-destructive package — T141 / ownAgenticsworker

Use explicit governedallowlists fromoffline-validation/changed-paths.json (15M+83D) +13newnativepaths (+2FIX232 newfilesoverinitial11). Rejectunexpectedstatus/hash/symlink/pathtraversal/scopecollision; no directoryglobs/wholegitarchive. ProductwriteONLYownrepo hidden specs/696-sre-response-quality/.recovery/legacy-return-236/ (newabsent0700directory) +safe result/checkpoint prepnote.

Contents:
- CURRENT: raw-byte copies15modified+13newfiles(28), modes/SHA256/GitrawblobIDs/presence manifest,83declaredabsences; exacttracked98/new13NULpathlists/protectedexclusions andfullbase/checkpointSHA references.
- exact98path scoped f42→native binarypatch withnoextdiff/textconv/fullindex, verifiedpathset (doesnotinclude13untracked; rawcopiescoverthose).
- LEGACY: individually exportONLY104baselinegovernedtrackedcode/config/test blobs fromf42, withbodyhashes againstGitmetadata. DoNOTwholeRepo/checkpointcopy. Configtargetsf42committed7182Bonly; candidate7608 metadata pointerkept, nobodysnapshot/inspectionunlessseparatelyauthorized. No unexpectedsecret/privatebusinesscapture; STOPifscopecontainsone, don'tprint/copyit.
- README/MANIFEST explaining exactrestore/return-to-native sequencing/per-fileverify/gaps/permissiongates. No codeactivation, no restoreapply, no package/env/service calls. Snapshot is SAMEPVC notdisaster/offsitebackup; notproofruntimeworks.

Verifyallcopiesmode/bytes/hashes,patchpaths98,old104exportblobs,current111states; rereadactiveownedfilehashes/status/indexHEAD/protectedREADMEunchanged. NewhelperPythonifneededcomment/docstringpurpose/paths/privacy/verification peruser. No copyingprivate.env/.agents/.vscode/otheragents/DB/venvs/ignoredpilots/specs/privatecaptures/currentbusinessdata. No trackedGitmodifications besidesnoneinactivecode; no ref/index/commit/stash/worktree/archive/clean/reset/revert/checkout/restore. Recordactualchecks/resultT141beforeproceeding.

T141 package236 accepted, source preservation only (results/2026-11-10-admiral-236-package-acceptance.md): current28 +83absences, legacy104, patch98, exact143 sealed files. Active111 still native before237 commands. Package must remain immutable. New237 workspace/evidence go ONLY in separate `.recovery/legacy-activation-237/`; no quarantine or package mutation with the selected stash method.

## 2. Actual scoped legacy restoration — T142, NOT executing fromthisplan

T141 accepted and Agentics reports the user directly authorized selective stash in its OWN session (results/2026-11-10-agentics-own-stash-237-gate.md). Executor must still check actual local authorization, not treat this copy as authority. Separate ASSIGN237/envelope governs the operation.

User-selected method REPLACES the prior proposed manual13file quarantine +98gitrestore. Validate current111/package/protections, run ONE scoped stash push with include-untracked+literal111NUL pathspec, then verify stash/main98/untracked13 and active104legacy files. No manual quarantine/restore/reset/checkout/clean/apply/pop/drop. Full envelope envelopes/2026-11-10-agentics-237-selective-stash.md; root unchangedHEADf42, internal stash objects/refs and temporary index operations explicitly allowed, branch commit/push still not. Legacy targets committed7182 only, candidate7608 untouched. Do not touch unrelated existing user files or sealed236. Any drift/failure/extra capture => STOP/report, no broad fallback.

No service/DB/package/env/runtimeactivation implicit; runningprocesscouldretainoldimports, codeSHAaloneisnotreload. Recoveryresultmuststateactivecodesha+localdirtyconfigurationvsreference andmarknativefeaturepaused. No claimuserknownworkingruntimeuntilvalidation.

### 237 preflight outcome — no stash/source change

237 closed BLOCKED before any stash (pushcount0). Metadata found python PID26738, exe/usr/local/bin/python3.12, cwd/root/soarplus-agentics, LISTEN8080; identity not proven SystemDev. No argv/environ/privatebody reads/signals/service changes. Native28+83/package143/HEAD/index/rootREADME/priorstashtipc32719fc… unchanged, independently verified; workspace237 contains ONLY four new metadata files. Full scope-semantic/filter checks not all complete. Source T142 incomplete.

Issue ISS023 classified ENVIRONMENT_OR_DATA/operations. User subsequently confirms PID26738/8080 as SystemDevAgent using existing venv/privatepilot launcher (LOCAL-SERVICES.md). Identity resolved by user, no new private argv/pilot/env body inspection. User requires frontend3000/PID18572 and monitoringAPI8000/PID16661 stay unchanged/running. Proposed sequence: coordinate temporary graceful stop ONLY8080, selective111stash/verify104legacy, restart ONLY8080 using same approved launcher/config/venv, then readiness. That permission has NOW arrived through the actual local238question/user «si autorizo», reported in results/2026-11-10-agentics-own-lifecycle-238-gate.md. New239envelope supplies exact bounded preflight-beforestop/gracefullifecycle/ONEstash/sourceverify/samestart/card scope. Executor checks actual own-session approval, not merely identity confirmation or relay. No operation success inferred. No retry237, broad kill/group/SIGKILL/profile swap/other service change/evaluator calls. Startup Mongo/index effects need disclosure; current monitoringAPI8000 is source-verified read-only, not an invoke/persist channel. No feature-contract CR/code fix.

### 239 outcome — safe BLOCKED before downtime, not another authorization gap

239 established actual direct gates/currentPIDownership/staticloader origin metadata, then stopped BEFOREsignals/stash/restart because launcher preflight/check_runtime uses inherited config and complete effective bootstrap source/flags were not established. No private.env/processenviron/keys/actualruntime trial read/run. All3 original PIDs/start identities remain up, native111/236/237/HEAD/index/README/stashtip unchanged; safe-closeout independently checked. T142 incomplete. Fullreport results/2026-11-10-agentics-239-blocked-relaunch-config.md, newISS024 ENVIRONMENT_OR_DATA/provenance.

Read-onlyASK240 traces existing documented startup/bootstrap sources (historical runbook§§5/8/19, old43restartwrapper refs) without secret values/writes/runtime/Git/service effects. Historical recipes/approvedsecret paths are not proven current26738 config or permission to reactivate old keys/settings. Ask user only for nonsecret script/path/command if unknown, not another blanket approval. Actual own service-window/stash gates remain valid. NewIMPLEMENT241 only after meaningful current recipe established; no239retry/bypass/stopping blindly.

### Current242 — source confirmed, execute existing approved window

User explicitly confirms current approved keysource `/root/soarplus-agentics/agents/whois-agent/.env` and asks continue. Exact242envelope supplies complete documented recipe (inheritedMONGO/base,optionalCAfallback,existingvenv/twoflags,ONLYapprovedkey inbootstrapmemory). No keywrite/log/argv/Git/copy or shell-source otheragentsettings. Sourcefile0644 metadata recordedISS025, unchanged/no automaticchmod. Actualmandatoryrepo rules remain. Publicrunbook§8scan1000/sample5 are documented RESTARTconfig, NOT historicalPIDvalue observations, no evaluations now. Earlier same-source-not-bitwise definition retained, no oldprivateenvclone demanded. Existing actualownsession lifecycle/stash gates recheckedbyexecutor, no new generic approval.

Fullscope envelopes/2026-11-10-agentics-242-confirmed-source-recovery.md plus inherited239protection/source/lifecycle criteria. New242workspaceonly,236/237/239immutable; allpreflight beforedowntime. Wait ACK then same242continuation/tools/ONEterminal; no unverified stash/source/restart claim. Tests/actualDEVAPIeval remain laterdistinctscope.

## 3. Guarded legacy validation, then local stack

Afteractualrestoreuserpermission: auditisolated/recoveredroot/offlineharnessimport__file__origins (quarantinedharnessROOT/fallbackpathsotherwisecanmixcode), runsourceimport/compile/canonical+legacyfeature syntheticfakes ONLY. Original357/354+3knownunrelatedbaselineisreference, notexpectedgreenbywaiver. Reportactualfailures/missingtools/noskip. No realprovider/DB/env/secretsinsmoke; newtestsnotartificiallyremovedtogetgreen, legacyunrelatedfailsdistinguished.

Then proposeSEPARATElocalstackpreflight/starts perowningrepo/role:SystemDevAgent, unchangedAPI, unchangedfrontend. Inventoryports/process/source/envneeded BEFOREanyreplacement. Startingstandardrunner canconnectMongo/createindexes (historicalnotstrictlyread-only), so disclosewrites/permission beforeactivation; no realjudge/sourceeval calls untilboundedtestauthorized. No unapprovedpkg/rebuild/newvenv/cron/deploy; current270pinenvnotautomaticallyrolledbackto254.

Only after operational readiness agree bounded legacy test target/window/N/expected store/usage/privacy scope with user, run authorized validation and record evidence. User has selected EXISTING DEV API -> published SystemDevAgent pod8080 for evaluation execution; local frontend3000/API monitoring8000 stay read-only/unchanged for viewing. This is route selection, not permission for actual calls or startup. Do not introduce grantedAPI8001 or remove monitoring safeguards; establish actual DEV URL/auth/agent selector and bounds separately. No test performed yet. Refactorreplan AFTERknownworkinglegacybaseline; SDKEvents/converter alternatives remainfuturedesign, notpermissiontodiscardfeatures.

## Selected method — SELECTIVE STASH (own-role gate reported; operation evidence pending)

Useraskswhetherstashcanreturnto f42. YES: existingHEADalreadyf42, so scopedstashofnativechangescanreplacequarantine+98restorestep. Git2.47.3stashpushsupports include-untracked+NULpathspec-from-file. UseONLY111managedpaths(98tracked+13new) derivedfromsealed236lists; no globalstash-u/-a, no wholeRepoclean. UnrelateddirtyrootREADME/.env/otheragents/DB/pilots remainuntouched. Stashinternallycreateslocalcommitobjects/refs/stash, needsexplicituserexception/ownAgentics-sessiongoahead andnewexactassignment; no manualfeaturebranchcommit/push, butcannotclaimnoGitobjects. OriginalT142no-ref/no-commitrestoreclause doesNOT silentlygrantstash.

Keep236 immutable as additional copy; capture full stash SHA/pathset/parents and prove active98=f42/native13 absent/protected work/index/HEAD unchanged. No HEAD~1/reset/checkout needed; unrelated changes remain, so no whole-repo-clean claim. No pop/drop/clear or host checkpoint manipulation. Question history results/2026-11-10-user-selective-stash-question.md; method now explicitly chosen in direct user gate reported by ASK696-admiral-237, not authorization relayed from admiral. Verification-only local source operation; guarded evaluator validation/stack/real connections remain later permissions.

## Reverse plan

Nativecurrentpackage contains28rawfiles+98pathpatch+111states; afteruserownsessiongoaheadpreserveanylaterLEGACYeditsfirst, requireoldscopeexactmatch, returnnativefiles/83absencesindividuallypermanifest (no nativefeaturecommitto checkout). No gitclean/reset. Packageupdates/futureeditsneedfreshmanifest, no silentoverwrite. Not executed.
