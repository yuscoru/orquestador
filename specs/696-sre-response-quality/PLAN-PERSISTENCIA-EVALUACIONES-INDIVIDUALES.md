# Plan y tareas: evaluaciones individuales de calidad

**Feature:** US 696 · **Fecha:** 2026-12-10 · **Estado:** propuesta en implementación inicial.

Este documento define trabajo futuro y documenta la evidencia puntual indicada en §2; no acredita
despliegue general ni creación de tareas en Azure DevOps. Los identificadores `PI-*` son locales
y no sustituyen los IDs existentes de la feature. El plan anterior de evaluación offline es histórico donde se
opone a las decisiones posteriores recogidas aquí y en el checkpoint de Agentics.

## 1. Objetivo y decisiones

Evaluar una Task histórica sin reejecutar el agente, persistir **un registro por evaluación
individual** y permitir su consulta por target. Una nueva evaluación deliberada de la misma
Task crea otro registro; una repetición técnica de la escritura de la misma evaluación no
debe crear un duplicado ni sobrescribir una evaluación distinta.

La página inicial de la nueva vista lista los **targets evaluados**, siguiendo como referencia
la presentación y navegación de la vista actual: una fila por `(tipo, target)` con número de
evaluaciones y resumen de la última evaluación individual (fecha, estado y resultados de las
tres métricas). La última se determina por fecha de evaluación y desempate por ID, incluso si
está incompleta; no se sustituye por la última que tenga todos los scores.

Al seleccionar un target se muestran sus **10 evaluaciones individuales más recientes**, con
paginación para las anteriores, acceso a cada detalle y un **gráfico temporal de evolución de
las tres métricas**, a partir de las evaluaciones individuales cargadas. Inicialmente representa
esas 10 y, al cargar páginas anteriores, incluye también los puntos cargados. El gráfico no
requiere agregados: un punto corresponde a una evaluación, no a una media por ventana.

Un agregado por rango de fechas es una posible capacidad posterior, no un prerrequisito de la
evaluación ni del gráfico temporal. El rango filtra consultas: no define una ventana que el
evaluador deba procesar o persistir.

Se acuerda un contrato nuevo, sencillo y versionado. Los resultados y la vista del flujo anterior
permanecen separados durante la transición; no se migran ni se borran. No se presentan como
equivalentes una media histórica por ventana y una puntuación individual.

**Pendiente de decisión:** si, cómo y durante cuánto tiempo se guardan las respuestas completas
del juez. El nuevo diseño debe permitir vincular evidencias futuras, pero el alcance inicial no
autoriza persistir texto bruto ni redactado, ni exponerlo por API. Las capturas locales
existentes siguen siendo privadas y no se importan automáticamente.

## 2. Estado real y límites

- [selection_preview.py](../../../soarplus-agentics/agents/system-agent/sre_quality/orchestration/selection_preview.py)
  procesa las Tasks seleccionadas, crea un `EvalTracking` por Task y escribe revisiones del
  resultado individual. Devuelve `persisted: true` cuando el procesamiento y la escritura
  final terminan correctamente.
- El 10 de diciembre se verificaron por lectura dos documentos reales de la misma Task y target,
  con IDs distintos, en `sre_quality_evaluations`: uno con `NOT_EVALUATED` en dos métricas y
  otro con las tres puntuadas. El segundo se contrastó con la salida de su Task operativa.
  Esto acredita escrituras y lecturas puntuales, no la creación implícita de una colección
  previamente inexistente, los fallos reales, concurrencia ni rendimiento.
- Pasaron 117 pruebas focalizadas con ADK 1.27.5 y dobles, usando `--noconftest`. Hay capturas
  privadas del juez; no demuestran por sí mismas la corrección del juicio.
- El contrato [v4 anterior](../../../soarplus-agentics/agents/system-agent/sre_quality/contract.py)
  representa mediciones de ventana; su writer no es el contrato del flujo nuevo.
- La [lectura anterior de la API](../../../soarplus-api/api/AWS/documentdb.py) selecciona puntos
  v4 con scores numéricos de alucinaciones y respuesta y solo contempla esas dos métricas.
  La [vista actual](../../../soarplus-frontend-app1/src/app/quality/page.tsx) consume ese contrato.
  No se reutiliza el filtro para descartar evaluaciones individuales incompletas.
