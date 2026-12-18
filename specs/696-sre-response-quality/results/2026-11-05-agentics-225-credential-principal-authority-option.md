[ANSWER id=696-agentics-225]
mode: ANALYZE

**Viable por fuente como DISEÑO NUEVO de “credential-principal/delegación”, no como prueba del caller original.** El endpoint existente permite autenticar una credencial ya transportada y obtener principal+caps; el proveedor puede aplicar run+source ACL al MISMO principal sin cambiar API/Runner. **ISS017 sigue bloqueando el contrato actual** hasta que el usuario apruebe esa diferencia de autoridad, sus límites y el carrier concreto. No es una delegación que ya exista.

Proveniencia: Agentics f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e; dirty README.md/targets.json y untracked preexistentes preservados. API97d806a364ce16f103417c61ebe7fc26a4961000; dirty .gitignore/agent_discovery.py/requirements.txt/registry test + untracked preservados; archivos de código citados sin diff. Runner instalado0.1.2/ADK1.27.5, runner.py SHA80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5 reconfirmado; no claim de checkout/deploy. Solo código/metadata de paquetes/git: NINGUNA credencial/env/DB/userdoc/HTTP/runtime/import/test/model/artifact/build/escritura/borrado/ADO. Permiso targets.json sigue válido, archivo intacto.

## 1. Endpoint REAL y credencial existente

| Hecho de fuente | Implicación |
|---|---|
| `api/routes/user.py122-127`: GET **/user/me**, Depends(authenticate), UserMeResponse | No endpoint nuevo ni supuesto método cassdk. Puede usarse HTTP cliente existente. |
| `api/utils/auth.py17-57`: HTTPBearer, llama protected_endpoint→validate_token | Este endpoint espera **Authorization: Bearer …**. X-Api-Key solo NO sirve aquí; no reutilizar get_auth_headers (prioriza X-Api-Key/env). |
| `api/controllers/controller.py52-125` | Valida Cognito RS256/issuer/audience mediante Cognito service; si falla, busca token como llm_api_key; después api_token si longitud16. Devuelve username=resuelto user_id; no basta decodificar JWT sin validar. |
| `control_users.py211-238` + `models.py226-241` | Resuelve documento por user_id y responde `user_id`, `preferred_username` (nombre usado para owner), `is_admin`, `effective_capabilities`. Caps vienen de rol real vía `documentdb.py1831-1843`, no de grupos/claims del state. |
| Respuesta también incluye email/full_name/bucket/S3 keys/llm_api_key/etc | **No es una respuesta “solo identidad”.** Capturar únicamente allowlist `{user_id,preferred_username,is_admin,effective_capabilities}`; lo demás nunca pasa a state, tracking, resultados, excepciones o Git. No dump/body/header/credential hash. |

**Carrier mínimo candidato:** el existente `session_state.llm_api_key`, como UN valor no vacío capturado para la operación. API `control_agents.py402-404` ya lo inyecta desde usuario; A2A/state lo transporta hoy. La misma cadena puede enviarse como Bearer a /user/me porque validate_token soporta lookup llm_api_key. No nueva request field, token exchange, SDK o secret channel. Validar tipo/longitud/header-safe; no elegir primer elemento de listas ambiguas ni probar aliases después de un401.

**Qué prueba y qué NO:** ese valor es una credencial-posible, no un nombre/rol que se crea. Solo una respuesta autenticada del backend autorizado establece P. API410-413 permite sobrescribirlo y runner hidrata/mezcla state; por ello NO prueba frescura, origen en este invoke, identidad humana, coincidencia con caller A ni owner de TaskB. Si es inexistente/no válido→deny, jamás OPENAI_API_KEY/env/owner del servicio/otra key de fallback. /user/me tampoco certifica que una key no sea compartida o de servicio. Si la política exige esa procedencia/frescura/no-service de forma demostrable, el carrier actual NO la acredita y el diseño permanece bloqueado.

No introducir otra credencial api_token/JWT con prioridad silenciosa. Se puede evaluar otro carrier EXISTENTE, pero debe elegirse UNA política explícita, no combinar principal de api_tokenA con permisos de llm_keyB. El consumo de state existente no elimina su persistencia previa en extensions/history/session del runner: **no añadir almacenamiento** no equivale a afirmar «la credencial nunca se persiste». Si se exige ausencia total de persistencia, este carrier no lo cumple sin otro cambio aprobado.

