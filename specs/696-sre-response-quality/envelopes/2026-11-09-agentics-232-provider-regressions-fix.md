# ASSIGN696-agentics-232 — five provider regressions, FIX ONLY

```yaml
protocol_version: '1.0'
mode: IMPLEMENT
feature: {ado_user_story: 696, slug: sre-response-quality}
source:
  artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
assignment:
  kind: FIX
  issue_ref: issues/ISS-019.md
  ado_bug: null
  ado_task: null
  spec_tasks: []
  reproduction: Source-counterexamples in ISS019 R1/R3/R6/R7 and related ISS020; API109/provider229/230 evidence. Native record misses current judge slot; logical agent metadata omitted from window; SDK logs uncontrolled Property/label text outside safe tracking; explanation flag uses synthesized aggregate boilerplate; multi-history inference can join separate session Tasks. No live reproduction claimed.
  expected: Existing FR-N02/N03/N05/N07/N08 and C03/C07/C08 require attributable native sources, same contexts/accounting, no private log content, truthful metadata/current consumer fields and reliable subject aliases. Fix within these requirements, no spec/contract amendments.
repository:
  name: soarplus-agentics
  path: /root/soarplus-agentics
  branch: feature/696-sre-response-quality
worker: agentics
objective: Correct ONLY the five confirmed provider defects with regression-first offline proof; retain native engine/retirements/current API and protect unrelated dirty work. Do not implement CR015 T136–T138 yet.
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
```

## Authority / boundaries

User final CR015 gate2026-11-09 «si lo apruebo» (actualUTC checked; older analysis filenames retain context-derived11/06 labels) explicitly approved local Agentics/five corrections then T136–T138/offline tests. This is FIRST step of approved execution order, a FIX with empty spec_tasks. CR015 CHANGE follows ONLY after separate terminal result/evidence acceptance, not automatically. No ADO Bug/Task exists: nullIDs intentionally disclosed under user noADO permission; don't invent/create/update. If repository governance cannot accept this restricted local work, BLOCKED, not workaround. Same feature branch unmerged; prove repo/HEAD/branch before every write perrules, no branch/reset/merge.

Read product AGENTS/constitution/scoped instructions and local IMPLEMENTATION-CHECKPOINT.md. Implementation truth remains there; orchestrator results are assignment/evidence only. Read global spec/contracts/tasks and approved changes/CR-015.md D5 for context, but FIX never amends spec/plan/contracts or implements new selectors/cursors/policy. Local checkpoint/issue-progress only for scoped FIX; no claim T136–T138 done. Original CR014 criteria/retirement map/protection envelope226 and approved environment228 remain constraints, never widened by this FIX.

## Exactly authorized defects / acceptance

1. **ISS019 R1 — applied judge context:** populate EXISTING raw_eval_history.monitoring.judge_model with actual fixed validated configured route consistently with criteria. Synthetic canonical writer + current-projection-shaped read-back verifies slot and existing evaluator mapping, not just fingerprint. Keep openai/ prefix truthfully; no claimed physical provider resolution, new API fallback/field/profile/model override.
2. **ISS019 R3 — alias parity:** derive exact aliases from UNIQUE trusted registry record, include logical name+real_name in window completed/failed/known-subject predicates; canonical result identity staysreal_name. ID/window parity with metadata.agent=logical name; both input aliases; ambiguity/homonym/source-type/root filters remain strict. No guessed spelling/regex/user-supplied alias list/manifest/API changes. Existing test input-alias with real stored metadata alone isn't enough.
3. **ISS019 R6 — SDK logging containment:** standard logging containment at actual pinned emitters, scoped by SAME canonical current_tracking, BEFORE all handlers. Cover already-interpolated msg, args, exc_info/exc_text/stack_info, not just args. No root/runner/SDK file patch, parser/prompt/response/metric formula change, global other-agent silencing or CR013 tracing. Real SDK + fake native-format unknown Property WARNING and unknown label DEBUG canaries must not reach fake stderr/caplog/agent_logs/returned/result bodies; native scores/NOT_EVALUATED/calls/usage unchanged. Hallu252/565 nominal reachability NOT established: synthetic LogRecords may test containment there, not parser faults sold as ordinary reproduction. Concurrent outside-context vs tracked eval, cancel/reset/isolation and healthy fatal-tracking/usage behavior covered.
4. **ISS019 R7 — truthful explanation presence:** bool from ANY matching VALID MEASURED per-invocation rubric with nonempty string rationale.strip(); SDK overall aggregate placeholder/None/empty/whitespace alone False. No full-rationale completeness promise/content-quality heuristics, persisted text or invented reasoning. Native scores/statuses unchanged. Current .rubrics shape stays. Fixtures boilerplate/allNull/empty→False and substantive native unit→True, reader-shaped flag propagation covered.
5. **ISS020 — selected source ownership:** fail closed unsupported multi-user-history→multi-root session join without sufficient sameTask linkage; no[0]/last/shared-session/child flattening or per-user ACL/auth retrofit. Normal single-root multipart/time/final correlation216/217-shaped path preserved with honest nonuniversal-FK limit. Synthetic crossTask/sharedsession/repeated-input/child counterexamples no judges/guessing, safe unavailable not0. No new runner capture/FK/state fields. Don't silently discard genuinely demonstrable multiple roots to force DTO. Existing synthetic multi-root Task fixture is NOT producer proof; move/retain actual SDK multi-invocation aggregation/all-unit/task-weight coverage as helper-level tests with explicit attributed-input precondition, not green source ownership test. Preserve statistical coverage, no blankettest deletion/skip/xfail.

