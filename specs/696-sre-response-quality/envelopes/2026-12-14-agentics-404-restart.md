# ASSIGN 696-agentics-404 — Reinicio de SystemDevAgent 8080 para cargar cambios de código (14-12-2026)

mode: operación de servicio (sin commits, sin push, sin evaluaciones)
repo: /root/soarplus-agentics (rama de trabajo; HEAD esperado 9b67033; cargar el árbol actual tal cual)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Sustituye a 696-agentics-401. Mismas características que la iteración anterior.

## Motivo

El usuario ha modificado código en agents/system-agent. El reinicio debe cargar esos cambios para que el servicio quede con ellos publicados. Esto NO es commit ni push: si se quiere publicar en Git, es otra autorización.

## Permisos (obligatorios, en TU sesión)

- Parada y arranque de SystemDevAgent, cargando el árbol modificado tal cual.
- Captura de jueces activa (SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture, 0700, capturas 0600, sin abrirlas), como en la iteración anterior.
- MONGO_URI del entorno de la shell (decisión 306).
Pide cada uno como confirmación literal. El permiso de iteraciones anteriores no vale. Sin ellos: BLOCKED.

## Pasos

1. Preflight: PID vivo de SystemDevAgent (esperado 42322 en 8080; si no coincide, anótalo y BLOCKED antes de parar). Cwd y cmdline.
2. Árbol de agents/system-agent: ficheros modificados o sin rastrear, mtime máximo, y HEAD. Anótalo: es lo que se va a cargar.
3. /tmp/base-venv, /tmp/deps y /tmp/sre-judge-capture deben existir (de la iteración anterior). Si falta alguno: BLOCKED, no reconstruyas sin permiso de instalación.
4. Imports con el árbol actual y preflight sin servir (sección 2 del runbook). Debe dar ready:false solo por MONGO_URI_missing y OPENAI_API_KEY_missing. Si falla algo: no paras, BLOCKED.
5. Parada ordenada SOLO del PID vivo (SIGTERM), esperar a que libere 8080. No toques 3000 ni 8000.
6. Arranque (sección 3 del runbook): SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture y start_devlike_local.py con restart-NNN nuevo. MONGO_URI del entorno de la shell. Clave OpenAI solo en memoria desde agents/whois-agent/.env; no imprimir.
7. Readiness: tarjeta http://127.0.0.1:8080/.well-known/agent-card.json HTTP 200, name=SystemDevAgent; startup.log sin ERROR, Traceback ni WARNING; 8080 con el PID nuevo.
8. NO lances evaluaciones. No abras capturas. No modifiques código, no hagas commit ni push.

## Entregable (DONE o BLOCKED)

Preflight (PID, cwd, cmdline, HEAD, ficheros modificados y mtime máximo); permiso literal de cada confirmación; PID antiguo y nuevo; restart-NNN; hora; tarjeta; log; árbol cargado; comprobación de la variable de captura sin leer capturas. Si BLOCKED: paso y causa.
