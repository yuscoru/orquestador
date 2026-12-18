# ASSIGN 696-agentics-239 — T142 legacy source return + ONLY8080 lifecycle

```yaml
mode: IMPLEMENT
feature: 696-sre-response-quality
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
repository: /root/soarplus-agentics
branch: feature/696-sre-response-quality
ado_task: null
spec_tasks: [T142]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
explicit_narrow_exceptions:
  one_selective_stash_internal_local_commits_refs_stash_temporary_index: true
  orderly_stop_and_same_configuration_restart_ONLY_SystemDev8080: true
  strictly_necessary_Mongo_startup_connections_and_indexes: true
  bounded_local8080_public_card_readiness_GET: true
```

## 1. Authority and scope

You reported ASK696-admiral-238: you presented the complete operation-window question in YOUR OWN session and actual local user replied **«si autorizo»**. The proposal is recorded in envelopes/2026-11-10-agentics-238-request-local-service-gate.md and the full report in results/2026-11-10-agentics-own-lifecycle-238-gate.md. Verify actual local lifecycle approval AND earlier direct local111stash/internal-commit approval before acting. These audit copies/this assignment are NOT substitutes for direct user permission. If absent, BLOCKED before writes.

Read repository AGENTS/constitution, tasks.md, spec.md/contracts.md retained constraints, RECOVERY-PLAN.md, RECOVERY-READINESS.md, LOCAL-SERVICES.md and RECOVERY-STASH-PATHS.md. This assignment adds ONLY the approved service window to the preservation/source criteria of237;237 remains terminal CLOSED BLOCKED and is not retried/reopened. NativeCR014/015/016 coding remains PAUSED. No acceptance criterion weakened, ordinary feature-branch commit/push still false.

Objective: establish reproducible current startup and safe ownership BEFORE stopping anything; orderly stop ONLY SystemDev8080; ONE exact111path stash; verify legacy104 files atf42; restart ONLY8080 with same approved launcher/config/currentvenv; verify bounded availability. Final intended state: all three services up. No evaluator tests/evaluations/model calls. If unexpected facts prevent safe completion, report actual state rather than guessing/claiming readiness.

User-confirmed service map:
- frontend3000/PID18572 next-server: leave running/unchanged.
- monitoringAPI8000/PID16661, launcher scripts/run_api_local_monitoring.py: leave running/unchanged, no8001/profile swap/guard removal. Its read-only profile is NOT an invoke channel.
- SystemDev8080/PID26738, prior observed cwd/root/soarplus-agentics/exe/usr/local/bin/python3.12. User identifies launcher `/root/soarplus-agentics/specs/696-sre-response-quality/integration-pilot/dev_pod.py --serve --api-authorization-verified` and environment `/tmp/sre-system-dev-venv`. User command is abbreviated: do not invent missing configuration/options. Revalidate live PID/listener/cwd/executable/start identity to avoid PID reuse.

## 2. Allowed writes and privacy

Product write scope: exact111managed working-tree paths through ONE selective stash; Git internals strictly needed for it; ONLY8080 process lifecycle; NEW0700 workspace `/root/soarplus-agentics/specs/696-sre-response-quality/.recovery/legacy-activation-239/`, with0600 evidence/helpers/private startup logs. No existing checkpoint/tasks/plans/pilot/config/env or unrelated file edits. New ACTIVE-CODE-CHECKPOINT/result in239 is the authoritative supplement for actual state; don't rewrite historical236/237. New Python must have meaningful purpose/contract/privacy/state-transition comments/docstrings, not mechanical/minified code.

Keep sealed236 and closed237 evidence immutable. Never place new files into236 or237. No whole-repo/stash/checkpoint archive or private bodies. No `.env`/key/credential/process-environ/memory reads or dumps by assistant tools; do not display raw full cmdline or logs. Normal existing service bootstrap may consume its existing configuration/credentials in the child process, without assistant copying/exporting/printing values. No file/config edits to make it work.

Targeted static inspection of the EXACT named launcher logic/import/argparse/config-source paths is allowed solely to establish faithful startup/no automatic evaluation; do not print/export the full ignored pilot, credential literals or private capture/business bodies. Prefer bounded in-process extraction of safe startup metadata. No broad integration-pilot inspection or activation of any private data. If startup depends on unknown ad-hoc env/private data or cannot be established within these limits, BLOCKED BEFORESTOP rather than broaden. Faithful restart means same approved launcher/flags/config sources/currentvenv, NOT a claim of bitwise process-environ equivalence.

