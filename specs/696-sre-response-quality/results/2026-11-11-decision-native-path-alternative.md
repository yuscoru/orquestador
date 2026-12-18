# Decisión 2026-11-11 (revisada) — camino sintético principal; nativo: fallback de HEAD

Hechos verificados (log_eval.py HEAD f42d5f1):
- Camino principal: proyección de la Task (sintético). log_eval.py:264.
- Fallback nativo: si `projection.complete` es falso y `recover_native` es True, `recover_native_task`
  lee eventos ADK de Mongo (log_eval.py:268-295). Activo hoy por defecto.
- Refactor nativo del stash (5dab7ec / stash@{0}): reimplementación completa, NO en producción.
  Se conserva como referencia; no es necesario para decidir.

Decisión provisional (usuario, 2026-11-11, revisada tras aclarar):
- El camino sintético es el principal ahora.
- No se elimina el fallback nativo de HEAD todavía: quitarlo cambia qué ejecuciones se evalúan
  (las incompletas pasarían a excluirse).
- Pendiente: medir cuántas ejecuciones usan el fallback. Solo si son casi ninguna, se elimina.
- Pendiente: decidir si el nativo es alternativa seleccionable o solo fallback.

## Cierre (usuario, 2026-11-11)
- Se mantiene el fallback nativo de HEAD tal cual. No se mide su uso por ahora (punto 2 descartado).
- No se borra nada del stash.
- Pendiente abierto: decisión sobre FR-028 (`allowed_tool_args`, eliminado en S2).
