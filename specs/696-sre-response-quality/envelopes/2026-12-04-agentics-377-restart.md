# ASSIGN 696-agentics-377 — Reinicio del SystemDevAgent (montaje tipo DEV) según RUNBOOK-LOCAL-POD.md, sección 3

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics (HEAD actual, 9b67033 salvo que el preflight indique otro)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita de la parada y del arranque, con la nota de MONGO_URI del entorno de
la shell (decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: PID vivo de SystemDevAgent (cwd, cmd dev_pod.py / start_devlike_local.py, PID 23666 esperado); HEAD; /tmp/base-venv y /tmp/deps presentes.
   Imports con el PYTHONPATH del runbook (system-agent.agent, tools_sre_quality, soarplus_runner.runner) y preflight sin servir.
   Si falla: no paras el proceso, BLOCKED.
2. Parada del PID vivo con SIGTERM (kill -TERM del pid de .recovery). Espera a que quede libre el 8080. No toques 3000 ni 8000.
3. Arranque con start_devlike_local.py usando un restart-NNN NUEVO (no reutilizar carpetas anteriores), sección 3 del runbook.
4. Readiness (sección 4): tarjeta SystemDevAgent HTTP 200, log sin ERROR/Traceback/WARNING, runner verified. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Preflight antes de parar. Permiso literal (con nota de MONGO_URI). PID antiguo y nuevo, restart-NNN usado, hora, HEAD, tarjeta,
  log, origen del módulo, efectos en Mongo.
