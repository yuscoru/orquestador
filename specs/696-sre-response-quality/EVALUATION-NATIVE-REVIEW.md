# Evaluación offline con eventos ADK y AppDetails: análisis para revisión

**Fecha:** 2026-12-03 · **Feature:** 696-sre-response-quality · **Estado:** propuesta de análisis,
pendiente de revisión y decisiones; no autoriza implementación, llamadas al juez, despliegue ni cambios
en ADO.

> **Dirección posterior del usuario:** incluir casos con errores y respuestas breves, y considerar
> orquestador, agente y playbook como targets. Las propuestas de este estudio de mantener filtros
> que excluyen esos casos quedan superadas. El usuario también ha decidido que la métrica de tools
> sea obligatoria, no solo de observación; sin AppDetails fiables la evaluación queda incompleta.
> El plan actualizado y las decisiones pendientes están en
> [PLAN-EVALUACION-OFFLINE-NATIVA.md](./PLAN-EVALUACION-OFFLINE-NATIVA.md).

## 1. Objetivo y alcance

Simplificar y mejorar la evaluación de ejecuciones reales de SOAR+ mediante los eventos ADK
persistidos en DocumentDB: seleccionar la evidencia correspondiente a una Task, transformarla con
el conversor de ADK, evaluar **sin reejecutar el agente** y aprovechar los AppDetails que el runner
capturará. Además, preparar `rubric_based_tool_use_quality_v1`, sin romper la evaluación actual,
sus resultados, la seguridad ni sus consumidores.

**Sin reejecución** significa no volver a ejecutar el agente evaluado, sus herramientas ni su flujo
A2A. Las métricas LLM-as-a-judge sí realizan llamadas al modelo juez y tienen coste y requisitos de
protección de datos.

Las tareas del runner R1/R2 se definieron en
[APPDETAILS-CAPTURE-TASKS.md](./APPDETAILS-CAPTURE-TASKS.md). El usuario indica que ya están creadas
en ADO; **en este análisis no se ha verificado su implementación ni despliegue**. Sus esquemas son
propuestas que deberán reconciliarse con lo efectivamente entregado.

Este análisis amplía la decisión de capturar AppDetails de diciembre y no convierte en vigente una
implementación antigua por el mero hecho de citarla. La simplificación CR-014/015/016 se dejó
pausada al volver al flujo anterior, según [plan.md](./plan.md). Las direcciones previas sobre
reemplazo del motor, configuración nativa, selectores y compatibilidad se recogen en
[NATIVE-EVAL-SIMPLIFICATION.md](./NATIVE-EVAL-SIMPLIFICATION.md) y sus CR vinculados; hay que
reconciliarlas con este nuevo alcance antes de asignar trabajo. No se propone mantener dos motores
permanentes ni eliminar funcionalidades útiles sin pruebas de paridad.

### Fuentes y límites de la revisión

- Código de trabajo inspeccionado: agentics `9b67033`, API `97d806a`, frontend `73f8812`, runner
  `b1b0ca6`. Las carpetas de trabajo pueden incluir cambios locales; estos hashes no prueban qué está
  desplegado ni que los archivos inspeccionados coincidan con el commit.
