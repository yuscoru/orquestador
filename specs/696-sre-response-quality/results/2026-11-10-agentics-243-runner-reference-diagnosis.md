# ANSWER243 — exact runner/reference mismatch; no repair attempted

Full answer saved before decision, receipt UTC2026-11-10T14:07:29Z.

```text
[ANSWER id=696-agentics-243]
mode: ANALYZE ONLY — exact failure diagnosed, no repair/relaunch/import/test/mutation.

Exact predicate / actual mismatch
Guard lives in the UNCHANGED ignored startup pilot, NOT restored check_eval_runtime.py:
specs/696-sre-response-quality/integration-pilot/dev_pod.py:
- line12 EXPECTED_RUNNER=096ac69f2a9d20621f608c610d5f7b192cc15285.
- runner_check17–26: package=distribution('soarplus-runner'); parse package.read_text('direct_url.json') or{}; commit=metadata.get('vcs_info',{}).get('commit_id'); verified iff package.version=='0.1.2' AND commit==EXPECTED_RUNNER. Metadata/parse failure also verifiedFalse.
- preflight51–66 independently calls runner_check and appends literal runner_reference_unverified when verifiedFalse. Runtime/check_eval_runtime output is a separate input, not owner of this literal.

Safe current tuple from EXACT /tmp/sre-system-dev-venv/lib/python3.12/site-packages:
name=soarplus-runner;version=0.1.2;direct_url.json PRESENT;
vcs_kind=null;commit_id=null;requested_ref=null;editable=False;location_kind=LOCAL;sensitive_url_present=False. RawURL/body NEVER printed.
Version predicate passes, VCScommit predicate fails (None !=096ac69…). This is missing required VCS-origin attestation, not a missing package/version or Mongo failure.

Existing CallAgent fallback site has SAME safe tuple and SAME runner.pyhash. No observed origin there satisfies096guard either. Isolated stdlib metadata lookups do NOT execute .pth/SDK/runner or prove runtime sys.modules; however current declared venv metadata is sufficient to explain deterministic rejection.

NOT just a harmless metadata omission — actual source differs from096
Existing authorized local runner repo HAS commit object096ac69… . Read-only Gitblob/sourcehash comparison of its12Python files against installed package:
-10/12 expected files exact byte matches.
- runner.py EXPECTED096 SHA2563358262d970c097e4d1bbd251d6de2741a67a068f0ceaa996c12b543cf6a07e0;
  INSTALLED80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5 (unchanged approvedprotectedhash).
- artifacts.py EXPECTEDc162698fbf82040ec2972aa3a5878dc1ae98d1bdf77268ca2a69b2adab0eb8b0;
  INSTALLEDbfee179dd8b68a7b253fef741a0ccc24b1945d354473dc99e55994cd4e4e9e37.
- Three EXTRA installed Python modules absent from096: artifact_registry.py,artifact_tools.py,reasoning.py. InstalledPython15 vsreference12; no missingreferencefiles.
- AST-name-only differences: runner changed AdkAgentExecutor/_execute_adk_logic and S3ArtifactService/save_artifact; artifacts adds _publish/_sessions_of/publish_registered/save_text_artifact, changes publish_artifact/save_and_publish_artifact. No source bodies/remoteURLs/private data exported.

Therefore writing096into direct_url.json, setting expectedNone, treating version0.1.2 as enough or claiming protected80b proves096 would be FALSE provenance / guard weakening. Current preserved runner is a different content set even though same version.

Did source restoration change the predicate?
No evidence it did; strongest direct evidence:
- PilotSHA81c9ce5a90212984ac8a1472eb487962854a0a05d6aae86d68c0d37707e13d1a identical239/242/current; pilot is OUTSIDE111stash and untouched.
- Restored check_eval_runtime.py and eval_environment.py equal EXACTf42 bytes and differ from236nativecopies; neither active NOR native236copy contains literal runner_reference_unverified. They didn't define expected096 or inspect runner direct_url for this predicate.
- Installed protected runner80b stayed unchanged across242; Native228authorized change was AIP+16additions, not changing this runner source. This error is not proof the returnedlegacy provider is broken.

Chronology clue, NOT invented causal proof:
Current direct_url.json metadata filemtime2026-11-04T19:42:39.313804Z; prior live26738process start metadata was2026-11-03T10:55:42.940000Z. A long-lived older process can retain earlier imports/startup checks while disk/package metadata later changes. This plausibly explains why oldPID was serving but newstart now rejects, but mtime alone does NOT prove who installed/oldoriginvalues/pastguardversion or runtime import contents. No private processenv/argv/log read or history scrape performed.

Loader-path/source limitations
Safe current .pth/pyvenv metadata inspected WITHOUTexecution: include-system-site-packages=False; editable SystemAgent pathpoints /root/soarplus-agentics/agents/system-agent; standard virtualenv/distutils/Google namespace hooks. No runner VCSattestation provided by these. Main .pth metadata doesn't turn localnoneditable package into096. Normalruntime resolution not dynamically tested. Current/CallAgent matching observations do not prove every possible environment path, but no evidence a different valid096distribution is selected.

Smallest truthful remedy / permissions
No evidence-supported way to pass the UNCHANGED predicate AND keep the current installed runner content/metadata truthfully unchanged. One verified reference policy/runtime axis must be explicitly chosen, not bypassed.

Preferred option if user insists preserving270/currentprotectedruntime:
1. PLAN decision to approve the ACTUAL current local runtime as a separately named content-addressed profile, NOT096.
2. Before acceptance, reviewed full package source/resource manifest (all15Python modules plus any relevant shipped resources/metadata), compare knownapprovedbaseline/necessarydifferences. Version+one runner.pyhash alone is insufficient. Our comparison establishes DIFFERENCE, not correctness/approvedoriginalbuildcommit.
3. Narrowly authorize updating startup verifier/pilot to validate that exact reviewed manifest+version0.1.2 and honest “local content attestation/no VCScommit” provenance, retaining failclosed behavior for unknown/mismatched profiles. Existing strict096path can remain if genuinely096. This changes accepted reference policy, requires userPLAN/newexactassignment; previous242forbids pilot/source edits, no permission inferred. No SDK/source/package modification needed under this option,270 preserved.
4. Separately authorize the single next startup/readiness attempt after verifier evidence. No parser/model/evaluation changes.

Alternative if requirement is truly exacthistorical096:
- Restore/install an ACTUAL proven096runtime with truthful VCSmetadata, not edit metadata labels. Would change at least runner/artifact contents and current80b protectedbaseline; may require existingisolatedruntime investigation or package/env work/newcompatibilityvalidation. Not a current permission or an automaticdowngrade/reinstall. Same package VERSION is not same source;270name/versioncount alone wouldn't preserve protectedhashes. No such change performed.

NOT acceptable remedies: overwrite direct_url with fabricated096, skiprunner_check/returnverifiedTrue, change expected toNone, removeerror, switch launcher/modetoavoidguard, installoldpinthenclaimcurrentenvpreserved, or retrybeforedecision. Needed missing source evidence is currentinstalledpackage/build provenance if one wants a VCSclaim; localdirectmetadata doesn't contain it. A reviewed contentattestation is honest about that limit, not a reconstructed commit claim.

Current state / limits
HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e; indexempty; ONLY trackeddirtypath README.md. Stash5dab7ec9b6b2bade605f3ede39bfab79417431c7 unchanged, ownedlegacy active; native saved.8080 remains lastconfirmedDOWN; no startup/card/HTTP/DB/provider/test/import or other service operation243.3000/8000preserved. No file/workspace/helper/checkpoint/metadata/config/pilot/env/pkg/Gitmutation. Source/hash/metadata diagnostic only. FullT142 stillBLOCKED; no newgenericapprovalask or recipe redo, just explicit reference-policy/runtime PLAN decision.
```

