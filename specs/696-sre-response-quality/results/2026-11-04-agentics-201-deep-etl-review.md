# Agentics — revisión profunda de SRE quality ETL

Received `[ANSWER id=696-agentics-201]`. Analysis only; response below preserved as returned. No tests or runtime evaluations executed. Findings require regression reproduction before implementation certification. Local orchestration record, uncommitted pending authorization.

[ANSWER id=696-agentics-201]
mode: ANALYZE

## 0. Base y límites de la auditoría

HEAD leído: `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e` (`f42d5f1`, merge de origin/main), rama `feature/696-sre-response-quality`. Árbol DIRTY antes y después: modificaciones preexistentes en `README.md` y `tools/sre-response-quality/targets.json`, más ficheros/directorios untracked. No se han tocado. Los módulos de producto y tests auditados coinciden con HEAD; para targets leí expresamente `git show HEAD:tools/sre-response-quality/targets.json`, no su modificación local.

Importante para la procedencia: `git ls-files docs specs` devuelve 0 en este checkout. Hay documentación/checkpoint locales, pero no constituyen documentación comprometida de este HEAD. El README de `agents/system-agent/` sí está comprometido. Distingo abajo ese README, el código comprometido y el SDK local instalado.

Solo lectura: no ejecuté tests, imports del producto, modelos, evals, red, Mongo/DocumentDB, procesos del agente, escrituras, commits, push ni ADO. “Bug demostrable” significa consecuencia verificable del flujo de código con el escenario indicado, NO incidente observado en producción ni reproducción mediante una evaluación real.

Abreviatura en el informe: `Q = tools/sre-response-quality/`; `S = agents/system-agent/`.

## 1. Conclusión principal

La base que conviene conservar YA existe: un comando determinista separado del razonamiento de SystemAgent; evaluación de ejecuciones históricas sin reejecutarlas; correlación por IDs; proyección por rol; evaluadores ADK nativos; estados distintos para problemas del juez y de evidencia; persistencia v4 y tracking sin copiar toda la conversación.

No conviene sustituir esto por `explain_workflow` ni por una nueva jerarquía genérica de clases. Son dos pipelines distintos y el de explicación es deliberadamente narrativo/lossy. Antes de más refactor hay que cerrar atribución temporal de recuperación playbook, completitud real del dato y de los scores, alcance exacto del texto evaluado y límite de confianza del transporte al juez. Mover archivos sin cerrar esas invariantes conservaría los defectos con otra distribución.

## 2. Mapa real de llamadas y responsabilidades

### A. Evaluación SRE

1. `S/agent.py:63-90`: toma `context.session.state`; si `command == sre_quality_eval`, importa el adaptador y consume `sre_quality_events`. Hace `return`; NO llama al LLM normal de SystemAgent, ni a su consulta de configuración API, ni al parser de workflows.
2. `S/tools_sre_quality.py:1-46`: es SOLO adaptador de compatibilidad. Añade `Q/` a `sys.path` (`:14-16`) y reexporta funciones/constantes de `sre_quality.command` (`:18-46`). No extrae, no calcula scores, no llama a DocumentDB y no envuelve una FunctionTool. Mantener el import histórico evita romper SystemAgent/tests; no es un segundo motor.
3. `Q/sre_quality/observability/sre_usage_events.py:18-70`: ejecuta el ciclo en una tarea hija con ContextVar y cola acotada a 32; emite usage recibido como Events ADK parciales y el JSON final, sin repetir el agregado; cancela/drena al cerrar. No equivale a cancelación garantizada en el proveedor.
4. `Q/sre_quality/command/runner.py:260-407`: valida selección API (`eval_targets`, `eval_task_ids`, histórico), resuelve trigger, fija UN cutoff para todo el ciclo (`:316-317`), valida entorno, crea/reutiliza un cliente, exige tracking durable para ejecución real normal, procesa targets en serie y aísla errores por target. Cierra solo el cliente propio (`:392-394`).
5. `runner.py:75-257`: `evaluate_target` carga perfil/override, lee checkpoint, obtiene tasks, invoca `measure`, clasifica estado y serializa/persiste. Histórico de validación verifica read-back y cursor sin avanzarlo. Selección dirigida no debe confirmar checkpoint.
6. `Q/sre_quality/command/log_eval.py:638-717`: `measure` cuenta failed, extrae candidatos, excluye evidencia excesiva, muestrea, llama a jueces y agrega. Este módulo sigue mezclando bastante extracción, scoring y mapeo de persistencia, aunque existan packages por capa.
7. `log_eval.py:182-360`: `extract_window` hace query/proyección/dedup/eligibilidad, `project_task_evidence`, recuperación ADK nativa si detectó gaps, y crea `Execution` (`:150-179`).
8. `Q/sre_quality/extraction/evidence_projection.py:195-274` + `Q/sre_eval/evidence.py:126-198`: normalización legacy/v1, filtrado por rol y correlación; no recorren árboles de tasks hijas.
9. `log_eval.py:501-614` + `Q/sre_quality/evaluation/adk_scoring.py:64-195`: convierten a Invocation/InvocationEvents/AppDetails, crean un evaluador por caso y métrica y llaman `evaluate_invocations([invocation])`.
10. `Q/sre_quality/evaluation/window_stats.py:219-248`: agrega la ventana. `log_eval.py:723-841`: mapea a v4. `Q/sre_quality/persistence/writer.py:73-78`: valida y hace replace/upsert por eval_run_id.

