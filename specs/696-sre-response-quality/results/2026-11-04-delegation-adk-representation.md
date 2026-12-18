# Aclaración arquitectónica — delegaciones SOAR+ → ADK

Pregunta del usuario: si se representan como pares function_call/function_response dentro de invocation_events o como ejecución multiagente reconstruida, y efecto sobre delegacion_necesaria_y_suficiente/manejo_errores_subagentes.

Base confirmada de nuevo: Agentics HEAD f42d5f1; lectura directa de código y SDK local ADK1.27.5, sin imports/tests/modelos/DB. Esta respuesta aclara el método existente, no autoriza cambios.

## Respuesta exacta

Es la primera representación: una Invocation sintética por task evaluada (por métrica, con una variante adicional para grounding), no un grafo ADK de agentes/invocations hijas. Cada delegación correlacionada incluida en la proyección se convierte en un InvocationEvent con author=target y Content(role=model) con DOS partes: FunctionCall y FunctionResponse con mismo id/name. Una delegación genérica usa name=call_sub_agent; agent_name y la solicitud delegada viajan en args si están registrados. La respuesta es el output/error registrado en la evidencia local del padre, NO una consulta independiente al Task del hijo.

Ejemplo conceptual, no salida observada ni fixture ejecutada:

```text
Invocation(root-task)
  user_content = solicitud local recibida
  intermediate_data.invocation_events = [
    Event(author=target, content(role=model, parts=[
      FunctionCall(id=c1, name=call_sub_agent,
                   args={agent_name: WhoisAgent, user_query: ...}),
      FunctionResponse(id=c1, name=call_sub_agent,
                       response={tool_result: resultado_registrado,
                                 evaluation_argument_evidence: ...,
                                 evaluation_identity_evidence: ...})
    ]))
  ]
  final_response = texto final extraído de status.message
  app_details.agent_details = { target: declaraciones_observadas }
```

Los wrappers de metadatos son condicionales; listas/escalares se envuelven para cumplir FunctionResponse.response dict. Todos los autores se normalizan al target; la identidad del subagente está en argumentos/respuesta y metadata de identidad, no como AgentDetails separado. invocation_id es un UUID sintético, no un vínculo recuperado al invocation_id runtime del hijo.

## Evidencia de implementación

- `tools/sre-response-quality/sre_quality/command/log_eval.py:657-677`: selecciona evidence_role=orchestrator para perfil orchestrator, playbook para target playbook, individual para otros.
- `.../extraction/evidence_projection.py:195-219`: para orchestrator/playbook conserva delegaciones subagent raíz; filtra tool/MCP locales, no recorre tasks hijas. `:58-83` construye tool_records con args, output/error, orden e identidad.
- `.../evaluation/adk_scoring.py:64-104`: bucle records→InvocationEvent, mismo author y par call/response dentro del mismo Content.
- `.../evaluation/adk_scoring.py:107-134,175-193`: un AgentDetails del target y una Invocation por item; UUID sintético.
- `.../command/log_eval.py:521-529,582-595`: quality usa esas invocations; no genera subinvocations ni recupera árbol de tasks.
- SDK local `google/adk/evaluation/rubric_based_final_response_quality_v1.py:269-313`: formatea esos pares como response_steps y añade solicitud, final, instrucciones/declaraciones y rúbricas.
- SDK local `eval_case.py:239-255`: empareja por call ID. `llm_as_judge_utils.py:117-155`: serializa lista de pasos con tool_call y tool_response.
- `tools/sre-response-quality/tests/test_evidence_contract.py:58-68`: prueba declarada para root delegations sin internals de hijos; leída, no ejecutada.

`...` en referencias de producto = `tools/sre-response-quality/sre_quality`.

## Qué conserva / qué no

Conserva los pares registrados y correlacionados, su orden de llamada, argumentos visibles, respuesta/error local y final del padre. No es una evaluación exclusivamente de la respuesta final: quality sí recibe los pares dentro de response_steps.

No conserva el interleaving temporal: call A, call B, result B, result A pasa a par A y par B, por orden de llamada. No se transportan explícitamente timestamps reales en esos eventos sintéticos. No se incluyen los textos intermedios del padre salvo contenido que haya quedado en campos enviados, ni sus herramientas directas filtradas por rol; no existe inventario histórico completo o instrucción histórica reconstruida. No se cargan internals del hijo ni preprocessing vecino como grounding de la raíz. Resultado del hijo aquí significa resultado registrado como retorno de la delegación del padre, no toda la ejecución/artefactos del hijo.

No es necesario reconstruir cada hijo como agente ADK para juzgar lo que el padre observó; excluir internals ajenos es razonable. Pero llamar a esta proyección «toda la trayectoria observable del orquestador» no está justificado: es un subconjunto mediado por delegaciones y su completitud no está certificada por el productor.

## Efecto en rúbricas

Definiciones actuales `tools/sre-response-quality/eval_profiles/orchestrator.json:20-26`:

- delegacion_necesaria_y_suficiente: compara pertinencia/cobertura de delegaciones registradas con el encargo; no exige menor número absoluto ni internals. Puede juzgar pares correctamente registrados. La suficiencia global o una omisión no es demostrable a partir de una traza de cobertura unknown. Filtrar herramientas locales puede retirar comprobaciones obligatorias que la rúbrica quiere verificar en evidencia propia.
- manejo_errores_subagentes: puede examinar errores retornados, delegaciones posteriores y respuesta final. La rúbrica dice explícitamente que sin fallos/incompletos registrados se cumple, por lo que una pérdida total de instrumentación puede producir optimismo, distinto de ejecución realmente sin errores. Para fallos parciales detectados la ruta normal no llama al juez: marca unavailable; eso es correcto.

Precisión adicional: EvidenceProjection conserva isError por separado en tool_records, pero build_invocation_events NO copia ese flag a un discriminador ADK. Sí transporta el cuerpo event.error como respuesta y cualquier indicador que ya contenga ese cuerpo. Un error solo distinguible por el flag exterior puede perder su condición explícita de error. Riesgo de representación identificado estáticamente; no afirmación de pérdida de todos los errores ni incidente observado.

Las dos son rúbricas propias de SOAR evaluadas por rubric_based_final_response_quality_v1, no una métrica ADK de trayectoria multiagente ni una comparación con trajectory golden.

## Recomendación arquitectónica no aprobada

Mantener evaluación root-local mediante llamadas/respuestas, sin reconstrucción multiagente indiscriminada, pero:
1. Acreditar cobertura y alcance, no inferirla de ausencia de pares rotos.
2. Conservar lo que la raíz realmente observó, incluidas herramientas directas pertinentes si la política/rúbrica lo requiere; excluir internals de hijos que nunca recibió.
3. Hacer explícitos identidad/call ID, éxito/error/incompleto/cancelado, procedencia y orden/tiempos cuando hagan falta para la propiedad.
4. Comprobar contrato hasta el prompt formateado del SDK, con tests sin LLM para fallos, retries, paralelo y traza vacía/unknown; no solo comprobar estructuras antes del adaptador.
5. Para evaluar E2E, añadir una evaluación separada con ejecución correlacionada; no adjudicar al padre conocimiento retrospectivo del interior de sus hijos.