Judgment pending independent reference metadata/source hash readback and user choice; no change/launch authorized by diagnosis. Record exact difference, not mere harmless metadata issue. Prior old-process chronology is plausible only, not proved installer/oldruntime identity.242source/stash preserved,8080downtime remains explicit.

## Independent verification / accepted diagnosis

Admiral stdlib-only readback: exactpilotSHA and AST EXPECTED096constant unchanged; installeddistributionversion0.1.2/direct_urlVCScommitNone; existing096Gitblob hashes compared to installedPython actual15/reference12,10exact/2changed/3extra with exactreportedrunner/artifacthashes. No rawURL/body/secretoutput or imports/mutations. Liveports3000/8000UP/8080DOWN and stash5dab7…stilltip. Thus actualsource/reference mismatch independentlyconfirmed, NOT harmlessattestationlabelonly. Didnotindependentlyproveoldprocesscontents/installer/chronologycausality orcurrentruntimecorrectness.

Diagnosisaccepted. No repair/launch authorized. Userdecisionoptions recordedRECOVERY-RUNTIME-DECISION.md: recommendedfullcurrentcontentreviewthenexplicitcontentreferenceverifierapproval withnoVCSclaim/noenvironmentchanges, or actual096runtime/explicitenvchanges+compatibilityvalidation. No referencefalsification/versiononly/guardoff or installer changes withoutdecision.