### B. Explicación de workflow, NO parte del ETL SRE

`S/agent.py:219-308` construye instrucción dinámica y herramienta para explicar; el flujo normal (`:489-531`) consulta configuración con `tools.get_agent_config_from_api`, modifica temporalmente el agente y pasa por LlmAgent.

`S/tools_explain_workflow.py:7-16` es FunctionTool fina que delega en `tools_workflow_parser.get_processed_workflow`.

`S/tools_workflow_parser.py:208-343`: GET `/agents/agent-executions/context/{context_id}/simple`, después GET `/agents/agent-logs/context/{context_id}` (`:14-57`); fusiona por nombre de agente (`:60-122`); devuelve JSON o resumen narrativo limitado (`:130-206`, `:299-343`).

`S/tools.py:16-20` cuenta tokens con tiktoken; `:23-42` genera auth; `:45-79` obtiene config API con reintentos. SRE NO usa esas llamadas, aunque `agent.py:39` importa tools y el tokenizer se inicializa a nivel de módulo (`tools.py:10-14`): dependencia/import con posible descarga antes del despacho. Separar imports de auth/config y tokenización sería mejora pequeña; no sustituir un pipeline por el otro.

## 3. ETL DocumentDB: comportamiento exacto

### Selección y proyección

• `extraction/mongo.py:164-180`: agente = `metadata.agent == target`; playbook = `metadata.playbook_name == target` Y `metadata.source == playbook_invoke`; ambos `status.state == completed`. Correcto: compartir playbook_name/contextId NO identifica una raíz y `superseded` no es una ejecución completada.
• `log_eval.py:227-238`: intervalo `(since, until]` sobre `status.timestamp` por defecto. Proyección positiva de id/contextId, estado/timestamp/mensaje, history.role/parts/extensions y metadata model/start/source/agent/playbook_name. NO lee metadata.user ni colección de usuarios ni estado ADK completo. Sí lee todo el contenido de las extensions/parts seleccionadas: una proyección positiva de campos no sanea su contenido.
• `extraction/history.py:24-40`: primera ventana de siete días; después último `window.to` confirmado, identificado por target/version/modo offline_log; no por fingerprint/perfil. Se presupone formato temporal string UTC compatible. No se verificaron BSON/tipos/normalización ni índices desplegados.
• `log_eval.py:238-243`: sort `_id desc`, limit `scan + 1` para delta por finalización; default EVAL_SCAN=300 (`runner.py:30`). Hay batches implícitos del cursor del driver, NO paginación lógica/keyset de la aplicación. La fila 301 aborta en vez de avanzar un corte parcial: buena salvaguarda, pero no mecanismo de catch-up.
• `log_eval.py:245-258`: dedup por task id, NO por contextId. Conserva tasks diferentes del mismo contexto. La primera versión vista gana; no compara versiones divergentes. Excluye sin solicitud, respuesta <=40 chars y respuesta cuya apertura parece fallo (`mongo.py:34-51`). Se cuentan esas exclusiones, pero son heurísticas: una respuesta corta correcta puede quedar fuera y una negativa legítima puede parecer fallo. La población medida es la elegible, no todo el tráfico ni la fiabilidad total del servicio.
• `log_eval.py:398-411`: muestreo random reproducible con seed7; 0 significa todos. La repetibilidad exige además población y orden iguales. Sort por _id sirve de orden estable aproximado, NO representa cronología de finalización.
• `log_eval.py:128-146`: presupuesto 400.000 caracteres de query+answer+JSON tool_records; excluye el caso ENTERO, no trunca causalmente su evidencia. Esto es mejor que fabricar unsupported por truncamiento, pero no es un presupuesto exacto del prompt/tokenizer.

