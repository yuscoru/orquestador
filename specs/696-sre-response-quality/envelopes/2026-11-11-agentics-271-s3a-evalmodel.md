# ASSIGN 696-agentics-271 — S3a: clase EvalModel (encapsulación de carga de perfiles)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics
branch: feature/696-sre-response-quality (HEAD actual f695dea, local)
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
delivery: {update_ado: false, commit: true, push: false, create_pr: false, deploy: false}
ado_task: null

## Objetivo

Primer paso del refactor sobre `tools/sre-response-quality/sre_quality/command/log_eval.py`.
Encapsular la carga de la configuración de evaluación en una clase `EvalModel`, dentro de
`log_eval.py`, sin cambiar comportamiento ni formato de perfiles.

## Alcance

1. Crear la clase `EvalModel` en `log_eval.py` con los métodos que hoy realizan:
   - carga de perfil por target (`load_profile_for_target`, `load_profile`, `merge_override` de `configuration/profiles.py`);
   - resolución de trigger (`resolve_trigger` de `configuration/triggers.py`).
   Los módulos de configuración no se modifican; la clase solo los envuelve y `log_eval.py` (y
   `runner.py` si llama a esas funciones) pasa a usar la clase.
2. Reconectar las llamadas existentes a `EvalModel`. Sin duplicar lógica.
3. No borrar funciones de `configuration/` en este paso salvo que queden sin ninguna referencia
   (prueba de no-referencia por grep, como en S2).

## Fuera de alcance

- Decidir JSON de datos frente a `EvalConfig` fijo (pendiente, paso posterior).
- Cualquier cambio en extracción, evaluación, observabilidad o persistencia.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir en el commit.
- Campos de perfil, `eval_fn`, `native_sessions`, `recover_native` y fallback nativo: sin cambios.
- Reinicio de SystemDevAgent, llamadas a modelos o jueces, consultas a DB, lectura de `.env`/secretos/variables de proceso.

## Verificación obligatoria (offline)

a) Antes de cambiar: obtener, para cada target enabled de `targets.json`, el perfil resultante
   (`load_profile_for_target`) y guardarlo como `model_dump()` JSON en una carpeta fuera del repo
   (p. ej. `/tmp/s3a-profiles-before/`). Hacer lo mismo para cada trigger válido de `resolve_trigger`.
b) Tras el cambio: repetir y comparar byte a byte. Cualquier diferencia = STOP y `BLOCKED`.
c) Suite offline antes y después: `python -m pytest tests -q -p no:cacheprovider` en
   `tools/sre-response-quality` y `python -m pytest tests -q` en `agents/system-agent`, con el
   python de `/tmp/sre-system-dev-venv`. Mismo resultado que en S2 (345 passed / 3 fallos
   pre-existentes en tools; 2 passed en system-agent), salvo tests nuevos que añadas.
d) Tests nuevos mínimos: la clase `EvalModel` devuelve el mismo perfil que la función original para
   al menos un target generic y un override.

## Reglas

- Commit local con solo las rutas tocadas. Mensaje: `refactor(sre): add EvalModel wrapper for profile loading (S3a)` y `Refs: #696`.
- Árbol sucio ajeno: no se revierte ni se limpia.
- Sin push.

## Entregable (DONE)

- Hash del commit y ficheros tocados.
- Líneas antes/después de `log_eval.py` y de los ficheros afectados.
- Resultado de la comparación a) vs b) (número de targets y triggers comparados, diferencias: 0).
- Tests antes/después y tests nuevos.
- Lista BLOCKED si algo no pudo hacerse.
