# CR-014 — Plan técnico propuesto: backend nativo, selección por Tasks o target/periodo

> FINAL REDUCED GATE APPROVED2026-11-05: user «si confirmo, se pueden leer task incluso de otro propietario» explicitly authorizes T125–T130 and INTERNAL service selected-source reads across owners under existing execution boundary. No new /user/me/per-user owner ACL; caller binding ISS017 deferred, no claim solved. Server-fixed service scope, ignore state identity/role claims. API/CLI/Quality T131–T134 and CR013 deferred; no new flags/HTTP422 promises/user Task-view grant. targets.json incl local changes authorized; other dirty protected. Latest spec/plan/tasks/contracts take precedence over older auth/API proposals here. Local code/offline tests only, no real reads/models/delivery.

Status: FINAL reduced Agentics-only scope/plan/T125–T130/delta APPROVED2026-11-05; API T131–T134 DEFERRED. User explicitly permits service INTERNAL selected-source reads incl other owners. Original identity work deferred, no /user/me. Filename kept, current canonical spec/plan/tasks/contracts govern. Local code/offline tests only, no delivery.
Scope CORREGIDO por aclaración explícita del usuario: implementación NUEVA en `agents/system-agent/tools_sre_quality.py` que SUSTITUYE al motor antiguo; ELIMINAR log_eval.py, código/configuración obsoletos y tests del motor retirado. Ajustar tests al nuevo flujo. La anterior lectura de legacy entero read-only era errónea y queda anulada; no se necesita excepción de dos tests. Reutilizar solo piezas realmente útiles y conservar observabilidad OBLIGATORIA. Sin frontend, AppDetails requerido ni runner. Inventario fuente223/108 COMPLETO y propuesto en [mapa de retiro](CR-014-retirement-map-draft.md); pendiente revisión/gates y resolución de targets.json dirty, no implementación. Alcance/plan revisados aceptados2026-11-05; tareas nuevas/final delta/ejecución pendientes.

Leyenda: **[V]** evidencia de fuente/pruebas ya documentadas; **[D]** decisión de diseño propuesta; **[P]** cierre pendiente antes de asignar implementación. No confundir validación local de JSON con validación SDK/jueces ejecutada.

## 1. Base y límites [V]

- Agentics220: `../results/2026-11-05-agentics-220-window-batch-current-model.md`; API106: `../results/2026-11-05-api-106-backend-fixed-config-window-batch.md`. HEAD Agenticsf42d5f15… y API97d806a…, árboles dirty preexistentes preservados.
- Pruebas216/217 validaron capturas reales nativas y conversor Web ADK1.27.5, no jueces. No hay FK universal Task→invocation ni identidad estable de playbook garantizada en metadata histórica.
- Admiral releyó command/runner.py88-207, persistence/agent_eval_result.py60-189, window_stats.py211-248, extraction/history.py1-40 y cliente API run_eval.py. Confirma: directed IDs fuerzan window.from/to=None; status.timestamp es campo temporal; EVAL_MIN_SAMPLE fallback global1; n=len(cases); summary.thresholds y raw_eval_history existen; perfil obligatorio writer/API nullable; --task-id del cliente es RESUME.

Inventario final fuente: Agentics223 `../results/2026-11-05-agentics-223-legacy-retirement-inventory.md`, API108 `../results/2026-11-05-api-108-legacy-retirement-api-consumers.md`. Mapa de archivos/tests/consumidores: [CR-014-retirement-map-draft.md](CR-014-retirement-map-draft.md).101 archivos tracked/37 módulos de tests del subsistema inspeccionados; no ejecución ni cobertura de cron/consumidores externos acreditada.

## 2. Arquitectura y reparto [D]

```text
Entrada selección + actor autorizado
  ├─ task_ids explícitos, sin resampling
  └─ target(s) reales + ventana + N
        ↓
Tasks efectivos / subject histórico / grupos homogéneos
        ↓
Reader nativo atribuido + proyección segura de egreso
        ↓
Event.model_validate → EvaluationGenerator.convert_events_to_eval_invocations
        ↓
EvalConfig fijo validado → registry → evaluate_invocations(expected=None)
        ↓
UN caso local por Task → estadística local compatible por subject
        ↓
UN adaptador al resultado v4 existente → writer canónico
```

