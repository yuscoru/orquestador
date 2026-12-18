<!--
  Fuente única: /root/soarplus-dev-orchestration/pi/repo-agents/soarplus-api/AGENTS.md
  Se copia al repositorio al arrancar el worker. No se edita en el repositorio.
  [V: fuente] = verificado en el código o en la configuración citada. [PC] = por confirmar.
-->

# AGENTS.md — `soarplus-api`

Versión: `1` · Fecha: `2026-12-18` · Commit de referencia de los datos: `0f97722` (`feature/696-sre-response-quality`) · Datos recogidos por: `api`

## 1. Propósito y alcance

- API REST de SOAR+: autenticación, agentes, playbooks, uso, cuotas, monitorización, administración y calidad de agentes. [V: OpenAPI, 161 rutas]
- Es la única puerta de entrada de la UI y de los consumidores programáticos. [V: `frontend`, `soarplus-runner` y el SDK la usan]
- No ejecuta evaluaciones por sí misma. Invoca agentes por A2A. [V: `control_agents.py`]
- Rama base: [PC]. Ramas de trabajo: `feature/<US>-<slug>` según la asignación.

## 2. Autoridad

Cuando dos fuentes se contradicen, gana la de arriba:

1. Reglas de seguridad y de coordinación del equipo (`pi/team.md` en la orquestación).
2. Este `AGENTS.md`.
3. Documentación del repositorio (`README.md`, `docs/`).
4. Especificaciones de la feature en `specs/` de la orquestación. Mandan sobre el trabajo concreto, nunca sobre estas reglas.

## 3. Arquitectura

Capas, de fuera hacia dentro:

- `api/routes/` (24 ficheros): definición de rutas FastAPI. Incluidas en `api/api.py`.
- `api/controllers/` (21 ficheros): lógica de cada grupo de rutas.
- `api/AWS/` (6 ficheros): acceso a servicios externos (Cognito, DocumentDB, S3, OpenSearch, agentes de calidad).
- `api/lib/` (19 ficheros): servicios transversales (descubrimiento de agentes, cuotas, límites de tokens, planificador de playbooks, integración con LiteLLM).
- `api/utils/` (10 ficheros): autenticación, modelos Pydantic, redacción de datos, adjuntos.
- Entrada: `api/api.py`, con `openapi_url="/api/v1/openapi.json"`. [V]

Flujo de una petición típica: ruta → dependencia de autenticación (`utils/auth.py`: `authenticate`, `admin_authenticate`, `require_capability`, `authorize_capability_or_admin`) → controlador → `AWS/documentdb.py` o cliente externo → respuesta Pydantic (`utils/models.py`). [V: `utils/auth.py`, `control_agents.py`]

### Descubrimiento de agentes

`api/lib/agent_discovery.py`: lista los Services del namespace `SOARPLUS_AGENTS_NAMESPACE` (por defecto `soarplus`), pide la tarjeta a `http://<dns>:8080/.well-known/agent-card.json` y, si falla, a `agent.json`. Deduplica por `real_name`, mantiene caché con umbral de 3 fallos y persiste en `agent_registry`. [V]

### Contratos

- **Provee**: API REST. OpenAPI en `/api/v1/openapi.json`, con grupos `/agents-quality/*`, `/usage`, `/agents/*`, `/playbooks/*`, `/admin/*`, `/rbac/*` y `/guardrails/*`. [V]
- **Provee**: `/quality/*` ya no existe en `0f97722`. Las rutas `/quality/individual/*` devuelven 404. [V: observado]
- **Consume**: MongoDB/DocumentDB (base `soarplus-db` y `a2a_tasks`). [V: `controller/documentdb.py`]
- **Consume**: Cognito, S3 y OpenSearch. [V: `AWS/`]
- **Consume**: LiteLLM (`LITELLM_ENDPOINT`, `LITELLM_MASTER_KEY`, `LITELLM_DEFAULT_TEAM_ALIAS`). [V: grep de variables]
- **Consume**: agentes A2A (`SystemDevAgent` / `system-agent` y `callagent-orchestrator` vía `CALLAGENT_ORCHESTRATOR_URL`). [V]
- **Consume**: API de Kubernetes (paquete `kubernetes==34.1.0`). [V: `requirements.txt`]
- **Dependen de la API**: el frontend (`soarplus-frontend-app1`), `soarplus-runner` (`routes/guardrails.py`) y el SDK (`soarplus-sdk-python`). [V]
- **Impacto obligatorio**: todo endpoint nuevo debe revisar su impacto en `cassdk`. [V: constitución del repositorio, principio de impacto]

