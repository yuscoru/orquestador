# Agentics — task contextual sin targets, fidelidad A2A vs eventos nativos

Read-only response received/preserved below. No native sample inspected or approved contract/implementation inferred.

[ANSWER id=696-agentics-214]
mode: ANALYZE

**Sí al botón contextual; no hace falta targets/tags. Pero el Task mostrado NO es un export nativo ADK.** He leído únicamente el inventario estructural seguro, no el JSON secreto, chat logs, artifacts ni esas ejecuciones por API/DB.

Base: Agentics f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, misma rama y dirty preexistente README/targets.json/untracked; código citado coincide con HEAD. Runner instalado sigue SHA25680b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5, ADK1.27.5; no atribuyo instalación al checkout. No cambios/runtime/tests/imports/red/DB/modelos. CR013 pausado.

### 1. Qué prueba esta muestra, y qué no

El root aportado **sí contiene buena evidencia histórica**: user part con playbook expandido, instrucciones/devuelta real de load_skill/resources, lectura de fuente tal como la tool la reportó y sus delegaciones/respuestas. No necesitamos buscar las skills actuales ni añadir internals de hijos para evaluar lo que el padre vio. Esto reduce mucho la incertidumbre sobre instrucciones de tarea, pero NO acredita system_instruction efectivo completo ni AppDetails/declaraciones.

Sus10 pares aparentes de herramientas directas (1skill,2lecturas,3resources,4delegaciones) importan completos. **No aplicar el filtro legacy de orquestador/playbook**, que retiene subagents pero elimina herramientas directas tool/mcp (`extraction/evidence_projection.py195-218`). “Root observado” incluye sus skills/tools además de call_sub_agent; no es solo agregación de4hijos ni todo el contexto.

Task.history.parts/extensions sigue siendo una representación A2A traducida. No tiene Event.author/content/function_call/function_response/invocation_id; **no se puede pasar Task/graph directamente a convert_events_to_eval_invocations** (`SDK evaluation_generator.py271-330`). Un adapter Task→Invocation es posible, pero es precisamente ETL/reconstrucción y debe declararse como fallback, no captura nativa.

Graph sirve para navegación/parent_id y selección, no como entrada al juez: truncados, placeholders, duplicación en tool_durations y dos invocaciones distintas del mismo agente impiden tratarlo como conversación completa. El final evaluable A2A es status.message, NO el último tool result. Comparar con final ADK antes de asumir mismo texto/scope.

### 2. Operación mínima desde ESTE detalle

Payload conceptual, **NO contrato ya aceptado**:
`{source_task_id: <task seleccionado>, eval_config: <EvalConfig SDK>}`.

Backend:
1. Autentica; resuelve el Task seleccionado/placeholder real y verifica acceso al objeto efectivo y permiso para evaluación costosa.
2. Deriva agent/playbook/context e identidad desde fuente confiable, NO navegador/graph/state. El `target` requerido por v4 se puede derivar para atribución; no obliga a una entrada targets.json.
3. Resuelve captura nativa y una invocación inequívoca; valida cobertura/scope/presupuesto. Si falta o es ambigua, devuelve feedback explícito, no adivina ni relanza el target.
4. Events→conversor SDK→evaluadores directos quality/hallu con expected=None→resultado público+proyección segura v4, conservando hooks/policies213.

**Sin ventana, sampling, cursor ni checkpoint de monitoring.** Reusar núcleo y writer/tracking necesarios, no llamar toda la maquinaria de monitoring de targets. Ya hay selección task_ids sin delta (`command/runner.py99-103,127-151`), pero el command actual sigue exigiendo un único target activo en specs (`296-317`) y perfil (`108-109`). No acepta de forma existente source_task_id+EvalConfig libre. Hace falta ese seam explícito task-contextual; no registrar este playbook en un catálogo para eludirlo.

### 3. Resolver nativo: contextId es candidato, NO vínculo garantizado

Por fuente instalada, `AdkAgentExecutor` prioriza contexto de cabecera sobre mensaje y puede conservar contexto del Task reutilizado (`runner.py793-818`); después ejecuta ADK con `session_id = task.context_id` (`1274`). CallAgent propaga su invocation_context.session_id a mensajes de delegación (`agents/callagent-orchestrator/agent.py389-407`). Esto explica una ruta posible de vínculo, **no prueba el origen nativo de los IDs del DTO aportado**.

La API también reescribe top-level contextId/context_id para agrupación de preprocessing/root (`control_playbooks.py1194-1218`). Los child incoming contextIds diferentes del top-level de la muestra no autorizan asumir que todo está en una sesión nativa raíz. No elegir “el contexto del graph”, “el primer evento con ese agente” o unir invocaciones por nombre; dos MyDocuments hacen especialmente inseguro ese método.

Reader mínimo: lookup del Task autorizado → puntero nativo durable si existe → proyección segura del documento sessions.events → selección por invocation_id real. No encontré un puntero task→native invocation/session expuesto en los handlers/rutas auditados; los GET existentes exponen Task/context graph (`api/routes/agents.py95-108,148-158`), no un endpoint de Events nativos. El native append conserva invocation_id, pero la traducción a Task no lo añade como vínculo verificable. Si el resolver solo tiene un contexto lógico candidato, necesita prueba inequívoca o devolver unavailable/ambiguous; la guarda existente por texto/tools/tiempo es heurística, no garantía.

Si realmente falta vínculo durable, pequeño stamp central RunConfig/task↔invocation de211 para futuras ejecuciones. No recupera por magia este histórico ni requiere eventstream/Web refactor212.

### 4. Por qué no resolver juntando los5 Tasks

Los4child Tasks son internals propios. El padre ya tiene sus delegaciones y resultados observados; unir internals introduciría evidencia que tal vez nunca recibió y volvería a crear el gran ETL. Evaluar un child es otra acción explícita, con su propio Task/captura/permisos. IDs de tool faltantes en child no invalidan automáticamente el root si sus observaciones directas están íntegras.

Además nuestro traductor ADK→Task fabrica tool_call_id UUID y resuelve responses por **última tool de autor/nombre**, no native FunctionCall.id (`runner.py1814-1843`). Eso puede perder/emparejar mal llamadas paralelas/repetidas. Los null IDs/operaciones discrepantes del DTO **pueden ser instrumentación/proyección**; no diagnostico error del provider/native ni reparo por apariencia sin Events reales. Mantener outer isError y nested status:error como datos distintos: completed/isError=false no significa todas las operaciones correctas, pero tampoco impone score0 al agente.

### 5. Permisos y privacidad

GET Task comprueba owner/admin/agents.read_all y sigue placeholders (`control_agents.py601-662`); su lectura no equivale a permiso para gastar modelo juez. No reutilizar session.is_admin o credenciales pegadas como autorización. API104 debe fijar permiso de la acción contextual y revalidar el objeto efectivo.

ISS012: no reenviar Task entero/configuration/graph/session_state al juez ni a logs. Solo proyección funcional necesaria con controles de213; preservar fuente A2Afinal versus ADKfinal, instrucciones históricas parciales y estados null/unavailable. El wizard pide thresholds/config/rúbricas; scores son salida, no inputs.

**Conclusión:** esta muestra justifica la acción “Evaluar esta ejecución” y aporta contexto histórico útil, pero no demuestra export nativo ni mapping. La frontera pequeña sigue siendo resolver autorizado por source_task_id→Events reales→SDK evaluate-only. Task adapter explícito solo si no hay nativos y se aprueba ese fallback; no targets registry, graph join ni frontend Web como prerrequisito.
