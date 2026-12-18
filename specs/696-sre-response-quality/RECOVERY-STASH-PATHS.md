# Stash SELECTIVO propuesto — lista exacta, NO ejecutado

111rutasTOTALES =15modificadas +83borradas +13nuevas. NO111+13.98versionadas=15+83; sólo28rutas estánpresentesahora(15+13). Las83borradas sonborradosaguardar/restaurar, no83archivosnuevosescritos.

Fuente: paquete236MANIFEST.scope validado111únicas. Este documento NO es glob/permiso/ejecución. StashinternocrealocalGitcommits/refsstash, nofeaturebranchcommit/push; ejecutarrequiereuserownAgenticssessionyexactassignment. Sin rootREADME/.env/otrosagents/DB/pilotos/paquete236/docsignorados otrabajoajeno. No stashglobal-u/-a/reset/clean/HEAD~1.

## 15 modificadas

```text
agents/system-agent/README.md
agents/system-agent/agent.py
agents/system-agent/tools_sre_quality.py
tools/sre-response-quality/check_eval_runtime.py
tools/sre-response-quality/eval_environment.py
tools/sre-response-quality/sre_quality/evaluation/__init__.py
tools/sre-response-quality/sre_quality/evaluation/window_stats.py
tools/sre-response-quality/sre_quality/observability/__init__.py
tools/sre-response-quality/sre_quality/observability/eval_timing.py
tools/sre-response-quality/sre_quality/observability/eval_tracking.py
tools/sre-response-quality/sre_quality/persistence/agent_eval_result.py
tools/sre-response-quality/sre_quality/persistence/writer.py
tools/sre-response-quality/tests/test_eval_tracking.py
tools/sre-response-quality/tests/test_local_agent_eval_result.py
tools/sre-response-quality/tests/test_local_writer.py
```

## 13 nuevas — INCLUIDAS dentro de las111

```text
agents/system-agent/sre_quality_eval_config.json
agents/system-agent/tests/offline_runner.py
agents/system-agent/tests/sre_quality_support.py
agents/system-agent/tests/test_sre_quality_boundaries.py
agents/system-agent/tests/test_sre_quality_coverage.py
agents/system-agent/tests/test_sre_quality_dispatch.py
agents/system-agent/tests/test_sre_quality_helpers.py
agents/system-agent/tests/test_sre_quality_native.py
agents/system-agent/tests/test_sre_quality_observability.py
agents/system-agent/tests/test_sre_quality_regressions.py
agents/system-agent/tests/test_sre_quality_runtime.py
agents/system-agent/tests/test_sre_quality_selection.py
tools/sre-response-quality/sre_quality/observability/native_logging.py
```

## 83 borradas — se guardarían SUS BORRADOS; volverían desde f42

