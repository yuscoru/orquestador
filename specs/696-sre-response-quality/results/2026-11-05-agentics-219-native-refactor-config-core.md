[ANSWER id=696-agentics-219]
mode: ANALYZE

**Sí al cambio solicitado: point-eval nativo por task_id+EvalConfig, SIN TargetSpec/targets.json/perfil como prerrequisito.** La eliminación real consiste en retirar la ruta de reconstrucción/monitoring del motor puntual, no reubicar log_eval841 líneas. CR014 sigue DRAFT; no IMPLEMENT ni nuevas lecturas/modelos autorizados.

Base: Agentics f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, misma rama y dirty preexistente README/targets.json/untracked; código citado coincide con HEAD. ADK instalado1.27.5, runner0.1.2/runner.py SHA25680b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5 (commit origen desconocido, no checkoutdbd0 por inferencia); utils/evals.pydaebad3baab0dd7618e5fafee76ab51e834a402c5ca017a30ac6ef7997a9eff0. Solo lectura fuente/CR014: sin SDK imports/validación ejecutada/tests/DB/red/218raw/keys/artifacts/jueces/ediciones.

## 1. Config nativa correcta para las3 métricas

Ejemplo **genérico ilustrativo**, no rúbricas SOC universales ni configuración ya validada mediante ejecución. Las3 thresholds/modelo/muestras son el cambio deliberado solicitado, no defaults legacy.

```json
{
  "criteria": {
    "rubric_based_final_response_quality_v1": {
      "threshold": 0.8,
      "judgeModelOptions": {
        "judgeModel": "gemini-2.5-flash",
        "numSamples": 1
      },
      "rubrics": [
        {
          "rubricId": "respuesta_atiende_solicitud",
          "rubricContent": {
            "textProperty": "La respuesta atiende las instrucciones explícitas registradas del usuario y distingue claramente los límites o datos no disponibles."
          },
          "type": "FINAL_RESPONSE_QUALITY"
        }
      ]
    },
    "rubric_based_tool_use_quality_v1": {
      "threshold": 0.75,
      "judgeModelOptions": {
        "judgeModel": "gemini-2.5-flash",
        "numSamples": 1
      },
      "rubrics": [
        {
          "rubricId": "uso_observado_fundamentado",
          "rubricContent": {
            "textProperty": "Las llamadas observadas y sus argumentos guardan relación con la solicitud registrada y con los resultados previos disponibles, sin atribuir capacidades no documentadas."
          },
          "type": "TOOL_USE_QUALITY"
        }
      ]
    },
    "hallucinations_v1": {
      "threshold": 0.9,
      "judgeModelOptions": {
        "judgeModel": "gemini-2.5-flash",
        "numSamples": 1
      },
      "evaluateIntermediateNlResponses": false
    }
  }
}
```

Rubric requiere **rubric_id + rubric_content.text_property**, no name+description; description es otro campo opcional. CamelCase de arriba y snake_case son válidos por alias (eval_rubrics.py26-63, common.py23-29, eval_metrics.py73-166). El alias correcto es `evaluateIntermediateNlResponses`, no inventar otro casing.

## 2. Frontera SDK pequeña y real

Imports correctos: helper en `google.adk.evaluation.eval_config`; registry en metric_evaluator_registry. NO existe en lo inspeccionado una función global `evaluation.evaluators.llm_as_judge.evaluate_invocations`: se invoca el método de la instancia.

Esquema de núcleo, **no drop-in de producción**: safe_actuals ya han pasado autorización/resolución/cobertura/proyección segura; prepare es el hook SOAR explícito para compatibilidad vigente, no una API SDK nueva.

```python
from google.adk.evaluation.eval_config import EvalConfig, get_eval_metrics_from_config
from google.adk.evaluation.eval_metrics import RubricsBasedCriterion, HallucinationsCriterion
from google.adk.evaluation.metric_evaluator_registry import DEFAULT_METRIC_EVALUATOR_REGISTRY

CRITERIA = {
    "rubric_based_final_response_quality_v1": RubricsBasedCriterion,
    "rubric_based_tool_use_quality_v1": RubricsBasedCriterion,
    "hallucinations_v1": HallucinationsCriterion,
}

async def score_actuals(safe_actuals, cfg: EvalConfig, prepare):
    if cfg.custom_metrics or cfg.user_simulator_config:
        raise ValueError("unsupported configuration")
    metrics = get_eval_metrics_from_config(cfg)
    for metric in metrics:  # validar TODAS antes de crear/ejecutar jueces
        if metric.metric_name not in CRITERIA or metric.custom_function_path:
            raise ValueError("unsupported metric")
        metric.criterion = CRITERIA[metric.metric_name].model_validate(
            metric.criterion.model_dump()
        )
    results = {}
    for metric in metrics:
        evaluator = DEFAULT_METRIC_EVALUATOR_REGISTRY.get_evaluator(metric)
        prepare(evaluator, metric)
        results[metric.metric_name] = await evaluator.evaluate_invocations(
            actual_invocations=safe_actuals, expected_invocations=None
        )
    return results
```

