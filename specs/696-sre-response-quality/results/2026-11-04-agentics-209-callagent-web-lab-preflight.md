# Agentics — CallAgent local ADK Web: preflight/plan sin ejecución

Received response preserved below. No implementation, imports/tests/model/DB/network/services by worker. Subsequent user manually launched ADK Web in own pod/development environment; that is user-reported, not worker operation or agent-load success. CR-013 paused. Local note uncommitted.

[ANSWER id=696-agentics-209]
mode: ANALYZE

## Decisión breve

Para **ver `call_sub_agent` como FunctionCall/FunctionResponse real en ADK Web**, prefiero root LOCAL creado con `create_orchestrator_agent`, dejando los hijos por A2A. El remoto L1 de208 ejecuta mejor el runtime completo, pero Web solo ve la frontera externa del orquestador, no su trayectoria interna.

**No está listo para “poner un comando y arrancar” en este checkout. Hay un bloqueo de dependencias comprobado y hace falta un puente de credenciales/scope seguro.** No recomendaría Web directo sobre agents/ ni importar root_agent, que es None. A continuación dejo el plan mínimo condicional y lo que falta aprobar/resolver. No se ha implementado, instalado, importado ni ejecutado nada; CR-013 sigue pausado.

## 1. Base y comportamiento real del orquestador