- El flujo actual distingue `agent`, `orchestrator` y `playbook`. No se fuerza el tipo
  `orchestrator` al enum anterior ni se inventa una identidad cuando falta evidencia.
- La correlación histórica Task-invocación es provisional. Los enlaces explícitos del runner y
  AppDetails siguen siendo dependencias externas no verificadas; no se presuponen disponibles.
- La rúbrica de tools se ejecuta hoy incluso sin AppDetails o sin llamadas observadas, por
  decisión posterior a la del plan offline del 3 de diciembre. Se conserva ese comportamiento
  experimental; no se convierte automáticamente en cero ni en no evaluada por falta de catálogo.

## 3. Contrato propuesto

**Propietario del resultado persistido:** Agentics/SystemAgent. **Consumidor:** API, propietaria
de su contrato HTTP/OpenAPI; frontend consume la API, nunca accede a DocumentDB directamente.
El contrato definitivo y sus fixtures pertenecen al repositorio propietario y se revisan
conjuntamente antes de implementar los consumidores. Los nombres siguientes son descriptivos,
no una especificación de campos definitiva.

Cada registro contempla:

1. Versión de esquema, `eval_run_id`, Task histórica, Task operativa si se conoce, timestamps UTC,
   target y tipo. Distinguir Task operativa de Task evaluada y preservar identidad desconocida.
2. Estado de procesamiento y procedencia de la evidencia: conversión, atribución histórica o
   explícita cuando exista, errores estructurados y límites conocidos, sin conversaciones.
3. Las métricas `hallucinations_v1`, `rubric_based_final_response_quality_v1` y
   `rubric_based_tool_use_quality_v1`, cada una con `score` nullable, estado ADK, umbral y
   diagnóstico disponible. Una métrica ausente, no iniciada, fallida o no evaluada no es cero.
4. Por rúbrica: identificador, puntuación nullable y cobertura. Los textos de configuración
   pueden recuperarse mediante una referencia/versionado aprobado; las justificaciones
   generadas por el juez quedan sujetas a la decisión de evidencias sensibles.
5. Condiciones de interpretación: AppDetails disponible o no, número de llamadas observadas,
   advertencia experimental y configuración efectiva identificable por métrica, incluida
   versión ADK, modelo, umbral, rúbricas y opciones relevantes cuando se conozcan. Un hash
   necesita canonicalización y una versión definida; no inventar valores ausentes.
6. Referencia opcional y estado explícito de disponibilidad de evidencia del juez; sin rutas
   locales, texto, prompts, argumentos de herramientas, conversaciones ni credenciales.
   Identidad futura: evaluación, métrica, fase, muestra y llamada; no afirmar cobertura de
   reintentos internos o de metadatos que ADK no haya expuesto.

No hay score ni veredicto global que mezcle métricas diferentes. `PASSED`/`FAILED` reflejan el
resultado de cada métrica ADK, no una garantía de corrección. La cobertura incompleta y la
ausencia de AppDetails permanecen visibles aunque ADK devuelva `PASSED`. No se deduce
`not_applicable` de un `yes`: solo se registra si existe una señal estructurada fiable.

La colección elegida es `sre_quality_evaluations`, separada de `agent_eval_results`. Se han
verificado escrituras y lecturas reales puntuales, pero no que el primer upsert cree una
colección previamente inexistente ni los permisos de todos los consumidores. No se crearán
índices secundarios inicialmente: se evaluarán más adelante según consultas y rendimiento.
La identidad por `_id` sigue siendo necesaria para
idempotencia. No se establece un mecanismo de transacción o un almacenamiento de evidencias
sin verificar soporte. Retención y backups se dejan a la gestión operativa correspondiente.

## 4. Consulta y seguridad

- API nueva y versionada o rutas segregadas, sin alterar los contratos anteriores: catálogo por
  `(target_type, target)` con conteo y resumen de la evaluación individual más reciente, lista
  por target con límite inicial 10, y detalle por `eval_run_id`. La lista debe proporcionar
  fecha, identificador y scores/estados de las tres métricas para construir el gráfico.
  La forma exacta de rutas, filtros y cursores se aprueba con el contrato HTTP.
- Orden descendente por fecha de evaluación y desempate estable por ID. Definir límites de
  página, tratamiento de empates/inserciones concurrentes y comportamiento para `target`
  homónimo entre tipos. El detalle incluye métricas parciales; el listado no las descarta.