- **Agentics:** nueva lógica de evaluación en `agents/system-agent/tools_sre_quality.py`, siguiendo convenciones SystemAgent; no seguir desarrollando el motor antiguo. RETIRAR físicamente log_eval.py/command/ETL y resto obsoleto tras migrar consumidores. Reutilizar observabilidad, estadísticas y persistencia genuinamente útiles, desacopladas del motor/perfiles/manifest; propuesta223: conservar hogares de helpers activos en sre_quality/{evaluation[solo stats],observability,persistence} + eval_environment/probe, limpiar init/imports y borrar command/extraction/configuration/sre_eval/perfiles. Sin nuevo framework ni copiar800líneas. Ningún helper retenido puede mantener ocultamente el motor viejo.
- **API:** transporte/auth/input validado, cliente CLI y compatibilidad lectura del modelo actual. NO instala ni ejecuta otro runtime ADK. Source108 no encontró imports/rutas al motor Python antiguo en HEAD: acoplamiento real es wire/CLI/docs. Adaptar run_eval.py y tests test_sre_response_quality_job.py/test_sre_eval_capability.py (selección, type, parcial sin ocultar éxitos, capability/resume); retirar afirmaciones de manifiesto en README del cliente. Conservar tests/readers/fixtures históricos v4 y filtros de perfil aplicado, NO son tests del motor que se elimina. requirements cliente cassdk no se borra por etiqueta legacy. Inventario108 no prueba cron/despliegue/consumidores externos.
- **Frontend/runner:** sin cambios. Tampoco nuevos servidores, BD/jobs, dataset EvalSet, target inference, replay o captura AppDetails.
- log_eval.py DESAPARECE del estado final, no se deja aparcado ni se traslada. `tools_sre_quality.py`, hoy fachada46 líneas de sre_quality.command, contiene el nuevo flujo SDK y deja de delegar al motor eliminado. Conservar contrato público necesario; actualizar wiring/imports mínimos si lo exige el hogar definitivo de helpers, sin cambiar runner. No copiar841líneas a otro archivo; reutilización funcional, no cambio de nombre del legacy. No prometer30líneas para todo el módulo.

## 3. Selección y contrato del comando [D]

Mantener comando `sre_quality_eval`, invoke y polling. Propuesta de campos normalizados (no afirmar que ya están implementados):

- **IDs:** `task_ids:[...]`, uno/muchos y posiblemente heterogéneos. Dedupe estable, resolver superseded acotadamente, reautorizar destino y deduplicar Task efectivo. No periodo/target obligatorio ni resampling.
- **Ventana:** referencias reales tipadas `target_type=agent|playbook` + target/ref (una o varias como el consumidor actual), from/to UTC y N por subject. Propuesta wire: eval_targets=[{target_type,target},...] + historical_window={from,to,sample}; normalización cliente/servidor admite nombre legacy solo si resolución real es inequívoca. No selección implícita de TODOS los sujetos si no se aporta selección.
- Modos excluyentes; rechazar intentos de config/profile/config-path/model/judge override y parámetros reservados de identidad/permisos. Config se decide exclusivamente en repositorio.
- CLI API: conservar `--task-id` como resume de la Task OPERATIVA del evaluador; nuevo `--source-task-id` repetible para las ejecuciones FUENTE. Son IDs distintos: A=ejecución agente/playbook ya terminada; B=operación que la evalúa. El cliente crea B y consulta su estado automáticamente; resume B no vuelve a lanzar jueces. Mantener `--target`, añadir tipo/rango/muestra; normalizar nombres legacy solo si resolución real es inequívoca. Preservar submit-once, timeout sin reenvío/cancelación y salida results[].
- Config/preflight fatal => cero jueces. Fallos individuales de fuente/sujeto => errores seguros identificados, sin target inventado ni silencio; resultados válidos de otros grupos quedan identificados y CLI conserva exit de error/partial sin ocultar lo persistido.

## 4. Identidad, autorización y grupos [D]