```text
tools/sre-response-quality/construction_trace_contracts.json
tools/sre-response-quality/eval_profiles/evidence_catalog.json
tools/sre-response-quality/eval_profiles/generic.json
tools/sre-response-quality/eval_profiles/orchestrator.json
tools/sre-response-quality/eval_profiles/overrides/alert-recommendations-generator-agent.json
tools/sre-response-quality/eval_profiles/overrides/callagent-orchestrator.json
tools/sre-response-quality/eval_profiles/overrides/docx-generator-agent.json
tools/sre-response-quality/eval_profiles/overrides/jira-agent.json
tools/sre-response-quality/eval_profiles/overrides/mcs-xsoar-radware-security-reports.json
tools/sre-response-quality/eval_profiles/overrides/mermaid-chart-designer-agent.json
tools/sre-response-quality/eval_profiles/overrides/n1-quality-review.json
tools/sre-response-quality/eval_profiles/overrides/requestshandler.json
tools/sre-response-quality/eval_profiles/overrides/securityalertanalysisv2.json
tools/sre-response-quality/eval_profiles/overrides/similar-incidents-analyser-agent.json
tools/sre-response-quality/eval_profiles/overrides/xsoar-agent.json
tools/sre-response-quality/eval_profiles/reporting.json
tools/sre-response-quality/eval_profiles/rubric_fragments/playbook-structural.json
tools/sre-response-quality/requirements.txt
tools/sre-response-quality/sre_eval/__init__.py
tools/sre-response-quality/sre_eval/agent_eval_result.py
tools/sre-response-quality/sre_eval/evidence.py
tools/sre-response-quality/sre_eval/legacy-model-schema.json
tools/sre-response-quality/sre_eval/migration.json
tools/sre-response-quality/sre_quality/command/__init__.py
tools/sre-response-quality/sre_quality/command/log_eval.py
tools/sre-response-quality/sre_quality/command/runner.py
tools/sre-response-quality/sre_quality/configuration/__init__.py
tools/sre-response-quality/sre_quality/configuration/paths.py
tools/sre-response-quality/sre_quality/configuration/profiles.py
tools/sre-response-quality/sre_quality/configuration/targets.py
tools/sre-response-quality/sre_quality/configuration/triggers.py
tools/sre-response-quality/sre_quality/evaluation/adk_scoring.py
tools/sre-response-quality/sre_quality/evaluation/judge_diagnostics.py
tools/sre-response-quality/sre_quality/evaluation/judge_policy.py
tools/sre-response-quality/sre_quality/extraction/__init__.py
tools/sre-response-quality/sre_quality/extraction/argument_evidence.py
tools/sre-response-quality/sre_quality/extraction/construction_trace.py
tools/sre-response-quality/sre_quality/extraction/evidence_catalog.py
tools/sre-response-quality/sre_quality/extraction/evidence_projection.py
tools/sre-response-quality/sre_quality/extraction/history.py
tools/sre-response-quality/sre_quality/extraction/mongo.py
tools/sre-response-quality/sre_quality/extraction/native_evidence.py
tools/sre-response-quality/sre_quality/extraction/output_evidence.py
tools/sre-response-quality/sre_quality/persistence/schemas/legacy-model-schema.json
tools/sre-response-quality/sre_quality/persistence/schemas/migration.json
tools/sre-response-quality/targets.json
tools/sre-response-quality/tests/dimension_controls_support.py
tools/sre-response-quality/tests/fixtures/evidence-contract.json
tools/sre-response-quality/tests/fixtures/judge-dimension-controls.json
tools/sre-response-quality/tests/fixtures/judge-t107-generic-controls.json
tools/sre-response-quality/tests/fixtures/judge-t107-orchestrator-controls.json
tools/sre-response-quality/tests/fixtures/judge-t107-reporting-controls.json
tools/sre-response-quality/tests/test_adk_scoring.py
tools/sre-response-quality/tests/test_argument_evidence.py
tools/sre-response-quality/tests/test_command_runner.py
tools/sre-response-quality/tests/test_configuration_boundary.py
tools/sre-response-quality/tests/test_construction_trace.py
tools/sre-response-quality/tests/test_dimension_controls.py
tools/sre-response-quality/tests/test_directed_task_selection.py
tools/sre-response-quality/tests/test_eval_connection_ownership.py
tools/sre-response-quality/tests/test_evaluation_boundary.py
tools/sre-response-quality/tests/test_evidence_catalog.py
tools/sre-response-quality/tests/test_evidence_contract.py
tools/sre-response-quality/tests/test_evidence_parity_v2.py
tools/sre-response-quality/tests/test_extract.py
tools/sre-response-quality/tests/test_extraction_boundary.py
tools/sre-response-quality/tests/test_grounding.py
tools/sre-response-quality/tests/test_historical_dry_run.py
tools/sre-response-quality/tests/test_historical_validation.py
tools/sre-response-quality/tests/test_judge_diagnostics.py
tools/sre-response-quality/tests/test_judge_policy.py
tools/sre-response-quality/tests/test_local_package_independence.py
tools/sre-response-quality/tests/test_local_profiles.py
tools/sre-response-quality/tests/test_log_eval.py
tools/sre-response-quality/tests/test_native_evidence.py
tools/sre-response-quality/tests/test_observability_boundary.py
tools/sre-response-quality/tests/test_output_evidence.py
tools/sre-response-quality/tests/test_persistence_boundary.py
tools/sre-response-quality/tests/test_similar_incidents_evidence.py
tools/sre-response-quality/tests/test_sre_quality_orchestration.py
tools/sre-response-quality/tests/test_system_eval_command.py
tools/sre-response-quality/tests/test_target_history.py
tools/sre-response-quality/tests/test_tool_inventory_context.py
```

El archivo agent.py sólo sufrióelcomentarioobsoletoautorizado, no cambiodeinstrucciones/herramientas. El rootREADME.md NOestáenlalista, agents/system-agent/README.md SÍ. Paquete236/planes/checkpointsresultadosignoradosquedanfuera. No aliasdepaths/globs: estas111rutasliteralesúnicamentepreview; procedimientoejecutabledeberávalidarNULpathlist/hash/HEAD/state antesdeactuar.