### Recuperación nativa

Solo si `projection.complete` es False (`log_eval.py:268-301`). Lee `adk_sessions.sessions` por id=contextId y, para agentes individuales, app_name=target; limita a dos para rechazar ausencia/ambigüedad. Para raíz playbook permite app_name técnico diferente. `SESSION_PROJECTION`, `native_evidence.py:17-26`, selecciona identidad y eventos text/functionCall/functionResponse, NO state ni actions.state_delta.

Individual: una solicitud user exacta dentro del intervalo de la task, una invocation_id, author normalizado, pares por ID nativo exacto y nombre, rechazo de duplicados/falta de resultados/tiempos inválidos. IDs de llamada se hashean DESPUÉS de correlacionar. Overlay en memoria; no reescribe task original (`native_evidence.py:57-206`). Es una buena recuperación fail-closed salvo los problemas concretos listados abajo.

Importante: el ETL actual NO recupera `jira_issue` ni otro contexto de session.state/deltas; tampoco carga instruction original, herramientas históricas completas ni contenido de artefactos. Tener permiso documental para recuperar algo NO prueba que esté implementado. No debe inferirse ese contexto desde el estado actual o código actual del agente.

### Checkpoint y completitud de población

`runner.py:157-194,228-249`: no confirma ante fallo del juez; sí confirma ventanas vacías, pequeñas, con evidencia incompleta, casos demasiado grandes y casos no muestreados, si la escritura resulta correcta. Es política explícita y está testeada, no un bug accidental. Consecuencia: arreglar después la instrumentación NO hace que esos casos vuelvan a entrar automáticamente. Necesitan validación/rescoring dirigido explícito. No llamar al checkpoint “todos los casos evaluados”.

No hay lease por target para invocaciones manuales; el propio README (`S/README.md:87-90`) lo reconoce. Dos ciclos pueden leer el mismo corte, gastar dos veces y persistir ventanas solapadas. También queda riesgo de una task que se hace visible tarde con timestamp <= corte confirmado; sin lag/solape+dedup o watermark de ingestión no hay garantía exactly-once. Son riesgos operativos, no incidentes demostrados aquí.

## 4. Qué evidencia existe y cómo llega REALMENTE a los jueces

1. Solicitud: parts text del PRIMER mensaje LOCAL role=user, en orden (`mongo.py:127-148`). Se conservan como parts independientes en `Execution.request_parts` y `Invocation.user_content`. NO se añaden turnos A2A role=agent como preguntas del usuario. Mantener esta frontera.
2. Respuesta final: `status.message.parts` a través de `final_answer_from_task`; hoy devuelve SOLO el primer text no vacío (`mongo.py:183-194`). No usa history narrativo como final.
3. Evidencia v1: extensions JSON con evidence_version=1, phase call/result y call_id. Legacy: tool_call_id/tool_name/tool_args/tool_output. Envelope publish_external_evidence se normaliza al origen declarado (`evidence_projection.py:100-192`). Se conservan duplicates/orphans para reportar gaps; no se sintetiza llamada a partir de un resultado huérfano.
4. Rol individual: sus dependencias tool/MCP/subagent registradas localmente. Rol orchestrator/playbook: solo delegaciones subagent de la raíz, no internals de hijos (`evidence_projection.py:201-219`). `infer_evidence_kind` solo reconoce call_sub_agent por nombre si falta kind explícito (`sre_eval/evidence.py:90-100`); ADK no determina aquí por sí mismo el origen MCP de una función ordinaria.
5. `EvidenceProjection.tool_records`, `:58-83`: lleva ID, nombre, argumentos registrados (fallback safe_input parcial), output/error serializado, kind/order, metadata de argumentos/identidad y capability del catálogo. La versión actual NO aplica allowlist de argumentos a ese payload funcional. `recorded_arguments` añade descripción saneada del grado de visibilidad; no sustituye los argumentos raw por ella.
6. Publicaciones: `output_evidence.publication_requests:38-88` extrae TODOS los argumentos configurados con procedencia y versiones conflictivas separadas. No elige mayor/último, ni infiere que pedir publicar significa publicación exitosa. Buena distinción. Hoy son auditoría adicional; `EvidenceProjection.final_response` sigue siendo status.message literal (`evidence_projection.py:244-254`). El argumento completo también llega dentro de tool_args si corresponde a una llamada incluida por rol.
7. Adaptación ADK (`adk_scoring.py:64-111`): cada record se convierte en InvocationEvent sintético con MISMO FunctionCall.id/FunctionResponse.id y author=target. Ambos van en un mismo Content(role=model), ordenado por orden de llamada. Ya no representa el orden temporal real de retornos paralelos; para evaluar la respuesta final con todo el grounding es razonable, pero NO llamarlo replay exacto de eventos.
8. FunctionResponse.response debe ser dict: listas/escalares/texto se envuelven y se conserva el valor; si hay metadata de argumentos/identidad, output queda bajo tool_result y los metadatos separados. AppDetails declara SOLO herramientas observadas con advertencia de inventario desconocido (`adk_scoring.py:114-141`), no capacidades históricas exhaustivas.
9. `log_eval.py:526-540`: ambos jueces solo reciben ejecuciones marcadas completas. Si faltan pares, las métricas dependientes quedan unavailable, NO cero de calidad. Mantenerlo.

