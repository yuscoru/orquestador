# ASSIGN 696-agentics-298 — Reinicio de SystemDevAgent 8080 con HEAD 2d599e4 (S2-S7) y readiness

mode: operación de servicio en tu repo y proceso (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 2d599e4 (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo (PID 33092, start 18:51:21 UTC) corre con d4932bc. Desde entonces S7 ha movido `evaluation/` a
`log_eval.py`. Hay que cargar 2d599e4 y comprobar que arranca, antes de lanzar evaluaciones de control.

## Permiso (obligatorio)

Antes de parar el PID 33092, pide al usuario en TU sesión confirmación explícita del reinicio. Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD 2d599e4; índice sin staged; PID 33092 confirmado como SystemDevAgent (cwd, cmd dev_pod.py);
   targets.json sin tocar (hash ec61df9b… registrado).
2. IMPORTS ANTES DE PARAR (venv /tmp/sre-system-dev-venv): `agents.system-agent.tools_sre_quality`,
   `sre_quality.command.log_eval` (22 EVAL_TARGETS), `agent`; y el preflight de dev_pod.py sin servir
   (ready=true, runner v2 verified). Si algo falla: no paras el proceso y reportas BLOCKED.
3. Permiso del usuario en tu sesión.
4. Parada ordenada SOLO del PID 33092. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 293/294 (clave desde whois-agent/.env en memoria, sin imprimirla).
   Declara efectos en Mongo (createIndexes).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   Targets: no verificables en el proceso vivo (carga perezosa): decláralo.
7. NO lances evaluaciones. Las lanza el usuario por la API DEV.

## Entregable (DONE o BLOCKED)

- Resultado del paso 2 antes de parar.
- Permiso literal del usuario en tu sesión.
- PID antiguo (33092) y nuevo, hora de arranque, HEAD cargado, hash de targets.json.
- Tarjeta, log de arranque y runner verified.
- Efectos en Mongo declarados.
