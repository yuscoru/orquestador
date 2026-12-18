# ASSIGN 696-agentics-328 — Reinicio de SystemDevAgent 8080 con HEAD 8a6053d (S10.1-S10.4) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 8a6053d (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo corre con 2fbd373 (S10.3). S10.4 ha movido la orquestación a sre_quality/orchestration/ y
Orchestrator es una clase delgada. Hay que cargar 8a6053d y comprobar que arranca antes de lanzar evaluaciones de control.

## Permiso (obligatorio)

Antes de parar el proceso vivo, pide al usuario en TU sesión confirmación explícita del reinicio, con la nota de
MONGO_URI del entorno de la shell (decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD 8a6053d; índice sin staged; PID vivo de SystemDevAgent confirmado (cwd, cmd dev_pod.py) y HEAD cargado.
   targets.json sin tocar (hash en tools/ y en sre_quality/data/).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv):
   - agents.system-agent.tools_sre_quality (Observability, Extractor, Evaluator, Orchestrator, DEFAULT_ORCHESTRATOR, 22 targets) y agent.
   - Todos los módulos de sre_quality/, sre_quality/extraction/, sre_quality/evaluation/ y sre_quality/orchestration/ por separado.
   - dev_pod.py sin servir, incluido check_eval_runtime (ready=true, runner v2 verified, errors=[]).
   Si algo falla: no paras y BLOCKED con el error exacto.
3. Permiso del usuario en tu sesión (con la nota de MONGO_URI).
4. Parada ordenada SOLO del proceso vivo de SystemDevAgent. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 322 (clave desde whois-agent/.env en memoria, sin imprimirla).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback; runner v2 verified.
   Confirma el HEAD cargado (8a6053d) con el pid.txt de .recovery/.
7. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Paso 2 antes de parar. Permiso literal (con nota de MONGO_URI). PID antiguo y HEAD que tenía.
- PID nuevo, hora, HEAD cargado, tarjeta, log, runner, efectos en Mongo declarados, hash de targets.json.