Alcance crucial: `hallucinations_v1` segmenta `Invocation.final_response`. En la ruta ACTUAL eso es status.message, NO el informe contenido en un argumento de publicación. `grounding_output` (`output_evidence.py:122-142`) solo desempaqueta un manifiesto histórico explícito; con final plain text no añade las publication_requests. Que el informe esté en tool_args/contexto no significa que todas sus frases hayan sido objeto de validación factual. La quality rubric sí ve esos argumentos en response_steps y puede considerarlos según la política, pero eso tampoco demuestra cobertura exhaustiva del informe como salida. Hay que declarar el scope y decidir explícitamente si se desea una segunda salida evaluada; no confundir “el juez pudo leerlo” con “lo puntuó como respuesta”.

## 5. ADK usado de verdad; sesiones, Invocation, EvalCase y Conversation

Versión fijada comprometida: `Q/requirements.txt:2` y `S/pyproject.toml:26` = `google-adk[eval]==1.27.5`; `Q/check_eval_runtime.py:15` exige 1.27.5. Encontré SDK instalado en `agents/callagent-orchestrator/.venv/lib/python3.12/site-packages/google_adk-1.27.5.dist-info/METADATA:3` (Version:1.27.5), y runner0.1.2 en su METADATA. El antiguo venv documentado `agents/whois-agent/.venv` NO existe en este checkout. No importé el SDK: esto acredita archivos/metadata locales, no runtime del pod desplegado. Docs locales antiguas que hablan de 1.34.1 no prueban la versión actual.

Referencias siguientes al SDK instalado: base `agents/callagent-orchestrator/.venv/lib/python3.12/site-packages/google/adk/evaluation/`.

• `eval_case.py:53-112`: InvocationEvent/InvocationEvents son proyecciones para eval; Invocation contiene user_content/final_response/intermediate_data/AppDetails. Son suficientes para llamar directamente al evaluador.
• `eval_case.py:115-175`: SessionInput inicializa una sesión para inferencia; StaticConversation = list[Invocation]; EvalCase exige exactamente conversation O conversation_scenario. No hay necesidad contractual de envolver cada evaluación histórica directa en un EvalCase, ni una clase “Conversation” que aquí falte utilizar.
• Este pipeline NO crea EvalCase, EvalSet, SessionInput ni una conversación ADK de reejecución. Construye una Invocation sintética por task (`adk_scoring.py:178-195`, invocation_id nuevo) y llama evaluadores directamente. Las sesiones históricas solo se leen como fallback de evidencia. La sesión viva de SystemAgent transporta comando/usage, NO es una sesión de replay del target.
• `llm_as_judge.py:67-74,124-195` admite expected_invocations=None por defecto; `rubric_based_final_response_quality_v1.py:269-313` formatea solicitud, final, tools, instrucciones y rúbricas. `eval_case.py:239-255` empareja llamadas/resultados por ID. Esto respalda el uso offline actual sin golden answer.
• `hallucinations_v1.py:309-494,644-675`: el contexto efectivo contiene developer instructions, pregunta, declaraciones y llamadas/resultados; no solamente tool_output. Aquí nuestras instrucciones son metadata de inventario, NO la instruction histórica recuperada del agente.
• `hallucinations_v1.py:701-758` admite expected=None; hace segmentación y validación de la respuesta observada. `agent_evaluator.py:577-591`/`local_eval_service.py:467+` muestran otra cosa: perform_inference crea ejecución/sesión antes de evaluate. Usar esa ruta para congelados puede volver a llamar herramientas y actuar en producción. No recuperarla para resolver gaps de ETL.