- Autorización en servidor y proyecciones explícitas por superficie. No asumir que
  `quality.view` concede acceso al contenido de un juez ni que el usuario puede leer cualquier
  Task. Verificar el alcance efectivo tanto de lectura de resultados como de las fuentes.
- Antes de crear una colección con datos sensibles, revisar **todas** las vías existentes de
  acceso, incluidas rutas genéricas de colecciones, credenciales de servicio, logs y backups.
  La existencia de una ruta protegida no basta si otra permite leer la misma información.
  Sin política aprobada no se persiste ni expone texto del juez.
- La consulta agregada futura debe definir si el rango usa fecha de evaluación o de ejecución
  histórica, y cómo tratar re-evaluaciones. Por métrica muestra numerador, denominador y
  conteos de no evaluadas/fallidas; nunca usa ausencia como cero. No combina configuraciones
  diferentes sin advertirlo o separarlas. No se exige agregar para entregar la vista individual.

### 4.1. Contrato HTTP inicial para PI-06 y PI-08

Las decisiones de acceso de este apartado fueron indicadas por el usuario el 10 de diciembre.
Las rutas, nombres y reglas de paginación siguientes concretan la propuesta técnica para
implementar y revisar conjuntamente en API/frontend; el OpenAPI y las pruebas de contrato de
la API serán la referencia ejecutable. El contrato de almacenamiento sigue perteneciendo a
Agentics; esta proyección HTTP no expone automáticamente todos sus campos.

**Rutas nuevas**, bajo `/quality/individual`, sin modificar las rutas anteriores:

| Operación | Parámetros | Respuesta |
|---|---|---|
| `GET /quality/individual/targets` | `limit` opcional (por defecto 100, máximo 500), `cursor` opcional y `target_type` opcional | `items` con `target_type`, `target`, `evaluation_count` y `latest`; `next_cursor` nullable. |
| `GET /quality/individual/evaluations` | `target_type` y `target` obligatorios como parámetros de consulta; `limit` opcional (por defecto 10, máximo 100), `cursor` opcional | `items` con resúmenes individuales y `next_cursor` nullable. |
| `GET /quality/individual/evaluations/{eval_run_id}` | ID de 32 caracteres hexadecimales minúsculos | Detalle de una evaluación, incluidas las que no tienen target identificable. |

Cada `latest` y cada elemento del historial incluye `eval_run_id`, `historical_task_id`,
`target_type`, `target`, `started_at`, `updated_at`, `state` y `metrics`. `metrics` es un
objeto con las tres claves exactas `hallucinations_v1`, `rubric_based_final_response_quality_v1`
y `rubric_based_tool_use_quality_v1`; cada valor incluye `state`, `status`, `score` y
`threshold`, conservando `null` cuando corresponda. Ningún campo ausente se convierte en cero
ni se calcula un veredicto global. El detalle añade `schema_version`, `operation_task_id`,
`revision`, `reason`, `evidence_status`, `evidence_reason` y `evidence_attribution`; sus
métricas añaden `reason`, `configuration`, `rubrics`, `rubric_coverage`, `app_details`,
`experimental`, `observed_tool_calls` y `diagnostic`, con nulos explícitos cuando apliquen.
La configuración y rúbricas contienen exclusivamente los campos estructurados del productor;
el diagnóstico de alucinaciones se proyecta por lista de campos permitidos, sin texto del juez,
prompts, argumentos, conversaciones ni rutas locales. La política no autoriza exponer capturas.

Los valores de estado proceden del contrato productor:

- Evaluación: `running`, `completed`, `failed`, `cancelled`, `unavailable`.
- Métrica: `pending`, `running`, `completed`, `failed`, `unavailable`.
- Estado ADK por métrica: `PASSED`, `FAILED`, `NOT_EVALUATED` o `null`. `completed` expresa
  que terminó el procesamiento de esa unidad, no que la métrica haya aprobado.
- Target: `agent`, `orchestrator` o `playbook`. El par `(target_type, target)` identifica un
  target; el historial no mezcla homónimos. Una evaluación sin ambos campos se excluye del
  catálogo y del historial por target, pero puede consultarse por ID con autorización.

