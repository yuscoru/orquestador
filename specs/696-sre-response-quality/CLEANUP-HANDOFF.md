# Continuidad — limpieza del evaluador API, US696

Actualizado: 2026-10-27, tras el commit del lote I. **Limpieza A–I terminada.** Leer este documento primero al abrir una nueva sesión de equipo.
Es estado de coordinación; no sustituye el checkpoint de implementación de Agentics
(`/root/soarplus-agentics/specs/696-sre-response-quality/IMPLEMENTATION-CHECKPOINT.md`, §129–§136).

## Objetivo y límite

Conservar únicamente lo necesario para evaluar vía API/A2A y retirar las herramientas manuales y de
compatibilidad que el usuario ha decidido abandonar. No borrar por ausencia en una sola traza.
Se mantienen: delta e histórico vía API (`eval_historical_validation`), todos los targets/perfiles,
evidencia/procedencia/recuperación nativa, errores, cancelación/concurrencia, privacidad, schema v4,
legacy-read requerido, índices canónicos y contabilidad `adk_events`.
Cambios de juez/modelo/rúbricas/quorum y correcciones funcionales van aparte.

## Estado actual (verificado 2026-10-27)

- Rama común `feature/696-sre-response-quality`.
- **Lotes A–I aplicados y commiteados localmente. Ninguno tiene push. La limpieza está terminada.**
- Suite offline retenida: **326/326** (desde 476 al inicio). Ficheros .py fuera de tests: **23** (desde 39).
  Fixtures de tests: 5 (desde 17).
- SystemDev reiniciado en modo estándar el 2026-10-27: **PID 192219**, puerto 8080,
  `dev_pod.py --serve --api-authorization-verified`, sin wrapper de traza. Arrancó con el código de
  HEAD `3837949`; `log_eval`, `native_evidence` y `tools_sre_quality` se cargan de forma perezosa en la
  primera evaluación y tomarán el código del árbol en ese momento. Quality API PID 49358 (8000) y
  frontend PID 47888 (3000) sin tocar. Verificar siempre antes de actuar.
- Árbol de Agentics: contiene cambios generales y ficheros sin seguimiento ajenos, incluidas rutas de
  secretos (`.env`). Nunca `add -A`, `reset`, `clean` ni `checkout`. Commit solo por pathspec explícito.

### Commits

| Repo | Commit | Contenido |
|---|---|---|
| Agentics | `3858b40` | CR-005 catálogo de targets (anterior a la limpieza) |
| Agentics | `8a32d1b` | Lotes A/B/C (CR-006) |
| Agentics | `d24f6f8` | Lote D (CR-007) |
| Agentics | `3837949` | Lote H (CR-008 + enmienda 1) |
| Agentics | `60548de` | Lote E (CR-009) |
| Agentics | `d84a547` | Lote F (CR-010) |
| Agentics | `8b6efd7` | Lote G (CR-011) |
| Agentics | `0a01b33` | Lote I (CR-012), HEAD actual |
| Orquestación | `e810da0`, `f0b563d`, `219099e`, `afbefc8`, `442c4a7`, `390b64a` y el commit de cierre del lote I | Handoff, CR-007 a CR-012, resultados |

Push pendiente en ambos repositorios. En este equipo, `git fetch` contra Azure DevOps falla por
autenticación; el estado del remoto de Agentics no se ha podido confirmar en vivo.

## Trabajo terminado

| Lote | CR / tarea | Retirada | Tests | Resultado |
|---|---|---|---|---|
| A | CR-006 / T108 | ranking y reporte manual | 476→457 | results/2026-10-26-agentics-52-cleanup-batch-a.md |
| B | CR-006 / T109 | lector manual `track_eval` | 457→455 | results/2026-10-26-agentics-55-cleanup-batch-b.md |
| C | CR-006 / T110 | piloto S3/OOXML e inspector | 455→443 | results/2026-10-26-agentics-58-cleanup-batch-c.md |
| D | CR-007 / T111 | auditoría manual `e2e_evidence_audit` | 443→443 | results/2026-10-27-agentics-62-batch-d-done.md |
| H | CR-008 / T112 | gate, `sre_eval/fingerprint`, `reexecution_reference`, `last_window_end`, `assert_disjoint`, `significant_change` | 443→400 | changes/CR-008.md (incl. enmienda 1) |
| E | CR-009 / T113 | `historical_recovery` (con `_author` copiado a `native_evidence`), `session_context`, `rescore_eval`, `target_fingerprint` | 400→358 | results/2026-10-27-agentics-68-batch-e-done.md |
| F | CR-010 / T114 | CLI local `launch_eval` | 358→336 | results/2026-10-27-agentics-71-batch-f-done.md |
| G | CR-011 / T115 | CLI `validate_dimension_controls` con juez y 12 fixtures huérfanas | 336→335 | results/2026-10-27-agentics-74-batch-g-done.md |
| I | CR-012 / T116 | `__init__.py` raíz, símbolos e imports sin uso, extractor antiguo y `distinct_measured_cases`; docs del gate etiquetadas | 335→326 | results/2026-10-27-agentics-77-batch-i-done.md |