Métricas nativas realmente conectadas:
• `rubric_based_final_response_quality_v1`: ADK parser/majority vote por rúbrica (tres muestras configuradas por `_judge_options`), después media de scores de rúbricas disponibles (`rubric_based_evaluator.py:115-205`, `llm_as_judge_utils.py:59-76`). Un evaluador por caso evita estado mutable de effective_rubrics compartido.
• `hallucinations_v1`: etiquetas ADK supported/not_applicable valen 1; unsupported/contradictory/disputed valen 0 (`hallucinations_v1.py:210-212,561-577`). Por tanto no es “tasa de alucinaciones” directa ni excluye not_applicable del denominador. Normalmente dos llamadas (segmentar/validar); no ejecuta tres repeticiones por haber puesto num_samples=3 en opciones: ese bucle no está en este evaluator.

Propio SOAR, NO métrica ADK nativa: textos/IDs/categorías de rúbricas, políticas judge_policy1.12, parser tolerante JSON/viñetas/acentos, veredicto determinista legacy de credenciales, estadísticas de ventana/percentiles/SEM, auditoría de construcción DOCX, selección/estados/checkpoints/costes/tracking. Se usa fórmula ADK, pero con prompts y parsing adaptados: no presentarlo como benchmark ADK stock sin modificaciones. No están conectadas tool_trajectory_avg_score, response_match_score, safety_v1 ni una métrica nativa de delegación; quedan algunos nombres/campos legacy, no ejecución de esas métricas.

## 6. Hallazgos priorizados: hechos, escenario y naturaleza

P1 — BUG de atribución temporal en recuperación playbook.
`native_evidence.py:79-115` elige invocation por score de nombres de herramientas sobre TODOS los eventos de la sesión, sin filtrar primero por intervalo de la task ni author. Después `:137-145` usa como límite inferior el evento más temprano de la invocation elegida, NO start de la task. Escenario: una invocation antigua de la misma sesión tiene más nombres coincidentes que la actual; todos sus eventos son anteriores al end actual. Puede seleccionarse/aceptarse evidencia antigua para una task nueva. Rechazar empates no resuelve esto. Además el score suma coincidencias por evento contra el mismo Counter esperado: repeticiones adicionales pueden aumentar el score sin representar una correspondencia exacta de raíz. Debe validarse [start,end] ANTES de seleccionar y preferirse task↔invocation explícito; sin vínculo inequívoco, unavailable.

P1 — BUG de pérdida de salida multipart y de recuperación de input multipart.
`mongo.py:190-194` retorna primer final text y omite el resto. Escenario: parte1 dice “Informe terminado” y parte2 contiene hechos/errores/entrega: el juez no evalúa parte2. Por otra parte `native_evidence.py:74,119-124` compara first_user_text(task) con concatenación de TODOS los parts del evento user: una entrada task ['A','B'] y evento ADK ['A','B'] no correlaciona ('A' != 'AB'). Input hacia el juez sí preserva multipart; recuperación y presupuesto todavía no son coherentes con ello. Fijar una representación canónica multipart sin colapsar los parts originales.

P1 — BUG de score nulo de rúbrica que puede parecer medición válida.
`log_eval.py:478-483` conserva rubric_id→None si ADK devuelve una rúbrica sin score; `:597-612` no añade judge_unavailable para quality cuando score=None, y missing_rubrics solo comprueba existencia de clave. `runner.py:157-165` puede no detectar fallo y confirmar corte como measured. Es un resultado posible en SDK: parser `rubric_based_evaluator.py:73-99` produce score=None ante Verdict desconocido, y mayoría `:179-183` conserva rúbrica de score nulo cuando no hay votos válidos. Escenario: el modelo devuelve todas las propiedades correctas con Verdict “Undetermined” en todas las muestras. Debe tratarse score no numérico/no finito como unavailable del juez y no confirmar. Esto NO equivale a poner 0 al target.

P1 — HECHO de alcance / riesgo de sobreafirmar calidad del entregable.
El informe publicado puede existir solo en un argumento; hallucinations segmenta solo el resumen final. Referencias en §4. La prueba `test_log_eval.py:128` comprueba presencia de solicitud/publicación, no que sus frases entren como salida en la segmentación ADK. No hay que cambiar por sorpresa el método: primero declarar evaluated_output_scope y luego decidir si un segundo análisis explícito de contenido autorado es requisito.

