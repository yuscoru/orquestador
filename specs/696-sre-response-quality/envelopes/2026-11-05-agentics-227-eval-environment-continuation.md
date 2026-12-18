[ASSIGN id=696-agentics-227]
mode: IMPLEMENT
feature: 696-sre-response-quality
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
branch: feature/696-sre-response-quality
ado_task: null
spec_tasks: [T127, T128, T129, T130]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

# Bounded environment-readiness + continuation after BLOCKED226

worker: agentics
repository: /root/soarplus-agentics
change_ref: changes/CR-014.md
prior_terminal_result: results/2026-11-05-agentics-226-blocked-eval-dependencies.md
prior_scope_envelope: envelopes/2026-11-05-agentics-226-cr014-native-replacement.md

## New explicit authorization / scope

User asks to add pandas directly to existing /tmp environment and document reconstruction in runbook. ACTUAL existing environment is /tmp/sre-system-dev-venv (not typo -dev-env). User authorizes completing missing ALREADY DECLARED evaluation dependencies HERE, not creating another venv/recreating this one. This grants package-download/install operations needed for google-adk[eval]==1.27.5 readiness, NOT models/API/DB/artifact/service/cron/deploy or arbitrary upgrades.

Product writes remain OWN Agentics repo only. Additional authorized operational target: /tmp/sre-system-dev-venv dependency additions only; package-manager scratch/evidence under own scoped offline-validation area. Do not mutate global Python, CallAgent venv, another repo/environment, installed ADK/runner source manually, base refs, services or .env/secrets. Orchestration runbook is admiral-owned/read-only for you: RETURN safe exact setup recipe/version/readiness evidence for admiral to update it, do NOT write it yourself.

Read prior full envelope and current canonical spec/plan/tasks/contracts/retirement map completely, plus own governance/skills/checkpoint. This is NEW assignment227 after terminalBLOCKED226, not redoing or resending226. Preserve all partial226 code/tests/progress, baseline files and unrelated user work; T125/T126 already reported complete, do not fabricate rerun/reimplementation.

ACK before starting. Then perform phase1; report safe environment-ready progress if useful before phase2, without final DONE until all work complete. One final DONE or BLOCKED for227. No automatic further gate needed for approved remainder once environment is actually ready.

## Phase1 — existing environment readiness, no SDK patch/factory workaround

1. Prove repo/branch/HEAD and dirty partial tree. Read ISS018/prior evidence. Inventory ONLY package names/versions/module paths/hashes needed and available package managers, not pip freeze/direct_url or config/env/key values. Keep before snapshot constraints/evidence privately within own feature state; no credentials, raw installation URLs or user data. Pin/protect existing ADK1.27.5, current runner0.1.2/file hashes and all preexisting package versions; no --upgrade/--reinstall or unconstrained changes.
2. Audit declared eval closure from installed METADATA and SystemAgent extra (Jinja2/gepa/aiplatform[evaluation]/pandas/rouge-score/tabulate+required transitives), not assume pandas is sole missing package. Resolve/dry-run plan first using existing manager, explicit PUBLIC package index with secure transport. Disable private pip/uv configs, .netrc/keyring/proxy credentials, dotenv and secret environment inheritance; do not fetch private package sources or print secret URLs. No new package manager/global install, SDK/runner reinstall or changing pyproject just to match an accidental environment.
3. ONLY if plan ADDS missing declared evaluation packages/transitives while existing versions/ADK/runner/shared env are unchanged, install into exact existing /tmp/sre-system-dev-venv. User explicitly allowed this direct completion. If resolver requires replacing/upgrading/removing ANY existing distribution, mixing incompatible SDK/model route or outside-target write, STOP BEFORE mutation and return BLOCKED with safe names/version plan; don't guess broader authorization. No pandas stub/manual registry factories/lazy SDK replacement/SDK source edits to bypass dependency requirement.
4. Verify actual native registry import with guards AGAINST model/API/DB/network/credentials/providers before imports; real DEFAULT_METRIC_EVALUATOR_REGISTRY, metadata/path/hash preservation, declared closure/pip consistency with preexisting conflicts distinguished. Available test tooling may use prior existing pytest fallback, no test pass invented. Installation public-index network permission ends before readiness/model/test phase: return to offline guards. No model downloads/evaluation calls during setup. No actual dotenv/auth/userdocs/216–218 payloads read.
5. Return SAFE exact reproducible commands/constraints and installed package versions, manager used, before/after core checks and guarded registry readiness stdout/exit; no private index config or freeze output. Root runbook now has ISS018 warning and pending verified recipe. Send [ANSWER id=696-agentics-227] environment readiness evidence if phase1 succeeds; after safe-boundary continuation proceed phase2. If phase1 fails, terminal BLOCKED, no claiming native operation works.

## Phase2 — continue approved T127–T130

Apply EXACT acceptance in global current tasks/spec/contracts/map and full226 envelope, NOT a reduced workaround. Finish actual projected Mongo reader/superseded/source/group integration; fixed adjacent JSON/typed native config/core using actual SDK converter/registry/fresh evaluators(expected=None) and fake-judge tests; one Task weight/all invocations/coverage→current stats/v4 result+store; physical legacy/test/config retirement; full retained/new offline validation/packaging/reference evidence and product checkpoint.

Important current user policy: existing run boundary grants evaluator SERVICE INTERNAL selected-source reads even OTHER OWNER. No new /user/me/delegation/user-owner ACL or state role/scope trust. Original caller hardening ISS017 deferred, not solved or current blocker. Server-fixed service scope checkpoints, no cursor based on untrusted username/flags. Subject attribution/privacy/native pair safety/all-unit coverage still mandatory. API/CLI/Quality/runner unchanged, T131–T134 deferred. Existing CLI limits and provider JSON contract honest; no new implicit ALL/scheduled defaults or hidden changes to make old CLI work.

Keep canonical model/writer nullable+historical validation, pure stats (no duplicate implementation), same ContextVars/ADK usage sink/one TrackedJudge; global fatal tracking latch even SDK swallows, correct aggregate cursor timing, safe lifecycle/cancel/drain/client close/persist/checkpoint flags. No signature suffix/raw docs/state/secrets/prompts/actuals in logs/durable results; SDK-native semantics no profile parser/policy repair/score invention. CR013 paused. New code IN SystemAgent tool, no800line transplant/new framework/dead parallel old engine.

User explicitly authorized deleting targets.json including its local changes; all other dirty/untracked/ignored/root README remain protected. Retire exact map paths/tests, no recursive cleanup/skips/xfails/unapproved omitted assertions. Original baseline354pass/3known-exclusivefail and357nodes kept as evidence, not reset. Latest90 safe subset is not full native pass; actually run retained/full+native fake tests and reconcile node migration/removal/new counts before completion. Guard old /dev/null/Prometheus probe behavior as documented, no privacy/network guard weakening.

No real DB/API/provider/model/judge/business-artifact calls, services/restarts/activation, package changes outside phase1 authorization, ADO/commit/push/PR/deploy. Do not start SystemDevAgent while handler skeleton/incomplete. Product progress authority remains local tasks/checkpoint/CR-014-IMPLEMENTATION.md; orchestration artifacts are read-only. Return DONE only with actual criteria/readiness/validation evidence and exact paths; otherwise BLOCKED truthfully with partial state. No invented ADO id or delivery claim.