## Required validation / result

- Before edits record current guarded FULL retained feature+SystemAgent baseline. Prior122PASS/0skip is known log evidence, not substitute rerun or proof of five gaps. Existing fixture/harness can be adapted ONLY to correct actualsource/fake native format, not SDK/parser fabrication. Actual package/registry/converter/ADK bridge, fake model/DB collections only.
- Write regressions FIRST; capture actual red failures then green perdefect. Run full retained/new suite after changes, no silent collection loss/skips/xfails/deselection. Explain node deltas/test moves (esp source multiroot fixture vs helper coverage); retain prior baseline357/354+3known-exclusive retired facts, don't rewrite them or require obsolete engine tests back.
- SAME current_tracking/current_usage_sink/bridge; one fresh evaluator/TrackedJudge; usage received once before failures; shared fatal latch even SDK swallow; no scores0 invented, no rootcallbacks/targetreplay/artifact fetch. Lifecycle/partial/per-groupUUID/ACK/cancel/drain/timing/clientownership preserved. CR015 delta still NOT implemented by this step; don't claim it tested.
- Static/import/compile/active refs/JSON resource checks using existing tooling only;83mapped deletions remain physically absent, no legacy restoration/cache cleanup. Fixed adjacent JSON unchanged.270 approved packageversions/core hashes + protected rootREADME hash preserved; no package operations. Existing missingwheel tooling explicitlynotbuilt, no install.
- Update local IMPLEMENTATION-CHECKPOINT.md and safe FIX result with what waswrong/changed, exact paths, red/green/fullcommands/exits/counts/no-skip, source-vshelper scope, privacy negative evidence and what NOT run. Product plan/spec untouched by FIX. Return ONE terminal DONE/BLOCKED after ACK, no commit/push/ADO/PR/deploy.

## Write and execution scope

Product code: agents/system-agent/tools_sre_quality.py; surviving tools/sre-response-quality/sre_quality/observability/{__init__,eval_tracking,eval_timing}.py and a small standard-log containment helper in that SAME existing home if necessary. Current canonical ContextVars stay defined once, no duplicate sink. No new business module outside SystemAgent. Canonical model/writer/stats are regression inputs, not refactor scope absent required direct defect evidence; report need before widening.

Tests: agents/system-agent/tests/{offline_runner.py,sre_quality_support.py,test_sre_quality_*.py}, retained helper tests only as needed to regress unchanged canonical observability/metadata; actual agents/system-agent/tests/test_tools.py bridge coverage preserved. No API/CLI/Quality/frontend/runner/installedSDK edits/tests. Documentation only local FIX checkpoint/result (and test-meaning comments), no repository rootREADME or product planning amendments.

Environment: existing /tmp/sre-system-dev-venv EXACT approved270 distributions. Use existing guarded offline_runner env-i/-I -S -B setup and test-only fallbackpytest as alreadyverified; no .env/privatefile/runtimecredential reads, realDB/API/HTTP/provider/judge/artifact calls, package/download/newvenv/globalPython/CallAgentenv mutations, service/cron/start/restart/deploy, telemetry network. Synthetic envvalues only for tests, not installed credential inspection. Static metadata/hash/source reads allowed, no manual SDK patches.

Protection: all original unrelated dirty/untracked/ignored/localpilots/rootREADME preserved bytewise; targets.json ALREADYauthorizedremoved, don't recreate. No recursive cleanup/delete/reset/stash or broad gitadd. No real data captures/backup of retired dirtytargets. No SourceOwner/originalcaller hardening (ISS017deferred, service internal cross-owner approved), no new /user/me, no permissions/API drift. CR013paused, logging containment is NOT private tracing activation.

Missing dependency/tooling/context or criterion needing contract/spec change→terminal BLOCKED with exact safe evidence; don't install, loosen tests, markunusedcodefunctional or implement CR015 to dodge a FIX. Deliver strictly local and truthful.
