# ASSIGN 696-agentics-285 — S5: Persister dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 5777595, local)
delivery: {update_ado: false, commit: true (solo rutas de tools/sre-response-quality y agents/system-agent tests tocados), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no arrancar SystemDevAgent en esta asignación)

## Objetivo

Mover la persistencia a una clase `Persister` dentro de `command/log_eval.py`, y eliminar el paquete
`sre_quality/persistence/` cuando no tenga referencias:

- `persistence/agent_eval_result.py` (186 l.): contrato v4 `AgentEvalResult` y submodelos. Es el contrato que
  lee la API. NO cambia ningún campo, alias, tipo ni enum.
- `persistence/writer.py` (72 l.): `EvalResultWriter` (`_to_v4_doc`, `upsert`, `ensure_indexes`) con
  `COLLECTION_NAME`, `DB_NAME`.
- `persistence/__init__.py` (39 l.): re-exports.
- `command/log_eval.py`: `to_eval_result` (119 l.) y `deliverable_audit` (22 l.) pasan a `Persister`
  (o quedan como métodos de la clase).

## Requisito duro

El documento v4 que se escribe en `a2a_tasks.agent_eval_results` debe ser IDÉNTICO byte a byte al actual
para las mismas entradas. Es el contrato con la API y con el frontend.

## Verificación obligatoria (offline, sin DB)

a) Antes del cambio: script en /tmp que, con summaries deterministas y fijos (sin reloj ni ids aleatorios),
   genera: (1) `to_eval_result(...)` para cada target_type (agent y playbook), con casos de ui_detail, sin
   casos y con excluidos; (2) el documento v4 que produce `EvalResultWriter._to_v4_doc` para cada uno; (3) el
   documento que pasaría `upsert` a una colección FALSA (doble en memoria que captura el filtro y el
   documento). Guarda todo en /tmp/s5-before/ en JSON canónico (sort_keys).
b) Después del cambio: mismo script contra la nueva ubicación. `diff -r`: 0 diferencias.
   Excluye solo los campos que el propio código genera con reloj o uuid, y declara cuáles.
c) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.
d) `schema_version` y el esquema del contrato: comprueba con pydantic que `AgentEvalResult.model_json_schema()`
   es idéntico antes y después (diff de JSON).

## Tests

Adaptar imports y nombres (22 ficheros de tests referencian persistence; son sobre todo imports). No debilitar
aserciones. Un test que solo compruebe la existencia del paquete `persistence` se elimina con motivo.

## Ficheros de esquema legacy

`persistence/schemas/legacy-model-schema.json` y `migration.json`: solo los cita test_local_package_independence.
NO los borres en esta asignación; repórtalos con su estado de referencias. Se decide aparte.

## Fuera de alcance

- Cambiar el contrato v4, la API, el frontend o los datos existentes en DB.
- Evaluación, extracción, observabilidad (ya movida), fallback nativo, perfiles.
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Arrancar servicios, llamar a modelos o jueces, consultar DB, leer `.env`/secretos/variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas y ficheros eliminados.
- Líneas antes/después (log_eval.py, persistence/, tests).
- Resultado del diff before/after (documentos comparados, diferencias: 0), exclusiones declaradas.
- Diff del JSON schema de AgentEvalResult (0 diferencias).
- Tests antes/después; adaptados (lista con motivo); eliminados (lista con motivo).
- Referencias restantes a los esquemas legacy.