Agentics HEAD sigue `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, misma rama/dirty preexistente README raíz/targets.json; callagent comprometido sin diff. ADK local1.27.5, runner0.1.2; solo inspección de archivos, sin CLI/help/tests/red/DB/modelos/servicios.

`agents/callagent-orchestrator/` (C):
• `__init__.py` vacío; `agent.py:613-614` define FunctionTool(call_sub_agent) y `root_agent=None`.
• `__main__.py:36-62` define factory ASYNC por petición: authenticated discovery + skills + sub-playbooks → create_orchestrator_agent. `:65-82` crea placeholder vacío y entrega factory a run_agent. No importar/ejecutar __main__ para montar Web: incorpora runner/arranque y no exporta el root operativo.
• `agent.py:781-922`: create_orchestrator_agent es SYNC y devuelve LlmAgent(name=CallAgentOrchestrator), LiteLlm nuevo, tool call_sub_agent + read_artifact; skills/sub-playbooks son opcionales.
• `agent.py:44-190`: discovery ACTUAL es REST API autenticada/cacheada por usuario, no K8s directo. El README aún describe K8s/RemoteA2aAgent; esa parte no corresponde al código actual. La delegación real usa JSONRPC y polling propio, no una colección de RemoteA2aAgent tools.

## 2. Bloqueo concreto de imports/dependencias antes de arrancar

C/agent.py:35 importa **soarplus_runner.artifact_tools.read_artifact_tool** incondicionalmente; C/__main__.py:4 importa artifact_registry. Esos dos archivos NO existen en:
• C/.venv/lib/python3.12/site-packages/soarplus_runner;
• /tmp/sre-system-dev-venv/lib/python3.12/site-packages/soarplus_runner;
• `/root/soarplus-runner/src/soarplus_runner` leído (HEAD dbd0a4b…).

Por tanto no puedo declarar que el agent.py de este HEAD sea importable con esos entornos. No arreglarlo con un stub/sys.modules fake ni copiando una tool vacía: ocultaría una incompatibilidad. Necesitamos localizar/aprobar la revisión/wheel runner que provea artifact_tools y revisar sus imports; puede ser distinta de la instalada en el pod remoto.

Respecto a patches: `soarplus_runner.__init__` de los entornos inspeccionados exporta resilience/concurrency, NO importa runner.py. monitor.py importa librerías OTEL y registra basicConfig, pero su instrumentación se activa al llamar instrument; C/agent.py solo lo hace con DEBUG_PHOENIX=true. **artifact_tools no se puede seguir porque falta**, así que no afirmar “sin __main__ seguro que no importa runner”. Hay que revisar su revisión compatible; si importa runner.py y aplica patches globales, local Web queda bloqueado bajo la condición de aislamiento hasta decidir solución legítima.

Pyproject C:20-22 solo declara httpx0.28.1. En C/.venv sí existen SDK/skills/SkillToolset, browser/index.html, adk entrypoint, httpx, OpenInference y rouge-score. Pero el extra ADK[eval] declara también pandas/tabulate/gepa (METADATA:80-85); no encontré esos paquetes/.dist-info en ninguno de los dos venvs inspeccionados. Es una instalación parcial por fuente/metadata, no certificación de runtime. Para chat Web y para los jueces posteriores pueden hacer falta subconjuntos distintos; faltan preflight de imports offline/red bloqueada y compatibilidad. Ningún install/upgrade autorizado.

## 3. Harness mínimo propuesto: un root visible y catálogo congelado de laboratorio

Para UNA invocación, no es necesario reproducir la factory de producción completa. Propuesta más pequeña:
1) Paquete privado snake_case `callagent_lab`, con __init__.py que importa explícitamente `.agent`; agent.py exporta root_agent y App(name=callagent_lab).
2) Tras resolver dependencias, importar SOLO C.agent, nunca C.__main__/runner.py.
3) Crear root mediante `create_orchestrator_agent` con **catálogo no sensible de UN subagente DEV permitido**, previamente validado contra discovery autenticado; skills=[], sub_playbooks vacíos, playbook_id=None, sin attachments. No catálogo global, no admin, no playbook real.
4) Estado Web solo funcional/no secreto. Credenciales del proveedor y del API se suministran por mecanismo runtime del operador, no por campos UI/EvalSet ni archivos .env versionados.
5) Gate per-instance de herramientas: solo call_sub_agent al nombre exacto aprobado y una delegación; bloquear read_artifact y cualquier otra acción de herramientas del factory en este lab. Mostrarlo como variante restringida, no producción idéntica. La lista del prompt NO es enforcement: `_invoke_sub_agent:330-367` vuelve a descubrir todos los agentes accesibles al usuario.

Así Web ve el LlmAgent auténtico y sus FunctionCalls locales. Catálogo congelado evita discovery async al importar; el helper original seguirá comprobando disponibilidad del hijo al ejecutar la tool. La validación autenticada previa del catálogo es una acción futura con permiso, no realizada hoy.

Si se requiere factory dinámica por cada request, AgentLoader Web NO await-ea una factory/coroutine: necesita BaseAgent/App concreto. Alternativa viable: root BaseAgent controlador async que en `_run_async_impl` haga discovery con credenciales runtime, filtre catálogo y llame a create_orchestrator_agent, delegando su `run_async(ctx)` (BaseAgent.run_async soporta el contexto padre, SDK agents/base_agent.py:274-304). Es más código y la topología dinámica puede no aparecer en el grafo estático del root, aunque sí haya Events. Para este laboratorio de una ejecución prefiero catálogo congelado y root LlmAgent real; no asyncio.run en import ni mutar una instancia global desde requests concurrentes.

## 4. Puente de credenciales sin ensuciar la sesión: necesario y con prueba bloqueante

El código original NO se satisface con “poner OPENAI_API_KEY en el shell”:
• discovery busca user_litellm_key/llm_api_key/api_token en el dict recibido (`:56-84`);
• `_invoke_sub_agent` toma ToolContext.state y llama discovery(state.to_dict()) (`:273,334`);
• añade conversation_history y serializa state completo en session/extensions del mensaje A2A (`:373-409`).

No introducir esas credenciales en `ctx.session.state` original. SDK State.__setitem__/update actualiza valor+delta; después la SessionService puede persistirlo. Ni el prefijo temp es una licencia para exponer secretos a traces/export.

Seam propuesto para revisar, no implementación: **wrapper de FunctionTool por instancia** con misma declaración/nombre call_sub_agent. Antes de llamar la función ORIGINAL:
• comprueba allowlist, URL DEV verificada y presupuesto de delegaciones;
• crea Session/InvocationContext/ToolContext privados para ESA tool con copia profunda allowlisted del estado funcional + credencial runtime mínima; la credencial vive solo en la clausura/proveedor en memoria y la copia efímera;
• ejecuta la función original con ese ToolContext privado, sin cambiar el código del helper ni self.tools global de otras invocaciones;
• no propaga al estado Web las claves/deltas privados; solo resultado público saneado y, si se necesita, cambios funcionales explícitamente permitidos. En el lab de una delegación puede no copiarse estado auxiliar de vuelta;
• sanea excepciones/resultados/metadata antes de que el FunctionResponse llegue al Runner y a SQLite. Ningún objeto de contexto/clausura/credenciales se serializa.

Esto es técnicamente coherente con SDK Context: `agents/context.py:45-72` crea State(value=invocation_context.session.state,delta=event_actions.state_delta); usar COPIA y EventActions propios evita escribir secretos en la sesión original. Pero **no lo daría por seguro sin pruebas canario offline** de session state/events/prompts/logs/EvalSet/SQLite. Hay logs del helper con sufijos de clave/cache y error previews, además de respuestas de hijos potencialmente sensibles. No basta limpiar un fichero después. Si no puede demostrarse la separación sin importar patches globales o reescribir tools, BLOCKED; no arrancar con secretos pegados en UI como atajo.

El hijo remoto seguirá recibiendo el estado/credencial mínimo por el contrato A2A existente y su runner deberá autorizar la llamada. Esto no replica el permiso/guardrail/cascada del ORQUESTADOR raíz, que en la opción local se omite; no es bypass de los controles del hijo.

## 5. Qué no reproduce el root local y qué garantiza “una vez”

En producción el runner aplica factory, permission check, configuración de modelo/instruction de API, current_date/idioma/context hydration, S3/attachments, guardrails, usage rollup y parent/context headers. Web local NO lo hace por cargar create_orchestrator_agent. El factory usa MODEL/THINKING_LEVEL del proceso (`C/agent.py:903-908`), no la cascada de usuario. Para primer lab fijar modelo explícito aprobado y documentar esta diferencia; no reproducir todo el runner. Skills/sub-playbooks/archivos quedan fuera a propósito.

Los hijos siguen A2A real y su runner, pero sin importar runner raíz no se aplican sus patches de httpx/ToolContext: no asumir propagación automática de headers/parent_id. Conservar IDs locales/remotos como mapping, no inventar una relación padre si no se envió por el contrato.

**Límite importante:** un gate de una llamada a call_sub_agent no asegura un solo POST remoto. El helper actual prueba métodos/endpoints y reintenta tras timeouts (`:414-499`); si el servidor aceptó una llamada pero se perdió la respuesta, podría repetirse. Y el polling no tiene deadline total propio. Para exigir literalmente un único side-effect remoto se necesita resolver ese seam de transporte/inyección o aceptar expresamente este riesgo con subagente inocuo de lectura y presupuesto; no prometer exactly-once con el helper intacto. Un wrapper con deadline limita tiempo local, no garantiza cancelar al hijo ni recuperar costes tras aceptación.

L1 remoto208 evita construir/local-auth factory del root y conserva la cascada real, pero necesita el mapper terminal/auth/polling allí descrito y **no expone call_sub_agent interno a Web**. Es opción si el usuario acepta observar solo respuesta externa; no sustituir silenciosamente el objetivo de trayectoria local.

## 6. Archivos y comando EXACTO propuesto — condicional, NO ejecutado

Staging por operador, fuera de repos, privado0700; archivos0600:
`/tmp/soarplus-adk-lab-696/agents/callagent_lab/{__init__.py,agent.py,approved_catalog.json}` (catálogo sin secretos).
Sesión/artifacts Web por defecto bajo ese paquete `.adk/`; evalsets/resultados locales bajo el root privado que usen sus managers. Ningún secreto/mapping sensible en el catálogo, sesión, EvalSet o Git. Limitar UI/builder a ese root de laboratorio y un solo operador; no servir el repo.

Después de aprobar/crear el harness y disponer de VENV_COMPATIBLE, la sintaxis confirmada del SDK es:

```bash
ADK_DISABLE_LOAD_DOTENV=1 DEBUG_PHOENIX=False \
  <VENV_COMPATIBLE>/bin/adk web \
  --host 127.0.0.1 --port 8002 --no-reload --log_level WARNING \
  /tmp/soarplus-adk-lab-696/agents
