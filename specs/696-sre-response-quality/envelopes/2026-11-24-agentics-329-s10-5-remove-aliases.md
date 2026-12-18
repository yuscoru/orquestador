# ASSIGN 696-agentics-329 — S10.5: quitar alias y descriptores de compatibilidad; tools_sre_quality.py como punto de entrada

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 8a6053d, local)
delivery: {update_ado: false, commit: true (un commit por bloque, sin targets.json), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Objetivo

`agents/system-agent/tools_sre_quality.py` queda como punto de entrada del agente, de 50 a 100 líneas: solo lo que
llama `agent.py` (run_sre_quality_eval y sre_quality_events / Observability) y nada más. Sin alias, sin descriptores
(_DefaultOnClass, _EvaluatorDefaultOnClass, _OrchestratorDefaultOnClass), sin reexports de fases.

Los consumidores pasan a importar directamente de los módulos de `sre_quality/`:
- `agent.py`: `from .sre_quality.orchestration.entrypoint import run_sre_quality_eval` (o el módulo que corresponda) y
  `from .sre_quality.observability import sre_quality_events`. Decide la ruta exacta por el módulo real donde vive cada
  función; no reexportes.
- Tests (`agents/system-agent/tests/*.py`): imports directos de `sre_quality.*`. Si un test parchea una función
  (monkeypatch/patch), el destino del parche debe ser el módulo donde la función se USA, no el alias de la fachada.
  Eso es un cambio de ruta del parche, NO una aserción debilitada: documéntalo test por test.
- `specs/696-sre-response-quality/integration-pilot/dev_eval_worker.py` (línea 34): `importlib.import_module('system-agent.tools_sre_quality')`
  y lo que use de él: cambiarlo a los módulos reales. Reporta cualquier cambio.
- `tools/sre-response-quality/check_eval_runtime.py`: ya usa system-agent.tools_sre_quality (S10.1). Actualizar a los
  módulos reales. Mantén el comportamiento de la preflight de dev_pod.py.

## Reglas

- Sin cambio de lógica. Sin cambio de nombres públicos que usen consumidores EXTERNOS al agente (dev_pod.py, check_eval_runtime,
  dev_eval_worker): actualízalos en el mismo commit.
- Sin ciclos de importación.
- Antes de borrar un alias: grep en TODO el repo (agents/, specs/, tools/) y lista de consumidores encontrados.
- Un commit por bloque: (1) consumidores de producción (agent.py, dev_eval_worker.py, check_eval_runtime.py), (2) tests,
  (3) borrado de alias y descriptores en tools_sre_quality.py.

## Verificación

a) Snapshot completo de S10.4 (/tmp/snapshot_full.py, 57 ficheros) como before, reconstruido o ya existente. Diferencias 0
   en cada commit.
b) Lista de consumidores: antes y después, sin referencias a alias eliminados (grep).
c) Tests: `python -m pytest agents/system-agent/tests -q` (venv /tmp/sre-system-dev-venv). Base: 350 passed / 3 fallos previos.
   Cada cambio de ruta de parche se lista. Ninguna aserción cambiada.
d) Imports: agent.py, tools_sre_quality.py y cada módulo de sre_quality por separado; sin ciclos.
e) Tabla: líneas antes/después de tools_sre_quality.py y de los consumidores; lista de alias eliminados.

## Fuera de alcance

- Reducción de líneas de los módulos (S11).
- Cambiar lógica, validaciones, mensajes, selección, persistencia, tracking, umbrales o políticas.
- targets.json: no commitear ni tocar.
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Por commit: hash, rutas, snapshot (0 diferencias), tests.
- Lista de consumidores actualizados y de alias eliminados.
- Tabla de líneas y cambios de rutas de parche en tests.
