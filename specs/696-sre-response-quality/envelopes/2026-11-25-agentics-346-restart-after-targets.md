# ASSIGN 696-agentics-346 — Reinicio de SystemDevAgent 8080 con HEAD a62266d (catálogo 2.8.0) y readiness

mode: operación de servicio (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD a62266d (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Motivo

Cargar el catálogo 2.8.0 (whois-agent e image-analyzer-agent) en el proceso vivo.

## Permiso (obligatorio)

Antes de parar el proceso vivo, pide al usuario en TU sesión confirmación explícita del reinicio, con la nota de
MONGO_URI del entorno de la shell (decisión 306). Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD a62266d; índice sin staged; PID vivo de SystemDevAgent confirmado (cwd, cmd dev_pod.py) y su HEAD.
   targets.json de data/: sha256 del contenido de a62266d (2.8.0, 25 entradas).
2. IMPORTS Y PREFLIGHT ANTES DE PARAR (venv /tmp/sre-system-dev-venv):
   - agent, tools_sre_quality, sre_quality.* (los 35 módulos), EvalModel.targets(): 24 activos y los dos nuevos.
   - dev_pod.py sin servir (runner v2 verified, errors=[]).
   Si algo falla: no paras y BLOCKED.
3. Permiso del usuario en tu sesión (con la nota de MONGO_URI).
4. Parada ordenada SOLO del proceso vivo de SystemDevAgent. No tocar 3000 ni 8000.
5. Arranque con el mismo comando y configuración que en 342 (clave desde whois-agent/.env en memoria, sin imprimirla).
6. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback; runner v2 verified.
   HEAD cargado a62266d (pid.txt de .recovery/).
7. NO lances evaluaciones.

## Entregable (DONE o BLOCKED)

- Paso 2 antes de parar. Permiso literal (con nota de MONGO_URI). PID antiguo y HEAD que tenía.
- PID nuevo, hora, HEAD cargado, tarjeta, log, runner, efectos en Mongo declarados, hash de targets.json.