Verificado por fuente: eval_config.py183-224; registry52-73 devuelve instancia fresca; llm_as_judge.py120-181; tool-use evaluator156-193 ignora expected y hereda expected_required=False. Los3 aceptan expected=None; nada de EvalSet, autogold, root/main ni perform_inference.

**Preflight adicional necesario ANTES de cualquier coste**: cfg no vacía, métricas allowlist, thresholds dentro del rango de estas métricas, modelo/ruta permitidos, numSamples entero≥1 y presupuesto, rubrics no vacías/texto no vacío/IDs únicos y textos normalizados no ambiguos; no conflictos con invocation.rubrics. EvalConfig.criteria usa BaseCriterion extra=allow: su model_validate genérico NO garantiza eso. RubricsBasedCriterion permite lista vacía y el evaluator luego hace assert (`rubric_based_evaluator.py330-344`), así que debe rechazarse antes. No permitir custom code/function paths/simuladores ni flags desconocidos solo porque el SDK tolere extras.

Ambos rubric evaluators usan el loop num_samples común y mayoría (`llm_as_judge.py151-175`, rubric_based_evaluator.py115-198). Con1 muestra no hay robustez de consenso. Hallucinations tiene segmentación+validación (`hallucinations_v1.py496-558`): **numSamples=1 NO promete1 llamada API**. Para un final no vacío el caso normal son2 llamadas de hallu, más1 por cada rubric metric: aproximadamente4, antes de retries; no garantía de coste exacto.

## 3. AppDetails: nuevo metric soportado no equivale a válido con catálogo desconocido

Tool-use `format_auto_rater_prompt` recibe user+calls/responses+declarations, no consulta internals hijos ni necesita expected. Pero si falta AppDetails escribe **“Agent has no tools.”** (`rubric_based_tool_use_quality_v1.py185-193`). Final quality hace lo mismo y deja developer instructions vacío (`...final_response...py284-302`); hallu también (`hallucinations_v1.py432-444`). Las capturas216/217 no proporcionaron AppDetails histórico.

Propuesta de elegibilidad honesta:
• atribución/cobertura/pares y privacidad verificadas, o unavailable sin0;
• con AppDetails histórico auténtico, aplicar métricas/rúbricas compatibles;
• sin él, NO presentar cumplimiento de instrucciones/catálogo completos. **Tool-use unavailable por defecto si sus rúbricas necesitan inventario/capacidades no capturados.** Final/hallu solo en modo “evidencia observada” si se aprueba una política explícita que trate el sentinel sin catálogo como unknown y las rúbricas se limiten a lo observado; no dejar el falso “no tiene tools” sin advertirlo;
• si se exige prompts SDK estrictamente sin adaptación, las3 puntuaciones plenas de esas capturas aún no están listas: falta decidir/capturar contexto, no inventar AppDetails con prompts actuales ni declaraciones inferidas como si fueran históricas.

La política de observación existente ya advierte catálogo parcial (`judge_policy.py137-140`), pero no prueba por sí sola elegibilidad de la NUEVA métrica. No trasladar sin revisar el quality policy de respuesta final al prompt de tool-use; comparten parser base, no necesariamente semántica. Preservar hooks aprobados de quality/hallu/parser mientras CR no declare su retiro/cambio; compatibilidad tool-use necesita pruebas propias futuras, hoy no ejecutadas.

## 4. ISS014: proyección de egreso imprescindible ANTES de los3 jueces

Fuente confirmada: llm_as_judge_utils.py103-151 serializa FunctionCall/FunctionResponse **completos, incluido id**. eval_case.py239-260 los empareja por id. Final y tool-use usan ese helper; **hallu también model_dump de calls/responses en contexto** (`hallucinations_v1.py462-489`). No basta omitir Part.thought_signature ni limpiar la pantalla.

Solución mínima propuesta, sin tocar SDK:
1. Mantener captura nativa/source refs como evidencia privada; validar pares por IDs opacos originales, sin decodificar sufijos.
2. Crear UNA copia de egreso versionada; asignar alias opacos de evaluación mediante mapping consistente por (invocation_id,original_call_id), p.ej. HMAC por run. Aplicar el MISMO alias a FunctionCall.id y FunctionResponse.id. Nunca truncar a prefijo ni emparejar por nombre. Missing/duplicate/orphan IDs producen coverage issue, no reparación.
3. Quitar thought/signatures/auth/config/state/binaries y revisar strings/JSON/URLs sensibles; conservar contenidos funcionales permitidos y flags. Converter sobre Events proyectados y evaluadores sobre Invocations seguras. Trace/tracking/public results también reciben esta vista, no IDs originales.
4. Declarar `judge_projection_version` y que esos IDs son aliases, no originales. Provenance privada: Event.id/ordinal y digest de identidad original permiten correlación; no persistir sufijos. Result.actual_invocation refleja la vista de egreso, no una captura byte-idéntica.

