[ANSWER id=696-agentics-220]
mode: ANALYZE

**Revisión alineada con CR014 actual:** backend únicamente;2 métricas actuales;UN EvalConfig fijo; conservar target real+periodo+N y añadir task_ids heterogéneos; MISMO motor nativo y mismo modelo/colección v4 con ajuste mínimo nullable de metadata de perfil. Se retiran mis propuestas219 de retirar ventanas, exigir AppDetails o migrar por defecto a otro schema. No frontend ni nueva captura/runner.

Base: Agentics f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, feature/696-sre-response-quality, mismo dirty README/targets.json y untracked preexistentes. API fuente97d806a364ce16f103417c61ebe7fc26a4961000; archivos citados sin cambios respecto HEAD. Instalado ADK1.27.5, runner0.1.2/runner.py hash80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5 (commit origen desconocido), wrapper SDKdaebad3baab0dd7618e5fafee76ab51e834a402c5ca017a30ac6ef7997a9eff0. Solo fuente/CR014, sin imports/tests/DB/red/keys/raw218/artifacts/modelos/escrituras. Gates pendientes, CR013 pausado.

## 1. Subject real: campos demostrados y huecos

**Comprobado por fuente:**
• API playbook produce placeholder y Task real con `metadata.source=playbook_invoke`, `playbook_name=<call_name>`, `agent=<orchestrator>`, owner y start_timestamp (`control_playbooks.py898-911,1183-1218`). El real se enlaza por `metadata.real_task_id` del superseded. El preprocessing queda `source=playbook_preprocessing`, mismo playbook_name/context, NO root (`1193-1204`).
• Runner pone agent=self.app_name, parent_id desde cabecera, owner y **hereda playbook_name desde state/config** (`runner.py831-904`). Por tanto playbook_name en un child NO lo convierte en playbook.
• Agent directo API agrega agent solicitado/user/start (`control_agents.py486-500`). Puede haber nombre lógico AgentCard o real_name servicio: el lector existente contempla ambos (`529-551`). Canonicalizar solo con alias de registro confiable, no quitando guiones/nombres de Event a ciegas.
• **No puedo prometer metadata.playbook_id:** los dicts de persistencia root del API auditado NO lo escriben. CallAgent usa playbook_id en state para subplaybooks (`agent.py749-755`), pero no es un campo histórico seguro del Task disponible por esta fuente. No leer configuration/state secreto para inventar estabilidad.

Reglas propuestas de inferencia:
1. Resolver superseded de forma acotada, autorizar también el objeto efectivo y deduplicar su Task.id.
2. source=playbook_invoke + playbook_name válido ⇒ subject `(playbook,playbook_name)`, no `(agent,callagent-orchestrator)`.
3. Agent Task/child ordinario y preprocessing ⇒ `(agent,metadata.agent)` validado; ignorar playbook_name heredado para su subject. Parent_id es linaje, no tipo.
4. Source ausente/conflictivo en CallAgent con metadata de playbook, en especial subplaybook anidado, puede ser **ambiguo**: su factory pasa IDs/flags en state pero el runner no los persiste como subject inequívoco. No asignar el nombre del padre ni inventar un playbook_id. Informar subject_unavailable si no hay prueba confiable.

Conservar target_type/target existentes como identidad histórica nombrada. No asumir nombre inmutable/único global: playbooks se buscan por call_name+user_id (`documentdb.py1492-1501`). Resolver permisos/scope y alias por datos reales autorizados; no juntar dos entidades homónimas de propietarios distintos. Si la representación actual no permite desambiguarlo, rechazo explícito, no media incorrecta.

Native session/invocation continúa siendo otra resolución: contextId/context_id/message-context son candidatos, NO FK. No filtrar por sessions.app_name; no tomar primera invocation del autor. Atribuir el conjunto realmente perteneciente a cada Task con evidencia/punteros disponibles y rechazar ambigüedad. No nuevo capture/stamp en este incremento.

## 2. Dos selectores, UN motor

**IDs explícitos:** lista de uno/muchos; dedupe estable de IDs solicitados y de aliases efectivos, respetar orden; autorizar cada fuente; inferir subject individual. **NO resampling, NO imponer periodo ni target común**. No ocultar not-found/unauthorized/subject/native unavailable; esos fallos no justifican un target ficticio para persistir.

**Subject+periodo+N:** resolver entidad real/alias y permisos, seleccionar sus Tasks. Filtros base existentes (`extraction/mongo.py165-181`):
• playbook: metadata.playbook_name + source=playbook_invoke;
• agent: metadata.agent/alias; añadir exclusión de roots playbook para no etiquetarlos como agente. Preprocessing/hijos de ese agente son ejecuciones de agente, no todo su contexto.
• completed, `status.timestamp` UTC, intervalo **(from,to]** como actual. No usar start_timestamp accidentalmente ni fecha del contexto.

