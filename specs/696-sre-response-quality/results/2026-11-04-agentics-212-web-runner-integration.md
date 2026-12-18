# Agentics — sustitución/adaptación Runner Web vs runtime SOAR

Read-only response received/preserved below. No code/import/model/network/DB/service operations or new approvals. CR-013 paused. Source findings do not certify prototype compatibility; runner installed revision not mapped to checkout. Local note uncommitted.

[ANSWER id=696-agentics-212]
mode: ANALYZE

## Decisión

**No es una sustitución directa de una clase por otra: nuestro runner YA utiliza `google.adk.runners.Runner`.** Lo propio SOAR es una capa adicional —AdkAgentExecutor + HTTP/A2A, permisos, factory/config por usuario, guards, tasks/estado/artefactos/usage— que Web no invoca al construir su Runner.

Hay un seam práctico para adaptar SOLO EL CHAT Web sin modificar SDK: subclase local de AdkWebServer y override de `_create_runner` (privado, versionado). Pero una façade no conserva el envelope SOAR por cumplir `run_async`: debe delegar realmente en la ejecución SOAR y devolver sus Events. **Además, cambiar ese Runner de chat NO cambia el Runner que utiliza Web RunEval.** No venderlo como arreglo único de chat+eval histórico.

Para el objetivo exacto “UI Web + ejecución SOAR real + eventos internos nativos”, recomiendo **mantener ADK core y exponer una entrada async/event-stream mínima de la ejecución compartida SOAR**, consumida por A2A y por un adaptador Web fino. No un Runner/framework nuevo. Es un refactor pequeño de frontera, pero real, del shared runner; no se puede prometer un drop-in de una línea. Para scoring histórico siguen bastando Events→conversor→evaluate-only de211, sin reemplazar Runner alguno.

## Base revalidada

Agentics HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, mismo dirty preexistente. Runner checkout dbd0a4b… no equivale automáticamente al instalado. Fuente instalada actual en `/tmp/sre-system-dev-venv/...`: runner0.1.2 SHA256 `80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5`; ADK1.27.5, adk_web_server.py hashc4c81393… como211. No imports/tests/red/DB/modelos/servicios/escrituras. CR-013 sigue pausado.

P = `/tmp/sre-system-dev-venv/lib/python3.12/site-packages/`.

## 1. Qué es inyectable y qué no

| Punto | Fuente | Situación real |
|---|---|---|
| Agent/App local | google/adk/cli/utils/agent_loader.py:66-164 | Contrato normal: BaseAgent/App, NO nuestro AdkAgentExecutor ni factory async por usuario |
| loader + services + plugins | google/adk/cli/fast_api.py:75-205 | get_fast_api_app admite agent_loader, URIs/services y extra_plugins; sirve para compartir IMPLEMENTACIONES, no ejecutar automáticamente el envelope SOAR |
| constructor AdkWebServer | cli/adk_web_server.py:638-671 | Recibe loader, session/artifact/memory/credential services y managers; NO runner_factory ni eval_service_factory |
| `_create_runner(App)` | :713-722 | Seam de una subclase local; devuelve SDK Runner con servicios comunes. PRIVADO: pruebas/compatibilidad fijadas a1.27.5 |
| `get_runner_async(app_name)` | :673-705 | Método accesible pero implementación/cache internos; cachea UN runner por app_name, no por usuario/sesión |
| servidor ASGI Web | get_fast_api_app del AdkWebServer | API para construir app; montarla solo cambia rutas, no reemplaza ejecución/evaluación |
| run_agent de SOAR | soarplus_runner/runner.py:2742+ | Función bloqueante `asyncio.run(main_async(...))`; NO una factory de SDK Runner o ASGI inyectable |
| AdkAgentExecutor SOAR | runner.py:750+,934+ | consume Task/RequestContext, finalmente devuelve Task; sus Events ADK están dentro del loop, no como interfaz pública de Web |
| evaluación Web Run | adk_web_server.py:1482-1530 | Construye LocalEvalService directo; NO pasa por get_runner_async ni `_create_runner` |

