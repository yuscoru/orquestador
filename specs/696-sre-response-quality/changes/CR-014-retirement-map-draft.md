# CR-014 — Mapa propuesto de retiro, reutilización y tests

> FINAL USER GATE2026-11-05 APPROVES Agentics T125–T130/native+retirement+offline tests, service INTERNAL selected-source reads incl other owners, identity hardening deferred. API/CLI/Quality section4 actions DEFERRED, no writes/tests/docs there. T135 compares provider vs unchanged API. targets.json dirty incl local changes authorized; other root README/ignored/untracked protected. Generic transport/profile-null compatibility source-verified, no new CLI capabilities claimed. No real DB/model/delivery approval.

Status: reviewed scope/technical plan+map ACCEPTED by user2026-11-05 («OK, seguimos con esta implementacion»). Nuevo desglose T125–T135/task+final delta gate pendiente. El motor/tests obsoletos desaparecen; no implementación/borrado/tests pasados aún. targets.json dirty requiere reconciliación específica antes de retirarlo.

## Evidencia y límites

- [V] Proveedor: `../results/2026-11-05-agentics-223-legacy-retirement-inventory.md`; Agentics HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e. Inventario comprometido:101 archivos bajo tools/sre-response-quality,37 módulos de tests; log_eval.py841 líneas, command/runner.py407. No estimación de reducción neta.
- [V] Consumidor: `../results/2026-11-05-api-108-legacy-retirement-api-consumers.md`; API HEAD97d806a364ce16f103417c61ebe7fc26a4961000. Acoplamiento real encontrado: wire/CLI/docs, no imports del motor Python antiguo.
- [V] Admiral corroboró por git ls-tree los dos JSON de sre_eval y dos de persistence/schemas. Resto de evidencia por workers, solo fuente; no imports/tests/SDK/DB/modelos/build/deploy realizados.
- [D] Las acciones siguientes son diseño propuesto. No inventario de producción/cron ni garantía de ausencia de consumidores externos/locales ignorados.

