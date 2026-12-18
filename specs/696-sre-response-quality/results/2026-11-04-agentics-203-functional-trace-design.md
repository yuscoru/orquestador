# Agentics — diseño de traza funcional (no implementado)

Received `[ANSWER id=696-agentics-203]`, preserved below. This is design analysis, not an existing evaluation trace. User's immediate priority remains existing-files inventory (`696-agentics-204`) without product edits/models/DB. No implementation authorization inferred. Local uncommitted record.

[ANSWER id=696-agentics-203]
mode: ANALYZE

## Base, alcance y conclusión

Leí completo `TRACE-REQUIREMENTS-DRAFT.md`. Revalidado Agentics HEAD `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, rama `feature/696-sre-response-quality`; dirty preexistente igual: README raíz/targets.json modificados y untracked. Los módulos analizados no tienen diff. SDK local acreditado por METADATA: ADK1.27.5, google-genai1.75.0, LiteLLM1.82.6 en `agents/callagent-orchestrator/.venv/lib/python3.12/site-packages/`. No acredita versiones del despliegue. Ningún import/test/modelo/red/DB/escritura/restart/commit/ADO ejecutado.

Sí es viable una TRAZA FUNCIONAL COMPLETA DE LAS FRONTERAS OBSERVABLES, con exclusiones declaradas. No es viable prometer bytes íntegros de todo lo enviado al proveedor, todas sus respuestas/candidatos, sus retries internos ni sus políticas ocultas. Hashes solos NO satisfacen lo pedido. Deben conservarse contenido funcional saneado, políticas efectivas y resultados completos, en un sink nuevo protegido y opt-in; tracking/v4 actuales no deben convertirse en almacén de prompts.

Abreviaturas: Q=`tools/sre-response-quality/`; SDK=`agents/callagent-orchestrator/.venv/lib/python3.12/site-packages/google/adk/`.

## 1. Fronteras exactas de captura

### A. Entrada REAL al evaluador ADK

`Q/sre_quality/command/log_eval.py:441-457`, en `_score_with.score_one`, dispone de la Invocation que se pasa literalmente a `evaluator.evaluate_invocations([invocation])`. Capturar inmediatamente antes, no reconstruirla después desde tasks.

Vista funcional: invocation_id seguro/ref, user_content con roles/parts ordenados, final_response, intermediate_data/InvocationEvents con author/calls/results/IDs correlacionados, creation_timestamp, rubrics, app_details/instructions/declarations, incluyendo None y listas vacías. Declarar expected_invocations=None y conversation_scenario=None, porque esta ruta NO crea EvalCase/SessionInput/replay. El input de hallucinations se construye aparte (`log_eval.py:557-561`) mediante grounding_output: capturarlo separado del quality input, aunque muchas veces tengan el mismo texto.

Añadir como sidecar de procedencia la proyección funcional ANTES de convertirla a Invocation: scope/rol, tool_records y metadatos de correlación/completitud/publicación (`log_eval.py:318-351,526-540`). Kind/order/isError y otra metadata no sobreviven todos como campos homólogos en Invocation; deben distinguirse del contenido realmente entregado a ADK. Casos saltados por evidence_incomplete producen evento skipped con razón, NO una Invocation o respuesta inventada.

No volcar session.state ni la sesión de SystemAgent. La frontera solicitada es el motor de evaluación y sus jueces, no todos los objetos del servidor ADK/A2A.

### B. Política stock, custom y plantilla compuesta

Capturar en la factory de cada evaluator ANTES y DESPUÉS de `configure_*_policy` y de instalar parsers (`log_eval.py:546-554,580-592`), desde la instancia realmente usada; no solo leer un fichero de documentación.

Composición actual exacta, `Q/sre_quality/evaluation/judge_policy.py:197-223`:
• segmenter = SEGMENTATION_POLICY + OUTPUT_POLICY + '\n' + stock_segmenter;
• validator = VALIDATION_POLICY + RELIABILITY_POLICY + OUTPUT_POLICY + '\n' + stock_validator;
• quality = OUTPUT_POLICY + RELIABILITY_POLICY + stock_quality + '\n' + QUALITY_REVIEW_POLICY.

Stock real: `SDK/evaluation/hallucinations_v1.py:54-208` (segmenter y validator, con ejemplos y placeholders) y `rubric_based_final_response_quality_v1.py:37-229` (plantilla quality con ejemplos). La stock quality empieza con `SPECIAL INSTRUCTION: think silently. Silent thinking token budget: 10240 tokens.` Es TEXTO de política y debe verse en la traza, no es evidencia de que se haya configurado o aplicado ese presupuesto en el proveedor. No solicitar/capturar razonamiento privado para verificarlo.

Guardar: plantilla stock efectiva, bloques custom exactos y orden, plantilla final efectiva, versiones/hashes de fuente, nombre/clase evaluator, policy1.12.0, output policy1.0, perfil+override final y rúbricas ANTES/DESPUÉS de fold_accents (`adk_scoring.py:253-293`). Así se explica tanto el criterio humano original como el texto que ADK emplea para emparejar veredictos. El prompt final formateado se captura en C; NO volver a llamar format_auto_rater_prompt solo para obtenerlo: ese método muta effective_rubrics.

### C. Cada LlmRequest efectivo al adaptador del juez

Punto mínimo universal de esta ruta: proxy por instancia en `evaluator._judge_model.generate_content_async(request, **kwargs)`, como el TrackedJudge actual, pero sink funcional separado. Los callbacks/plugins generales del LlmAgent no bastan: estos evaluadores llaman directamente a su modelo, no pasan por el flujo de SystemAgent.

En SDK1.27.5, requests salen de:
• `evaluation/hallucinations_v1.py:501-518`: segmenter con prompt formateado en UN Content role=user;
• `:533-552`: validator con contexto+sentencias parseadas en UN Content role=user;
• `evaluation/llm_as_judge.py:138-155`: quality formatea una vez y reutiliza LlmRequest entre muestras.

Capturar una COPIA FUNCIONAL SANEADA al entrar al adaptador, antes de delegar/mutaciones: model, contents completos/roles/parts públicos, config.system_instruction (incluso None), parámetros de generación/response schema/safety/tool declarations pertinentes, retry policy permitida, kwargs stream efectivo y marca de campos explícitos/default/unset. No asumir que las políticas son un system message: hoy los bloques principales están dentro de user text; system_instruction es None salvo configuración adicional.

No serializar tools_dict, objetos de clientes/credenciales, live-connect state, caches de contenido, previous interaction state, http_options completo, extra_body arbitrario ni headers. `SDK/models/llm_request.py:50-111` contiene más que un prompt y un model_dump indiscriminado no es una política de seguridad. Config pública permitida se selecciona por schema; campos nuevos/desconocidos generan omission manifest, no repr genérico.

### D. Respuesta pública por llamada y cada yield consumido

En el mismo proxy, por CADA LlmResponse que realmente cruza hacia el evaluador: content público con roles/parts, model_version, finish_reason, partial/turn_complete/interrupted, usage y error_code/error_message públicos saneados; metadatos públicos adicionales solo con schema/redacción explícita. Mantener el índice de yield/chunk, no concatenar destructivamente ni deduplicar yields por igualdad. Mantener también cierre normal/consumer_closed/cancelled/exception, sin volcar repr/traceback del SDK.

Límite esencial: hallucinations hace `__anext__()` UNA vez dentro de Aclosing, después parsea y cierra (`:517-525,551-559`). Quality itera las respuestas emitidas dentro de cada muestra (`llm_as_judge.py:153-174`). Capturar TODO LO CONSUMIDO POR ADK, NO drenar el resto del generador “para completar traza”: cambiaría consumo, gasto, errores y evaluación. En producción actual stream=False y TrackedJudge rechaza stream=True (`eval_tracking.py:269-275`); no activar streaming para instrumentar. Una respuesta puede tener varios parts sin ser varios chunks.

Además LlmResponse ya es proyección: `SDK/models/llm_response.py:28-31,155-203` toma primer candidate en su factory. No es la respuesta HTTP completa del proveedor ni todas sus alternativas. Si finish_reason no llega al LlmResponse, registrar null, no inventar STOP.

### E. Parsing y resultados antes de la reducción SOAR

Hallucinations: aprovechar el wrapper por instancia ya existente `capture_hallucinations` (`Q/.../judge_diagnostics.py:32-83`) alrededor de `_evaluate_nl_response(response,context)`: capturar inputs efectivos, score y detail devuelto ANTES de descartarlo/reducirlo. Ese detail es validation_results JSON, o una razón de no evaluación/error que hoy se pierde al no ser lista JSON. La lista de sentencias que el segmenter produjo y el validator RECIBIÓ está en el LlmRequest validator real; conservarla como artefacto de parsing, no reejecutar un parser distinto y llamarlo salida nativa. Si no hubo validator, conservar el resultado nativo `No sentences produced`/error saneado y no fabricar la fase ausente.

Quality: envolver por instancia el parser existente y `convert_auto_rater_response_to_score`, guardando RubricResponse/property/rationale/score y AutoRaterScore por respuesta/muestra. Si se desea observar exactamente la normalización, colocar un observador dentro del `_BulletTolerantParser` (snapshot del resultado nativo antes de que este mute property_text) y otro al salir; NO invocar el parser dos veces. Observar `aggregate_per_invocation_samples(samples)` con su lista real y resultado de mayoría permite conservar cada voto que luego desaparece. El texto Evidence: de la respuesta pública no se conserva en RubricScore nativo: por eso también hace falta D.

No introducir otro monkeypatch global para trazar parsers. El parche global `install_hallucinations_parser` YA existe (`adk_scoring.py:238-250`): registrar que está aplicado, su versión/fuente y el resultado efectivo observado. No cambiar fallback/parsing ni corregir los bugs hallados mientras se añade observación. Si se necesita identificar cuál rama del parser global se ejecutó exactamente, un hook ContextVar mínimo en ESE adaptador existente es opción revisable; sin él, etiquetar rama unknown y conservar raw público+resultado, no deducirla como hecho.

### F. EvaluationResult ADK COMPLETO

Insertar captura inmediatamente después de `await evaluator.evaluate_invocations(...)`, ANTES de `per_invocation = ...[0]` (`log_eval.py:456-469`). Hoy ese punto descarta gran parte del objeto.

Schema público real `SDK/evaluation/evaluator.py:33-54`:
• overall_score, overall_eval_status;
• TODOS per_invocation_results: actual_invocation, expected_invocation, score, eval_status, rubric_scores con ID/score/rationale;
• overall_rubric_scores.

Preservar None, listas vacías y enum name+value. En este SDK EvalStatus es PASSED=1, FAILED=2, NOT_EVALUATED=3 (`eval_metrics.py:37-40`): no convertir un 3 en False, ni omitirlo como campo vacío. Si la llamada lanza excepción, no existe EvaluationResult: evento failure separado, no resultado reconstruido con score0.

Las invocations anidadas duplican inputs sensibles. Almacenarlas como refs a su vista saneada capturada en A, con materialización/lógica equivalente de todos los campos (incluidos nulos), es válido; no dejarlas solo como hash. Para contenido protegido esto sigue siendo representación completa del schema público, con redacciones/exclusiones explícitas, no bytes raw del objeto.

### G. Transformación SOAR posterior

Capturar además:
• mapping metric/per-case y unavailable/missing rubrics (`log_eval.py:566-614`);
• antes/después del override determinista de credenciales (`:623-630`), si la rúbrica existe; en perfiles actuales de calidad normalmente no se aplica: evento no_op con razón, no ficticio cambio de score;
• CaseScore completo público, entrada/salida reales de aggregate_window (`:690-715`), serializer v4 (`:723-841`), y resultado de clasificación/checkpoint de `command/runner.py:157-194,228-257`;
• estado persistencia/reportado como observación, sin convertir un trace flush exitoso en score persistido.

Importante: el override modifica rubric_scores del CaseScore pero NO recalcula automáticamente el metric score ADK ya recibido. La traza debe mostrar esa separación actual, no “arreglarla”. `Summary.passed`, UiDetailCase.passed=True y passed=null del comando son valores de capas diferentes; guardarlos con origen y no homogeneizarlos para hacerlos parecer un único veredicto.

## 2. Defaults y fórmulas: qué es código y qué es prompt

El artefacto policy debe incluir valores efectivos Y procedencia, no una política inventada a partir de los comentarios:

• JudgeModelOptions stock (`SDK/evaluation/eval_metrics.py:69-97`): judge_model default gemini-2.5-flash, num_samples default5, judge_model_config=None. SOAR `_judge_options` lo cambia a modelo de perfil/ruta openai y num_samples3 (`adk_scoring.py:196-209`). Esos son los efectivos, no los defaults stock que quedaron anulados.
• HallucinationsCriterion.evaluate_intermediate_nl_responses default=False (`eval_metrics.py:142-158`), no modificado en nuestra factory. Por ello solo la final response actual se segmenta; no se valida cada argumento de publicación como salida.
• Config de generación vacía no significa temperature0/seed fijo. Esos campos están None por defecto en google-genai. Defaults finales del proveedor desconocidos deben figurar unknown, no inventarse.
• ADK añade retry_options si faltan: attempts7, delay5s/max120s/base2 y status408/429/500/502/503/504 (`SDK/evaluation/_retry_options_utils.py:25-58`). Eso es configuración visible de retry, NO prueba de siete intentos ni de que el adaptador concreto la aplique literalmente.
• Hallucinations segmenta por tags, parsea labels y hace mean: supported/not_applicable=1; unsupported/contradictory/disputed=0; desconocidas no cuentan; sin scores→None. Media de pasos y después de invocations con score (`hallucinations_v1.py:223-255,561-577,678-758`). num_samples3 NO crea tres llamadas de segmentación/validación: esa opción no se itera en esta clase.
• Quality stock parser yes/no/None (`rubric_based_evaluator.py:64-89`); folding/viñetas propios; mayoría por rúbrica con empate negativo, conserva un no-score si no hay votos válidos (`:153-205`). La rationale de mayoría es la primera de la clase ganadora, no todas las rationales ni una nueva síntesis. Resumen overall tiene rationale genérica agregada (`:249-276`). De ahí el requisito de guardar D/E por muestra.
• SOAR agrega distribuciones/SEM/percentiles/by_rubric/security y estado operativo, y observation_metrics no determina promoción. Fórmulas y reglas son código: registrar clases/funciones, versión/hash de archivos y parámetros, no afirmar que el modelo recibió todo ese código como instrucciones.

## 3. Qué YA se captura y qué falta

YA:
• `eval_tracking.py:113-189,245-352`: IDs operativos, ventana/selection, counts, duración, llamadas lógicas, usage/cobertura y cancelación; excluye contenido por diseño.
• `adk_scoring.invocation_payload_trace:137-172`: shape y digests de user/final/tool events, no texto, políticas efectivas, todo AppDetails ni request del modelo.
• `judge_diagnostics.py`: algunas rationales/sentences/labels/excerpts redactados y hashes/spans del contexto/respuesta, después de parser; NO segmenter raw, requests/config, todos los votos de rúbricas ni EvaluationResult entero. Errores detail no JSON se reducen a detail_unavailable.
• v4 persiste métricas/diagnósticos seleccionados, no actual_invocation.

FALTA para satisfacer la solicitud: A completo funcional, B con stock+custom+compuesto, C cada request efectivo, D todo público consumido, E por muestra/fase, F entero y G trazable. Extender solo hashes, añadir DEBUG o serializar el CaseScore no lo satisface.

## 4. Correlación y adaptación mínima, sin copiar el motor SDK

Esquema propuesto `sre-functional-trace/1`:
Envelope: trace_id (sesión de captura), eval_run_id por target, system_task_id/context_id cuando existan, historical_case_task_id, target/type, metric, evaluator_instance_id, adk_invocation_ref, logical_call_id, nl_step_id, stage, sample_request_ordinal, sample_result_ordinal, yield_index, event_id/parent_event_id/sequence, UTC+monotonic, sdk/policy/schema versions, payload_ref, redaction_manifest_ref.

Artefactos tipados: invocation, projection_context, stock_template, custom_policy, composed_template, evaluator_config, llm_request, llm_public_response, parser_output, sample_score, sample_aggregation, adk_evaluation_result, soar_case_transform, soar_window_result, persistence_outcome, trace_manifest.

Manifest: selection solicitada/real, límites, capturados/omitidos por frontera, lost/overflow/sink_failure/cancelled, redacciones por JSON pointer+razón, estado started/complete/incomplete, expires_at y cobertura explícita logical_ADK_boundary (no wire/provider-internals). Completo solo si todas las fronteras esperadas POR EL FLUJO REAL están registradas; validator no ejecutado por no-sentences no es dato perdido si está justificado.

Implementación mínima razonable:
1) nuevo módulo de observación funcional (sink/serializer/context), desactivado sin coste de serialización cuando off;
2) hooks en factories + `_score_with` para A/B/F, y wrappers por instancia E;
3) proxy de juez para C/D, compuesto UNA vez con TrackedJudge; ContextVar solo de IDs/etapas para compartir logical_call_id y no duplicar usage/tracking. Ningún contenido viaja a `EvalTracking.emit`;
4) hooks ligeros después de transformaciones existentes para G.

Etapas no deben deducirse solo por “la primera llamada es segmenter y la segunda validator”. En1.27.5 no hay callback oficial que entregue stage/sample. Un wrapper `_evaluate_nl_response` por instancia establece step_id y conserva response/context; el proxy clasifica la request real por igualdad con la plantilla segmenter efectiva formateada y por coincidencia/recomposición verificada de validator con ESE contexto y su bloque sentences. No hace falta copiar `_evaluate_nl_response` ni volver a parsear para evaluar. Si no reconoce forma inequívoca, stage=unknown y traza incompleta para ese requisito, sin cambiar el score. Quality se identifica por clase/metric; sample_request_ordinal cuenta llamadas reales y se vincula al resultado real de parser/aggregator, no al presupuesto teórico. Una llamada puede producir más de un sample_result si el SDK consume varios yields; conservar ambas numeraciones.

Usar refs para evitar almacenar cinco veces inputs/templates idénticos dentro del mismo trace. Dedup solo blobs saneados; cada llamada/evento conserva identidad independiente aunque el texto sea idéntico. IDs que puedan incorporar `__thought__`/firmas se sustituyen por aliases locales coherentes; nunca exportar la firma ni el ID compuesto crudo. No usar hashes públicos de secretos excluidos como si fueran redacción segura.

## 5. Seguridad y límites de observabilidad

Serializer positivo y tipado, antes de colas/sinks:
• excluye credenciales, cabeceras, auth, estado de sesión/entorno/cliente, thought_signature, provider_specific_fields/extra_content no permitidos, partes protocolarias thought=True y private reasoning;
• sanea secretos en texto/estructuras JSON embebidas/URLs firmadas y declaraciones/config; no solo claves top-level;
• SÍ conserva respuesta pública, Evidence/Verdict y Rationale solicitadas por el evaluador; no confundir rationale pública con reasoning_content del proveedor;
• conserva la instrucción stock “think silently” como texto de policy, pero no pide ni captura su ejecución interna;
• declara cada exclusión/redacción y que la vista no es byte-for-byte; no persiste un dump original en temporal “para después redactar”.

Caso delicado real: LiteLLM convierte provider reasoning en Part(thought=True), `SDK/models/lite_llm.py:349-408,1540-1569`, mientras helpers de evaluación get_text_from_content concatenan p.text sin comprobar thought. Si esos parts llegan, la vista de trace DEBE omitirlos y declarar que no conserva ese fragmento del input al parser. Instrumentación no debe alterar lo que el evaluador consume para corregirlo; sería cambio funcional separado. Nunca prometer reconstrucción byte-a-byte de un parser que recibió contenido privado excluido.

No hay sanitizador genérico que garantice detectar toda credencial arbitraria en texto libre. Excluir canales estructurados conocidos, patrones, valores secretos conocidos disponibles sin leer session.state, probar canarios y declarar cobertura de redacción; mantener contenido funcional como dato sensible aun saneado. Si una pieza no puede tratarse con la política acordada, no persistirla y marcar límite; no declarar completitud integral.

Otro riesgo verificado: NO habilitar DEBUG como “trace”. `S/agent.py:42` usa basicConfig(DEBUG); SDK LiteLlm llama `logger.debug(_build_request_log(request))` (`lite_llm.py:1897-1941,2102`) con texto del request. Antes de un piloto autorizado hay que verificar configuración real y supresión de loggers de contenido ADK/LiteLLM/HTTP; no puedo garantizar ausencia de logs paralelos desde el diseño del sink. No cambiar logging global por caso con usuarios concurrentes. Si requiere tocar boilerplate/config de runtime, aprobación correspondiente.

Distinción importante: `LiteLlm.generate_content_async` modifica/convierte request y combina mensajes/config/argumentos adicionales/headers antes de acompletion (`SDK/models/lite_llm.py:2086-2136`). La captura C es entrada lógica al adaptador, no wire posterior. Un segundo hook instance-local en llm_client.acompletion podría observar argumentos transformados SANEADOS en el futuro, pero no es mínimo ni ve todos los transformadores/routing/retries HTTP. No lo llamaría wire trace, ni registraría headers/api_key/kwargs completos. Políticas internas del gateway/proveedor, candidatos filtrados y reintentos internos no observables quedan unknown.

## 6. Dos sinks protegidos opt-in, con bounds y TTL

Ambos fuera de agent_logs/stdout/v4/Git para CONTENIDO; solo trace_id/status/códigos/counters sin contenido pueden aparecer como metadata operativa. Opt-in explícito por run, targets/casos exactos autorizados, no parámetro libre que elija path/URI de exfiltración.

A) Bundle local protegido fuera del repo — opción mínima recomendada para primer piloto.
Directorio absoluto preconfigurado en volumen privado 0700, run directory aleatorio 0700, ficheros0600, creación O_EXCL/O_NOFOLLOW, sin seguir symlinks, blobs/eventos+manifest; cifrado del volumen o cifrado por bundle con clave runtime no serializada y acceso solo del rol operador autorizado. Nada en /tmp compartido ni ruta del workspace. Escritor secuencial con cola acotada de vistas YA saneadas; lector autorizado que verifica expiración. TTL propuesto24h + sweeper externo efectivo al proceso (incluye runs incompletos/rotaciones); cerrar proceso no basta para garantizar borrado. Esta opción no presupone servicio HTTP nuevo.

B) Object storage privado dedicado, NO artifacts públicos.
Prefix/bucket exclusivamente de trace con IAM mínimo, TLS, cifrado KMS, sin ACL pública/listado global/URLs presignadas persistidas. Objetos por lote inmutable y manifest, IDs opacos, escritura condicional/idempotente; ACL/identidad del lector independiente. TTL lógico24h exigido por lector + lifecycle para borrado físico (versiones antiguas/delete markers/incomplete multipart también), reconociendo borrado lifecycle eventual. Si se necesita expiración física estricta a una hora, hace falta controlador/garantía adicional: lifecycle no basta. Requiere autorización/infra/retención y contrato de acceso; no está ya implementado por esta propuesta.

Bounds iniciales para aprobar/configurar, NO hechos existentes: máximo3 casos explícitos de un target por trace,20 llamadas lógicas por caso,2MiB por evento,16MiB por caso,64MiB por run,8MiB de cola saneada, timeout de escritura/flush acotado. Si un artifact supera límite, no truncarlo silenciosamente: omitirlo como unidad con tipo/tamaño/razón y manifest incomplete; la evaluación sigue con su input original. Reservar cuota para manifest/cierre. TTL24h desde inicio, sin prórroga implícita por retry. Se pueden ajustar cifras, pero deben estar acordadas antes de activar contenido.

## 7. Fallos, cancelación, concurrencia y paridad

Modo recomendado para “no cambiar evaluación”: best-effort de TRACE, NO best-effort de scores. Error de sink/sanitización/cola/size detiene captura de contenido o registra omisión, marca trace incomplete y deja al evaluador operar igual. No lanzar TrackingUnavailable nuevo por fallo de trace, no cambiar checkpoints/estados/umbrales/casos ni repetir llamadas para recuperar contenido. Un modo trace-required que aborta evaluación es posible, pero sería política explícita diferente y no puede venderse como observación transparente.

La tarea escritora solo recibe snapshots saneados, no referencias mutables al LlmRequest: quality reutiliza la misma request y el adaptador puede mutarla. No mantener todo raw en memoria hasta el final. Cola no bloqueante acotada; writer acotado; flush final con plazo, sin dejar tareas huérfanas. La latencia/uso de CPU puede cambiar: paridad significa mismos mensajes/consumo lógico/scores/estados, NO tiempo idéntico.

Preservar BaseException/CancelledError/GeneratorExit y cerrar/cancelar exactamente una vez el generador delegado sin pedir más yields. `consumer_closed` después de primera respuesta en hallucinations no es fallo del proveedor. `_score_with` ya cancela/drena siblings (`log_eval.py:486-495`); trace no crea evaluaciones adicionales ni impide ese drenaje. Tras SIGKILL puede faltar cierre: started sin complete se interpreta incompleto; no se promete un último registro durable imposible.

ContextVars por run/evaluator/step y reset en finally; secuencia por stream, orden parcial con parent IDs, no orden global temporal ficticio. Un writer por trace, IDs idempotentes para retries de escritura, llamadas nuevas nunca deduplicadas aunque tengan mismo prompt. Uso/token accounting continúa SOLO por TrackedJudge; no reenviarlo desde proxy funcional ni recontar chunks cumulativos.

## 8. Tests mínimos sin red/LLM, y aceptación

No ejecutados ahora. Bases existentes: `tests/test_judge_policy.py:20-48,90-135` usa evaluadores ADK reales con jueces sintéticos y verifica prompts+majority; `test_judge_diagnostics.py` verifica detalles/nulos/privacidad/concurrencia; `test_eval_tracking.py:85-142,145-171` verifica acumulativos, aclose y cancelación.

Añadir:
1) mismo SDK/inputs/juez determinista, trace OFF vs ON: comparar secuencia de requests EFECTIVOS recibidos por el fake delegate, objetos originales sin mutaciones por trace, número de calls/yields/close, resultados ADK completos+CaseScore+agregado/comando, usage una sola vez. Normalizar solo IDs/timestamps ya aleatorios para comparación; no ocultar diferencias de contenido.
2) stock+custom: capturar instancias reales y verificar composición exacta de tres templates, orden, que no duplican policy, config/defaults efectivos, stock think-silently preservado como texto, bloques de authored output intactos, folding de rúbricas y system_instruction None vs explícita.
3) hallucinations: segmentación+validator reconocidos por request real, múltiples NL steps si criterio lo pide en fixture, no-sentences=>sin validator, JSON fallback, label desconocida, fallo antes/después de yield, None/NOT_EVALUATED; no invocar el modelo otra vez para trazar.
4) quality3 muestras con votos distintos+acentos/viñetas; guardar cada raw público/parser/sample/majority y rationale correspondiente; scoreNone/unmatched rubric; EvaluationResult con overall_rubric_scores y nested actual/expected invocations+nulos. No modificar el bug de null-score del informe201 en esta misma tarea.
5) generador que falla si se pide un segundo yield tras consumidor single-response; probar aclose/CancelledError/sibling failure y ausencia de tareas escritoras huérfanas. No activar streaming nuevo; para un proxy aislado, comprobar que múltiples yields permitidos mantienen orden/identidad sin concatenarlos.
6) canarios en nested tool args/results, JSON en strings, URLs firmadas, headers/config extras/errors; thought=True/thought_signature y IDs con __thought__; públicas Rationale/Evidence sí se conservan; no raw en queue/sink alternativo/agent_logs/stdout/v4. Probar error de sanitizer sin repr de objetos.
7) bounds/overflow/read-only/missing sink/TTL con reloj y sink falsos, final manifest incompleto correcto; dos runs y casos concurrentes no cruzan payloads; dedup de blobs no fusiona calls; TTL de bundles parciales.
8) exactitud de materialización EvaluationResult desde refs saneadas: ningún score/status/rationale público/null perdido por reducir al primer per_invocation_result.

Aceptación: el usuario puede recorrer input ADK → plantilla stock/custom/compuesta → cada request lógico → cada respuesta pública consumida → parsing/voto → EvaluationResult íntegro → transformación SOAR, con redacciones y omisiones visibles. Si solo hay hashes o falta una frontera sin razón, NO es full trace. No se garantiza wire/provider interno ni reproducción determinista del LLM.

## Decisiones necesarias antes de implementar

Aprobar: nombre/alcance de traza funcional; lector y sink; límites/TTL/borrado efectivo; política best-effort de captura; contrato de redacción/IDs/razonamiento privado y cómo comunicar incompletitud; versión SDK validada y configuración de logging segura. Con eso, spec/plan/tasks incrementales. No hace falta refactor general, upgrade ADK ni cambiar formulas/prompts para instrumentar. No se ha escrito ningún archivo ni cambiado producto/contratos.
