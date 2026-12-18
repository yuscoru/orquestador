[ANSWER id=696-agentics-224]
mode: ANALYZE

**Resultado acotado: transporte genérico SÍ; identidad/autorización original del caller NO demostrable con el contexto actual → BLOCKED para activar el flujo real prometido.** No hace falta API para transportar los nuevos selectores ni para leer profile=None. Eso NO demuestra que el proveedor pueda autorizar fuentes sin un vínculo de actor confiable. No solicito ni autorizo trabajo API/Runner.

Proveniencia: Agentics HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e; dirty sigue README.md + tools/sre-response-quality/targets.json y untracked preexistentes. API HEAD97d806a364ce16f103417c61ebe7fc26a4961000; dirty .gitignore/api/lib/agent_discovery.py/requirements.txt/tests/test_agent_registry_discovery.py + untracked, no tocados. Fuente citada API/Agentics comprometida, ninguno de los archivos de código leídos tiene diff. Runner instalado `/tmp/sre-system-dev-venv/.../soarplus_runner/runner.py` SHA25680b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5 reconfirmado; metadata conocida0.1.2/ADK1.27.5, no equivalencia con checkout/deploy. task_store.py SHA93ae317b…; artifact_registry.py SHA1606e1ac… (solo SOURCE de módulos, ningún artifact leído). Banners actuales/tasks leídos. Solo fuente/git/hash: sin imports/tests/configSDK/DB/HTTP/env/keys/proc/raw216–218/model/build/edición/borrado/ADO.

## 1. Traza actual completa de parámetros (no validación de selectores)

| Paso | Fuente / comportamiento actual |
|---|---|
| Entrada | API `api/routes/agents.py39-47`: POST `/agents/{agent_name}/invoke` pasa Request al controller, sin DTO SRE. |
| Auth real de invoke | `control_agents.py96-151` autentica cabecera Bearer/X-Api-Key y obtiene documento de usuario; `340-383` exige query y, para identidades/aliases SystemAgent, admin O capability `system_agent.sre_quality_eval` (mapping26-30). Esto autoriza EJECUTAR el comando, no leer cada fuente. |
| State | `388-408` copia propiedades base/extendidas y esenciales. **410-413 copia TODOS los campos top-level del body salvo query/api_key**, preservando listas/dicts. Por tanto `task_ids`, `eval_targets` tipados y `historical_window` llegan como claves del state; un body con `session_state:{...}` solo añade UNA clave anidada, no equivale a esos campos top-level. |
| A2A | `439-453`: Message user/TextPart(query), extension JSON `uri=configuration`, `params.executionMode=polling`, `params.session.state=session_state`. NO añade un actor autenticado separado/firmado en Message metadata. |
| Runner | instalado `runner.py848-865` extrae state al crear Task; `1102-1123` vuelve a extraerlo al ejecutar. `1126-1155` puede mezclar inbound state de cabeceras. `1284-1306` merge DB/request con prioridad request; `artifact_registry.py33,42-55` protege únicamente3 claves de inventario, NO identidad ni selectores. `runner.py1376-1420` persiste state.*, `1434-1453` carga Session; `1800-1803` llama ADK con **user_id=session_id=context_id**, no UUID del usuario autenticado. |
| Host | `S/agent.py64-79`: state=context.session.state; command=sre_quality_eval→import mismo host+bridge. `sre_usage_events.py33-36` termina en `await run_eval(session_state)`, sin otro argumento de actor. |

**Conclusión de wire:** no modificación API necesaria para transportar JSON manual nuevo a un host nuevo. No es passthrough validado/autoridad. Con el código ACTUAL legacy, `command/runner.py296-317` solo reconoce `eval_task_ids` mapping y eval_targets de STRINGS; `task_ids`/`historical_window` nuevos no son selectores implementados y pueden ignorarse, mientras targets dict se rechazan. No ofrecer esos payloads como funcionales ANTES del reemplazo del proveedor.

El nuevo host debe validar selectores/overrides antes de DB sensible/jueces. La API intacta NO garantiza HTTP422 antes de crear TaskB; un parámetro inválido puede crear B y producir error operacional posteriormente. `agent.py81-89` incluso convierte excepción del comando en Event JSON failure. Corregir promesa HTTP422, no añadirla como tarea API encubierta.

## 2. Actor confiable: bloqueo concreto, no un supuesto