No hay opción CLI Web `--runner_factory` ni equivalente en el código inspeccionado. Para usar la subclase hace falta bootstrap DEV propio que instancie esa clase con servicios/loader y construya su ASGI; el convenience get_fast_api_app crea la clase SDK concreta. No editar site-packages ni monkeypatch global del símbolo Runner.

## 2. Qué exige una façade real del chat

Web no usa solo run_async. En esta versión espera:
• `.app` con name/root_agent/plugins/config para grafo e introspección (`adk_web_server.py:974-1052`);
• `.auto_create_session` y sesión consultable en el MISMO servicio que Web usa antes de SSE (`:1839-1858`);
• `run_async(user_id,session_id,new_message,state_delta,invocation_id,run_config=...)`, async generator de Events (`:1818-1870`);
• `run_live(session,live_request_queue,run_config)` para websocket (`:1995-2021`), si se anuncia soporte;
• `close()` async para cache/reload/shutdown (`cli/utils/cleanup.py:26-45`).

Nuestro executor no implementa ese contrato. Una subclase de SDK Runner o façade con duck typing puede adaptarlo técnicamente, pero no basta reenviar el texto al root_agent: eso vuelve a saltarse SOAR.

La cache por app debe guardar **servicios/adapter sin estado de usuario**, no una raíz CallAgent reconstruida con credenciales del último usuario. La factory REAL debe seguir ejecutándose por invocación con identidad autenticada, como hace SOAR (`runner.py:1181-1198`), y crear su agente/modelo fresco. El grafo/app descriptor Web no puede publicar como global el prompt/catálogo privado de la última petición. No confiar en `req.user_id` de Web como autenticación; sus handlers no aportan automáticamente CAS/RBAC.

Los IDs/namespaces de sesión Web y Task/context SOAR necesitan mapping explícito. Reusar sin más MongoSessionService de producción es peligroso: el get_session SOAR puede reclamar app_name/escribir, y Web tiene update/delete/state endpoints. La vista que alimenta la UI debe exponer solo contenido autorizado, no session.state/auth ni información de otros agentes/usuarios.

## 3. Qué refactor mínimo en SOAR haría útil ese seam

La ejecución ya está concentrada en `AdkAgentExecutor._execute_adk_logic`. Usa el SDK Runner en `runner.py:1570-1576` y produce Events en `:1800+`; después transforma/persiste Task. No hace falta copiar su lógica al Web.

Mínimo razonable, a aprobar por owner runner:
1) Separar la **entrada de ejecución async** del arranque `main_async/run_agent`. Recibir explícitamente contexto/identidad autorizada, services y factory; no ejecutar un servidor para obtenerla.
2) Exponer los Events nativos que ya produce mediante iterador/callback de observación antes de reducirlos a Task.history, conservando el cierre Task final, fallos y guards. La persistencia nativa sigue en el runtime SOAR, UNA vez.
3) A2A continúa llamando a esa misma ejecución; Web la usa mediante `_create_runner`→adapter que traduce sus parámetros y transmite esos mismos Events. No ejecutar otro SDK Runner alrededor que vuelva a persistir o generar la respuesta.
4) Aislar/revisar activaciones globales del módulo runner para que el bootstrap Web no herede efectos implícitos no deseados. Existen patches de ToolContext/httpx/Mongo/ADK; su compatibilidad con la fuente SDK exacta no se deduce de comentarios ni de la versión0.1.2.

Eso preserva realmente permission check, factory por usuario, config/model cascade, guards, identidad/contexto, tasks, eventstore, inventario/artifacts y usage. Compartir solo servicios/plugins en el SDK Runner Web **no** aplica esos pasos: hoy están en el cuerpo SOAR del executor, no todos son plugins públicos.

