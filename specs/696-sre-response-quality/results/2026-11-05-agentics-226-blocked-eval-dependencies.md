[BLOCKED id=696-agentics-226]
protocol_version: 1.0
status: BLOCKED
feature: 696-sre-response-quality
repository: soarplus-agentics
branch: feature/696-sre-response-quality
HEAD: f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e
ado_task: null

blocker:
  type: ENVIRONMENT_INVALID
  severity: HIGH
  summary: Required native SDK DEFAULT_METRIC_EVALUATOR_REGISTRY cannot import because pandas is absent from existing runtime.
  owner: admiral/captain
  affected: completion of T127; T128–T130
  required_action: Provide an already-ready permitted evaluation environment OR separately authorize setup/readiness verification of the ALREADY DECLARED google-adk[eval]==1.27.5 dependencies, then issue a bounded continuation assignment. No setup/install/upgrade performed by worker. Do not assume pandas alone is the complete fix.
  resumable: true

**Exact evidence:** guarded actual /tmp/sre-system-dev-venv/bin/python -I -S -B tests/test_sre_quality_native.py exits2 at collection:
`google.adk.evaluation.metric_evaluator_registry:36 → response_evaluator:28 → vertex_ai_eval_facade:23 import pandas → ModuleNotFoundError: No module named 'pandas'`.
ADK1.27.5 METADATA:83 declares pandas>=2.2.3 for extra eval; SystemAgent pyproject already requests google-adk[eval]==1.27.5. Metadata-only search of known project/tmp/usr/opt installed locations found no pandas module. No auth/DB/HTTP/provider calls, SDK edits, pandas stubs or substitute manual evaluator factories. This is NOT ISS017/caller hardening: the approved service-internal cross-owner policy is honored; identity hardening remains deferred.

## Work / tasks truth
- **T125 DONE:** repo/rules/envelope/canonical reduced policy and local projections; guarded pre-product baseline. Existing CallAgent pytest9.0.3 found; no /tmp env recreation or installs.
- **T126 DONE:** native-null canonical model (objects AND mappings validated, historical enum retained); pure stats parent/min1; shared fatal tracking latch + TrackedJudge guard; aggregate→TimedCursor; same ContextVars/sink; Env explicit route; writer injected collection only; surviving model/writer test imports migrated.
- **T127 PARTIAL:** selector/subject/time/sample/service-scope cursor/safe alias/native multipart attribution helpers in host, tests written first and now pass. Actual projected Mongo reader, superseded/source-store/group integration not completed.
- **T128 NOT DONE:** native SDK test fixtures written, but collection blocked; fixed JSON/config/core/result-store integration not implemented.
- **T129 NOT DONE:** ZERO physical deletions; log_eval.py/old engine/config/tests/targets.json still present.
- **T130 NOT DONE:** full final suite/retirement/packaging not done.

**Important current code state:** public run_sre_quality_eval is a temporary fail-closed `implementation_in_progress` skeleton. Product is NOT ready/usable/completed; do not start/deploy/claim native evaluation working. No legacy fallback invoked by new host. Partial tree retained for continuation, not delivered as final replacement.

## Validation actually run
1. Guarded pre-change collection **357** nodes (37 feature modules +2 SystemAgent bridge nodes). Full final baseline **354 PASS/3 FAIL/0 skips**; failures are three mapped-exclusive similar-incidents tests referring to removed unrelated agent symbols/prompt. That agent untouched.
2. Harness initial attempt failed pytest /dev/null discard-device guard; corrected only /dev/null allowance. First baseline353/4 included optional Prometheus /proc/stat denial; safe OSError lets optional collector handle unavailable process metrics. Final baseline354/3. All denials/probe provenance documented, no network/private reads occurred.
3. Helper TDD red **4 FAIL/1 PASS**, then targeted retained/new helpers+actual ADK bridge **73 PASS**.
4. Selector TDD red **17 FAIL**, then combined selectors/helpers21 PASS/1 cutoff-string mismatch; fixed preserving committed-cutoff text.
5. **Latest guarded safe subset90 PASS/0 skips in4.45s**, using ACTUAL /tmp SystemDev SDK first and only pytest/tool modules from existing CallAgent site-packages as fallback. Scope: helper+selector tests, six active helper modules, unchanged SystemAgent real ADK→rollup/partial usage tests. NOT a full after-suite or native judges-core pass.
6. Actual native SDK test collection **exit2 / one collection error / no tests run**, missing pandas as above.
7. AST parse **7 source/test files PASS**; baseline module/node count accounting357 validated. Scoped owned-path `git diff --check` PASS. Global diff check reports preexisting protected root README CRLF/trailing whitespace; not corrected.

