# Exact received design proposal — ASK696-agentics-231

```text
[ANSWER id=696-agentics-231]
mode: ANALYZE / PROPOSAL ONLY

**Propuesta coherente:** tres formas de selección/intent, UN motor; delta público real por targets tipados+N, resolución de ventanas enteramente servidor; candidatos metadata acotados, orden aleatorio reproducible y búsqueda de N elegibles; payloads evaluados/liberados en streaming. Para cursor mantener de momento la regla estricta: ninguna ventana con evidencia incompleta/error/candidatos sin clasificar se declara completa. Eso obliga a terminar la clasificación acotada del delta aunque ya se haya encontrado N; histórico puede parar al encontrar N porque no confirma cursor. Decisiones reales de bootstrap/exclusiones/concurrencia explicitadas abajo, no elegidas por implementación.

Proveniencia: HEAD Agentics f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e, feature/696-sre-response-quality; misma entrega UNCOMMITTED15mods/83deletions/11new + dirty/untracked previos. Actual worktree228 y git show HEAD de código retirado como evidencia HISTÓRICA, no motor restaurado. ISS019/020 y report230/dirección usuario leídos. Sin cambios/tests/imports/env/DB/red/proveedores/paquetes/servicios/branch/commit;122PASS previo no aceptación ni nueva prueba.

## 1. Wire mínimo y camino REAL del comando [D]

Conservar API genérica/invoke/poll y query requerida; NO CLI ni endpoint nuevo.

**Delta nuevo (propuesto para gate):**
{"command":"sre_quality_eval","query":"Evaluar delta",
 "eval_targets":[{"target_type":"agent","target":"alpha-agent"}],"sample":5}

Targets tipados + `sample` explícito, SIN historical_window/task_ids = intención de negocio target_delta. No boolean monitoring, actor/scope/permission/config del caller. N entero>=0, sin default. trigger sigue solo etiqueta; scheduled por sí solo no selecciona nada. Aprobar nombre/ubicación de `sample` como delta C07; no afirmar campo nuevo ya implementado.

**Histórico actual:** typed eval_targets + historical_window={from,to,sample}; no sample duplicado top-level, nunca cursor independientemente trigger.
**IDs actual:** task_ids, sin target/window/sample; exact set efectivo deduplicado, sin búsqueda de sustitutos/remuestreo, nunca cursor. Fallos de fuente son errores de ESAS fuentes explícitas.

Camino que debe existir en código: run_sre_quality_eval→normalización de intención→canonicalización/alias set/subject→SI target_delta, lector de marker+resolver ventanas servidor→misma función evaluadora de ventana concreta usada por histórico→SDK/estadística/v4/writer. Intent clasificado dentro de provider, no inyección del dataclass privado ni helper aislado. Todos los contextos/ventanas efectivos y commit eligibility los produce servidor. El run boundary aprobado permite esta operación interna; no se usa state como autoridad ni se reabre ISS017.

## 2. Ventanas/cutoff/bootstrap y markers [V→D]

**Fuente bootstrap REAL, no inferida del nuevo helper:** en HEAD comprometido `tools/.../extraction/history.py23–40`, since=previous OR cutoff-7days en37, cutoff UTC consciente y rechazo since>=end. `command/runner.py132–136` lo invocaba de verdad en modo delta;319 congelaba UN cutoff antes del loop. Mínimo fallback EVAL_MIN_SAMPLE1 en137. Es evidencia de anterior regla global7d, NO de valor desplegado ni prueba de que todo marker legacy sea compatible.

Propuesto:
- Congelar cutoff UTC una vez por operación, sin to del caller en delta. TargetA/TargetB pueden tener previous.to distintos; cada uno resuelve `(su_corte,cutoff]`. No from/to común inventado ni promedio entre sujetos.
- Query moderno EXACTO por schema4/offline_log/target_type/canonical target/server SERVICE_SCOPE/version/identity y checkpoint_committed=True; sort window.to desc. Validar límites y selection-kind compatible. No tomar “último de cualquier scope” y luego equivocadamente bloquear/usar ese row.
- Si NO marker moderno, inspección legacy acotada por identidad tipada/aliases. No heredar solo porque target string coincide o un argumento legacy_compatible=True. Exigir protocolo reconocido, tipo/identidad/UTC/status.timestamp, ausencia de historical/directed validation, marcador confirmado, sin source/judge incompletos; además prueba de cobertura del scope/aliases. Antiguo query solo target no distingue tipo/scope; R3 amplía aliases que antes pudieron omitirse. Si no puede probarse cobertura, **legacy_checkpoint_unverified**, no reset7d ni corte elegido por el caller. Puede comprobarse metadata mínima/exists de aliases omitidos en el intervalo legacy, dentro del presupuesto; si prueba no cabe/no es concluyente, bloquear ese target.
- Bootstrap7d SOLO cuando realmente no hay marker/historia de handoff conflictiva. Ese valor es una propuesta de PRESERVACIÓN basada en37, debe aprobarse visible para nuevo scope. Si hay intentos fallidos previos, no mover start en silencio: propuesta más segura es anclar/reusar el primer bootstrap.from de un intento nativo válido scope-exacto, persistido como resultado operativo v4 sin métricas/markerFalse antes del trabajo (mismo eval_run_id luego se completa). No store/v5/perfil ficticio; predicado numérico actual lo excluye de series. Esta persistencia temprana y su coordinación requieren gate, no asumirlos ya contratados. Si se prefiere el viejo bootstrap móvil cutoff-7d hasta primer éxito, aceptar EXPLÍCITAMENTE que un retry más tarde cambia el comienzo; no llamarlo “misma ventana reintentada”.

## 3. N CON evidencia suficiente, bounded y reproducible [D]

**Elegibilidad ≠ calidad:** completed/effective-ID/subject compatible; raíz suficientemente atribuible; multipart/pairs originales íntegros; proyección segura; budget/snapshot/conversión válidos. NO exige AppDetails, passing rubric/hallu ni respuesta larga/no-apología. Mal score0 legítimo no se sustituye. Judge NOT_EVALUATED no convierte la fuente en inelegible para buscar otra que pase.

Secuencia:
1. Enumerar metadata mínima (IDs, subject/lineage/time/alias/disambiguación), NO historia/cuerpos nativos completos. Resolver effective IDs, dedupe y homónimos/alias ambiguity antes de muestrear. Overflow antes de jueces para ese target. Source body/capture se pide solo al comprobar candidato.
2. Orden estable por ID efectivo + permutación reproducible con semilla servidor y clave scope/tipo/target/window. Visitar en ese orden, validar fuente, aceptar hasta N ELEGIBLES. Esto obtiene primerosN de una permutación aleatoria de elegibles, no “N primeros con reemplazo porque fallaron juez” ni últimasN.
3. Por cada elegible aceptada, mismo conversor/SDK/adapter; como máximo5 casos activos y1comprobación de fuente en vuelo. Retener actuals solo hasta terminar sus métricas; guardar CaseScore/diagnóstico seguro, liberar payload. No lista de scan×targets actuals.
4. Histórico N>0 puede parar trasN; `eligible_total=null/desconocido` si no inspeccionó todo. Delta necesita regla de completitud del§4. sample0 recorre TODAS las candidatas dentro de caps, no equivale a infinito.

**Budgets concretos para gate:** reutilizar S=EVAL_SCAN(default300) como cap por-target Y proponer B_global=S para candidatas/comprobaciones de fuente totales de operación (cambio explícito frente scan×targets actual). Targets≤S como ya valida host, refs canonicalizados deduplicados. Más grupos no multiplican B; presupuesto agotado marca targets no procesados/incompletos, no “población sin evidencia”. Máximo1 intento de elegibilidad por ID efectivo;2lecturas nativas índice/full más Tasks metadata por intento, sin retry ilimitado; deadlines I/O existentes. Procesar targets en orden determinista, liberar payloads entre grupos; source/payload accepted limit400k actual serialized view/event cap actual. Una fuente demasiado grande se excluye ENTERA, no se trunca. El límite400k actual se aplica DESPUÉS de fetch: no presentarlo como límite de bytes inicialmente recibidos; guard de tamaño previo/lectura raw acotada necesitará comprobar soporte del driver/DocumentDB antes de prometerlo, no inventar operador servidor no verificado.

**Contadores explícitos:** requested_N; metadata_candidates/scanned; unique_effective; evidence_checked; eligible_observed; selected; excluded_by_reason; uninspected; scored_by_metric; eligible_total_known. Solo si checked==population_complete puede decir eligible_total=observed. N encontrado no demuestra total elegible. Source eligibility exclusions de candidatos NO seleccionados son counters/disposiciones, NO fake selected-source error_targets.

**Shortfall:** si se agotó población COMPLETA y E<N, evaluar E (sin duplicados/0), declarar requested_sample_met=False/shortfall=N-E/eligible_total=E. Mínimo global conserva su significado separado: E<min→low_sample; E>=min puede measured + shortfall explícito, no fingir llegóN. E0 con candidatas inelegibles→no_eligible/evidence_insufficient, NO no_activity. Overflow/budget/I/O dejando no inspeccionados→selection_incomplete/unknown total, no conclusión “solo existenE”.

## 4. Gate CRÍTICO: completitud y avance [D, no relajación implícita]

**Base recomendada compatible con texto estricto FR-N09:**
- Hist/IDs: nunca cursor.
- Delta: al hallar N no seguir guardando actuals ni juzgar más, pero continuar la **clasificación de elegibilidad** de restantes candidatas acotadas (payload temporal descartado). Así puede certificar checked==C, sin scan×targets RAM. N limita jueces, no necesariamente todas las lecturas necesarias para certificar ventana.
- Eligible no elegida por muestreo es disposición intencional, no error: no hace falta juzgar TODAS para avanzar. Debe conocerse que pertenece al universo elegible del que se tomó muestra.
- Mantener NO COMMIT ante source missing/ambiguous/incomplete, snapshot inestable, I/O/validación operacional, resto sin clasificar, overflow, juez NOT_EVALUATED/cobertura incompleta/error/cancel antes de persistencia. N elegibles y bien puntuadas NO anulan esos problemas de la ventana.
- C0 con población metadata comprobada y target real: no_activity/failed-only no_eligible según conteos, sin0; posibilidad de avanzar ventana vacía legítima y muestra E<N pero TODOS losC elegibles/evaluados completos conserva comportamiento histórico (antiguo runner192 no condicionaba al mínimo). Confirmarlo como política, no convertir min/N en gate de calidad.

Esto puede dejar delta retenido indefinidamente por captures históricas ausentes; es el coste REAL de regla estricta. **Si el usuario quiere avanzar pese a exclusiones de evidencia**, tiene que aprobar una enmienda precisa: qué exclusiones terminales cuentan como procesamiento completado, contadores/disposiciones durables, motivo de marker/versión. Nunca clasificar un fallo I/O o ambigüedad no resuelta como “terminal y completo” solo para progresar. Alternativa parar al encontrarN con resto desconocido implica NO confirmar cursor; no presentarla como delta plenamente procesado. No decido la relajación desde esta respuesta.

**Independencia:** cálculo can_commit por TARGET, no `not errors` global. Otro target fallido no invalida el completo/ack de éste; partial JSON conserva ambos. Tracking failure latched es excepción global: no más jobs/commits aún no iniciados, ya ACKs no se deshacen/falsifican.

## 5. Persistencia/log/cancel/concurrencia — verdad, no atomicidad fingida

- Resultado y marker en misma escritura v4 como ahora: decisión markerTrue SOLO tras condiciones de completitud y tracking saludable, durable pre-persistence event, sin cancel previo. Esperar ACK writer; solo entonces persisted/checkpoint_committed True. Error/log failure DESPUÉS del ACK devuelve error operativo pero conserva flagsTrue del marker guardado; C08 no dice que flush final deshaga DB. No segunda escritura de scores solo por timing.
- Cancel/error ANTES de write→no marker. Cancel en write en vuelo puede dejar resultado DB incierto: False significa no confirmado, no probar que servidor no guardó; relectura posterior es autoridad. Prometer “todo cancel siempre impide cualquier commit” exigiría otro protocolo/atomicidad, no está en runtime actual.
- Queries latest por window.to, no evaluación.timestamp: completado viejo tardío no retrocede corte. No confundir “marker fila guardado” con avance exclusivo de cursor global.
- **No lease distribuido existente**: old README exigía serializar ventanas; current model/writer replace_one por eval_run_id no CAS de estado entre distintos runs. Propuesta mínima lock/rechazo in-process por(scope,type,target) y pre/post-check del marker; esto NO garantiza exclusión entre réplicas. Para bootstrap anclado y deltas sin solapamiento, gate debe elegir: aceptar precondición operativa de un writer serializado por sujeto (no verificada/deploy aquí), O autorizar coordinación lease/CAS explícita en almacenamiento existente. No meter nuevo control-document/servicio/colección o fingir CAS en dos docs por esta vía. Max-to evita rewind, no prueba ausencia de doble trabajo/coste. Es una elección real de seguridad operacional, no reabrir autenticación ISS017.

## 6. ISS020 / contrato API actual y fixes locales

Mínimo fail-closed: no inferir “cada user en Task.history es raíz propia”. Rechazar historia/reutilización multi-user o matches repetidos/ambiguos sin vínculo suficiente; no elegir[0]/último ni agrupar session/child Tasks. Normal fuente one-root +multipart funcional (formas216/217) continúa; origen de usuario no se autentica nuevo. Si de verdad se demuestran varias raíces propias, no descartarlas para forzar DTO: fuera del mapeo normal no soportado debe ser unavailable explícito, sin round/revote. Tests SDK multi-invocation pueden quedar a nivel adapter con precondición de atribución, NO como evidencia de ownership/fuente real.

API/Quality queda lo que admite hoy: métricas/rates float donde ya permite; case rubric0/1 sin expansión ni redondeo. Con fuente ordinaria1raíz/current config binary rubric no se necesita la mezcla sintética. R1(slot juez), R3(alias-set), R6(logger containment estándar sin SDK/parser patch), R7(flag de rationale por unidades reales no boilerplate) siguen fixes mínimos locales, no rediseñados aquí.

## 7. Regresiones propuestas / orden (ninguna ejecutada)

1. Gate C07/mode/bootstrap/budgets/exclusiones/coordinación; luego cambios pequeños en host/helper, sin motor paralelo.
2. Actual comando delta→dos previos distintos/type collision/scope exacto→cutoff común→misma native pipeline→ACK→siguiente corte; bootstrap7d, retry bootstrap fijo vs móvil elegido, legacy verificado/ambiguo sin reset.
3. Neligible determinista con candidatos descartados ANTES de completarN, bad quality0 cuenta elegible; sin body retenido/SDKjobs para no seleccionados; totals unknown vs exhausted; sample0/shortfall/min/overflow/globalbudget/alias/homonyms.
4. Tabla de cursor: unsampled eligible clasificado vs ineligible vs uninspected vs I/O vs juezNone vs cancel/write/log fail, vacío legítimo y E<N; targetA éxito/Berror; latest-max-to y concurrencia/precondición/fencing si se aprueba.
5. Cross-Task shared-session multi-user/repeated-input/remote-child no join, normal multipart1root, no source-quality0; actual usage/latch/flags unaffected; current API projection contract retained.

Propuesta para delta gate, NO edición/implementación/aceptación228. Los puntos de bootstrap, exclusiones y concurrencia no se pueden resolver ocultamente en un helper. Nada de API/CLI/Quality/runner/new auth/defaultALL/deploy/paquetes o datos reales ejecutado.
```