Retener muestreo aleatorio reproducible por seed, presupuesto entero sin truncar, scan cap y exclusiones auditadas (`log_eval.py128-146,225-259,398-411`). N cuenta **Tasks**, no samples del juez. sample0 actual significa todos los elegibles dentro del alcance acotado: documentar si se conserva ese sentinel; N positivo no significa que realmente haya N casos. Si scan supera el límite, error explícito; no proclamar muestra representativa de todo un periodo usando solo últimos300 ni avanzar cursor parcial.

Contar separados: requested/raw IDs, unique/effective IDs, candidates/scanned, selected Tasks, eligible, scored por métrica, unavailable/excluded y requested N. No pad aN, no score0. Mantener no_activity/no_eligible_cases/low_sample/evidence_incomplete/judge_unavailable y distribuciones con su n real; `aggregate_window` actual cuenta casos y distribuye solo scores presentes (`window_stats.py211-248`). Ausencia de AppDetails **NO es nuevo filtro**, no backfill/prompt override; se usa SDK nativo con contexto disponible, sin afirmar plena paridad histórica.

### Una Task puede corresponder a varias Invocations

No hacer `[0]` ni tomar toda la sesión. Si el resolver demuestra varias invocaciones del mismo Task, convertir/evaluar ese conjunto; conservar detalle/coverage interno por invocation. **Una CaseScore por Task**, con métrica agregada dentro del Task por SDK cuando la cobertura lo permite; después aggregate_window sobre Tasks. Así TaskA con3 invocations no pesa3 veces frente a TaskB con1.

No convertir un overall SDK que ignoró invocations sin score en “Task completa”: comprobar coverage de todas; dejar métrica unavailable cuando no se puede tratar como score completo, conservando resultados parciales internos. Es una nueva consideración necesaria, no duplicar el motor SDK. Una simple media global de invocations de todo el batch cambiaría las ponderaciones actuales.

## 3. Agrupar y persistir sin mezclar sujetos

Particionar por subject real y scope autorizado; emitir un resultado v4 ordinario por `(target_type,target)` inequívoco. Misma solicitud mixta ⇒ results[] con varios grupos, **cada uno nuevo eval_run_id/Tracker.run_id**, nunca compartir el UUID raíz de comando para todos. Encaja con loop por target actual (`command/runner.py364-397`) y writer: replace_one/upsert clave SOLO eval_run_id (`writer.py71-75`); compartirlo sobrescribiría documentos.

Para IDs no contiguos: `window.selection=task_ids`, lista efectiva del grupo y `window.from/to=null`, como hace el runner dirigido actual al sobreescribir límites (`127-128,153-154`). No fingir que todos los Tasks entre min/max fueron evaluados; rango observado, si interesa, metadata interna diferenciada. Periodo explícito conserva sus límites solicitados, no mínimo/máximo de los muestreados.

IDs y ventanas históricas/manuales no avanzan cursor. Delta scheduled conserva su cursor/operativa vigente; revisar claves de history.py13-40 porque HOY usan target sin target_type: nombres iguales agente/playbook no deben compartir checkpoint. Scope/owner también debe quedar aislado donde aplique. Scan overflow/judge failure no avanzan; no cambiar silenciosamente otras políticas de exclusión/checkpoint actuales.

## 4. Config fijo y frontera mínima

Propuesta: nuevo archivo único **`tools/sre-response-quality/eval_config.json`** (ruta propuesta, hoy no existe en tracked source). Leer UNA vez por operación, validar TODOS los criterios antes del primer juez y congelar snapshot para todos los grupos. No request config/path ni perfil/override.2 metric IDs actuales: rubric_based_final_response_quality_v1 y hallucinations_v1. Textos/ruta de modelo/defaults exactos se fijan en plan; no tercera métrica ni SOC universal.

Snapshot interno: versión SDK, hash/bytes efectivos seguros, thresholds, judge model/numSamples y versiones de egress/policies; no volver a leer el fichero entre grupos. `summary.thresholds` ya existe; se obtiene del criterio aplicado. Native statuses/thresholds por caso/grupo pueden quedar internos para futuro color sin abrir C01/FR009 ni frontend.

La frontera sigue siendo `EvaluationGenerator.convert_events_to_eval_invocations` → `get_eval_metrics_from_config` → registry instancia fresca → `.evaluate_invocations(actual_invocations=...,expected_invocations=None)`. Policies/parsers compatibles conservados salvo delta explícita; no instalar otro motor.

