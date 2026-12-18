# Revisión de `sre_quality_eval`: ETL, ADK Eval y diseño Python

Fecha: 2026-11-04. Estado: análisis finalizado; propuestas **no aprobadas para implementación**.

## Base y límites

- Agentics: `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, rama `feature/696-sre-response-quality`.
- API: `97d806a364ce16f103417c61ebe7fc26a4961000`.
- Ambos árboles tienen cambios previos; preservados. Los módulos/tests Agentics auditados no difieren de HEAD (comprobación independiente de Admiral).
- Verificado: lectura de código comprometido, pruebas existentes como texto y SDK local ADK 1.27.5. Contrato de almacenamiento API contrastado desde ambos repositorios.
- No realizado: tests, acceso DocumentDB, mediciones de volumen/índices, llamadas a modelos, evaluaciones, modificación de producto, commit, push, ADO. Los escenarios de defecto proceden de inspección estática, no de incidencias observadas ni tests rojo/verde.
- Los archivos del SDK local no acreditan la versión del servicio desplegado. No se ha contrastado la última documentación online ni recomendado un upgrade.

Fuentes completas: [Agentics](results/2026-11-04-agentics-201-deep-etl-review.md), [contraste Agentics/API](results/2026-11-04-agentics-202-api-contract-contrast.md), [API](results/2026-11-04-api-101-etl-contract-review.md). Intake: [ISS-010](issues/ISS-010.md), triage FIX/CHANGE pendiente.

En las referencias siguientes `Q` = `/root/soarplus-agentics/tools/sre-response-quality/`; `S` = `/root/soarplus-agentics/agents/system-agent/`.

## 1. Dictamen

**Sí hay mejoras importantes y refactor justificable. La prioridad es corregir invariantes del dato y del score, no mover más archivos.**

Conservar:
- Comando determinista: no pedir a otro LLM que decida cómo evaluar.
- Evaluación histórica sin volver a ejecutar herramientas del agente.
- Correlación por IDs, rechazo de pares ambiguos y distinción evidencia insuficiente/juez no disponible.
- Proyección por responsabilidad: raíz y subagente no tienen el mismo contexto.
- Un evaluador ADK por caso y métrica, evitando estado mutable compartido.
- Separación entre scores observados y decisiones de promoción.

No hacer:
- Reutilizar la explicación narrativa de workflows como dataset canónico.
- Aplanar todas las tasks de un contexto y dárselas indiscriminadamente al juez raíz.
- Abrir session.state, archivos o servicios adicionales para rellenar huecos sin contrato.
- Sustituir incertidumbre de evidencia o fallo del juez por un cero de calidad.
- Crear un framework ETL/SOLID de clases para cada helper.

## 2. Qué hace realmente `tools_sre_quality.py`

El archivo actual tiene 46 líneas y es una **fachada de compatibilidad**. Añade `tools/sre-response-quality` al import path y reexporta el comando y algunos símbolos históricos. No consulta DocumentDB ni implementa jueces.

```text
SystemAgent._run_async_impl(command=sre_quality_eval)
  → tools_sre_quality                    [fachada]
  → sre_usage_events                    [puente usage/Events ADK]
  → command.runner.run_sre_quality_eval  [configuración y ciclo]
  → command.runner.evaluate_target      [ventana/estado/persistencia]
  → command.log_eval.measure
      → extract_window                  [DocumentDB + recovery]
      → project_task_evidence           [evidencia por rol]
      → score_executions
          → Invocation / InvocationEvents / AppDetails
          → evaluadores ADK
      → aggregate_window
  → to_eval_result → writer             [AgentEvalResult v4]
```

Referencias: `S/agent.py:63-90`; `S/tools_sre_quality.py:1-46`; `Q/sre_quality/command/runner.py:75-257,260-407`; `Q/sre_quality/command/log_eval.py:182-360,501-717,723-841`.

La fachada cumple una responsabilidad pequeña. `sys.path.insert` es una solución pragmática pero global y ligada al layout; empaquetar correctamente permitiría eliminarla a futuro. No es la primera intervención recomendada. El módulo que sigue demasiado concentrado es `command/log_eval.py`, no la fachada.

### El otro pipeline

```text
command=explain_workflow
  → FunctionTool process_workflow
  → tools_workflow_parser
  → API /context/{id}/simple + /agent-logs/context/{id}
  → mezcla por nombre + resumen/truncamiento
  → LLM explicador