Abreviaturas: **T/**=`soarplus-agentics/tools/sre-response-quality/`; **S/**=`soarplus-agentics/agents/system-agent/`; **A/**=`soarplus-api/`.

## 1. Retirar físicamente [D]

Solo archivos tracked identificados, nunca limpieza recursiva de directorios con datos/locales ignorados.

| Familia | Archivos |
|---|---|
| Motor/orquestación antigua | T/sre_quality/command/{__init__,log_eval,runner}.py |
| ETL/reconstrucción antigua | T/sre_quality/extraction/{__init__,argument_evidence,construction_trace,evidence_catalog,evidence_projection,native_evidence,output_evidence,mongo,history}.py |
| Builders/jueces/policies/parsers propios | T/sre_quality/evaluation/{adk_scoring,judge_policy,judge_diagnostics}.py |
| Configuración por catálogo/perfil | T/sre_quality/configuration/{__init__,paths,profiles,targets,triggers}.py; T/eval_profiles/** tracked; T/targets.json; T/construction_trace_contracts.json |
| Wrappers/evidencia vieja | T/sre_eval/{__init__,agent_eval_result,evidence}.py; T/sre_eval/{legacy-model-schema,migration}.json |
| Snapshots obsoletos duplicados | T/sre_quality/persistence/schemas/{legacy-model-schema,migration}.json |
| Receta de dependencias duplicada | T/requirements.txt, tras documentar extra existente system-agent[evaluation]. No retirar ADK[eval]1.27.5/motor/pydantic ni requirements CLIENTE cassdk API. |

**Criterio de retirada:** desaparecen funciones/imports/exports/entrypoints/tests que exigen ese motor, no solo su invocación desde host. Sin fallback, flag de motor viejo, alias de compatibilidad a él o archivo aparcado. No copiar841líneas a otro módulo.

No borrar por segunda vez scripts YA ausentes en HEAD (launch_eval/rescore_eval/run_demo/extract_evalset_from_mongo/track_eval/validate_dimension_controls); corregir recetas activas que todavía los recomiendan.

## 2. Reutilizar piezas activas, no conservar el framework [D]

Recomendación223: mantener hogares actuales para evitar reubicar infraestructura sin beneficio. Lo que queda en T/ es biblioteca realmente usada, NO motor legacy desconectado.

| Sobreviviente | Ajuste mínimo |
|---|---|
| T/sre_quality/__init__.py | Doc-only. Ningún import al motor retirado. |
| T/sre_quality/evaluation/{__init__,window_stats}.py | Init exporta solo estadística superviviente. Reusar CaseScore/MetricSummary/percentiles/mean/stdev/SEM/aggregate_window con paridad; quitar imports a adk_scoring/configuration. Mínimo operativo explícito global fallback1, no gate MIN_SAMPLE15 oculto. Retirar overrides/categorías/veredictos de perfil. Vacío de security no significa seguridad comprobada. No duplicar stats localmente. |
| T/sre_quality/observability/{__init__,eval_tracking,eval_timing,sre_usage_events}.py | Misma definición canónica de ContextVars/sink/bridge, payloads y lifecycle. Añadir latch fatal durable y guard antes de nuevas llamadas/jobs/grupos aun si SDK absorbe excepción; cancel/drain de iniciados. Compartir fallo en la operación, no continuar otros subjects. Añadir aggregate→TimedCursor cronometrado; preservar queue/drain/usage parcial sin duplicar aggregate. |
| T/sre_quality/persistence/{__init__,agent_eval_result,writer}.py | Un contrato canónico, ajuste directo eval_profile Optional=None (version ya nullable), enum histórico retenido. Conservar validación/extra=forbid/schema4/identidad/fingerprint, modelo y mappings con MISMA validación. No clase legacy+subclase, perfil falso o bypass. Retirar factories de conexión sin consumidor si colección/cliente de Env son autoridad final. |
| T/eval_environment.py | Infra backend/TLS/cliente/errores seguros, ownership del cliente en host. Modelo/ruta provienen del EvalConfig explícito, no prefijo/fallback silencioso. Sin cambio de gateway/credenciales. |
| T/check_eval_runtime.py | Probe preflight mínimo que llama validación del host; sin perfiles/target/conexión/juez/root agent, sin lógica de negocio duplicada ni nuevo lanzador. |

**Hogar del negocio nuevo:** S/tools_sre_quality.py + S/sre_quality_eval_config.json. Selección/auth/subject/cursor/reader/egress/SDK/adaptación de salida y composición lifecycle aquí. No nuevo paquete de negocio bajo tools.

Mantener async run_sre_quality_eval(session_state=None)->dict y envelope operativo. Borrar exports de fachada EVAL_TARGETS/paths/load_targets/evaluate_target e inyección de motor viejo. Agent.py sigue llamando mismo host y mismo bridge; no cambio funcional necesario. Comentario obsoleto de CronJob puede corregirse, no boilerplate/runner/frontend.

Controles válidos se reexpresan de forma pequeña: (from,to], status.timestamp, sample0/seed/scan cap, source authorization, owner/scope y exclusión de roots en selector agent, counts, UUID por grupo, concurrency/cancel/drain, no truncación de evidencia. No arrastrar Execution/tool_records, looks_like_failure, MIN_ANSWER_CHARS, template_key ni primer-texto sintético. Cursor nuevo por tipo+target+scope, herencia antigua solo verificable.

Políticas/parsers propios hoy sí influyen en scores; retiro explícito significa SDK nativo como referencia. Fallo de parse/SDK o evidencia incompleta→unavailable/NOT_EVALUATED, no reparación oculta/0/override. Protección de secretos/firmas se conserva como egress, no como cambio de rúbrica. raw_eval_history debe sanearse expresamente, no lo sanea extra=forbid por ser dict flexible.

## 3. Tests: reemplazar arquitectura obsoleta sin perder cobertura útil [D]

Mapa exhaustivo de37 nombres actuales en reporte223 sección4; no seleccionar archivos solo por etiqueta legacy.

| Grupo actual | Acción final |
|---|---|
|20 módulos exclusivos de builders/overlay/catálogos/perfiles/policies/fachada | Eliminar. Retirar dimension_controls_support.py y5 fixtures exclusivamente de esos harness. Reexpresar invariantes genéricas de privacidad/pairs/ausencia≠0 con fixtures nativos sintéticos. No heredar veredictos de perfil como oracle SDK. |
|10 módulos de selección/conexión/extract/histórico/log_eval/native/orquestación/history | Adaptar/migrar cobertura funcional al host y retirar antiguos harness/imports. No dejar tests importando archivos borrados ni un motor solo para paridad. Flags históricos dry-run/validation deben normalizarse/retirarse explícitamente, no copiar sus restricciones de sample>=1 al selector nuevo que admite0. |
|6 módulos de helpers: test_{eval_timing,eval_tracking,sre_usage_events,window_stats,local_agent_eval_result,local_writer}.py | Mantener/ajustar junto a infra activa. Imports sre_eval→persistence; quitar dependencia _score_with en tracking, scheduling pasa a integración del host. Añadir aggregate/latch/null/validación de objetos y mappings/históricos. |
| test_system_eval_command.py | Trasladar cobertura a S/tests/test_sre_quality_dispatch.py. Mantener S/tests/test_tools.py bridge real ADK→rollup/partial usage. |

Nuevos S/tests/test_sre_quality_{native,selection,observability}.py más dispatch anterior: dos selectores, grupos/owners/tipos/aliases, superseded reauth+dedupe, tiempo/sample/cap/cursor, multipart/todas invocations/peso por Task/cobertura, fijo config/cwd/snapshot, no replay/inference, typed-null v4/históricos, tokens/progreso antes de final/sink único/cancel/errores/close/persist/checkpoint veraces.

Verificar además ausencia física/imports vivos del motor y host importable sin targets/perfiles/command. Sin skip/xfail/deselección/alias que aparente verde. No pruebas reales DB/modelos autorizadas por este mapa.

## 4. API y documentación activa [D]

- A/scripts/sre_response_quality/run_eval.py: source IDs vs target_type/target+periodo/N, resultados/grupos/errores inequívocos, éxitos visibles antes del exit parcial; --task-id sigue resumeB, submit-once/poll/no-resubmit.
- A/tests/test_sre_response_quality_job.py y test_sre_eval_capability.py: adaptar wire/fixtures; conservar auth/capability/safe errors/no-score/resume/concurrencia. No borrarlos como si fueran tests de engine.
- A/scripts/sre_response_quality/README.md y S/README.md: retirar manifiesto/perfil/default-ALL/modos/scripts retirados, documentar fixed config/dos selectores, dependencia real, current v4/null y límites de observabilidad. Mantener separación de credenciales, no nuevas rutas/servidores.
- Retener modelos/rutas/tests/fixtures de lectura histórica/API Quality, enums/filtros de perfil aplicado y collection v4. Runtime profile lookup desaparece; dato histórico profile no. No purga de documentos, nuevo store/v5 ni exposición C01 de thresholds/rationale/actuals.
- Packaging: deps ya en S/pyproject.toml; verificar JSON en wheel y helpers en distribución MONOREPO existente, no afirmar wheel-only autosuficiente ni inventar build hook. No build/deploy probado; cambios de build no previstos requieren acuerdo técnico.

## 5. Conflictos y aceptación del retiro

**targets.json tracked DIRTY:** resolver/reconciliar trabajo de usuario antes de borrarlo. README raíz dirty se conserva; no sustituirlo al actualizar README del agente. Ningún backup automático con datos privados.

No rm/git-rm recursivo de T/: contiene locales ignorados. Preservar untracked/ignored de todo repo, .env/.adk/caches/DBs locales/docs/specs/otros tools/agentes. Pilotos locales ignorados integration-pilot/{dev_eval_worker,dev_pod}.py son posibles consumidores fuera de HEAD, NO declarados migrados; decisión del propietario antes de usarlos/retirarlos. No leer secretos ni arrancarlos para este inventario.

Salida de aceptación (futura, no ejecutada):
1. Archivos/exports/motor retirados ausentes y sin referencias ejecutables/imports/callers vivos conocidos; documentación activa coherente, desconocidos externos explícitos.
2. Mismas funciones útiles y contratos conservados por tests nuevos/ajustados, no old-engine framework ni cifras inventadas.
3. Validación diferenciada: código escrito, tests ejecutados, tests pasados, datos persistidos/commit/push/deploy nunca se implican entre sí. Sin claim de green por fuente.
4. Dirty ajeno preservado/resuelto, no eliminación histórica de BD; no stop/activate cron/servicios/despliegue.

Pendientes: revisión/gates spec/plan/tasks/delta, identidad/attribution/auth/cursor/wire y selección de flags, conflicto dirty targets, validación autorizada de packaging. CR013 permanece pausado.
