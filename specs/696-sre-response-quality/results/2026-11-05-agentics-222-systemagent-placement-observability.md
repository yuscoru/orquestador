[ANSWER id=696-agentics-222]
mode: ANALYZE

**Encaje viable sin editar legacy ni agent.py:** implementar el flujo nuevo en tools_sre_quality.py, conservar `async run_sre_quality_eval(session_state=None) -> dict` y reutilizar el MISMO tracking/usage bridge y writer por imports normales read-only. Hay dos hallazgos que el plan debe reflejar: **window_stats no es import-safe respecto al manifiesto**, y **tests legacy afirman precisamente la fachada que ahora se sustituye**.

Base: Agentics f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, misma rama y dirty preexistente README/targets.json y untracked; fuente auditada sin modificación. ADK1.27.5 y runner instalado0.1.2/80b077… como221, commit instalado no probado como checkout. Releídos AGENTS, constitución1.3.0 completa y plan CR014 actualizado. Solo fuente: no imports/tests/SDK validation/DB/red/env/keys/proc/raw218/modelos/ediciones.

## 1. Archivos y wiring mínimo

Propuesta de allowlist:
• **Modificar:** `agents/system-agent/tools_sre_quality.py` — selección, fuente/egress, config, pequeño dispatch SDK, adaptación/estadística/persistencia y composición de observabilidad. NO otra fachada del command viejo.
• **Nuevo:** `agents/system-agent/sre_quality_eval_config.json`, 2 métricas con `openai/gemini-3.1-pro-preview` explícito, sin auth.
• **Tests nuevos:** `agents/system-agent/tests/test_sre_quality_native.py` y, si conviene separar, `test_sre_quality_observability.py`. Mantener `tests/test_tools.py` existente (ya cubre bridge real ADK/rollup); nada nuevo bajo tools legacy.
• **Documentación requerida por VI:** `agents/system-agent/README.md` (no README raíz dirty).
• pyproject solo si apareciera dependencia realmente nueva y aprobada; hoy extra evaluation ya declara ADK1.27.5/motor/pydantic. No necesidad demostrada de cambiarlo.

No tocar agent.py/__main__/MetadataAwareLlmAgent/runner. `agent.py:74-82` importa en cada dispatch `run_sre_quality_eval` del host y llama **`sre_quality_events(session_state,author=self.name,run_eval=...)`**. Ese contrato sigue sirviendo exactamente igual. No se modifica instruction ni tools del LLM.

Conservar nombre async, argumento posicional session_state opcional y dict final con command/trigger/mode/results/error_targets/persisted/status/eval_run_id. Los kwargs actuales targets/eval_fn/fingerprint_fn/etc (`command/runner.py260-271`) son hooks internos usados por tests, NO los pasa el dispatch A2A ni el cliente API. No preservarlos como vía de inyectar perfiles/modelos en la nueva API; hooks de tests nuevos pueden ser internos y explícitos.

**No mantener EVAL_TARGETS/PROFILES_DIR/TARGETS_MANIFEST/evaluate_target como exports eager.** Eliminar esas DEPENDENCIAS del host, no sus archivos. Puede retenerse la preparación de sys.path existente hacia el tools-dir del monorepo para imports normales de helpers; no source loaders/spec_from_file_location/exec/sys.modules stubs para ocultar efectos. Eso ya es requisito de distribución del módulo actual, no nuevo paquete.

Config: `Path(__file__).with_name('sre_quality_eval_config.json')`, cargar/validar/congelar una vez por operación, sin cwd ni path caller. Hatch `packages=['.']` apunta al directorio del agente: ubicación adyacente es coherente, pero inclusión efectiva JSON en wheel debe comprobarse después; no hice build. README216-220 dice explícitamente que helpers tools se distribuyen con MONOREPO, no asumir que la wheel los incluye. No encontré Dockerfile del agente en fuente auditada; no prometo packaging/deploy probado ni arreglo infra implícito.

## 2. Grafo read-only de reutilización

**SEGUROS por inspección estática, sin cargar perfiles/targets:**
```
sre_quality.__init__  # solo docstring
├─ observability.__init__
│  ├─ eval_tracking  # stdlib; ContextVars canónicos
│  ├─ eval_timing → eval_tracking
│  └─ sre_usage_events → eval_tracking + tipos SDK
└─ persistence.__init__
   ├─ agent_eval_result → pydantic/stdlib
   └─ writer → agent_eval_result
```