**Sí disponible:** global_task_id/global_context_id (`runner.py683-689`, instalados943-944) identifican operación B/contexto. `EvalTracking.runner_identity():38-42` lee SOLO esos dos. Son correlación, NO principal/grant. app_name es servicio; ADK Session.user_id es contexto. `agent_user_id`/dueño del agente no se convierte en caller; no encontré hook de actor autenticado con ese nombre en SystemAgent/infra/runner examinados.

**State NO es autoridad:** API410-413 ocurre DESPUÉS de copiar el usuario real. Body extras pueden sobrescribir `username`, `user`, `user_id`, `is_admin`, capabilities y también campos de credencial/config del state. La comprobación de run capability anterior se hace con `user` real, pero no sella después los campos enviados al agente. Rechazar nuevos campos de actor en el host no recupera cuál de los valores ya mezclados venía del servidor; state legítimo ya contiene propiedades de identidad y no conserva su procedencia. `get_auth_headers` de S/tools.py23-43 solo construye cabeceras desde state/env; config lookup46+ no es prueba de actor original.

**Por qué leer B en Mongo no basta:**
- API `control_agents.py484-503` sí escribe al recibir respuesta `metadata.api_managed=True` y `metadata.user=user.username` desde su variable autenticada real. Es una escritura genuina del servidor.
- Pero runner `882-886` TAMBIÉN escribe **la misma metadata.user** desde `initial_state.username or user`, controlable por extras. `task_store.append_history:229-266` la persiste y `save:175-227` reescribe metadata por dot-path desde la copia de Task.
- Polling arranca background ANTES de devolver la Task (`runner.py925-933`); background vuelve a leerla (`2261-2270`) y la guarda working (`978-979`) y durante/final de ejecución. No hay barrera que garantice que la escritura API posterior ya ocurrió cuando el host empieza, ni que una copia anterior del runner no vuelva a escribir el owner.
- Así `metadata.user` puede tener origen state o API y `api_managed=True` NO certifica que el owner observado siga siendo el valor autenticado de aquella escritura. Mismo campo mutable, sin vínculo inmutable diferenciado. Esto es análisis de flujo/race de fuente, NO exploit ni estado desplegado probado.

El SDK A2A tiene `RequestContext.call_context` (`a2a/server/agent_execution/context.py146-148`) y `ServerCallContext.user` (default UnauthenticatedUser, server/context.py14-26). **El executor instalado no lo consume/propaga al ADK host**; su existencia en SDK no crea un hook utilizable en tools_sre_quality. `global_inbound_state` también viene de cabeceras (`runner.py2575-2610`), no de validación de principal.

La llamada runner `_check_agent_permission:366-427` valida acceso al AGENTE mediante una key del state y devuelve bool; no exporta identidad/capabilities/source grants ni prueba que esa key pertenezca al caller original de invoke. No usarlo como read_all. Poll API actual (`control_agents.py528-576`) sí autentica de nuevo su petición y compara owner/admin/agents.read_all, pero eso tampoco suministra al host el principal de B ni autoriza automáticamente fuentes A.

**BLOCKED preciso:** con la firma/state/contextvars/B-record ACTUALES no puedo derivar de forma demostrable el caller autenticado original ni su scope de lectura nativa. T127 y la ejecución real de T128 no pueden darse por implementables bajo «usar el mecanismo confiable existente» sin identificar uno. Falta un mecanismo de autoridad/binding aprobado, no un flag más en JSON. No se suple con owner de servicio, is_admin en state, capability de ejecutar, quality.view, owner no vacío o acceso Mongo del proceso.

No afirmo que sea imposible concebir una solución Agentics-only: revalidación/delegación de credenciales sería OTRO diseño de autoridad que requiere demostrar vínculo, permisos y límites, no ya una capacidad de este transporte. No lo introduzco en este ASK ni leo tokens/usuarios/DB. Si API/Runner y un mecanismo alternativo aprobado quedan fuera, corresponde **fail closed antes de fuentes/jueces**, no declarar resuelto el flujo real ni reabrir tareas API por nuestra cuenta.

## 3. Cliente existente SIN CAMBIOS: compatibilidad real y opción mínima

`API/scripts/sre_response_quality/run_eval.py` queda INTACTO:

| Llamada actual | Resultado/límite con nuevo contrato |
|---|---|
| Generic POST manual top-level task_ids O typed eval_targets+historical_window | Wire actual puede entregarlo; nuevo host validaría, pero sigue bloqueo de actor. No es una capacidad nueva del CLI. |
| CLI `--task-id B` | Sigue siendo resume/poll; no vuelve a invoke/jueces (`run_eval.py36-59,66-74`). Recupera operación existente si API/payload la permiten. No reutilizar como Task fuente. |
| CLI sin --target | Solo manda command+trigger=scheduled (`41-43`). Sin manifiesto ni selección explícita NO puede significar ALL: debe producir error seguro/cero jueces. No inventar descubrimiento global. |
| CLI --target nombres | Manda strings+scheduled, SIN type/periodo/N. Normalizar nombres→sujetos tipados puede hacerse SOLO en proveedor si resolución autorizada inequívoca. Eso por sí solo NO aporta ventana/N. Para conservar esta llamada habría que aprobar/documentar la compatibilidad scheduled-delta backend: corte común, cursor de scope/tipo verificado, start y N operativos explícitos; el mismo selector nativo. No rescatar cursor target-only ambiguo ni inventar scope/defaults en silencio. Sin esa decisión, falta selección y se rechaza; no prometer que CLI sigue lanzando todo. |
| CLI ante mezcla/parcial | `result_from_task:22-25` levanta error si error_targets antes de mostrar válidos. `30-33` serializa solo target/status/n/eval_run_id/persisted/checkpoint, **pierde target_type**. No tiene source flags/window flags. No puede prometerse mostrar éxitos antes de exit parcial ni desambiguar homónimos sin cambiar el CLI (diferido). Generic poll conserva el JSON completo del proveedor. |

Compatibilidad proveedor-only admisible: preservar comando/envelope/poll y adaptar refs de nombres inequívocos, sin perfiles/manifiesto/engine; documentar error seguro cuando falta selección/actor. La alternativa delta anterior necesita decisión visible de semántica, no otro lanzador ni condición especial que conceda autoridad por `trigger=scheduled`. No falsear error_targets para engañar al serializer y no renombrar target a `type/name` para compensar su campo perdido.

## 4. profile=None / Quality: no tarea API necesaria

Confirmación de107/108: el problema obligatorio está en el modelo ESCRITOR Agentics, que se ajusta nullable directamente. API ya admite perfil nulo en evaluator/targets/history (p.ej. models.py346,422); lectura v4/dos métricas/colección continúa. Ningún cambio API-code/DTO/Quality es necesario solamente para persistir/leer el nuevo null. Filtros de perfil aplicado conservan significado: nuevo null no equivale a orchestrator. T133/T134 permanecen diferidos, no exigirlos para este ajuste ni reauditar aquí toda Quality.

## 5. Correcciones mínimas de tareas/contratos (no ejecución)

1. Mantener **T131–T134 DEFERRED**, sin API tests/docs/CLI ocultos. En C07 authoritative_source quitar la futura validación API como requisito del slice actual; host valida sobre transporte genérico existente. Deferir promesas pre-Task422, bloqueo de spoofing en transporte, --source-task-id/type/window flags y serializer parcial nuevo.
2. **T127 / FR-N02,C07:** sustituir supuesto «actor trusted existente» por este bloqueo identificado y mecanismo concreto pendiente de decisión. No pasar Gate3 del flujo real basándose solo en passthrough o metadata.userB. T125 ya dice BLOCKED si falta contexto: la falta se conoce AHORA, no enviar assignment completo para redescubrirla después de modificar producto. T126/SDK/retirement siguen alcance funcional, pero esto no certifica que toda la cadena T125–130 pueda completarse/activarse tal cual.
3. **C07 y plan§3/§5:** distinguir manual JSON canónico del CLI intacto; decidir visiblemente compatibilidad named scheduled-delta o rechazo por selección incompleta. Sin ALL, sin scopes/cursores inventados. Salida parcial completa del proveedor sí; promesa de visualización CLI nueva diferida.
4. **T129:** autorización específica targets.json incl cambios locales está resuelta; retirar solo ese prerequisito de reconciliación, no el resto de protección dirty. Ningún borrado realizado.
5. **T130/T135:** tests/readback del proveedor y source-contract del consumidor INTACTO, no «ambos resultados» de API nueva ni flags/HTTP422 inexistentes. Distinguir synthetic authority fixture de mecanismo real ausente; no certificar compatibilidad de seguridad por un fake. Sin ejecución de API y sin Gate4/delivery.

Nativo2métricas/JSON fijo/LiteLLM actual/2selectores/noAppDetails/noFrontend/noRunner/retirement permanecen. La autorización del archivo y aceptación del diseño no son Gate3 ni permiso de producto. Hallazgo bloqueante entregado para que el usuario decida, no workaround silencioso ni ampliación API.