## 3. Preservation and preflight — all BEFORESTOP

1. Prove ownrepo/branch/HEAD **f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e**, staged diff empty. Native active28raw files+83absences must still exactly match236manifest bytes/modes/state. No symlink/traversal/collision/drift. RootREADMEsha29bcc25d9be047b18887582c40cf3323155ef684eff7d26f72b2b7b49dce5970 protected. Unexpected edits => BLOCKED, not resnapshot/overwrite.
2. Verify sealed236143files/1618479bytes,142FINAL entries+FINAL, hashes/modes/inventory. Pinned MANIFEST13dfbb7d9f25ccf12e087c287005c84178ecc4212cf4d79496fd9407812d53da; FINALeed9b9f56a2010813865c0057f83642ea7a61f3d900011abb7bc0e70834e1e0e; patch64c5c4808cdd87af0ed54aeb960594d37e7561d9fe040c99a3326cd9c1559976.
3. Derive EXACT111 literal relative-file NUL paths from236tracked98+new13.98=15M+83D,13new INCLUDED in111, not124. Expected combinedNULsha dd5f99f050b68ce995fe8d149d3e70e08bdcec2a281632b0261321f6c88a1e71. No glob/directory/private/workspace/env/rootREADME paths.104baseline=98restored+6untouched; committed targets7182/blob6b07ab9a3938ec87bca7e6be9b52cc462953cf13 ONLY,7608candidate body remains out of scope.
4. Capture safe before HEAD/index/status/other-path metadata, protected metadata, known270distribution/core4 readonly metadata (no imports/install), existing stash tip/reflog identities. Preexisting tip at237 was c32719fc34c646d0860a5dae6dbf9fbbfe45381e; if changed, report/reconcile rather than overwrite. No existing stash pop/drop/clear or host checkpoint manipulation.
5. Complete Git semantic/filter/hook/signing/fsmonitor/external-command safety checks;237 did NOT complete all. Confirm actual version supports literalNUL pathspec/include-untracked and operation won't capture/remove unrelated CURRENTdirty content. Unknown filters/hooks/mandatory policy conflicts => BLOCKED before service stop. No synthetic repo/baseline commits/persistent config edits or bypass of mandatory policies.
6. Verify reproducible relaunch with exact existing executable/launcher/approved flags/config-source locations, source loader will use this repo's governed source rather than an unintended installed copy, dependency metadata/currentvenv preserved. Do not run `--help`/preflight scripts if they import/execute runtime unexpectedly; no trial evaluator/DB/provider request to prove feasibility. Ensure launcher doesn't automatically evaluate/resume/model-call/seed/migrate/redeploy/register new resources beyond approved normal startup Mongo connections/indexes. If more side effects needed, STOP before stop and request scope.
7. Revalidate all three listener/PID metadata; no raw argv/env.3000/8000 remain untouched. Ensure target26738 is still matching user-identified SystemDev on8080 and controlled graceful stop/restart is possible. A changed owner/PID/port requires reconciliation, not killing a replacement. Capture public process/listener metadata/start identity and choose safe bounded waits. Availability of needed launch inputs must be established BEFORE downtime.

## 4. Orderly stop ONLY8080

Only after all preflight/gates passed, signal graceful TERM to exact revalidated26738 (PID-handle identity protection if available). No pkill/pattern/process-group/other PIDs/SIGKILL, no other service/repo change. Wait a bounded interval (record chosen timeout, max60s) for exit AND8080free. Bounded local process-state waiting is permitted, not endless polling.

If process/port does not stop cleanly or another owner appears: STOP/BLOCKED; don't force kill, don't stash while coordination unsafe. Report precise up/down state. No claim user intended interrupting other services.

## 5. ONE selective stash, then source verification

ONE named `git stash push --include-untracked --pathspec-from-file=<239111NUL> --pathspec-file-nul` with literal path semantics, e.g. message `696-native-before-legacy-239-2026-11-10`. Only111paths. Gitstash internal LOCAL commit objects/refs-stash/temporary index/worktree transition explicitly allowed; no ordinary branch commit/ref/tag/remote changes. No manual restore/reset/checkout/clean/add/apply/quarantine/globalstash or fallback command/retry with wider flags.

