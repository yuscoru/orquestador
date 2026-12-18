# ASSIGN 696-agentics-272 — S3b: EvalModel absorbe configuration/ (decisión A)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics
branch: feature/696-sre-response-quality (HEAD 59641fb, local)
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
decision: results/2026-11-11-decision-A-json-and-evalmodel-absorbs-configuration.md
delivery: {update_ado: false, commit: true, push: false, create_pr: false, deploy: false}
ado_task: null

## Objetivo

Mover el código de `tools/sre-response-quality/sre_quality/configuration/` (profiles.py, triggers.py,
targets.py, paths.py y el `__init__.py` si solo reexporta) dentro de la clase `EvalModel` de
`command/log_eval.py`. Los datos (JSON de perfiles, overrides, targets.json) NO se mueven ni cambian.

## Pasos

1. Snapshot antes (reutiliza /tmp/s3a_snapshot.py): perfiles de los 22 targets enabled, 3 perfiles
   base, triggers, lista de targets (`load_targets`) y constantes de rutas. Guardar en /tmp/s3b-before/.
2. Mover el código a `EvalModel` o a funciones/constantes del módulo `log_eval.py`, preferiblemente
   dentro de la clase. Rutas: las mismas que resuelve hoy `paths.py` (apuntan a los mismos ficheros).
3. Reconectar `runner.py` y los demás importadores. Eliminar `configuration/` cuando no tenga referencias
   (grep en tools y agents/system-agent, incluidos tests).
4. Tests que importan `configuration` o comprueban identidades de módulo (p. ej. `test_configuration_boundary`,
   `test_local_profiles`): adaptarlos para comprobar el mismo comportamiento contra `EvalModel`. No borrar
   aserciones de comportamiento. Si un test solo comprueba la existencia del módulo `configuration`, se
   elimina y se reporta.
5. Snapshot después (mismo script) y `diff -r`: debe ser 0 diferencias.
6. Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y en `agents/system-agent` (`python -m pytest tests -q`).
   Base actual: 349 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Fuera de alcance

- No modificar `eval_profiles/`, `overrides/`, `targets.json` ni los JSON de datos.
- No tocar extracción, evaluación, observabilidad, persistencia, fallback nativo ni campos de perfil.
- No borrar `eval_environment.py` (no es configuración).
- Sin reinicio de SystemDevAgent, sin modelos/jueces, sin DB, sin `.env`/secretos/variables de proceso.

## Reglas

- Commit local con solo las rutas tocadas. Mensaje: `refactor(sre): move configuration into EvalModel (S3b)` y `Refs: #696`.
- Árbol sucio ajeno: no se revierte ni limpia; `targets.json` no se incluye.
- Sin push.

## Entregable (DONE)

- Hash del commit y ficheros tocados; ficheros de `configuration/` eliminados.
- Líneas antes/después de `log_eval.py`, `runner.py` y total de `configuration/`.
- Resultado del diff before/after (número de elementos comparados, diferencias).
- Tests antes/después; tests adaptados (lista con motivo) y tests eliminados (lista con motivo).
- BLOCKED si algo no pudo hacerse.
