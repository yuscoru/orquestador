# ASSIGN 696-agentics-309 — Reinicio de SystemDevAgent 8080 con HEAD d76ae6c (S2-S9) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD d76ae6c (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo (PID 14697) corre con 89901d0. S9 ha movido el código a `agents/system-agent/tools_sre_quality.py`
y los datos a `agents/system-agent/sre_quality/data/`. Hay que comprobar que arranca con la nueva ubicación.

## Riesgo específico (verificar primero)

`integration-pilot/dev_pod.py` importa `check_eval_runtime` (línea 60), y `tools/sre-response-quality/check_eval_runtime.py`
se conserva en S9. Si esa importación o su contenido apunta a `sre_quality.command.log_eval` (ya eliminado), el preflight
falla. Comprobarlo ANTES de parar el proceso.

## Permisos

- Parada y arranque: pide al usuario en TU sesión confirmación explícita. Sin ella: BLOCKED.
- Entorno: MONGO_URI del entorno de la shell para evaluaciones, igual que la decisión registrada en 306 para el PID 14697.
  Repítelo en la confirmación; no lo asumas.

## Pasos

1. Preflight: HEAD d76ae6c; índice sin staged; PID 14697 confirmado como SystemDevAgent; targets.json sin tocar (ec61df9b…).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv):
   - `agents.system-agent.tools_sre_quality` (incluye Observability y 22 EVAL_TARGETS).
   - `agent`.
   - dev_pod.py sin servir, incluido el paso de check_eval_runtime: ready=true, runner v2 verified, errors=[].
   Si algo falla: no paras y BLOCKED con el error exacto.
3. Permiso del usuario en tu sesión (parada y arranque, con la nota de MONGO_URI).
4. Parada ordenada SOLO del PID 14697. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 303-b (clave desde whois-agent/.env en memoria, sin imprimirla).
   Declara efectos en Mongo (createIndexes).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   Confirma que el proceso vivo importa el módulo desde agents/system-agent (ruta de __file__ en el log o equivalente).
7. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Resultado del paso 2 (incluido check_eval_runtime) antes de parar.
- Permiso literal del usuario, con la nota de MONGO_URI.
- PID antiguo (14697) y nuevo, hora, HEAD cargado, hash de targets.json.
- Tarjeta, log, runner y origen del módulo.
