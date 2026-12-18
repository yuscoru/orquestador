# ASSIGN 696-agentics-289 — S6a: Extractor (selección y ventanas) dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 412428a, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Contexto

Refactor en fases: primero juntar cada parte en `log_eval.py` en una clase, después reducir. Esta es la
primera fase del Extractor, la más aislada. Las fases siguientes (S6b-S6d) se pedirán por separado.

## Objetivo

Crear la clase `Extractor` en `log_eval.py` con la parte de SELECCIÓN y VENTANAS:
- helpers de Mongo de `extraction/mongo.py` alcanzables desde la selección (`build_query`, `redact_*`, `leaks_credentials`
  solo si la selección los usa; si no, quedan para S6d);
- `delta_window` y el checkpoint de `extraction/history.py`;
- `sample_window`, `split_by_evidence_budget`, `evidence_size`, `models_in_window`, `_is_playbook_root`,
  `_select_native_session` y las funciones de texto de usuario/respuesta (`final_answer_from_task`,
  `first_user_text`, `user_text_parts`, `looks_like_failure`, `template_key`, `prompt_key`, `target_field`) que usa `extract_window`;
- la parte de `extract_window` que recorre el cursor y decide excluidos (`excluded` por motivo), SIN la proyección
  de evidencia ni el fallback nativo, que llaman a funciones que se quedan fuera de esta fase.

Forma: métodos o staticmethods de `Extractor`. Los que llaman a proyección o a fallback se quedan como funciones
de módulo intactas y `Extractor` las invoca igual que antes.

## Requisito duro

Mismo resultado para las mismas entradas: mismas Tasks seleccionadas, mismo orden, mismos excluidos por motivo,
misma muestra con la misma semilla, mismo checkpoint y mismo límite de escaneo.

## Verificación obligatoria (offline, sin DB ni modelos)

a) Antes: script en /tmp con un cursor falso (lista de documentos Task fijos, incluidos casos de excluido por cada
   motivo, duplicados, playbook root, sesión nativa y ventanas delta) que llame a la selección y guarde en JSON canónico:
   tasks seleccionadas (ids en orden), excluidos por motivo, muestra con seed fijo, checkpoint, y la query construida
   por `build_query`. Guarda en /tmp/s6a-before/.
b) Después: mismo script contra la clase `Extractor`. `diff -r`: 0 diferencias. Sin exclusiones.
c) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Adaptar imports y nombres. No debilitar aserciones. Si un test solo comprueba que un módulo existe y ese módulo se
elimina, se elimina con motivo.

## Eliminar

Solo lo que quede sin referencias tras mover la selección (p. ej. `extraction/history.py` si queda vacío). No borrar
`extraction/` completo en esta fase.

## Fuera de alcance

- Proyección de evidencia, `sre_eval/evidence.py`, `recover_native_task`, argumentos, salida, trazas y catálogo (S6b-S6d).
- Cambiar la política de fallback nativo.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas y ficheros eliminados.
- Líneas antes/después de `log_eval.py`, `extraction/` y tests.
- Resultado del diff before/after (Tasks, orden, excluidos, muestra, checkpoint, query: diferencias 0).
- Tests antes/después; adaptados y eliminados, con motivo.
- Lista de funciones que quedan en `extraction/` para S6b-S6d.
