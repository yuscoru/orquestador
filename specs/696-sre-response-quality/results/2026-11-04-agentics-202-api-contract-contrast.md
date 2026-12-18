# Agentics — contraste independiente con contrato API

Received response preserved below. Analysis only; no tests, models or DB exercised. Local note uncommitted pending authorization.

[ANSWER id=696-agentics-202]
mode: ANALYZE

El informe 201 ya fue enviado completo; este es el contraste solicitado con API y precisa qué es bug, política intencional o límite de alcance. Misma base Agentics `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, rama feature/696-sre-response-quality, dirty preexistente sin tocar. Leí el resultado API guardado y contrasté directamente los controladores/helpers relevantes: API HEAD `97d806a364ce16f103417c61ebe7fc26a4961000`; esos archivos NO están en el diff de API. Solo lectura, sin tests/imports/red/DB/escrituras.

## 1. Snapshots mutables: confirmado, implica más que una cuestión de arquitectura

API `api/controllers/control_agents.py:484-505` guarda por `id` con `$set` el Task serializado; `control_inference.py:230-245,280-300` actualiza repetidamente snapshots durante polling y normaliza aliases. `control_playbooks.py:1215-1226` cambia otro snapshot a superseded. No es journal append-only ni aparece versión/CAS de evidencia en esos paths. Concuerdo con API.

En Agentics, `Q/sre_quality/command/log_eval.py:234-238` lee el snapshot que exista al consultar, no “la traza inmutable al instante de finalización”. El corte se basa en status.timestamp, pero no hay garantía de que extensions/source/playbook_name/artifacts no cambien o se hagan visibles después. `to_eval_result` (`:744-748`) comenta que task_id resolverá indefinidamente: API permite borrar tasks (`control_agents.py:697-715`), por lo que esa frase NO es una garantía de conservación/reproducción.

Clasificación: diseño de almacenamiento confirmado + riesgo de reproducibilidad/cursor; no puedo afirmar cuántas tasks reales sufren cambios tardíos sin DB. Recomendación mínima: registrar versión de proyección/lector, instante de lectura y hash de la proyección funcional efectivamente evaluada; task_id + hash permite detectar cambios, NO reconstruir bytes antiguos. Un snapshot reproducible retenido exigiría decisión explícita de privacidad/retención, no copiar raw al resultado v4 durante un refactor. El problema no se arregla por paginar ni por sustituir Mongo por API.

## 2. contextId/context_id y parent: confirmados; el efecto exacto importa

API soporta ambos en lectura (`api/AWS/documentdb.py:1078-1103`) y escribe ambos para playbooks (`control_playbooks.py:896-912,1195-1218`). La identidad de task sigue siendo id; metadata.parent_id es relación entre tasks, no alias del contexto.

Agentics `log_eval.py:234-244` proyecta y extrae SOLO contextId. No proyecta context_id, metadata.parent_id ni metadata.real_task_id. En `native_evidence.py:64` también exige task.contextId.

Esto NO hace que se pierda toda task snake_case al seleccionarla: la query principal filtra metadata target/estado, no contexto. Si su evidencia local es suficiente, puede evaluarse. Lo que pierde es contexto/procedencia y, si necesita recovery, lookup/atribución nativa; un documento context_id-only no se normaliza al contrato que requiere recovery. Por tanto: brecha de compatibilidad real con formas que API admite, no prueba de que los nuevos playbooks —que escriben ambos— fallen hoy.

Mejora mínima autorizable: proyección explícita de ambos aliases y normalizador de identidad; si están ambos y difieren, rechazar recuperación por ambigüedad, no elegir silenciosamente uno. Retener parent_id/real_task_id en metadata de linaje si se necesita auditar selección; no implica enviar hijos al juez.

Detalle adicional: no tomar “model_dump sin by_alias” como prueba automática de serialización HTTP diferente. El SDK A2A local instalado es 0.3.26 (METADATA:3) y `a2a/_base.py:32-38` fija serialize_by_alias=True, por lo que el valor por defecto puede seguir siendo camelCase. API HEAD declara >=0.3.6, no una versión cerrada. Lo verificable es que hay paths explícitos que normalizan ambos y lectores compatibles; no afirmar exactamente qué SDK está desplegado.

## 3. parts.text / root.text y multipart: dos defectos distintos

API `control_playbooks.py:581-591` acepta explícitamente parts[0].text O parts[0].root.text. Eso acredita compatibilidad real del consumidor, no garantiza que todo writer actual produzca ambas formas. SDK local `a2a/types.py:1320-1325` define Part como RootModel: tener atributo Python .root NO significa que toda serialización JSON tenga un wrapper root.

Agentics:
• `extraction/mongo.py:183-194`: final SOLO primer part con text directo; no root.text y no resto del multipart.
• `mongo.py:127-148`: primera user local, todos sus text directos; no root.text.
• `native_evidence.py:74,119-124`: first_user_text(task), solo primer text, comparado con ''.join de todos los text del evento ADK.

Clasificación:
1) Multipart final perdido: bug funcional demostrable si hay más de un text final; no requiere que exista root wrapper.
2) Multipart user llega bien al payload del juez en ruta normal, pero rompe recovery de la MISMA entrada multiparte: bug demostrado por la comparación A vs AB.
3) root.text: compatibilidad histórica faltante ante una forma que API acepta; no afirmar que el SDK actual la emite siempre. Puede causar missing_request/short_response y descartar el caso antes de intentar recovery.

Tests: `tests/test_extract.py:13-29` solo text plano simple. `test_evidence_parity_v2.py:56-65` sí preserva multipart user hasta Invocation, pero NO recovery multipart ni final multipart/root. En las suites ETL buscadas no encontré test que cubra root.text. El parser narrativo aparte sí contempla root.text (`S/tools_workflow_parser.py:414-418`), pero SRE no lo usa y no debe depender de él.

Propuesta: lector canónico de parts que preserve orden, tipo y procedencia por part, compatible con las variantes expresamente admitidas; texto derivado determinista para comparaciones sin perder el array original. No convertir archivos/data parts a texto inventado.

## 4. Artifacts: existen en el contrato, pero omitirlos NO es automáticamente bug del scope actual

API persiste la Task SDK completa sin un proyector de evidencia propio; SDK local `a2a/types.py:1855-1863` incluye artifacts list[Artifact]. API no garantiza que existan, estén completos o sean snapshots inmutables del contenido.

`log_eval.py:234-238` NO proyecta artifacts. `final_answer_from_task` NO los usa. Si una entrega es solo artifact y status.message no tiene un text >40, se excluye antes de scoring. El juez no abre archivos ni S3.

Esto coincide con la evaluación trace-only declarada en `S/README.md:28-32` y está respaldado por `tests/test_construction_trace.py:121-138`: explícitamente no importa lectores de artefactos. `construction_trace.py` verifica relaciones e informes de tools (handles/save/refs/counts), NO bytes/validez/contenido final del DOCX.

Clasificación: límite intencional de método para artefactos externos; brecha de cobertura si el producto quiere evaluar la entrega completa. No recomendar ahora descargar todos los artifacts ni certificarlos con un save ok. Conviene distinguir output no textual/no soportado de “respuesta corta”, declarar scope=status text + trace registrada y conservar metadata de artifact seleccionada solo si se autoriza. Cualquier evaluación del archivo real es carril independiente con controles de permisos, formato, tamaño, retención y coste.

## 5. Placeholder/source y preprocessing hermano: API y selección actual son coherentes

API `control_playbooks.py:896-912`: placeholder id propio, source=playbook_invoke, submitted, sin timestamp; `:1178-1226`: task real por OTRO id, ambos context aliases y source=playbook_invoke, placeholder superseded con metadata.real_task_id. `:1191-1204` dice y hace preprocessing hermano: comparte contexto, source=playbook_preprocessing, NO parent_id nuevo. Error del placeholder (`:965-982`) también puede carecer de timestamp. GET task puede seguir superseded→real (`control_agents.py:579-599`).

Agentics `extraction/mongo.py:175-180`: playbook requiere nombre + source=playbook_invoke + completed. Eso excluye correctamente placeholder superseded y preprocessing; no contar “todas las tasks de contexto” como ejecuciones independientes del playbook. Dedup por task id (`log_eval.py:245-248`) preserva tasks distintas del mismo contexto. Mantenerlo.

Dos límites adicionales:
• El contador failed de measure añade el intervalo por status.timestamp (`log_eval.py:667-670`); un fallo local del placeholder sin timestamp no entra. Por tanto failed_tasks NO es el total de fallos E2E de invocación del playbook. Es cobertura de tasks failed que satisfacen esa query temporal.
• `_is_playbook_root` admite metadata.source ausente si agent=callagent-orchestrator+playbook_name (`log_eval.py:94-102`), pero la query Mongo de playbook exige source=playbook_invoke. Esa rama de compatibilidad no recupera mágicamente roots source-less a través del extractor normal. Algunos mocks no filtran query; un test unitario del helper no prueba esa elegibilidad end-to-end.

Tests: `test_extract.py:38-45` fija filtro source/completed; `test_log_eval.py:102-110`/`test_target_history.py:116-122` conservan tasks diferentes del mismo contexto. No encontré fixture integrada de placeholder→real+preprocessing hermano con consultas/proyección fieles a Mongo y timestamp faltante. Añadirla, sin LLM ni DB.

## 6. complete=True con cero evidencia: confirmar hecho sin llamar bug a una decisión de scope

Confirmado: `sre_eval/evidence.py:126-198` parte de calls/results vacíos y devuelve complete=not issues. `evidence_projection.py:267` repite ese significado. Sin extensions parseables, issues=[] y complete=True. `log_eval.py:268-269` hace recovery SOLO si complete=False; por ello cero extensions puede NO intentar una sesión nativa aunque la hubiera.

Esto está parcialmente intencionado y testeado: `test_native_evidence.py:176-181` exige que un orchestrator que solo tiene una tool interna filtrada por rol quede complete=True y sin eventos. `test_tool_inventory_context.py` protege que ausencia de observación no se convierta en “agente no tiene herramientas”. No imponer recovery universal ni declarar todas las respuestas tool-less inválidas.

Lo que no está demostrado por ese booleano: integridad/exhaustividad del runtime, todas las dependencias, todo el output o suficiente grounding para todas las métricas. Los casos con pérdida TOTAL de instrumentación son indistinguibles de no haber usado herramientas; no hay una pareja huérfana que dispare recovery. Es riesgo/contrato de completitud insuficiente, no bug semántico automático de cada caso vacío.

Mínimo: distinguir correlation_complete de coverage={observed, declared_no_calls, unknown} con procedencia del productor. Mientras no exista marcador de cierre/cobertura, unknown, sin inventar llamadas. La decisión de consultar fallback para unknown debe ser política explícita y respetar costo/atribución, no leer sesiones indiscriminadamente.

## 7. Saneado normal vs nativo: inconsistencia confirmada y explícitamente anclada en tests

Ruta normal: `EvidenceProjection.tool_records:58-76` conserva event.arguments/output; `log_eval.py:318-337` no sanea query/answer/records del juez. Es intención documentada de evidence-parity-v2.
Ruta nativa: `native_evidence.py:172-180` sanea args Y response con sanitize_arguments antes de crear overlay; la información ya no puede recuperarse después en tool_records. Test `test_native_evidence.py:36-47` lo EXIGE: assert 'hidden' not in json.dumps(overlay), fixture args.password='hidden'. Parity v2 (`test_evidence_parity_v2.py:34-40`) exige args anidados sin filtro en la ruta normal, pero no compara ambas fuentes para el mismo caso.

Conclusión: no es una sospecha: hay dos políticas de payload según procedencia. Es defecto respecto de una promesa GLOBAL de “args/results íntegros”, pero el saneado nativo es comportamiento deliberado/testeado y no debe borrarse como limpieza estilística. Elegir contrato único funcional/credenciales requiere decisión de seguridad. Preservar campos no credenciales y marcar qué se retiró/por qué puede ser compatible con paridad funcional, pero NO con identidad byte-a-byte; nombrarlo con precisión. Nunca inferir argumento originalmente vacío de uno redactado.

También preciso una limitación de tests citada en 201: `test_log_eval.py:128-139`, pese a llamarse test_judge_receives_both_final_response_and_publication_request, NO llama al juez ni a score_executions. Comprueba answer + metadata de entregable, y afirma tool_records==[] porque su fixture solo tiene call sin result. No demuestra que el contenido publicado haya entrado como salida de segmentación ADK. `test_evidence_contract.py:171-195` aplica redacción manual EN EL TEST antes de build_invocations; no prueba que la ruta productiva actual la aplique. Son tests útiles para su propiedad concreta, no evidencia de garantías adicionales.

## 8. Target-local vs E2E: mantener dos preguntas distintas

Target-local (actual): “¿la respuesta de ESTA task respeta SU solicitud recibida y SUS resultados observados?” Individual ve sus dependencias; raíz orchestrator/playbook ve delegaciones root y respuestas que recibió, NO internals de hijos, ni preprocessing hermano que no recibió. Preservar `test_evidence_contract.py:58-68`.

E2E (no implementado por este motor): “¿la invocación del playbook produjo el resultado global esperado, incluyendo preprocessing, ejecución raíz, delegación, fallos/entregas?” Su unidad es una ejecución correlacionada, no contextId aplanado. Necesita placeholder/real_task_id, hermanos por source, jerarquía parent_id, tiempos/identidades y cierre/cobertura. Se puede auditar fuera del juez local; no trasladar a la raíz observaciones que nunca vio ni darle una responsabilidad retrospectiva ficticia.

Un dato de preprocessing solo puede usarse como input histórico del target si existe vínculo probado a lo que este RECIBIÓ, no por ser vecino del mismo contexto. Un child interno puede servir en una evaluación E2E o del propio child, no como grounding retroactivo automático del root. Ninguna recomendación de 201 presupone hacerlo.

## 9. Ajuste de prioridad para el plan de refactor

Primero fixtures de contrato realista (incluida proyección/query, porque los fake collections actuales suelen devolver docs completos e ignorar filtros). Después normalización mínima de aliases/parts + correcciones recovery multipart/temporal + validación de scores nulos. En paralelo decisión escrita de scope/completitud/privacidad. Mantener exclusión placeholder/preprocessing y no abrir artifacts. Solo después separar funciones en packages existentes.

No pediría un nuevo endpoint ni un árbol completo al juez para resolver nada de esto. Un normalizador de TaskSnapshot y un EvidenceProjection con alcance/procedencia explícitos, más lectores inyectados simples, bastan para mejorar el ETL local sin sobrediseño SOLID. No se modificó ningún contrato ni archivo.