- El manifiesto de runner fija `google-adk[a2a]==1.27.5`; se ha contrastado la API con la fuente
  [ADK v1.27.5](https://github.com/google/adk-python/tree/v1.27.5/src/google/adk/evaluation).
  Validar la versión efectiva del entorno antes de implementar o ejecutar.
- Las observaciones de DocumentDB proceden de investigaciones previas de lectura limitada. En esta
  revisión **no** se han hecho nuevas consultas a DocumentDB, ejecuciones del agente ni llamadas a
  modelos jueces. No se demuestra compatibilidad universal ni paridad de puntuaciones.
- Las dos pruebas reales de conversión fueron sobre raíces de playbook del orquestador, no una
  muestra representativa de todos los agentes y casos.

## 2. Estado actual: qué ya hace SOAR+

```text
Tasks por target/ventana/IDs
  → extracción principal desde Task
  → si está incompleta: recuperación opcional desde sesión ADK
  → Execution propia (pregunta, respuesta, herramientas, procedencia)
  → Invocation ADK reconstruida por SOAR+
  → evaluadores ADK directos → agregación → resultado v4
```

| Componente | Comportamiento observado |
|---|---|
| [selection.py](../../../soarplus-agentics/agents/system-agent/sre_quality/extraction/selection.py) | Selecciona y filtra Tasks; aplica límites de escaneo y presupuesto de evidencia. |
| [defaults.py](../../../soarplus-agentics/agents/system-agent/sre_quality/orchestration/defaults.py) y [resolver.py](../../../soarplus-agentics/agents/system-agent/sre_quality/extraction/resolver.py) | Montan la fuente de Task como principal y la sesión ADK como fallback **solo** si la primera es incompleta. |
| [native.py](../../../soarplus-agentics/agents/system-agent/sre_quality/extraction/native.py) | Consulta una sesión proyectada y exige correlación; en agentes individuales utiliza también `app_name`. |
| [native_recovery.py](../../../soarplus-agentics/agents/system-agent/sre_quality/extraction/native_recovery.py) | Para agentes individuales correlaciona petición y tiempos; para raíz de playbook usa nombres de tools y rechaza empates. Correlaciona calls/responses por ID y genera evidencia para la Task. |
| [extractor.py](../../../soarplus-agentics/agents/system-agent/sre_quality/extraction/extractor.py) y [contract.py](../../../soarplus-agentics/agents/system-agent/sre_quality/contract.py) | Construyen `Execution` con respuesta, herramientas, auditoría y procedencia de entregables. |
| [scoring.py](../../../soarplus-agentics/agents/system-agent/sre_quality/evaluation/scoring.py) | Construye `Invocation` y eventos intermedios sintéticos; asigna autor `target`, genera un ID nuevo y crea AppDetails con herramientas **observadas**, no un catálogo completo. |
| [scoring_run.py](../../../soarplus-agentics/agents/system-agent/sre_quality/evaluation/scoring_run.py) | Usa directamente `evaluate_invocations` para hallucinations y calidad de respuesta, con tracking, concurrencia acotada y manejo de diagnósticos. No ejecuta el agente evaluado. |
| [persistence.py](../../../soarplus-agentics/agents/system-agent/sre_quality/persistence.py) | Valida y escribe el resultado canónico v4 en `a2a_tasks.agent_eval_results`. |

La selección actual de IDs dirigidos está limitada por el entrypoint a un target seleccionado; la
dirección de selectores heterogéneos documentada para CR-014 es una **propuesta**, no una capacidad
que deba darse por implementada. Mantener separado el número de Tasks muestreadas del número de
muestras del juez (`num_samples`).

## 3. Datos disponibles y asociación

```text
a2a_tasks.tasks
  id / contextId / status / history / metadata
  metadata.adk_invocation_ids[]       ← propuesto en R2
        │
        ▼
adk_sessions.sessions  (id = contextId)
  events[]: invocation_id, author, content, timestamp, ...
  eval_app_details                    ← propuesto en R1
    by_invocation[invocation_id][agent_name] → hash
    definitions[hash] → instrucción redactada + declaraciones de tools
```

La sesión puede contener eventos intercalados de un orquestador y de agentes A2A hijos; cada
invocación debe seleccionarse antes de convertir. El `app_name` de la sesión es mutable al reclamarla
otro agente, por lo que no identifica de forma fiable a todos sus autores históricos. En una
invocación también puede haber varios agentes locales.

Los `events[]` contienen llamadas y respuestas ADK, pero no garantizan que la traza esté completa;
las claves Mongo con `.`/`$` pueden haber sido saneadas por el runner, por lo que no se debe afirmar
que el contenido persistido es byte a byte idéntico al original. No se deben reconstruir
instrucciones históricas desde el código actual.

Para Tasks nuevas se propone usar `adk_invocation_ids`, verificando pertenencia a sesión y Task;
para históricas, conservar correlación de respaldo y registrar que es heurística. Si falta, es
ambigua o contradictoria, devolver motivo explícito; no asociar la primera coincidencia ni convertir
un error de instrumentación en un cero de calidad.

**Varias invocaciones en una Task:** queda por decidir si se evalúan todas, cuál es la unidad del
resultado y cómo se agrega. No escoger automáticamente la última. También hay que decidir el
comportamiento cuando hay IDs presentes pero inválidos; un fallback silencioso no debe ocultar un
enlace corrupto.

## 4. Conversión nativa: evidencia y límites

Las pruebas anteriores seleccionaron una sola invocación de dos sesiones reales y pasaron los
eventos por ADK 1.27.5:

| Evidencia | Resultado | Límite |
|---|---|---|
| [Prueba 216](./results/2026-11-05-agentics-216-native-conversion-proof.md) | 22 eventos → 1 Invocation, 20 intermedios y 10 pares call/response; final ADK igual a la respuesta publicada en esa muestra. | Correlación única observada, no FK persistida; sin scoring. |
| [Prueba 217](./results/2026-11-05-agentics-217-native-conversion-proof.md) | 20 eventos → 1 Invocation, 18 intermedios y 9 pares; final igual en esa muestra. | Misma limitación; sin scoring. |

En ambas, la entrada nativa tenía dos partes de texto y la Task usada para correlacionar aportaba
una. Conservar las partes permitidas y su orden; no reemplazar la entrada nativa por el primer texto
de la Task sin una regla explícita.

[`EvaluationGenerator.convert_events_to_eval_invocations`](https://github.com/google/adk-python/blob/v1.27.5/src/google/adk/evaluation/evaluation_generator.py)
agrupa por `invocation_id` y crea `Invocation` con `user_content`, `final_response`,
`intermediate_data` y, si se proporciona, `app_details_per_invocation`. Los eventos intermedios
resultantes conservan autor y contenido, no todos los atributos del `Event`. El conversor no verifica
pertenencia a una Task, completitud, permisos, seguridad ni integridad de las claves Mongo. En 1.27.5
el último evento user y el último candidato final del grupo prevalecen: validar antes los turnos y
el alcance.

Ejemplo **esquemático**, no implementación lista para ejecutar:

```python
# selected_safe_documents: una invocación seleccionada y saneada; nunca toda la sesión compartida.
events = [Event.model_validate(item) for item in selected_safe_documents]
invocations = EvaluationGenerator.convert_events_to_eval_invocations(
    events=events,
    app_details_per_invocation={invocation_id: validated_app_details},
)
# Validar número de invocaciones, identidad, entrada, final y evidencia necesaria por métrica.
```

Una invocación sin llamadas puede ser válida; su ausencia no demuestra por sí sola que la traza esté
incompleta. La validación de pares y cobertura debe depender de lo que se observe y de la métrica.
Tampoco debe confundirse grounding o metadatos de búsqueda con una FunctionCall: el conversor no
garantiza que todos los datos de grounding queden representados en `InvocationEvents`.

## 5. Seguridad y procedencia de la evidencia

Antes de construir `Event` y antes de enviar datos al juez:

1. Consultar por Task/contexto autorizado y con proyección mínima; no usar el `get_session`
   parcheado del runner como lector, porque puede reclamar la sesión y escribir `app_name`.
2. No leer `session.state`, acciones de auth ni otros datos que no hagan falta. No usar la lectura
   de sesiones como bypass de permisos existentes.
3. Excluir partes con `thought` y firmas, además de sanear texto, argumentos, outputs, instrucciones
   y declaraciones de tools según una política explícita aprobada. El ejemplo del plugin del
   [anexo A](./APPDETAILS-CAPTURE-TASKS.md) **no garantiza** la eliminación de todos los secretos o
   datos personales: la redacción en texto libre y esquemas necesita diseño y pruebas.
4. En la prueba 217 algunos IDs de FunctionCall/FunctionResponse contenían un sufijo asociado a
   `thought_signature`. Mantener igualdad exacta para emparejar en memoria, pero no imprimir IDs
   completos. Definir y probar qué ID se envía al juez sin romper el pairing; eliminar solo el campo
   `thought_signature` no garantiza que el payload esté libre de firmas.
5. Si faltan campos, hubo redacción que invalida una evaluación, se excede el presupuesto o hay
   errores de lectura, registrar motivo sin exponer payload ni producir un cero de calidad.
   No truncar silenciosamente una evidencia causal necesaria.

La presencia histórica de credenciales en `state` y en extensiones de Tasks fue detectada
previamente. Su remediación es una tarea de seguridad separada; no copiar esos datos a la nueva
evidencia ni asumir que la redacción propuesta resuelve el almacenamiento existente.

## 6. AppDetails y métricas

Para cada invocación, construir `AppDetails.agent_details` usando las definiciones capturadas para
los nombres ADK reales de los autores, no los nombres de target de SOAR+. Validar schema version,
referencias a hashes, estructura, autores y herramientas. `tool_declarations` de ADK admite
`ToolListUnion`; no descartar silenciosamente variantes al deserializar. Comprobar el contrato real
que entregue el runner y el caso de definiciones que cambian durante una invocación.

La calidad de respuesta de ADK 1.27.5 busca instrucciones por el autor del primer evento intermedio.
Si el autor no aparece en `AppDetails`, puede lanzar error. No basta con pasar un snapshot correcto:
hay que asegurar que autores y claves coinciden, incluyendo casos sin eventos intermedios.

| Origen | Dos métricas actuales | Métrica nueva de tools: propuesta |
|---|---|---|
| Snapshot completo y fiable | Aportar instrucciones y declaraciones capturadas; registrar origen. | Ejecutar con rúbricas y evidencia suficiente. |
| Histórico sin snapshot | Mantener comportamiento compatible; indicar que el inventario es solo observado, no exhaustivo. | Marcar no disponible, no cero, hasta decidir otra política. |
| Snapshot inválido, incompleto o variable | Registrar motivo y aplicar una política explícita; no presentar el catálogo como completo. | Propuesta: no disponible cuando el snapshot no permita evaluarla con fiabilidad. |

Importante: el resolver actual solo abre el fallback nativo cuando la fuente principal está
incompleta. Para disponer de AppDetails incluso con evidencia principal completa habrá que modificar
esa ruta o introducir una lectura limitada del snapshot; añadirlo solo en el fallback no basta.

### Métrica de tools

En ADK 1.27.5 la clase es `RubricBasedToolUseV1Evaluator`. Recibe entrada, llamadas/respuestas,
declaraciones y rúbricas; no necesita una trayectoria de referencia exacta. La configuración requiere
`EvalMetric(criterion=RubricsBasedCriterion(..., rubrics=[Rubric(...)]))`, **no** una lista de
strings como criterio. El ejemplo corregido está en
[Anexo B.4](./APPDETAILS-CAPTURE-TASKS.md#b4-métricas-contexto-para-las-actuales-y-una-nueva-de-rúbricas).

Las rúbricas deben permitir no usar tools cuando no sean necesarias y valorar únicamente el alcance
observable: en A2A, las herramientas internas del hijo no son necesariamente visibles en la
invocación del padre. Las instrucciones reales enriquecen `hallucinations_v1` y
`rubric_based_final_response_quality_v1`; la nueva métrica evalúa el uso de herramientas.

**Propuesta para revisión:** introducir la tercera métrica en observación, con disponibilidad
explícita, IDs propios de rúbrica y sin alterar veredicto/checkpoint existentes hasta calibrar.
Separar rúbricas y diagnósticos de las dos métricas para evitar colisiones de IDs. Los valores,
umbrales y número de muestras del ejemplo son ilustrativos, no decisiones aprobadas.

## 7. Evaluación sin ejecutar el agente

El camino mínimo ya existe: evaluadores ADK directos sobre `Invocation` histórica:

```python
result = await evaluator.evaluate_invocations(
    actual_invocations=[invocation_historica],
    expected_invocations=None,
)
```

Las métricas consideradas admiten esta forma sin referencia esperada; el juez sí se ejecuta. Para
contrastes que requieren referencia, esta debe ser curada por separado: una ejecución observada no
es automáticamente un «golden».

`LocalEvalService.evaluate()` también separa inferencia y evaluación, pero requiere contratos de
`EvalCase`/gestión de eval sets y consulta un servicio de sesiones para detalles. No es necesario
para el camino mínimo actual. Evitar `perform_inference`, rutas de Web que ejecutan el agente y
`AgentEvaluator.evaluate` para esta evaluación offline. Véase
[análisis del evaluador](./results/2026-11-04-agentics-211-native-events-evaluate-only.md).

## 8. Mapa de cambios para una posible implementación

| Zona | Cambio a diseñar | Invariante o riesgo |
|---|---|---|
| Selección Task | Proyectar `metadata.adk_invocation_ids`; conservar el ID y contexto de la Task, intervalos y selección. | No alterar permisos, ventanas, muestreo, exclusiones o límites sin decisión. |
| Lectura de sesión | Lectura read-only y proyección mínima de eventos y `eval_app_details`, también cuando Task ya es completa. | `app_name` mutable; no cargar state ni reclamar sesión; evitar consultas masivas. |
| Correlación | Usar enlace nuevo validado; registrar origen y motivo; diseñar fallback histórico y multiinvocación. | No cruzar eventos de agentes ni aceptar correlación ambigua. |
| Evidencia nativa | Sanear, validar y convertir eventos con ADK; conservar procedencia y orden. | No perder entradas multipartes, tools, errores, IDs o información funcional por proyección. |
| Respuesta / entregables | Comparar `Invocation.final_response` con la respuesta A2A y las solicitudes de publicación. | No cambiar silenciosamente qué se juzga; preservar auditoría y política de entregables actual. |
| Contrato interno | Transportar Invocation segura y origen/versiones de evidencia y AppDetails sin guardar payload sensible. | Adaptar `Execution`/tipos solo donde sea necesario y verificar compatibilidad v4. |
| Scoring | Usar Invocation nativa; adaptar autores, snapshots y nueva métrica. | Preservar políticas, parser, diagnósticos, tracking, coste, concurrencia y cancelación útiles. |
| Agregación/persistencia | Versionar evidencia/configuración y reflejar disponibilidad y procedencia. | Conservar escritor canónico, estadísticas, control de seguridad, resultados históricos y checkpoints. |
| API / frontend | Si se aprueba exponer la nueva métrica, ampliar contratos, proyecciones y pantallas. | No hacer que los puntos históricos requieran una tercera métrica para seguir visibles. |

La API actual fija las dos métricas en
[documentdb.py](../../../soarplus-api/api/AWS/documentdb.py) y modelos/controlador de Quality;
el frontend también las tipa explícitamente en
[types.ts](../../../soarplus-frontend-app1/src/lib/types.ts). Guardar una tercera métrica no la
hará visible automáticamente. Ampliar API/UI es una decisión de alcance, no un efecto implícito.

## 9. Plan gradual y validación de no regresión

1. **Contrato y fixtures offline.** Definir el alcance Task/invocación, procedencia, política de
   respuesta y redacción. Preparar sesiones sintéticas, sin red ni credenciales.
2. **Selección y conversión.** Introducir la ruta nativa bajo activación controlada de validación.
   El flujo actual se mantiene durante la comparación; no se establece un segundo motor permanente.
3. **Comparar evidencia.** Para el mismo caso, comparar input multipartes, respuesta elegida,
   calls/results, autores, outputs, exclusiones y entregables, además de estado y procedencia.
   Registrar diferencias justificadas; no exigir igualdad artificial de puntuaciones del juez.
4. **Integrar AppDetails y tercera métrica.** Comprobar cobertura real de R1/R2, compatibilidad
   histórica y snapshot inválido; proponer observación antes de que decida el veredicto.
5. **Calibrar y decidir consumo.** Diferenciar versión de evidencia, catálogo capturado/observado,
   configuración/rúbricas/modelo juez y muestra. No comparar como equivalentes ventanas con
   entradas o criterios distintos. Decidir exposición API/UI y umbrales con datos.
6. **Simplificar y retirar.** Una vez demostrada la paridad de comportamientos necesarios, retirar
   reconstrucción redundante y pruebas exclusivas del código retirado, conservando las capacidades
   útiles y adaptando tests. Acordar despliegue y rollback antes de sustituir la ruta existente.

### Matriz mínima de pruebas

- Sesión compartida con padre, hijos A2A e intercalado; varios agentes locales con autores reales.
- ID exacto válido, ausente, ajeno, duplicado, inconsistente y varias invocaciones por Task;
  correlación histórica única/ambigua y raíz de playbook.
- Entrada multipartes, varios user/final, evento parcial, orden, ausencia de final y diferencia
  entre final ADK y respuesta A2A; entregables y errores publicados.
- Sin tools, MCP, llamadas paralelas, IDs faltantes o repetidos, resultados huérfanos y errores de
  tools; payload de tamaño límite y superior al presupuesto.
- Thought y firma en partes y en IDs, secretos en texto/argumentos/outputs/declaraciones, y
  comprobación de payload al juez y logs seguros.
- Snapshot completo, ausente, inválido, schema desconocido, hash faltante, variantes de tools y
  definición variable; coincidencia entre autor y clave de AppDetails.
- Juez/parser no disponible, rúbrica no evaluada, cancelación, concurrencia, coste y tracking:
  no convertir indisponibilidad en cero ni avanzar checkpoint indebidamente.
- Contrato v4, lecturas históricas, selecciones y ventanas actuales; API/UI siguen viendo las dos
  métricas y no pierden puntos previos por añadir la tercera.
- Prueba con dobles que falle si el flujo offline crea un Runner o invoca agente o tools; juez
  simulado para las pruebas automatizadas.

Las pruebas funcionales con datos reales y/o modelos jueces requieren autorización separada,
entorno acotado y tratamiento de datos aprobado. El análisis actual no demuestra paridad, ausencia
total de datos sensibles ni scores nuevos.

## 10. Decisiones y dependencias pendientes

1. Verificar entrega y formato real de R1/R2, retención y compatibilidad con carga de sesiones.
2. Determinar unidad y agregación de Tasks con varias invocaciones; comportamiento ante ID corrupto.
3. Elegir explícitamente respuesta ADK, entrega A2A o regla diferenciada; conservar procedencia.
4. Aprobar política de egress/redacción y tratamiento de IDs con firmas y snapshots variables.
5. Definir política de snapshot ausente/inválido para cada métrica; no inventar histórico.
6. Aprobar rúbricas de tools, muestras del juez, fase de observación, umbrales y veredicto.
7. Decidir alcance y orden de implementación: simplificación CR previa, compatibilidad de selectores
   y monitorización, activación transitoria, exposición API/UI y rollback.
8. Revisar el ejemplo del plugin del adjunto con el equipo runner: callbacks, persistencia,
   concurrencia, durabilidad, límites de tamaño y seguridad deben validarse; es ilustrativo.

## 11. Referencias de trabajo

- [Tareas de captura AppDetails y ejemplos](./APPDETAILS-CAPTURE-TASKS.md).
- [Análisis de conversión y evaluate-only](./results/2026-11-04-agentics-211-native-events-evaluate-only.md).
- [Prueba de conversión 216](./results/2026-11-05-agentics-216-native-conversion-proof.md) y
  [prueba 217](./results/2026-11-05-agentics-217-native-conversion-proof.md).
- [Simplificación nativa y decisiones históricas](./NATIVE-EVAL-SIMPLIFICATION.md);
  [plan vigente y estado de pausa](./plan.md).
- ADK 1.27.5:
  [conversor](https://github.com/google/adk-python/blob/v1.27.5/src/google/adk/evaluation/evaluation_generator.py),
  [criterios](https://github.com/google/adk-python/blob/v1.27.5/src/google/adk/evaluation/eval_metrics.py),
  [métrica de tools](https://github.com/google/adk-python/blob/v1.27.5/src/google/adk/evaluation/rubric_based_tool_use_quality_v1.py)
  y [modelos de AppDetails](https://github.com/google/adk-python/blob/v1.27.5/src/google/adk/evaluation/app_details.py).
