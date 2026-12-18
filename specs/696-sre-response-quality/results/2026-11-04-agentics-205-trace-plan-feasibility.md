# Agentics — viabilidad CR-013 / revisión de plan

Response preserved below. Read-only feasibility analysis; no implementation/tests/models/DB/runtime/delivery. Received before plan corrections and Gate2 presentation. Local uncommitted orchestration record.

[ANSWER id=696-agentics-205]
mode: ANALYZE

**Veredicto:** CR-013 es viable por la fuente local para la ruta actual LiteLlm, sin editar/copiar SDK ni cambiar evaluación. Gate2 debería corregir/concretar los puntos siguientes. No hay autorización de implementación; no he escrito archivos, importado producto, ejecutado tests/modelos/red/DB/servicios ni delivery.

## 1. Base SDK comprobada: no atribuir los offsets a un patch sin prueba

Agentics HEAD sigue `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, branch feature/696-sre-response-quality; dirty preexistente igual (README raíz/targets.json y untracked), módulos auditados sin diff.

Fuente inspeccionada: `agents/callagent-orchestrator/.venv/lib/python3.12/site-packages/google/adk/`. METADATA: ADK1.27.5, google-genai1.75.0, LiteLLM1.82.6. `models/lite_llm.py`: clase LiteLlm:2036, field llm_client:2059, generate_content_async:2086, acompletion stream:2231 y no-stream:2341. Coinciden con la lectura de Admiral y con las referencias de mi203; no hay evidencia de cambio de fuente entre esas lecturas.

SHA256 de lite_llm.py: `2372a854a7822c1519611e6ff4a8ed92ac1f9c606c76020449869655ab9224ed`. Verificación read-only: coincide con hash declarado en RECORD de la distribución Y con copia del archive cache uv. También coinciden RECORD/cache para base_llm.py, registry.py, hallucinations_v1.py y llm_as_judge.py. Esto no es autenticación independiente del upstream ni prueba del despliegue, pero NO respalda afirmar un patch local posterior a esa instalación. Registrar hash/SDK/clase/símbolos observados como compatibilidad; offsets solos no son criterio.

## 2. Activación y captura source/projection: concretar fase de vida

Config env por run, off por defecto y target+JSON array de1–3 IDs exactos: viable. Validar formato una vez al entrar a `run_sre_quality_eval`, tras la validación existente de selección, sin copiar entorno/session. No modificar eval_targets/task_ids/sample/seed/cutoff ni añadir consultas/proyecciones Mongo.

Crear contexto de captura del target antes de `tracker.supervise(operation)` (`command/runner.py:363-377`), enlazando tracker.run_id; ContextVar heredada por extracción y tareas de scoring; cierre/reset en finally fuera de la operación. Solo writer/config propios; no cambiar el supervisor de evaluación.

**Corrección necesaria:** en `extract_window` aún no se sabe qué casos entrarán al sample. Por tanto no puede prometerse simultáneamente “guardar source solo si finalmente juzgado” y capturarlo después del sample sin conservar nada. Solución mínima: snapshots FUNCIONALES YA SANEADOS en memoria acotada para los <=3 IDs solicitados, desde doc ya cargado (`log_eval.py:239-258`), overlay/projection/proof al producirse (`:265-351`). Tras sample/budget (`:675-678`), confirmar los elegidos; del resto, metadata de skipped/excluded, no ejecución forzada. No conservar raw ni todos los candidatos.

Para native recovery, la overlay ya perdió algunos campos por saneado. Si S2 exige original→overlay de esa recuperación, añadir hook estrecho en `extraction/native_evidence.py:recover_native_task`, SOLO sobre eventos/pares ya atribuidos a la invocation elegida y antes de su saneado, no sobre toda selected_session. Sin ese hook, marcar pre-native-sanitization unobserved, no simular original desde overlay. Los callbacks son observadores sin acceso a mutación ni nuevos readers. Para IDs no vistos, razón precisa es not_observed_in_existing_selection, no inferir si no existen/son otro target/otro estado.

Config env persistirá entre requests hasta que el operador la cambie; “por run” significa snapshot de config, NO one-shot automático. No exponerla por session_state/CLI nueva.

## 3. Segunda frontera B: compatible, con adapter del tipo correcto

`models/lite_llm.py:440-464`: LiteLLMClient es clase ordinaria, acompletion es async y devuelve el objeto ModelResponse/CustomStreamWrapper al hacer await; **no** es async generator. LiteLlm.llm_client está tipado LiteLLMClient y tiene default_factory por instancia (`:2059`); BaseLlm permite arbitrary_types (`base_llm.py:33-39`).

Usar subclass feature-local `ObservedLiteLLMClient(LiteLLMClient)` que COMPOSITE el cliente original, no proxy genérico incompatible ni patch de la clase. Su acompletion debe snapshotear la vista pública de args recibidos y hacer EXACTAMENTE `return await delegate.acompletion(...)`, devolviendo el MISMO objeto; no recrear respuesta, modificar kwargs ni envolverlo en un generator. completion sync, si existe, passthrough sin llamadas adicionales. La prueba offline debe confirmar asignación tipada y aislamiento de dos instancias.

Instalar ese cliente en el LiteLlm REAL del evaluator ANTES de envolver `_judge_model` con TrackedJudge/proxy A. Asignar .llm_client a TrackedJudge no llega automáticamente a su delegate: su __getattr__ solo delega lecturas. Componer proxies una vez y preservar ownership del cliente original.

Ruta actual: `_adk_judge_model` (`evaluation/adk_scoring.py:196-209`) añade openai/ al modelo bare gemini-3.1-pro-preview; registry + supported_models seleccionan LiteLlm para openai/* (`SDK/models/__init__.py:53-62`, lite_llm.py:2346+). **Nombre Gemini no implica adaptador nativo Gemini.** La clase resuelta real debe registrarse/verificarse al crear cada evaluator, porque registry/config son mutables. No redirigir una ruta nativa a LiteLlm para poder trazarla.

B recibe completion_args ya normalizados en :2086-2136/2341: model/messages con roles reales/tools/schema/generation permitidos. Capturar ANTES de delegate, pero eliminar headers/auth/api_key/transport extras de la COPIA, nunca de los argumentos originales. Es frontera cliente LiteLLM, no HTTP wire ni política final gateway/proveedor. Asociar A→B mediante ContextVar del logical_call_id/stage; no por timestamps ni orden global.

**Criterio no negociable:** no degradar B a hashes o request A. Para este SDK/ruta es viable por fuente, pendiente test offline. Si en validación el modelo/cliente real no admite adapter aislado compatible, informar BLOCKED del criterio B y pedir decisión; no instalar global monkeypatch, copiar generate_content_async o abandonar el criterio silenciosamente.

## 4. Stages, políticas y tres objetos reales: cerrar ambigüedades

Los tres objetos requeridos quedan en: Invocation/args antes de evaluate_invocations; requests A y B efectivos; EvaluationResult al retornar ANTES de `[0]` (`log_eval.py:448-469`). Preservar todos los campos públicos/nulls/enum name+value y nested invocations mediante refs materializables, no hash-only.

Factories actuales ya crean evaluator por caso. Capturar stock antes y templates efectivos después de configure_policy/parser sin volver a formatear. Composición concreta sigue la de203/judge_policy.py:197-223. Capturar rúbricas originales y plegadas, criterio/defaults efectivos y fuente/hash de fórmulas; no convertir defaults del proveedor desconocidos en valores inventados.

**Corrección Gate2:** describir un clasificador de stages comprobable, no solo “derivar del flow”. Wrapper por instancia de `_evaluate_nl_response` aporta nl_step_id + response/context; proxy A reconoce segmenter por igualdad exacta del request con template efectivo formateado y validator por recomposición verificada con ese contexto y bloque sentences. B hereda ese stage, no lo infiere de nuevo. Si forma no coincide inequívocamente, stage=unknown + requisito de traza incompleto, sin alterar score. Quality distingue request ordinal y sample-result ordinal (un request podría producir varios yields); captura votos reales del aggregator, no asumir tres porque config dice3.

Registrar respuestas públicas solo al cruzar A hacia ADK y resultados de parsing/voto existentes; no drenar ni pedir más yields: hallucinations consume uno y Aclosing. Observer del parser debe snapshotear antes de que BulletTolerantParser mute property_text si se promete pre/post normalización; nunca ejecutar parser dos veces. El hook existente de diagnósticos puede extender observación del detail sin cambiarlo ni convertir errores en EvaluationResult ficticio. No nuevo parche global de parsers.

## 5. Seguridad, quotas y TTL: tres precisiones del plan

1) En16MiB/caso y cola8MiB deben entrar TAMBIÉN pending source/projection saneados; serializer con límites de profundidad/nodos/bytes durante recorrido, no primero model_dump gigante/raw y luego medir. Refs deduplican blobs, nunca llamadas/votos. Si no puede sanear un campo, omisión explícita; no repr ni fallback al original. Thought parts/signatures —incluidos IDs compuestos— excluidos; Rationale pública sí.
2) Quota256MiB/root solo es HARD global si hay reserva/lock seguro entre writers/procesos que compartan root, o root exclusivo por proceso declarado. No calcular tamaño una vez y prometer límite global bajo concurrencia. Cleanup solo bundles propios de schema/owner válidos, sin seguir symlinks y sin borrar paths ajenos. El writer nunca propaga fallos al juez/score; cierre/plazo de flush acotados, sin detached tasks.
3) Resolver contradicción off=no I/O vs cleanup al restart: limpieza al siguiente init en modo files y periódica mientras está activo; restart en modo off NO puede barrer disco sin violar ese contrato. TTL24h lógico no garantiza borrado físico después de muerte/off; esa limitación debe ser aceptada explícitamente en Gate2. Sweeper externo es operación separada. Si expira durante run, detener captura/cola y cerrar/limpiar sin recrear después un bundle expirado.

## 6. Módulos/tests/docs mínimos y puertas constitucionales

Write scope propuesto, sin general refactor:
• nuevos `observability/functional_trace/{__init__,config,context,serialization,files,adk}.py` (se pueden fusionar si no crecen); schema/version del bundle allí;
• hooks en command/runner.py y log_eval.py; evaluation/adk_scoring.py y judge_diagnostics.py; extraction/native_evidence.py solo si se captura pre-saneado nativo; eval_tracking.py únicamente IDs/composición, sin contenido en emit;
• docs `agents/system-agent/README.md` + README breve del bundle bajo Q; proyecciones tasks/checkpoint según assignment futuro. tools_sre_quality.py, SystemAgent agent.py, profiles/targets, writer v4 y SDK/runner no requieren cambios.
• tests nuevos config/files/privacy/adapter/parity, ampliando `test_judge_policy.py`, `test_judge_diagnostics.py`, `test_eval_tracking.py`, `test_native_evidence.py` según seam. Fakes de modelo y cliente con evaluadores reales, red bloqueada; probar A pre-mutación y B después de normalización real, respuesta identity, muestras/nulls/refs, selección/query intactas, dos casos/runs, sink fallido, quotas/expiry y aclose/cancel sin más anext. No ejecutar ahora.

Constitución: no se modifica protected boilerplate ni instruction/tools del agente, así que no requiere evals L2/L3 con LLM por ese disparador. Sí suite no-network y documentación. Si para compatibilidad alguien propone tocar SDK instalado, runner, logger boilerplate, cambiar modelo/ruta o logging global por caso, es BLOCKED/fuera de scope.

Conviene registrar expresamente que C-06 es un bundle diagnóstico privado/temporal de la evaluación, NO un segundo store canónico de scores que sustituya agent_eval_results (PrincipioVIII); v4/consumidores sin cambio. No credentials/env/state en archivos; root provisionado/real pilot/logging seguro/restart siguen como gates operativos aparte, no acciones autorizadas por CR.

**Recomendación Gate2:** aprobar viabilidad con estas correcciones escritas y la prueba offline tipada A→B como aceptación bloqueante. No eliminar la segunda frontera; no prometer source de casos futuros sin el pending saneado acotado; no prometer TTL crash-independent. Ninguna implementación realizada.