Esto **sí transforma explícitamente identificadores de egreso**, a diferencia de216/217; requiere aprobar esa política. No se debe seguir afirmando “IDs originales en payload juez”. Sin resolverla, STOP antes del juez. No ampliar monkeypatches/globales del SDK para arreglar la fuga. Asimismo el trace actual adk_scoring.py137-172 incluye IDs: debe usarse solo tras esa proyección o retirarse su campo inseguro.

## 5. Gemini no elimina routing/auth/presupuesto

`gemini-2.5-flash` bare resuelve a Gemini SDK nativo (`models/google_llm.py136-151`, registry.py), no automáticamente al LiteLLM SOAR. `_adk_judge_model` actual antepone openai/ a nombres bare (adk_scoring.py196-202) y eval_environment.py53-57 solo valida auth OpenAI: no reutilizarlos silenciosamente para esta config.

Decidir ruta autorizada: Google/Vertex nativo con su auth backend, o alias permitido de infraestructura LiteLLM con nombre efectivo explícito. Registrar config efectiva; **no** poner keys en EvalConfig/UI/state ni inventar openai/gemini como equivalente automático. Fuente inspeccionada no acredita credenciales disponibles ni funcionamiento. Ninguna key leída ni modelo llamado aquí.

## 6. DELETE scope, no reempaquetado

Para el motor puntual nativo propuesto:
• **Retirar de log_eval.py** `_is_playbook_root/_select_native_session`94-111, Execution150-179, `extract_window`182-360 y su roundtrip; `deliverable_audit/models_in_window/sample_window`363-411; `score_executions`501-615 con sus doble build/manual factories/dict reduction; `measure`638-717 con scan/sample/window; `to_eval_result`723-841 ligado al contrato profile/window. Sustituir por resolver→reader seguro→converter→núcleo anterior→una proyección de resultado. No mover esos bloques intactos a nuevos módulos.
• **Eliminar el overlay** native_evidence.py57-206 y Task.extensions→evidence_projection→tool_records del camino reemplazado; si se aprueba native-only, ausencia de nativos es unavailable, NO mantener por defecto un segundo motor legacy fallback.
• **Eliminar de adk_scoring.py** _content/build_invocation_events/build_invocations (52-104,175-193), AppDetails inferido107-134, `_adk_judge_model/_judge_options`196-208 y load_rubrics/perfil264-292. Mantener solo compatibilidad que siga siendo necesaria y proyección/hash seguro real, no funciones de traducción obsoletas.
• **Retirar dependency de manifest/perfiles** en command/runner.py108-109,296-317 y facade exports; input ya no debe tener target mapping. Identity agent/playbook se deriva del Task para procedencia, no configuración de qué se deja evaluar.
• Presupuesto sin truncar, cancelación, auth/egress, coverage/nulls y accounting siguen: pueden envolver3 llamadas métricas, sin conservar `_score_with` entero como otro framework. Percentiles/min_sample/fingerprint de ventanas/security aggregates no pertenecen a1 Task.

**Decisión pendiente A de CR014 es crucial:** si se retira scheduled/window monitoring, borrar también su selección/cursor/window_stats/profile workflows y tests obsoletos. Si sigue, que sea solo consumidor/selector de tasks sobre el MISMO motor nativo, no dos evaluadores paralelos. No lo preservo ni lo borro por suposición. Las heurísticas MIN_ANSWER_CHARS/looks_like_failure del monitoring tampoco deben convertirse automáticamente en requisito universal del Task elegido; su retiro/cambio se explicita en CR.

Separar seguridad de egreso de veredicto domain-specific: `_with_deterministic_credential_verdict`/categorías security/observation thresholds son políticas del perfil viejo. No copiarlas como semántica secreta de cualquier rúbrica nativa; CR debe declarar qué se retira y qué sigue como guard, manteniendo no-secret-egress siempre.

## 7. Persistencia: bloqueo contractual real, no perfil ficticio

AgentEvalResult v4 exige target_type/target/eval_profile (`persistence/agent_eval_result.py140-145`) y `to_eval_result` fabrica un resumen de ventana. Una native config ad hoc NO cabe quitando profile lookup y pasando `generic` ficticio. API Quality actual además filtra schema4/offline_log+2 métricas numéricas.

Recomendación: delta versionado mínimo para evaluación puntual con **source_task/session/invocation refs + resultados por metric_id + coverage/status + provenance/config efectiva interna**, sin perfil obligatorio y sin full actuals/signatures durables. Mantener lectura de históricos v4; decidir con API105 versión/discriminador/colección canónica, no abrir otra BD por defecto ni mentir con perfiles. No basta añadir un dict a raw_eval_history si los campos obligatorios siguen bloqueando.

**Aceptación técnica propuesta:** Task+EvalConfig funciona sin registro/perfil; no llamadas overlay/build synthetic/window selector; todos los criterios se validan antes del primer juez; tool metric no necesita gold; ningún ID con firma alcanza prompts/logs/resultados; missing evidence/instructions se declara, no0; native EvaluationResult se adapta una sola vez. No claim de ahorro exacto LOC hasta acordar retiro scheduled y demostrar diff/validación.

Sin implementación, validación ejecutable, lecturas reales ni costes nuevos. CR013 pausado; CR014draft no es gate aprobado.
