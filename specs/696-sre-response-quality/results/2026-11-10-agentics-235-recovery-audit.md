# Full received ANSWER235 — recovery audit, no execution

Code-fence presentation normalized for storage; report content/commands preserved, commands NOT executed.

```text
[ANSWER id=696-agentics-235]
mode: ANALYZE ONLY — actual recovery audit complete; no files/backups/refs/index/restore/tests/imports/env/package/service operations created or executed. No236/233 code.

## IMPORTANT NEW FINDING — “no commits” needs qualification BEFORE user assurance

Feature branch facts are still true: HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, feature/696-sre-response-quality, last branch commit2026-10-30T14:07:06Z; f42..HEAD EMPTY; staged diff EMPTY. No manual feature commit/push performed by this worker. Historical696 commits exist.

BUT ordinary `git log --all --since=2026-11-05 -- <governed source paths>` discovered SEPARATE LOCAL checkpoint commits under `refs/agents/d5bec979-7214-44eb-9e25-76ac72a4344d/checkpoints/turn/*`, titled “Agent host session …”. Therefore **cannot tell user there are no Git commit objects containing the native evolution**. Narrow statement “no new commit on feature branch/no worker delivery” remains true; absolute “nothing committed anywhere” is false. No mechanism/config/private session contents investigated, no refs changed/deleted, no remote access/publication proof. Creation is not from any git commit command I ran; “Agent host” attribution is from metadata/title, not a verified implementation diagnosis.

Metadata-only examples:
- `0e4ee2563cfdb99935761fdfbd0012eb2e63007c`,2026-11-05T10:29:26Z, root commit titled baseline checkpoint, ref turn/0.
- `8558e7debc3675536430fe4183dfc3e64fff65af`,2026-11-10T08:55:38Z, turn11 start, parentab85ef01…; currently reachable through turn11 checkpoint descendant7e14c626… . Do not treat mutable turn ref as immutable retention guarantee.
- At8558, ALL28 currently present owned native files have EXACT raw Git blob byte matches, and ALL83 declared deleted paths are absent: **111 governed code/config/test paths match current native state**. Verified only those allowlisted paths, not whole checkpoint/private files. This is actual native source preservation evidence already in Git, NOT a new backup created here; retention/independent-disk safety/remote absence NOT proven.

### New targets.json recovery candidate, metadata ONLY

Original readiness caveat needs updating, not silently dropping:
- f42 committed targets blob `6b07ab9a3938ec87bca7e6be9b52cc462953cf13`,7182bytes.
- automatic baseline0e4ee targets blob `71a9d372cf864e908f57e89b46640ad5f21dbf97`,7608bytes, EXISTS.
- On EXACT104 baseline tracked subsystem paths (101tools +3SystemAgent modified paths), f42 versus0e4ee differs ONLY targets.json; facade/log_eval blobs are identical.

Thus there IS a concrete pre-native candidate for the dirty manifest, rather than only an unsupported hope. I did NOT read/diff/extract its body or search private sessions/env/pilots/dangling objects. Without matching an original recorded checksum or authorized semantic inspection/provenance acceptance, do NOT claim7608 is exactly the last runtime-used working configuration. Also cannot now say original bytes irrecoverably lost. The old226 instruction forbade worker backup and authorized dirty deletion; these separate automatic checkpoints are a new fact requiring intake/user reconciliation, not permission to inspect/retain/delete private checkpoint trees.

## 1. What is exactly recoverable / provenance

Current code hashes still match accepted232 for all7 recorded code/test files; rootREADME29bcc25… unchanged. APIHEAD97d806a364ce16f103417c61ebe7fc26a4961000/frontend73f8812a99234341a67d0552831bdc26b50d056c/orchestrationb27f562c796315fe2e92f075def2080920d81987 rechecked metadata only. No native branch commits/staging changed during audit. Source audit clock checked09:02:57Z2026-11-10; checkpoint ref discovery afterward within same audit.

Verified by git cat-file --batch-check: **ALL98 touched tracked paths have blobs at f42**, not just3sample paths. Current15M+83D exactly match governed changed-paths manifest. tools subtree101tracked =83deleted+12modified+6untouched; plus3SystemAgent modified gives104baseline tracked scope. There are13current new regular non-symlink native files. Only other tracked dirty path is PROTECTED rootREADME.

Key f42 objects:
- host facade:5cbdd46422c5bf762d7a87a00439bb8b487bf14f (1247bytes).
- log_eval:5933d813d25a70cc714d12c10e4547d6b1ce8baa (44360bytes).
- command/runner:e0a121326868ad1f75f2362eb57ec4945054aea2 (22133bytes).
- targets committed version:6b07ab9… above.

So **tracked legacy code recovery is concretely possible now** from fullSHA; source is not lost by working deletion. f42 means latest committed pre-native repository tree, NOT automatically last-known-deployed/green environment. Baseline0e4ee supplies a separate candidate dirty-config variant, not permission to replace all files from its tree.

## 2. Exact managed allowlists / protected exclusions

Use existing safe `offline-validation/changed-paths.json` as explicit15M+83D list (already verified against actual status) plus TWO232new paths. `retired-paths.json` is exact83D authority; no directory globs or broadrestore. Future manifest must pin paths/blobs/hashes/modes/presence and be refreshed/reviewed if later236 adds files.

15modified tracked:
- S/{README.md,agent.py,tools_sre_quality.py}
- T/{check_eval_runtime.py,eval_environment.py}
- T/sre_quality/evaluation/{__init__.py,window_stats.py}
- T/sre_quality/observability/{__init__.py,eval_timing.py,eval_tracking.py}
- T/sre_quality/persistence/{agent_eval_result.py,writer.py}
- T/tests/{test_eval_tracking.py,test_local_agent_eval_result.py,test_local_writer.py}
(S=agents/system-agent,T=tools/sre-response-quality.)

13new to preserve/quarantine individually:
S/sre_quality_eval_config.json;
S/tests/{offline_runner.py,sre_quality_support.py,test_sre_quality_boundaries.py,test_sre_quality_coverage.py,test_sre_quality_dispatch.py,test_sre_quality_helpers.py,test_sre_quality_native.py,test_sre_quality_observability.py,test_sre_quality_regressions.py,test_sre_quality_runtime.py,test_sre_quality_selection.py};
T/sre_quality/observability/native_logging.py.

Six untouched T tracked paths need NO restore: sre_quality/__init__.py; observability/sre_usage_events.py; persistence/__init__.py; tests/{test_eval_timing.py,test_sre_usage_events.py,test_window_stats.py}. Source pyproject/__main__/tools.py/test_tools.py unchanged; no environment/boilerplate regeneration.

Excluded from ALL copies/quarantine/restore: rootREADME; .env/.agents/.vscode and other agents' .adk/uv.lock/tests/evals/scripts; harvester DB/egg-info; audit/capability tools; ignored docs/specs/private captures/integration-pilot/caches/venvs. Keep current checkpoint/planning/results in place; if eventual activation occurs add accurate active-code note under separate authorized docs work, not erase native history. No whole-checkpoint checkout/archive: it may contain unrelated/unreviewed data. No body inspection of private files needed for this audit.

## 3. Safe reversible plan — TEXT ONLY, NOT authorization/execution

Preferred preparation is a scoped source recovery package / isolated source export INSIDE own repo, e.g specs/696-sre-response-quality/.recovery/<approved-id>, not full worktree/clone. Hidden/source-only directory avoids accidental pytest collection. Full worktree adds Git administrative state and checks out unrelated tracked files; cannot assume it excludes private .env or user material. Outside-repo worktree also violates worker write ownership. No branch/tag needed to refer to full f42; a new branch atf42 would NOT save untracked native files.

**A. First preserve CURRENT native, before any overwrite.** Under a new explicitly allowed non-destructive preparation:
- Capture reviewed NUL pathlists98tracked/13new, SHA256/raw blob IDs/modes for28present files,83absence records, full baseline/checkpoint SHAs and protected exclusions.
- Save a scoped binary diff f42→native for EXACT98paths, plus individual raw-byte copies of15modified+13new safe code/config/synthetic test files. Git diff alone misses13untracked; raw copies protect exact bytes/modes/EOL independently of filter/patch behavior. Verify copies hashes BEFORE proceeding. No .env/private pilot/capture/archive of repository.
- Existing8558 checkpoint proves current managed bytes are in Git already, but don't rely silently on its retention or copy its whole tree. Explicit scoped package is independent of that automatic-ref lifecycle, though still same PVC unless another storage permission exists.

Example future preservation command, only AFTER safe manifest/copy permission (NOT RUN):
repo=/root/soarplus-agentics
base=f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e
# snap is approved own-repo recovery directory; tracked[] loaded from validated98path NUL list.
git -C "$repo" diff --no-ext-diff --no-textconv --binary --full-index "$base" -- "${tracked[@]}" > "$snap/native-vs-base.patch"

**B. Prefer inspect/verify old SOURCE IN ISOLATION before live-tree switch.** Individually export ONLY approved baseline code/config/test blobs into an isolated mirror, verifying file hashes. Per-file primitive AS TEXT ONLY:
git -C "$repo" cat-file blob "$base:$relative" > "$legacy_export/$relative"
Create approved parent dirs first; reject path traversal/symlinks/collisions. For targets choose explicitly between committed7182bytes or authorized candidate7608bytes after read-only/provenance review; never reconstruct from private logs. No process/service/dependency change. A fake guarded old import/smoke needs a further test permission and an audited isolated-root harness: existing harness derives ROOT/fallback pytest path from its own location, so blindly copying/running it could mix current helpers or miss fallback tooling. Validate imported __file__ origins; no real providers/DB. Full old357suite may also reference unrelated agents; don't copy those/private environments merely to force a green claim.

**C. Actual in-place recovery ONLY after explicit user go-ahead IN EXECUTING AGENTICS SESSION and approved scope/operational coordination.** Stop if current hashes/status/HEAD differ or tests/native files need newmanifest. Quarantine individually the13new native files to approved safe directory BEFORE restore (otherwise pytest/imports can mix old and new). Preflight every destination absent, then verify moves. No recursive deletion.
# TEXT ONLY; tracked98 NUL manifest already reviewed, current-native preservation verified.
git -C "$repo" restore --source="$base" --worktree \
  --pathspec-from-file="$snap/managed-tracked.nul" --pathspec-file-nul
No --staged, branch reset or checkout. Then verify98paths equal chosen baseline,13new are quarantined, rootREADME/protected paths unchanged/index unchanged. If candidate targets authorized, restore ONLY its pinned blob as a separate explicit choice. Fail mid-step: stop and use saved raw-file/presence map, never improvise broadreset. A running process may retain old imports or observe a partial swap; Git does NOT reload/roll back services. Operational activation/restart is a separate permission.

**D. Rollback OF rollback**, also a future destructive operation requiring own-session go-ahead: first preserve any subsequent LEGACY-owned edits; require scoped old tree matches recorded baseline, otherwise STOP. Validate patch touched paths exactly98 and applycheck before any change:
git -C "$repo" apply --check "$snap/native-vs-base.patch"
git -C "$repo" apply "$snap/native-vs-base.patch"
This reintroduces15native modifications/83declared absences; alternatively quarantine83restored legacy files and restore15raw copies. Return13native files individually from quarantine with collision/hash checks. Verify all111presence/bytes/modes against saved native manifest. No git clean/reset-hard/broadstash/rm-r or “checkout native branch”: there is no native feature-branch commit to select. Don't apply raw candidate-target variant inconsistently with patch base; record/reconcile that variant first.

## 4. Code ≠ environment ≠ last working runtime/data

Versions-only artifacts environment228/before-versions254 and after-versions270 were compared in memory: exactly google-cloud-aiplatform1.165.1→1.148.1;16additions, no removals,253other originals unchanged in those manifests. Four protected core hashes lastverified232; source files unchanged. Manifests do NOT capture secrets/provider routing, wheel/build/system-library state or deployed commit. No reverse packages/newvenv/services requested or run. Old code compatibility with current270 is a source hypothesis, NOT a fresh test; restoring254 may need package/network/newvenv permission/resolution and is NOT implied/necessary to attempt code recovery.

Known historical working evidence exists, not invented: local checkpoint0bis/§119 records DEV API/A2A Jira5cases/25calls/901.654s/404356tokens and successful checkpoint; query-builder n1/81737tokens; historical callagent readback. §121 records507tests+3subtests and pilot/tracking commits4197d43/0683ee2; both commit objects confirmed. BUT those are dated Oct15 proofs, mention an older runner pin096ac69… and not a verified f42+current270+currentprivateconfig deployment. Initial226357collected/354PASS+3knownfail is pre-change working-tree harness evidence, not pristinef42/current-restored smoke; no old tests rerun235. Native144PASS is native/fake evidence only.

No real DB/provider writes in this native implementation were authorized/executed; tests use fake ACKs. Git recovery does not erase real task/results/log/usage history or restore external data if other operators changed it. No data migration/reversal proposed. Environment/service/account/cron/physical model readiness remains unverified.

## 5. Assurance we can truthfully give / smallest next step

A) **Committed legacy code:** YES,98affected blobs+untouched scope verified from fullf42; exact scoped code recovery possible.
B) **Exact previous dirty working tree:** NOT guaranteed globally. Strong new governed-code baseline0e4ee contains a distinct dirty-target candidate;103/104scope blobs matchf42. Need user reconciliation/authorized targeted review before claiming last working targets config; no private-tree restore/search. Current native111scope already matches automatic8558 snapshot, but retention is not certified.
C) **Runtime-known-working now:** NO. Historical proof is real, exact restored runtime/currentenv/config/live behavior NOT tested.
D) **No native commits anywhere:** NO as an absolute statement because refs/agents checkpoint commits contain native bytes. No new feature-branch commits/index/delivery remains YES. No push by us; remote absence of auto checkpoints not verified offline.

Recommend BEFORE236: record/intake this checkpoint distinction and targetcandidate in recovery readiness, explain it to user in admiral session; clarify intended “no commit” assurance. Ask minimal further permission for ONLY targeted safe candidate-manifest inspection/provenance comparison and/or a NON-DESTRUCTIVE scoped recovery package28files+manifest/diff, no activation/private backup/Gitref manipulation. Verify package, accept/disclose dirty-config/runtime gaps, then release a new implementation assignment with mandatory Python comments. Isolated legacy fake smoke is optional separate bounded validation permission; actualrestore/destruction requires direct executing-role user go-ahead later. Do NOT delete automatic refs or assume permission to disable harness because discovered.

Audit only, no backups/archives/extract/worktrees/refs/restore/index/commits/push/ADO/tests/imports/env/private bodies/services/package changes made by my commands. Code-documentation requirement noted for future236, not edited now. FIX232 unchanged;233 supersededbeforeACK;235 produces evidence/plan, not rollback or newcode.
```

Note: command snippets retained as documentation ONLY, not executed. All proposed future writes/restore permissions remain gated. Filename/reference auditdate matches actualUTC2026-11-10.