## 4. Stack

- Python: la imagen Docker usa `python:3.13-slim`. El venv local usa 3.12.11. Esta diferencia debe tenerse en cuenta al probar. [V: `Dockerfile`, `.venv/pyvenv.cfg`]
- Dependencias principales con versión fija en `requirements.txt`: fastapi 0.128.0, uvicorn 0.40.0, starlette 0.49.1, pymongo 4.15.5, litellm 1.80.15, kubernetes 34.1.0, opensearch-py 3.1.0, httpx 0.28.1, authlib 1.6.5, python-jose 3.5.0, a2a-sdk entre 0.3.6 y 0.4. [V]
- Dependencias sin versión fija: `fastapi-cognito`, `pyjwt[crypto]`, `itsdangerous`, `jinja2`, `boto3`, `motor`, `pydantic-mongo`, `python-multipart`, `psycopg2-binary`, `croniter`, `tzdata`. [V]
- Gestor: `uv` (en la imagen, `uv==0.9.30`; en el venv local, `uv 0.9.13`). No hay `pyproject` ni lockfile. [V]

## 5. Comandos verificados

| Acción | Comando | Verificado |
|---|---|---|
| Instalar dependencias | `uv pip install --system -r requirements.txt` (imagen) o `uv pip install --python .venv/bin/python <paquete>` (local) | [V: Dockerfile, uso en esta sesión] |
| Ejecutar en local, en el repositorio | `scripts/run_local.sh` (uvicorn `api:app`, puerto 8000) | [V: cabecera del script]. El fichero no está versionado: [PC] si es comando oficial |
| Ejecutar en local, de solo lectura | `/root/soarplus-api/.venv/bin/python -B /root/soarplus-dev-orchestration/scripts/run_api_local_monitoring.py` con `API_PORT=8000` | [V: lanzador y runbook]. El lanzador está en la orquestación, no en este repositorio |
| Tests | `python -m unittest discover -s tests` | [V: `.github/instructions/testing.instructions.md`]. No ejecutado en la lectura |
| Lint y formato | ninguno configurado | [V: sin configuración versionada] |
| Build | `docker build` con el `Dockerfile` | [V] |

Seguro de ejecutar sin autorización: `unittest`, `py_compile`, lectura del OpenAPI y `/health`.

No ejecutar sin autorización del usuario: invocar agentes, cancelar tareas, evaluaciones, escrituras en DocumentDB (el lanzador de solo lectura las bloquea), o arrancar con un HEAD distinto del aprobado.

## 6. Convenciones de código

- Las capas se respetan: `routes → controllers → AWS`. Los modelos Pydantic viven en `utils/models.py`. [V: constitución]
- La autenticación se hace solo mediante `utils/auth.py`. [V: constitución]
- El control de acceso por capacidades usa el catálogo de `rbac_capabilities.py`. [V: constitución]
- Estilo de tests: `unittest`, no `pytest`. No se conecta a Cognito, DocumentDB, S3 ni OpenSearch en los tests. [V: `testing.instructions.md`]
- Convenciones de FastAPI: `.github/instructions/python-fastapi.instructions.md`. [V: fichero existe; contenido: [PC]]

## 7. Buenas prácticas

- Un endpoint nuevo se documenta en el OpenAPI y se revisa su impacto en `cassdk`. [V: constitución]
- Los cambios de contrato se anuncian: una ruta retirada (como `/quality/*`) debe quedar anotada en el commit y en el README. [V: commit `0f97722`]
- Los errores de DocumentDB con código 11601 (`maxTimeMS`) se gestionan como timeout, no como fallo genérico. [V: commit `82e5e31`]

## 8. Trampas conocidas

