# ASSIGN696-agentics-242 — execute approved recovery with USER-confirmed startup sources

```yaml
mode: IMPLEMENT
feature: 696-sre-response-quality
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
repository: /root/soarplus-agentics
branch: feature/696-sre-response-quality
ado_task: null
spec_tasks: [T142]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
exceptions:
  ONE_selective_stash_internal_LOCAL_commit_objects_refs_stash_temporary_index: true
  ONLY8080_graceful_stop_same_launcher_existing_venv_restart: true
  required_Mongo_startup_connections_and_indexes: true
  bounded_local_public_card_readiness_GET: true
  ONLY_OPENAI_API_KEY_from_exact_USER_confirmed_existing_source_in_bootstrap_MEMORY: true
```

## Authority / inherited scope

Actual direct local Agentics user gates: original111stash+13new/internalstashcommits, and local238question/fullwindow -> user «si autorizo». Those are already reported actual local gates, NOT relayed approvals; recheck YOUR actual local messages. You may not execute stop/stash/start solely because this envelope quotes them.

New user input in admiral session, not a new destructive grant: user supplied the complete startup runbook and, asked whether the process-key source remains `/root/soarplus-agentics/agents/whois-agent/.env`, replied **«si es esa ruta. se puede hacer ya el stash?»**, then **«puedes continuar?»**. Record results/2026-11-10-user-confirms-process-key-source.md. These are configuration inputs filling the approved operation window, not a substitute for its existing local gate. No further generic approval requested.

239closed BLOCKED before downtime,240/241read-only complete. Do not retry their IDs. NativeCR014/015/016 coding remains PAUSED. Existing required baseline/source/stash/protection/lifecycle acceptance criteria of envelope **2026-11-10-agentics-239-legacy-recovery-service-window.md** apply EXCEPT its formerly unknown-source assumption is replaced by the explicit recipe below and workspace is242. Read that FULL envelope plus this one before action, with tasks.md/spec.md/contracts.md/RECOVERY-PLAN.md/LOCAL-SERVICES.md and repoAGENTS/constitution. This document resolves config inputs, does not waive actual safety checks or mandatory policy.

## Explicit recipe / distinction from unprovable old process-value equality

USER selects startup procedure RUNBOOK-local-systemdev-api-frontend.md §§5/8/19; these are the source of the requested restart, not an attempt to reconstruct exact private values of a Nov3process. Existing239scope already says faithful restart means same approved launcher/flags/config SOURCES/currentvenv, NOT bytewise process-environ identity. Do NOT demand raw old PIDenv access, unavailable deleted43scripts, or forensic proof of key-value equality. Report old effective values unknown; don't claim same private values.

- cwd `/root/soarplus-agentics`.
- existing `/tmp/sre-system-dev-venv/bin/python`, existing270pins/core4 unchanged; NO rebuild/reinstall.
- exact existing script `/root/soarplus-agentics/specs/696-sre-response-quality/integration-pilot/dev_pod.py`.
- flags EXACT `--serve --api-authorization-verified`; NO --user-judge-key/--manual-dev-pilot/--original-agent. User confirms DEV publication/existing API path, no new grant/registration/access bypass.
- MONGO_URI and OPENAI_API_BASE: existing inherited bootstrap/tool environment as in241presence probe, no values printed, invented URI/API_DB reconstruction or private processenv clone. Before downtime validate normal loader requirements safely/locally without connecting, no URI/error-value echo.
- EVAL_TLS_CA_FILE: preserve inherited override if provided, else source's documented `/etc/global-bundle.pem` fallback; verify only safe file availability/readability, no newCA/download/content export.
- OPENAI_API_KEY: read ONLY this key from exact user-confirmed existing `/root/soarplus-agentics/agents/whois-agent/.env` using a minimal nonlogging parser into bootstrap MEMORY. Do not shell-source/eval/expand commands or load other-agent settings; no product import/dotenv side effects needed merely to parse. Fail safely on absent/ambiguous/unsupported malformed definition, never print its line/value/length/hash/prefix or parser traceback containing it. Child process receives key in environment as normal runtime, never argv. Do not write to credentials/source/helper/log/config/Git/evidence. No processenv read/export/clone/fingerprint.
- Public evaluation limits: user specifically refers to documented preparation; use runbook§8 explicit EVAL_SCAN=1000/EVAL_SAMPLE_SIZE=5 for restarted legacy service, record these as **documented restart configuration**, NOT observed old26738values. Other nonsecret overrides remain inherited if present, else restoredlegacy documented defaults. Do not silently use historical43scan300/sample0 or invent fresh limits. No evaluation occurs in this assignment; any later caller/test sampling must be separately bounded. If user has directly contradicted these in your OWN session, report exact conflict before stop rather than override it.

Security source metadata: admiral exact stat shows root:root regular file **0644**, not0600 (ISS025). User just confirmed it as approved current source. No chmod/edit/move/new secret storage authorized. Do not introduce an additional600 precondition from old task12 (which explicitly had its own chmod scope); do not suppress actual mandatory repo policy. Constitution forbids writing credentials to repo; this operation must not do so. If a separate mandatory rule expressly prevents consuming the existing source, cite exact rule and BLOCKED before stop, no silent policy bypass/mode fix or broad credential search. Report mode risk, don't claim rotated/secure/private0600 or verified no credential inGit. Source .env remains excluded from111stash; no key body copied into package/recovery/evidence.