**Orden y cursores.** En el catálogo se ordena por `(target_type, target)` ascendente y se
retorna una sola fila por identidad. `evaluation_count` cuenta todos los registros de esa
identidad, incluidos parciales, y `latest` es el máximo `(started_at, eval_run_id)`. El historial
se ordena por `(started_at, eval_run_id)` descendente, usando el instante de inicio de la
evaluación en UTC, no la fecha de la Task histórica ni `updated_at`. Los cursores son opacos
para el cliente y codifican la última clave y los filtros efectivos; la API los valida, rechaza
los malformados o usados con otros filtros y no confía en ellos para autorizar. Historial vacío
devuelve `items: []` y `next_cursor: null`; detalle desconocido devuelve 404. Parámetros o
IDs inválidos devuelven 422. Errores de datos incompatibles o acceso al almacén se notifican
como error, no como listas vacías o éxito.

La paginación es por clave y **no constituye una instantánea**. Las nuevas evaluaciones más
recientes que el cursor se verán al refrescar desde la primera página, no se intercalan en
páginas anteriores ya solicitadas. Las revisiones de un registro no cambian su posición, aunque
sí pueden cambiar su estado y scores entre lecturas. El contrato no promete aislar inserciones
con fecha anterior, eliminaciones o cambios concurrentes; el cliente conserva `eval_run_id`
para evitar duplicar puntos y puede refrescar el conjunto. Los timestamps persistidos por el
productor son UTC con microsegundos; su comparación y representación deben conservar el orden.

**Acceso inicial acordado:** las tres rutas nuevas son **solo para administradores reales**,
no para quien tenga únicamente `quality.view`. API debe comprobar la identidad administrativa
real con el mecanismo apropiado; la dependencia anterior de capacidad no debe utilizarse
como prueba de administración, pues puede marcar como administrador a un usuario con
`quality.view`. Se devuelve 401 sin autenticación válida y 403 a un usuario autenticado no
administrador. No hay autorización por target/Task en esta fase.

**Limitación aceptada temporalmente:** se mantiene sin cambios la ruta genérica autenticada
de lectura de colecciones. Por ello, aunque las nuevas rutas sean solo de administradores,
**la colección no queda restringida de forma efectiva a administradores por todas las vías**:
usuarios autenticados podrían seguir leyendo sus metadatos por la ruta genérica, sujeto a
permisos y configuración reales. Esta aceptación no cubre texto del juez. Su restricción y una
política integral siguen abiertas en PI-02; no presentarlas como ya resueltas.

**Compatibilidad y datos futuros:** la API debe validar la versión de esquema y proyectar
explícitamente los campos autorizados. No descartar silenciosamente una última evaluación
parcial o una versión incompatible para mostrar otra anterior como si fuera la última.
Los fixtures de contrato serán sintéticos y no contendrán datos de las evaluaciones reales.

## 5. Tareas propuestas y dependencias

Todas siguen **pendientes de cierre**. PI-01/03/04/05 se han iniciado: el contrato y writer
aislados están conectados al evaluador y probados con dobles sin red. Se conservan métricas
confirmadas ante fallo o cancelación atendida; ante caída abrupta o confirmación incierta
puede quedar `running`, sin reconciliación. Se verificaron dos resultados reales en DocumentDB,
pero no se han validado consumidores nuevos, fallos reales ni creación implícita.
El usuario acepta temporalmente que la ruta genérica de la API permita leer metadatos a
usuarios autenticados; sigue pendiente la política de acceso por target/Task y no se autoriza
almacenar texto del juez. No se han verificado los permisos de consumidores ni un despliegue general.
La validación focalizada pasó 117 pruebas con `--noconftest` y ADK 1.27.5, sin juez ni
DocumentDB reales; no sustituye la suite ordinaria o una validación de integración real.

### Diseño transversal

- [ ] **PI-01 — Contrato de dominio** · Agentics, con revisión API/frontend.
  Definir campos, enums, timestamps, versión, tipos de target, identidad operativa/histórica,
  estados parciales y procedencia; ejemplos sintéticos de evaluación completa, alucinaciones
  `NOT_EVALUATED`, preparación sin evidencia y dos evaluaciones de la misma Task.
  Resolver qué se registra cuando falta identidad o se interrumpe el proceso y los criterios
  de idempotencia/reintento. **Aceptación:** contratos y ejemplos sin secretos, sin score
  global ni valores inventados; consumidores aceptan los estados. Sin dependencias.
