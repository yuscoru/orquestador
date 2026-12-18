# ASSIGN 696-agentics-273 — S4: Observability dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics
branch: feature/696-sre-response-quality (HEAD 8bf6de3, local)
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
delivery: {update_ado: false, commit: true, push: false, create_pr: false, deploy: false}
ado_task: null

## Objetivo

Mover la observabilidad del legacy dentro de `command/log_eval.py`, agrupada en una clase
`Observability`, y eliminar sus módulos cuando no tengan referencias:

- `sre_quality/observability/eval_tracking.py` (EvalTracking, TrackedJudge, PrivateRotatingLog, emit, runner_identity, TrackingUnavailable)
- `sre_quality/observability/eval_timing.py` (TimedMongo, TimedCursor, timed, resumen de tiempos)
- `sre_quality/observability/sre_usage_events.py` (sre_quality_events: puente de usage a Events ADK)
- `invocation_payload_trace` de `evaluation/adk_scoring.py` SOLO si es de telemetría (decide con grep y repórtalo; si duda, no lo muevas).

## Requisito duro (no negociable)

Mismos nombres de eventos, mismos campos y tipos, mismo ContextVar/sink, misma ruta de log
(`EVAL_TRACK_LOG_FILE`, absoluta), misma redacción: no se registran prompts, documentos, estado ni firmas.
Ningún cambio en el contrato que consume SystemAgent.

## Verificación obligatoria (offline)

a) Antes del cambio: script en /tmp que ejercita la observabilidad de forma determinista (fechas y
   ids fijados o excluidos): emit de eventos de tracking, tiempos de TimedMongo/TimedCursor con un
   doble, sre_quality_events con un generador simulado. Guarda la salida (eventos JSON) en /tmp/s4-before/.
b) Después del cambio: mismo script importando desde la nueva ubicación. `diff -r`: 0 diferencias en
   nombres de eventos, campos y tipos. Las diferencias en timestamps o ids deben excluirse por diseño
   del script antes de comparar, no a posteriori.
c) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 349 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.
d) `agents/system-agent/agent.py` (líneas 72-83) importa `sre_quality_events`: actualizar ese import a la
   nueva ubicación y verificar que el módulo importa sin errores (python -c "import ..." con el venv).

## Tests

Adaptar imports y nombres de test_eval_tracking, test_eval_timing, test_sre_usage_events y los que
importen estos módulos. No debilitar aserciones. Si un test solo comprueba la existencia de un módulo
que se elimina, se elimina y se reporta con motivo.

## Fuera de alcance

- Extracción, evaluación, persistencia (Persister va después), fallback nativo, campos de perfil.
- Mover código a `agents/system-agent` (es un paso posterior; ahora todo queda en log_eval.py).
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicio de SystemDevAgent, modelos/jueces, DB, `.env`, secretos o variables de proceso.

## Reglas

- Commit local con solo las rutas tocadas. Mensaje: `refactor(sre): move observability into log_eval (S4)` y `Refs: #696`.
- Árbol sucio ajeno: no se revierte ni limpia.
- Sin push.

## Entregable (DONE)

- Hash del commit, ficheros tocados y ficheros eliminados.
- Líneas antes/después (log_eval.py, observability/, agent.py).
- Resultado del diff before/after (eventos comparados, diferencias: 0) y cómo se excluyeron ids/timestamps.
- Tests antes/después; tests adaptados (lista con motivo); tests eliminados (lista con motivo).
- BLOCKED si algo no pudo hacerse, con la razón.
