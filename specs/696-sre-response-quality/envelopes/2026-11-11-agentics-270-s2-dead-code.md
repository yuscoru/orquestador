# ASSIGN 696-agentics-270 — S2: eliminar código inalcanzable del legacy (offline)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics
branch: feature/696-sre-response-quality (HEAD base f42d5f1)
artifacts: /root/soarplus-dev-orchestration/specs/696-sre-response-quality
basis: ANSWER 696-agentics-269 (mapa de alcance, sección 3 y 4)
delivery: {update_ado: false, commit: true, push: false, create_pr: false, deploy: false}
ado_task: null

## Objetivo

Quitar código del paquete `tools/sre-response-quality` que ningún camino de ejecución alcanza
(ver lista). Sin cambio de comportamiento. Es el primer paso de la reducción del legacy; el
refactor posterior se hará sobre `command/log_eval.py`.

## Alcance permitido

Solo lo que figura en la lista de 269 §3, con prueba de no-referencia:

1. `check_eval_runtime.py` (eliminar).
2. `sre_eval/agent_eval_result.py` y sus re-exports muertos en `sre_eval/__init__.py`.
3. `persistence/writer.py`: `from_mongo_uri`, `from_task_store`, `get`, `is_legacy_v3`, `v4_only`.
4. `extraction/mongo.py`: `allowed_tool_args` y `TOOL_ARG_ALLOWLIST`, con su re-export en `extraction/__init__.py`.
5. `command/runner.py`: parámetro `fingerprint_fn` (sin efecto), dry-run histórico de `validate_historical_window` (rama alcanzable solo desde tests).
6. `command/log_eval.py`: parámetro `native_sessions` (solo tests); flag `recover_native` (siempre True); rama `time_field="metadata.start_timestamp"` (producción usa `status.timestamp`).
7. `eval_profiles/rubric_fragments/` (si ninguna referencia la usa).
8. Líneas muertas adicionales dentro de la parte alcanzable: solo si las identificas con archivo y línea y pruebas no-referencia.

## Fuera de alcance (no tocar)

- Campos de perfil (`pass_criteria`, `tool_trajectory_match_type`, `rubrics`, `Metric.phase`,
  `judge_model.online`, `enforced_thresholds`) y valores osint/action de `ProfileName`: los
  ficheros JSON de perfil aún los contienen. Si su eliminación cambia la validación, NO la hagas:
  repórtala como BLOCKED en la lista.
- `eval_fn` y los fixtures de tests que lo usan: solo se elimina si el test también se elimina
  o se adapta sin cambiar qué prueba.
- `targets.json`: modificado y propiedad del usuario. No lo toques ni lo incluyas en el commit.
- Política de juez, proyección de evidencia, persistencia, observabilidad y perfiles activos.

## Reglas

- Por cada elemento eliminado: búsqueda de referencias en todo el repo (incluidos
  `agents/system-agent` y tests) con el comando y el resultado.
- Antes de cambiar nada: ejecuta la suite offline del paquete y de `agents/system-agent/tests`
  y guarda el resumen exacto (comando, pasados, fallidos, omitidos). Tras el cambio, repite.
  Los fallos ya existentes no se corrigen; se listan como pre-existentes.
- Los tests que solo cubren código eliminado se eliminan con él. Si un test cubre código
  alcanzable, no se elimina; se reporta.
- Sin reinicio de SystemDevAgent, sin llamadas a modelos ni jueces, sin consultas a DB, sin
  lectura de `.env`, secretos o variables de proceso.
- Commit local solo con las rutas tocadas (`git add <rutas>`, nunca `git add -A`). Mensaje:
  `refactor(sre): remove unreachable legacy code (S2)` y `Refs: #696`. Sin push.
- Árbol sucio ajeno: no se revierte, no se limpia ni se incluye.

## Entregable (DONE)

- Hash del commit local y lista de ficheros tocados.
- Por fichero: líneas antes y después, y elemento eliminado.
- Búsquedas de no-referencia con resultado.
- Resumen de tests antes y después, con los fallos pre-existentes separados.
- Lista BLOCKED de lo que no se tocó y por qué.
- Líneas totales eliminadas en `tools/sre-response-quality`.
