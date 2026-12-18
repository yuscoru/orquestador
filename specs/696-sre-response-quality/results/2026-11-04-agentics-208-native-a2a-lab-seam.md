# Agentics — seam nativo ADK/A2A para laboratorio Web

Response received and preserved below. Analysis only; no harness or Web started, no code/services/models/DB/network/test execution. CR-013 paused. Source observations are not live runtime incidents. Admiral independently read key converter/client/TaskStore/handler source paths to confirm stated static compatibility concerns. Local uncommitted record.

[ANSWER id=696-agentics-208]
mode: ANALYZE

## Veredicto: el seam A2A existe, pero RemoteA2aAgent stock NO es plug-and-play con nuestra semántica

Hay tres incompatibilidades concretas que deben resolverse en un harness DEV antes de una llamada real: **estado/credenciales no se mapean automáticamente; polling no espera el terminal; el converter stock de Tasks puede omitir nuestra respuesta final en status.message.** No hace falta LLM extra ni reescribir protocolo/runner para el laboratorio, pero sí un adaptador pequeño explícito. No se ha implementado nada; CR-013 sigue pausado y no hay target/presupuesto live autorizado.

Base: Agentics `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, misma rama/dirty preexistente README raíz/targets.json; código de callagent/SystemAgent citado sin diff. SDK local ADK1.27.5, a2a-sdk0.3.26, runner0.1.2. Fuente principal aquí: `/tmp/sre-system-dev-venv/lib/python3.12/site-packages/` (P); comparé donde importa la instalación callagent/.venv. No imports/CLI/help/tests/modelos/red/DB/servicios/escrituras. Fuente local no prueba configuración o compatibilidad del endpoint desplegado.

## 1. Metadata provider NO equivale a session.state en el mensaje

En `P/google/adk/agents/remote_a2a_agent.py:641-660`, `a2a_request_meta_provider(ctx,message)` devuelve **request_metadata**. `P/a2a/client/base_client.py:105-107` lo coloca en `MessageSendParams.metadata`. No lo convierte a `message.extensions`, a params.session ni a cabeceras.

Nuestro executor lee otra cosa: `P/soarplus_runner/runner.py:744-762` busca extensions con uri=configuration para executionMode, y `:1059-1087` busca msg.session/state o extensions.params.session/state. `ContextIdMiddleware:2483-2537` admite X-A2A-Context-Id/X-A2A-Parent-Task-Id y X-MCP-ENV-VARS/ciertas cabeceras; no hay equivalencia genérica params.metadata→session.state. Poner command/auth solo en a2a_request_meta_provider no dispara el comando ni autentica el runner por magia.

Seam nativo disponible: `P/google/adk/a2a/agent/config.py:44-78` RequestInterceptor.before_request puede modificar el A2AMessage y ParametersConfig por instancia. Puede añadir **solo** extensiones de configuración/estado no sensible expresamente admitidas, manteniendo parts/role/messageId/contextId. Para transporte/auth puede usarse cliente/factory propio + ClientCallInterceptor o http_kwargs del contexto, pero el harness debe construirlos desde su configuración segura, no aceptar http_kwargs arbitrario de la sesión UI.

`execute_before_request_interceptors` (`a2a/agent/utils.py:31-55`) crea ClientCallContext(state=ctx.session.state); ese objeto es contexto LOCAL para el transporte, no envío automático del estado. El transporte JSONRPC solo toma `context.state['http_kwargs']` (`a2a/client/transports/jsonrpc.py:110-137`) salvo interceptores propios.

**Riesgo de credenciales para laboratorio:** RemoteA2aAgent añade al Event el A2AMessage serializado completo y el Task de respuesta (`remote_a2a_agent.py:687-705`). Si ponemos secretos en message.extensions, pueden terminar en la sesión/archivos Web. after_request del interceptor corre ANTES de esa anotación, por lo que no basta para limpiarla. Además el on_event plugin general del Runner se aplica DESPUÉS del append de sesión; tampoco es remedio suficiente a posteriori.

Preferir secretos runtime en transporte/cabeceras admitidas, fuera de sesión/EvalSet y fuera del mensaje funcional registrado. Si se usa metadata sensible, sanitizar/seleccionar los Events ANTES de yield al Runner mediante un adaptador propio. Sin volcar todo state ni el objeto de cliente. No cambia permisos: el servidor debe seguir pasando `_check_agent_permission`.

## 2. Streaming, polling y terminal: qué hace realmente el cliente

SystemAgent publica `capabilities.streaming=False`, pushNotifications=True, JSONRPC/protocol0.3.0 (`agents/system-agent/agent_card.py:20,27,33-34`). Es contrato comprometido, no verificación de una card viva. RemoteA2aAgent por defecto construye ClientConfig(streaming=False,polling=False) (`remote_a2a_agent.py:220-226`); false polling significa configuration.blocking=True, NO un poll loop.

La prueba decisiva está en el SDK:
• `P/a2a/client/client.py:34-40` dice expresamente que **el caller** debe comprobar completed y hacer polling si hace falta.
• `base_client.py:87-117` deriva blocking=not polling, realiza UN transport.send_message, yield `(Task,None)` y return en ruta no streaming. No hay get_task automático.
• `RemoteA2aAgent._run_async_impl:657-705` consume ese iterador y termina cuando acaba. Si solo recibió submitted sin parts/artifacts, incluso puede no emitir contenido útil. Cambiar ClientConfig.polling=True NO añade espera terminal.

Nuestro runner tiene **otra** opción independiente: extension uri=configuration/params.executionMode. Default del executor es `A2A_DEFAULT_EXECUTION_MODE` o sync (`runner.py:727`), pero executionMode polling/async/push crea background task y devuelve submitted (`:890-902`). API lo pide explícitamente (`soarplus-api/api/controllers/control_agents.py:443-463`); el callagent nuestro también manda polling y hace GET `/api/tasks/{id}` (`agents/callagent-orchestrator/agent.py:395-409,508-552`).

No hay que afirmar que TODO nativo devuelve submitted: sin override y con default sync, el executor espera `_execute_adk_logic`. Pero **si se usa nuestro contrato polling**, Remote stock NO espera hasta final. MessageSendConfiguration.blocking del SDK no anula executionMode de la extensión. DefaultRequestHandler espera los eventos de la cola de execute, y cierra esa cola cuando execute retorna (`P/a2a/server/request_handlers/default_request_handler.py:188-197,289-362`); el background del runner no vuelve a alimentar esa misma cola. blocking=True no convierte ese background en stream terminal.

### Polling estándar vs nuestro REST

• `Client.get_task(TaskQueryParams(id=...))` es JSONRPC tasks/get; `DefaultRequestHandler.on_get_task:111-122` consulta TaskStore. No es GET `/api/tasks/{id}`.
• Nuestro endpoint adicional está en runner.py:2429-2444 y se monta bajo /api (`:2646`). Es el polling usado por callagent; no viene incorporado en RemoteA2aAgent.
• resubscribe requiere streaming cliente+servidor (`base_client.py:239-267`) y cola activa del servidor (`default_request_handler.py:508-548`); con card.streaming=False y cola execute cerrada no es sustituto de nuestro polling.
• **Bloqueador de compatibilidad adicional source-only:** el on_get_task SDK instalado llama `task_store.get(params.id, context)` (`:117`), pero los MongoTaskStore.get de AMBAS instalaciones runner solo aceptan `(self, task_id)` (Rdev task_store.py:158; antigua:128). Con ese par de implementaciones sin otro adaptador, tasks/get puede fallar por firma. No lo probé en vivo; no prometer que el polling estándar funciona solo por existir el método SDK. El GET propio del runner llama get(task_id) y evita ese mismatch. No se autoriza arreglar site-packages.

## 3. Hallazgo importante: respuesta completed en status.message puede desaparecer en Web stock

Nuestro runner persiste la final textual en `Task.status.message` (`runner.py:1973-2000`), con artifacts opcionales.

En ADK1.27.5, el converter stock `P/google/adk/a2a/converters/to_adk_event.py:228-253` toma Task.artifacts y solo añade status.message si state==input_required. **No toma status.message para completed/failed/canceled**. Sin artifacts, devuelve None.

RemoteA2aAgent v1 usa ese converter directamente (`remote_a2a_agent.py:434-441`). El campo config.a2a_task_converter solo se usa en `_handle_a2a_response_v2` (`:545-549`) cuando llega la marca ADK agent_executor_v2; no encontré ese productor en nuestro runner. Por ello configurar a2a_task_converter en A2aRemoteAgentConfig NO garantiza arreglar nuestra ruta v1. after_request tampoco rescata None: el loop salta antes si no hay Event.

Consecuencia: aun usando sync y recibiendo Task completed correcta, Web stock puede mostrar solo artifacts o ninguna respuesta, aunque nuestra final exista en status.message. **No recomendar native wrapper sin adaptación y llamar a eso prueba fallida del agente.**

## 4. Dos conectores mínimos viables para el laboratorio

### L1. Sync A2A para una ejecución corta/controlada — menor superficie

Harness root sin LLM adicional; cliente JSONRPC no streaming, interceptor per-instance que fija `executionMode='sync'` por la extensión ya soportada, contexto/command no sensibles allowlisted, credenciales fuera del mensaje.

Hace UN message/send y espera terminal. Requiere un mapper de Task propio (o subclass muy estrecha de RemoteA2aAgent para la ruta v1) que convierta **todos los parts de status.message terminal** y conserve artifacts/procedencia separados. Reutilizar helpers SDK de conversión de Message/parts, sin copiar el SDK ni fingir que status.message era artifact.

Si se recibe no-terminal inesperado, no declarar éxito ni reenviar la ejecución. Informar incompatibilidad/pendiente con taskId y política explícita de seguimiento. Timeout no significa tarea cancelada; no hacer retry automático de POST. Remote timeout default es600s (`remote_a2a_agent.py:87,129`), no SLA ni presupuesto autorizado; fijar límite de laboratorio acordado.

### L2. Contrato polling existente — para tareas largas y recuperación de conexión

Un BaseAgent local del harness usa cliente SDK para UN message/send con executionMode polling, obtiene Task ID y sigue ese MISMO ID hasta terminal por el polling acordado. JSONRPC tasks/get solo tras resolver/verificar la compatibilidad anterior. Si se elige el GET `/api/tasks/{id}` existente, declararlo como adaptador del contrato runner, no como función de Remote nativo ni nuevo protocolo improvisado. Cliente/URL/auth/timeout por instancia y allowlist de destino. Revisar la autorización del endpoint elegido: el GET directo instalado no muestra por sí mismo el control propietario del API REST; no usarlo como bypass de una política de acceso.

También es posible un ClientFactory/client wrapper per-instance que añada ese seguimiento y un mapper terminal sobre Remote; pero es más delicado: `Remote._ensure_httpx_client:203-218` puede reconstruir una ClientFactory base cuando crea su httpx, perdiendo overrides de una subclass. Si se usa factory custom, cliente y ownership tienen que configurarse explícitamente y probarse. Para un solo lab, BaseAgent + funciones SDK explícitas suele ser más simple y auditable que varios wrappers mágicos.

Estados: completed/failed/canceled/rejected son distintos; input_required/auth_required requieren acción, no polling infinito ni score0. Deadline/interrupción conserva taskId/context para consulta; cancelar servidor o reejecutar es decisión separada. No fallback probando múltiples RPC methods/endpoints como el callagent legacy: una llamada “una vez” no debe duplicar acciones.

## 5. Qué debe preservar el adaptador y qué verá realmente Web

• Mantener role=user de la solicitud y parts ordenados, messageId único y las referencias Task/context del servidor. ID de sesión e invocation_id LOCAL ADK no son el contextId ni invocation_id remoto: conservar mapping, no sobreescribirlos para que parezcan idénticos.
• Respuesta A2A role=agent se representa como Content role=model en ADK, con author del harness/target y sidecar de origen. Preservar todos los parts de la entrega terminal y metadata de artifacts sin descargar/abrir archivos por sorpresa. No concatenar indiscriminadamente status/history/artifacts como “final”.
• Polls son observaciones de una misma tarea, no nuevos turnos de usuario ni nuevas invocaciones; no registrar repetidamente la misma respuesta como múltiples actuals.
• FunctionCall/FunctionResponse visibles en Web solo son los que el contrato transporta como partes ADK/A2A convertibles. El runner guarda muchas tools en `history[].extensions` con JSON; el converter stock de Task NO las recorre. Final+artifacts no proporcionan automáticamente MCP outputs, trayectoria interna ni instrucciones reales del remoto.
• Si se desea estudiar esos internals, usar sidecar de evidencia capturada/proyección del run con su permiso, o ampliar un contrato explícito; no inventar function calls ni injertar todo history en una Invocation como si el root lo hubiese visto. Para este lab se puede aprender sesión/archivos con visibilidad externa y declarar esa limitación.

## 6. Paquete mínimo que carga tanto Web como CLI eval

Un directorio PADRE aislado `lab_agents/`, con paquete de nombre válido `our_agent_lab/`:
• `__init__.py` importa explícitamente `.agent` como módulo (y puede reexportar root/app);
• `agent.py` define `root_agent` como el adaptador BaseAgent/Remote compatible, nombre ADK identificador; opcional `app=App(name='our_agent_lab',root_agent=...)`;
• sin main que llame run_agent, sin importar soarplus_runner para lograr transporte, sin .env de producción ni secretos versionados.

Razón: Web AgentLoader busca package/app/root y luego `.agent` (`SDK/cli/utils/agent_loader.py:66-164`); CLI eval actual `_get_agent_module` carga __init__.py y `get_root_agent` usa **agent_module.agent.root_agent** (`SDK/cli/cli_eval.py:70-93`). Solo root exportado de forma informal no es contrato suficiente para ambos. La carpeta snake_case evita App.name inválido que produciría system-agent.

Compatibilidad con adk eval NO es autorización ni recomendación de ejecutarlo ahora: ese CLI genera inferencias nuevas y volvería a llamar el target. No usarlo para puntuar la sesión ya capturada bajo la regla “ejecutar una vez”.

## 7. Flujo de laboratorio correcto, separado de producción

1) Tras aprobación concreta de target/credenciales/operación/coste, UN envío manual por el harness Web; esperar terminal fiable; guardar sesión/Events/entrega y estudiar sus archivos.
2) Convertir esa sesión/captura a Invocations **actuales observadas**. Si Web Add-session genera EvalCase.conversation, ese formato se usa como referencia en futuras ejecuciones; la captura NO se convierte automáticamente en gold correcto. Mantener etiqueta observed_actual y curar expected aparte si después se necesitan comparaciones.
3) Para puntuar ESOS actuals sin otro target call, usar evaluadores `evaluate_invocations(actuals,expected=None/curated)` o `LocalEvalService.evaluate(EvaluateRequest(inference_results=...))` con resultados existentes. No `AgentEvaluator.evaluate`/Web RunEval/CLI adk eval, que pueden iniciar perform_inference.
4) Producción continúa DocumentDB→actuals→jueces→scores, sin replay. Este harness no sustituye ETL ni integra portal/online workers.

**Pendientes bloqueantes antes de implementar/lanzar:** elegir L1 sync o L2 polling y autorización del endpoint de seguimiento; definir la proyección terminal status.message+artifacts; validar SDK/runner pairing y firmas con fakes/offline; política de credenciales fuera de los Events/EvalSet; target/estado permitido/deadline/presupuesto/efectos de UNA ejecución. Ninguno está autorizado por esta ASK. No hace falta cambiar API/frontend ni SDK para preparar un harness DEV compatible; arreglar el tasks/get del runner si se elige ese camino sería otra aprobación/owner, nunca edición de site-packages.
