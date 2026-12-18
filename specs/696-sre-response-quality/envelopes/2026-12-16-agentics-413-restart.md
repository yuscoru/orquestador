# Reinicio de SystemDevAgent 8080 con cambios sin commitear (16-12-2026 14:22 UTC)

Decisión del usuario (admiral, confirmada "Si confirmo todo"): rama feature/696-native-offline-evaluation en HEAD ba03a2a, árbol cargado tal cual (4 ficheros modificados en agents/system-agent: EVALUACION-OFFLINE.md, README.md, sre_quality/evaluation/offline_run.py, tests/test_offline_run.py), captura de jueces activa, MONGO_URI de la shell.

Estado verificado por admiral: PID 51633 vivo en 8080 (arrancado 12:41:50 UTC). /tmp/base-venv, /tmp/deps y /tmp/sre-judge-capture existen; captura con 43 entradas (no abrir).
Procedimiento: envoltorio 2026-12-14-agentics-404-restart.md (parada SOLO del PID verificado, arranque con start_devlike_local.py restart-413, readiness).
Permisos literales a pedir en la sesión de agentics: parada y arranque; captura activa; MONGO_URI de la shell. Sin commit, sin push, sin evaluaciones. Ni 3000 ni 8000 se tocan.
