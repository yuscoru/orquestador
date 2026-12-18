# Registro de candidatos a borrar — legacy sre-response-quality

Fecha: 2026-11-11. Base: f42d5f1. Rollback local: f695dea (S2), 59641fb (S3a). Sin push.
Regla: nada se borra hasta que el paso que lo sustituye esté probado. Cada entrada indica bloqueo y verificación.

## A. Ya borrado (S2, f695dea) — recuperable con `git show f695dea^:<ruta>`

| Elemento | Motivo | Estado |
|---|---|---|
| `sre_eval/agent_eval_result.py` (42 l.) | Adaptador que re-exportaba persistence | Borrado. Tests repuntados. Quedan refs en docs/specs (ver C) |
| `persistence/writer.py`: `from_mongo_uri`, `from_task_store`, `is_legacy_v3`, `v4_only` | Sin referencias en runtime | Borrado. `get` se conserva (lo usa un test) |
| `extraction/mongo.py`: `TOOL_ARG_ALLOWLIST`, `allowed_tool_args` | FR-028 sin decisión | Borrado. Ver ISS-037 (decisión pendiente) |
| `runner.py`: `fingerprint_fn`; dry-run histórico | Sin efecto / inalcanzable desde API | Borrado |
| `log_eval.py`: rama `time_field="metadata.start_timestamp"` | Producción no la usa | Borrado |

## B. Sustituido por EvalModel — BORRADO en S3b (8bf6de3, recuperable con `git show 59641fb:<ruta>`)

| Elemento | Estado |
|---|---|
| `configuration/` (profiles, triggers, targets, paths, __init__) 228 l. | Borrado; código dentro de `EvalModel` en log_eval.py |
| `load_targets`, `resolve_trigger` | Alias de `EvalModel.targets` / `EvalModel.trigger` (los usa runner.py) |

Histórico S3a (ya superado):

| Elemento | Qué lo sustituye | Por qué sigue | Cuándo se borra |
|---|---|---|---|
| `configuration/profiles.py`: `load_profile_for_target`, `load_profile`, `merge_override` | `EvalModel.profile` | `EvalModel` los llama | Al decidir A/B (JSON o EvalConfig fijo) |
| `configuration/triggers.py`: `resolve_trigger` | `EvalModel.trigger` | Lo llama `EvalModel` | Igual |
| `runner.py`: re-exports de `resolve_trigger` | — | `test_configuration_boundary` exige la identidad | Al reescribir ese test |


## B2. Observabilidad absorbida en log_eval.py — BORRADO en S4 (5777595, recuperable con `git show 8bf6de3:<ruta>`)

| Elemento | Estado |
|---|---|
| `sre_quality/observability/` (eval_tracking 344, eval_timing 94, sre_usage_events 65, __init__ 28) | Borrado; código en clase `Observability` de log_eval.py |
| `adk_scoring.invocation_payload_trace` (36 l.) | Movido a `Observability`; solo lo usa el evento `judge_payload_prepared` |
| `tests/test_observability_boundary.py` | Eliminado: solo comprobaba identidad de los nombres legacy |

## C. Bloqueados: hay que reescribir un test o documento, o decidir alcance

Nota: `native_sessions` y `recover_native` NO están aquí; se mantienen por decisión (fallback nativo).

| Elemento | Bloqueo | Verificación antes de borrar |
|---|---|---|
| `configuration/` completo (paths, targets, triggers, profiles) | Decisión A/B | Grep sin referencias fuera de tests |
| `eval_profiles/*.json` y `overrides/` | Decisión A/B | Si B: comparación de perfiles resultantes |
| `eval_profiles/rubric_fragments/` | Lo lee `test_evidence_catalog.py:110` | Reescribir ese test |
| `check_eval_runtime.py` | Lo usan `test_eval_connection_ownership.py:184`, `test_local_package_independence.py:18` y `agents/system-agent/README.md:126` | Reescribir tests y README |
| `writer.get` | Lo usa `test_judge_diagnostics.py:120` y `test_local_writer.py:105` | Reescribir tests |
| `sre_eval/legacy-model-schema.json`, `sre_eval/migration.json` | Solo los cita `test_local_package_independence.py` | Confirmar que nadie los lee |
| Campos de perfil (`pass_criteria`, `tool_trajectory_match_type`, `rubrics`, `Metric.phase`, `judge_model.online`, `enforced_thresholds`) | Fuera de alcance de S2 | Comprobar validación de los JSON |
| Perfiles osint/action en `ProfileName` | Fuera de alcance de S2 | Grep |

## D. Referencias rotas a corregir (no código)

- `docs/documentdb-data-model-and-evals.md:2` cita `sre_eval/agent_eval_result.py` (borrado en S2).
- `specs/.../quickstart.md:20` importa `sre_eval.agent_eval_result` (borrado en S2).
- `tasks.md:1387` e `IMPLEMENTATION-CHECKPOINT.md:7358` describen `allowed_tool_args` como vigente (ISS-037).

## E. Fuera del paquete (no tocar sin decisión)

- `targets.json` modificado (propiedad del usuario).
- `agents/callagent-orchestrator/.env` borrado (no de este refactor).