```

`tools.py` aporta auth/config/tokenización. Esas llamadas API no extraen evidencia para SRE. Su tokenizer sí se inicializa al importar, incluso antes del dispatch; convendría desacoplar esa dependencia. Compartir autenticación, clientes o lectores canónicos podría tener sentido; compartir el resumen con pérdida de información, no.

## 3. Hallazgos prioritarios

### R01 — Recuperación playbook puede atribuir una invocation antigua

`Q/sre_quality/extraction/native_evidence.py:79-145` puntúa coincidencias de nombres sobre toda la sesión. No restringe primero a `[task.start, task.end]`. Después usa el primer evento de la invocation elegida como límite inferior, no el inicio de la task.

Escenario estático: una invocation anterior comparte más nombres de herramientas y acaba antes del final de la task actual. Puede ganar y ser aceptada. No hay prueba de frecuencia en datos reales.

Corrección propuesta: filtrar/validar tiempo e identidad antes de elegir; preferir enlace explícito task↔invocation; sin prueba inequívoca, evidencia no disponible. Regresión: invocation vieja con mayor puntuación nunca puede aportar grounding a la task nueva.

### R02 — Multipart incompleto

- `extraction/mongo.py:183-194` devuelve solo el primer texto final. La segunda parte puede contener todo el informe y quedar sin evaluar; si la primera es corta, incluso puede excluirse la ejecución.
- `native_evidence.py:74,119-124` compara el primer user part con la concatenación de los parts ADK. Para `['A','B']`, compara `'A'` con `'AB'`.
- La ruta normal sí preserva los user parts hacia ADK; el defecto no afecta por igual a todas las rutas.

Propuesta: lector canónico de partes con orden/tipo/procedencia, preservando la lista original y una representación derivada consistente para correlación. Cubrir `text` y la variante histórica `root.text` admitida por API; no inventar texto para partes de archivo/datos.

### R03 — Rúbricas sin nota pueden pasar por medición válida

`command/log_eval.py:478-483,597-612` conserva una clave de rúbrica aunque su score sea `None`. `missing_rubrics` comprueba claves, no notas válidas. Quality tampoco añade `judge_unavailable` cuando no hay score global, a diferencia de hallucinations.

El SDK 1.27.5 admite este resultado: un veredicto no reconocido produce `None`; si todas las muestras lo tienen, el agregador conserva esa rúbrica sin nota. El runner puede no detectar el fallo y avanzar el corte.

Propuesta: validar presencia, tipo y finitud de cada score requerido, incluida la nota de la métrica; representar el fallo como problema del juez, nunca como cero del target. Tests con `None`, ausencia de resultados y valores no finitos.

### R04/R05 — Identidad y cobertura no están completamente expresadas

El extractor solo proyecta `contextId`, aunque API admite `context_id`. Esto no elimina necesariamente la task de la selección por target; perjudica especialmente el recovery y el linaje. Normalizar aliases y rechazar discrepancias, no elegir arbitrariamente.

`complete=True` significa hoy «no encontré parejas incompletas entre los registros observados». No demuestra exhaustividad del runtime:
- Cero registros puede ser ejecución legítima sin herramientas o pérdida total de instrumentación.
- JSON extension ilegible se ignora.
- Un result v1 sin output/error puede emparejarse.
- Tras filtrar por rol, una recovery puede quedarse sin eventos relevantes y seguir considerarse completa.

Separar al menos **integridad de correlación**, **cobertura conocida/desconocida** y **suficiencia por métrica**. Un resultado `null` explícito no equivale a un campo ausente. No marcar automáticamente toda ejecución sin herramientas como inválida.

### R06 — Informe visible como contexto no equivale a informe evaluado como salida

`hallucinations_v1` segmenta `Invocation.final_response`. Aquí procede de `status.message`, no automáticamente del documento enviado como argumento de publicación.

Ejemplo: el agente publica 20 páginas y responde «Documento publicado». Tener esas páginas entre tool_args no acredita que sus afirmaciones hayan sido segmentadas y verificadas. Quality puede considerarlas como contexto, que es otra propiedad.

Declarar `evaluated_output_scope`. Si se desea evaluar el texto autorado publicado, proponemos una evaluación explícita separada, con procedencia, sin presentarlo como una respuesta que una herramienta hubiese verificado. Evaluar los bytes reales de un DOCX/PDF es otro carril, con permisos, formato y límites propios. El método actual es trace-only; omitir artifacts no es automáticamente un defecto de implementación.

### R07 — Dos políticas de privacidad según origen

La ruta normal entrega argumentos/resultados íntegros al juez por decisión documentada evidence-parity-v2 (`evidence_projection.py:58-76`). El recovery nativo sanea ambos con `sanitize_arguments` (`native_evidence.py:172-180`), comportamiento también protegido por tests.

Por tanto no existe paridad literal entre fuentes. No leer `metadata.user` ni state no impide que haya credenciales dentro de tool_args, tool_output o texto. Los diagnósticos del juez podrían citarlas y usan otro saneador. **No se ha observado una fuga**, pero sí una ruta de salida de datos y una inconsistencia de contrato.

Decisión necesaria antes de tocarla: qué contenido funcional se conserva, qué credenciales se retiran, proveedor autorizado, logging/retención y metadatos de redacción. Recomendación: preservar evidencia funcional autorizada, excluir material de autenticación y distinguir redactado de vacío. Validarlo con canarios sintéticos tanto en transporte como en diagnósticos. No quitar el saneado nativo como supuesto arreglo de estilo.

## 4. Cómo mejorar el ETL de DocumentDB

### Lo correcto hoy

La query de playbook exige `playbook_name + source=playbook_invoke + completed`. API crea un placeholder que termina superseded y un preprocesamiento hermano de la task real. Compartir contexto NO convierte todo en una ejecución raíz. Mantener filtro y dedup por task ID.

Usar documentos A2A estructurados y eventos de llamadas/resultados es mejor que reconstruirlos desde logs narrativos. Un endpoint `/simple` elimina IDs y estructura; `fields=graph` recorta textos. Ninguno es apropiado para este ETL.

### Problemas de escala y consistencia

- Delta >300 completed: aborta sin confirmar. Buena protección ante pérdida silenciosa; sin paginación, el siguiente ciclo puede volver a bloquearse.
- No hay paginación lógica, solo cursor del driver; sort por `_id` no representa orden de finalización.
- Presupuesto de 400.000 caracteres omite user parts después del primero y no equivale al prompt/token count real.
- Recovery consulta sesiones por task y puede repetir lectura del mismo contexto.
- Tasks son snapshots mutables y borrables, no un journal. `task_id` no garantiza reconstruir la evidencia histórica exacta.
- Ventanas manuales concurrentes y escrituras tardías pueden solaparse o quedar fuera del corte.
- El checkpoint avanza intencionadamente con casos incompletos, excluidos o no muestreados si no falló el juez. No significa «todo evaluado» y no reintenta automáticamente esos casos.

### Propuesta recomendada, sin nuevo almacén

1. **Lectura/normalización tipada.** `TaskSnapshot` con identidad, partes y procedencia; proyección mínima explícita. No requiere una jerarquía de clases.
2. **Separar selección de hidratación.** Enumerar candidatos estables; cargar solo campos funcionales necesarios y solo recuperar sesiones cuando la política lo requiera. Mantener conteos de elegibilidad/exclusión para no sesgar el muestreo.
3. **Paginación keyset si el volumen lo justifica.** Orden total `(status.timestamp, _id)`, cutoff fijo, page_size separado de máximo total. Confirmar ventana solo al terminar; probar empates, error en página N y reintentos. No promete resolver escrituras tardías.
4. **Caché acotada por ciclo** de sesiones por identidad validada; nunca global ni persistencia accidental de raw.
5. **Presupuesto del payload real**: todos los parts, tools, políticas/rúbricas y margen del proveedor. Excluir explícitamente un caso no soportado, no truncar evidencia causal silenciosamente.
6. **Trazabilidad:** versión lector/proyección/SDK/política, alcance, instante de lectura y digest de la evidencia evaluada. Un digest detecta diferencias, no recupera datos eliminados. Retener snapshots exige una política distinta de privacidad/retención.
7. **Productor, después:** enlace explícito task↔invocation y marcador de cierre/cobertura. Es la mejor eliminación de heurísticas a medio plazo, pero toca runner/API y no cabe esconderla en un refactor local.

Los índices y planes de consulta deben validarse en DocumentDB real bajo autorización aparte. No se midieron volumen ni latencia: paginación, caché e índices son propuestas, no mejoras de rendimiento cuantificadas.

### Evaluación local vs E2E

- **Actual/local:** juzgar ESTA task contra lo que recibió y sus dependencias observadas. Raíz ve delegaciones/respuestas recibidas; no internals de los hijos.
- **E2E:** juzgar una invocación global con placeholder/real_task_id, preprocessing, jerarquía, entregas y cierre probado.

El segundo necesita un contrato de ejecución correlacionada, no aplanar contextId. Mantener resultados y responsabilidades separados; los vecinos del contexto no son inputs históricos probados del agente raíz.

## 5. Python y SOLID

| Aspecto | Evaluación | Mejora proporcionada |
|---|---|---|
| Responsabilidad única | La fachada y FunctionTool son pequeñas; log_eval sigue uniendo demasiadas capas. | Extraer modelo/lector a extraction, scoring a evaluation y serializer a persistence, usando packages existentes. |
| Inversión de dependencias | runner llega a tasks a través de writer._collection.database.client. | Inyectar readers de tasks/sesiones y writer por fronteras simples; 2–3 Protocols solo donde den valor. |
| Abierto/cerrado | Una métrica configurada no garantiza que exista evaluator/rúbricas válidas. | Validación de configuración al inicio; registro explícito pequeño si hace falta. |
| Interfaces pequeñas | Diccionarios Any/kwargs y símbolos reexportados dificultan contratos internos. | Dataclasses/configuración por ciclo, tipos para scores/estado/evidencia y facade estable durante migración. |
| Sustitución | No hay evidencia de que añadir herencia mejore nada ni de un defecto LSP específico. | No fabricar clases o jerarquías para cumplir una lista SOLID. |
| Efectos de import | Configuración/tokenizer/sys.path tienen efectos globales. | Carga explícita o lazy, sin acoplar auth/config al tokenizer. |

No hace falta que Python sea orientado a objetos para ser mantenible. Funciones puras de normalización/proyección, dataclasses y adaptadores pequeños encajan mejor aquí. No modificar boilerplate protegido de SystemAgent/runner dentro de una limpieza genérica.

## 6. Uso de ADK Eval

El diseño offline es válido para las interfaces inspeccionadas de **ADK 1.27.5**, fijada en requirements/pyproject. Se construye `Invocation` y se llama directamente a los evaluadores sin expected_invocations. No es obligatorio crear EvalCase/EvalSet para esa llamada; envolverlos no arregla evidencia ausente. No usar perform_inference/replay para recuperar información: podría volver a ejecutar herramientas.

Dos métricas nativas conectadas:
- `rubric_based_final_response_quality_v1`: tres muestras y mayoría por rúbrica, después agregación.
- `hallucinations_v1`: segmentación y validación; no realiza tres repeticiones por compartir num_samples=3. Supported y not_applicable puntúan 1; no es directamente una tasa de alucinaciones.

Lo propio: rúbricas, políticas, parsers tolerantes, override determinista de credenciales, estadísticas, estados, checkpoints y tracking. Es evaluación con motor ADK y adaptación SOAR, no un benchmark stock sin modificaciones.

Fragilidad: accesos privados del SDK y monkeypatch global del parser. Encapsularlos en un adaptador de versión, con tests sin red que usen el SDK real para verificar el prompt formateado, payload, parsing y resultados nulos. Registrar versión SDK/política/parser y scope. No subir de versión sin pruebas de compatibilidad.

`UiDetailCase.passed=True` fijo y Summary.passed legacy requieren revisión de contrato API/frontend: no equivalen a medición correcta ni promoción. No cambiar su semántica unilateralmente.

## 7. `tools_workflow_parser.py`: mejoras propias, separadas de SRE

Hechos estáticos en `S/tools_workflow_parser.py:60-122,170-184,299-343`:
- Dos nodos del mismo agente reciben la misma lista de logs, aunque sean invocaciones distintas.
- Logs con nombre de agente sin nodo no entran en unmatched y se pierden.
- Se promete orden temporal pero no se ordena localmente.
- Ausencia de isError se traduce en éxito; no siempre hay evidencia para afirmarlo.
- El límite por caracteres aproximado no garantiza hard_limit tokens ni max_tokens solicitado.

Correlacionar por task/invocation/call ID cuando existan; si no, marcar asociación ambigua. Preservar todos los no asignados, no inventar éxito, aplicar presupuestos por tokenizer real y declarar omisiones. Para presentación puede resumirse; para scoring no reutilizar el resumen. `tools_explain_workflow.py` puede seguir siendo una FunctionTool delegante pequeña.

## 8. Secuencia de trabajo propuesta — pendiente de aprobación

1. Acordar alcance, cobertura y privacidad; contrastar con spec/CRs para clasificar FIX vs CHANGE.
2. Regresiones sin LLM/DB: temporal playbook, multipart input/output, aliases/root.text, None/no-score, v1 ausente/null, fixtures fieles de query/proyección y placeholder/preprocessing.
3. Correcciones aisladas conservando contratos y estados; evidencia insuficiente ≠ score cero.
4. Refactor interno sobre packages existentes con lectores inyectados; sin cambio metodológico inadvertido.
5. Robustez operativa proporcional al volumen: paginación, presupuesto real, caché y deadlines. Cambios de checkpoint/concurrencia requieren política explícita.
6. Corregir parser narrativo en lote separado. Evaluación E2E/artefactos/proveedor/instrumentación avanzada como cambios independientes si se desean.

Validación propuesta: tests red/green de cada defecto, suite sin red y contratos con SDK fijado; cuando corresponda y se autorice, validación controlada con DocumentDB/modelo y presupuesto explícito. No se declara ninguna de esas validaciones realizada todavía.

**Decisión recomendada:** aprobar primero un alcance de corrección/normalización y adaptador ADK, manteniendo evaluación target-local trace-only. Antes de ampliar a E2E o documentos publicados, definir explícitamente qué salida se quiere puntuar y qué datos pueden salir al juez.
