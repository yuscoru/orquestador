# ASSIGN 696-agentics-331 — Reinicio de SystemDevAgent 8080 con HEAD 3b7e8b6 (S10 completo) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 3b7e8b6 (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

El proceso vivo corre con 8a6053d (S10.4). S10.5 (e7f9708) y la corrección de tests (3b7e8b6) cambian imports y
eliminan alias de la fachada. Hay que cargar 3b7e8b6 y comprobar que arranca antes de reevaluar.

## Permiso (obligatorio)

Antes de parar el proceso vivo, pide al usuario en TU sesión confirmación explícita del reinicio, con la nota de
MONGO_URI del entorno de la shell (decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD 3b7e8b6; índice sin staged; PID vivo de SystemDevAgent confirmado (cwd, cmd dev_pod.py) y HEAD cargado.
   targets.json sin tocar (hash en tools/ y en sre_quality/data/).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv):
   - agents.system-agent.tools_sre_quality (solo run_sre_quality_eval y Observability) y agent.
   - sre_quality.orchestration.defaults (run_sre_quality_eval, DEFAULT_ORCHESTRATOR) y sre_quality.observability.
   - Todos los módulos de sre_quality/ por separado.
   - Ningún import de los alias eliminados (tools_sre_quality.Orchestrator, Extractor, Evaluator, DEFAULT_*): grep en agents/ y tools/.
   - dev_pod.py sin servir, incluido check_eval_runtime (ready=true, runner v2 verified, errors=[]).
   Si algo falla: no paras y BLOCKED con el error exacto.
3. Permiso del usuario en tu sesión (con la nota de MONGO_URI).
4. Parada ordenada SOLO del proceso vivo de SystemDevAgent. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 328 (clave desde whois-agent/.env en memoria, sin imprimirla).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback; runner v2 verified.
   HEAD cargado 3b7e8b6 (pid.txt de .recovery/).
7. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Paso 2 antes de parar. Permiso literal (con nota de MONGO_URI). PID antiguo y HEAD que tenía.
- PID nuevo, hora, HEAD cargado, tarjeta, log, runner, efectos en Mongo declarados, hash de targets.json.
