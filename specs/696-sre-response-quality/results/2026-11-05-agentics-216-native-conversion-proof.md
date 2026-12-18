[ANSWER id=696-agentics-216]
mode: ANALYZE
operation: USER_AUTHORIZED_READ_ONLY_EMPIRICAL_PROOF_NOT_IMPLEMENTATION
status: COMPLETED — SDK CONVERSION RAN / PASSED

**Prueba empírica realizada:**22 Events nativos reales del root se validaron con ADK1.27.5 y se pasaron al MISMO `google.adk.cli.utils.evals.convert_session_to_eval_invocations` que usa Web. Produjeron **1 Invocation,20 eventos intermedios,10 calls+10 responses con IDs nativos conservados y final de15.882 caracteres idéntico al publicado en el Task**. No se ejecutó agente, herramienta ni juez.

## 1. Lecturas reales realizadas y límites

Usé exclusivamente MONGO_URI ya presente en el proceso y CA existente `/etc/global-bundle.pem`, TLS con validación, sin mostrar URI/credenciales ni leer claves de proveedor/modelo. No hizo falta otro entorno ni retry de conexión.

**5 consultas read-only completadas**, todas acotadas por identidad exacta:
•2 agregaciones a `a2a_tasks.tasks`, `$match id=540e19cf-6241-4444-9378-402a0bbd08f5`: primero identidad/contextos/timestamps/owner-presence; después texto de user/final y SOLO extensiones funcionales tool_call_id, filtradas en servidor. No configuration/auth/session_state ni metadata.user literal.
•1 find de metadata en `adk_sessions.sessions`, con UN candidato justificado por el Task.
•2 agregaciones sobre ESE mismo session.id, filtrando en servidor a la invocación seleccionada; la segunda revalidó los hashes funcionales antes de la conversión final.

No búsquedas de otras ejecuciones/contextos, no Task histories de hijos, no user collection, no APIs HTTP ni artifacts. No usé MongoSessionService/get_session/_cross_agent_get_session. No escrituras DB.

Task efectivo: mismo ID solicitado, completed, source=playbook_invoke, agent=callagent-orchestrator, owner_present=true. **No placeholder que seguir**. Fechas observadas09:09:59.251353Z–09:16:37.596754Z del2026-11-05.

## 2. Atribución observada: única correlación, NO FK persistida

Task.contextId y context_id, y contexto de su único mensaje user, coinciden en:
`b5f29bdb-5379-4601-9a65-7df469f98577`.

Ese candidato dio **un único documento sessions**. Su app_name actual es **data-mining-agent**, aunque contiene la ejecución del root: prueba real de que app_name NO identifica por sí solo al agente histórico.

Metadata del documento:55 Events en7 grupos de invocation_id;6 IDs no vacíos y1 grupo sin ID. Hay preprocessing e hijos intercalados. **Solo una invocación tiene al root CallAgentOrchestrator**:
`e-ae9a9bf4-51e0-464e-a260-583e5f65209f`,22 Events, ordinales globales2–54.

No se eligió por nombre solamente. La atribución se confirmó por:
• primer texto user nativo **idéntico** al texto histórico del Task,10.440 caracteres;
• secuencia completa de10 nombres+argumentos de calls **exactamente igual**, por comparación canónica en memoria;
• secuencia completa de10 nombres+payloads de responses **exactamente igual**;
• timestamps dentro del intervalo del Task y correspondencia única dentro del único documento candidato.

No encontré puntero Task→native invocation/session en los campos de identidad inspeccionados ni en los campos de pointer permitidos de metadata de Events. **Esto es una correlación funcional única observada en esta muestra, no una FK grabada ni garantía del resolver para todo histórico.**

Hashes SHA256 de secuencias canónicas, iguales Task/nativo:
• calls nombre+args: `2141aa464702896643dda28022a4251a38ffa64d3ff112ad9dc1b8f88d07dbb1`
• responses nombre+payload: `88d9a1cec961fb3bf09da4d185710440122ac041dbbab92a7d8225a18b2659ba`

