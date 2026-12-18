# ASSIGN 696-agentics-320 — Reinicio de SystemDevAgent 8080 con HEAD c39b439 (S10.1 y S10.2b) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD c39b439 (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo corre con una versión anterior (verificar cuál: HEAD y PID). Desde entonces: S10.1 (módulos hoja),
S10.2 y S10.2b (extracción en sre_quality/extraction/, Extractor como instancia, fachada de 2026 líneas).
Hay que cargar c39b439 y comprobar que arranca antes de lanzar las evaluaciones de control.

## Permiso (obligatorio)

Antes de parar el proceso vivo, pide al usuario en TU sesión confirmación explícita del reinicio, incluida la nota de
MONGO_URI del entorno de la shell (decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD c39b439; índice sin staged; PID vivo de SystemDevAgent confirmado (cwd, cmd dev_pod.py) y su HEAD cargado.
   targets.json sin tocar (hash registrado en ambas ubicaciones: tools/ y sre_quality/data/).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv):
   - agents.system-agent.tools_sre_quality (Observability, Extractor, DEFAULT_EXTRACTOR, Orchestrator, 22 EVAL_TARGETS).
   - agent.
   - sre_quality.extraction.extractor y sre_quality.extraction (todos los módulos).
   - dev_pod.py sin servir, incluido check_eval_runtime (ready=true, runner v2 verified, errors=[]).
   Si algo falla: no paras y BLOCKED con el error exacto.
3. Permiso del usuario en tu sesión (incluida la nota de MONGO_URI).
4. Parada ordenada SOLO del proceso vivo de SystemDevAgent. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 309/314 (clave desde whois-agent/.env en memoria, sin imprimirla).
   Declara efectos en Mongo (createIndexes).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified.
   Confirma el HEAD cargado (c39b439) con el log de arranque o el pid.txt de .recovery/.
7. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Resultado del paso 2 antes de parar. Permiso literal (con la nota de MONGO_URI). PID antiguo y HEAD que tenía.
- PID nuevo, hora, HEAD cargado, tarjeta, log, runner, efectos en Mongo, hash de targets.json.
