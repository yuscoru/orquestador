[ASSIGN id=696-agentics-228]
mode: IMPLEMENT
feature: 696-sre-response-quality
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
branch: feature/696-sre-response-quality
ado_task: null
spec_tasks: [T127, T128, T129, T130]
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

# New bounded continuation after terminal227; ONE platform pin change approved

worker: agentics
repository: /root/soarplus-agentics
change_ref: changes/CR-014.md
prior_terminal: results/2026-11-05-agentics-227-blocked-eval-version-conflict.md
inherited_full_scope: envelopes/2026-11-05-agentics-226-cr014-native-replacement.md
inherited_setup_controls: envelopes/2026-11-05-agentics-227-eval-environment-continuation.md

## New user permission (only exception to previous additions-only rule)

User explicitly answered «autorizo» to exact plan: change ONLY existing google-cloud-aiplatform1.165.1→1.148.1 in existing /tmp/sre-system-dev-venv; add pandas2.2.3 and other missing declared eval deps; KEEP google-adk1.27.5, runner0.1.2, litellm1.82.5 and EVERY other existing version. No new/recreated env/global/CallAgent mutations; no manual SDK source edits/upgrade/mode/provider change. API repo/CLI/Quality/runner product code unchanged, no models/DB/services/delivery permission.

Admiral metadata-only dry-run resolved compatible closure (not native runtime proof): results/2026-11-05-eval-compat-plan/RESULT.md and resolve-proposed.txt. Actual254distribution versions verified unchanged after analysis and again while approved constraints generated. EXACT approved constraints (270 pins =254 existing incl ONE replaced +16 additions):
/root/soarplus-dev-orchestration/specs/696-sre-response-quality/results/2026-11-05-eval-compat-plan/constraints-approved.txt
Read-only to you, do NOT edit orchestration files. Original proposed/old constraints remain historical evidence, not current instructions to freeze AIP1.165.1.

Exact additions16: absl-py2.5.1,defusedxml0.7.1,gepa0.1.4,google-cloud-iam2.24.0,joblib1.6.0,narwhals2.28.0,nltk3.10.4,numpy2.5.4,pandas2.2.3,pytz2026.6,rouge-score0.1.2,ruamel-yaml0.19.1,scikit-learn1.9.1,scipy1.18.1,tabulate0.10.0,threadpoolctl3.8.0. Plus AIP replacement1.148.1. If resolver now proposes ANY other addition/version change/removal, stop BEFORE install and report. No unconstrained resolver drift.

## Phase1 — apply and verify approved environment plan

ACK before starting. Prove repo/branch/partial state/core hashes, current version snapshot equals original254 baseline (if changed unexpectedly, stop). No redoing/losing226 partial code or227 evidence. T125/T126 preserved. Existing pip/uv available, no new manager install.

Use existing uv + target /tmp/sre-system-dev-venv/bin/python, env -i with minimal PATH and own empty HOME/TMPDIR, --no-config --no-cache --no-python-downloads --keyring-provider disabled --default-index https://pypi.org/simple --link-mode copy; no .env/.netrc/private config/proxy credentials. Copy/read approved constraints safely, no pip freeze/direct_url/config/env/key prints.

Dry-run FIRST with exact approved constraints and explicit google-adk[eval]==1.27.5, google-cloud-aiplatform[evaluation]==1.148.1, pandas==2.2.3. Verify plan EXACT one oldAIP removal/replacement +16new, not SDK/runner/LiteLLM/other versions. ONLY then same constrained install in existing target; public package downloads/build tools needed for declared deps permitted, no model/data downloads. Do not recreate temp env or touch other env. If failure/partial install, preserve evidence/state and report exactly, no unauthorized reset/rollback/reinstall broader stack.

Verify target metadata snapshot expected270, all253other original versions unchanged, AIP1.148.1 and16new exact pins; ADK/runner/LiteLLM source hashes/versions preserved. uv pip check and actual DEFAULT_METRIC_EVALUATOR_REGISTRY import with offline network/real DB/model/credential/dotenv guards before imports. No pandas stub/alternate factory/SDK patch or native pass inferred from metadata. Real package-managed AIP version replacement is authorized, not manual SDK source modification.

Send [ANSWER id=696-agentics-228] SAFE environment readiness progress (exact applied commands/versions/core checks/registry probe outputs+exit, no secrets) so admiral updates owned RUNBOOK-local-systemdev-api-frontend.md. Do not edit orchestration runbook yourself. After next safe-boundary continuation, phase2 already authorized. One final DONE or BLOCKED for228, not final DONE just for package setup.

## Phase2 — finish T127–T130 with ORIGINAL exact criteria

Read full226/227 envelopes and canonical current reduced spec/plan/tasks/contracts/retirement map. Only one current Agentics assignment; no API tasks. Complete projected native source/effectiveTask/group pipeline; fixed adjacent JSON/typed SDK core expectedNone, one Task/all invocations/coverage→stats→typed v4/store/partial safe command results; same ContextVars/usage/progress/latch/timing/cancel/close/flags; physically retire old engine/ETL/config/profile/wrappers/exclusive tests and migrate coverage; actual full retained/new offline suites/packaging/reference evidence/checkpoint. No800line move/dead parallel fallback/skips/xfails.

Existing command execution boundary authorizes evaluator SERVICE INTERNAL selected-source reads INCLUDING other owners (final user policy); no /user/me/credential-principal/source-owner ACL or state role/scope trust, no end-user Task/API access grant. ISS017 deferred, not solved or current blocker. Server-fixed service cursor scope/type/subject; no silent legacy marker/reset/implicit ALL/scheduled defaults. Unknown/ambiguous native attribution/subject/pair/coverage→unavailable, not guessed0. AppDetails absent not gate; current2metrics/current LiteLLM model config unchanged. No target replay/Runner/tool inference.

Delete targets.json incl local changes only as specifically authorized; preserve root README/all other dirty/untracked/ignored/local pilots. No recursive cleanup. No API/CLI/Quality/runner/installed ADK source edits, new public launcher, altered existing user Task permissions or fixes hidden under setup. Full provider JSON honest; unchanged CLI limits not fixed/promised. Product code/projections/checkpoint only own repo, orchestration read-only; operational package target only existing /tmp env plus own scratch.

Return to existing offline guards after setup. No real API/DB/auth/provider/judge/business-artifact calls, actual env/keys/rawcaptures reads, services/restarts/cron/SystemDevAgent start, ADO/commit/push/PR/deploy. Product still not ready until actual work/validation; expected guard-backed fake-model native tests, not real scoring.

Provide exact changed/deleted paths, original baseline357/354pass3knownfailure provenance preserved, new/retired/migrated nodes accounted, actual after/native tests and limitations. Record product local tasks/checkpoint progress, not orchestration copies. DONE only against all acceptance evidence; otherwise BLOCKED with precise partial state. ado_task remains intentionally null/no new item/authorization; do not invent or update one.
