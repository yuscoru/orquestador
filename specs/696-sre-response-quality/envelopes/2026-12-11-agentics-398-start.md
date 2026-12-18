# ASSIGN 696-agentics-398 — Levantar SystemDevAgent 8080 tras reinicio del pod (11-12-2026)

mode: operación de servicio local (sin commits, sin evaluaciones, sin push)
repo: /root/soarplus-agentics (HEAD 9b67033; árbol actual cargado tal cual, decisión del usuario)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Sustituye a 696-agentics-394 (10-12), que queda sin efecto. Sigue integration-pilot/RUNBOOK-LOCAL-POD.md.

## Estado de partida

8080 caído, /tmp/base-venv y /tmp/deps no existen, /tmp/sre-judge-capture no existe. 3000 y 8000 están levantados (no tocar).

## Autorizaciones del usuario (admiral, 11-12-2026)

- Reconstruir /tmp/base-venv y /tmp/deps (instalación de paquetes y fetch de origin): AUTORIZADO.
- Captura de jueces activa: AUTORIZADA (SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture, 0700, capturas 0600, sin abrirlas).
- Antes de cualquier acción, pide además confirmación explícita en TU sesión para instalar, arrancar y activar la captura. Sin ella: BLOCKED.

## Pasos

1. Preflight: ls -d /tmp/base-venv /tmp/deps debe fallar; git -C /root/soarplus-agentics fetch origin (si falla por credenciales, avisar sin reintentar en bucle).
2. Reconstrucción: cd specs/696-sre-response-quality/integration-pilot && bash rebuild_devlike_env.sh. Comprobar google-adk 1.27.5, motor 3.7.1, pydantic 2.14.1, litellm 1.82.5 en /tmp/deps. No tocar el runner (/root/soarplus-runner) sin permiso expreso.
3. Preflight sin servir (sección 2 del runbook). Debe dar ready:false solo por MONGO_URI_missing y OPENAI_API_KEY_missing. Si aparece otra causa: BLOCKED.
4. Crear /tmp/sre-judge-capture con modo 700.
5. Arranque (sección 3): export SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture y start_devlike_local.py con restart-NNN nuevo. MONGO_URI del entorno de la shell (decisión 306). La clave OpenAI solo en memoria desde agents/whois-agent/.env; no imprimir. Verifica en /proc/<PID>/environ SOLO que la variable existe y que vale la ruta.
6. Readiness (sección 4): tarjeta http://127.0.0.1:8080/.well-known/agent-card.json HTTP 200, name=SystemDevAgent; startup.log sin ERROR/Traceback/WARNING; 8080 con el PID nuevo; 3000 y 8000 intactos.
7. NO lances evaluaciones. No abras ni leas capturas. No modifiques código ni .env.

## Entregable (DONE o BLOCKED)

Permiso literal en tu sesión; resultado de cada paso; PID, restart-NNN, hora, tarjeta, estado de startup.log, árbol cargado (HEAD y ficheros modificados). Si BLOCKED: paso y causa.