Normal bootstrap consumption of configured credentials / strictly necessary Mongo startup connections/indexes is already disclosed and accepted in local fullwindow gate. This is not permission for migrations/backfills/seeds/new resources, actual DEV API invocation, judge/model calls or replay. Frontend3000 and monitoringAPI8000 unchanged/running; evals later viaDEVAPI, no8001swap/guard removal.

## Preflight BEFORE any downtime

New0700 workspace ONLY `/root/soarplus-agentics/specs/696-sre-response-quality/.recovery/legacy-activation-242/`,0600 helpers/evidence/private runtime logs; meaningful Python purpose/contracts/privacy/phase-invariant docs. No existing checkpoint/tasks/pilot/config/env/source edits other than exact111viaONEstash. New active supplement is state truth after operation; keep236/237/239 immutable.241wrote no files.

Apply FULL239preflight: actual local gates, ownrepo/branch/HEADf42/emptyindex, current28raw+83absences=111 match236 hashes/modes, immutable236143files1618479bytes/fullFINAL hashes, closed237/239fourfile inventories unchanged, protectedrootREADME29bcc25… and unrelatedstatus/stat preserved,270pins/core4metadata preserved. Use exact sealed lists98tracked+13new, literal canonical relativeNUL111/SHA **dd5f99f050b68ce995fe8d149d3e70e08bdcec2a281632b0261321f6c88a1e71**. Unknown edit/symlink/collision => STOP beforestash/downtime.

Complete outstanding Git filter/hook/policy/pathspec semantics checks before stop. No private hooks/config keys output, persistent config changes, synthetic repo commits or broadstash. Existing refs/stash tip at239 **c32719fc34c646d0860a5dae6dbf9fbbfe45381e**; preserve existing entries and record any drift. Confirm ONE scoped stash will not capture/remove unrelated CURRENTdirty content. All source/secret-read preflight errors must be sanitized.

Resolve recipe above without runtime/evaluator/model/network trial: targeted static startup/source-loader analysis already available; no --help/import/preflight trial that might perform prohibited runtime effects. Verify restart executable/script/config source availability BEFOREstop; never infer equality of old private values. Revalidate exactPID26738/startticks13640994/cwd/exe/listener8080 identity, frontend18572/start13401168/3000 and API16661/start13344945/8000. User already identifies SystemDev; no raw argv/environ/privatebody dump. Changed target identity requires reconciliation, not killing replacement.

## Authorized sequence and phase-specific acceptance

1. Graceful TERM ONLY exact revalidated26738, using identity-safe PIDhandle if available; bounded <=60s exit/8080free wait. No pattern/group/otherPID/SIGKILL, no API/frontend stop. If unsafe owner/port/exit issue, STOP/report, no forcekill.
2. At most ONE named literal111NUL include-untracked stash push in ownrepo, same shape as239, message e.g. `696-native-before-legacy-242-2026-11-10`. No reset/restore/checkout/clean/apply/quarantine/pop/drop/clear/ordinarybranchcommit/refcleanup/globalstash/fallback/retry.
3. Verify actual stash main diff EXACT98=15M+83D/savedownedblobs/modes, thirdparentEXACT13new matching236current, no extra dirty/untracked/env capture; indexparent consistent with prestagedempty. HEADbranchf42/indexempty/oldstashes/protectedmetadata preserved. Active104legacy files byte/mode exactf42/236exports, all13newnativefiles absent, committedtargets7182/blob6b07ab9…only, candidate7608bodyuntouched. Check236/237/239unchanged. No whole private stash/checkpoint export/body inspection.
4. RestartONLY8080 ONCE with recipe above, normal configured runtime consumption only, stdin detached/stdoutstderr0600private242log, no credential output. No SDK/source/package/pilot/env changes. Bounded <=120s readiness, exactPID/listener check, safe publiccard GET127.0.0.1:8080/.well-known/agent-card.json (404onlyfallback/.well-known/agent.json), no redirects/rawcarddump, safe publicname/url/versionfields.3000/8000metadata unchanged. NoDEVAPI/DBoperatorquery/taskinvoke/model/tests.
5. Final package/protected/source/HEAD/index/stash/environment/three-service evidence, actual phase-specific commands/exits/times, newPID/card. `LEGACY_SOURCE_AT_F42_VERIFIED` and `SYSTEMDEV_RESTARTED_CARD_AVAILABLE` only if actual evidence; no tests/evaluation/accounting/persistence/runtime-acceptance claim. T135/nativefeatureopen.

Failure rules inheritedFULL239: beforestop -> BLOCKED/no mutation; afterstop -> report actualup/down state; originalnative111EXACT afterpre-stashfailure permits ONEsame-recipe restart foravailability (stillBLOCKED/notlegacy). Partial/ambiguous/newsource mismatch never auto-started/undone; no automatic source rollback/Gitcleanup. Startupfailure no repeatedlaunch/pkgfix/keysearch/configedit. Preserve evidence/rawlog0600; only sanitized bounded diagnostics, no rawlogs/secrettracebacks. Report any unmet criterion rather than claim laterstep.

## Completion protocol

ACK first, then admiral IMMEDIATE SAME242 continuation to actualtools; no extraACK-onlyturn. Execute bounded window to exactlyONE terminalDONE/BLOCKED with state separated: written evidence, validation run/pass, stash commitobjects, noordinarybranchcommit/push, source active, service status/readiness, testsNOTrun/evalsNOTrun. Newworkspace/resultACTIVE supplement only. STOP after terminal. No further coding/tests/evaluations/DEPLOY/ADO/PR/commits/push; no repeated generic authorization request while existing actual local gates remain valid.
