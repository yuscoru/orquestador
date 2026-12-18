# ASSIGN 696-agentics-363 — Reinicio del SystemDevAgent local (montaje tipo DEV) para cargar 9b67033

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 9b67033 (local); runner /root/soarplus-runner en main (b1b0ca6 o el que esté)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo (PID 55129) corre con el código anterior a ecf3aaa y 9b67033. Hay que cargar 9b67033 en el montaje
tipo DEV (base /tmp/base-venv, deps /tmp/deps, runner /root/soarplus-runner/src, agente /root/soarplus-agentics/agents/system-agent).

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita de la parada y el arranque, con la nota de MONGO_URI del entorno de la
shell (decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD 9b67033; índice sin staged en agents/system-agent; PID 55129 confirmado (dev_pod.py, cwd, PYTHONPATH de
   /tmp/deps, runner y agente). Runner en main (anota SHA). targets.json sin tocar.
2. Imports ANTES de parar con el mismo PYTHONPATH: system-agent.agent, system-agent.tools_sre_quality,
   system-agent.sre_quality.config (load_eval_environment) y soarplus_runner.runner. Si fallan: no paras, BLOCKED.
3. Permiso del usuario en tu sesión.
4. Parada ordenada SOLO de PID 55129. No tocar 3000 (PID 14070) ni 8000 (PID 13579).
5. Arranque: mismo comando que en la fase B de 360 (dev_pod.py --serve --api-authorization-verified desde
   specs/696-sre-response-quality/integration-pilot, con PATH=/tmp/base-venv/bin primero, PYTHONPATH de 360,
   EVAL_SCAN=1000, EVAL_SAMPLE_SIZE=5, clave de whois-agent/.env en memoria, MONGO_URI del entorno de la shell).
   Declara efectos en Mongo (createIndexes).
6. Readiness: tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; HEAD cargado 9b67033 (si se puede comprobar).
   Verifica la CA que resolvería load_eval_environment en este host (ruta y estado, sin valores) para dejar constancia.
7. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Imports y preflight antes de parar. Permiso literal (con nota de MONGO_URI). PID antiguo y nuevo, hora, comando,
  tarjeta, log, origen del módulo, CA resuelta en este host, efectos en Mongo, SHA de runner.