- Root `source=playbook_invoke` + nombre confiable y linaje no contradictorio => playbook, NO orquestador como agente. Child/agente ordinario y preprocessing con identidad demostrada => agente, no playbook heredado. CallAgent/subplaybook con metadata contradictoria => subject_unavailable, no lectura de state privado para adivinarlo.
- Resolver nombre/alias con registro/datos históricos autorizados, no regex/substrings. Conservar `(target_type,target)` histórico real del modelo actual. No prometer UUID de playbook inexistente en metadata antigua ni atribuir todo a configuración actual renombrada.
- No mezclar homónimos de sujetos/owners distintos. Detectar ambigüedad; rechazar lo que no cabe inequívocamente en la identidad actual, no falsear target ni hacer una media cruzada. Limitación histórica de nombres declarada, sin backfill/stamp nuevo en este incremento.
- User final policy: existing run/agent command boundary permits evaluator SERVICE internal selected-source reads incl other owners. No new per-user owner ACL/credential revalidation; identity hardening deferred. Scope/cursor fixed server-side service scope, NEVER state.username/is_admin/capabilities/scope. Resource owner can help distinguish actual subjects, not gate reads. User-facing Task/API permissions unchanged.
- Batch operativo = Task del comando. Cada grupo homogéneo obtiene SU eval_run_id/Tracker.run_id único. Mantener target_type en results/error summaries para distinguir nombres iguales de tipos diferentes; nunca usar el ID de batch como primary key común del writer.

## 5. Ventanas, muestra y cursor [D]

- Preservar `status.timestamp`, UTC e intervalo **(from,to]**; semilla/muestreo aleatorio reproducible como actual.
- N es máximo de Tasks seleccionadas, no votos de juez ni garantía de disponibilidad. Conservar sentinel sample=0 como todos los elegibles DENTRO de límites actuales; negativos inválidos. No rellenar N con duplicados/casos artificiales.
- Mantener scan cap y error de overflow antes de juez/commit; no tratar los últimos300 como población completa. No truncar silenciosamente evidencias para encajar presupuesto.
- Mantener mínimo operativo GLOBAL `EVAL_MIN_SAMPLE`, fallback1 verificado; retirar overrides del target manifest. No introducir otro fichero de perfiles. `sample_sufficient` se refiere al mínimo, no al numSamples del juez ni a asegurar que se llegó al máximo N.
- Contadores separados: solicitados, efectivos únicos, candidatos/scanned, seleccionados, elegibles, casos evaluados y scores disponibles por métrica, excluidos/unavailable. `n` conserva población de CaseScore por Task; distribuciones cuentan solo scores presentes.
- IDs explícitos: mantener **window.from/to=null**, selection=task_ids y lista efectiva interna, como código actual. Rango observado opcional solo interno. Se descarta propuesta106 de usar min/max como ventana pública:220 + relectura runner confirman semántica existente y el usuario pide conservar modelo/comportamiento.
- Ventana explícita: conservar límites solicitados; span de muestra separado, no sustituir ventana por min/max.
- IDs e histórico explícito NO avanzan cursor. Delta scheduled usa el MISMO selector/motor y su cursor. Endurecer identidad de checkpoint al menos con target_type+target y scope autorizado: no compartir agente/playbook homónimo. Heredar marker legacy solo si identidad/scope es verificablemente equivalente; si no, pedir inicio explícito, no reset/migración silenciosa.
- No commit ante scan overflow, error operacional/juez o captura/coverage ambigua que deje ventana incompleta. Low_sample/no_activity legítimos y resto de políticas de checkpoint se contrastan con baseline en tests; cambios de guard se documentan, no se ocultan como refactor.

## 6. Fuente nativa, SDK y peso por Task [D]