- [ ] **PI-02 — Política de acceso y evidencia** · API/seguridad con Agentics.
  Revisar autorización real por usuario/servicio y todas las vías de lectura; acordar si
  guardar texto original, redactado o ninguno, permisos, cifrado, retención, borrado,
  tamaño y auditoría. **Aceptación:** decisión documentada y verificada; hasta entonces
  ningún texto del juez se incorpora al nuevo store ni a API. Independiente de PI-01;
  bloquea PI-07 y la exposición de texto. El usuario acepta temporalmente la ruta genérica
  autenticada y restringe las rutas nuevas a administradores reales; verificar la matriz
  efectiva y resolver después el acceso integral por target/Task.

### Escritura en soarplus-agentics

- [ ] **PI-03 — Modelo y store individuales** · Agentics. Tras PI-01, crear y validar el
  contrato propio y la inserción idempotente por evaluación en `sre_quality_evaluations`.
  Verificar que la colección se crea implícitamente al primer upsert en el entorno autorizado.
  No crear índices secundarios inicialmente; revisarlos posteriormente según rendimiento.
  No reutilizar el writer v4 como si fuera equivalente.
  **Aceptación:** pruebas sintéticas de esquema, fechas, límites y unicidad; verificación real
  de creación y permisos solo con autorización independiente.
- [ ] **PI-04 — Integrar persistencia en el flujo nativo** · Agentics. Tras PI-03, propagar
  el `eval_run_id` real y las identidades disponibles, persistir los resultados y diagnósticos
  estructurados; reportar éxito solo tras confirmación de escritura. Definir transiciones
  y recuperación de interrupciones conforme a PI-01. **Aceptación:** dos reevaluaciones
  distintas crean dos registros; reintento de la misma escritura es idempotente; un error
  de persistencia no devuelve éxito; `NOT_EVALUATED` sigue visible con score nulo. No
  avanzar checkpoints de ventana ni copiar contenido sensible.
- [ ] **PI-05 — Pruebas y documentación del productor** · Agentics. Tras PI-04, cubrir las
  tres métricas, estados incompletos, fallo antes/después de evaluación, acceso autorizado,
  modelo/configuración desconocidos y AppDetails ausente; actualizar documentación de
  comportamiento y operación. Ejecutar tests sin LLM cuando exista autorización para ello.
  No llamar al juez ni a DocumentDB real como parte de pruebas unitarias.

### Lectura en soarplus-api

- [ ] **PI-06 — API de resultados individuales** · API. Depende de PI-01 y de la política
  inicial documentada en §4.1; integrar y verificar contra PI-03/PI-04.
  Implementación local y pruebas sintéticas realizadas; pendiente validación de integración
  de solo lectura con documentos reales y Amazon DocumentDB, incluida compatibilidad de
  proyecciones anidadas y coste del catálogo. No hay Task ADO asignada a PI-06.
  Definir OpenAPI, validación, filtros, proyecciones y rutas separadas para catálogo,
  últimas 10, páginas siguientes y detalle. El catálogo devuelve por cada `(tipo, target)`
  el conteo y resumen de la última evaluación, aunque sea parcial; la lista aporta identidad,
  fecha y valores/estados de las tres métricas para el gráfico. Incluir los tres tipos.
  **Aceptación:** pruebas de contrato, orden estable, paginación, homónimos, acceso autorizado
  y denegado, última evaluación parcial, campos permitidos, diagnóstico y no regresión de
  las rutas anteriores.
- [ ] **PI-07 — Evidencias del juez** · Agentics + API, **bloqueada por PI-02** y dependiente
  de PI-04/PI-06. Solo si se aprueba la política: diseñar store/vinculación por llamada,
  escritura y recuperación autorizada, límites y fallos explícitos. Verificar las vías
  alternativas de lectura y ausencia de texto en logs/listados. No copiar automáticamente
  los archivos locales históricos ni alterar prompts, parsers o puntuaciones.

### Interfaz en soarplus-frontend-app1

