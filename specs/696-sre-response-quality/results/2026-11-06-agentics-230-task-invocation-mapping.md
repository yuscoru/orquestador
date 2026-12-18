# Exact received provider source analysis — ASK696-agentics-230

```text
[ANSWER id=696-agentics-230]
mode: ANALYZE

**Conclusión:** el camino normal actual hace **UNA llamada raíz ADK run_async por ejecución de una Task A2A**, con UN invocation_id nuevo; muchos modelos/tools dentro NO son nuevas invocations raíz. **No puedo convertir el fixture sintético Question→Next en un caso real probado.** El executor permite reutilizar un Task.id y ejecutar otra vez, por lo que a nivel de código/almacenamiento una Task puede acumular varias raíces; pero no encontré un resume/input-required funcional y soportado que garantice ese mapeo end-to-end. Hay restricciones/incompatibilidades concretas en la ruta A2A que impiden presentarlo como flujo ordinario.

Proveniencia solo fuente: Agentics HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, branch feature/696-sre-response-quality, mismo delivery UNCOMMITTED15mods/83deletions/11new + dirty/untracked previos; no nueva edición. Runner CHECKOUT HEAD dbd0a4bcb1c5a412c297bcf1c925957c74d09615, misma feature, solo ??build preexistente. Instalado /tmp runner0.1.2: runner.py SHA80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5; task_store.py93ae317b… . Checkout HEAD bytes son DISTINTOS: runner.py98c92eab…, task_store.pyb7a6d374…; no origen/commit instalado/deploy equivalentes inferidos. Fuente ADK1.27.5/A2A instalada, sin imports/tests/DB/HTTP/env/private captures/packages/services/branch/commits.216/217 solo hechos seguros ya registrados:1invocation real por Task cada uno.

## 1. Qué es una invocation aquí

`google/adk/runners.py1432` crea invocation_id con new_invocation_context_id si no se recibe uno;1454 lo coloca en InvocationContext. `run_async:569-576` crea contexto nuevo si app no resumible; ejecuta el agente bajo ESE contexto (`603-618`). SDK converter agrupa Events por invocation_id, no por llamada LLM/tool/sentence/judge.

Por tanto:
-1 Task raíz que hace10tools, varios turnos modelo→tool→modelo: normalmente1grupo nativo.
-1hallucinations eval con segmentación+validación son llamadas de juez, NO2invocations del agente fuente.
-Session/context puede contener MUCHAS Tasks/raíces; no equivale a1Task.
-Parent y agentes REMOTOS tienen sus Tasks propias: runner793 da Task.id,878-881 guarda parent_id desde cabecera; contexto compartido no convierte sus raíces en raíces del padre. No unir child histories.

## 2. Camino normal de la Task raíz — instalado

1. `runner.py768-845 execute`: elige task_id=configuration.params.taskId OR request.task_id OR uuid; get(task_id); crea Task si no existe o recupera existente. Task.history inicial contiene el mensaje A2A.
2.914-923 persiste mensaje/metadata;925-933 sync ejecuta `_execute_adk_logic` UNA vez o polling/push agenda UNA background call. Background2258-2267 recupera misma Task y llama UNA vez, sin bucle de restart.
3. `_execute_adk_logic`943-944 instala correlación Task/context;977 pone working; **1571-1576** crea ADK Runner(agent=...,app_name=...,session_service=...), no App/resumability_config.
4. SDK runners.py260-280 confirma que constructor con agent/app_name sin App deja resumability_config=None. SOAR1714 crea contenido de entrada y1800-1804 llama `runner.run_async(new_message=user_content,user_id=session_id,session_id=session_id)`, SIN invocation_id/continuation token.
5. Por569-576 y1432 SDK esto es una raíz NUEVA. El native user Event recibe ese mismo ID (`runners.py975-988`). Todos los eventos se persisten vía `_atomic_append_event` runner482-518, `$push events` por Session.id (NO FK Task.id).
6. SOAR2055 marca completed y2074 guarda Task; errores/cancelación2080/2191 guardan canceled/failed, no reinvocan la raíz.

API actual `control_agents.py448-452` crea Message nuevo SIN taskId (extension442-444 solo polling/state): el invoke ordinario no selecciona reutilización de Task. CLI --task-id es poll/resumeB, NO resume de ADK (run_eval.py36-59).

Checkout comprometido conserva mismos seams relevantes con otros offsets: execute664, provided_task_id684, existing_task701-708, primer user918, run_async1575, background2111. No lo equiparo al instalado completo.

## 3. ¿Existe camino para dos raíces en el MISMO Task.id?

**Sí como posibilidad concreta del executor/re-ejecución, no como ejemplo observado ni resume garantizado:**
- execute788/793 acepta el `taskId` de extension configuration.params. Al recibir otra ejecución con ese ID, recupera Task (`805-833`), añade nuevo Message si messageId distinto (`822-827`) y luego vuelve a `_execute_adk_logic` (`925-933`). No hay guard de estado terminal DENTRO del executor ni dedupe de ejecución por messageId.
- TaskStore save175-227 actualiza MISMO registro por id y conserva historia incremental; append_history229+ añade mensajes. metadata.start_timestamp se conserva si ya estaba (runner905-906); status.timestamp/final se reemplazan en nueva ejecución. Native Session events se acumulan por$push, sin borrar invocation anterior (482-518).
- Cada nueva entrada a `_execute_adk_logic` genera otra raíz ADK por el paso2 anterior. Así repetir executor sobre TaskT puede dejar I1+I2 en sesión y mismo Task persistido, incluso si es un reintento defectuoso.

**Pero la ruta pública A2A pone límites reales:**
- DefaultRequestHandler._setup_message_execution208-231 carga Message.taskId y rechaza completed/canceled/failed/rejected (TERMINAL_TASK_STATES53-57). No es continuación normal de Task completed.
- Además instalado TaskManager.get_task81-83 llama `task_store.get(task_id,call_context)`, mientras MongoTaskStore.get158 acepta SOLO task_id. Esto es un desacople de firma por fuente; no puedo dar por operativa la continuación estándar no terminal sin prueba/corrección externa. No ejecutado ni cambiado.
- Usar únicamente extension.params.taskId sin Message.taskId evita esa lookup/guard inicial, pero SDK RequestContext genera un Task.id diferente (`context.py61-78`), y el executor lo sobreescribe con el de la extension. Default handler valida luego igualdad del ID de respuesta (`default_request_handler.py354,387`) y puede rechazarlo. En sync la ejecución/persistencia ocurre ANTES de validar respuesta; en polling se agenda antes. Es por tanto un posible camino de re-ejecución/efectos en almacenamiento con error de transporte, **NO un resume soportado que debamos vender al usuario**.

No hay evidencia de frecuencia/uso real de estos caminos. No real Task read ni reproducción.

## 4. input-required / retry NO prueban otra raíz propia

- No encontré transición TaskState.input_required ni lógica resume de SOAR executor. Estados escritos: working977, failed1164/1690/2018/2191, completed2055, canceled2080/2149. No puente al resume SDK.
- SDK sí sabe reanudar una app resumible (`runners.py577-599,1328-1387`), normalmente REUTILIZANDO invocation_id de la raíz, pero SOAR actual no lo configura/pasa. Una capability SDK no es ruta SOAR implementada.
- Resilience.py95-140 reintenta HTTP send, no `_execute_adk_logic`. Retry de petición modelo/tool dentro del contexto no genera otra raíz. Si se reenvía un invoke sin Task.id, puede crear OTRA Task; no concluir que engorda la misma. Solo si se fuerza/reutiliza el ID por un camino válido/defectuoso como el anterior cabe acumular otra raíz. No hay restart automático de ADK run_async en el executor.
- Repetir messageId no es una prueba de idempotencia: executor evita añadir el duplicado a history pero NO evita la nueva ejecución. De nuevo posibilidad de código, no producción constatada.

## 5. Qué significa realmente nuestro fixture y qué garantiza _attribute

**Fixture228** (`tests/test_sre_quality_selection.py114-119`, native test65+): construye manualmente Task.history con dos user messages Question y Next, Events con DOS IDs nativos diferentes y final Second. Demuestra agregación SDK/adapter y peso estadístico **SI** esas dos raíces están atribuidas legítimamente a una Task. NO demuestra que runner actual las produzca así.

De hecho SOAR **elige SIEMPRE el PRIMER role=user** del Task.history (`runner.py1023-1030`), y primer texto no vacío1040+; nueva ejecución reconstruye user_content a partir de ese primer mensaje, no Next. Una reutilización T con Q1/Q2 suele volver a ejecutar Q1, no el fixture Q1→Q2. No es evidencia de conversación resumida correcta.

**_attribute actual (host271-313):** no toma toda la sesión por app_name: filtra tiempos Task, requiere user multipart completo como prefijo, orden/combinación única y final publicado;1mensaje con2matches se rechaza. Eso evita muchos joins ciegos. PERO supone que cada user message en Task.history corresponde a una raíz; no valida FK Task↔invocation, execution stamp ni durable root linkage. Para varias user entries puede aceptar una combinación única de raíces de distintas Tasks de la misma sesión si coinciden textos/ventana/final. El fixture Question→Next pasa justo por esa hipótesis, no por una prueba de productor.

Por ello **no sostengo que el multi-root mapping actual sea exclusivamente “sameTask roots demostradas”**: es correlación heurística/contenido, puede confundir historia conversacional con raíces de la Task. Una representación sintética no justifica automáticamente ampliar API/DTO para fracciones ni unir child Tasks. Donde no exista atribución suficiente debe ser unavailable, no elegir último/[0]/agrupar sesión.

Para explicar R2 al usuario sin ampliar alcance: un metric-score puede ser fraccional aun en1invocation (p.ej. alucinaciones por frases; dict float ya admitido). Lo hipotético del ejemplo era **una MISMA rúbrica binaria agregada a0.5 por2raíces en una Task**; la ruta ordinaria con1raíz/current numSamples1 no necesita inventar esa mezcla. No prueba ausencia universal de multi-root; sí impide usar el fixture como observación real o como motivo suficiente de un cambio de API.

Dirección nueva leída/registrada: N con evidencias suficientes y target delta requerido, sin waiver R2/API aprobado. No rediseño R4/R5 ni cambios desde230; no tests/paquetes/servicios ni reabrir ISS017.
```

## Coordinator context received while analysis was in flight

After ASK230, user explicitly chose «pues nos quedamos con lo que adminte la api». Current API/Quality contract retained; no widening, rounding, dropping legitimately attributed invocations or source-owner hardening inferred. Answer230 last statement about pending user direction is historical, superseded by that explicit current-scope choice. No implementation changes made.
