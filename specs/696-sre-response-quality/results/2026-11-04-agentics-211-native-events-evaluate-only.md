# Agentics — Session/Event nativos + SDK evaluate-only como integración mínima

Read-only response received/preserved below. Source-based feasibility, NOT a real DocumentDB sample test or completed integration. No code/model/DB/network/runtime changes by worker. CR-013 remains paused. User-regenerated environment differs from old pin096; source hash recorded, commit unknown. Local orchestration note uncommitted.

[ANSWER id=696-agentics-211]
mode: ANALYZE

## Respuesta decisiva

**Sí: usar los Session/Event ADK nativos ya persistidos es la ruta más pequeña y más fiel para este objetivo.** El usuario tiene razón: para evaluar al padre necesitamos SUS llamadas `call_sub_agent`/skills/tools y SUS resultados, no reconstruir todo el workflow ni volver a ejecutar hijos. Debemos priorizar esa fuente y el conversor SDK; Task.extensions puede quedar como compatibilidad/fallback histórico, no como paso obligatorio cuando hay eventos nativos atribuibles.

La integración mínima es: **seleccionar una invocación real → leer su proyección segura de Events → conversor SDK → evaluadores SDK evaluate-only → writer v4 existente → API/UI propia**. No requiere levantar el agente ni montar ADK Web. Hay dos gaps reales pequeños que el SDK no fabrica: vínculo task↔invocation inequívoco y AppDetails histórico (instrucciones/declaraciones). Se pueden añadir centralmente en el runner, no en cada agent.py, si faltan.

## Base actual tras regeneración

