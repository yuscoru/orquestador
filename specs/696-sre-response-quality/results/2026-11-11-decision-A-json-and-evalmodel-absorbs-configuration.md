# Decisión 2026-11-11 — A: perfiles como JSON de datos; EvalModel absorbe configuration/

- Perfiles y overrides siguen como JSON de datos (`eval_profiles/`, `overrides/`) y `targets.json`.
  No se crea EvalConfig fijo en Python.
- `EvalModel` (log_eval.py) absorbe el código de `tools/sre-response-quality/sre_quality/configuration/`
  (profiles, triggers, targets, paths). De momento no queda código de configuración fuera de log_eval.py.
- Los ficheros de datos no se mueven ni se modifican en este paso.
- Consecuencia para el registro CANDIDATES-TO-DELETE.md: sección B pasa a "a borrar tras S3b" (módulos de
  configuration/ cuando no tengan referencias).
