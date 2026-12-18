# Línea base legacy — evaluaciones ya guardadas (sin paso 0 nuevo)

Decisión del usuario 2026-11-11: no se repite la medición de línea base; se usan las evaluaciones
guardadas. Código legacy `f42d5f1` (HEAD de `soarplus-agentics`, feature/696). Fuentes: resultados
de Agentics 260 y 266/267 y readback admiral 266. Todo lo de abajo es **verified** salvo lo marcado.

## B1 — gast-agent, 2026-11-10 (n=1)

- Task fuente: `ba3e5010-236c-4291-a3b3-b6f4e7efb1d9` (agent dev-jcorujo-agent, completada 20:45:17Z)
- eval_run_id: `59801d0ae950441cbe1235ae675f2b20`, target `gast-agent`, profile `generic` 2.8.0, modo `offline_log`
- rubric_based_final_response_quality_v1 = 0.8; hallucinations_v1 = 0.9787234042553191
- Uso observado: 379 376 tokens (input+output). Coste monetario **NULL (desconocido, no 0)**
- checkpoint_committed = false (esperado en selección por task_ids)
- Limitación: n=1, no representativo.

## B2 — dev-alopezfranco-agent, 2026-11-11 (n=5)

- Task fuente: `b3e411a2-120c-4910-a0b0-5692e973d47d` (run `44ea35672e5e458b94bf095744d8e700`, profile generic 2.8, n=5)
- Cinco UUIDs de Task por muestra: ver `results/2026-11-11-agentics-266-global-and-five-samples.md`
- Global: Q = 0.88 (media de [0.8, 1, 0.8, 1, 0.8]); H = 0.813876669925057 (media de [0.4375, 0.9677, 0.9167, 0.9697, 0.7778])
- Umbrales generic: Q 0.7 / H 0.8 (solo observación; el veredicto no es decisión de negocio)
- judge_policy 1.12.0 en H; **Q sin versión de política persistida** (no se puede probar el prompt histórico de Q)
- Cada caso Q tiene justificación por caso (25/25 disponibles, 156–484 caracteres)
- Coste: no establecido.

## Reglas para comparar (propuesta, pendiente de aprobación)

- Exacto: número de invocaciones, pares de tools completos, final igual al publicado, sin fallos.
- Puntuación: el juez es LLM y no determinista. Sin repetición, una diferencia pequeña no se atribuye
  al cambio de código. Banda propuesta: pendiente de decidir con el usuario.
- Uso/tokens: orden de magnitud, con coste siempre marcado como desconocido salvo que se mida.