## 3. Conversión ejecutada y resultado estructural

| Comprobación empírica | Resultado |
|---|---|
| SDK / función | ADK1.27.5 / google.adk.cli.utils.evals.convert_session_to_eval_invocations |
| Validación de Events originales proyectados | **PASSED,22** |
| Event.id / invocation_id / author / timestamp | Preservados;22 IDs de Event únicos; no se permitieron identidades faltantes ni IDs generados de reemplazo |
| Scope convertido | **Vista filtrada de UNA invocación**, NO Session completo de55 Events |
| Autores de entrada | user1; CallAgentOrchestrator21 |
| Partes funcionales | texto3; FunctionCall10; FunctionResponse10; code_execution_result0 |
| Orden | Se mantuvo orden del array almacenado, sin reordenar; timestamps no decrecientes |
| Invocations obtenidas |1, con el invocation_id real anterior |
| Intermediate InvocationEvents |20, todos author=CallAgentOrchestrator |
| Tools propias del root retenidas | load_skill1, read_artifact2, load_skill_resource3, call_sub_agent4 |
| IDs nativos de call/response faltantes |0 /0 |
| Pares duplicados call_id+name |0 |
| Multiconjunto call_id+name call↔response | Igual;10 pares |
| Response sin call anterior de mismo ID+name |0 |
| IDs de funciones después del conversor | Conservados en su orden |
| Candidatos finales SDK del root |1 |
| Final seleccionado | Event original `685596fa-dd5f-41d0-926d-270fcc4067cb` |
| AppDetails en Invocation resultante | **None** |

Hash de secuencia de IDs nativos de calls:
`f68015e929ba61d79892a9b0bb435f1b104e28151bed7b4e560d896a2d81c205`.

**Diferencia empírica importante en input:** Task aportó1 parte textual de10.440 caracteres (se excluyó su parte no textual). El user Event nativo tiene **2 partes textuales,10.440 y1.073**, y el conversor conserva AMBAS. No sustituir el input nativo por first_user_text del Task.
• parte1: `8ee5bdd8a5b9768860675b757461cab6d69016becacded64695f863fd06851ad` — igual Task/nativo;
• parte2: `5357e1661b02ff0e60dd0af65db74b6626c4c0e10a4500e3cb2edc22140ea918`;
• concatenación nativa: `8f769708f58b74afc086aa5109f341e38388bc883f8651da52d01867232b8ee0`.
No reproduzco ni clasifico el contenido privado adicional basándome solo en su tamaño.

**Final:** una parte textual de15.882 caracteres; hash idéntico entre Task.status.message y SDK Invocation.final_response:
`7f3445230acf2432a88034faabc7c0fccd8e6e45ed9835bc137caf333e8a881f`.

El modelo público Invocation observado tiene invocation_id,user_content,final_response,intermediate_data,creation_timestamp,rubrics,app_details. Sus eventos intermedios solo author/content: **no es una copia completa de todos los Event.id/timestamps/actions/usage**, aunque sí conserva los IDs de funciones dentro de Content. No confundir este objeto con trace completa o wire payload.

## 4. Proyección y privacidad aplicadas

Antes de devolver datos al cliente DB se filtró la invocación y se proyectaron IDs/autores/timestamps/roles/texto/calls/responses y flags de clasificación partial, skip_summarization, long_running_tool_ids y presencia/outcome de code-result.

Excluidos: Session.state; acciones/state/auth deltas; configuration y autenticación; thought/signatures; metadata/usage no necesarios; binarios/files;33 Events ajenos/intercalados y contenidos internos de hijos. **Los22 Events seleccionados tenían actions.state_delta presente (posiblemente vacío); su contenido NO se leyó.** Partes thought=True observadas y excluidas en servidor:0; partes inline/file en esta selección:0. Esto NO demuestra qué partes se pudieron añadir solo a una request de modelo.

Un filtro adicional en memoria sobre campos/strings sensibles, incluso JSON embebido, registró **0 sustituciones y0 Events cambiados** dentro de la proyección funcional. No es una certificación universal de que todo texto empresarial carezca de datos sensibles; no se imprimió ninguno. La proyección sigue siendo deliberadamente incompleta respecto al documento original.

