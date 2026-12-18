# ASSIGN 696-agentics-388 — Reinicio del SystemDevAgent 8080 con el árbol actual de agents/system-agent (cambios nuevos del usuario)

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics (HEAD 9b67033; árbol actual cargado tal cual)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El usuario ha hecho nuevas modificaciones de código fuera de esta sesión y pide reiniciar el proceso para que cargue los cambios (opción 1 elegida: árbol actual, sin commit).

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita de parada y arranque, con la nota de MONGO_URI del entorno de la shell (306). Sin ella: BLOCKED.

## Pasos

1. Preflight: PID vivo de SystemDevAgent (esperado 201211), cwd, comando; árbol de agents/system-agent (ficheros modificados o sin rastrear y mtime máximo; compara con 13:07:00 de la última carga).
2. Imports con el árbol actual y preflight sin servir. Si falla algo: no paras el proceso, BLOCKED.
3. Permiso de parada y arranque en tu sesión.
4. Parada ordenada SOLO del proceso vivo (SIGTERM). No tocar 3000 ni 8000.
5. Arranque con start_devlike_local.py y un restart-NNN nuevo (sección 3 del runbook).
6. Readiness: tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING. Confirma el árbol cargado. NO lances evaluaciones.
7. Entregable: preflight antes de parar, permiso literal, PID antiguo y nuevo, restart-NNN, hora, tarjeta, log, árbol cargado.

## Nota para el usuario

Después de este reinicio, cuando termines de editar, pedir un commit local de los cambios (asignación aparte) para que el servicio cargue una versión fija.
