# Agentics — inventario de trazas existentes, generic primero

Response received and preserved below. No full generic trace found in searched filesystem. This does not establish absence in DB/backups/other volumes. No trace reconstructed, product edit, model execution or DB/network access. Local orchestration note uncommitted.

[ANSWER id=696-agentics-204]
mode: ANALYZE

## Resultado prioritario

NO he encontrado un paquete completo de una evaluación generic real que reúna evidencia original/proyectada + Invocation + prompts efectivos/roles + respuestas públicas de todas las muestras quality + segmentación/validación hallucinations + EvaluationResult ADK completo + tokens por etapa. Para el candidato similar-incidents seleccionado, los artefactos locales verificados son resúmenes/metadatos y una exportación de listado API, no esa traza completa. No se puede fabricar retrospectivamente a partir de hashes/rationales.

Mantengo separados los DOS runs del mismo task. Además encontré un log con prompts de OTRO target/perfil reporting; no lo atribuyo al caso generic ni lo uso para completar sus huecos.

Base Agentics sigue HEAD `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, rama feature/696-sre-response-quality, modificaciones preexistentes README raíz/targets.json sin tocar. Leído el borrador ampliado. Solo filesystem read-only: listado/búsqueda por IDs, lectura de informes y análisis estructural con Python estándar -B que solo imprimió claves/conteos/IDs/perfiles/fechas; sin imports del producto, tests, DB/red/modelos/servicios ni escritura. No se ha compartido contenido original sensible/PII ni secretos.

Alcance de búsqueda: specs de la feature en Agentics y orquestación, evidencia JSON/JSONL y referencias de checkpoint/runbooks, archivos relevantes actualmente presentes en /tmp. No afirmo inexistencia en backups, otro pod/PVC, DocumentDB o todo el sistema.

## 1. Caso generic elegido y procedencia histórica comprobable

Task objetivo: `f1ba39fd-28c3-4091-9b16-71e802ea3a74`, similar-incidents-analyser-agent.

### Run P: persistido `5baea329c2784dc0905b28b011de1ac1`

• Informe local: `results/2026-10-29-rationale-analysis-similar-incidents.md` (orquestación) registra q=.8, h=.625, cinco rúbricas, 16 statements con 4 supported/6 unsupported/6 not_applicable; checkpoint false. Es una NOTA de inspección histórica, no export literal de los statements ni de las respuestas del juez.
• `results/2026-10-29-persisted-verification.md` y runbook de ejecución corroboran qué run/task se consultaron y advierten explícitamente que no se disponía de payload parity con el dry-run.
• Export local existente `/tmp/api-targets-106-auth.json` (nombre histórico; no he volcado el archivo): entrada de ese eval_run_id en `items[*].latest` contiene `evaluator.profile=generic`, `profile_version=2.8.0+sin-trayectoria.1`, judge_model=gemini-3.1-pro-preview, evaluated_at=`2026-10-29T16:37:53Z`.

Esto confirma el perfil/versión HISTÓRICOS asociados a P mediante un snapshot API disponible, no por el target actual. El archivo fue observado con mtime 2026-11-03; esa mtime no es la fecha de evaluación ni prueba de captura contemporánea del request. Su schema es items/total y latest summary: no contiene el documento v4 completo, texto de diagnósticos ni requests del juez.

### Run D: dry-run `154a961693c247c1bd7e005099c64767`

• `results/2026-10-29-directed-evaluation-similar-incidents-agent.md` y RUNBOOK-evaluation-execution-modes.md: A2A task `603e6cce-93dc-43e0-afa0-35c141fec3ae`; persistido=false, checkpoint=false, q=.8, h=.8125, fidelidad0, individual; input126 chars, final2761 chars,11 pares de execute_neptune_query incluyendo error, y hashes de payload/input/final.
• No encontré un objeto de resultado de D exportado localmente que declare su eval_profile/version. Es razonable localizar su configuración histórica para estudio, pero NO copiar la versión2.8.0+sin-trayectoria.1 de P como si estuviese capturada en D. En la matriz D queda versión efectiva no verificada en artefacto del run.
• `results/2026-10-29-real-dry-run-preparation.md` describe commit f1c1ffa y fase B entonces uncommitted. Esa procedencia parcial tampoco acredita por sí sola el contenido efectivo de todos los prompts del run D.

La diferencia .625 vs .8125 no demuestra un error de fórmula, policy change ni igualdad de input: P no tiene hashes/IDs de tool-events exportados para compararlos. No mezclar sus conteos, rationales ni payloads.

## 2. Matriz de disponibilidad del caso similar-incidents

C=captura/serialización disponible localmente; R=registro/resumen histórico o reconstrucción posible pero NO captura de la frontera; M=no localizado en el alcance auditado.

| Etapa | P:5baea329… | D:154a961… |
|---|---|---|
| Identidad run/task y scores SOAR | C: summary API + R informes | R: informe del resultado terminal |
| Perfil/version efectivos | C: generic2.8.0+sin-trayectoria.1 en latest.evaluator | M: no snapshot del run con versión |
| Task/events originales funcionales | M | M; R auditoría de conteos/longitudes |
| Proyección completa y enlace IDs originales→ADK | M | M; R11 pares/orden/error y hashes |
| Invocation literal, AppDetails, declaraciones, nulls | M | M; R shape/digests descritos, no objeto |
| Stock+custom efectivos compuestos, por llamada | M | M |
| LlmRequest con system/developer/user y config | M | M |
| Quality: prompt y respuesta pública de cada muestra | M | M |
| Quality: detalle final por rúbrica | R:5 scores y temática de rationale en informe; NO todas las rationales literales | R:scores de rúbricas, no respuestas |
| Hallucinations: prompt/respuesta de segmentación | M | M |
| Lista exacta salida segmenter/entrada validator | M | M |
| Prompt/respuesta pública de validación | M | M |
| Hallucinations parseados | R:16 statements y conteos de labels; no textos/excerpts literales exportados | R:score; sin lista de statements exportada |
| EvaluationResult ADK entero, nested invocations/status/nulls | M | M |
| Transformaciones/resultado SOAR | C:summary API; R selección/checkpoint/inspección | R:resultado terminal descrito |
| Tokens observados por llamada/etapa | M | M |

La nota de rationales dice que `raw_eval_history.case_diagnostics` retenía textos al inspeccionar DB. Eso no es un archivo con esos textos ahora disponible; obtención actual requeriría acceso read-only autorizado a ese resultado concreto. Incluso recuperándolo, no equivaldría a requests originales ni a las tres respuestas quality ni a segmenter raw.

El h=.625 de P sí es coherente con la fórmula descrita en la nota: (4 supported+6 N/A)/16. Eso solo revisa la aritmética del resumen. NO permite comprobar si se perdieron afirmaciones entre segmentación/validación, si los excerpts sustentan cada claim o si una policy no deseada llegó en un rol concreto.

## 3. Rutas existentes o referidas: inventario seguro

### A. Resúmenes del caso de octubre29

Bajo `/root/soarplus-dev-orchestration/specs/696-sre-response-quality/`:
• `results/2026-10-29-rationale-analysis-similar-incidents.md`: R inspección de P, no datos originales completos.
• `results/2026-10-29-directed-evaluation-similar-incidents-agent.md`: R D, hashes/shape y scores.
• `results/2026-10-29-agentics-audit-input-parts.md`: R auditoría de task/input;23 mensajes/parts, user1/agent22,126/2761 chars,11 pares. No es copia de original/proyección ni se puede enlazar automáticamente a lo que recibió P.
• `results/2026-10-29-persisted-verification.md`: R readback persistido y advertencia de ausencia de parity.
• `RUNBOOK-evaluation-execution-modes.md`: R coordenadas de invocaciones; refiere eventos shape/digests en `/tmp/systemdevagent-696.log`.
• `/tmp/api-targets-106-auth.json`: C snapshot de listado API; perfil/versión/metrics de P y Jira; sin evidencias, diagnósticos literales, prompts ni usage.

Estado actual: `/tmp/systemdevagent-696.log` NO existe. Tampoco existen los paths históricos `/tmp/sre-quality-tracking.jsonl`, `/tmp/sre-system-dev-sanitized.log`, `/tmp/sre-system-dev-standard.log`. No hay que presentar esas referencias documentales como archivos capturados disponibles.

### B. Evidencia older generic, separada del candidato

Bajo `/root/soarplus-agentics/specs/696-sre-response-quality/evidence/`:
• `t063-similar-incidents-analyser-agent-rescore-diagnostics-2026-10-01.json` (251477 bytes): contiene v4 de OTRO run `b887770475de48479ee2ffc9cf9603dd`, generic2.0.0+sin-trayectoria.1, timestamp2026-10-01T08:39:37Z,15 casos que NO incluyen f1ba39fd. Sus diagnostics son versión antigua: rubric_id/score/rationale_available y sentence index/label/hash/spans/availability. Verifiqué claves: NO guardan rationale/sentence/excerpt text literal. Nombre “rescore-diagnostics” NO significa full public judge outputs.
• `t063-similar-input-audit-2026-10-06.json` (60543 bytes):15 casos del conjunto anterior; task_id/request_hash/answer_hash/complete/tools; no query/answer/Invocation literales. Es auditoría posterior, no input congelado de octubre29.
• `t063-similar-expanded-context-2026-10-01.json` (52564 bytes): auditoría de contexto/hashes/coverage, no paquete de requests/responses del juez. Sus referencias temporales `/tmp/t063-incoming-state-sanitized.json`, `/tmp/t063-similar-arguments-rescore.json`, `/tmp/t063-similar-common-scope-rescore.json`, `/tmp/t063-similar-policy-rescore-complete.json` NO existen ahora.
• `t104-historical-similar-incidents-analyser-agent-2026-10-08.json`: OTRO run `b66dadd7318f49938efad593a697c5b6`, profile_version2.8.0+sin-trayectoria.1/policy1.8.0, scores e input_hashes; no prompts ni resultados ADK completos.

Hay un generic alternativo más rico en texto público PARSEADO, pero tampoco full trace:
• `docx-native-evaluation-2026-10-07.json` (362818 bytes): stored_result v4 run `a22c0dcdd6b1451aaa10953eae59edbd`, generic2.8.0+docx-trace.1,2026-10-07T09:44:57Z,7 casos. Sí contiene rationales/sentence/excerpts de diagnósticos públicos. No contiene user_content/Invocation/LlmRequest/per_invocation_results ni respuestas originales por muestra. Es opción para auditar veredictos ya parseados de UN caso de ese run, no sustituto de la traza de similar y no evaluación general del archivo DOCX.

### C. Jira y securityalert citados en resultados

Los informes octubre29 de Jira y securityalert distinguen dry-run y persistido, igual que similar. `results/2026-10-29-persisted-verification.md` dice que los persistidos no contienen judge_payload_prepared/digests/tool-event IDs. Snapshot `/tmp/api-targets-106-auth.json` confirma Jira run `84693c0616954c1e9b5bf6e9629fe029`, generic2.8.0+sin-trayectoria.1,2026-10-29T16:39:52Z. No se encontraron sus prompts/respuestas originales en los archivos inspeccionados. Securityalert es reporting: no rellenar el requisito generic con él.

Los viejos `t063-jira-rescore-diagnostics-2026-10-01.json` y `t063-securityalertanalysisv2-rescore-diagnostics-2026-10-01.json` son OTROS runs (949ef64… generic2.0.0+sin-trayectoria.1;16ca016… reporting2.0.0+sin-trayectoria-y-entregable.1) con15 casos cada uno y diagnósticos de hashes/availability, no public output literal. Los `/tmp/696-securityalertanalysisv2-{root,context,summary}.json` referidos por el análisis posterior NO existen ahora.

### D. Log con contenido real descubierto, pero NO generic/candidato

`/tmp/systemdevagent-696-contract-analyzer.log`, ~83MB y mutable durante la inspección, permisos0644: contiene25 marcadores de bloques LLM Request (50 líneas de Request/System Instruction), textos con formato de policies/verdicts, y tracking. No he volcado su contenido sensible.

Análisis SOLO de tracking JSON válido: run `2d81390b5ca949d4b0cca23ab1daab42`, target=contract-analyzer, profile=reporting CAPTURADO en window_selected,2026-11-03T12:00:07→12:07:39Z,5 casos. Hay10 judge_payload_prepared y25 llm_usage/llm_finished por caso+métrica+call_id;24 llm_started JSON recuperables, por lo que ni siquiera la integridad del ledger puede suponerse sin revisar formato/pérdidas. Ninguno de los dos eval_run_ids similar ni el task f1ba… aparece en los logs relevantes escaneados.

Este log demuestra existencia de material de prompts de OTRA evaluación, no que exista su bundle completo ni que todos los roles/config/respuestas estén íntegros/correlacionados. Usage es por llamada/métrica; no trae etapa explícita segmenter/validator, y no asigné tokens por suposición ni por orden global entre5 casos concurrentes. Por permisos y contenido no debe compartirse como archivo “seguro”; cualquier auditoría posterior requiere selección/saneado antes de exposición. No usarlo para declarar full trace generic.

### E. Antiguo runtime trace de líneas

`results/2026-10-26-agentics-46-trace-installed.md` documenta sys.monitoring de paths/líneas/contadores SIN args/locals/retornos/contenido, no requests funcionales ADK. Su bundle `/tmp/sre-trace-696-46/...`/reporte referido NO existe hoy. Aunque se recuperara, por diseño no resolvería prompts/respuestas/Invocation del caso generic.

## 4. Captured vs reconstructed: límites para el análisis del usuario

• Código/policies/perfiles actuales permiten reconstruir un PROMPT TEÓRICO, no demostrar el histórico efectivo. Habría que fijar source_commit/SDK/config/override y snapshot exacto de entrada, incluyendo WIP histórico cuando lo hubo. Para P/D faltan capturas que cierren ese vínculo.
• Los hashes no recuperan texto y no prueban por sí solos que dos runs distintos compartieron entrada/config.
• Una rationale pública final no conserva todos los votos quality ni todo Evidence: raw. Los labels finales no conservan necesariamente toda la salida original del segmenter ni permiten auditar cobertura perdida.
• No inventar system/developer/user: para P/D no hay LlmRequest disponible. Que el builder actual use user no acredita roles efectivos de ese run; el log reporting puede mostrar sus roles observados pero pertenece a otro run. SDK logical request tampoco sería el payload wire del gateway/proveedor.
• No repartir tokens agregados entre políticas/entrada/etapas por ratios. Para P/D no localicé usage original por stage/call; el número de chars no es usage observado.

## 5. Siguiente paso decidible SIN ejecutar nada ahora

1) Para comenzar con el caso generic disputado: conservar P=5baea329… como unidad principal por perfil histórico confirmado y q/h disputados; aceptar que la revisión inmediata solo puede ser de metadatos/aritmética/nota temática, NO de full prompt o fidelidad literal.
2) Si el usuario autoriza una futura recuperación read-only, obtener exactamente el v4 P y su tracking existente (si todavía existe), con saneado y sin reejecución. Esto podría traer rationales/labels/excerpts y usage, NO promete recuperar requests/respuestas nunca guardados. La Task actual es mutable: etiquetarla snapshot posterior, no evidencia original del run sin hash/correlación histórica.
3) Buscar backups/artefactos originales del log `/tmp/systemdevagent-696.log` del octubre29 antes de plantear instrumentación. Actualmente ausente en este filesystem. Si no existen, declarar esa pérdida: los prompts completos y salidas originales de P/D no son recuperables de sus resúmenes/hashes.
4) Alternativa ya disponible sin DB/modelos: auditar UN caso de docx generic histórico con los textos parseados disponibles, dejando explícito que es otro run/perfil override y sigue sin trace completo. No reemplazar la solicitud por reporting contract-analyzer.

No se ha producido ningún trace reconstruido ni archivo nuevo. No se ejecutó ni se propone ejecutar ahora una evaluación para llenar huecos.