## 2. Un principal sí puede aplicar ambas ACL sin cambio API

Después de un200 válido, construir snapshot inmutable P con user_id no vacío, owner-name no vacío para la rama owner, bool admin y conjunto caps estrictos. Ignorar username/user_id/is_admin/roles/scope/capabilities caller del state.

Reglas propuestas, TODAS para P:
```
can_run = P.is_admin is True OR 'system_agent.sre_quality_eval' in P.caps
can_read_task(T) = P.is_admin is True OR 'agents.read_all' in P.caps
                   OR (T.owner no vacío AND strip(T.owner)==strip(P.preferred_username))
```
Run refleja mapping/gate `control_agents.py26-30,367-383`; source refleja `get_task_status:561-576` y global625-646. quality.view/run-cap NO otorgan read_all. No elevar admin por flags extra, grupos o incapacidad de resolver owner. La comprobación previa del invoke para A no sustituye `can_run(P)`; si P tiene acceso a fuentes pero NO run-cap/admin, se rechaza aunque A sí lo tuviese.

**Implementación más pequeña como diseño:** /user/me una vez→run gate P→lecturas Mongo mínimas de metadata ACL/subject de Tasks→ACL P en cada Task efectiva→solo entonces native Events atribuidos/safe egress/SDK. Para target+ventana, incluir el filtro owner de P en la query salvo admin/read_all y conservar caps/scan/ambigüedad. No buscar primero evidencias de todos y filtrarlas después. Scope de cursor/grupos deriva de P validado y sujeto, no de B.owner ni state.scope.

**Superseded:** comprobar placeholder y DESTINO de nuevo para P, con hop cap/cycle detection/dedupe/ambigüedad; no heredar permiso del placeholder. `get_task_status_global:648-659` hace redirect a destino SIN esa segunda ACL. Por eso NO usar ese GET como autorización-oráculo ciego ni tomar su full task body como evidencia ya autorizada. ACL equivalente local sobre proyecciones pequeñas permite corregir el borde del NUEVO lector sin modificar la API.

**Límite importante:** current ACL usa metadata.user como atributo del recurso y nombre histórico, no propietario criptográficamente atestado.224 mostró sus escritores/mutabilidad; esta propuesta no arregla ese defecto ni demuestra ownership histórico más fuerte. Autenticar P por API es distinto de derivar P desde B.owner. Adoptar la ACL actual para fuentes debe quedar explícito; nombres/owners contradictorios o no representables no se “reparan”. Si se exige owner inmutable demostrado para todas las Tasks históricas, ese objetivo tampoco queda resuelto. Sesión compartida/app_name/contexto no conceden acceso a todas sus Events; atribución por Task sigue separada y puede ser unavailable.

## 3. Seguridad de la nueva llamada backend

- Origin/base URL SOLO de configuración de servidor autorizada (el `SOARPLUS_API_URL` ya usado por SystemAgent, no `OPENAI_API_BASE`, headers, URLs o endpoints del state). Path fijo /user/me; sin query de usuario, userinfo/fragmentos, redirects ni destinos obtenidos de la respuesta. Header Bearer construido internamente con la única credencial elegida; sin otros headers del caller.
- Cliente async httpx con timeouts y tamaño de respuesta limitados, verify TLS, redirects=False y sin proxy/.netrc ambientales (`trust_env=False`). Origin permitido explícito y transporte aprobado. `S/tools.py47` tiene default **HTTP interno**, no demuestra TLS vigente: si se exige HTTPS/protección equivalente, hay que comprobar configuración en futura autorización o fallar, no desactivar verificación por comodidad. Ningún valor de despliegue leído ahora.
- Un request de autenticación por operación, sin reintentos/cambio de key tras401/403. Timeout/cancel/5xx/JSON inválido/shape insuficiente→error seguro y cero fuente sensible/jueces; no fallback ni modo offline-permit. Cerrar response/client al cancelar. Cancelar cliente no garantiza detener trabajo remoto.
- Snapshot P solo por operación, sin caché global de tokens/principales entre usuarios. Un snapshot no promete revocación instantánea durante un run largo; lifetime/deadline requiere política. Respuesta sobrante solo transitoria en memoria, no exportar `response.json()` ni usar `str(exception)`/response.text como diagnóstico. Fallos por códigos, sin secretos.
- El auth backend puede realizar JWKS I/O y, para ciertos Cognito first-sync, actualizar user_id (`controller.py73-89`). GET no garantiza cero efectos internos; nosotros no añadimos writes API ni los ejecutamos. Registrar este límite si se aprueba usarlo.
- httpx YA se usa en SystemAgent y está instalado0.28.1 por metadata, sin ejecutarlo. `S/pyproject.toml20-27` no lo declara directamente: al añadir import directo al host conviene declararlo en [project]/extra adecuado por constitución, sin nuevo SDK ni installs ahora. No tocar build-system/Hatch por esta propuesta.

