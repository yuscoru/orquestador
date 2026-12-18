# ASSIGN 696-agentics-300 — Reinicio de SystemDevAgent 8080 con HEAD 73be490 (S2-S7b) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 73be490 (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo (PID 43109, start 20:05:04 UTC) corre con 2d599e4. S7b reordena log_eval.py en fases. Hay que
cargar 73be490 y comprobar que arranca antes de lanzar las evaluaciones de control.

## Permiso (obligatorio)

Antes de parar el PID 43109, pide al usuario en TU sesión confirmación explícita del reinicio. Sin ella: BLOCKED.

## Pasos (igual que 298)

1. Preflight: HEAD 73be490; índice sin staged; PID 43109 confirmado como SystemDevAgent; targets.json sin tocar (ec61df9b…).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv): tools_sre_quality, log_eval (22 EVAL_TARGETS), agent,
   y dev_pod.py sin servir (ready=true, runner v2 verified). Si algo falla: no paras y BLOCKED.
3. Permiso del usuario en tu sesión.
4. Parada ordenada SOLO del PID 43109. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 298 (clave desde whois-agent/.env en memoria, sin imprimirla).
   Declara efectos en Mongo (createIndexes).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   Targets: no verificables en el proceso vivo (carga perezosa): decláralo.
7. NO lances evaluaciones. Las lanza el usuario por la API DEV.

## Entregable (DONE o BLOCKED)

- Resultado del paso 2 antes de parar. Permiso literal. PID antiguo y nuevo. HEAD cargado. Hash de targets.json.
- Tarjeta, log y runner. Efectos en Mongo.
