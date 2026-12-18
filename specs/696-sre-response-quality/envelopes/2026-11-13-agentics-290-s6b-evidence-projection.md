# ASSIGN 696-agentics-290 — S6b: proyección de evidencia dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD c128595, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Objetivo

Mover a `log_eval.py`, dentro de una clase `EvidenceProjection` o en una sección propia del módulo (decide tú
la forma más clara, sin ciclos de importación), el código de evidencia que usa la PROYECCIÓN de la Task:

- `extraction/evidence_projection.py` (274 l.): `EvidenceProjection`, `project_task_evidence`, `EvidenceRole`.
- `extraction/evidence_catalog.py` (121 l.): carga y uso de `eval_profiles/evidence_catalog.json`. El JSON se queda
  como DATO en su ruta actual; solo se mueve el código que lo lee.
- Funciones de `sre_eval/evidence.py` que usan la proyección (`infer_evidence_kind`, `correlate_evidence_events`,
  `sanitize_external_evidence`, constantes y clases Evidence*). Solo las alcanzables desde la proyección.
- Helpers compartidos de `extraction/mongo.py`: `final_answer_from_task`, `first_user_text`, `user_text_parts`
  (los usa la proyección y también el fallback nativo de S6c; se mueven aquí y S6c los usa desde log_eval).

Lo que NO se mueve en S6b: `native_evidence.py` (S6c), `argument_evidence.py`, `output_evidence.py`,
`construction_trace.py` y redacción de secretos (S6d). Si la proyección los llama, se quedan como módulos hasta S6d
y se importan desde log_eval sin ciclo; repórtalo.

## Requisito duro

Mismo resultado para las mismas entradas: mismos `EvidenceProjection` (campos, orden de tools, roles, completitud),
mismas evidencias de argumentos y de salida, mismo catálogo cargado.

## Verificación obligatoria (offline, sin DB ni modelos)

a) Antes: script en /tmp que construya Tasks fijas (agente y playbook, con tool calls, respuestas de publicación,
   skill replies, evidencia incompleta, sin events y con events) y guarde en JSON canónico: `project_task_evidence`
   completo (serialización de la proyección), `tool_records`, `complete`, y el catálogo cargado. Guarda en /tmp/s6b-before/.
b) Después: mismo script contra la nueva ubicación. `diff -r`: 0 diferencias. Sin exclusiones.
c) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Hay ~9 tests que importan `sre_quality.extraction.evidence_projection` (test_output_evidence, test_native_evidence,
test_evidence_catalog, test_extraction_boundary, test_evidence_parity_v2, test_local_package_independence, test_argument_evidence,
test_grounding, test_evidence_contract). Adapta imports y nombres. No debilitar aserciones. Si un test solo comprueba
la existencia de un módulo que se elimina, se elimina con motivo.

## Eliminar

Solo lo que quede sin referencias: `extraction/evidence_projection.py` y `extraction/evidence_catalog.py` si se han
movido completos. `sre_eval/evidence.py`: solo si no le queda nada que lo use (S6c y S6d lo usan; decide si se queda
hasta entonces y repórtalo).

## Fuera de alcance

- Fallback nativo (S6c), argumentos/salida/trazas/redacción (S6d).
- Cambiar el catálogo JSON o su contenido.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas y ficheros eliminados.
- Líneas antes/después de `log_eval.py`, `extraction/`, `sre_eval/` y tests.
- Resultado del diff before/after (proyecciones, evidencias, catálogo: diferencias 0).
- Tests antes/después; adaptados y eliminados, con motivo.
- Lista de dependencias que quedan fuera de log_eval para S6c y S6d.