P1 — RIESGO de confianza/privacidad: evidencia raw al juez vs proyección segura.
`evidence_projection.py:58-76`, `log_eval.py:318-337` y `adk_scoring.py:86-110` envían argumentos/outputs completos sin redactarlos, por decisión evidence-parity-v2 descrita en cabecera de log_eval. Eso incluye cualquier secreto que YA venga dentro de esos campos; no basta con no leer metadata.user/state. Al mismo tiempo la recuperación nativa llama sanitize_arguments a args y responses (`native_evidence.py:172-180`), por lo que NO existe paridad literal entre ambas fuentes. Hay además tres sanitizadores con capacidades diferentes: mongo.redact_secrets, sanitize_external_evidence y sanitize_arguments. Diagnósticos persistidos usan principalmente regex de mongo, más estrecha, mientras el transporte raw puede ser citado por el juez.
No afirmo fuga observada. Sí hay ruta de egress demostrable y políticas inconsistentes. No propongo deshacer unilateralmente la decisión de paridad: hace falta fijar contrato explícito de datos funcionales vs credenciales, proveedor autorizado, retención y logging. La higiene exigida por constitución no se satisface solo con un comentario “no persistir raw”. Tests con canarios sintéticos y salida del juez que los cite son necesarios.

P1/P2 — RIESGO operativo de backlog bloqueado, no bug de pérdida silenciosa.
Si el delta tiene >300 completed, aborta sin checkpoint. La siguiente ejecución con mismo corte antiguo vuelve a contener >300; no converge por sí sola. La protección evita perder datos (conservar), pero falta una estrategia de catch-up/paginación. No se verificaron volumen o índice real. Tampoco hay deadline del ciclo/caso visible en el motor; hay timeout de tracking, pero heartbeat no garantiza progreso del juez. Elegir límites operativos sin equiparar timeout cliente a cancelación del trabajo aceptado.

P2 — Completitud estructural NO significa evidencia exhaustiva.
`correlate_evidence_events([])` devuelve complete=True; JSON extension ilegible/desconocida se omite (`evidence_projection.py:86-97`); v1 result sin campos output/error también puede emparejarse como completo (`sre_eval/evidence.py:177-187`), a diferencia de null/missing legacy que sí se marca. El caso sin tools puede ser legítimo y NO se debe inventar que faltan herramientas; el problema es usar un booleano para “sin gaps observables”, “sin observaciones”, “evidencia completa del runtime” y “suficiente para cada métrica”. Separar cobertura conocida/unknown de correlación. Para v1, distinguir campo ausente de un null legítimo explícito. Tras fallback playbook una sesión con solo funciones inferidas tool puede quedar filtrada a cero eventos por rol y aun así marcarse recovered/complete; validar que la evidencia requerida realmente fue recuperada, no solo que se parseó otra sesión.

P2 — Presupuesto no corresponde al payload real y patrón N+1.
El tamaño usa query solo primer part (`log_eval.py:128-130`), aunque se envían todos los request_parts; no incluye prompt de políticas/rúbricas ni serialización SDK con indent/escapes/declaraciones. Puede pasar un segundo part enorme. El límite en chars no garantiza límite token del proveedor. Recovery lee todas las events proyectadas de la sesión por cada task incompleta, hasta dos sesiones, antes de excluir casos oversized; varios casos del mismo contexto repiten lectura. Propuesta: tamaño del payload ADK realmente construido + margen del prompt/tokenizer y caché acotada por ejecución/identidad, NO caché global de datos raw.

P2 — Semántica de presentación/persistencia legacy engañosa.
`log_eval.py:796` fija UiDetailCase.passed=True incluso si metrics=0 o no hubo evaluación. `compute_passed` puede ser True sin métricas cuando todas son observation_metrics (estado actual de perfiles), y ese booleano se guarda en Summary aunque respuesta comando diga passed=null. El README advierte que no es promoción, pero consumidores v4 pueden interpretarlo como aprobado. No cambiar contrato cross-repo a escondidas: acordar representar “observación/no evaluado” en detalles o ignorar explícitamente ese campo en consumidores. También tracker.checkpoint_committed se marca `not judge_failed` en `runner.py:235` sin excluir selección dirigida; si falla tracking DESPUÉS de persistir un directed run, el error puede informar checkpoint true aunque el documento/resultado normal lo tenían false.

