# Continuidad — limpieza del evaluador API, US696

Actualizado:2026-10-26, tras commit de recuperación de Agentics. Leer este documento primero al abrir nueva sesión de equipo.
Es estado de coordinación, no reemplaza el checkpoint de implementación de Agentics.

## Objetivo y límite

Usuario quiere conservar únicamente lo necesario para evaluación vía API/A2A y retirar herramientas
manuales/compatibilidad que decida abandonar. No borrar por ausencia en una sola traza. Mantener
delta e histórico, todos los targets/perfiles admitidos, evidencia/provenance/recuperación, errores,
cancelación/concurrencia, privacidad, schema v4/legacyread requerido, índices y contabilidad adk_events.
Cambios de juez/modelo/rúbricas/quorum y fixes funcionales van aparte.

## Estado recuperable y autorizaciones

- Branch común feature/696-sre-response-quality.
- Agentics A/B/C commit **8a32d1b1b90fd978cadb3e16a02fc4bddac85982**, padre3858b4018949127d6a979bc2115c6b6be4756363.17rutasaprobadas,+490/-1296. Sin push. Verificado por admiral.
- Árbol completo tiene cambios generales/untracked ajenos, incluidas rutas de secretos. No add-A,
  reset/clean/checkout ni tocar otros cambios. No asumir que todo está commiteado.
- Usuario autorizó los commits acotados A/B/C de Agentics y coordinación/handoff. Orquestación se guarda en el commit que incorpora esta actualización; consultar git log, no inferir push.
- No hay permiso para D+, push/ADO/PR/merge/deploy, nuevas evaluaciones, rearmado o reinicios adicionales.
- Usuario canceló crear/cambiar sesión porque ya la tiene creada. No ejecutar team.sh session new/resume sin nueva petición. No /new individual. El commit no crea sesión ni altera procesos.

## Trabajo terminado: dónde comprobarlo

CR aprobado: changes/CR-006.md. Coordinación: WORKFLOW-STATE.md, tasksT108/T109/T110[x].
Fuente de implementación: Agentics specs/696-sre-response-quality/IMPLEMENTATION-CHECKPOINT.md
secciones129/130/131 y tasks locales, no duplicar ese checkpoint aquí.

| Lote | Retirada | Resultado coordinación |
|---|---|---|
| A/T108 | ranking/reporte manual y testhost exclusivo, percentiles compartidos preservados | results/2026-10-26-agentics-52-cleanup-batch-a.md |
| B/T109 | lector manual track_eval y2tests, productor intacto | results/2026-10-26-agentics-55-cleanup-batch-b.md |
| C/T110 | piloto manual S3/OOXML, inspector y12tests exclusivos | results/2026-10-26-agentics-58-cleanup-batch-c.md |

Última validación offline reportada/metadata confirmada:443/443tests,16construcciónDOCXintactos,
34.pyproductivos(de39iniciales),39testhosts.17rutasproductoacumuladas,490inserciones/1296borrados.
Son resultados previos, no garantía después de futuras modificaciones. No nuevo despliegue/eval
tras limpieza. Se preservó historia fechada, no se borraron evidencias.

## Próximos candidatos — NO APROBADOS

Orden sugerido. Letras/agrupación provisionales: pedir análisis exacto antes de cada delta gate;
no reutilizar A/B/C ni asignar taskIDs desde workers. Próximo global libre observado:T111.

### D — auditoría manual e2e_evidence_audit.py

Candidato pequeño siguiente. Inspeccionar test_e2e_evidence_audit.py y consumidores del harness
histórico specs/.../evidence/t077-e2e-validation.py. Antes de retirar host, trasladar cualquier
aserción única de correlación/privacidad FR022 a tests retenidos evidence_contract/catalog/native.
Mantener tests/fixtures/evidence-contract.json:compartida. Historia etiquetada no operativa, no borrada.
Pendiente análisis preciso de paths/tests/aceptación y aprobación. No suponer que todo test del
host sea exclusivo de una herramienta retirada.

### E — CLI historical_recovery y grupo manual session/rescore/fingerprint

NO borrar historical_recovery.py directamente: native_evidence.py importa su _author durante
recuperación runtime. Primero proponer mover la normalización exacta al módulo nativo y probar
mismo comportamiento; retirar solo recuperación manual de huérfanos/CLI si se aprueba.
Luego revisar grupo session_context.py,rescore_eval.py,target_fingerprint.py:dependencias mutuas,
wrapper Mongo y consumidores de scripts históricos. Testhosts asociados requieren comprobar
privacidad/semántica compartida antes de retirar. Cambia código runtime compartido: coordinación
explícita con proceso vivo y nueva autorización de parada/reinicio, no editar debajo de proceso caliente.
No quitar Fingerprint del modelo persistido ni validadores agent_eval_result.

### F — launch_eval.py y ramas Python-only de dry-run

Retira alternativa CLI de invocación, no entrada API. Migrar primero assertions API reales de
 test_cli_delta, test_historical_validation, test_historical_dry_run, test_eval_cli_ownership.
Mantener fecha/zona/sample inválidos, propiedad/conexión/cierre, cursor/readback y fallos.
Quitar rama Python-only historical_dry_run sería delta runtime separado; no confundir con
 eval_historical_validation vía API que sigue soportado. CLI dry-run llama al juez: no ejecutarlo
como smoke. Ni siquiera --help es garantía sin efectos al importar.

### G — validate_dimension_controls.py → soporte de tests

Retirar CLI opcional con juez, no controles aceptados. Mover comparador puro/constantes al soporte
 de tests si procede, conservar test_dimension_controls/test_construction_trace y fixtures ligadas
 aT107/FR028f. T107 sigue abierto; no cerrarlo ni borrar cobertura para hacer bajar conteo.
