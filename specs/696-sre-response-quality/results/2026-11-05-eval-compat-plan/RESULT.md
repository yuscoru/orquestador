# Eval dependency compatibility PLAN — not installed

Date2026-11-05. Follows terminal BLOCKED227, environment issue ISS018. No assignment/installation or product-code continuation from this analysis.

## Original conflict

Existing healthy base: google-adk1.27.5, runner0.1.2 with exact litellm1.82.5, google-cloud-aiplatform1.165.1. Adding declared SDK eval extra demands aiplatform[evaluation], whose1.165.1 requires litellm>=1.83.7,<1.86.0 onPython3.12. Keeping all254 distribution versions fixed is unsatisfiable. This does NOT mean pandas itself demands a LiteLLM upgrade.

## Non-mutating analysis actually run

Within orchestration write scope, derived constraints from READ-ONLY product environment227/protected-versions.txt; NEVER edited original product constraints or environment. Preserve every version except allow aiplatform>=1.143.0,<1.165.1. Public-index uv dry-run with isolated HOME/TMP/config/keyring disabled/no secret environment. Exact settings match227 except own scratch under this directory and PYTHONDONTWRITEBYTECODE/PYTHONNOUSERSITE. No API/DB/model/provider/business-artifact calls. No package install/upgrade/removal invoked.

1. `uv pip install --python /tmp/sre-system-dev-venv/bin/python --no-config --no-cache --no-python-downloads --keyring-provider disabled --default-index https://pypi.org/simple --link-mode copy --constraints <this-dir>/constraints-platform-only.txt --dry-run 'google-adk[eval]==1.27.5'`
   Exit0,146packages resolved, compatible aiplatform1.148.1 found; all other existing distributions frozen. It selected pandas3.1.1 by broad metadata; no runtime validation implied.
2. More conservative proposed explicit lower-bound pandas2.2.3 (declared ADK minimum) and aiplatform1.148.1, ALL other existing constraints unchanged. Same command with constraints-proposed.txt. Exit0,148packages resolved.

Actual target Name/Version snapshots before/after both dry-runs: **254 mappings EXACTLY identical**, zero installed additions/removals. Saved before-versions.json/after-dry-run-versions.json, no freeze/direct_url/config/secrets. These metadata checks do not claim any native registry runtime pass.

## Proposed bounded change needing user approval

- Replace ONLY preexisting google-cloud-aiplatform1.165.1 →1.148.1 in /tmp/sre-system-dev-venv. This satisfies ADK's declared >=1.143.0 while allowing existing LiteLLM1.82.5. No ADK/runner/LiteLLM or any other existing version changes.
- Add16missing distributions + replacement above (17download/install candidates): absl-py2.5.1,defusedxml0.7.1,gepa0.1.4,google-cloud-iam2.24.0,joblib1.6.0,narwhals2.28.0,nltk3.10.4,numpy2.5.4,pandas2.2.3,pytz2026.6,rouge-score0.1.2,ruamel-yaml0.19.1,scikit-learn1.9.1,scipy1.18.1,tabulate0.10.0,threadpoolctl3.8.0. Exact manager output: resolve-proposed.txt.
- Dry-run compatibility is metadata resolution ONLY. Actual guarded registry/native tests/full retained suites/pip consistency and protected core hash checks still required AFTER authorization/install. No models/DB/services. Do not start uncompleted SystemDevAgent.

## Files

constraints-platform-only.txt / resolve-platform-only.txt: first compatible search; constraints-proposed.txt / resolve-proposed.txt: exact proposed pin plan. Snapshots names+versions only. None is a production dependency lock or proof of deployment; preserve product-owned original227 evidence.

## Decision

Initially user authorized ADDITIONS only. Subsequent user2026-11-05 explicitly «autorizo» the ONE aiplatform downgrade after exact plan presented. constraints-approved.txt freezes all270planned versions; before dispatch actual254original versions reverified unchanged. Assignment228 now may apply ONLY this plan. No actual installation/readiness claim at authorization. Do NOT upgrade LiteLLM or runner, install a partial pandas-only fake readiness, edit SDK/factories or loosen requested metric behavior. API/CLI/Quality/identity-deferred scope unchanged. Product remains partial fail-closed, old engine not retired yet.