- Direct queries sobre a2a_tasks.tasks/adk_sessions.sessions con proyecciones autorizadas; NO patched SessionService.get_session que escribe app_name.
- Resolver conjunto de native invocation IDs realmente atribuibles a Task; contextId es candidato, sessions.app_name mutable no identifica historia. Sin evidencia suficiente => native_source_unavailable/ambiguous, no fallback sintético.
- Validar/preservar eventos, orden, roles, multipart, function pairs y flags de clasificación; no reparar IDs/autores/finales ni reconstruir user text desde primer part de Task.
- ISS014: original opaque function IDs solo privados/transitorios para validación; copia de egreso declarada/versionada con aliases consistentes en call y response, sin firma, con digest/refs seguros. Esto es protección de egreso, NO inventar observaciones. Test de prompts/logs/resultados que ningún sufijo/credencial alcance jueces o salidas. Sin SDK monkeypatch nuevo.
- AppDetails ausente NO bloquea estas2 métricas y NO se fabrica; no nuevo interceptor/captura ni prompt de catálogo desconocido propio.
- Validar todos los criterios nativos soportados antes de primer juez: modelo/ruta, samples/rangos, rúbricas válidas y no ambiguas, sin custom code/simuladores/flags no soportados. Instancias frescas de evaluator; expected=None; ningún Runner/root/perform_inference del target.
- Una Task con varias invocations atribuibles se evalúa COMO unidad en SDK; usar overall_score/overall_rubric_scores del resultado de esa Task, conservar todas las unidades internas. NUNCA tomar per_invocation_results[0] ni repartir cada turno como CaseScore con mismo TaskID.
- Comprobar cobertura de todas las unidades antes de considerar completa la métrica del caso. SDK overall que omite None no certifica cobertura: resultado parcial queda interno/diagnosticado, no0 ni medición completa fingida.
- Después agregado de salida sobre UN caso por Task: Task con3 turnos no pesa3 veces frente a otra con1. Métricas/rúbricas las calcula SDK; mean/stdev/SEM/percentiles/by_rubric/coverage mantienen formato/paridad. Preferir reutilizar estadística pura desacoplada eliminando imports obsoletos, en lugar de duplicarla por la anterior restricción read-only. Source222 demostró que el parent actual carga manifest; eso debe desaparecer del grafo final. No es un algoritmo de juez alternativo.

## 7. Observabilidad obligatoria y reutilización [D]

No es un añadido posterior. Conservar experiencia y contratos operativos actuales AL ELIMINAR el motor legacy:
- Correlación: Task operativa, context, eval_run_id/Tracker por subject, target_type/target y Task fuente/caso/métrica. Un run por grupo, no mezclar contadores de homónimos.
- Progreso real por fases: selección, lectura nativa, conversión, inicio/fin/fallo de caso-métrica, llamadas LLM, agregado, persistencia y fin. Mantener nombres/payloads consumidos actualmente donde corresponda; metadatos adicionales no convierten heartbeat en progreso del juez.
- Heartbeats/supervisión, tiempos por fase, picos de concurrencia, cancel/drain y errores seguros. Fallo de tracking durable debe detener nuevos jueces como actual, no continuar sin trazabilidad.
- Calls/tokens/usage reportado y forwarding a eventos ADK de la Task operativa; conservar mismo ContextVar/sink que instala el adaptador SystemAgent, no duplicarlo bajo otro módulo. Coste solo cuando disponible; cobertura de retries/usage explícita, sin prometer facturación completa.
- Estado de persistencia/checkpoint veraz y diferenciación de medición/veredicto. No registrar prompts, documentos, respuestas enteras, state, credenciales, firmas o razonamiento privado como telemetría.

Piezas útiles222/107 y propuesta223: mantener hogar actual de infraestructura activa y limpiar sus imports, no conservar el framework: `sre_quality.observability` exporta EvalTracking, TrackedJudge, TimedMongo/TimedCursor, phase/timed, current_tracking/current_usage_sink y sre_quality_events; grafo sin configuración/manifest. Agent.py74-82 ya llama sre_quality_events(...,run_eval=run_sre_quality_eval), por lo que el contrato permite reutilizar el bridge; si helpers cambian de ubicación, ajustar solo imports/wiring mínimos, sin modificar runner. Mismo sink/canonical ContextVars, UN TrackedJudge por evaluator. No duplicar aggregate usage. Actualmente TimedMongo no instrumenta aggregate; adaptar helper sobreviviente para aggregate→TimedCursor cronometrado (iteración/to_list), con tests, sin duplicar wrapper local. No reusar `sre_quality.command` ni una fachada que vuelva a cargar manifest/perfiles. Instrumentar llamadas SDK NO cambia prompts ni scores. CR013 protected tracing sigue PAUSADO, no se activa para esto.