### Decisiones de producto registradas

- **Spec de Agentics enmendado** (no el de orquestación, cuya numeración es distinta):
  retirados FR-007/008/008b/009, FR-014/015/016a, US2, US4 y SC-003/004 (CR-008); FR-028d (CR-009);
  última frase de FR-028f sobre validación empírica con juez real (CR-011). Se mantienen FR-010/011/012.
- **Tareas cerradas como retiradas** (no completadas): T107, T063 y T096 (CR-009).
  T037 y T047 anotadas como históricas (CR-010); T047 sigue abierta por el transporte del Job.
  T066 anotada (CR-008). T100 sigue abierta, sin reutilizar gate, `is_comparable` ni `significant_change`.
- Ya no son capacidades soportadas: comparación y gate de promoción, re-puntuación por IDs,
  recuperación manual de huérfanos, lectura de contexto de sesión, CLI local de evaluación y
  dry-run por CLI, y validación empírica del juez con controles sintéticos.

### Huecos conocidos (aceptados)

- La rama dry-run de `agents/system-agent/tools_sre_quality.py` no tiene llamador de producción
  (solo tests); la API no puede alcanzarla. Retirarla sería otro CR y exigiría reinicio coordinado.
- La rama `task_ids` de `log_eval.extract_window` se conserva con comentario, sin llamador y sin test
  directo.
- Los scripts históricos `t053`, `t057`, `t061-t062` y `t077` ya no son ejecutables; quedan como
  evidencia.

## Pendiente

### Limpieza

Ningún lote pendiente. Una reorganización estructural (partir `log_eval.py`, renombrar
`extract_evalset_from_mongo.py`, paquetizar) se descartó en CR-012 por riesgo; sería un CR nuevo.
`sre_eval/writer.py` conserva las factorías `from_mongo_uri`/`from_task_store` por decisión del usuario.

### Fuera de la limpieza

- Push de Agentics y orquestación (sin autorizar; autenticación de Azure DevOps rota en este equipo).
- Cambios de Pi sin commit en orquestación: `pi/launch.sh`, `pi/team.sh`, `pi/themes/`
  (modo TUI `regular`, tema sin fondos, barra de tmux desactivada).
- Cierre de US 696: tareas abiertas de Agentics (T042, T043, T047, T081, T100), evidencia de
  navegador de Frontend para CR-004, estado real en ADO.

## Método para cada lote

1. Worker Agentics en modo ANALYZE: rutas exactas, importadores (incluida carga dinámica), CLI,
   tests, docs, infra, requisitos afectados y cobertura que conservar.
2. CR con el delta exacto y decisiones de producto; nuevo ID de tarea asignado por el admiral;
   aprobación del usuario registrada en el CR y en `tasks.md` antes de asignar.
3. ASSIGN: línea base offline antes de editar; red, DB y juez bloqueados; alcance exacto;
   sin commit, instalaciones, evaluaciones ni reinicios implícitos.
4. DONE revisado contra evidencia: conteos, nodos exactos, rutas, árbol. No borrar tests para ocultar
   regresiones ni añadir skip/xfail. Si la línea base falla o aparece un consumidor oculto, parar.
5. Commit solo con autorización separada y por pathspec explícito.

Entorno de tests offline: `/root/soarplus-agentics/agents/callagent-orchestrator/.venv`
(pytest 9.0.3, ADK 1.27.5). Harness con guardas: `/tmp/sre-cleanup-696-<id>` (efímero; revisar antes
de reutilizar). No instalar dependencias ni lanzar pytest sin guardas.

## Evidencia de ejecución de referencia

`results/2026-10-26-runtime-cleanup-review.md`: censo de los 39 módulos originales y límites de una
sola traza. Evaluación histórica DOCX autorizada: task `d95741b0-1b9a-4178-b72f-b01998e76dcc`,
run `b8bc5c118c014ed38fe6cdb0a0fc161a`, n=1, ambas métricas 1.0, `accounting.path=adk_events`,
5 llamadas, 68.272 tokens. No deducir código muerto de ramas no observadas.

## Cómo retomar en otra sesión de equipo

Solo con una petición explícita del usuario y los workers en idle:
`/root/soarplus-dev-orchestration/pi/team.sh session new <etiqueta-nueva>`. La etiqueta `696-cleanup`
ya existe. No usar `/new` individual ni `--force` sin permiso.

Mensaje de arranque recomendado:
> Retomamos la limpieza US696. Lee specs/696-sre-response-quality/CLEANUP-HANDOFF.md y
> WORKFLOW-STATE.md. Lotes A–I commiteados en Agentics (HEAD 0a01b33), sin push. Verifica Git y
> runtime; no borrados, evaluaciones ni reinicios sin aprobación.
