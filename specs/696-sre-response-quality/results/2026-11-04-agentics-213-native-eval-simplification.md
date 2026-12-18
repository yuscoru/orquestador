# Agentics — simplificación nativa ADK: LOC, responsabilidades y frontera SDK

Read-only response received/preserved below. Source-only, not an approved design or implementation authorization.

[ANSWER id=696-agentics-213]
mode: ANALYZE

## Recomendación concreta

**Priorizar una frontera Python pequeña: Events observados + EvalConfig efectivo → evaluadores SDK → EvaluationResult público.** Nuestra API/UI selecciona la ejecución, configura y muestra; SOAR mantiene permisos, procedencia, elegibilidad, presupuesto, operación y persistencia. No sustituir Runner/Web, no cargar el agente, no introducir otra inferencia ni un framework nuevo.

El cambio NO es “añadir ADK”:696 YA llama a los evaluadores nativos. El ahorro real es **quitar reconstrucciones de entrada y reducciones/reconstrucciones de resultado**, no mover log_eval.py a otros ficheros. Para una ejecución nativa atribuida se evita especialmente **Events→Task overlay→extensions→tool_records→Events sintéticos**.

## Base y alcance

Agentics HEAD `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, rama feature/696-sre-response-quality. Dirty preexistente: README.md y targets.json más untracked conocidos; nada cambiado. LOC/definiciones contrastados con `git show HEAD:<path>` y AST stdlib, sin importar producto. Módulos auditados coinciden con committed HEAD; NO uso el targets.json dirty como config de referencia.

P=`/tmp/sre-system-dev-venv/lib/python3.12/site-packages/`: ADK1.27.5; runner instalado0.1.2, runner.py SHA256 `80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5`, commit de origen desconocido, NO checkout runnerdbd0a4b… por inferencia. Releídos resultados durables211/212 y propuesta previa; son notas locales/orquestación, no producto aprobado. API leído97d806a…; tiene dirty ajeno preexistente, documentdb.py auditado no está entre sus cambios.

No imports/tests/DB/red/modelos/procesos/installs/escrituras/commits/ADO. CR013 sigue pausado.

## 1. LOC y mapa: log_eval no son800 líneas de un mismo ETL

LOC físicos confirmados: log_eval.py841; command/runner.py407; adk_scoring.py323; judge_policy.py223; judge_diagnostics.py83; window_stats.py248. Extraction suma1294 líneas (incluye78 de __init__); observability531; persistence322; configuration228; command1279. Con evaluation965 y facade System46, esta selección suma4620 líneas, incluyendo docstrings/__init__, NO “4620 líneas eliminables”.

L=tools/sre-response-quality/sre_quality/command/log_eval.py. Sus imports61-91 llevan extracción Mongo/projection/native recovery/publicación/construction trace, adapters ADK/parsers/policy/diagnostics, aggregation y tracking. Es una mezcla de responsabilidades:

| Clasificación | Fuente / responsabilidad | Qué hacer realmente |
|---|---|---|
| REMOVE IF NATIVE EVIDENCE | L182-360 extract_window: Task.history/status/extensions→Execution; L262-308 recovery/projection | En ruta nativa seleccionar Events directamente; no reconstruir Task. Mantener selección/elegibilidad/auditoría separadas, NO borrar toda función como si fuera solo conversión |
| REMOVE IF NATIVE EVIDENCE | extraction/native_evidence.py57-206; especialmente182-194 crea deepcopy Task + history.extensions de eventos nativos | Eliminar este roundtrip del camino nuevo: hoy convierte lo ya nativo a nuestro formato para volver a convertirlo a ADK. Fallback histórico sigue necesario donde faltan Events |
| REMOVE IF NATIVE EVIDENCE | extraction/evidence_projection.py179-274 correlación/proyección de extensions; adk_scoring.py52-104,175-193 genera Content/InvocationEvents/UUID/autores sintéticos | SDK converter conserva IDs/autores/partes/orden por invocation. Quitar la reconstrucción, NO la validación de pares, cobertura y scope |
| REMOVE IF NATIVE EVIDENCE / UNVERIFIED | adk_scoring.py107-134 infiere AppDetails de tools observadas | Si hay AppDetails capturado, usarlo. Si no, inventario/instrucciones unknown; no sustituirlo por prompt actual ni “no tiene tools” |
| DELEGATE SDK | L514-574,579-597 arma EvalMetric/criterios y dos factories manuales | EvalConfig→get_eval_metrics_from_config→registry.get_evaluator. Pasar perfiles existentes a configuración efectiva, sin perder policies/parser compatibility |
| DELEGATE SDK — YA DELEGADO | L454 llama evaluate_invocations; SDK llm_as_judge.py120-181/rubric_based_evaluator.py115-198 | Prompts base, parsing nativo, muestreo de quality, majority vote, scores/estados YA los hace SDK. No contar un ahorro ficticio de “reescribir votos” porque no hay esos votos propios aquí |
| DELEGATE SDK / KEEP SOAR | SDK añade retry options a requests; L414-498 controla concurrencia/cancelación y accounting | Reusar retries nativos donde el provider los soporte; no prometer que sus HttpOptions funcionan idénticas en todo LiteLLM. El scheduler/gather/semáforo y cancel de hermanos son controles SOAR, no retries SDK |
| KEEP SOAR hasta prueba de equivalencia | judge_policy.py197-223; adk_scoring.py211-250,253-323 | Políticas aprobadas, fenced-JSON parser y tolerancia bullets/acentos corrigen problemas medidos. Eliminarlos porque “es nativo” cambia semántica/coverage. Algunas extensiones actuales son privadas/globales: señalar deuda, no añadir más patches ni copiar motor |
| KEEP SOAR | L128-146 presupuesto sin truncado; L398-411 sample; L387-395 modelos; L623-635 credenciales/security | SDK no conoce nuestros límites, seguridad determinista, observación de umbrales ni homogeneidad de modelo. Para selección explícita de1 ejecución no hay muestreo/cursor que ejecutar; conservarlos en monitoring, no hacerlos prerrequisito de evaluate-only |
| KEEP SOAR | L638-717 y window_stats.py: cobertura, dispersión, seguridad, ventanas | Native overall_score no reemplaza min_sample/percentiles/coverage. Se pueden consumir PerInvocationResult directamente y hacer UNA adaptación a summary, no reconstruir varios dicts intermedios |
| KEEP SOAR | L723-841 + persistence/agent_eval_result.py82-186 | v4, identidad/provenance, nullable→unavailable, observación/baseline y proyección segura son contrato público de nuestra API |
| KEEP SOAR — fuera del núcleo evaluador | command/runner.py75-257,260-407 | Cutoff/cursor, selección targets, ownership conexiones, checkpoint, estados, persistencia y excepciones. No ejecutarlos dentro del simple workflow de una ejecución elegida; monitoring puede seguir como consumidor del MISMO núcleo |
| KEEP SOAR / UNVERIFIED | output_evidence.py87-142; L363-384 construction/publication/identity audit | No son fórmula SDK. Parityv2 actual entrega status output íntegro y publicación SOLO audit metadata (evidence_projection.py246-273). No inferir que migrar a Events puntúa automáticamente texto publicado en tool args: hallway context ≠ output segmentado |

**Redundancias concretas adicionales:**
• L84 importa render_outputs sin uso léxico; solo encontré su función usada en tests, no camino productivo actual. Ese import sí es limpieza real pequeña, no argumento para borrar su contrato/test helper.
• L527 y557 construyen dos listas de Invocations. Con parityv2 actual el segundo grounding_output normalmente devuelve la misma respuesta; la rama de envelope histórico tiene pruebas. Una única Invocation nativa reutilizada por métrica elimina doble construcción sin perder origen, condicionado a scope/paridad; no borrar la compatibilidad global sin probar.
• L467-492 toma solo primer PerInvocationResult y reduce EvaluationResult a (score,rubric_dict); luego score_executions lo reconstruye como varios dicts/CaseScore. Mantener el objeto público y adaptar UNA vez evita pérdida/reconstrucción de estados/resultados.

No prometo “841→N” ni borrar módulos completos: mientras se soporte legacy Task fallback, muchas líneas siguen teniendo consumidor. Ahorro debe demostrar transformaciones/ramas quitadas del camino nativo y pruebas de paridad, no nuevo layout de paquetes.

## 2. Frontera mínima SDK comprobada por fuente

La fuente ya existe: runner instalado hace append de Event.model_dump a **adk_sessions.sessions.events** (`P/soarplus_runner/runner.py482-538`); SDK agrega el user Event con invocation_id (`P/google/adk/runners.py975-1000`). No necesito exponer eventstream212 ni arrancar Web para leer capturas existentes.

**No inspeccioné DocumentDB:** no garantizo completitud de una ejecución concreta. Reader pequeño de proyección segura, atribución y validación siguen necesarios. Session compartida/app_name mutable, taskId reutilizable y Mongo-key sanitization son límites reales de211. Nunca llamar get_session SOAR desde reader porque puede escribir/reclamar app_name.

Este esquema es23 líneas; **no ejecutado**, no implementación. `configure` es UNA función SOAR suministrada por caller para aplicar las policies/parsers/diagnostics actuales; NO un API inventado del SDK. Los demás nombres/signatures están verificados en fuente. Reader/autorización/scope/eligibilidad ya resueltos antes; configs restringidos inicialmente a quality+hallu.

```python
from google.adk.events.event import Event
from google.adk.evaluation.app_details import AppDetails
from google.adk.evaluation.eval_config import EvalConfig, get_eval_metrics_from_config
from google.adk.evaluation.evaluation_generator import EvaluationGenerator
from google.adk.evaluation.evaluator import EvaluationResult
from google.adk.evaluation.metric_evaluator_registry import DEFAULT_METRIC_EVALUATOR_REGISTRY