Credenciales/routing/budget siguen backend: bare Gemini no debe recibir prefijo openai/ silencioso; actual eval_environment valida OpenAI y necesita adaptación coherente con ruta elegida. No investigué credenciales. ISS014 requiere una sola proyección declarada de egreso con alias consistentes call↔response y provenance; jamás original IDs con firma en prompts/logs/results, sin patch SDK. AppDetails NO es gate ni se fabrica.

## 5. DELETE vs KEEP revisado

**DELETE del flujo reemplazado:** native_evidence overlay Task57-206; Task.extensions→evidence_projection/tool_records; adk_scoring builders52-104/175-193, AppDetails inferido107-134, prefix/default options196-208 y carga de rubrics/perfil264-292; manifest/profile prerequisito command/runner108-109,296-317; doble construcción de Invocation y reducción destructiva a tuples/dicts para reconstruirlos después. Ausencia de nativos ⇒ unavailable, no segundo evaluador legacy.

**KEEP/refactor:** selección por subject/IDs/ventana, sample/scan/budget, CaseScore+aggregate_window/distributions, connection ownership, cancel/drain, tracking/usage, estados, writer y serialización actual. extract_window/measure/to_eval_result deben SEPARAR esas partes útiles del ETL obsoleto; NO borrarlas enteras como sugería219 ni moverlas intactas. Reusar low-level controls, no conservar841 líneas con otra ubicación. Perfil-domain verdicts/categorías/security y filtros short-response/failure deben tener retiro/retención explícito; no convertirse en reglas ocultas de toda rúbrica fija.

## 6. Compatibilidad mínima del modelo actual, sin v5 por defecto

Misma colección `a2a_tasks.agent_eval_results`, schema4, aggregate/cases/distributions/raw_eval_history y reader de históricos. **Ajuste mínimo propuesto:** `AgentEvalResult.eval_profile: Optional[EvalProfileName]=None`; eval_profile_version=None en nuevos runs sin perfil aplicado. Histórico con enums sigue válido; NO poner generic/orchestrator ficticio ni usar eval_profile_version como si fuera versión del nuevo config. API ya declara perfil Optional (`api/utils/models.py346,422`); API106 debe confirmar todo consumidor/null behavior.

Refactor to_eval_result para recibir identidad+config efectivo, no objeto Profile. Mantener metrics/thresholds/unavailable y adaptación UNA vez de native result→CaseScore→aggregate/result. Seguridad de egreso permanece; categorías security de perfiles retirados no se deben contar como comprobadas por defecto: conservar shape con contexto interno explícito de qué reglas se aplicaron.

`status=measured` significa medición realizada, NO aprobado. Summary.passed/per-metric native status son datos distintos; None/NOT_EVALUATED queda unavailable, no0. Evitar el `UiDetailCase.passed=True` hardcoded actual (`log_eval.py797`); compatibilidad del boolean y neutralidad por availability se acuerda sin cambiar frontend. Mantener comparaciones/baselines deferred como actual, no reactivarlas por tener thresholds.

## 7. CLI/automatización: adaptación concreta y pequeña

El cliente real está en **API** `scripts/sre_response_quality/run_eval.py` (no existe run_eval.py en tools Agentics). Hoy `--target` es lista sin tipo y **`--task-id` reanuda polling del comando**, NO selecciona source Task. Mantener ese significado.

Ampliar solo parámetros/payload del cliente para: IDs fuente (p.ej. nuevo `--source-task-id` repetible), O target_type+target+from/to+N; nombres definitivos con106. Normalizar `--target` antiguo solo cuando la entidad/tipo sean inequívocos. No aceptar --profile/config-path. Resultado sigue results[]/persisted/status/eval_run_id; conservar target_type al resumir para grupos homónimos. No cambiar submit-once/poll/timeout que no reenvía ni cancela.

El default actual sin selección dependía de EVAL_TARGETS: no puede seguir fingiendo esa lista eliminada. Automatización debe pasar subjects/periodo explícitos (o delta scheduled por subject) antes de activarse; descubrir “todos los sujetos” sería otra política, no default implícito. No retiro scheduled ni despliego cambios: se adapta el selector consumidor del mismo engine. La antigua CLI launch_eval está retirada según README; no resucitarla.

**Pendientes reales de plan/106:** alias/scope de entidades históricas y CallAgent anidado ambiguo; defaults definitivos config/provider; nullable profile/boolean compatibility; contrato exacto de selección y errores individuales sin sujeto; regla multi-invocation→Task y cobertura. Nada exige nuevo frontend, AppDetails capture, variante v5, DB nueva o framework. Ningún código/validación ejecutable/runtime/delivery autorizado o realizado.