P2 — RIESGO conocido: ventanas concurrentes, visibilidad tardía y formatos temporales.
Descritos en §3; política de checkpoint que avanza con evidencia incompleta/no muestreados es explícita. Serializar por target a nivel operativo es opción mínima; lease distribuido solo si el requisito acepta concurrencia real. Normalizar/validar temporalmente antes de depender de comparación lexicográfica.

P2 — BUGS del parser de explicación, fuera de SRE.
`tools_workflow_parser.py:84-113`: cada aparición del mismo agente recibe la MISMA lista completa de logs, duplicando y atribuyendo logs de otras invocaciones. Logs de un agente identificado pero sin nodo se pierden; `__unmatched_logs__` solo recoge logs SIN nombre. El docstring promete timestamp ordenado, pero no hay sort. `:170-184` declara ejecución correcta salvo output.isError (ausencia no demuestra éxito). `:323-339` trunca por chars=hard_limit*3 sin retokenizar/reintentar hasta cumplir; tampoco garantiza max_tokens solicitado, solo hard_limit aproximado. Requests de traza/logs pueden reflejar instantes distintos. No reutilizar esta representación resumida como evidencia canónica para jueces. Tests de estas funciones no están en `S/tests/test_tools.py` (hoy dedicado al puente usage).

P3 — Arquitectura/estilo, no errores de negocio por sí mismos.
`log_eval.py` 841 líneas todavía aloja Execution, I/O de extracción, adaptación de jueces y serialización v4; `runner.py` conoce writer._collection.database.client y detalles de scoring/tracking; funciones Any y kwargs de diccionarios dificultan invariantes. Configuración de targets/sample/scan se evalúa al importar; catálogos cacheados por path; recargar ficheros no cambia un proceso vivo. Metric.name es str y perfil no exige que toda métrica declarada tenga evaluator/rúbricas/umbral coherentes (`configuration/profiles.py:24-29,60-86`): una futura config puede añadir una métrica no implementada sin error temprano. Parámetros legacy fingerprint_fn no usados y comentarios sobre CronJob directo/CLI/6 rúbricas están desfasados. El README mezcla CLI retirada con recetas históricas y enlaces a archivos trasladados (`S/README.md:96-139,155-168`). Corregir docs con código; no justificar un framework nuevo por ello.

## 7. Tests existentes y huecos

No ejecutados. Lectura estática confirma buena base de tests sin juez para:
• consultas/exclusiones: `tests/test_extract.py:13-76`, `test_log_eval.py:79-110,244-272`;
• preservación multipart EN INPUT / estructuras y errores: `test_evidence_parity_v2.py:34-79`;
• correlación roles/envelope/duplicados/huérfanos: `test_evidence_contract.py:58-151`;
• recovery estricta batch/IDs/intervalos/ambigüedad: `test_native_evidence.py:36-67,105-164`;
• orden/concurrencia/un evaluador por invocation: `test_log_eval.py:355-413`;
• overflow/cortes/vacíos/incomplete vs juez: `test_target_history.py:34-90,116-146,170-185`;
• histórico readback y selección dirigida: `test_historical_validation.py`, `test_directed_task_selection.py`;
• dispatch que evita LLM normal: `test_system_eval_command.py:12-62`;
• puente uso con Runner ADK y rollup: `S/tests/test_tools.py:27-87`.

Huecos concretos a convertir en regresiones: playbook con invocation antigua que gana por nombres; intervalo inferior real; input y final multipart end-to-end con SDK; score de rúbrica None/NaN y conjunto de métricas realmente retornadas; v1 payload ausente vs null explícito; cobertura unknown vs sin tools legítimo; root recovery que filtra a cero; presupuesto que incluya segundo part y prompt SDK; paginación con timestamps empatados/orden no cronológico; inserción tardía y dos ciclos del mismo target; rescoring de casos incompletos sin mover corte; canarios de credenciales en raw+diagnósticos; mapping de publicación como entrada/contexto vs texto efectivamente segmentado; fusión de logs por IDs y límites exactos en explain.

Los tests de límites de paquete comprueban bastante identidad de imports/reexports; sirven para compatibilidad, pero no demuestran las propiedades de ETL anteriores. No hay justificación para afirmar “suite verde” sin ejecutarla en el runtime correcto.

## 8. Propuesta incremental mínima y criterios de aceptación

Paso 1 — Acordar invariantes antes de mover código.
Definir unidad task/run, población elegible y descartada, scope de outputs puntuados, significado de correlación/completitud, política de checkpoint+retry, y frontera de contenido permitido al juez. Mantener modo offline_log, métricas nativas y contrato v4. Aceptación: tabla trazable de qué recibe cada juez y por qué cada exclusión/corte ocurre; ninguna ampliación automática a state, hijos, artefactos ni replay.