Record full new stash SHA/parents/message and old tip. Verify before assuming success:
- Main stash diff vsfirstparent EXACT98 (15M+83D), no rename/extdiff/textconv ambiguity.15saved tracked blobs/executable modes match236current;83expected absences represented. Index parent consistent with prior empty index/HEAD.
- Untracked thirdparent EXACT13 paths/saved blobs/executable modes matching236current, no `.env`/other untracked/ignored user changes. Metadata/owned content only, no whole private tree body export.
- Current active98 restored bytes/modes exactlyf42;13newnativefiles absent; all104legacy governed files match236legacy/f42. Targets7182committed variant. HEADbranch stillf42/indexempty.
- Existing stashes/protected rootREADME/other-path status/stat metadata unchanged except explicit239outputs/lifecycle; no private envbody hash. Sealed236all143 and closed2374files unchanged.270env/core4 metadata unchanged; no dependency edits.

If Git fails/partial/extra capture/state drift, STOP and report exact stash/source/service state; never hide/drop/refrewrite or autoapply. No starting an ambiguous partial tree. If source remains EXACT original native111 and restart is needed solely to restore availability after a pre-stash failure, one same-launcher/config restart is allowed under this service-window permission; mark BLOCKED/native not legacy, not taskdone. No source undo authorized. Otherwise explain8080downtime/missing recovery permission; don't guess fallback.

## 6. Same-start + bounded readiness ONLY

After successful source verification, start ONLY SystemDev8080 once with SAME approved existing launcher/flags/config sources/currentvenv/cwd. No source/pilot/env edit/new dependencies/newvenv/new supervisor/cron/Kubernetes deploy or API/frontend change. Detach safely and route new stdout/stderr to0600 private239log, not tool output/shared console; record PID safely. No raw log dumping. Existing bootstrap may load its configured credentials and make strictly necessary Mongo startup connections/ensure indexes, as user disclosed/accepted. No evaluator/model call, replay/task invoke/cancel, actual DEV API eval, migration/backfill/seed/data clean/new deployment/resource registration beyond the approved window. Do not replay pending work to prove readiness.

Use bounded startup wait (record interval/cap, max120s) and metadata checks. Allow at most local public card GET on127.0.0.1:8080 `/.well-known/agent-card.json`, with404-only fallback `/.well-known/agent.json`, redirects disabled, short timeout/response cap. Extract ONLY safe identity/public endpoint/version fields; no raw agent instructions/card/log/config/body dump. No3000/8000HTTP request needed: metadata checks suffice for unchanged listeners/PIDs. No actualDEV endpoint/auth call from this scope.

Startup failure => STOP/BLOCKED, no repeated launches/reinstall/config fix/kill bypattern/automatic source rollback. Read safe bounded startup diagnostics only if credential/private content can be excluded; never print raw logs/tracebacks/HTTP bodies. Preserve logs0600, report redacted categories. Source availability/card are distinct from test/model/evaluation readiness. Record loaded-source origin only if actual safe evidence exists; static path/byte proof alone not a runtime `sys.modules` claim. Don't inject runtime probes or wrap business code merely to manufacture it.

## 7. Evidence and terminal result

NEW239workspace result, active-code supplement and safe verification metadata: actual commands/exits/times, direct local gate check, before/after package/protected/source hashes/modes/counts, exact111digest, stashSHA+parents/main98/untracked13, stop/exit/freeport/newPID/listener/card proof, unchanged3000/8000, environment metadata unchanged, no new branchcommit/push or evaluation. Record any phase not completed and actual8080state, no implied later step.

Claim `LEGACY_SOURCE_AT_F42_VERIFIED` ONLY after source checks; `SYSTEMDEV_RESTARTED_CARD_AVAILABLE` ONLY after actual restart/readiness. Neither means legacy tests/evaluations passed, DB scoring/result persistence verified, caller hardening solved or feature accepted. Source return/lifecycleT142 only; T135 remainsopen/nativeworkpaused. Actual future evaluations go through existingDEVAPI separately bounded/authorized, monitoring8000 stays read-only.

ACK first. Admiral records and IMMEDIATELY sends SAME239 continuation; then actual preflight→gracefulstop→ONEstash→sourceverify→same-start/readiness→ONE terminalDONE/BLOCKED239. No additional ACK-only idle, no retry237, no unattended follow-on tests/services/model calls. Stop after terminal. If user/policy/scope/input cannot satisfy safety, BLOCKED with evidence, never broaden or fabricate readiness.
