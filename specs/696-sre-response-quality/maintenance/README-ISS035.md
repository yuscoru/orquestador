# ISS035 — COMPLETED USER manual deletion, no archive/copy

**CONSUMED / DO NOT REPEAT.** USER executed --apply, reported DELETED30/no archive. Independent2026-11-11T13:30:29Z confirmed all30 absent, root84%/1.7Gfree, currenthost12fivefilespreserved, all3originalservicePID/listeneridentitiesunchanged. Acceptance `../results/2026-11-11-user-vscode-cleanup-accepted.md`. The instructions below are historical operation evidence, not future cleanup permission; frozen missing/replaced targets will refuse a repeated run.

USER explicitly selected: «borremos la cache y las trazas antiguas, no almacenarlas en /tmp, si no borrarlas tambien».

This authorizes the user's selected disposal of 10 cached extension ZIP/signature packages +20 old AHP diagnostic traces, **not installed extensions/current AHP group/private conversation stores/repos/venvs/Git/recovery**. Shared `/root/.vscode-server` remains outside every agent's repository write ownership; agents prepared/checked this helper only. USER executes the actual unlink operation manually. Root-target deletion was confirmed from USER's terminal result and independently verified; agents did not execute it.

## Run once from your terminal inside the pod

```sh
/usr/local/bin/python3.12 -I -S -B \
  /root/soarplus-dev-orchestration/specs/696-sre-response-quality/maintenance/iss035_vscode_cleanup.py --apply \
  && df -h /root
```

Without `--apply` (or with `--check`) this is strictly a read-only preflight. There is no `--force`, wildcard, recursive delete, alternate manifest/root, automatic retry, signal, network call, install, archive, copy, target-body read/hash, or `/tmp` output. Directories remain. The only deletion primitive is `os.unlink(basename, dir_fd=pinned_directory)` for a row of the frozen exact allowlist. Plan SHA is public filesystem metadata, **not hashes of private log bodies**.

Before any unlink: public plan SHA, canonical nonsymlink root/dir IDs, exact file device/inode/size/mtime/ctime/mode/uid/gid/nlink, age>=1h, unchanged cache/old-group inventory, 15s stability observation, procFD/mapping inode-reference scans, backend/frontend PID/start/exe/cwd/listener identities. Rechecks immediately before each unlink. Ignores current/new AHP groups12+; their normal appends/rotation do not require frozen live-log mtimes.

Checks reduce concurrency risk, do not freeze other processes or make a 30-file transaction atomic. No claim zero race/zero-future-use. If anything changes, permission/readability fails, user interrupts, or unlink fails: `STOP_NO_RETRY`, nonzero exit, exact `deleted_files` count. No automatic rollback or archive is possible for deleted diagnostics. **Do not force/retry; share that result for scoped review.** Re-running after success also stops on missing frozen files; newly created caches/logs are not implicitly approved.

## Validation actually run by admiral

- 11 stdlib unittest cases **PASS** in 2.490s. All mutation tests used harmless newly created fixtures **inside orchestration/maintenance**, never real shared-root targets. Tests cover default no-delete, exact30 removal/protected and current-group preservation, SHA refusal, changed file and during-observation writes, target-symlink refusal, held FD refusal, new download/old rotation refusal, service drift, partial-error count/no retry. Fixture current log is allowed to grow, not mtime-frozen.
- Real shared-root helper `--check` **PASS**, 30 files /estimated1311.0MiB (~1.28GiB), `deleted_files:0`, `archived_or_copied:false`. Available root before348692480B/after347119616B during live unrelated logging. No `--apply` against real roots executed by agents.
- Actual root metadata at13:04:34Z:97%374Mfree; all3listeners2202941(front)/16661(API)/2133570(SRE) unchanged. Current source updates are only new orchestration maintenance helper, metadata plan, tests and audit documents; no product/Git-delivery/runtime/package/profile changes.

Files: `iss035_vscode_cleanup.py`, digest-pinned `iss035-vscode-targets.json`, synthetic `test_iss035_vscode_cleanup.py`. Module and every new named Python definition have purpose/privacy/invariant docstrings. Actual cleanup result/space/service verification subsequently completed as the banner records; not inferred from preflight/tests alone. Existing disk diagnosis: `../results/2026-11-11-root-growth-cleanup-candidates.md`; issue `../issues/ISS-035.md`.
