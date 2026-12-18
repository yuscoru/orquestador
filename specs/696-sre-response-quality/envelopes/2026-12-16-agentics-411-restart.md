# Reinicio de SystemDevAgent 8080 tras cambios de otra sesión (16-12-2026 11:12 UTC)

Decisión del usuario (admiral, 16-12-2026): confirmada la rama actual feature/696-native-offline-evaluation en HEAD b4aca75 (dos commits nuevos sobre 847c5a0: d197225, b4aca75), árbol cargado tal cual, captura de jueces activa, MONGO_URI de la shell.

Estado verificado por admiral: PID 23889 vivo en 8080 (arrancado 10:15 UTC, /tmp/base-venv/bin/python dev_pod.py --serve --api-authorization-verified). /tmp/base-venv, /tmp/deps y /tmp/sre-judge-capture existen.

Procedimiento: envoltorio 2026-12-14-agentics-404-restart.md (parada SOLO del PID verificado, arranque con start_devlike_local.py restart-411, readiness).
Permisos literales a pedir en la sesión de agentics: parada y arranque con el árbol tal cual; captura de jueces activa; MONGO_URI de la shell. Sin commit, sin push, sin evaluaciones. Ni 3000 ni 8000 se tocan.
