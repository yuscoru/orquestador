# Evidence parity — plan pendiente de aprobación

Decisión del usuario: el juez debe recibir todos los datos funcionales visibles en Monitorización, conservando estructura JSON/texto y aplicando únicamente redacción de secretos, controles explícitos de tamaño y metadata de completitud/procedencia.

No implementar todavía. Antes auditar la reorganización de Agentics y resolver qué archivos son implementación, adapters de compatibilidad o legacy.

Dirección acordada para simplificar:
- retirar del camino del juez `evidence_catalog`, allowlists, `safe_input` y `argument_evidence` como filtros/proyecciones;
- no resumir ni eliminar argumentos u outputs funcionales;
- conservar los argumentos y outputs tal como están almacenados, manteniendo su tipo JSON o texto;
- la única normalización funcional será intentar interpretar como JSON un output textual válido; si no es JSON válido, conservarlo como texto;
- no aplicar recorte de tamaño por defecto; si el proveedor ADK impone un límite, fallar explícitamente o reportar incompletitud, nunca truncar silenciosamente;
- conservar el input inicial de la task como unidad independiente y no confundir todos los mensajes `agent` de A2A con entradas conversacionales: en el caso auditado son acknowledgements/status asociados a llamadas de tools/subagentes; los contextos relevantes llegan por los eventos call/result correlacionados;
- si existen múltiples user parts reales, preservarlas en orden y como `Part` separadas dentro del contenido ADK cuando sea posible, sin concatenación artificial;
- investigar si la concatenación observada en Monitorización es presentación UI o dato persistido;
- mantener únicamente la correlación necesaria (`tool_call_id`, nombre, fase, orden), la semántica playbook root-only y agente individual por task;
- no ejecutar redacción de secretos en esta fase, bajo la premisa de que los agentes/tools no deben producirlos en argumentos; validar esta premisa con snapshots read-only antes de enviar datos a jueces externos;
- validar con snapshots reales de `securityalertanalysisv2` y comparación frontend/API/evaluator;
- introducir payload v2 en shadow antes de cambiar jueces.

Decisión aprobada por el usuario: se acepta preservar múltiples inputs/user parts reales como partes separadas en ADK, en lugar de concatenarlos artificialmente. La auditoría aclara que los mensajes `agent` observados en A2A no son automáticamente inputs adicionales: deben tratarse como status/protocolo y mantenerse en sus eventos de evidencia, no presentarse como mensajes del usuario.

## Próximo paso aplazado

Levantar SystemDevAgent con estos cambios y preparar una evaluación controlada de una task de playbook del estudio previo. Antes de ejecutar jueces, instrumentar/validar el tracking del payload exacto que recibe cada juez, comparándolo con el snapshot de Monitorización. Esta fase queda pendiente y no se ejecuta ahora.
