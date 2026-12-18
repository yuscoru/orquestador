# ASSIGN 696-agentics-299 — S7b: reorganizar log_eval.py en fases con clases (sin cambio de comportamiento)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 2d599e4, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar)

## Objetivo

Que `command/log_eval.py` se lea por fases. Hoy hay funciones sueltas de fases distintas mezcladas y cabeceras
históricas ("absorbido de..."). Esta fase solo reorganiza: mismo comportamiento, mismos nombres públicos usados por
tests y por agent.py (con alias de módulo si hace falta).

## Estructura objetivo (orden del fichero, de arriba abajo)

1. Constantes y modelos de datos del contrato v4 (enums, dataclasses) — cabecera "Contrato".
2. `Extractor` — cabecera "Extracción". Selección y ventanas (ya existe), más como métodos o staticmethods:
   proyección de evidencia (`EvidenceProjection`, `project_task_evidence`, `EvidenceRole`), catálogo de evidencia,
   texto de la Task (`final_answer_from_task`, `first_user_text`, `user_text_parts`), fallback nativo
   (`recover_native_task`, `SESSION_PROJECTION`, `NATIVE_EVIDENCE_VERSION`), argumentos saneados (`sanitize_arguments`,
   `argument_evidence`, `recorded_arguments`), evidencia de salida (`publication_requests`, `identity_evidence`,
   `output_audit`, `grounding_output`, `render_outputs`), trazas de construcción (`construction_contract`,
   `audit_construction`) y contrato de evidencia sre_eval (`EvidenceEvent`, `EvidenceTraceResult`, `infer_evidence_kind`,
   `correlate_evidence_events`, `sanitize_external_evidence`, `semantic_request_outline`).
   Redacción de secretos (`redact_secrets`, `redact_structure`, `leaks_credentials`) va en una subsección "Redacción"
   dentro de Extracción: es un servicio que usan varias fases, documéntalo como tal.
3. `EvalModel` — cabecera "Configuración". Sin cambios.
4. `Evaluator` — cabecera "Evaluación". Métodos o staticmethods: scoring ADK (`compute_passed`, `build_invocation_events`,
   `build_app_details`, `build_invocations`, `_adk_judge_model`, `_judge_options`, `_json_hallucination_results`,
   `install_hallucinations_parser`, `fold_accents`, `load_rubrics`, `_BulletTolerantParser`), políticas (`configure_*_policy`
   y los textos, que NO cambian), diagnósticos (`capture_hallucinations`, `rubric_diagnostics`), agregados de ventana
   (`aggregate_window`, `summarize`, `percentile`, `mean_by_rubric`, `security_violations`, `CaseScore`, `MetricSummary`)
   y el scoring de ejecuciones (`score_executions`, `_score_with`, `_with_deterministic_credential_verdict`, `security_rubric_ids`).
5. `Observability` — cabecera "Observabilidad". Sin cambios de contrato.
6. `Persister` — cabecera "Persistencia". Incluye `to_eval_result` y `deliverable_audit`. Une las dos cabeceras de
   persistencia que hoy están separadas (S5 y T054) en una sola.
7. `Orchestrator` — cabecera "Orquestación": `measure` y lo que `measure` coordina dentro de log_eval. Las funciones de
   `command/runner.py` (`run_sre_quality_eval`, `evaluate_target`, `validate_historical_window`, `_git_commit`) NO se
   mueven en esta fase: runner.py queda igual y es S8.

Reglas de forma:
- Cada cabecera de sección: nombre de la fase y una frase de qué hace. Sin "absorbido de", "S6b", "S7" ni referencias históricas.
- Si una función no usa estado, staticmethod. Si la clase necesita estado, decláralo. No añadas estado nuevo.
- Mantén alias de módulo para cualquier nombre que importen tests o agent.py/runner.py, para no tocar esos imports.
- La cabecera de persistencia duplicada se elimina y las dos partes se unen en la misma sección.
- Sin cambios de lógica, sin cambios de textos de política (SHA256 igual), sin cambios de nombres públicos sin alias.

## Verificación obligatoria (offline, sin modelos ni DB)

a) Antes: usa los scripts de comparación de S6a-S7 si existen en /tmp; si no existen (reinicio del pod), recréalos
   con las mismas entradas fijas. Guarda en /tmp/s7b-before/.
b) Después: mismo script. `diff -r`: 0 diferencias. SHA256 de los textos de política igual.
c) Verificación de forma: `python -c` que importe log_eval y compruebe que cada fase existe como clase con los
   métodos esperados (lista en el informe) y que los nombres públicos usados por tests siguen resolviendo.
d) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Solo imports si hace falta. No debilitar aserciones.

## Fuera de alcance

- Mover `runner.py` o cambiar el orquestador (S8).
- Mover a `tools_sre_quality.py` (S9) o reducir líneas (S10).
- Cambiar lógica, textos, umbrales, perfiles o campos.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit y rutas tocadas.
- Mapa final: cada fase, clase o sección, número de funciones y líneas aproximadas.
- Resultado del diff before/after (0) y SHA de textos de política.
- Lista de alias de módulo que se mantienen y por qué.
- Tests antes/después.