async def evaluate_observed(
    events: list[Event],
    config: EvalConfig,
    details: dict[str, AppDetails],
    configure,  # hooks SOAR existentes, no genera inferencia
) -> dict[str, EvaluationResult]:
    actuals = EvaluationGenerator.convert_events_to_eval_invocations(
        events, app_details_per_invocation=details
    )
    results = {}
    for metric in get_eval_metrics_from_config(config):
        evaluator = DEFAULT_METRIC_EVALUATOR_REGISTRY.get_evaluator(metric)
        configure(evaluator, metric)
        results[metric.metric_name] = await evaluator.evaluate_invocations(
            actual_invocations=actuals, expected_invocations=None
        )
    return results
```

APIs: converter `evaluation_generator.py271-330`; EvalConfig/helper `eval_config.py71-154,183-224`; registry52-73; public EvaluationResult `evaluator.py45-57`. Ambos evaluadores iniciales son async y aceptan expected=None (`llm_as_judge.py120-181`, `hallucinations_v1.py700-759`). No root_agent/main/run_agent/Runner.perform_inference/EvalSet obligatorio. Las respuestas capturadas NO se copian a expected como autogold.

El código representa el núcleo, NO autorización/jobs/persistencia completa. Para1 ejecución elegida es suficiente como unidad evaluadora. Para batches con concurrencia, factory nueva por invocación y semáforo externo como ahora: los rubric evaluators tienen estado; no compartir instancia simultáneamente. Registry ya devuelve instancia nueva.

`configure` conserva configure_hallucinations_policy/capture_hallucinations, configure_quality_policy/_BulletTolerantParser y compatibilidad del parser actual; el sidecar de diagnostics se conserva junto al resultado por case/metric. El helper de config mantiene rubrics/textos/fold_accents/modelo y NUM_SAMPLES=3 actual; SDK default JudgeModelOptions=5 no debe entrar silenciosamente. La repetición/majority vote comprobada es quality: no atribuir ese mismo loop a hallucinations, cuyo código evalúa segmentos/pasos.

Adaptadores irreducibles y pequeños: (a) identidad/reader seguro native source; (b) validación de scope/cobertura/input/final; (c) profile→EvalConfig y hooks aprobados mientras hagan falta; (d) nativeResult→summary/proyección v4; (e) jobs/coste/cancelación externos. No pedir a cada agent.py una evaluación distinta.

## 3. Catálogo/config nativos para nuestra UI

**Sí hay catálogo reutilizable, pero no un formulario/workflow SOAR terminado:**
• `DEFAULT_METRIC_EVALUATOR_REGISTRY.get_registered_metrics()` devuelve MetricInfo con name/description/rango (`metric_evaluator_registry.py94-101`, eval_metrics.py363-374). Web hace EXACTAMENTE eso en adk_web_server.py1592-1600; nuestra API puede hacerlo sin copiar SPA ni mantener descripciones/rangos estáticos.
• `get_metric_info()` es método de MetricInfoProvider, NO un método del registry. Providers en metric_info_providers.py contienen descripciones actuales; no inventar registry.get_metric_info.
• Clases públicas EvalConfig, EvalMetric, JudgeModelOptions, RubricsBasedCriterion, HallucinationsCriterion, Rubric/RubricContent permiten JSON Schema/model_validate/model_dump. `Evaluator.criterion_type` es público: quality255 y hallucinations271 lo declaran. Para las2 métricas habilitadas basta un binding pequeño nombre→clase de criterio derivado de esas clases y sus model_json_schema, no duplicar el catálogo de todos los metrics.
• MetricInfo NO expone criterion schema, required references, prerequisitos de evidencia/instrucciones ni opciones de widgets. Registry no tiene get_criterion_type público; no inspeccionar `_registry` privado para prometer API estable. `MetricEvaluatorRegistry` además está marcado experimental: fijar versión/schema.
• EvalConfig.criteria valida genéricamente BaseCriterion con extra=allow. El constructor del evaluador revalida a su criterion_type (`llm_as_judge.py73-86`/hallucinations285-290). Para errors400 antes de crear juez, validar por esa clase conocida; schema genérico EvalConfig SOLO no garantiza rubrics/options específicos completos.
• JudgeModelOptions.judge_model_config usa SkipJsonSchema (`eval_metrics.py84+`): no toda la config de generación aparece automáticamente en el schema UI. El listado/modelo autorizado, credenciales, presupuesto, scope, categorías security, observation_metrics, perfil/version e IDs proceden de SOAR, no del catálogo SDK.
• Filtrar a las2 métricas reference-free iniciales. Describir otras métricas no es habilitarlas ni generar expected: trajectory/match requieren contrato gold aparte. Rechazar custom_metrics/code_config/custom_function_path suministrados por usuario y simuladores en este endpoint; no convertir un formulario en carga arbitraria de Python.

Una autoridad Python sirve catálogo+schema SDK+versión+estado enabled/prerequisites; API controla/proxy autorización y UI renderiza/edita EvalConfig. No obliga a instalar/reimplementar el motor en cada consumidor. Los perfiles existentes quedan como presets+metadata SOAR; solo su parte métrica/juez/rúbrica se traduce al tipo nativo.

**Direct evaluators son menores que LocalEvalService.evaluate para este alcance.** Este último también permite evaluate-only, pero exige EvalCase/manager/IDs, longitud contra conversation, expected/rubrics, un servicio sesión para session_details y opcional results manager (`local_eval_service.py240-333`). Son wrappers innecesarios para una Invocation observada con quality+hallu y v4 propio. Usarlo si necesitamos su contenedor EvalCaseResult/reference cases, no para aparentar más nativo ni crear gold de los actuals.

## 4. Resultado público vs v4/API: conservar ambos niveles sin secretos

EvaluationResult público incluye overall_score/status, per_invocation_results (actual/expected, score/status/rubric_scores) y overall_rubric_scores. **No incluye metric_name:** el sobre por nombre métrico del ejemplo es necesario. Serializar público con model_dump(mode='json'); conservar enum/status/nulls y versión1.27.5, no inventar statuses textuales incompatibles.

• Quality tiene RubricScore.rationale (`eval_rubrics.py63-74`) por invocación; majority conserva un rationale representativo, NO todos los votos. Overall rubric rationale puede ser texto agregado sintético, no evidencia literal del juez (`rubric_based_evaluator.py252-261`).
• Hallucinations público devuelve rubric_scores=[] y descarta el detalle del validador (`hallucinations_v1.py737-753`, `fs_score, _`). Por tanto **public rawResult NO da por sí solo sentence/rationale/supporting_excerpt**: el sidecar capture_hallucinations actual (`judge_diagnostics.py32-83`) sigue necesario si queremos ese detalle. No llamarlo función pública SDK ni duplicar segmentación.
• EvaluationResult no tiene un campo general native_error. Exceptions deben ir al estado/job/diagnóstico saneado; NOT_EVALUATED/score=None no prueba su causa exacta. No inventar parser-error ni failure→0. SDK overall puede promediar resultados válidos ignorando otros None: cobertura SOAR sigue inspeccionando todos los PerInvocationResult, no solo overall_eval_status.
• Detectado en current source: hallucinations añade judge_unavailable si scoreNone (L564-574), quality NO lo añade igual (L601-605). No copiar esa asimetría al nuevo mapping; exigir estado/cobertura de todas las métricas. Tampoco tratar ui_detail.passed=True actual (L797) como veredicto native por caso.

**Persistencia:** reutilizar AgentEvalResult v4 y colección actual. No hace falta nueva DB de resultados. raw_eval_history admite structurally metadata/result projection sin cambiar schema_version; Summary.metrics es dict[str,float], por eso scoresNone permanecen fuera y se explican como unavailable, con job/status e incomparabilidad explícitos.

Pero **full público no significa seguro para persistir:** PerInvocationResult contiene actual_invocation completa. La política vigente L738-742/818-824 evita persistir conversación. Conservar objeto público completo dentro del servicio/retorno autorizado donde corresponda, y persistir proyección declarada (scores/status/rubric rationale redactado/config efectiva/origin refs), NO model_dump completo ciego con inputs/tools/prompts. Si se exige raw público íntegro durable, es un cambio explícito de privacy/retención/tamaño; no rebautizar una proyección como “raw intacto”. No necesita automáticamente otra DB, pero tampoco cabe afirmar autorización actual.

La API actual QUALITY_VALID_POINT_FILTER exige v4+offline_log+las2 headline metrics numéricas (api/AWS/documentdb.py37-45). Un run NOT_EVALUATED puede existir como operación registrada sin ser punto de serie; distinguir vista de job/eval de la historia de scores válidos. Sus proyecciones67-101 excluyen textos/rationales (solo disponibilidad); mostrar detalle nativo requiere contrato autorizado adicional API/UI que103/102 están auditando, no abrir raw_eval_history entero.

Identidad: mantener task_id para enlaces actuales y llevar native session_id/invocation_id/procedencia aparte. No cambiar eval_id por invocation_id sin coordinar API; task mutable/reutilizable no equivale a snapshot. Fuente native puede expirar aunque Task siga: origen/result safe refs y unavailable explícitos, no reconstrucción ficticia desde task actual.

## Cierre

**Eliminar ahora del diseño del camino nativo:** overlay Task, reinterpretación extensions, tool-record serialization, autores/UUID sintéticos, segunda construcción de inputs y reducción destructiva del EvaluationResult. **Delegar:** config/criterion validation+dispatcher/catálogos/schemas y motor SDK que ya usamos. **Conservar:** políticas aprobadas y guards/observación/cobertura/seguridad/provenance/operación/v4, sin forzar monitoring sobre una ejecución explícita.

Primera prueba futura suficiente: una captura nativa YA existente, saneada y atribuida, convertirla/contrastar inputs y obtener Resultado público con configuración efectiva aprobada; sin target replay. Hoy no hemos visto esa muestra DB/export completo, así que disponibilidad/AppDetails/mapping siguen UNVERIFIED. Si faltan, stamp RunConfig+snapshot AppDetails central de211, NO runtime/eventstream/Web replacement212 como prerrequisito. Ese refactor queda solo opcional para futuro chat Web.

Criterio de simplificación verificable: el camino nativo no llama recover_native_task/project_task_evidence/build_invocation_events, no fabrica IDs/autores, mantiene todas las entradas/results elegidos, no llama target y no convierte ausencia/fallo en0; parity de perfiles/policies/nulls/contratos demonstrada. Eso es reducción de trabajo real, no reempaquetado.
