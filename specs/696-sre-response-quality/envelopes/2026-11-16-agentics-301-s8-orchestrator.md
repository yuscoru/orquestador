# ASSIGN 696-agentics-301 — S8: orquestación dentro de log_eval.py (clase Orchestrator)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 73be490, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Objetivo

Mover la orquestación de `tools/sre-response-quality/sre_quality/command/runner.py` a `command/log_eval.py`, dentro de la
fase 7 (clase `Orchestrator`), y eliminar `runner.py` cuando no tenga referencias. Sin cambio de comportamiento.

Contenido a mover:
- `_git_commit` (runner:37): resolución del commit del repo.
- `validate_historical_window` (runner:51): validación de ventanas históricas.
- `evaluate_target` (runner:75, 183 l.): flujo por target (selección, medición, persistencia, tracking, errores por target).
- `run_sre_quality_eval` (runner:255, 148 l.): entrypoint del comando; el que llama `agent.py` y `tools_sre_quality`.
- Constantes `EVAL_SAMPLE_SIZE`, `EVAL_SCAN`, `EVAL_SEED` (runner:27-34): se conservan con el mismo valor por defecto
  y la misma lectura de variables de entorno (EVAL_SAMPLE_SIZE, EVAL_MAX_CASES, EVAL_SCAN, EVAL_SEED).
- Los imports dentro de funciones (`from eval_environment import ...`) siguen siendo imports diferidos; no los subas a
  carga de módulo.

Dentro de `Orchestrator`: `evaluate_target` y `run_sre_quality_eval` como staticmethods o métodos. `_git_commit` y
`validate_historical_window` como staticmethods. Alias de módulo para `run_sre_quality_eval`, `evaluate_target`,
`validate_historical_window`, `EVAL_*` y `_git_commit` para que `agent.py`, `check_eval_runtime.py`, `tools_sre_quality.py`
y los tests no cambien.

## Fuera de alcance

- `eval_environment.py` (68 l.) y `check_eval_runtime.py` (35 l.): se quedan donde están en S8. Son fuera del paquete
  `sre_quality`; se decidirán en S9 (mover a tools_sre_quality.py o no). Repórtalo.
- `command/__init__.py` (31 l.): reexporta; se elimina en S9 junto con el paquete.
- Mover a `agents/system-agent/tools_sre_quality.py` (S9) y reducción (S10).
- Cambiar lógica, selección, sampling, umbrales, persistencia, tracking o mensajes de error.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Verificación obligatoria (offline, sin modelos ni DB)

a) Antes: script en /tmp con colección falsa y writer falso que ejerciten: `run_sre_quality_eval` con task_ids (directed),
   con ventana monitoring delta, con validación histórica (validation true/false, allow_owned), `evaluate_target` con
   excepción por target (error_targets), con `eval_targets` que bloquea un target, `_git_commit` con repo sin git y con git.
   Guarda la salida (resultado y errores normalizados) en JSON canónico en /tmp/s8-before/. Excluye solo timestamps,
   ids aleatorios y tiempos, y decláralo.
b) Después: mismo script contra `Orchestrator`/alias. `diff -r`: 0 diferencias.
c) Comprobación de forma: `python -c` que importe `sre_quality.command.log_eval` y resuelva `Orchestrator.run_sre_quality_eval`,
   `Orchestrator.evaluate_target`, `Orchestrator.validate_historical_window`, `Orchestrator._git_commit` y los alias públicos.
d) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Adapta imports que apunten a `sre_quality.command.runner` (test_command_runner, test_sre_quality_orchestration,
test_historical_dry_run, test_target_history, test_directed_task_selection, test_configuration_boundary, etc.) a
`sre_quality.command.log_eval`. No debilitar aserciones. Si un test solo comprueba que el módulo `runner` existe, se
elimina con motivo.

## Eliminar

`sre_quality/command/runner.py` cuando no quede referencia. Si `command/__init__.py` queda vacío tras esto, repórtalo
(se elimina en S9).

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas y ficheros eliminados.
- Líneas antes/después de `log_eval.py`, `command/` y tests.
- Resultado del diff before/after: 0 diferencias. Exclusiones declaradas.
- Comprobación de forma (paso c).
- Tests antes/después; adaptados y eliminados, con motivo.
- Lista de lo que queda fuera (eval_environment, check_eval_runtime, command/__init__) para S9.