Contrato consumidor107: agent_logs conserva timestamp/level/logger=sre_quality.tracking/agent=system-agent/task_idB/context_idB/message/tracking(version1,event,eval_run_id,target,sequence,phase,counts,active_calls,selection,window,usage,timing...). GET log-context usa contexto OPERATIVO B, no sesión fuente A. Nuevas fases native-read/conversion son aditivas; lifecycle window/selection/metric/case/llm/persistence/target y heartbeat se conserva. No existe endpoint SRE runstate específico comprobado; lista general tasks excluye system-agent, no prometer nueva visibilidad de lista. cancel API solo marca DB, preservar cancelación cooperativa, no prometer interrupción inmediata de llamada remota.

Fail-closed ante SDK que absorbe excepciones: añadir latch en infraestructura EvalTracking/TrackedJudge sobreviviente, fallo compartido por operación y comprobación en host antes/después de SDK/jobs/grupos, manteniendo esquema;  si emit durable falla se marca fatal y bloquea nuevas llamadas antes de delegar, aun cuando hallucinations capture TrackingUnavailable y devuelva None. Cancel/drain de iniciadas, sin promesa de deshacer consumo. Selección previa a grupos tiene tracking desde inicio con scope operacional explícito, no evaluación persistida de sujeto ficticio.

Attribution/coverage heredados: ledger usage atribuye modelo configurado de TaskB, no necesariamente juez real; terminación abrupta/retries no observados pueden perder pendientes. Mantener límites explícitos. API no necesita nuevo accounting ni duplicar aggregate/overhead. Logs carecen owner-specific gate/redacción en handler (intake separado ISS015, no exploit probado); carga metadata debe ser segura en origen, no arregla ese borde por sí sola.

## 8. Config fijo, resultados y persistencia [D]

- Nuevo único JSON ADYACENTE al SystemAgent, `agents/system-agent/sre_quality_eval_config.json`, coherente con convenciones revisadas222, no configuración del motor retirado. Ubicación relativa al módulo/recurso independiente de cwd, sin path de usuario. Cargar/validar/congelar UNA vez por operación para todos los grupos.
- Inicial2 métricas, quality+hallu, thresholds propuestos0.8/0.9 y numSamples1. `judgeModel` explícito y soportado en archivo; credenciales backend, nunca en JSON/UI/Task exportable. No prefijo openai/ automático a bare Gemini.
- Misma colección `a2a_tasks.agent_eval_results`, schema4/modeoffline_log y estructura summary/ui_detail/cases/distributions/execution/raw_eval_history. Propuesta223: ajuste DIRECTO eval_profile Optional=None en modelo canónico sobreviviente, version=None en nuevos runs; enum histórico permanece. Mismo writer valida objetos/mappings nullable, sin base+subclase o perfil ficticio. Conservar extra=forbid/validadores/identidad/schema/fingerprint y lectura histórica; quitar factories de conexión sin consumidor si Env/colección son única autoridad. No model_construct/bypass/monkeypatch. Encaje ejecutable sigue pendiente de tests.
- Summary.metrics/Case.metrics siguen dict[str,float]: omitir métricas sin score y declararlas en unavailable; detalle native NOT_EVALUATED/coverage/null por métrica interno. No coerción0.
- `summary.thresholds` ya permite snapshot aplicado; raw_eval_history guarda config efectiva saneada/digest/SDK/egress version/native statuses por Task/grupo sin full actuals/signatures. Futuro color usa score y threshold de ESTA evaluación, no el fichero futuro ni monitoring.status.
- Mantener bool legacy passed como no-go documentado (no disponibilidad no equivale a calidad0); eliminar True hardcoded por caso. Propuesta: True solo con medición completa y todos los criterios requeridos aprobados; False de no-go puede acompañar NOT_EVALUATED interno. No usarlo para futuro color neutral ni reactivar comparación/promoción/baselines.
- Estados de medición/distribuciones/rúbricas existentes se conservan; no_activity/no_eligible/low_sample/evidence_incomplete/judge_unavailable no significan verdict SDK. Perfiles ya no añaden thresholds/categorías/veredictos ocultos. Seguridad egress permanece; categorías antiguas no comprobadas se marcan no evaluadas, no se presentan como comprobaciones realizadas.
- C01/FR009 y numeric two-metric series predicate siguen sin abrir raw config/rationale/thresholds/source IDs al público. No-score se ve en operación, no se convierte en punto numeric serie.

## 9. Retiro efectivo del legacy y adaptación de tests [D]

