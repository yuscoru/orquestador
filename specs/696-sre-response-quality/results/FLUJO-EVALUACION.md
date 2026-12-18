# Flujo de una evaluación en el código (sre_quality, HEAD ee8ecae)

Ruta de un comando `sre_quality_eval` desde el agente hasta la base de datos. Cada paso indica el fichero y la función reales.

## 1. Vista general

```mermaid
flowchart TD
    A[agent.py<br/>comando sre_quality_eval] --> B[tools_sre_quality.py<br/>sre_quality_eval_command]
    B --> C[observability.sre_quality_events<br/>entrega eventos de progreso]
    C --> D[orchestration/defaults.py<br/>run_sre_quality_eval]
    D --> E[orchestration/orchestrator.py<br/>Orchestrator]
    E --> F[orchestration/entrypoint.py<br/>validar petición y elegir targets]
    F -->|por cada target| G[orchestration/target.py<br/>evaluate_target]
    G --> H[orchestration/measure.py<br/>measure]
    H --> I[extraction/extractor.py<br/>Extractor.extract_window]
    I --> J[evaluation/scoring_run.py<br/>score_executions]
    J --> K[evaluation/aggregation.py<br/>aggregate_window]
    K --> L[persistence.py<br/>to_eval_result]
    L --> M[persistence.py<br/>Persister.upsert]
    M --> N[(a2a_tasks.agent_eval_results)]
    C -.-> O[(tracking: agent_logs)]
    G -.-> O
    H -.-> O
    J -.-> O
```

## 2. Pasos en orden

1. **Entrada del agente** (`agent.py`, comando `sre_quality_eval`). Llama a `sre_quality_eval_command`.
2. **Adaptador** (`tools_sre_quality.py`). Entrega los eventos de progreso con `observability.sre_quality_events`. Si falla, devuelve el JSON `failure`.
3. **Dependencias por defecto** (`orchestration/defaults.py`). Crea `DEFAULT_EXTRACTOR`, `DEFAULT_EVALUATOR` y `DEFAULT_ORCHESTRATOR` con sus dependencias inyectadas.
4. **Orquestador** (`orchestration/orchestrator.py`). Clase delgada: delega en `run_sre_quality_eval`.
5. **Validación de la petición** (`orchestration/entrypoint.py`):
   - `EvalModel.trigger(session_state)` decide el disparador.
   - `eval_task_ids` debe ser un mapa target → lista única de IDs.
   - `eval_targets` debe ser un subconjunto de los targets activos.
   - Carga la configuración del entorno (`load_eval_environment`) y, si no hay cliente de Mongo inyectado, crea el propio.
6. **Bucle por target** (`entrypoint.py` → `target.py: evaluate_target`). Cada target se supervisa con `tracker.supervise`.
7. **Selección de la ventana** (`target.py`):
   - Con `task_ids`: selección exacta, sin ventana.
   - Sin `task_ids`: ventana delta con checkpoint (`delta_window`, `monitoring_checkpoint`).
   - Emite `window_selected`.
8. **Medición** (`orchestration/measure.py: measure`):
   - `extraction_started` y `extract(collection, ...)` → `Extractor.extract_window`.
   - `selection_finished` tras `sample_window` y `split_by_evidence_budget`.
9. **Extracción de evidencia** (`extraction/extractor.py`):
   - Consulta las Tasks, excluye por motivo (`candidates`) y, por cada Task, llama a `EvidenceResolver.resolve`.
   - `resolve`: usa la fuente principal (`SyntheticSource`, proyección de la Task). Si la proyección queda incompleta y el fallback está activo, usa `NativeSource` (eventos ADK de Mongo).
10. **Puntuación** (`evaluation/scoring_run.py: score_executions`):
    - Por cada métrica: `metric_started`, por cada caso `case_started`, `judge_payload_prepared`, llamada al evaluador ADK, `case_finished`, y al final `metric_finished`.
    - Las políticas del juez (`evaluation/policy.py`) se aplican al evaluador. Los diagnósticos de alucinaciones salen de `evaluation/diagnostics.py`.
    - Veredicto de credenciales: `verdict.py`.
11. **Agregados** (`evaluation/aggregation.py: aggregate_window`). Medias, percentiles, rúbricas y violaciones de seguridad sobre los casos puntuados.
12. **Resultado del target** (`persistence.py: to_eval_result`). Construye el `AgentEvalResult` v4 con el resumen, la trazabilidad y el fingerprint.
13. **Persistencia** (`persistence.py: Persister.upsert`).
    - `persistence_started`, `replace_one` por `eval_run_id` en `a2a_tasks.agent_eval_results`, `persistence_finished`.
    - Si la evaluación no es válida o no hubo juez, el checkpoint no avanza.
14. **Cierre** (`target.py`). `target_finished`. El entrypoint devuelve el resumen de todos los targets.

## 3. Eventos de tracking (orden típico)

`target_started` → `window_selected` → `extraction_started` → `selection_finished` → por métrica (`metric_started`, `case_started`, `judge_payload_prepared`, `llm_started`/`llm_finished`, `case_finished`, `metric_finished`) → `persistence_started` → `persistence_finished` → `target_finished`.

## 4. Dónde está cada responsabilidad

| Fase | Módulo | Qué decide |
|---|---|---|
| Contrato | `contract.py` | Forma del resultado v4 |
| Configuración | `config.py` | Targets, perfiles, triggers, entorno |
| Extracción | `extraction/` | Qué Tasks entran y qué evidencia se toma |
| Evaluación | `evaluation/` | Cómo se puntúa (juez, políticas, agregados) |
| Observabilidad | `observability.py`, `tracking.py` | Eventos y tiempos |
| Persistencia | `persistence.py` | Qué se guarda y dónde |
| Orquestación | `orchestration/` | Orden de las fases, por target y por comando |
| Adaptador | `tools_sre_quality.py` | Enlace con el agente |