Reusar imports públicos normales de `sre_quality.observability` para EvalTracking,TrackedJudge,TimedMongo,TimedCursor,phase,timed,current_tracking,current_usage_sink,emit,runner_identity y bridge; de persistence para modelos/writer/enums. `runner_identity()` solo consulta sys.modules/contextvars ya instalados, NO importa runner (`eval_tracking.py38-42`). `eval_environment` también es módulo read-only stdlib sin command/config eager; se puede reusar para infraestructura OpenAI-compatible/TLS, no como selector.

**NO seguro para el requisito no-manifest:** incluso `from sre_quality.evaluation.window_stats import CaseScore` ejecuta primero evaluation/__init__.py3-16 → adk_scoring.py26 → configuration/__init__.py14 → targets.py26 `EVAL_TARGETS=load_targets()`. Es una carga REAL del manifiesto. Import directo al submódulo no evita `__init__`.

Como legacy completo es inmutable y loaders hacks están prohibidos, propuesta mínima: **pequeño case record y agregado de salida locales en el host**, usando statistics/math/stdlib para conservar mean/stdev muestral/SEM/nearest-rank p10,p50,p90/by_rubric/coverage. Esto es adaptador estadístico, no evaluador/juez duplicado. Tests de paridad con los outputs del helper legacy en proceso de test aislado, sin importarlo desde producción nueva. No copiar248 líneas/docstrings ni841 del motor. Alternativa sería excepción explícita para desacoplar __init__, pero NO está autorizada; no la doy por hecha.

extraction/__init__ arrastra muchos módulos ETL aunque sus catálogos se carguen al llamar funciones; no lo necesitamos para volver a usar projection/overlay. Cursor tipado/source resolver/egress van locales. resolve_trigger del package configuration también cargaría targets: derivar localmente de enum Trigger reutilizado, con la misma política documentada de default, sin importar configuration.

## 3. Observabilidad es parte del camino obligatorio

**Mismos objetos**, no nuevos ContextVars con iguales nombres:
• `current_usage_sink` que instala el bridge del agent es exactamente el importado por TrackedJudge.
• `EvalTracking.supervise` instala `current_tracking`, crea heartbeat/work y resetea token/cancela/draina (`eval_tracking.py190-235`).
• Un tracker/run UUID por subject real; identidad explícita segura de operación TaskB/context + target_type/target, case_task_id=TaskA y metric. No confiar IDs de actor en state caller. La selección previa a grupos necesita tracking operativo desde el inicio; si se usa tracker de selección, marcar scope operacional sin persistir score de sujeto ficticio. No dejar una fase larga muda.

Dentro de cada caso/métrica, factory SDK fresca y **un solo** `TrackedJudge(evaluator._judge_model,tracker,metric=...,case_task_id=TaskA)` asignado al evaluator. El proxy conserva request/response y NO cambia prompts/score (`248-344`). No envolverlo dos veces ni emitir el agregado de tokens otra vez al final.

Eventos/campos que hay que seguir produciendo, con payloads seguros:
• target_started/finished/failed/cancelled, window_selected, extraction_started, selection_finished;
• phase_started/finished para selector/source/egress/conversion/judging/aggregate/persist;
• metric_started(metric,total,concurrency)/finished;
• case_started/finished/failed(case_task_id,index,metric), contadores case_metric_* y active map — **el proxy NO los crea por nosotros**;
• llm_started/usage/finished/failed con call_id,case_task_id,metric,tokens,duración (proxy);
• heartbeat, persistence_started/finished y flags result_persisted/checkpoint_committed solo después de operación real exitosa.

Reusar esquema `agent_logs` logger=sre_quality.tracking, eval_run_id+sequence idempotentes, selección/ventana/counts/active_calls/timings/parallelism/usage. Guardar snapshot timing_before_persistence como actual; duración del propio writer en eventos, no segunda escritura de score.

**TimedMongo no instrumenta aggregate:** envuelve find/find_one/count/writes, pero aggregate cae al delegado (`eval_timing.py40-68`). Reader nuevo con aggregate debe envolver el cursor resultante en **TimedCursor** y/o timed explícito; si no, se perderían tiempos de las nuevas lecturas nativas. No editar helper para añadir método.

