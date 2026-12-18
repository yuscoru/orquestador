# ASSIGN 696-agentics-392 — Reinicio del SystemDevAgent 8080 con el árbol actual (cambios posteriores a 16:38) y captura activa

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics (HEAD 9b67033; árbol actual cargado tal cual)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El usuario ha hecho cambios de código fuera de esta sesión (árbol con mtime máximo 17:23, posterior a la carga de 16:38).
Hay que reiniciar para que el proceso cargue esos cambios. La captura sigue activa.

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita de parada y arranque, con la nota de MONGO_URI del entorno de la shell (306)
y la aceptación de la captura activa (texto del validador sin redactar, ficheros 0600, solo al evaluar). Sin ella: BLOCKED.

## Pasos

1. Preflight: PID vivo de SystemDevAgent (esperado 239076), cwd y comando; árbol de agents/system-agent (ficheros y mtime máximo;
   compara con 17:23). /tmp/sre-judge-capture existe, modo 700, root (NO abrir ni leer las capturas en este paso).
2. Imports con el árbol actual y preflight sin servir. Si falla algo: no paras el proceso, BLOCKED.
3. Permiso de parada y arranque en tu sesión.
4. Parada ordenada SOLO del proceso vivo (SIGTERM). No tocar 3000 ni 8000.
5. En la shell del arranque: export SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture y después start_devlike_local.py con restart-NNN
   nuevo (sección 3 del runbook). Verifica en /proc/<PID>/environ SOLO que la variable existe y su valor es la ruta.
6. Readiness: tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING. Confirma el árbol cargado. NO lances evaluaciones.
7. Entregable: preflight, permiso literal, PID antiguo y nuevo, restart-NNN, hora, tarjeta, log, árbol cargado y comprobación de la variable.