## 4. Política que el usuario tendría que aprobar

Pregunta concreta: **«¿Autorizas que sre_quality_eval actúe bajo el principal P que la API autentique a partir de UN carrier de credencial existente de la operación (propuesto llm_api_key), reexigiendo run+source ACL a P, aunque no se pueda demostrar que P sea el caller original de invoke ni owner de TaskB?»** Debe incluir:
1. Aceptación/limitación del carrier actual: origen/frescura/human-vs-service no atestados y persistencia previa del transporte no eliminada; nunca fallback ambiental/de servicio.
2. Uso explícito de owner/admin/read_all vigentes para P, con reauth de destinos y límites de ownership histórico ya descritos. Nada de permiso global nuevo por run-cap.
3. I/O backend adicional /user/me, origin/transporte permitido, respuesta con secretos no usados solo transitoria, snapshot temporal y fail-closed.
4. **Entrega/contabilidad:** results/poll siguen ligados a TaskB y su autenticación actual; ADK usage/ledger siguen atribución de TaskB, NO se reasignan automáticamente a P. Si P≠caller/owner B, permitir la delegación implica aceptar también esa separación de acceso/resultados/accounting; no afirmar presupuesto/cobro P. Si se exige igualdad/billing P, hace falta otro vínculo aprobado.

Límites runtime: auth1 llamada y deadline; límites de Tasks/scan/evidencia/concurrencia y deadline de operación antes de más gasto; guards de llamadas/tokens solo según controles aprobados y usage realmente observado. numSamples1 no equivale a1 llamada y /user/me no es una reserva de presupuesto. No prometer hard monetary cap, rollback de consumo remoto o reconciliación perfecta sin mecanismo existente demostrado.

## 5. Pruebas necesarias (solo futuras, offline)

Mock HTTP al backend fijo: Bearer correcto, sin redirects/proxy/state URL/env credential fallback;401/403/timeout/cancel/5xx/oversize/malformed/response sin identidad→cero Mongo sensible/jueces. Canary secrets en respuesta/headers/errors ausentes en logs/resultados/state. Dos operaciones concurrentes no comparten key/P/cache.

Matriz A vs P: A run + P solo read→deny; P run + own→permit; P run + otro owner sin read_all→deny; admin y read_all EXACTOS, no quality.view, scopes falsos, strings/admin spoof ni owner vacío. Cambiar flags del state no cambia P. Superseded autorizada→destino ajeno/ciclo→deny antes de native read; ventanas solo scope P; UUID/cursor no cruzan P. Fuente ambigua/attribution fallida→unavailable, no0. ADK usage sigue B una sola vez; prueba explícita de que no se afirma billing/binding a P.

**Conclusión:** hay una ruta Agentics-only plausible y pequeña como autorización por credencial validada, sin API-code/Runner/CLI/Quality ni nueva propagación. No satisface el contrato de “original caller confiable” y no elimina riesgos del carrier/ACL histórica; requiere aprobar ese delta y configurar/verificar el canal. Mientras no se apruebe, ISS017/real activation sigue BLOCKED. Opciones honestas: únicamente desarrollo core/offline con activación bloqueada bajo asignación específica futura, o diferir hasta aprobar una autoridad/binding adecuado. Nada de esto aprueba Gate3, llamadas reales ni implementación; CR013 pausado.