```

Flags confirmados en cli_tools_click.py:1304-1421,1425-1525. reload_agents y a2a quedan omitidos/off por defecto. Puerto8002 es propuesto, NO se comprobó libre. `<VENV_COMPATIBLE>` no puede sustituirse honestamente hoy por C/.venv hasta cerrar artifact_tools/extra deps. Credenciales no aparecen en el comando; suministro runtime seguro debe quedar definido aparte. El source basicConfig(INFO) puede interactuar con log-level del proceso: debe verificarse que no haya contenido sensible en logs antes de un piloto.

En Web: seleccionar callagent_lab, crear sesión no secreta, mandar UNA query aprobada sin fichero ni acción, observar la delegación/resultado y guardar sesión. No pulsar RunEval. Exportar/convertir la sesión a observed actuals; Add-session crea conversación de referencia para futuras inferencias, NO un golden automáticamente correcto. Puntuar después con `evaluate_invocations` directo o LocalEvalService.evaluate sobre inferences ya existentes, sin otro target call. `adk eval`/Web RunEval volverían a inferir.

## 7. Qué necesitamos exactamente antes de arrancar

1) Revisión/entorno runner compatible que contenga artifact_tools; inspeccionar su cadena de imports. No instalar/copiar/shimear nada sin autorización.
2) Aprobar el pequeño harness y puente ToolContext privado con límites/allowlist, más validación offline de no fuga/no mutación; actualmente no existe.
3) Elegir modelo del root, identidad DEV de mínimo privilegio y un único hijo DEV realmente read-only; proporcionar ruta de credenciales runtime sin UI/SQLite. Sin sesión/usuarios de producción.
4) Query/entidad inocua concreta, límites de llamadas LLM/delegaciones/tokens/deadline/coste y decisión sobre posibles reintentos del transporte original. No invento esos valores ni el target hijo.
5) Permiso independiente para configurar/arrancar Web y acceso privado; luego permiso para la única ejecución y sus llamadas A2A/modelos. No están concedidos por esta ASK.

**Recomendación:** devolver al usuario el comando como paso FINAL del laboratorio, no como solución ya lista. Con el código/venvs observados, primero resolver compatibilidad y credenciales. Si pide cero adaptación local, solo queda L1 remoto con visibilidad externa y sus límites, no prometer trayectoria interna.
