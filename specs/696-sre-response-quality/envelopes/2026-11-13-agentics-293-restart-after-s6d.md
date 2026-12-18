# ASSIGN 696-agentics-293 — Reinicio de SystemDevAgent 8080 con HEAD d4932bc (S2-S6d) y readiness

mode: operación de servicio en tu propio repo y proceso (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD d4932bc (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo (PID 17986, start 09:16 UTC) corre con 412428a (S2-S5). Desde entonces: S6a-S6d han eliminado
`sre_quality/extraction/` y `sre_eval/`. Hay que comprobar que el código nuevo arranca y que no quedan imports rotos.

## Permiso (obligatorio)

Antes de parar el PID 17986, pide al usuario en TU sesión confirmación explícita del reinicio. Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD d4932bc; índice sin staged; PID 17986 confirmado como SystemDevAgent (cwd, cmd dev_pod.py);
   targets.json sin tocar (hash ec61df9b… registrado).
2. IMPORTS ANTES DE PARAR (con /tmp/sre-system-dev-venv): `agents.system-agent.tools_sre_quality`,
   `sre_quality.command.log_eval` (22 EVAL_TARGETS), `agent`, `dev_pod.py` preflight sin servir.
   Si cualquiera falla, NO paras el proceso: BLOCKED con el error.
3. Permiso del usuario en tu sesión (ver arriba).
4. Parada ordenada SOLO de PID 17986. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 286 (dev_pod.py --serve --api-authorization-verified,
   clave desde whois-agent/.env en memoria, sin imprimirla). Declara efectos en Mongo (createIndexes).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   Targets: no verificable en el proceso vivo (carga perezosa): decláralo.
7. NO lances evaluaciones. Las lanza el usuario por la API DEV.

## Entregable (DONE o BLOCKED)

- Resultado del paso 2 (imports) antes de parar.
- Permiso literal del usuario en tu sesión.
- PID antiguo (17986) y nuevo, hora de arranque, HEAD cargado, hash de targets.json.
- Tarjeta, log de arranque y runner verified.
- Efectos en Mongo declarados.