- [ ] **PI-08 — Landing, evolución y detalle individual** · Frontend. Depende del contrato
  HTTP de PI-06. La landing sigue el patrón visual de la vista actual: tabla de targets con
  tipo, nombre, número de evaluaciones, fecha, estado y resultados por métrica de la última
  evaluación individual; sin inventar perfiles ni estados del modelo anterior. Seleccionar
  un target muestra sus últimas 10 evaluaciones, paginación hacia anteriores y acceso a
  cada detalle. En la misma vista de target, mostrar una línea temporal para las tres
  métricas, con un punto por evaluación cargada, orden cronológico e identificación
  inequívoca incluso cuando coincidan fechas; incluir las páginas anteriores al cargarlas.
  El detalle muestra rúbricas, diagnóstico, ausencia de AppDetails y origen de correlación.
  Distinguir nulo/no evaluado/error de cero; representar ausencias como huecos, sin unir
  como si hubiera score ni excluir las demás métricas; presentar advertencias y errores de
  permisos. Indicar que los puntos son individuales y advertir cambios de configuración
  cuando se conozcan. Mantener la vista anterior accesible por separado durante la transición.
  **Aceptación:** pruebas de última evaluación incompleta en la landing, tres series,
  orden e identificación de puntos, huecos, paginación y sincronización gráfico/lista,
  estados vacío/parcial/error y tipos; lint/build y comprobación visual cuando estén autorizados.
- [ ] **PI-09 — Acceso a evidencia sensible** · Frontend, opcional y bloqueada por PI-07.
  Mostrar solo lo permitido por la política, sin suponer que toda persona con acceso a
  métricas puede leer el juez. Manejar ausencia, denegación y caducidad explícitamente.

### Agregados y validación transversal

- [ ] **PI-10 — Agregados por rango** · API/frontend, opcional y posterior. Tras PI-06/PI-08,
  acordar las decisiones de §4, diseñar consultas eficientes y mostrar
  denominadores y configuraciones. Validar zonas horarias, límites, duplicados por
  reevaluación y métricas parciales. No sustituir ni modificar registros individuales.
- [ ] **PI-11 — Integración y transición** · Los tres repositorios, tras PI-05/PI-06/PI-08.
  Pruebas de contrato y flujo end-to-end con fixtures sintéticas: selección → escritura →
  landing por target → lista y gráfico temporal → detalle; aislamiento y lectura del flujo
  anterior; error de escritura, métricas
  incompletas, seguridad, paginación y doble evaluación. Plan de despliegue y rollback sin
  eliminación de datos. Una prueba real o despliegue requiere autorización independiente.

Orden resumido: `PI-01 → PI-03 → PI-04 → PI-05`; `PI-01 + acceso inicial §4.1 → PI-06 → PI-08`;
`PI-05 + PI-06 + PI-08 → PI-11`. `PI-07`/`PI-09` dependen de la decisión sensible;
`PI-10` es opcional. La construcción en paralelo no equivale a integración completada.

## 6. Revisión constitucional prevista

| Principio Agentics | Evaluación del diseño |
|---|---|
| I. A2A/MCP | PASS previsto: no se crea protocolo de agentes ni se reejecuta el target. |
| II. Nomenclatura | N/A: no se renombra ningún agente o servicio. |
| III. Cero credenciales | PASS condicionado a PI-02 y a comprobar rutas alternativas y proyecciones; no se autoriza persistencia de texto sensible. |
| IV. Contexto A2A | PASS previsto: registrar solo identidad operativa disponible, sin volcar estado. |
| V. Boilerplate | PASS previsto: no se modifica runner ni boilerplate. |
| VI. Documentación | PASS previsto: PI-05 y contratos HTTP documentan los cambios. |
| VII. Tests unitarios | PASS condicionado a ejecutar y superar las pruebas pertinentes antes del cierre. |
| VIII. Evals del agente | N/A si no cambian instrucciones ni herramientas del agente; reevaluar si cambia el alcance. |

Esta tabla es de diseño, no prueba de cumplimiento de implementación. La decisión sobre evidencia
y la autorización de acceso son puertas de implementación, no garantías ya verificadas.

## 7. Preguntas abiertas para concretar antes de construir

1. Reconciliación de evaluaciones interrumpidas: `running` puede persistir indefinidamente.
2. Autorización integral por target/Task, vía genérica y política de evidencia sensible de PI-02.
3. Límites y comportamiento de almacenamiento y borrado de resultados; la retención y los
   backups corresponden a la gestión operativa y no se definen en esta fase.
4. Revisión e implementación del contrato HTTP propuesto en §4.1 en API y frontend.
5. Fecha y regla de agrupación de re-evaluaciones para el agregado opcional.
6. Estrategia futura de visualización histórica o migración del v4; en esta fase se conserva
   separado y sin migrar.

No se han creado tareas en Azure DevOps ni se ha hecho commit o push. El usuario autorizó
la conexión del productor; cualquier validación real o despliegue requiere autorización aparte.
