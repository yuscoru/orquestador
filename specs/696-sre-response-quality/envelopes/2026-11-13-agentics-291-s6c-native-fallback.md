# ASSIGN 696-agentics-291 — S6c: fallback nativo y helpers de texto dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 8a20eaa, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Decisiones ya tomadas (no reabrir)

- El fallback nativo se MANTIENE como alternativa (decisión del usuario 2026-11-11). No se elimina ni se cambia
  su condición: `not projection.complete and recover_native`. Los parámetros `native_sessions` y `recover_native`
  siguen igual.
- No se borra `sre_eval/evidence.py` en esta fase: lo usa S6d.

## Objetivo

Mover a `log_eval.py`:
- `extraction/native_evidence.py` (206 l.): `recover_native_task`, `SESSION_PROJECTION`, `NATIVE_EVIDENCE_VERSION`,
  `_author`, `_time`, `_invocation` y lo que use solo este camino.
- Helpers de texto de `extraction/mongo.py`, que hoy bloquean el ciclo: `final_answer_from_task`, `first_user_text`,
  `user_text_parts`. Los usa también la proyección de S6b, que ya está en `log_eval.py`, así que deben quedar en
  el mismo sitio.

Lo que se queda fuera de esta fase (S6d): `argument_evidence.py`, `output_evidence.py`, `construction_trace.py`,
`redact_secrets`, `redact_structure`, `leaks_credentials`, `REDACTED` y `sre_eval/evidence.py` entero.
`native_evidence` importa `argument_evidence.sanitize_arguments`: se importa desde `log_eval` sin ciclo, como en S6b.
Repórtalo si aparece alguna dependencia que obligue a otra cosa.

## Requisito duro

Mismo resultado para las mismas entradas: `recover_native_task` devuelve el mismo overlay y la misma prueba
(proof); el fallback se activa en los mismos casos; la proyección y el texto de respuesta/pregunta son idénticos.

## Verificación obligatoria (offline, sin DB ni modelos)

a) Antes: script en /tmp con sesiones nativas fijas (ADK events) y Tasks incompletas que fuerzan el fallback.
   Guarda en JSON canónico: resultado de `recover_native_task` (overlay y proof), `project_task_evidence` tras el
   fallback, `final_answer_from_task`, `first_user_text`, `user_text_parts`, y la decisión de extract_window
   (fallback sí/no) con `native_sessions` y sin ellas. Guarda en /tmp/s6c-before/.
b) Después: mismo script contra log_eval. `diff -r`: 0 diferencias. Sin exclusiones.
c) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Adapta imports (test_native_evidence y los que importen helpers de mongo o native_evidence). No debilitar aserciones.
Si un test solo comprueba la existencia de un módulo que se elimina, se elimina con motivo.

## Eliminar

`extraction/native_evidence.py` cuando quede vacío. `extraction/mongo.py` solo se reduce (los helpers de texto salen);
la redacción queda hasta S6d.

## Fuera de alcance

- S6d (argumentos, salida, trazas, redacción, `sre_eval/evidence.py`).
- Cambiar la política del fallback o su condición.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas y ficheros eliminados.
- Líneas antes/después de `log_eval.py`, `extraction/` y tests.
- Resultado del diff before/after (overlay, proof, proyección, textos y decisión de fallback: diferencias 0).
- Tests antes/después; adaptados y eliminados, con motivo.
- Lista de lo que queda en `extraction/` para S6d.
