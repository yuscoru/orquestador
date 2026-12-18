# Agentics — viabilidad ADK Web con soarplus_runner

Read-only response received, preserved below. No Web launched, imports/tests/models/DB/network/services/deployment/files changed by worker. CR-013 remains paused before Gate3. Source observations do not establish active PID/deployment configuration. Local orchestration record uncommitted.

[ANSWER id=696-agentics-206]
mode: ANALYZE

## Conclusión

Sí puede usarse ADK Web sin sustituir el runner: **otro proceso/puerto y un pequeño harness DEV local**, preferiblemente con un `RemoteA2aAgent` como root cuando se quiera ejercitar el agente que ya corre detrás de soarplus_runner. No hay un interruptor `--web` de nuestro runner comprobado. Montarlo en SU MISMO proceso requeriría refactor del runner y revisión de lifespans, rutas, estado y patches globales: no es la opción mínima.

ADK Web sirve para probar nuevas ejecuciones/conversaciones y eval sets ADK; **su botón/run endpoint de evaluación reejecuta el agente**. No es visor automático de DocumentDB ni interfaz directa del motor histórico `offline_log`, ni resuelve la traza de jueces de CR-013. Si la condición es “solo reevaluar evidencia ya persistida, sin llamar herramientas”, Web stock no es el camino.

## Base y límites

