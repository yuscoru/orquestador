# ASSIGN 696-agentics-391 — Reinicio del SystemDevAgent 8080 con el árbol actual y captura de diagnóstico del juez activada (SRE_EVAL_JUDGE_CAPTURE_DIR)

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics (HEAD 9b67033; árbol actual cargado tal cual, decisión del usuario)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo y alcance (decisión del usuario)

1. Cargar las modificaciones de código hechas fuera de esta sesión (árbol tal cual).
2. Activar la captura de depuración del validador de alucinaciones: SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture.
   - El directorio ya está creado por el admin con modo 700 (propietario root).
   - La captura solo escribe cuando se ejecuta una evaluación de alucinaciones. Este reinicio NO ejecuta evaluaciones.
   - Escribe ficheros validator-<eval_run_id>-<uuid>.txt con modo 0600, con el texto que recibe el validador SIN redacción
     (puede contener contenido de negocio). Solo la primera llamada del validador por evaluación (ver
     sre_quality/evaluation/offline_run.py:254-282 y EVALUACION-OFFLINE.md:222-232).
   - No captura el segmentador ni la métrica de rúbricas. Desactivada por defecto.
   - La lectura de esos ficheros requiere autorización expresa del usuario aparte. Al terminar el análisis, los ficheros se borran.

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita de parada y arranque, con la nota de MONGO_URI del entorno de la shell (306).
Sin ella: BLOCKED. Confirma también que el usuario acepta la captura activa tal como se describe arriba.

## Pasos

1. Preflight: PID vivo de SystemDevAgent (esperado 233087), cwd y comando; árbol de agents/system-agent (ficheros y mtime máximo;
   compara con 16:25:18 de la última carga). Comprueba que /tmp/sre-judge-capture existe, modo 700, propietario root.
2. Imports con el árbol actual y preflight sin servir. Si falla algo: no paras el proceso, BLOCKED.
3. Permiso de parada y arranque en tu sesión.
4. Parada ordenada SOLO del proceso vivo (SIGTERM). No tocar 3000 ni 8000.
5. En la shell del arranque: export SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture; y después start_devlike_local.py con
   restart-NNN nuevo (sección 3 del runbook). El script copia el entorno de la shell (os.environ.copy()), así que la variable
   llega al proceso. Verifica en /proc/<PID>/environ SOLO que la variable existe y su valor es la ruta (sin imprimir secretos).
6. Readiness: tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING. Confirma el árbol cargado. NO lances evaluaciones.
7. Entregable: preflight, permiso literal, PID antiguo y nuevo, restart-NNN, hora, tarjeta, log, árbol cargado y la comprobación de la variable (solo nombre y ruta).
