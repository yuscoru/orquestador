<!--
  Fuente única: /root/soarplus-dev-orchestration/pi/repo-agents/soarplus-agentics/AGENTS.md
  Se copia al repositorio al arrancar el worker. No se edita en el repositorio.
  [V: fuente] = verificado en el código o en la configuración citada. [PC] = por confirmar.
-->

# AGENTS.md — `soarplus-agentics`

Versión: `1` · Fecha: `2026-12-18` · Commit de referencia de los datos: `ff8d6ab` (`feature/696-native-offline-evaluation`) · Datos recogidos por: `agentics`

## 1. Propósito y alcance

- Repositorio de los agentes de SOAR+: agentes ADK que se sirven por A2A, y servidores MCP que exponen herramientas por SSE. [V: README.md 28–86]
- Contiene la evaluación de calidad de agentes (`sre_quality`) y el paquete de evaluación offline. [V: `agents/system-agent/sre_quality/`]
- Lo consumen el runner (`soarplus-runner`) y la API de monitorización (`soarplus-api`). Otros consumidores: [PC].
- Rama base: [PC]. Ramas de trabajo: `feature/<US>-<slug>` según la asignación.

## 2. Autoridad

Cuando dos fuentes se contradicen, gana la de arriba:

1. Reglas de seguridad y de coordinación del equipo (`pi/team.md` en la orquestación).
2. Este `AGENTS.md`.
3. Documentación del repositorio (`README.md`, `docs/`).
4. Especificaciones de la feature en `specs/` de la orquestación. Mandan sobre el trabajo concreto, nunca sobre estas reglas.

## 3. Arquitectura

- `agents/`: 72 agentes. `agents/plantilla-agent/` es la plantilla de partida. [V: ls]
- `mcp_servers/`: 20 servidores MCP. `mcp_servers/plantilla-mcp/` es la plantilla. [V: ls]
- `scripts/`: utilidades, por ejemplo `s3_artifacts`. [V: ls]
- `docs/`: documentación técnica. Ver sección 12.
- `specs/`: ignorado por Git. Contiene artefactos locales.
- Flujo típico: un agente ADK (`LlmAgent`) se sirve por A2A con `run_agent` del runner (`soarplus_runner/runner.py:2900`). Las herramientas MCP se exponen por SSE con `mcp_servers/maarifa-wrapper.py`. [V: README.md 28–86]
- Tarjeta del agente: `agent_card.py`, con `name`, `version`, `url`, `skills` y `protocolVersion="0.3.0"`. El runner la sirve en `/.well-known/agent-card.json`. [V: `agents/plantilla-agent/agent_card.py`, `runner.py:2841` y 2865]

### Contratos

- **Provee**: tarjeta A2A por agente. El agente `SystemDevAgent` escucha en el puerto 8080 y expone el comando `sre_quality_eval`. [V: `tools_sre_quality.py`, `agent.py`]
- **Provee**: esquema `AgentEvalResult` v4 en `sre_quality/contract.py`, con `extra="forbid"`. Lo verifican los tests. [V: `test_local_package_independence`]
- **Consume**: runner `soarplus-runner` (en `/root/soarplus-runner`). [V]
- **Consume**: MongoDB, colecciones `a2a_tasks.tasks`, `a2a_tasks.agent_logs` y `a2a_tasks.agent_eval_results`. [V: código]
- **Consume**: API de monitorización y frontend, en otros repositorios. [PC: detalle de la dependencia]

### Persistencia

- La base de datos de DEV es compartida. Cualquier proceso que la use escribe en datos del equipo.
- Al arrancar `SystemDevAgent`, el runner ejecuta `createIndexes` sobre sus colecciones. Son no-ops, pero es una escritura contra la base compartida. [V: registros de arranque]

## 4. Stack

- Python: según agente, `requires-python` es `>=3.10` (53 agentes), `>=3.11` (13) o `>=3.12` (1). `system-agent` usa Python 3.12.11. [V: grep sobre los `pyproject.toml`]
- Gestor y build: hatchling en `system-agent/pyproject.toml`, con `dependencies = ["tiktoken"]`. [V]
- Imagen del equipo: lock en `/root/soarplus-infra/containers/adk/requirements.lock`, fuera de este repositorio. Versiones: google-adk 1.27.5, motor 3.7.1, pydantic 2.14.1, litellm 1.82.5. [V: venv instalado desde ese lock]
- Hay un lock de agentes en `offline-validation/` (a2a-sdk 0.3.26). Su relación con el lock de la imagen: [PC].
- Frameworks: google-adk (agentes y evaluación), soarplus-runner (A2A y ejecución), FastMCP (servidores MCP). [V: imports]

## 5. Comandos verificados

| Acción | Comando | Verificado |
|---|---|---|
| Ejecutar un agente en local | `cd agents && python -m <nombre>-agent` | [V: README.md 131–148] |
| Ejecutar un servidor MCP | `cd mcp_servers && python maarifa-wrapper.py --host 0.0.0.0 --port 8081 --log-level INFO python <nombre>-mcp/mcp_server.py` | [V: README.md 131–148] |
| Tests de un agente | `cd agents/<nombre>-agent && .venv/bin/pytest tests/ -v` | [PC: no hay `.venv` en el repositorio] |
| Tests de `system-agent` | `python -m pytest agents/system-agent/tests -q` con el venv de `/tmp` | [V: 348 pasan, 3 fallos conocidos] |
| Lint y formato | ninguno configurado | [V: sin `ruff.toml`, `.flake8`, `setup.cfg` ni `.pre-commit-config.yaml`] |
| CI | ninguno en el repositorio | [V: sin `.github/workflows`] |
| Build | `hatchling` en `system-agent` | [V] |

