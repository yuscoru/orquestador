# ASSIGN 696-agentics-355 — Arranque de SystemDevAgent 8080 con HEAD a0d8731 (retirada de tools/ y S10 completo) y readiness

mode: operación de servicio (arranque; sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD a0d8731 (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Estado

- 8080 caído. /tmp/sre-system-dev-venv reconstruido y verificado en 352 (pytest 348 + 3 previos; runtime_check igual).
- 3000 (PID 14070) y 8000 (PID 13579) vivos: no tocar.

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita del arranque, con la nota de MONGO_URI del entorno de la shell
(decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD a0d8731; índice sin staged; 8080 libre; sha256 de agents/system-agent/sre_quality/data/targets.json
   (ec… del 2.8.0 con 25 entradas; anota el valor).
2. Imports y preflight con el venv ANTES de arrancar: agent, tools_sre_quality, sre_quality.runtime_check,
   sre_quality.orchestration.defaults, todos los módulos de sre_quality; dev_pod.py sin servir (runner verified v2).
   Si algo falla: BLOCKED sin arrancar.
3. Permiso del usuario en tu sesión (con la nota de MONGO_URI).
4. Arranque con el mismo comando y configuración que en 342/346 (dev_pod.py --serve --api-authorization-verified,
   EVAL_SCAN=1000, EVAL_SAMPLE_SIZE=5; clave desde whois-agent/.env en memoria, sin imprimirla; MONGO_URI del entorno de la shell).
   Declara efectos en Mongo (createIndexes).
5. Readiness: PID nuevo; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   HEAD cargado a0d8731 (pid.txt de .recovery/).
6. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Preflight antes de arrancar. Permiso literal (con nota de MONGO_URI). PID nuevo, hora, HEAD, tarjeta, log, runner,
  efectos en Mongo, hash de targets.json.
