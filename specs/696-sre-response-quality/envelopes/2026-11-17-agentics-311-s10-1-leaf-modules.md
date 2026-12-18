# ASSIGN 696-agentics-311 — S10.1: módulos hoja de sre_quality/ (contrato, configuración, observabilidad, persistencia)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD d76ae6c, local)
delivery: {update_ado: false, commit: true (un commit por módulo), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Estrategia (reglas de toda la fase S10)

1. Forma final (acordada):
   - `agents/system-agent/tools_sre_quality.py`: solo fachada del agente. Sin lógica. Re-exporta lo que usan agent.py y tests.
   - `agents/system-agent/sre_quality/`: paquete. `data/` ya existe y no se toca.
   - Fases: contract.py, config.py, observability.py, persistence.py (ESTA fase); extraction/ y evaluation/ (fases siguientes).
   - orchestration.py (última fase).
2. Reglas de código:
   - Módulo ≤ 300 líneas. Si pasa, dividir por responsabilidad.
   - Funciones de módulo cuando no hay estado. Clase solo si hay estado o dependencias inyectadas.
   - Sin clases con métodos estáticos que sirvan de espacio de nombres. Si una clase `Observability` tiene solo staticmethods, conviértela en funciones de módulo.
   - Dependencias por parámetro (constructor o argumento), no por import global, cuando haya I/O (colección Mongo, cliente, reloj).
   - Sin ciclos de importación. Orden de dependencias: contract → config → observability → persistence.
3. Sin cambio de comportamiento. Reducción de líneas en S10.1: SOLO código muerto que el análisis estático y los tests confirmen sin uso. Lo demás, en fases posteriores.
4. Un commit local por módulo, con tabla de líneas antes/después.

## Alcance de S10.1

- `contract.py` (fase 1): AgentEvalResult, submodelos, enums, fingerprint_components_for, ExecutionRef, SCHEMA_VERSION y constantes de fingerprint.
- `config.py` (fase 2): EvalModel (perfiles, triggers, targets), modelos de perfil (EvalProfile, Metric, JudgeModel, RubricDefinition, PublishedDeliverable), rutas a data/ (PROFILES_DIR, TARGETS_MANIFEST, DEFAULT_CATALOG, CONTRACTS, repo_dir), constantes EVAL_*, y el cargador de entorno de eval_environment.py.
- `observability.py` (fase 5): tracking (EvalTracking, TrackedJudge, PrivateRotatingLog, TrackingUnavailable), timers (TimedMongo, TimedCursor), ContextVars current_tracking y current_usage_sink, emit/phase/timed, invocation_payload_trace y sre_quality_events. Observability como clase con solo staticmethods pasa a funciones de módulo. Los nombres públicos se mantienen (alias en la fachada) para agent.py.
- `persistence.py` (fase 6): Persister (writer con colección inyectada), to_eval_result y deliverable_audit, COLLECTION_NAME, DB_NAME, _INDEX_SPECS.
- `tools_sre_quality.py`: se queda con las fases que todavía no han salido (extracción, evaluación, orquestación) y re-exporta desde los módulos nuevos. Al final de S10.1 la fachada no debe ser la fuente de ninguna clase de estos cuatro módulos.

NO en S10.1: extracción, evaluación, orquestación (siguientes asignaciones).

## Verificación obligatoria por módulo

a) Snapshot before (reutiliza /tmp/s9-before o recréalo): datos (sha256), perfiles de los 22 targets, triggers, catálogo,
   contratos, documentos v4 con colección falsa, deliverable_audit, JSON schema de AgentEvalResult, eventos de tracking
   de un escenario determinista (ids y tiempos excluidos y declarados), y los 22 escenarios de orquestación.
b) Snapshot after: diff -r = 0. Excluye solo ids, tiempos y SHA de git, declarados.
c) Comprobación de dependencias: python -c importando cada módulo nuevo; grep de imports cruzados; ningún ciclo.
d) Tests: `python -m pytest agents/system-agent/tests -q` (venv de /tmp/sre-system-dev-venv). Base actual: 350 passed / 3 fallos pre-existentes. Tras cada módulo, mismo resultado.
e) Tabla por módulo: líneas antes/después, funciones movidas, clases convertidas a funciones, código muerto eliminado (lista).

## Fuera de alcance

- Extracción y evaluación (siguientes asignaciones), y la interfaz EvidenceSource.
- Cambiar el camino de evidencia, el fallback nativo, políticas del juez, perfiles o campos de contrato.
- targets.json: no commitear; no tocar la copia de tools/ ni la de data/ sin decisión del usuario.
- .gitignore: no cambiar en esta fase (la excepción de data/ se decide aparte).
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Por módulo: hash del commit, rutas, tabla de líneas, resultado de snapshot (0 diferencias), tests.
- Lista de lo que queda en tools_sre_quality.py tras S10.1.
- Dependencias detectadas entre fases que obliguen a cambiar el orden.