La façade debe dejar que SOAR persista sus Events; si además Web/core los vuelve a appendar al mismo store se duplican. Y no debe fingir soporte live/audio/reanudar si el runtime solo implementa texto/A2A. Para DEV puede limitarse explícitamente a chat de texto, pero no representar ese límite como reemplazo íntegro de Runner.

## 4. La trampa decisiva de las evaluaciones Web

`adk_web_server.py:1503-1528` hace:
LocalEvalService(root_agent=loader-root,services) → `_collect_inferences` → `_collect_eval_results`.

`LocalEvalService._perform_inference_single_eval_item:467-503` llama a EvaluationGenerator, que en `evaluation_generator.py:238-246` crea **OTRO SDK Runner** con request-interceptor/retry plugins propios. No consulta runner_dict ni la façade de chat. Extra plugins/App del chat tampoco se trasladan automáticamente: Web extrae el root antes de construir ese servicio.

Por tanto:
• cambiar `_create_runner` solo arreglaría el chat;
• mantener el mismo loader/services puede alinear datos, pero NO hace que ese nuevo SDK Runner ejecute el envelope SOAR;
• si root es un puente A2A, RunEval vuelve a invocar al remoto por ese puente —conserva la ruta remota pero es NUEVA ejecución, no evaluar actuals históricos—;
• no hay factory pública de evaluaciones Web para cambiar esa semántica con una bandera.

Para evaluate-only usar los evaluadores directos o LocalEvalService.evaluate con InferenceResult existente, como211. Si se quiere disparar eso **desde la misma UI stock**, hace falta un endpoint/acción de integración explícita; no cambiar silenciosamente el significado de RunEval a “no inferir”. El RunEval está implementado como closure dentro del constructor ASGI, no como método de subclase simple; reemplazar rutas internas sería acoplamiento adicional. No recomendaría empezar por ese parche.

## 5. ¿No es más pequeño el puente BaseAgent A2A de208?

**Sí, es más pequeño para reutilizar la UI sin tocar ejecución SOAR:** Web mantiene su SDK Runner; root puente llama al servidor A2A real y conserva allí auth/factory/guards/estado. Además evita reconstruir localmente las tools del orquestador. Necesita las adaptaciones concretas208 de estado seguro/terminal/status.message; no una conexión stock ciega.

**Pero no satisface toda la petición si exige Events internos del servidor en Web.** El A2A SOAR actual devuelve Task/mensajes/artifacts; las tools nativas están en su eventstore y Task.extensions, no necesariamente en las partes A2A convertibles. El puente registra una ejecución externa, no el call_sub_agent interno. Para obtener también esos Events habría que añadir una fuente autorizada de Events nativos o ampliar contrato remoto; no inventarlos desde el final ni adjuntar todo state/history.

No escogería una Runner façade amplia para ganar solo lo que ya da A2A. La façade se justifica únicamente si se va a compartir de verdad la entrada de runtime/eventstream y la fuente de sesiones autorizada.

## Recomendación única para el objetivo completo

**No sustituir ADK core. Adaptar el runtime SOAR existente para exponer su ejecución/eventstream, y usar una subclase Web DEV estrecha para el chat; evaluar actuals nativos por la ruta SDK evaluate-only separada.** Es la opción directa que conserva los controles reales Y permite la fuente nativa de eventos sin inventar otra inferencia.

Esto exige owner/aprobación en soarplus-runner, adapter/bootstrap Agentics y pruebas de identidad/factory por usuario, persistencia única, cancel/close/guards y filtrado de sesión. El paquete instalado actual no basta como lugar de edición; debe fijarse fuente/revisión. No requiere reescribir SDK, agentes individuales ni crear otro motor de eval. Tampoco es “montar ASGI bajo /web” ni llamar run_agent desde Web.

Si el usuario reduce el objetivo a laboratorio de UI con respuesta externa, entonces el puente208 es menor y evita ese refactor. Para **scoring histórico solo**, ni puente ni façade son necesarios:211 ya tiene el seam correcto Events→Invocation→evaluate_invocations→v4.

No se ha cambiado ningún archivo/servicio ni reabierto CR-013.
