# CR014 — Reduced approved Agentics-only consistency review

Date2026-11-05. Manual read-only review following local speckit.analyze.agent.md; no native Pi slash/skill invocation claimed. This SUPERSEDES the earlier full/API-scope review for current assignment.

## Approval/evidence

User explicitly answered the T125–T130/INTERNAL-source policy question: «si confirmo, se pueden leer task incluso de otro propietario». Final reduced scope/spec/plan/tasks/delta recorded in CR014 and canonical artifacts. Existing execution permission authorizes evaluator SERVICE to read selected sources internally across owners; no user-facing Task/API access grant. Original caller/per-user source ACL work consciously DEFERRED ISS017, not solved/proven. No /user/me/delegation option selected. API T131–T134, CLI, Quality, runner and CR013 untouched.

Source224 proves existing generic invoke top-level JSON passthrough and nullable read-model compatibility, not new CLI flags/security binding. Source223 maps exact physical retirement/reuse/tests. Source225 proposal remains unselected. User separately authorized targets.json dirty deletion; other dirty/untracked/ignored protected.

## Checks actually performed

- Canonical exported GIT_BRANCH_NAME/SPECIFY_FEATURE_DIRECTORY before prerequisite helper. Helper ran exit0: correct FEATURE_DIR and AVAILABLE_DOCS=[tasks.md].
- Structural stdlib checks: exactly six unique current implementation tasks T125–T130; gate/service-read/deferred-API markers present; spec/plan/tasks/contracts/historical handoff/design refs exist. Exit0.
- git diff --check clean.
- Stack team.sh status vs link_list: all4 connected, Agentics/API/frontend idle. Agentics branch feature/696-sre-response-quality; HEAD verified f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e. Dirty root README/targets.json/untracked observed without contents or secrets.

No product write/test/SDK/DB/model/network/build/ADO/delivery performed by this review. Optional analyze commit hooks NOT executed (no authorization). No product test passing claim.

## Coverage / consistency

| Requirement | Assigned coverage |
|---|---|
| FR-N01 selectors | T127,T128,T130 |
| FR-N02 approved service internal access/subject identity | T127 tests other-owner read allowed, state role/scope ignored, no new user ACL; T130 |
| FR-N03 native data/no replay | T127,T128,T130 |
| FR-N04 fixed typed native config/model | T128,T130 |
| FR-N05 safe alias/privacy projection | T127,T128,T130 |
| FR-N06 all units/Task weighting/stats | T126,T128,T130 |
| FR-N07 mandatory usage/progress/latch/timing | T126,T128,T130 |
| FR-N08 typed nullable v4/history/flags | T126,T128,T130 |
| FR-N09 UTC sampling/caps/service-scoped cursor | T127,T128,T130 |
| FR-N10 physical retirement/test migration | T125,T129,T130 |
| FR-N11 unchanged invoke/provider JSON/errors | T127,T128,T130, T135 read-back vs existing API |
| FR-N12 offline TDD/preservation/operational limits | T125–T130 |
| SC-N01–N03 | T126–T130; evidence judgment T135 |

No new task IDs/history renumbered. Dependency chain125→126→127→128→129→130 acyclic; exactly one product worker. T135 orchestration read-back follows source/test result, not a non-existent API implementation. 12/12 FR +3/3 buildable acceptance criteria have static coverage; runtime unverified. No HIGH/CRITICAL current-artifact contradiction identified. Historical stronger actor/API proposals explicitly superseded, not silently implemented.

## Limits to preserve

- Do NOT claim original caller authentication/source-owner enforcement or general Task access from successful evaluation. Existing run boundary only; service internal reads selected sources. No state claims as authority, no environment fallback new auth.
- No invented ALL/scheduled window/N/cursor compatibility for legacy incomplete CLI inputs. Canonical manual JSON can use existing transport; unchanged CLI lacks new flags/drops type/hides partial success today. Preserve full provider JSON, do not falsify it to appease CLI. C01 readers unchanged/profile-null already tolerated; no API test/docs/code edits required or authorized.
- Native attribution/subject ambiguity must remain unavailable, never guess session app_name/pairing/first-part/truncate evidence. Profile scorer/parser semantics retire explicitly in favor of pinned SDK; no fake0.
- Keep shared stat/obs/model/writer helpers, not old motor. Preserve exact ContextVars/bridge/tokens once, global tracking-fatal latch across groups and timing aggregate cursor. DB/index/write flags truthful and client close/cancel/drain tested offline.
- Current service scope in checkpoints is fixed by server, type+subject isolated; no use of state username/is_admin/scope. Historical marker only verifiably compatible, no silent reset.
- Only targets.json dirty work explicitly discardable; root README/all other dirty/untracked/ignored/local pilots not silently removed. No recursive cleanup.
- No ADO Task newly created/claimed. Assignment may reference null not-created tracking item with update_ado=false/commit=false; no invented number or delivery step. If repository governance makes absent item blocking, worker reports before writes rather than impersonating ADO update.
- No real judge/DB/API/artifact access, credentials/env dumps, services/installs/deploy/commit/push/PR granted; synthetic offline validation only. SDK/packaging tooling absent→report, not install or claim pass.

## Outcome

Reduced final gate recorded; ready to issue one bounded Agentics IMPLEMENT/CHANGE assignment for T125–T130. No API assignment. Implementation reality remains product checkpoint; result evidence will be reviewed before any completion claim.
