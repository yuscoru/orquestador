# ASSIGN 696-agentics-327 — S10.4: orquestación en sre_quality/orchestration.py (Orchestrator como instancia, sin métodos estáticos)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 2fbd373, local)
delivery: {update_ado: false, commit: true (un commit por módulo, sin targets.json), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Objetivo

Sacar de `tools_sre_quality.py` la fase 7 (orquestación, clase Orchestrator de 442 líneas) a
`agents/system-agent/sre_quality/orchestration.py` (o `orchestration/` si pasa de 300 líneas), con:

- `measure` (ventana, muestreo, scoring y agregados por target).
- `evaluate_target` (flujo por target: selección, medición, persistencia, tracking, errores por target).
- `run_sre_quality_eval` (entrypoint del comando: validación de la petición, eval_targets, task_ids, trigger, operación).
- `validate_historical_window`, `_git_commit` (repo_dir a la raíz del repo, sin cambios).

`Orchestrator` pasa a ser una clase con instancia y dependencias inyectadas (extractor, evaluator, persister,
observability, config): sin métodos estáticos, sin leer entorno ni ficheros dentro de la clase. Instancia por defecto
en la fachada, con las mismas dependencias que hoy (DEFAULT_EXTRACTOR, DEFAULT_EVALUATOR, Persister, Observability, EvalModel).

## Reglas

- Módulo ≤300 líneas. Si no cabe, divide en `orchestration/` con `measure.py`, `target.py`, `entrypoint.py` y dilo.
- Sin ciclos: orchestration importa de extraction, evaluation, persistence, observability, config, contract; nunca al revés.
- Sin cambio de lógica: validaciones, mensajes de error, contadores de auditoría, checkpoint, trigger, selección,
  muestreo (EVAL_SAMPLE_SIZE, EVAL_SCAN, EVAL_SEED), persistencia y tracking deben quedar iguales.
- Las constantes EVAL_* siguen en config.py; orchestration las importa, no las redefine.
- Delegaciones de compatibilidad: agent.py, la fachada y los tests siguen resolviendo sus nombres (tabla nombre → destino).

## Verificación

a) Snapshot before: HEAD 2fbd373 con los scripts de S10.2b/S10.3 (/tmp/s319_snapshot.py y los de evaluación, si existen; si no, recréalos).
   Añade escenarios de orquestación con colección y writer falsos: run_sre_quality_eval con task_ids (un target, varios
   targets, mezcla de targets), con eval_targets (subconjunto, desconocido, duplicado), ventana delta con checkpoint previo
   y sin previo, validación histórica (validation true/false, allow_owned, límites inválidos), trigger inválido, target que
   falla (error por target), y _git_commit (con y sin git). Guarda el resultado normalizado (sin ids, tiempos ni SHA de git,
   declarados) y los eventos de tracking deterministas.
b) Tras cada módulo: diff -r = 0.
c) Identidad: las delegaciones apuntan a los mismos objetos; la instancia por defecto usa las mismas dependencias.
d) Imports por separado, sin ciclos.
e) Tests: `python -m pytest agents/system-agent/tests -q` (venv /tmp/sre-system-dev-venv). Base: 350 passed / 3 fallos previos.
f) Tabla: líneas antes/después de tools_sre_quality.py y del módulo nuevo; tabla de delegaciones.

## Fuera de alcance

- Limpieza de alias (S10.5) y reducción de líneas (S11).
- Cambiar validaciones, mensajes, selección, persistencia, tracking, umbrales o políticas.
- targets.json: no commitear ni tocar.
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Por módulo: hash, rutas, tabla de líneas, snapshot (0 diferencias), tests.
- Tabla de delegaciones y lista de lo que queda en tools_sre_quality.py.
