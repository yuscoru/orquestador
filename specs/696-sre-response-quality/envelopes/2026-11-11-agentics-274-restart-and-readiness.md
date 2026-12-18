# ASSIGN 696-agentics-274 — Reinicio controlado de SystemDevAgent 8080 con HEAD refactorizado + readiness

mode: IMPLEMENT (operación de servicio en tu propio repo y tu propio proceso)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics
HEAD a cargar: 5777595 (local). Commits S2 f695dea, S3a 59641fb, S3b 8bf6de3, S4 5777595.
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Sin commits en esta asignación. Sin evaluaciones: se lanzan después, por el usuario.

## Motivo

Los commits S2-S4 cambian código de ejecución (log_eval, runner, adk_scoring, agent.py). Hasta ahora solo
hay tests offline. Hay que comprobar que SystemDevAgent arranca y carga el código nuevo.

## Permiso (obligatorio antes de parar nada)

Antes de parar el proceso, pregunta al usuario en TU sesión y espera su confirmación explícita. No
asumas el permiso de esta asignación. Mismo procedimiento que en 256 y 263.

## Pasos

1. Preflight, sin cambios:
   - HEAD = 5777595 en feature/696-sre-response-quality; índice sin cambios staged.
   - PID actual de 8080 (esperado 2133570), start y cwd. Confirma que es SystemDevAgent.
   - Estado de `tools/sre-response-quality/targets.json` (modificado, propiedad del usuario): registra su hash y no lo modifiques.
   - Venv `/tmp/sre-system-dev-venv` y script `specs/696-sre-response-quality/integration-pilot/dev_pod.py`
     (ruta exacta según RUNBOOK-local-systemdev-api-frontend.md). Clave: la fuente aprobada en el runbook, en memoria, sin imprimirla ni copiarla.
   - Que los imports nuevos cargan: `python -c` con el venv importando `agents/system-agent/tools_sre_quality`,
     `sre_quality.command.log_eval` y `agent` sin errores (sin ejecutar nada más).
2. Pedir permiso al usuario en tu sesión (ver arriba). Si no lo da, BLOCKED.
3. Parada ordenada de SOLO el PID de 8080. No tocar 3000 (frontend) ni 8000 (monitoring API).
4. Arranque con el mismo comando y configuración del runbook (sin cambiar flags, sin `.env` nuevo).
   Declara antes: el arranque puede ejecutar createIndexes en Mongo (no estrictamente de solo lectura).
5. Readiness, todo verificado:
   - PID nuevo y hora de arranque nueva en 8080.
   - Tarjeta `SystemDevAgent` con HTTP 200 en localhost:8080.
   - Log de arranque sin errores de import ni de configuración. Sin volcar secretos ni variables de proceso.
   - Evaluadores y targets cargados: número de targets enabled igual al esperado (22) y sin error de carga.
   - Confirma que el código cargado es 5777595: por el hash de los ficheros o por la versión que reporte el arranque.
6. NO lances ninguna evaluación. No hay llamadas a modelos ni jueces en esta asignación.

## Fuera de alcance

- Commits, push, ADO, PR, deploy.
- Tocar 3000, 8000, targets.json, `.env` o cualquier otro agente.
- Consultas a DB más allá de lo que haga el arranque normal.

## Entregable (DONE o BLOCKED)

- Permiso del usuario: texto literal de su respuesta en tu sesión.
- PID antiguo y nuevo, hora de arranque, HEAD cargado, hash de targets.json antes/después (debe ser igual).
- Tarjeta: código HTTP y nombre. Número de targets cargados.
- Log de arranque: errores (ninguno esperado), con secretos excluidos.
- Posibles efectos en Mongo (createIndexes) declarados.
- Si BLOCKED: en qué paso y por qué. Si el arranque falla, deja el estado tal cual y repórtalo; no hagas rollback sin nueva asignación.
