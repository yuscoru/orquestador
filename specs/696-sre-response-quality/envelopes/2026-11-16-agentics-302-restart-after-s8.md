# ASSIGN 696-agentics-302 — Reinicio de SystemDevAgent 8080 con HEAD 89901d0 (S2-S8) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 89901d0 (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo (PID 50708, start 20:30:02 UTC) corre con 73be490. S8 ha movido la orquestación de `runner.py` a
`log_eval.py` y ha eliminado `runner.py`. Hay que cargar 89901d0 y comprobar que arranca (sin imports rotos por la
eliminación de runner) antes de lanzar las evaluaciones de referencia.

## Permiso (obligatorio)

Antes de parar el PID 50708, pide al usuario en TU sesión confirmación explícita del reinicio. Sin ella: BLOCKED.

## Pasos (igual que 300)

1. Preflight: HEAD 89901d0; índice sin staged; PID 50708 confirmado como SystemDevAgent; targets.json sin tocar (ec61df9b…).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv): tools_sre_quality, log_eval (22 EVAL_TARGETS),
   agent, y dev_pod.py sin servir (ready=true, runner v2 verified). Comprueba explícitamente que `command.runner` ya no
   se importa desde ningún sitio. Si algo falla: no paras y BLOCKED.
3. Permiso del usuario en tu sesión.
4. Parada ordenada SOLO del PID 50708. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 300 (clave desde whois-agent/.env en memoria, sin imprimirla).
   Declara efectos en Mongo (createIndexes).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   Targets: no verificables en el proceso vivo (carga perezosa): decláralo.
7. NO lances evaluaciones. Las lanza el usuario por la API DEV.

## Entregable (DONE o BLOCKED)

- Resultado del paso 2 antes de parar. Permiso literal. PID antiguo y nuevo. HEAD cargado. Hash de targets.json.
- Tarjeta, log y runner. Efectos en Mongo.