No nuevo LLM run implícito. Revisar17fixtures por consumidores dinámicos, no grep de nombres solo.

### H — comparabilidad/referencia y exports legacy

Gate explícito de alcance antes de retirar gate.py,sre_eval/fingerprint.py,reexecution_reference.py,
 funciones legacy last_window_end/assert_disjoint, significant_change y exports.
Spec/plan originales aún contienen obligaciones de comparación (FR007–012/014–016,US2/US4,
T066referencia/T100abierto). No es limpieza mecánica: reconciliar qué se retira y qué comparación
sigue pendiente; preservar schema/fingerprint/sourceRef/legacyread y invariantes monitoring.
Tests mixtos test_log_eval/test_target_history/test_local_package_independence requieren migración.

### I — cierre estructural opcional

Tras consumidores resueltos: root __init__.pyvacío,imports sinuso verificados,docs actuales,
utilidades comunes y separación log_eval. No podar perfiles/overrides/contratos/fixtures/migration
por no verse en DOCX. Paquetizar/mover módulos necesita compatibilidad/importtests y rollout aprobado.

## Método para cada lote

1. WorkerAgentics ANALYZE: paths exactos, importadores dinámicos/CLI/tests/docs/APIinfra, requisitos
   antes/después, consumidores compartidos y cobertura que conservar.
2. Ampliar CR006 solo para lote concreto, actualizar spec/plan/contracts/tasksglobales; nuevo taskID
   asignado aquí. Revisar consistencia con procedimiento disponible y registrar aprobación usuario.
3. ASSIGN al worker: baseline offline antes de editar, red/DB/realjudge bloqueados, alcance exacto,
   snapshot de cambios anteriores incluyendo solapamientos. Sin commit/install/eval/restart implícitos.
4. Tras ACK enviar continuación explícita: link_send acaba el turno; ACK por sí solo no ejecuta trabajo.
5. DONE revisado contra evidencia: testsretenidos, colecciónexacta,semántica,scope,dirty,y entrega separados.
   No borrar tests para ocultar regresiones; no nuevo skip/xfail. Baselinefallo→parar, reparar solo harness
   si es su defecto, no introducir fixproducto sin permiso.

## Evidencia de ejecución de referencia

results/2026-10-26-runtime-cleanup-review.md: censo39originales y límites de una traza.
Una sola evaluación histórica DOCX autorizada, taskd95741b0-1b9a-4178-b72f-b01998e76dcc,
runb8bc5c118c014ed38fe6cdb0a0fc161a, n1, ambas métricas1.0, persistencia verificada,
accountingadk_events5llamadas/68272tokens. No presupuestoPOSTremanente. No before-cursor snapshot
independiente; marker histórico excluido y checksruntime ejercitados. No deducir código muerto de
ramas no observadas; delta/recovery/errores/otros targets no cubiertos por ese ejemplo.

## Runtime / pruebas — verificar antes de actuar

A16:39UTC listeners observados: SystemDev72735:8080,QualityAPI49358:127.0.0.1:8000,
frontend47888:3000. Vivos no significa misma salud/config en una sesión futura.
SystemDev usa /tmp/sre-trace-696-46/trace_wrapper.py --serve --api-authorization-verified,
runtime /tmp/sre-system-dev-venv-696-41-clean, sample0(todos)/scan300/seed7/min1.
Una captura terminó, no rearmar automáticamente. /tmpesefímero; permisos para retirar wrapper/reiniciar
no concedidos después de46. No evalporGETcard. No confundir runnerbiblioteca con servicioextra.

Llamadas eval se hicieron contra API DEV remota, no Qualitylocal8000. Usuario confirmó versiónDEV
sin gate local; POST aceptado corrige inferencia previa sobre permisos. No simular grants ni usar
localviewer como identidadreal. Credenciales únicamente desde fuenteaprobada0600, jamás en documentos.
Qualitylocal usa usuarios sintéticos/F12; su runbook no es APIintegrada/granted.

Testsoffline existentes:/root/soarplus-agentics/agents/callagent-orchestrator/.venv (pytest9.0.3,
ADK1.27.5,Pydantic2.13.4,Motor3.7.1,LiteLLM1.82.6),distinto del live. Harnessseguro
/tmp/sre-cleanup-696-58 conserva guardas y reportes; variantes anteriores50/55. Revisar script y
selecciones antes de reusar: hosts CLI borrados no pueden seguir en targeted. Loader debe delegar
lectura de recursos locales; red/Mongo/proveedorreal bloqueados,envsinsecretos/subprocesosheredan,
no bytecode/cache/pluginautoload. No instalar dependencias ni lanzar pytestdesprotegido por defecto.

## Cómo retomar en otra sesión de equipo

Solo con una futura petición explícita del usuario y workers idle, desde orquestación (no ejecutar ahora, petición anterior cancelada):
`/root/soarplus-dev-orchestration/pi/team.sh session new 696-cleanup`
(o etiqueta elegida no existente). No /new individual. El comando cambia conversaciones de todo
el equipo, no recrea serviciosdeproducto ni borraGit. No usar--force sin permiso.

Mensaje de arranque recomendado:
> Retomamos limpieza US696. Lee specs/696-sre-response-quality/CLEANUP-HANDOFF.md,
> WORKFLOW-STATE.md y changes/CR-006.md. A/B/C en commitAgentics8a32d1b, sin push;
> verificaGit/runtime y propone análisis del candidatoD, sin borrados/evals/restarts todavía.

Commits acotados autorizados y recuperaciónAgentics completada; este fichero y evidencias se incluyen en commitdeorquestación. Resultado Agentics:results/2026-10-26-agentics-60-cleanup-commit.md. No push ni cambio de sesión realizados por esta recuperación.