Agentics HEAD sigue `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, misma rama/dirty preexistente. Runner checkout sigue dbd0a4b… con build/ untracked. **El instalado ha cambiado desde210:** ambos venvs inspeccionados ahora contienen artifact_tools y mismo runner.py SHA256 `80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5`. METADATA continúa0.1.2 y no proporciona commit VCS; no atribuyo esa fuente al checkoutdbd0 ni al antiguo pin096. ADK sigue1.27.5; conversor/request-interceptor SDK tienen el mismo hash en ambos venvs.

Fuente citada abajo: P=`/tmp/sre-system-dev-venv/lib/python3.12/site-packages/`. No imports/tests/modelos/DB/red/servicios/escrituras. Lo siguiente acredita comportamiento del productor instalado por fuente, **no el contenido/completitud de una sesión real en DocumentDB**, que no he leído.

## 1. Qué datos nativos produce y persiste el runner REAL

`P/soarplus_runner/runner.py:482-538` sustituye MongoSessionService.append_event:
• serializa el Event ADK con `model_dump(exclude_none=True)`;
• mantiene session.events en memoria;
• hace `$push` de ese Event en **adk_sessions.sessions.events**, por session.id, e incrementa _version;
• conserva author, invocation_id, id/timestamp, content.parts con FunctionCall/FunctionResponse/args/response, flags/usage/custom_metadata y actions que hubiera en el Event.

No hay que reconstruir esos pares usando “última tool por autor”: los IDs nativos están en los Events. El Task writer genera otros IDs/historial narrativo al traducir el stream (`runner.py:1800-1855+`), y esa es precisamente la capa evitable.

El SDK añade el mensaje user al Session/Event con el MISMO invocation_id antes de ejecutar el agente (`P/google/adk/runners.py:975-1000`). No se yield-ea al caller como modelo, pero sí pasa por append_event y queda persistido. Calls/responses del root pasan por el mismo Runner/SessionService; en modo texto se conservan eventos no parciales (`runners.py:850-910`).

**Dos precauciones de origen:**
1) El patch cambia TODAS las claves Mongo con puntos/$ a otras claves (`runner.py:489-505`), incluso dentro de argumentos/resultados. Por tanto el documento persistido no siempre es byte-idéntico al Event original; declarar esa transformación, no llamarlo raw intacto.
2) El formato actual es events embebidos en sessions. El MongoSessionService base de adk_extra_services lee otra colección `adk_sessions.events` con campo raw (`.../mongo_session_service.py:21-95`); usar ese servicio sin nuestros patches puede recuperar otro formato/incompleto.

### Sesión compartida ≠ una ejecución del root

Runner usa contextId como session_id, user_id=session_id, upsert por id; app_name cambia al agente actual (`runner.py:1375-1421`). `_cross_agent_get_session:553-600` puede buscar por id y **escribir app_name al reclamar la sesión**. No usar ese método como lector read-only para evaluación.

Para ejecutar, hace deepcopy de la sesión y filtra historial según a2a_history_mode none/last_turn/full/autor (`:1439-1544`), pero sigue haciendo append al documento compartido. El array almacenado puede intercalar root y distintos hijos/turnos. app_name es propietario mutable, NO identidad histórica suficiente del root.

Cada llamada Runner.run_async obtiene su invocation_id; raíz y llamadas A2A hijas normalmente tienen IDs distintos aunque compartan contexto. Agrupar por invocation_id preservando orden relativo del array resuelve gran parte del problema; no convertir todos los events de contextId en una sola Invocation ni filtrar solo por nombre de agente.

Los Events incluyen campos sensibles que no hacen falta al juez: actions.state_delta/auth, thought parts/signatures y payloads funcionales con posibles credenciales/PII. La lectura mínima debe proyectar identidad/contenido público/flags necesarios, no Session.state ni acciones auth. No importar el runner ni llamar get_session para leerlos: lector pequeño de documento ya autorizado + Event.model_validate sobre vista segura. Mantener el control de acceso de API al task/context; no usar native sessions como bypass de owner.

## 2. El conversor SDK YA hace la representación que buscamos

`P/google/adk/cli/utils/evals.py:42-53` convierte Session.events llamando a `EvaluationGenerator.convert_events_to_eval_invocations`.

La implementación (`evaluation/evaluation_generator.py:271-330,366-380`):
• agrupa por invocation_id;
• conserva user_content del Event user y timestamp;
• usa la final Content identificada por Event.is_final_response;
• conserva Events intermedios como InvocationEvent(author=e.author,content=e.content), con calls/responses/text, sin rehacer IDs ni aplastarlos a “tool_result”;
• permite inyectar `app_details_per_invocation`.

Para CallAgent, si la invocación terminó y el productor la retuvo, esos eventos tienen **call_sub_agent(agent_name,user_query) y FunctionResponse con resultado/error del hijo**, así como load_skill/load_skill_resource/read_artifact u otras tools que realmente usó. Es evidencia suficiente de lo que el PADRE recibió/decidió; los eventos internos del hijo no son necesarios para juzgar esa tarea. Cada hijo puede convertirse/evaluarse por separado con su propio invocation_id.

Esto es más fiel que nuestro `adk_scoring.build_invocation_events`, que hoy fabrica eventos sintéticos call+response, cambia autores al target y usa orden de llamadas. Se puede evitar esa traducción cuando la fuente nativa está disponible.

**Lo que no hace el conversor:** no verifica que la traza esté completa, no determina a qué A2A task pertenece un invocation_id, no arregla claves alteradas en persistencia y no prueba ausencia de tools. Event.is_final_response puede ser true para varios agentes de una invocation (`events/event.py:83-97`); si el grupo mezcla agentes locales, el último final gana. Debe seleccionarse el scope correcto antes y validar user/final/pares nativos, no asumir que por ser objeto SDK está exhaustivo.

Además la final ADK puede diferir del status.message A2A si el runner añade después referencias/artifacts o bloquea por guardrails. Elegir explícitamente “respuesta ADK del agente” frente a “entrega final A2A” y conservar procedencia; no sustituir una por otra silenciosamente.

## 3. AppDetails/instrucciones: el wrapper de sesión NO los reconstruye

`convert_session_to_eval_invocations(session)` pasa solo events, así que AppDetails queda None salvo que otra capa lo adjunte.

En la ruta normal de generación de evaluaciones, ADK crea `_RequestIntercepterPlugin`, captura requests y luego hace `_get_app_details_by_invocation_id(events,plugin)` (`evaluation_generator.py:232-267,333-363`). AppDetails toma por autor el system_instruction efectivo y config.tools observados en la request.

Ese plugin es **privado/interno** y su docstring desaconseja depender de él (`request_intercepter_plugin.py:33-53`). Su caché de LlmRequest es SOLO memoria; guarda en metadata un request-key, no el request completo durable (`:56-92`). Encontrar ese key después no recupera mágicamente instrucciones/declaraciones.

El runner instalado que construye `Runner(...)` (`runner.py:1570-1576`) NO registra ese plugin ni uno equivalente de AppDetails; no encontré captura durable de LlmRequest/instrucciones/declaraciones en su código. Los Events persisten lo que reciban, pero no se debe asumir que ya contienen los prompts efectivos.

Para datos antiguos: si no se guardaron, AppDetails histórico es unknown. No cargar create_orchestrator_agent de HOY para fingir su prompt histórico. Pueden evaluarse propiedades observables/grounding con su limitación, pero no certificar cumplimiento de instrucciones no capturadas; tampoco dejar que “sin AppDetails” se interprete falsamente como “agente no tiene herramientas”. 696 ya tiene metadata de inventario desconocido para esa guarda.

## 4. Evaluar esos actuals SIN ejecutar el target: dos rutas SDK válidas

### La más pequeña para las dos métricas actuales

Usar directamente los evaluadores nativos ya conectados por696:
`evaluator.evaluate_invocations(actual_invocations,expected_invocations=None)`.

Quality/rúbricas y hallucinations aceptan expected=None. Se mantienen los perfiles/criterios/políticas/parser propios ya aprobados, pero la **entrada** procede ahora del conversor SDK. No construir EvalSet solo por obligación ficticia: los evaluadores directos no lo requieren. Esto devuelve EvaluationResult nativo sin cargar root_agent ni servicio de sesiones ni herramientas del target.

### LocalEvalService.evaluate cuando se quiera el contenedor estándar de EvalCaseResult

Sí es evaluate-only: `P/google/adk/evaluation/local_eval_service.py:192-227` consume `EvaluateRequest(inference_results=...)`; no llama perform_inference. `InferenceResult.inferences` ya contiene las Invocations reales (`base_eval_service.py:122-151`).

Pero NO es una función totalmente libre de otros contratos:
• requiere EvalCase existente en eval_sets_manager (`local_eval_service.py:240-259`);
• comprueba longitud contra conversation y copia rúbricas de referencia (`:271-303`);
• usa conversation como expected, por lo que copiar ahí los actuals y compararlos contra sí mismos sería autogold, no corrección;
• al terminar consulta `self._session_service.get_session` para session_details (`:319-333`) y puede guardar resultados stock si se configuró results_manager (`:218-225`). Debe suministrarse servicio in-memory/read-only controlado y evitar ese store paralelo si persistimos v4.

Para696 actual no hace falta ese contenedor extra: direct evaluators+writer existente es menor y sigue siendo SDK nativo. Si se necesitan métricas con referencia (trajectory/final match), crear expected curado por separado; la captura real sigue siendo actual. Una sesión observada no es golden por convertirse a EvalCase.

No usar perform_inference/Web RunEval/AgentEvaluator.evaluate para el objetivo de producción: esas rutas pueden volver a llamar al agente. El front no necesita arrancar Web para usar evaluate-only.

## 5. Cambios mínimos si los datos reales confirman los gaps

**Reutilizable YA:** Session/Event/Invocation/InvocationEvents/AppDetails/SDK converter y evaluadores; perfiles y políticas existentes696; tracking y writer AgentEvalResult v4; controles Quality API. Mantener el store canónico, no crear otro motor/almacén de scores.

**Falta verificar en una muestra real autorizada:** grupo nativo exacto, IDs/orden, user/final completos, presencia de calls/results root, clave de task↔invocation, y AppDetails. No he leído DB ni afirmo que estén completos porque el productor tenga ese código.

**Productor pequeño central si faltan esos dos vínculos:**
1) Stamp de task/context/target en metadata segura de eventos por el API oficial **RunConfig(custom_metadata=...)**, soportado en este SDK (`agents/run_config.py:321-322`, `runners.py:100-110,975-990`). El runner ya conoce task.id al llamar run_async: no requiere tocar cada agent.py. Preservar invocation_id SDK y persistir vínculo de finalización/task→invocation; resuelve atribución, incluidos taskId reutilizados, sin heurística por nombres/textos.
2) Un plugin oficial BasePlugin con before_model_callback/after_model_callback para copiar **solo system_instruction y tool declarations efectivos, por invocation+author**, a un sidecar/AppDetails seguro. Retornar None/no cambiar request ni contenido. No meter todo session.state ni un caché crudo de clientes/secretos. Puede adjuntar metadata segura a la respuesta antes de que se convierta/persista Event, siguiendo el seam del plugin SDK; el on_event general corre después de persistencia y no sirve para garantizar captura durable de ese dato en su primer append. Guardar primera versión por autor como SDK y señalar cambios posteriores, no inventar una instrucción única si varía.

Esto es un productor de contexto eval y un lector/conversor pequeño, **no un ETL universal** ni un harness nuevo del agente. Para conservar bytes funcionales de claves con puntos/$, documentar la pérdida actual; solo si el caso lo requiere, guardar una representación JSON segura de los campos afectados antes del saneado Mongo. No hace falta rediseñar todo para demostrar una primera invocación de tool estándar.

SDK/conversor no sustituye permisos, retención, selección scope, paridad de campos ni estado de falta de evidencia; esas guardas siguen siendo adaptador SOAR necesario. Los errores/huérfanos no deben recibir0 como calidad del agente.

## 6. API/UI y recomendación final pequeña

Preferir **API/UI propia sobre el pipeline SDK evaluate-only**, no montar ASGI ADK Web como backend de scoring. El API inicia/consulta evaluación por task/invocation autorizada; el worker convierte nativos y puntúa; el front muestra resultado/estado conforme a v4. Para detalle de inputs/EvaluationResult/rationales hace falta una proyección autorizada concreta: la API Quality actual no expone automáticamente todo el texto. Eso es presentación/seguridad, no reinventar inferencia/evaluación.

696 YA es nativo en motor de judges, criterios, rúbricas, scores y parsers base; es propio en extracción Task, wrapper de políticas/parsing, selección/estados/agregación y persistencia. **Eliminable en la ruta nativa:** reconstrucción de tool_records desde extensions y fabricación artificial de InvocationEvents. **Necesario:** lectura segura/atribución de la invocación, AppDetails auténtico o unknown, validación de cobertura y mapping de resultado al contrato existente. Legacy Task fallback puede quedarse para datos donde los Events nativos no existen, sin contaminar el camino nuevo.

Podemos validar representación/conversión con fixtures o un Session/Event JSON YA capturado, sin DB/LLM/target. Los artefactos locales de native-recovery inspeccionados contienen prueba/hashes/IDs, NO Session/Event.content completo; no afirmo haber probado un export real de CallAgent. Si el usuario aporta un export nativo saneado de la ejecución que ya hizo, basta para inspeccionar y preparar test de conversión; no necesita una nueva ejecución ni un laboratorio distinto para el objetivo final.

**Recomendación concreta:** mantener el evaluador696 y su writer; cambiar su fuente preferida a una invocación nativa bien atribuida y pasarla al conversor SDK, en vez de seguir perfeccionando el parser de Task.extensions. Si no hay task↔invocation/AppDetails, añadir únicamente el stamp RunConfig+plugin oficial en el runner real. Para el padre, usar sus call_sub_agent/skills/tool outputs; hijos aparte. Es la integración mínima real, sin prometer que ADK pueda recuperar contexto nunca persistido ni que Web puntúe automáticamente el tráfico.

No se ha cambiado código, abierto un CR nuevo ni reabierto CR-013.