La envoltura Session offline usó estado vacío y app/user de vista, sin suplantarlos como identidad histórica; session.id y todos los Events proceden de la captura. El wrapper SDK únicamente consume session.events.

**Diferencia con Web stock:** el endpoint Save Session normalmente convierte TODOS los Events de su Session. Aquí convertimos la vista de22 Events atribuida al root; no he convertido los55 ni afirmo que guardar la sesión compartida entera daría la misma entrada/case.

## 5. Aislamiento y fallos intermedios, sin ocultarlos

DB cerrada antes de import/conversión en subproceso `python -I -S -B`, environment mínimo sin MONGO_URI ni keys heredadas, sin .pth/sitecustomize, payload solo en pipes/memoria. Audit guard denegó red/subprocesos/escrituras/lectura de .env o caches de credenciales e importaciones de producto/runner. **En la conversión final:0 intentos denegados,0 módulos de producto importados, exit0 y sin stderr.**

Hubo un SyntaxError local inicial antes de cualquier consulta de ese intento; corregido. El primer import SDK y su diagnóstico encontraron un efecto lateral import-time: cli_tools_click.py1694 llama tempfile.gettempdir, que intenta probar directorios escribiendo. Las guardas bloquearon4+4 intentos; **no se creó archivo**. Se precargó solo `tempfile.tempdir='/tmp'` en memoria para evitar esa prueba, conservando todas las guardas. Import posterior y conversión final pasaron sin intentos de escritura ni red. SDK/site-packages no se modificaron.

## 6. Qué queda sin demostrar

• La conversión sí se ejecutó con captura REAL; **no se arrancó UI Web ni se construyó/persistió EvalCase**. El resultado fue la lista Invocation que usa ese paso de Web.
• No se ejecutaron evaluadores/jueces; no hay score ni rationale. Nada se convirtió en0.
• No hay AppDetails histórico en los campos de captura inspeccionados, y el wrapper devuelve None. No leí Session.state para buscarlo ni fabriqué instrucciones actuales. Skill/resources y respuestas de tools sí están como observaciones históricas; eso no equivale al system prompt/inventario efectivo completo.
• Persistencia Mongo puede sanear claves dot/$ por fuente instalada. En ESTA selección las secuencias funcionales comparadas coincidieron Task↔documento, pero no he comprobado bytes pre-Mongo ni payload real al proveedor.
• No leí artifacts, LlmRequests ni intercepté llamadas. La limitación request-only de imágenes/PDF sigue condicional: no afirmo que esta muestra la utilizase ni que sus documentos estuvieran ausentes.
• Instalar/leer runner80b local no acredita el commit del productor desplegado de estos registros.

## 7. Estado final y conclusión

Agentics antes/después: HEAD `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, misma rama feature/696-sre-response-quality y MISMO dirty preexistente. Runner checkout `dbd0a4bcb1c5a412c297bcf1c925957c74d09615`, solo build/ preexistente. Hashes instalados inalterados: runner.py80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5; utils/evals.pydaebad3baab0dd7618e5fafee76ab51e834a402c5ca017a30ac6ef7997a9eff0.

**Confirmación:** ninguna escritura DB/producto/resultados/caches/archivos, ningún target/root/factory/runner SOAR importado o ejecutado, ninguna tool/model/judge/HTTP API, ningún artifact leído, ningún servidor, install, commit/push/PR/ADO. Solo lecturas DB acotadas e import/conversión local SDK autorizados. No persisto este resultado; lo conserva admiral. CR013 continúa pausado.

**Resultado útil:** para ESTA ejecución ya está probado que se puede evitar Task→synthetic Events: sus Events reales contienen los10 pares completos del padre y entran directamente al conversor Web/SDK, con final publicado idéntico y una parte adicional de input que la proyección textual del Task no conservaba. Eso prueba el seam nativo de213/214, no aún evaluación, full trace, UI integrada o equivalencia completa de runtime.
