# ASSIGN 696-agentics-382 — Reinicio del SystemDevAgent 8080 con el árbol actual de agents/system-agent (cambios del usuario fuera de esta sesión)

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics (HEAD 9b67033; árbol actual de agents/system-agent, cargado tal cual, decisión del usuario)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El usuario ha modificado código fuera de esta sesión y necesita que el proceso cargue los cambios.

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita de parada y arranque, con la nota de MONGO_URI del entorno de la shell (306). Sin ella: BLOCKED.

## Pasos

1. Preflight: PID vivo de SystemDevAgent (esperado 17104), cwd, comando, y estado del árbol de agents/system-agent (anota los ficheros modificados y sin rastrear, y su fecha más reciente).
2. Imports con el árbol actual (system-agent.agent, tools_sre_quality, entrypoint, sre_quality, soarplus_runner.runner) y preflight sin servir. Si falla algo: no paras el proceso, BLOCKED.
3. Permiso de parada y arranque en tu sesión.
4. Parada ordenada SOLO del proceso vivo (SIGTERM). No tocar 3000 ni 8000.
5. Arranque con start_devlike_local.py y un restart-NNN nuevo (sección 3 del runbook).
6. Readiness: tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner verified. Confirma que el árbol cargado coincide con el del preflight (lista de ficheros y fecha máxima). NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Preflight antes de parar (ficheros del árbol y fecha máxima). Permiso literal. PID antiguo y nuevo, restart-NNN, hora, tarjeta, log, árbol cargado.