- **Timeouts**: hay cambios de timeout global de httpx (`725d937`) y de lectura de la tarjeta del agente (`bf31628`). Mirar ambos antes de tocar esos valores. [V: `git log`]
- **Consultas de agentes revertidas**: se revirtieron las consultas por `real-name` y por `name` (`6ed6197`, `4eec649`, `5924059`). Verificar el histórico antes de cambiar el lookup. [V: `git log`]
- **Duplicados de agentes**: el descubrimiento deduplica por `real_name` y el namespace está en `agent_discovery.py:30`. [V]
- **Escrituras al arrancar con el lanzador de solo lectura**: las semillas de RBAC, tiers, `task_stats` y cuotas intentan escribir. El lanzador las bloquea y las registra como ERROR o WARNING. Es ruido esperado. [V: registros de arranque]
- **`croniter` no estaba instalado en el venv** pese a estar en `requirements.txt`. El importador `playbook_scheduler.py:24` falla sin él. [V: observado]
- **`/quality/individual/*` devuelve 404** desde `0f97722`. El frontend debe usar `/agents-quality/*`. [V: observado]
- **Dos fuentes de datos para calidad**: `soarplus-agentics` escribe en `a2a_tasks.agent_eval_results`. Comprobar la colección antes de leer resultados. [V: comentario en `documentdb.py`, versión anterior; en HEAD: [PC]]

## 9. Seguridad y secretos

- **Hay una clave privada versionada**: `api/certs/clave.key`. No se lee, no se imprime, no se usa en ningún comando. [V: `git ls-files`]
- **Hay un `.env` versionado** en la raíz. No se lee ni se imprime su contenido. [V: `git ls-files`]
- Solo existe `.env.local.example` como plantilla, sin valores reales. [V: observado; contenido de la plantilla: [PC]]
- No volcar nunca: `git remote -v` (la URL lleva un PAT), claves de LiteLLM, tokens, URLs con credenciales.
- Secretos en ejecución: `DOCUMENTDB_USER`, `DOCUMENTDB_PASS`, `DOCUMENTDB_ENDPOINT`, `LITELLM_MASTER_KEY`, y las variables `API_DB_*` del lanzador. Nunca en el repositorio.
- Las identidades del lanzador de solo lectura (`local-monitor-admin`, `local-monitor-api-key`) son sintéticas. No son secretos del pod. [V: lanzador]

## 10. Forma de trabajar en una tarea

1. La asignación indica la rama, la tarea, la versión de spec y los criterios de aceptación.
2. Antes de implementar, comprobar que la tarea está aprobada y que la versión de spec es la vigente (`protocols/flujo-equipo.md`, sección 4.4). Si no, `BLOCKED`.
3. Implementar solo lo que la tarea pide. Respetar las capas de la sección 3.
4. Ejecutar la verificación indicada y registrar el resultado tal cual.
5. Commit con el id de la tarea y la versión de spec en el mensaje.
6. Reportar con `DONE`: qué se hizo, qué se verificó, qué no, y el hash del commit.

Push, PR, merge y despliegue no se hacen sin autorización explícita.

## 11. Criterio de terminado

Una tarea de este repositorio está terminada cuando cumple `protocols/flujo-equipo.md`, sección 4.6. Puntos específicos:

- El OpenAPI se regenera y revisa si el endpoint es nuevo o cambia de forma.
- El impacto en `cassdk` está evaluado y anotado (constitución).
- Los tests unitarios están en verde, sin conexión a servicios.
- Si una ruta se retira, la retirada queda anotada en el commit y en el README.

## 12. Documentación de referencia

- `README.md`: capas, `cassdk`, S3 y OpenSearch. Parcialmente desactualizado respecto al RBAC reciente. [PC: alcance de la desactualización]
- `docs/RUNBOOK-local-api.md`: procedimiento de API local, de 2026-10-15. Posiblemente obsoleto frente al lanzador de solo lectura. [PC]
- `.github/instructions/python-fastapi.instructions.md` y `testing.instructions.md`: convenciones de código y de tests. [V: existen en disco; no versionados]
- `.github/copilot-instructions.md`, `.github/skills/`, `.github/prompts/`, `.github/agents/`, `.specify/`: proceso de Copilot y de Spec Kit. No son requisitos de ejecución.