Guard: env -i, Python -I -S -B, pre-import network/real DB/model/dotenv/private-file guards; no site/.pth or raw subprocess. Denied urllib3 IPv6 capability probe and Prometheus /proc/stat read before connection/read, safe module-path diagnostics only. /tmp venv preserved, no actual keys/env/captures216–218/artifacts/services accessed.

Baseline node accounting persisted: exclusive retirement124; functional migration163; active-helper66; dispatch migration2; existing System bridge2 =357. This accounts observed baseline families, NOT completed retirement/migration.

## Exact changed/new paths
Tracked owned modifications:
- agents/system-agent/tools_sre_quality.py
- tools/sre-response-quality/eval_environment.py
- tools/sre-response-quality/sre_quality/evaluation/__init__.py
- tools/sre-response-quality/sre_quality/evaluation/window_stats.py
- tools/sre-response-quality/sre_quality/observability/__init__.py
- tools/sre-response-quality/sre_quality/observability/eval_tracking.py
- tools/sre-response-quality/sre_quality/observability/eval_timing.py
- tools/sre-response-quality/sre_quality/persistence/agent_eval_result.py
- tools/sre-response-quality/sre_quality/persistence/writer.py
- tools/sre-response-quality/tests/test_local_agent_eval_result.py
- tools/sre-response-quality/tests/test_local_writer.py
New test files:
- agents/system-agent/tests/offline_runner.py
- agents/system-agent/tests/sre_quality_support.py
- agents/system-agent/tests/test_sre_quality_helpers.py
- agents/system-agent/tests/test_sre_quality_selection.py
- agents/system-agent/tests/test_sre_quality_native.py
Local projected state modified:
- specs/696-sre-response-quality/{spec.md,plan.md,tasks.md,IMPLEMENTATION-CHECKPOINT.md}
New local state/evidence:
- specs/696-sre-response-quality/CR-014-IMPLEMENTATION.md
- specs/696-sre-response-quality/offline-validation/baseline-counts.json
- specs/696-sre-response-quality/offline-validation/last-collected.json (latest scoped run, not original full list)
- Guard-owned synthetic scratch under offline-validation/pytest-tmp; no user/pilot cleanup.
Deleted paths: **NONE**.

## Protection / contracts / delivery
Root README unchanged SHA29bcc25d9be047b18887582c40cf3323155ef684eff7d26f72b2b7b49dce5970. targets.json dirty content remains intact; its deletion permission not exercised. All other dirty/untracked/ignored preserved. No API/CLI/Quality/Runner/installed SDK file changed; no agent.py/boilerplate/instruction/tools change. No service/cron/restart/live deployment checks.
C03 null profile/helper validation written+tested; C08 same sink/latch/timing tested in safe subset; C07 native operation not complete. No deployed-consumer or final packaging claim.
state_persisted: local tasks T125/T126 checked; T127/T128 explicitly partial/blocked; checkpoint/current projection records blocker/commands/limits. Not committed.
commit: not authorized/not created   push: not authorized/not done
ADO/PR/deploy: not authorized/not done.

Stop affected implementation here; need dependency readiness/authorization decision, not criterion weakening or automatic API work.