No ejecutar sin autorización del usuario: `dev_pod.py --serve`, evaluaciones, reinicios, reconstrucción
del venv con instalaciones, `git fetch` (falla por credenciales), push.

## 6. Convenciones de código

- Tres capas de nombre, coherentes entre sí: directorio en kebab-case con sufijo `-agent`, `-orchestrator` o `-mcp`; `AgentCard.name` en PascalCase; `LlmAgent(name=)` idéntico al anterior. [V: README.md 101 y regla 3 de AGENTS.md antiguo]
- Boilerplate intocable sin aprobación del responsable técnico: `MetadataAwareLlmAgent`, `__main__.py`, los campos de contrato de `agent_card.py`, `mcp_servers/maarifa-wrapper.py` y `soarplus_runner`. [V: regla 4 del AGENTS.md antiguo]
- Agente nuevo: copiar `agents/plantilla-agent/` (`__main__.py`, `agent.py`, `agent_card.py`, `pyproject.toml`, `Readme.md`). [V]
- Servidor MCP nuevo: copiar `mcp_servers/plantilla-mcp/` (`mcp_server.py`, `plantilla.md`, `pyproject.toml`). [V]
- `a2a_history_mode: none` por defecto. Otro valor se justifica en el README del agente. [V: regla 6 del AGENTS.md antiguo]

## 7. Buenas prácticas

- Tests unitarios sin LLM, obligatorios en todo agente nuevo o modificado. [V: regla 7 del AGENTS.md antiguo]
- Documentar lo que se cambia: README del agente al día, y docstring en cada `@mcp.tool()`. El LLM lee ese docstring para decidir cuándo invocar la herramienta. [V: regla 8]
- Si se cambia la `instruction` de un agente o su conjunto de herramientas, volver a ejecutar las evaluaciones L2/L3 y adjuntar el resultado. [V: regla 10]
- Al servidor MCP solo se le reenvían las claves declaradas en `MCP_HEADERS`, con valores ASCII. Nunca `session_state` en bruto. [V: regla 9]

## 8. Trampas conocidas

- **Muchos commits de corrección**: 359 commits con `fix` en el asunto. Antes de tocar un agente, mirar su historial. [V: `git log`]
- **Marcadores pendientes**: 14 ocurrencias de TODO, FIXME, WORKAROUND o HACK en 8 ficheros, por ejemplo `agents/bbp-generator-agent/agent.py` y `agents/similar-incidents-analyser-agent/agent.py`. [V: grep]
- **`/tmp` se borra al reiniciar el pod.** Los venvs y las dependencias de `/tmp` hay que reconstruirlos. [V: runbook del equipo]
- **`tools/sre-response-quality` ya no existe** en el repositorio. Las referencias a esa ruta están obsoletas. [V: runbook del equipo]
- **Arranque de `SystemDevAgent`**: el runner escribe índices en la base compartida (ver sección 3). Declararlo siempre al operar.

## 9. Seguridad y secretos

- Hay 46 ficheros `.env` versionados en Git. No se leen ni se imprimen sus valores, y no se añaden secretos nuevos a ningún fichero versionado. [V: `git ls-files`]
- Ejemplos de esos ficheros, solo como referencia de ruta: `agents/jira-agent/.env`, `agents/gast-agent/.env`. [V]
- No volcar nunca: `git remote -v` (la URL lleva un PAT), claves de API, tokens, URLs con credenciales.
- Las credenciales de usuario llegan en ejecución por `session.state` o por `os.getenv()` dentro del servidor MCP, nunca desde el repositorio. [V: reglas 1, 2 y 9 del AGENTS.md antiguo]
- Regla de contenido de los `.env`: qué variables admiten exactamente no está verificado en los 46 ficheros. [PC]

## 10. Forma de trabajar en una tarea

1. La asignación indica la rama, la tarea, la versión de spec y los criterios de aceptación.
2. Antes de implementar, comprobar que la tarea está aprobada y que la versión de spec es la vigente (`protocols/flujo-equipo.md`, sección 4.4). Si no, `BLOCKED`.
3. Implementar solo lo que la tarea pide. Respetar el boilerplate de la sección 6.
4. Ejecutar la verificación indicada y registrar el resultado tal cual.
5. Commit con el id de la tarea y la versión de spec en el mensaje.
6. Reportar con `DONE`: qué se hizo, qué se verificó, qué no, y el hash del commit.

Push, PR, merge y despliegue no se hacen sin autorización explícita.

## 11. Criterio de terminado

Una tarea de este repositorio está terminada cuando cumple `protocols/flujo-equipo.md`, sección 4.6. Puntos específicos:

- Si cambia una `instruction` o las herramientas de un agente, las evaluaciones L2/L3 están ejecutadas y su resultado adjunto (regla 10).
- El README del agente afectado está al día y los `@mcp.tool()` tienen docstring (regla 8).
- Los tests unitarios sin LLM están en verde.

## 12. Documentación de referencia

- `README.md`: arquitectura general y comandos de ejecución. Leer antes de cambiar la estructura.
- `docs/Arquitectura.md`: arquitectura detallada. [PC: vigencia]
- `docs/testing-standard.md` y `docs/agent-testing-playbook.md`: estándares de pruebas. [PC: vigencia]
- `docs/PublicarAgenteEnDevSoarplus.md`: publicación en DEV. Menciona Copilot. [PC: vigencia]
- `docs/copilot-working-context.md`: contexto del entorno del pod. Menciona Copilot. Usar solo como referencia de entorno.
- `docs/evaluador-calidad-implementacion.md` y `docs/documentdb-data-model-and-evals.md`: evaluación y modelo de datos.
- Para el resto de documentos de `docs/`, consultar el índice antes de leer. [PC: revisión uno a uno pendiente]
