# Agentics — evaluación automática post-ejecución, viabilidad

Response received and preserved below. This analysis answers prior automatic-per-call question; user subsequently reframed discussion as eval functionality in existing API/UI. No implementation/operations authorized. CR-013 remains paused. Local note uncommitted.

[ANSWER id=696-agentics-207]
mode: ANALYZE

## Respuesta a la idea del usuario

**Tener ADK Web encendido NO hace que se evalúen las llamadas que llegan a otros agentes/pods.** Web no es un observador global de soarplus_runner ni se suscribe a nuestras tasks. Su endpoint de eval carga un agente y hace nueva inferencia antes de puntuar (`SDK/cli/adk_web_server.py:1482-1530`); meter jueces en ese handler no satisface “evaluar cada ejecución real sin repetirla”.

Lo que el usuario describe es **evaluación automática post-ejecución, asíncrona y basada en la evidencia de la invocación real**. Puede usar los evaluadores SDK directamente con `evaluate_invocations`, sin `perform_inference` ni replay. ADK Web sería, como mucho, una UI separada y opcional; no es el componente que activa esto.

## Base y qué existe YA

Agentics `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, feature/696-sre-response-quality, mismo dirty preexistente. Runner repo SÍ existe: `/root/soarplus-runner`, HEAD `dbd0a4bcb1c5a412c297bcf1c925957c74d09615`, misma rama, sin diff de tracked files. Su presencia NO me autoriza a escribirlo: no tiene worker asignado en nuestro reparto actual. API `97d806a364ce16f103417c61ebe7fc26a4961000`; helper Quality leído sin diff.

Versiones locales: SDK1.27.5, runner0.1.2 en dos instalaciones de fuente distinta (callagent/.venv antigua y `/tmp/sre-system-dev-venv` más rica). No comprobé los procesos ni versiones de todos los pods.

Hechos:
1. Existe motor central histórico `Q/sre_quality/command/runner.py` + `log_eval.py`, invocado por command/planificación explícita. Construye Invocations de tasks y llama `evaluate_invocations` (`log_eval.py:414-614`); no reejecuta targets. Es la base reusable.
2. No encontré un evaluador automático de calidad ADK conectado a cada llamada en ninguno de los dos runners instalados, ni en el runner comprometido. El repo tiene `eval/{agent_eval_result,writer,profiles,fingerprint,evidence}.py`: contrato/persistencia/config/instrumentación de evidencia, NO un plugin/worker online conectado. La instalación Rdev ni siquiera incluye ese paquete eval.
3. `Mode.online` y `judge_model.online` son campos reservados/configuración. Hoy nuestro scoring selecciona `profile.judge_for('offline')`; no hay flag verificado que active el recorrido online por cambiar esos campos. Extra `[eval]` instala dependencias, no engancha callbacks.
4. **Sí existen guardrails automáticos** en Rdev: runner.py:1638-1663/1936-1960 llama build_guards/run_guard según config API; guardrails.py:148-178,206-297 tiene enabled/validators y algunos validadores LLM, incluido llm_critic. Son controles en el camino de respuesta que pueden bloquear; NO equivalen a SRE ADK post-execution/v4 ni a medir asíncronamente todas las respuestas. No comprobé si están habilitados hoy; la instalación antigua ni tiene esas llamadas.
5. SDK plugins locales ofrecen callbacks/logging/analytics, pero no encontré un plugin de eval universal ya activado. Ninguna opción Web/flag actual inspeccionada consigue por sí sola el objetivo.

(Q = tools/sre-response-quality; SDK = fuente instalada google/adk; Rdev = /tmp/sre-system-dev-venv/lib/python3.12/site-packages/soarplus_runner.)

## 1. Unidad de evaluación y punto fiable de cierre

Primero hay que fijar “cada llamada”: una invocación A2A/ADK con su request y respuesta; NO cada token, llamada al LLM, tool, turno de toda la conversación ni todo contextId como una sola ejecución.

**Detalle decisivo para cobertura100%:** Rdev `runner.py:744-813` puede REUTILIZAR una task por provided_task_id/request.task_id y añadir un nuevo mensaje. La misma task.id puede tener varias ejecuciones y status.message sucesivos. Un sondeo del último snapshot por task.id no garantiza observar todas las invocaciones, aunque sea frecuente. El actual extractor deduplica por task.id y toma primera user/última final: no es journal de todas las llamadas. Para literal “cada llamada” se necesita clave durable por invocación (task_id + invocation_id/message_id + revisión de cierre), no solo task/context.

Puntos disponibles:
• SDK `BasePlugin.after_run_callback` (`plugins/base_plugin.py:174-188`) recibe InvocationContext y es awaited por `runners.py:920-925`, tras los eventos. Es por Runner.run_async, no fin de una task A2A ni de todo playbook.
• Ese after_run NO está en finally del recorrido (`runners.py:800-925`): una excepción/cancelación puede saltarlo. No cubre rechazo previo por permisos/guardrails antes de ejecutar Runner.
• after_agent_callback (`base_plugin.py:217+`, agents/base_agent.py:492+) se ejecuta por agente local y puede REEMPLAZAR Content si devuelve valor. No usarlo para introducir jueces que muten la respuesta ni confundirlo con una sola ejecución A2A.
• El stream real de Events está en el runner antes de convertirse a history/placeholder texts (`Rdev/runner.py:1714+`). Ahí aún hay invocation_id, author, parts, FunctionCall/Response IDs; capturarlos al producirse permite construir Invocation fiel sin adivinar pares después.
• Fin A2A útil: Rdev `runner.py:1980-2001` fija completed, respuesta, timestamp/duración/usage y espera save; failed por permisos/input guard/output guard salen antes (`1129-1141`, `1648-1663`, `1943-1960`); cancel/telemetry failure/general failure guardan en rutas distintas (`2003-2154`); cancel(task_id) es otra ruta (`2195-2199`). La task final puede incluir referencias/artifacts SISTEMA añadidos después de ADK y del output guard (`1966-1980`). Por eso after_run solo puede capturar el output ADK, no necesariamente la entrega A2A final.

La versión antigua también tiene cierres dispersos (runner.py:1615-1737,1790-1791). Un hook solo tras completed omitiría fallos/cancel/rechazos. Conviene un contrato de finalización centralizado en el productor compartido, no pegar un callback a cada agent.py.

No hay una cola durable de evaluación ya existente. Rdev.notification_queue es asyncio.Queue de notificaciones push (`:648,680-689,2181-2193`), y asyncio.create_task arranca trabajos en memoria (`:894`); no son outbox ni suscripción de eval y no sobreviven a caída de proceso. TaskStore persiste estado/history con update_one (`task_store.py:175-262`), no un evento de eval durable.

## 2. A — Shared runner productor + worker central durable (propuesta)

Ruta:
`invocación real → evidencia/identidad de invocación → cierre terminal persistido → marca/job durable → worker central → SDK evaluate_invocations → resultado v4`.

El runner solo captura evidencia funcional y registra elegibilidad/terminal; los jueces NO se esperan antes de responder. El worker selecciona perfil/política versionados y puntúa request+respuesta+tools de esa ejecución ya ocurrida, sin llamar el target. after_run/on_event pueden ayudar a capturar Events/instructions observados, pero la decisión durable debe estar asociada al cierre A2A y cubrir todos los exits. Distinción explícita entre salida ADK, entrega A2A y texto añadido por infraestructura.

Requisitos que son NUEVOS, no capacidades ya presentes:
• journal/snapshot funcional de invocación y marcador/job por identidad estable; si el worker lee solo la Task mutable más tarde, puede puntuar otra revisión;
• outbox/estado de trabajo durable, claim/lease/retry y conciliación. Una simple doble escritura task→cola puede perder eventos entre ambas; considerar marker embebido en la actualización terminal existente o reconciliador, según garantía/DocumentDB soportada. No asumir transacciones/change streams/pubsub disponibles sin verificación;
• idempotencia por invocation_key+policy/evaluator_version y reintentos controlados. At-least-once de entrega es razonable; no prometer exactly-once de llamadas pagadas al juez (crash tras respuesta del modelo antes de guardar puede costar doble);
• separación status de ejecución/status de evaluación y métricas unavailable/not_applicable para casos sin respuesta. “Registrar cada terminal” no significa inventar score para cancel/error sin output.

“No bloquear respuesta” debe significar no esperar jueces. Una garantía durable nueva puede añadir una pequeña operación de almacenamiento al cierre, o piggyback en la que ya existe. Si exige CERO espera/I/O adicional y a la vez no perder ninguna llamada ante crash, hay una contradicción: hay que aceptar qué latencia de confirmación durable o pérdida se permite.

Ventaja: única librería compartida, evidencia al momento correcto, invocación/turno inequívoco, futuro100% auditable. Coste: cambio protegido del runner, contrato de evidencia/job y rollout coordinado a TODOS los pods/versiones que deban estar cubiertos. Llamadas que no pasan por esa versión del runner no quedan cubiertas mágicamente.

## 3. B — Evaluador central polling de tasks near-real-time, sin cambiar runner (propuesta mínima incremental)

Reutilizar el motor existente con un proceso/job central que sondee tasks finalizadas, forme Invocations y evalúe en background. Ninguna petición a targets, ninguna espera en respuesta original. No necesita ADK Web ni modificar cada agente.

Pero el estado ACTUAL no cumple “todo, cada llamada” con solo subir frecuencia:
• catálogo de targets explícito, no todos los agentes/pods; perfiles/overrides deben estar definidos/seleccionados deliberadamente;
• completed-only y raíz playbook source=playbook_invoke; excluye faltas de request, respuestas<=40, narración inicial de fallo, presupuesto excesivo. Failed se cuenta aparte, no se puntúa;
• sample0 por defecto = todos los ELEGIBLES, no100% de llamadas; scan300 aborta deltas grandes y puede impedir catch-up;
• cursor actual avanza con evidencia incompleta/no muestreados/oversized, por política; no hay ledger durable por invocación/revisión ni lease global contra manual+scheduled;
• snapshots mutables, visibilidad tardía, aliases/parts y gaps ya auditados. Polling no recupera una respuesta intermedia que fue sobrescrita antes de ser observada.

Para un MVP honesto: near-real-time de todas las TASKS ELEGIBLES observables, con paginación/lag+solape controlado/dedup/leases, ledger de casos y exclusiones explícitas, retries de evaluación sin perder casos por checkpoint. Evaluar fuente que existe y marcar cobertura desconocida, no reconstruir internals desde estado actual. No requiere runner nuevo inicialmente, pero no puede garantizar literal todas las invocaciones cuando taskId se reutiliza. Esa garantía exige A o un journal productor equivalente.

B puede seguir guardando mode=offline_log aunque corra cada minuto: modo del método (evidencia histórica) y latencia del disparo son dimensiones distintas. No renombrarlo online solo por ser automático.

## 4. Políticas comunes de ambas opciones

• **Sin recursión de jueces:** worker llama directamente modelos SDK, no reenvía targets. Excluir trabajo originado por el evaluador mediante provenance/source explícito y no solo un nombre; distinguir solicitudes legítimas a SystemAgent de sus jobs internos. Si se evalúa el propio comando SRE y sus tasks de evaluación indiscriminadamente, se puede crear bucle/gasto sin fin.
• **Root/hijos:** puntuar cada agente sobre lo que RECIBIÓ y PRODUJO localmente. Hijos A2A son otras invocaciones; mismo context no es dedup global. No inyectar internals del hijo al juez root. E2E playbook es unidad/política separada; no mezclar sus scores con las hojas como si fueran tráfico independiente homogéneo.
• **Coste100%:** configuración actual suele requerir3 llamadas quality+2 hallucinations por caso (salvo fallos/no-sentences/retries), con evidencia y policies repetidas. A tasa R invocaciones/s son aproximadamente5R llamadas lógicas/s, sin contar retries; hay que dimensionar tokens, proveedor/rate limit, cola, lag máximo, budgets y fair sharing. Un worker asíncrono evita latencia al usuario, NO elimina coste ni backlog.
• **Privacidad/auth:** worker con identidad de servicio de mínimo acceso a proyecciones tasks y su estado de jobs/resultados; no heredar usuarios/secretos de session.state, no leer metadata.user para obtener credenciales ni repetir tools para rellenar evidencia. Jueces con credenciales infra/presupuesto propios y política de transporte autorizada. Prompts/evidencia no van a logs genéricos.
• Uso/gasto del worker se registra separado y correlacionado a target/invocation; no atribuirlo silenciosamente a tokens originales del agente ni duplicar el rollup de task ya completada.

## 5. Persistencia/UI: incompatibilidad que no debe esconderse

Web stock guarda EvalSet/EvalSetResult con sus managers locales/GCS, no AgentEvalResult v4. Arrancar Web no llena Quality API.

Nuestro esquema permite online, pero Quality API HEAD filtra explícitamente **schema_version4+mode=offline_log+las dos métricas numéricas** (`api/AWS/documentdb.py:37-45`, QUALITY_VALID_POINT_FILTER). Un nuevo escritor que use mode=online no aparecería automáticamente en series/historia actual. Además API declara Agentics único escritor/owner de índices (`:32-33`). Por tanto no introducir un writer nuevo en cada pod que cambie propietario/semántica sin contrato.

Opciones honestas:
• MVP B conserva método offline_log y contrato actual; revisar granularidad/series si pasa de ventanas a un documento por caso (el historial actual de5 puntos no es pensado como tasa de llamadas por segundo).
• Si A/B se define como nuevo producto online por invocación, acordar mode/unidad/series, políticas, ownership del worker y consumo Quality API/frontend. No basta con poner enum.online. Esto es cambio de contrato cross-repo.

## 6. Recomendación de decisión

**No elegir ADK Web para este objetivo.**

Si la prioridad es arrancar pronto sin tocar pods: diseñar B como piloto central sobre tasks elegibles y dejar documentada cobertura limitada; reutiliza la mayor parte del ETL/jueces actuales. No hay un flag que lo convierta hoy en observador universal sin preparación de scheduler/ledger/permisos/capacidad.

Si el requisito literal es “CADA llamada real, incluidos turnos reutilizando taskID, eventual tras crash y no repetir target”: elegir A como arquitectura destino. Productor mínimo compartido + worker central durable y reconciliador, con evaluación desacoplada de respuesta. Puede usarse B como reconciliación/fallback, no como prueba de exactitud de snapshots no capturados.

Antes de planificar: confirmar unidad (invocación/task/LLM step), estados que deben solo registrarse vs recibir score, hijos vs root/E2E, latencia tolerable y volumen/coste100%, durabilidad ante crash y aceptación de pequeños writes al cierre, y si desea ver estos resultados en Quality API existente.

Implementación futura: Agentics para worker/lectores/jueces/tests; runner repo para productor/shared hook y rollout si A (requiere asignación/autoridad propia, no editar site-packages); API/frontend solo si cambia contrato/presentación online/granularidad; infra/ops para servicio/planificación/credenciales. Nada de ello ejecutado ni CR-013 reabierto.