**Estado final exigido por el usuario:** desaparecen log_eval.py y el motor legacy, no solo sus llamadas desde el nuevo entrypoint. Retirar comando/ETL/overlay, builders sintéticos, AppDetails inferido, factories/policies/parsers de perfil obsoletos, dependencia de targets.json/perfiles, entrypoints/exports/docs y tests del motor retirado. No motor de reserva, feature flag de regreso, copia renombrada ni paquete muerto aparcado.

**Inventario223/108 fuente completo, pendiente revisión/gates:** [mapa exacto de retiro/reuse/tests](CR-014-retirement-map-draft.md). Retirar command/extraction/configuration/sre_eval, adk_scoring/judge_policy/judge_diagnostics, perfiles/manifest/contratos de ETL y snapshots duplicados; quedan stats/observability/persistence/env/probe realmente usados.37 tests:20 exclusivos se retiran,10 migran cobertura al host,6 de helpers se ajustan y1 dispatch se traslada; test_tools.py sigue comprobando bridge. No representa pruebas ejecutadas. Piezas útiles: tracking/timing/bridge ADK con UN sink canónico, estadísticas puras, contratos/writer, controles operativos. Si permanece un archivo, debe tener uso legítimo en el nuevo flujo, no servir de excusa para conservar el motor antiguo. Si se reubica infraestructura, ajustar todos sus imports sin duplicar ContextVars ni volcar800líneas al host. Sin nuevo framework ni loaders para ocultar imports.

**Tests:** eliminar tests exclusivamente dedicados a componentes/identidades del motor eliminado; adaptar cobertura funcional vigente a la nueva implementación y a helpers sobrevivientes. Nuevos tests en agents/system-agent/tests/test_sre_quality_native.py y test_sre_quality_observability.py; mantener/ajustar bridge→rollup de test_tools.py. Ya NO se solicita excepción para dos tests: usuario aclaró retiro de legacy INCLUIDOS tests. No skips/xfails/deselección para aparentar verde ni pérdida de cobertura de selección, estadísticas, seguridad, observabilidad y persistencia.

Actualizar README del agente y referencias/callers/packaging afectados, sin frontend ni runner. No nuevas dependencias por defecto. Antes de borrar archivos con cambios dirty preexistentes (p.ej. targets.json), identificar conflicto y preservación/revisión del trabajo de usuario: el objetivo de limpieza no autoriza perder cambios ajenos silenciosamente. No borrar históricos de BD ni migrarlos.

Propuesta explícita para revisión: SDK evaluators/prompts/parsers nativos como referencia, retirando políticas/veredictos/prompts de perfil y no aplicando reparaciones de parsing ocultas. Conservar solo routing/accounting/safety que no cambie semántica métrica. Si el formato del proveedor no se puede parsear nativamente, unavailable/NOT_EVALUATED con error seguro, no score inventado ni fallback. Tests comparan esa frontera; no añadir SDK monkeypatches. Este retiro explícito de compatibilidad semántica heredada requiere aprobación del delta.

## 10. Entrega por repositorio y validación [D]

1. Cerrar C01/C03/CLI/selección/identidad/telemetría y revisión del mapa concreto de retiro/reuse223/108 ya redactado, sin frontend. ISS016 queda resuelto en alcance por aclaración del usuario, no por tests ejecutados. Mantener firma pública async run_sre_quality_eval(session_state=None)->dict y envelope command/trigger/mode/results/error_targets/persisted/status/eval_run_id; no preservar hooks kwargs de tests como API de usuario.
2. Agentics: tests del nuevo flujo primero para selector/reader/egress/config/core/adaptador/OBSERVABILIDAD; lógica nueva en tools_sre_quality.py + JSON adyacente. Integrar helpers útiles, migrar consumidores y ELIMINAR motor/config/tests obsoletos dentro del mismo alcance, no entregar dos rutas. Ajustar wiring/docs/packaging necesarios según inventario. API en paralelo tras contrato: request auth/selección/cliente/nullable-profile read/telemetry consumer regressions.
3. Integración backend con evaluadores/mock LLMS e in-memory DB, sin servicios/DB/modelos reales. Verificar que importar comando con targets.json ausente no lo lee, ni carga perfiles.
4. Regresiones: playbook root vs child/preproc/alias; mezcla2 tipos+homónimos+owners+errores; superseded dedupe/reauth; (from,to], sample0/N/seed/cap; 1Task→variasinvocations/peso/cobertura; multipart; snapshot estable si archivo cambia; thresholds/None; UUID de registro por grupo; ningún Runner/tool/inference; flags resume/no-resubmit; v4 histórico y perfil null nuevos; cursor sin colisión.
5. Revisar diff/mapa de retiro y demostrar log_eval.py/motor/tests obsoletos ELIMINADOS, sin referencias/imports vivos o fallback ni841líneas reubicadas; trabajo dirty ajeno preservado/revisado. Conservar compatibilidad de datos históricos y funcionalidad útil mediante tests nuevos/ajustados. Tests de progreso/agent_logs/ADK usage forwarding, errores/heartbeats/cancelación/persistencia y contadores con mismo sink. Documentar selección/corte de consumidores; no desplegar ni parar jobs.
6. Prueba real de juez/DB solo con autorización posterior acotada. No se da por autorizada con scope/plan ni se condiciona a tener AppDetails.

