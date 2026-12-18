# ASSIGN 696-agentics-297 — S7: Evaluator dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD d4932bc, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Objetivo

Mover el paquete `tools/sre-response-quality/sre_quality/evaluation/` a `command/log_eval.py`, en una clase `Evaluator`
o en secciones propias (la forma que deje menos acoplamiento), y eliminar el paquete cuando no tenga referencias.

Contenido:
- `evaluation/adk_scoring.py` (285 l.): `compute_passed`, `build_invocation_events`, `build_app_details`,
  `build_invocations`, `_adk_judge_model`, `_judge_options`, `_json_hallucination_results`,
  `install_hallucinations_parser`, `fold_accents`, `load_rubrics`, `_BulletTolerantParser`.
  NO cambiar la lógica de `install_hallucinations_parser` ni del parser (son monkeypatch deliberados; se documentan, no se tocan).
- `evaluation/judge_policy.py` (242 l.): `configure_hallucinations_policy`, `configure_quality_policy` y los textos
  de política. Los textos NO cambian ni un byte.
- `evaluation/judge_diagnostics.py` (84 l.): `capture_hallucinations`, `rubric_diagnostics`, `_span`, `_text`.
  ELIMINA el import diferido de `redact_secrets` (deuda registrada en S6d): al estar en el mismo módulo, se llama directamente.
- `evaluation/window_stats.py` (248 l.): `CaseScore`, `MetricSummary`, `percentile`, `summarize`, `mean_by_rubric`,
  `security_violations`, `aggregate_window`.
- El scoring de `log_eval.py` que ya está en el módulo (`score_executions`, `_score_with`, verdicto de credencial,
  `security_rubric_ids`) se agrupa con esta fase si no lo estaba ya; no cambia su lógica.
- `evaluation/__init__.py`: reexports; se eliminan si nada los importa fuera de `log_eval`.

## Dependencias

- `adk_scoring` importa `EvalProfile` de `command.log_eval` solo para anotación (TYPE_CHECKING). En `log_eval` ya existe:
  quítalo del import de tipo y usa el nombre local.
- Los imports de google.adk (`InvocationEvent`, `AppDetails`, `Rubric`, `JudgeModelOptions`, ...) se hacen como ya están
  (dentro de funciones). NO los subas a carga de módulo si no lo estaban: el arranque debe seguir siendo ligero.

## Requisito duro

Mismo resultado para las mismas entradas: mismas invocaciones ADK construidas, mismos AppDetails, mismos rubrics y
texto de política (byte a byte), mismos parseos de hallucinations, mismos diagnósticos y mismos agregados de ventana.

## Verificación obligatoria (offline, sin modelos ni jueces)

a) Antes: script en /tmp con entradas fijas que ejerciten: `compute_passed` (con y sin umbrales, con observation_metrics),
   `build_invocation_events` y `build_app_details` (tool_records con y sin argumentos, con errores), `build_invocations`,
   `_judge_options`, `_adk_judge_model`, `_json_hallucination_results` (JSON válido, con viñetas, inválido),
   `load_rubrics` (con y sin perfil), `fold_accents`, `capture_hallucinations` y `rubric_diagnostics` con un evaluador doble,
   `configure_*_policy` con un evaluador doble (que capture el prompt final), `aggregate_window`, `summarize`,
   `mean_by_rubric`, `security_violations`, y `score_executions` con un evaluador doble determinista.
   Guarda en JSON canónico en /tmp/s7-before/. Para los textos de política, guarda el SHA256 y la longitud.
b) Después: mismo script contra log_eval. `diff -r`: 0 diferencias. Sin exclusiones. Y los textos de política: mismo SHA256.
c) Verificación de dependencias: grep de `sre_quality.evaluation` y de `from .` dentro de evaluation: sin resultados fuera de tests adaptados.
d) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Adapta imports y nombres (test_adk_scoring, test_judge_policy, test_judge_diagnostics, test_window_stats, test_dimension_controls,
test_eval_connection_ownership si aplica). No debilitar aserciones. Un test que solo compruebe la existencia del paquete
`evaluation` se elimina con motivo.

## Eliminar

`sre_quality/evaluation/` completo cuando no queden referencias. Reporta si algo no se puede eliminar y por qué.

## Fuera de alcance

- Cambiar textos de política, parser, monkeypatch, umbrales, num_samples, perfiles o campos de perfil.
- Orquestación (`runner.py`, `measure`, `evaluate_target`): S8.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas y ficheros eliminados.
- Líneas antes/después de `log_eval.py`, `evaluation/` y tests.
- Resultado del diff before/after: diferencias 0; SHA256 de los textos de política iguales.
- Resultado de la verificación de dependencias.
- Tests antes/después; adaptados y eliminados, con motivo.
- Si queda algo sin eliminar: qué y por qué.