Agentics HEAD `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, branch feature/696-sre-response-quality, mismo dirty preexistente README raíz/targets.json y untracked; ningún cambio. Archivos SDK locales: ADK1.27.5/a2a-sdk0.3.26. Encontré dos instalaciones runner0.1.2 con **fuente diferente**: la de callagent/.venv y `/tmp/sre-system-dev-venv/...`. El código `google/adk/cli/adk_web_server.py` sí tiene el mismo SHA256 en ambos venvs. No inspeccioné proceso/listeners ni afirmo cuál instalación usa hoy el PID activo.

Leí fuente instalada/metadata-docs locales, no ejecuté `adk --help`, imports, CLI, servicios, modelos, tests, DB/red, port-forward, instalaciones, escrituras o delivery. CR-013 sigue pausado; esto no lo implementa.

Abreviaturas: S=`agents/system-agent/`; SDK=`agents/callagent-orchestrator/.venv/lib/python3.12/site-packages/google/adk/`; Rdev=`/tmp/sre-system-dev-venv/lib/python3.12/site-packages/soarplus_runner/`.

## 1. Qué puede cargar ADK Web aquí

`SDK/cli/utils/agent_loader.py:66-164,223-255` busca `app` (App) o `root_agent` (BaseAgent) en paquete/módulo y después `<nombre>.agent`; carga `.env`, modifica sys.path y cachea la instancia (`:323-331`). Su listado recorre subdirectorios del **directorio PADRE de agentes** (`:335-351`), no AgentCards ni Kubernetes.

SystemAgent:
• `S/__init__.py` está vacío; fallback a `system-agent.agent` puede encontrar `root_agent=SystemAgent(name='SystemAgent',…)` (`S/agent.py:540-545`). No hay `app=App(...)` exportada en ese archivo.
• `S/__main__.py:1-11` importa run_agent y solo al ejecutarse como __main__ arranca el servidor. Cargar agent.py por el loader no debe ejecutar ese main.
• Hay imports/efectos propios: `S/agent.py:39-56` tools/tokenizador, basicConfig(DEBUG), LiteLlm y tracing condicional. `S/tools.py:10-14` puede inicializar/descargar vocabulario tiktoken. “Importar agente” no equivale a operación completamente inocua.
• `S/pyproject.toml:20-26` requiere runner y ofrece extra evaluation ADK1.27.5. Cargar el root en Web conserva el despacho por session.state: escribir una orden en texto no equivale a poner command; ejecutar sre_quality_eval desde esa sesión puede abrir Mongo/persistir/gastar jueces.

Agente representativo actual Whois:
• `agents/whois-agent/agent.py:1` reexporta `whois_agent.agent`; el paquete Python real está en `whois-agent/whois_agent/`, con `__init__.py:1-4` que exporta root/agent_card.
• `whois_agent/agent.py:2178-2191` expone WhoisAgent + FunctionTools RDAP/reverse/SSL; imports en `:1-35` requieren dependencias adicionales. Cargarlo exige que ese paquete sea importable desde su parent o esté instalado: añadir solo `/root/soarplus-agentics/agents` no garantiza `import whois_agent`.
• `whois_agent/__main__.py:3-15` llama run_agent solo al ejecutar main. No exporta App tampoco. Su pyproject declara dependencias propias pero no garantiza por sí solo todos los componentes ADK/runner del entorno Web.

**Trampa importante de nombres:** importlib puede cargar el nombre con guion que aquí usa el propio proyecto; no es lo mismo que escribir un import Python ordinario con guion. Pero Web convierte un BaseAgent cargado en `App(name=app_name, root_agent=...)` (`adk_web_server.py:692-697`), y App exige isidentifier (`apps/app.py:30-38,148-151`). La carpeta `system-agent`/`whois-agent` como app_name inferido falla esa condición. No basta con decir “apunta adk web a agents/”.

Recomendación de carga: un directorio dedicado con **un harness de nombre snake_case válido** que exporte App/root y haga el import explícito necesario; sin renombrar AgentCard ni los directorios productivos ni modificar __main__.py. No apuntar Web al monorepo entero: list-apps detailed puede importar muchos agentes y sus .env/dependencias.

El launcher DEV `specs/696-sre-response-quality/integration-pilot/dev_pod.py:92-121,124-172` crea SystemDevAgent DENTRO de launch/dev_agent y arranca run_agent; no es un módulo con root_agent global que Web vaya a descubrir como la instancia que ya corre. Importar SystemAgent local no reproduce automáticamente ese GuardedSystemAgent ni su modo/identidad.

## 2. Cómo coexistir con el runner

### Proceso separado en el mismo pod — mínimo DEV

Existe comando **`adk web`**, no inferido: `SDK/cli/cli_tools_click.py:1425-1525`; genera su FastAPI y su uvicorn propios, host127.0.0.1/port8000 defaults. Hay opciones host/port, --reload/--no-reload, --reload_agents, --session_service_uri y --a2a en el CLI (`:1304-1421`). No ejecuté ese comando.

Elegir otro puerto libre y bind loopback, sesiones/artifacts/datasets aislados del runner, sin importarlo para “compartir arranque”. Mismo pod comparte red y recursos, NO comparte objetos Python ni sesiones automáticamente. Un sidecar equivale conceptualmente a otro proceso con filesystem/dependencias separados; provisionarlo en Kubernetes es trabajo infra/ops futuro, no cambio necesario a API/frontend.

`--a2a` de ADK Web **expone** agentes locales por el A2A del SDK; no es una opción para conectarse al agente remoto existente y no reemplaza los contratos/extensiones/contabilidad de nuestro runner.

### Mismo proceso/mount — técnicamente posible, no recomendado primero

`SDK/cli/fast_api.py:75-205,255-271` expone get_fast_api_app(...,web=True) para construir ASGI. Pero `Rdev/runner.py:2580-2663` construye app local DENTRO de main_async, crea TaskStore/índices/log-handler/MongoSessionService y monta `/api` y `/` A2A; run_agent (`:2665+`) hace asyncio.run. No encontré factory pública de runner que devuelva esa app ni opción Web. La instalación antigua tiene el mismo patrón (`runner.py:1912-1980`).

Una integración limpia precisaría factory/lifespan configurable en **soarplus-runner**, mount bajo prefijo antes del catch-all `/`, coherencia de root_path/assets, shutdown de servicios y evitar dos asyncio.run/uvicorn. Compartir root_agent mutable entre dos Runners simultáneos también requiere revisión. Es cambio de boilerplate/runner y contrato operativo con aprobación explícita, no parchear el __main__ del agente.

Además importar runner aplica patches globales: ToolContext.__init__, MongoSessionService, AdkRunner._run_with_trace y httpx.AsyncClient.send (`Rdev/runner.py:410-435,438-567,580-599,658-678`). El patch de trace neutraliza `_run_with_trace`; un Web en ese proceso podría perder justamente observabilidad esperada. Separación de procesos evita contaminar el Web por esos imports.

## 3. Conectar Web al agente REMOTO: sí, mediante root local RemoteA2aAgent

`SDK/agents/remote_a2a_agent.py:107-198` define RemoteA2aAgent(BaseAgent), aceptando AgentCard/URL/path y cliente/factory/interceptors. Por ser BaseAgent puede ser root del harness cargado por Web; no hace falta añadir un LlmAgent que planifique otra vez encima. Card resolution/conexión es lazy (`:229-323`), no descubrimiento mágico de todos los pods.

En ejecución (`:597-705`) construye un mensaje A2A a partir de sesión local, manda al servidor de la AgentCard y convierte su respuesta a Event. Así sí ejercita el servidor remoto, su AdkAgentExecutor y sus tools/estado/guardrails, **si** se configura correctamente su contrato de entrada y se completa el protocolo terminal.

Pero no reproduce por defecto la ruta completa Portal→soarplus-api→runner:
• RemoteA2aAgent estándar copia mensajes/parts/contexto A2A, NO serializa automáticamente todo session.state en las extensiones SOAR esperadas.
• Rdev extrae state de msg.session o extensions params.session/state + cabeceras (`runner.py:1059-1120`), comprueba permiso (`:1125+`), resuelve credenciales/config (`:1147-1180,1538-1610`), hidrata contexto y S3 (`:1180-1395`) y ejecuta guardrails/usage.
• Para SystemDev, command y eval selectors deben llegar por ese contrato: texto solo puede terminar en comportamiento LLM normal. Se necesita interceptor/adaptador **explícito, mínimo y allowlisted** de contexto/credenciales, no pasar estado entero ni credenciales dentro del evalset versionado.
• El wrapper directo a A2A no valida RBAC/enriquecimiento/routing del endpoint REST de la API. La autorización del runner no debe eludirse; no introducir admin/keys arbitrarias para hacerlo funcionar.
• La AgentCard debe anunciar una URL alcanzable desde Web y corresponder al servicio DEV correcto. No verifiqué URL/red/card reales.

Observabilidad: la UI verá los Events que el remoto le DEVUELVA. `_handle_a2a_response` (`remote_a2a_agent.py:421-512`) convierte status/mensajes/artifact updates, omite algunos parciales y adjunta IDs/metadatos; no importa automáticamente el árbol completo de llamadas MCP/subtasks del servidor ni su store. Metadata A2A incluso puede contener el snapshot de Task/request (`:687-705`), así que exponerla también es un riesgo de privacidad.

Con wrapper remoto, métricas de respuesta final/contrato externo son viables. **Tool trajectory o grounding interno no equivalen a los del agente remoto**: si esos function calls/outputs no cruzan A2A como Events observables, Web no los tiene. Un LlmAgent+AgentTool(wrapper) permitiría evaluar la llamada de delegación local, NO certificar las herramientas internas remotas. Trayectoria esperada vacía no debe convertirse en “todas las tools correctas”.

## 4. Qué evals ofrece realmente la UI y qué reejecuta

La implementación local es inequívoca: POST `/apps/{app_name}/eval-sets/{eval_set_id}/run` en `SDK/cli/adk_web_server.py:1482-1530` carga root, construye LocalEvalService, llama `_collect_inferences` y DESPUÉS `_collect_eval_results`. El endpoint legacy run_eval delega a la misma ruta. RunEvalRequest (`:404-421`) lleva casos y métricas, no un evaluate_existing flag.

`LocalEvalService._perform_inference_single_eval_item:467-503` genera una nueva sesión y llama EvaluationGenerator; este crea sesión, Runner y `runner.run_async` (`evaluation_generator.py:182-246`). **Cada Run puede invocar modelos/tools reales y actuar sobre sistemas reales.** No es consultar scores históricos. También puede ejecutar conversaciones estáticas o escenarios de simulación, según el EvalCase/UserSimulator configurado; no inferir que el simulador carece de coste.

Add-session (`adk_web_server.py:1334-1377`) convierte events de una sesión del servicio Web en Invocations y los guarda como conversación de referencia en un EvalCase. Eso crea dataset/expected conversation; al pulsar Run se vuelve a inferir. No es “juzga la misma sesión sin volver a correr el target”, ni verifica que la respuesta capturada sea un golden correcto.

Métricas nativas disponibles por registry (`SDK/evaluation/metric_evaluator_registry.py:105-153`): trayectoria de tools, response match/evaluation, final_response_match_v2, rúbricas de respuesta/tools, hallucinations, safety y calidad de simulación, con condiciones/dependencias distintas. Trajectory/final-match necesitan referencias esperadas adecuadas; quality/hallucinations pueden trabajar sin gold pero requieren contexto/criteria/juez configurados. Algunas requieren servicios/credenciales externos (no todas son local/no-red). La existencia en registry no acredita que estén disponibles/configuradas en este entorno ni que la UI represente todas igual.

**No es nuestro offline_log:** Web no carga Q/eval_profiles/overrides, judge_policy1.12, parser tolerante ni state/checkpoint v4 por ver el nombre del target. Sus datasets/resultados van por LocalEvalSetsManager/LocalEvalSetResultsManager, no a agent_eval_results. Para usar exactamente nuestro método haría falta integración explícita independiente, no una bandera de Web.

El SDK SÍ tiene separación inferencia/evaluación en `LocalEvalService.evaluate(EvaluateRequest(inference_results=...))` (`:192-227,337-445`), y evaluadores directos como el pipeline actual. Pero no localicé un endpoint Web stock de evaluate_existing que reciba las invocations históricas SOAR y omita perform_inference. No generalizar “ADK nunca puede evaluar offline”; el límite es el flujo UI/API Web inspeccionado.

Si se carga SystemAgent y se hace un evalset que manda command=sre_quality_eval, la UI estaría ejecutando el evaluador SRE como AGENTE y luego evaluando su JSON agregado; no obtiene automáticamente las invocations/respuestas de los jueces internos. Puede duplicar capas de jueces/coste. Para evaluar calidad de Whois/Jira, elegir ese target/harness, no asumir que Web de SystemAgent actúa como panel SRE.

## 5. Sesiones, árboles y artifacts: no se importan automáticamente

Web crea sus servicios (`SDK/cli/fast_api.py:146-205`): por defecto sesiones SQLite por agente, artifacts locales y credential service en memoria. Directorios `.adk/session.db`/`.adk/artifacts` se crean (`cli/utils/local_storage.py:42-110`); evalsets/results escriben archivos (local_eval_sets_manager.py:326-334; local_eval_set_results_manager.py:49-63). Esas son escrituras incluso sin Mongo.

Mongo no es una URI estándar equivalente de ese servicio CLI: registry permite servicios custom, y una URI desconocida cae a DatabaseSessionService SQLAlchemy (`service_factory.py:189-208`). No poner MONGO_URI a ciegas como --session_service_uri.

Nuestro runtime usa adk_extra_services.MongoSessionService, patches cross-agent/append, tareas A2A en otro store y artifacts S3 dinámicos. Servicio base Mongo (`adk_extra_services/.../mongo_session_service.py:21-95`) lee eventos de su colección events; el runner cambia ese comportamiento/formato. Registrar el servicio base en Web y apuntarlo a producción NO garantiza interpretar las sesiones del runner; además Web tiene create/delete/update state, y podría modificar datos reales.

Conectar el mismo servidor/namespace no importa tree/Task-history/extensions, resultados v4 ni contenido de S3. Un adaptador/importador saneado sería otra feature con lectura/privacidad/retención propias; no parte de “arrancar Web”.

## 6. Seguridad y despliegue mínimo recomendado

ADK Web es herramienta DEV activa, no dashboard de solo lectura. Código local instala CORS y chequeo Origin (`adk_web_server.py:919-936`), no vi autenticación CAS/RBAC equivalente en esos handlers. Origin/CORS no son autenticación. Tiene debug/session/artifact/eval endpoints y `fast_api.py:274+` registra builder endpoints con capacidad de escribir archivos del agents_dir cuando web=True.

No exponer en0.0.0.0/Ingress público sin controles; bind loopback y acceso autenticado autorizado, filesystem privado y raíz de harness limitada, sin montar el repo completo como área editable. Evitar credenciales reales en evalsets/sessions exportables/logs; no DEBUG, no .env automática del monorepo (loader envs.py:54-90 carga y combina entorno por agente; existe ADK_DISABLE_LOAD_DOTENV). Deshabilitar reloads para evitar importaciones repetidas/caches obsoletas. No heredar indiscriminadamente MONGO_URI/OPENAI/etc del proceso productivo.

**Opción mínima DEV recomendada para vuestro objetivo runner:**
1) proceso Web separado en el pod de desarrollo (o pod DEV dedicado si se prioriza aislamiento), SDK fijado, puerto propio/loopback, servicios/datasets privados separados;
2) un único harness snake_case con RemoteA2aAgent apuntando al SystemDev/target DEV permitido; adaptador mínimo auditado para auth/contexto/extensiones SOAR;
3) primero escenarios externos inocuos/lectura o dobles controlados, referencias curadas; no pulsar Run contra playbooks con efectos hasta autorización explícita;
4) asumir que se valida A2A/resultado externo del runtime, NO internals remotos, REST/API ni equivalencia con offline_log.

**Alternativa cargar root local:** mejor para observar tools/trajectory y depurar código/instrucciones ADK con servicios fake/sandbox. Pero no pasa por AdkAgentExecutor: no valida permission/config cascade/guardrails/usage/estado/artefactos del runner. No “rompe” el runner existente si va en otro proceso, simplemente lo evita. En agentes como SystemAgent hay lógica propia que vuelve a consultar API o invoca Mongo SRE: revisar el escenario, no asumir aislamiento por ser local.

## 7. Repos y preguntas para decidir

• Harness DEV reproducible + tests/docs: Agentics; sin tocar el main/product root ni el runner para opción separada.
• Lanzar/provisionar UI/puerto/volumen/sidecar/Ingress: autorización ops/infra aparte, ningún despliegue ahora.
• Mount mismo proceso/servicios compartidos: soarplus-runner + aprobación de boilerplate/arquitectura; no tarea Agentics unilateral.
• API/frontend: no cambios necesarios para Web privado; integrar SSO/REST/portal o panel SRE sí sería contrato aparte.

Preguntas mínimas al usuario: (a) ¿quiere pruebas de nuevas ejecuciones con golden/trajectory o scoring de registros sin reejecución? (b) ¿prioridad internals del código local o fidelidad al runtime remoto/API real? (c) ¿qué target DEV/credenciales sandbox/operaciones permitidas y qué acceso privado a la UI? Con esas respuestas se puede planear una prueba separada; no hace falta reabrir/implementar CR-013 para responder viabilidad.

No se ha arrancado Web ni modificado ningún proceso/archivo.