Paso 2 — Correcciones funcionales aisladas con regresiones.
Resolver playbook [start,end]/vínculo inequívoco, multipart, no-score quality y payload ausente. Conservar causas distintas evidence_incomplete/judge_unavailable y no imponer 0 al target. Aceptación: mismos casos conocidos conservan payload/score excepto cambios aprobados; casos adversos quedan unavailable y no avanzan corte por fallo del juez; evidencia antigua nunca se acepta; request/output multipart no se pierden.

Paso 3 — Ordenar dependencias en los packages que YA existen.
Mover `Execution`/extracción a extraction; ejecución de evaluadores y adaptador ADK a evaluation; serialización v4 a persistence. Mantener `command` como composición/selección y `tools_sre_quality` como facade. Inyectar tasks/session readers y result writer explícitos en vez de navegar desde writer._collection.database.client. Bastan funciones y 2–3 Protocols en las fronteras reales, si ayudan al tipado; no hace falta una interfaz/clase para cada helper, factory genérica ni un “ETL framework”. Un pequeño dataclass de selección/config por run evita defaults de import y kwargs incoherentes. Aceptación: tests conductuales de frontera además de aliases, ownership de conexión/cancelación intacto, ningún cambio de contrato externo o boilerplate sin autorización.

Paso 4 — Escalabilidad: elegir una alternativa ETL, no implementarlas todas.
A) Más conservadora: mantener cursor+fail-closed y límite hard; documentar un catch-up operativo aprobado. Es válido solo si volumen acotado y no se necesita convergencia automática. Subir scan a ciegas no resuelve memoria, retención ni latencia.
B) Recomendada si hay backlog real: paginación keyset determinista por `(status.timestamp, _id)` hasta cutoff inmutable; separar page_size de máximo total de seguridad. Un resultado/corte solo se confirma al completar la ventana; reservoir sampling reproducible o acumulación de IDs/scores, sin persistir evidencia raw. Conservar denominator/exclusions, y no sesgar por seleccionar antes de comprobar elegibilidad. Aceptación: >300 tasks, empates, cambios de batch, retry y error en página N no omiten/duplican tasks ni confirman parcial; memoria/latencia acotadas y población auditable. Índices propuestos por target+state+time+tie-breaker deben contrastarse con explain/DocumentDB real en otra autorización, no proclamarlos existentes.
C) A medio plazo, solo si el coste de recovery lo exige: mejorar productor con task_id↔invocation_id y evidencia durable de llamadas/resultados/contexto temporal. Es cambio runner/API, no refactor local. Un endpoint de evidencia proyectada con autorización API puede centralizar acceso, pero añade contrato/servicio y no vuelve completa una traza inexistente. Event streams/nuevos almacenes no están justificados hoy.

Paso 5 — SDK y observabilidad, sin cambiar la fórmula.
Encapsular en un adaptador ADK1.27.5 los accesos privados (`_judge_model`, `_auto_rater_prompt_template`, `_evaluate_nl_response`) y el parche global de parser. Añadir tests de contrato con el SDK real, sin modelos/red: comprobar prompt formateado, entrada/salida y scores nulos. Persistir versión SDK/política/parser y scope, además del perfil, para trazabilidad. Aceptación: prueba de contenido/shape contra SDK instalado, matriz explícita de compatibilidad y no logging de contenido sensible; no upgrade implícito para “seguir best practice”.

## 9. Contratos y dependencias que preservar

Consume: estado de comando de API/A2A; esquema de `a2a_tasks.tasks`; contrato local de evidence v1 compatible con productor runtime + legacy extensions; eventos de `adk_sessions.sessions` como fallback; configuración de perfiles/targets/entorno; interfaces privadas concretas ADK1.27.5.
Proporciona: JSON del comando (estados/metrics/window/persisted/checkpoint, sin promoción), resultados canónicos AgentEvalResult v4 a API/frontend/lectores históricos, tracking en agent_logs y Events ADK usage para runner/CAS. La atribución de consumo al modelo de la task y cobertura parcial es limitación explícita, no cálculo monetario conciliado.

No se han cambiado esos contratos. Cualquier corrección de semántica passed/scope/privacidad o mejora de instrumentación cross-repo necesita decisión/contrato autorizado; no debe esconderse dentro del refactor SOLID.
