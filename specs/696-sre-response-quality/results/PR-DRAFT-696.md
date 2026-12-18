# Borrador de PR: feature/696-sre-response-quality → main (no creada)

Estado: borrador. No se ha creado la PR. Ni push de esta sección ni merge.

## Título

feat(sre): evaluación offline de calidad de respuestas (US 696): refactor en paquete `system-agent/sre_quality`

## Resumen

Refactor de la evaluación de calidad SRE (Capa 1) en `agents/system-agent/sre_quality/`, sin cambio de
comportamiento de producto salvo lo indicado. Rama con 349 commits sobre `main`; el último merge de main
incorporado es `5a6ef1a`.

Cambios por fases:
- **Contrato**: `contract.py` (AgentEvalResult v4, fingerprint, Execution); esquema sin cambios (verificado byte a byte).
- **Configuración**: `config.py` (entorno Mongo/TLS, perfiles, targets, constantes EVAL_*). CA de Mongo: argumento o
  `EVAL_TLS_CA_FILE` no vacía sin respaldo; sin configuración se prueban `/work/certs/global-bundle.pem` y `/etc/global-bundle.pem`.
- **Extracción**: `extraction/` (fuentes sintética y nativa, selección, presupuesto de evidencia, redacción de salidas).
- **Evaluación**: `evaluation/` (scoring con ADK, diagnósticos del juez, agregación, políticas del juez con SHA verificados).
- **Observabilidad**: `observability.py`, `tracking.py` (tracking en `agent_logs`, uso de tokens, timings).
- **Persistencia**: `persistence.py` (documento v4 en `agent_eval_results`, auditoría de entregables).
- **Orquestación**: `orchestration/` (entrypoint, target, medición, dependencias inyectadas).
- **Adaptador del comando**: `tools_sre_quality.py` (35 líneas) expone `sre_quality_eval_command`; `agent.py` solo delega.
- **Retirada de `tools/sre-response-quality`**: check de runtime movido a `sre_quality/runtime_check.py`; `requirements.txt`
  y los esquemas legacy borrados; `targets.json` pasa a `sre_quality/data/` (versión 2.8.0, 25 entradas, 24 activos).
- **pyproject**: `agents/system-agent/pyproject.toml` igual que `main`; las dependencias de evaluación las aporta la imagen.
- **Documentación**: docstrings y comentarios de todo `sre_quality/` (AST verificado sin cambio de código).

## Riesgos

- El runner (`soarplus-runner`) no está en las dependencias del pyproject; `agent.py` y `__main__.py` lo importan. Depende de
  que la imagen lo instale (pendiente de confirmar en soarplus-infra).
- Dependencias de evaluación (`google-adk`, `motor`, `pydantic`) fuera del pyproject: dependen del lock de la imagen.
- CA de Mongo: sin configuración, la búsqueda por defecto depende del pod (`/work/certs` en DEV, `/etc` en local).
- Cambio de comportamiento: una CA explícita inexistente es error (sin respaldo).
- Ficheros fuera de git usados por el pod local (`integration-pilot/dev_pod.py`, sin la comprobación del runner).

## Pruebas realizadas

- `agents/system-agent/tests`: 359 passed; 3 fallos previos sin relación con este cambio (`test_similar_incidents_evidence`).
- Snapshot completo (57 ficheros, S10.4–S10.5): diff 0 en cada commit; snapshot del comando (3 escenarios): diff 0 en la fase 340 y tras la documentación (341).
- AST sin docstrings idéntico frente a la base antes de la documentación (36 ficheros).
- Pod local tipo DEV (base del lock, deps de main, runner de main, código de la rama): preflight OK; SystemDevAgent arrancado.
- Evaluación dirigida de control de `whois-agent` con 5 tasks: `measured`, sin errores de tracking, documento v4 persistido.

## Decisiones pendientes

1. Confirmar en soarplus-infra que la imagen instala `soarplus-runner` (y la versión) antes de desplegar.
2. Confirmar que la imagen instala las dependencias de evaluación del lock, no las del pyproject.
3. Política de CA: ¿una CA explícita inexistente debe ser error (como ahora) o admitir respaldo?
4. `iag-falsepositive-review`: pendiente de datos del usuario (no incluido).
5. Crear la PR en Azure DevOps: requiere autorización explícita; hay CLI `az` instalada, sin usarla.
