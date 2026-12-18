# CR-014 — Opción de autoridad Agentics-only, PENDIENTE de decisión

Status: NOT SELECTED / user defers new identity work2026-11-05. No /user/me implementation or calls approved. Clarify intended current service internal-read boundary vs general API Task permissions before amending reduced task gate. Original-caller gap remains known; API/CLI/Quality/runner NO changes.

## Por qué requiere aprobación distinta

Source224: transportar selectores no proporciona usuario autenticado original al host. Source225 encontró una alternativa como NUEVO modelo de autoridad, no prueba del caller original. Evidencia exacta: ../results/2026-11-05-agentics-225-credential-principal-authority-option.md. Solo lectura de código; no credenciales/usuarios/HTTP/DB/modelos ejecutados.

## Opción propuesta

1. Capturar UN valor de credencial existente de la operación: session_state.llm_api_key. No nueva request field/propagación/almacenamiento. No username/is_admin/caps del state como autoridad. Sin listas ambiguas, aliases/reintentos con otras keys ni OPENAI_API_KEY/env/credencial del servicio como fallback.
2. En Agentics, autenticarlo UNA vez mediante Bearer contra GET /user/me YA EXISTENTE del backend autorizado. Ese endpoint admite llm_api_key como token validado y devuelve identidad/capacidades efectivas. No endpoint/código API nuevo ni usar helper que prioriza X-Api-Key/env.
3. Conservar solo snapshot P de user_id/preferred_username/is_admin/effective_capabilities con tipos estrictos. La respuesta incluye otros campos sensibles: solo memoria transitoria, jamás dumps/state/logs/resultados/errores/hash de credencial. No confiar en estado/metadata.ownerB para construir P.
4. Reexigir BOTH run capability/admin y acceso a cada fuente al MISMO P; no mezclar permiso de ejecutar del caller A con lectura del principal B. quality.view o run no conceden read_all. Fuente visible según ACL vigente owner no vacío/admin/agents.read_all; destino superseded se autoriza de nuevo con cap/ciclos/dedupe. Ventana filtra scope P antes de contenido sensible; grupos/cursor aislados por P/sujeto.
5. Solo después de esa autorización: lecturas nativas acotadas, atribución/safe projection/jueces. Credencial inválida, backend/shape/canal no disponible, ambigüedad o falta de permisos→denegar antes de evidencia/jueces, nunca permiso offline por defecto.

## Límites que NO resuelve

- P es el principal que autentique la credencial, NO necesariamente caller original de invoke ni propietario de TaskB. Origen/frescura/humano-vs-servicio/key compartida no quedan atestados. Si se exige esa vinculación, esta opción NO cumple y no se activa.
- El transporte actual ya puede persistir la credencial en state/extensions/history; esta opción no añade persistencia pero tampoco la elimina. No prometer «credencial nunca persistida». Si esa ausencia total es requisito, hace falta otro diseño aprobado.
- ACL de recursos sigue metadata.user/nombre histórico del sistema actual, mutable; no ownership histórico criptográfico. Autenticar P no sana ISS013/017 ni relaciones ambiguas. No usar redirect global existente como autorización-oráculo sin revalidar destino.
- Resultados/poll y usage/ledger siguen TaskB y autenticación/atribución actuales, NO se transfieren a P. Si P difiere, puede diferir quien recibe resultados/paga o consume presupuesto. No afirmar identidad/presupuesto/facturación P. Requerir igualdad sería otro vínculo todavía ausente.
- Snapshot de permisos es por operación, no revocación instantánea. Deadline de auth/operación y límites de gasto/scan/evidencia/concurrencia se fijan antes de nueva asignación; numSamples1 no promete una llamada ni hard monetary cap.

## Canal/implementación futura, solo si se aprueba

SOARPLUS_API_URL de servidor/origen permitido, path fijo /user/me, sin URL/headers/proxy de state. Canal protegido aprobado/verificado: HTTPS con verificación o protección equivalente explícita; default HTTP interno del helper NO demuestra protección de despliegue, hoy no verificado. Sin redirects, sin trust_env/.netrc, bounded response/timeouts/cancel/close, una petición sin fallback/retry tras denegación. Si no se cumple configuración, no enviar credencial.

httpx ya usado/disponible por metadata0.28.1; declarar dependencia directa adecuada en pyproject del agente si se importa aquí, sin SDK nuevo/instalaciones/build hooks. Toda lógica nueva vive en host; endpoint existente puede hacer JWKS I/O o sync interno user_id (GET no prueba cero efectos). Ningún test vivo autorizado por aceptar el diseño.

Pruebas futuras offline: mock backend fijo/credencial y una petición; invalid/timeout/oversize/noTLS/redirect/fake claims→cero fuente/jueces; matriz run+read DEL MISMO P, no quality.view como read_all; destino superseded y owner ambiguo; dos operaciones aisladas; canaries de secretos ausentes; snapshot/deadline/close; usage sigue B una vez sin afirmar billing P. Un fake no certifica configuración o binding original real.

## Decisión solicitada

¿Se acepta actuar con el principal de esa credencial autenticada, con los límites anteriores, SIN afirmar que sea caller original/owner de TaskB? Si no, mantener ejecución real bloqueada: se puede considerar por separado solo núcleo/tests offline bajo asignación acotada, o esperar un vínculo de identidad adecuado aprobado. No reabrir API/runner ni reducir requisitos de seguridad de forma implícita.

La decisión de esta opción no es por sí sola Gate3/tasks/delivery. De aceptarse, enmendar FR-N02/C07/tareas/gates Agentics-only e incluir la política concreta antes de asignar. targets.json ya autorizado, aún intacto; CR013 pausado.