## 11. Propuestas visibles y cierre antes de Gate2/tasks [P]

- **Retiro de legacy/tests RESUELTO por usuario e inventario223/108 completado:** no dos motores en paralelo. Mapa propuesto enlazado con retiros y helpers activos, stats reutilizadas y contrato nullable directo; misma observabilidad/sink/ADK, latch y aggregate timing. Pendientes revisión/gates y reconciliación targets.json dirty, no eliminación automática de cambios ajenos. README raíz/untracked/ignored/pilotos locales no se purgan. Source no prueba despliegue/cron/imports externos. Inclusión JSON/packaging final pendiente prueba autorizada; no build/deploy probado.

- **Modelo/ruta RESUELTO para el borrador:** usuario elige LiteLLM/juez actuales;221 verifica offline=gemini-3.1-pro-preview en los3 perfiles comprometidos y corroboración histórica. El SDK recibe hoy openai/gemini-3.1-pro-preview por _adk_judge_model. Fijar explícitamente ese valor en AMBAS métricas del EvalConfig elimina el prefijo implícito y conserva el adaptador actual, no cambia a Google SDK nativo ni afirma proveedor físico OpenAI. Auth/base permanecen backend. Admiral verificó perfil/orchestrator y código de prefijo, sin diff contra HEAD. Sin comprobación viva del despliegue o alias físico; ninguna key/model call. Modelo ya no es decisión pendiente.
- **Reporting por perfil — propuesta mínima:** nuevos profile=null no pertenecen a un perfil aplicado. Mantener filtros legacy con su significado de perfil realmente aplicado: no incluir los nuevos runs bajo perfil orchestrator ficticio. Los nuevos siguen accesibles por agente/playbook/target. Esta diferencia de agrupación/filtrado debe aprobarse visiblemente; si se exige que categoría/filtro orchestrator incluya nuevos, sería un pequeño delta backend factual/FR003, nunca falso perfil ni frontend. No prometer equivalencia de esa categoría solo por nullable.
- **Hooks — propuesta explícita:** evaluadores/prompts/parsers SDK nativos; no scoring/prompt/parser de perfil oculto. Routing, métricas de uso y seguridad siguen como adaptadores, no modifican scores.
- **Wire y errores — propuesta explícita:** task_ids OR eval_targets tipados+historical_window; IDs desconocidos/ambiguos no reciben sujeto inventado. error_targets distingue tipo/ref o TaskId cuando falta sujeto; valid groups quedan en results[] y CLI emite lo persistido antes de exit de error parcial. --task-id solo resume. Scheduled consumidor resuelve su delta a la misma ventana concreta, no otro motor.

Son decisiones propuestas para revisión, no implementación/gates ya aprobados.

Gate3/final reduced delta approved for Agentics T125–T130; API T131–T134 deferred, IDs/history preserved. Current service-read policy in spec/plan/tasks/contracts supersedes old actor assumptions/API proposals in this design history. No regeneration. Recheck reduced artifacts then ASSIGN only Agentics. No ADO/commits/push/deploy ni ejecución. CR013 pausado. El riesgo de metadata Quality global deja de estar acotado a manifiesto curado, visible en spec y revisión final; targets.json dirty no se borra sin reconciliación.
