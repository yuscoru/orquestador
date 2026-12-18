# ASSIGN 696-agentics-308 — S9: todo a agents/system-agent y eliminar el paquete tools/sre-response-quality

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 89901d0, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas, ver regla de targets.json), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent en esta asignación)

## Decisiones tomadas por el usuario (no reabrir)

- Código: todo en `agents/system-agent/tools_sre_quality.py` (fichero único por ahora; S10 lo dividirá).
- Datos: carpeta `agents/system-agent/sre_quality/` (guion bajo, convención de paquetes Python del repo). Nombre
  `tools_sre_quality/` descartado: chocaría con el fichero `tools_sre_quality.py`. La carpeta servirá luego para los
  módulos que S10 extraiga. Dentro, los datos van en `sre_quality/data/`.
- `targets.json` (modificado, sin commit): se usa tal cual está, con sha256 ec61df9b…. NO se commitea su contenido.
- Tests: se mueven a `agents/system-agent/tests/` y se adaptan.
- `check_eval_runtime.py`: se elimina si sus comprobaciones quedan cubiertas por el preflight de dev_pod.py; si no, repórtalo
  antes de borrarlo.

## Contenido y destino

Código (a `agents/system-agent/tools_sre_quality.py`):
- `command/log_eval.py` (fases 1-7, ~4.250 líneas) completo, en el mismo orden de fases.
- `eval_environment.py` (cargador Mongo/TLS) como sección de configuración.
- `command/__init__.py`: se elimina (solo reexporta).
- El shim actual de `tools_sre_quality.py` se sustituye por el módulo real.

Datos (a `agents/system-agent/sre_quality/data/`):
- `eval_profiles/` completo (generic.json, orchestrator.json, reporting.json, evidence_catalog.json, overrides/,
  rubric_fragments/).
- `targets.json` (copia del contenido actual, sin commit).
- `construction_trace_contracts.json`.
- `requirements.txt` solo si el código lo usa; si no, repórtalo y no lo muevas.
- `sre_quality/persistence/schemas/` (legacy-model-schema.json, migration.json): decisión pendiente, NO mover; repórtalo.

Tests: `tools/sre-response-quality/tests/*.py` a `agents/system-agent/tests/`, con imports a `tools_sre_quality`. Los tests
que solo comprueban la estructura de paquetes (p. ej. test_local_package_independence, test_configuration_boundary,
test_extraction_boundary, test_evaluation_boundary, test_persistence_boundary) se adaptan a comprobar el mismo
comportamiento desde el nuevo módulo, o se eliminan con motivo si no tienen sentido sin el paquete.

## Rutas que cambian (obligatorio)

- Todo `parents[2]` del código: calcula la nueva ruta. `TOOLS_DIR`, `PROFILES_DIR`, `TARGETS_MANIFEST`,
  `DEFAULT_CATALOG`, `CONTRACTS` y `repo_dir` (git rev-parse, que debe seguir apuntando a la raíz del repo, NO al
  nuevo directorio de datos).
- Usa rutas relativas al fichero del módulo, sin depender del cwd.
- Verifica que cada ruta resuelve al fichero correcto y que su contenido es idéntico (sha256) al anterior.

## Imports del agente

- `agent.py`: `from sre_quality.command.log_eval import Observability` pasa a `from .tools_sre_quality import Observability`
  (y el resto de llamadas igual).
- `tools_sre_quality.py` no debe depender de `sys.path` ni de `tools/`.

## Verificación obligatoria (offline, sin modelos ni DB)

a) Antes: snapshot de rutas de datos (sha256 de cada fichero resuelto por las constantes), perfiles resueltos
   (los 22 targets, 3 bases, triggers), catálogo, contratos, y el resultado de un conjunto de entradas fijas con los
   mismos scripts de comparación que en S6-S8 (recréalos si no existen en /tmp). Guarda en /tmp/s9-before/.
b) Después: mismo snapshot. `diff -r`: 0 diferencias. Excluye solo ids/tiempos/SHA de git, declarados.
c) Verificación de carga: `python -c` con /tmp/sre-system-dev-venv importando `agent`, `tools_sre_quality` y
   resolviendo PROFILES_DIR, TARGETS_MANIFEST, DEFAULT_CATALOG, CONTRACTS y repo_dir.
d) Suite offline antes y después: `python -m pytest agents/system-agent/tests -q` (venv) con los tests ya movidos.
   Base: 2 passed en system-agent antes del cambio; tras el cambio, todos los tests movidos deben pasar salvo los 3 fallos
   pre-existentes de test_similar_incidents_evidence si aplican (decláralos). Si no puedes ejecutar algún test, repórtalo.

## Eliminar

- `tools/sre-response-quality/` completo (código, datos ya copiados, tests ya movidos, check_eval_runtime si procede).
  Antes de eliminar, confirma que no quedan referencias en agents/, tools/ ni specs ejecutables (documentación puede citarlo: repórtalo).
- Lo que no se elimine y por qué.

## Git

- Commit local: rutas de agents/system-agent (código, datos nuevos, tests) y borrado de tools/sre-response-quality.
- `targets.json` no se commitea (ni el nuevo ni el borrado del antiguo): déjalo como fichero de trabajo sin stage y repórtalo.
- Mensaje: `refactor(sre): move sre quality into system-agent (S9)` + `Refs: #696`. Sin push.

## Fuera de alcance

- Dividir el fichero único (S10). Reducción de líneas (S10).
- FR-028, campos de perfil, esquemas legacy: no tocar.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas, ficheros eliminados.
- Tabla de rutas: constante antigua → nueva ruta, y sha256 idéntico.
- Resultado del diff before/after y de la verificación de carga.
- Tests antes/después, movidos, adaptados y eliminados, con motivo.
- Lo que queda sin mover o sin eliminar, con su razón.