Fail-closed: logs durables reales obligatorios antes de judges; no sustituirlos por stderr/no-op emit. Error de tracking cancela/draina trabajos; semáforo/concurrencia preservados. **Matiz importante:** SDK hallucinations puede capturar Exception y devolver None, y helpers no tienen latch durable-failure público. Para garantizar “ningún nuevo juez tras TrackingUnavailable”, mínimo guard local del tracker que latchee ese error (subclase que delega a EvalTracking.emit, sin alterar esquema), y comprobación antes/después de cada score/job; no confiar solo en que la excepción siempre atraviese SDK. Ya lanzadas llamadas se cancelan/drainan; no prometer deshacer consumo remoto.

Usage: TrackedJudge calcula deltas cumulativos/no duplicados, llama al sink ANTES de tracking write (`285-313`). Bridge cola32/event.partial usage→runner/CAS en vivo, incluso antes de error (`sre_usage_events.py18-65`); agent.py queda intacto. Atribución CAS sigue modelo de TaskB, no necesariamente juez; partial_adk_responses/retries no observados/money null siguen explícitos, no factura perfecta. No raw prompts/responses/state/signatures/keys en telemetry ni activar CR013 trace.

## 4. v4 nullable local: sí es viable por fuente

En host, adaptación estrecha tipada:
```python
class NativeAgentEvalResult(AgentEvalResult):
    eval_profile: EvalProfileName | None = None
```

Construirla mediante validación normal con perfil/version None; hereda extra=forbid,use_enum_values y validator canónico (`agent_eval_result.py136-186`): schema4, fingerprint/comparability y guards existentes. No sobreescribir validators, model_construct, unvalidated model_copy ni monkeypatch.

`writer._to_v4_doc:57-69` hace isinstance(AgentEvalResult)→model=result→schema check→model_dump; una subclase satisface isinstance. **Pasar la instancia directamente a writer.upsert**, no `.model_dump()` como Mapping, porque esa rama reconstruye el modelo base y rechazaría profile=None. La ampliación nullable es explícita/local/validada, no bypass oculto. `writer.get` devuelve dict, no fuerza modelo base al leer. API107 verifica consumidores nullable.

Mismaz colección/schema4/campos/replace_one; UUID distinto por grupo. Nuevos tests deben probar nullable real, validación heredada (extra/schema/identidad), históricos y writer real con colección fake, y que enviar Mapping al base no se usa como supuesto compatible. Factibilidad de fuente, **no ejecutado aún**.

## 5. Tests/merge gate: conflicto real que no hay que esconder

`tools/.../tests/test_command_runner.py22-25` afirma:
`adapter.run_sre_quality_eval is runner.run_sre_quality_eval`, evaluate_target identity y EVAL_TARGETS equivalencia. Eso contradice DIRECTAMENTE el nuevo requisito. `test_sre_quality_orchestration.py89-123` exige exports/manifiesto/perfiles y tests siguientes inyectan ese motor viejo desde la fachada. Dejar legacy físicamente intacto NO significa que esos tests sigan pasando después de cambiar su punto de import host.

**No propondría engañarlos mediante aliases/fallback/lazy legacy engine ni silenciar/skip/xfail sin autorización.** Hay que aprobar explícitamente cómo se retiran/actualizan esas aserciones de fachada obsoletas, o una excepción mínima de alcance a tests antes del merge. Con toda esa suite immutable+100% tests no-red verde exigido por VII, no se puede prometer entrega verde sin resolver la contradicción. La suite del engine legacy directo puede seguir intacta y comprobarse.

Regresiones NUEVAS fuera de tools: import host sin acceso a targets/perfiles/command; snapshot fijo independiente cwd; source selectors/egress/peso por Task/estadística; v4 subtype/null; mismo sink/ContextVars; durable agent_logs+secuencias/correlation B-context-run-A-metric; progress antes del final; counts/concurrencia/heartbeat/cancel/drain; aggregate timing; tracking failure incluso tragado por SDK; usage parcial/aclose/errores/concurrent users y forwarding realADK→rollup una sola vez. Tests existentes de `agents/system-agent/tests/test_tools.py` ya comprueban esa última cadena y deben seguir vigentes sin modificación funcional.

**Conclusión:** no hace falta excepción de wiring/boilerplate/runner. Sí ajustar el plan de reuse para estadística local (import chain incompatible) y cerrar explícitamente la situación de tests legacy de fachada. Todos los nuevos componentes caben en host+JSON+tests/README del agente, sin paquete nuevo ni tocar oldtree; no prometo30 líneas para auth/selector/OBS/persist ni copia masiva. Sin implementación/gates ejecutados.
