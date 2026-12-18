# ASSIGN 696-agentics-282 — Reconstruir venv de SystemDevAgent tras reinicio (sin arrancar)

mode: IMPLEMENT (entorno local en /tmp; sin cambios de código, sin commits)
repo: /root/soarplus-agentics (HEAD 5777595)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Contexto

Reinicio del pod: /tmp vacío (sin /tmp/sre-system-dev-venv). Sobreviven el repo, el verificador
v2 y los perfiles en `specs/696-sre-response-quality/integration-pilot/` (fuera de /tmp).
Procedimiento de referencia: 696-agentics-279 (venv validado antes del reinicio) y CR-019.

## Permiso

Pide al usuario en TU sesión permiso de instalación antes de instalar nada. Sin permiso: BLOCKED.

## Pasos

1. Preflight: HEAD 5777595; verificador y perfil v2 presentes en integration-pilot/; /tmp sin venv.
2. Exportar el commit 3a02a0ab0e41cb742ef4e07cfb12e6be778e61a6 del repo del runner a un scratch en /tmp
   (solo lectura del objeto git). Verificar los 15 `.py` contra CR-017 antes de usarlos.
3. Recrear el venv Python 3.12.11 en /tmp/sre-system-dev-venv con los mismos pins de 279:
   google-adk 1.27.5, soarplus-runner 0.1.2 (wheel desde el export, --no-deps), system-agent editable
   desde agents/system-agent, constraints-approved.txt (270). Compilar los `.pyc` con CHECKED_HASH y
   dfile fijo, como en 279.
4. Verificar: `uv pip check` (o equivalente) sin incompatibilidades; el perfil v2 verify_reference() PASS.
5. Preflight de dev_pod.py SIN servir: ready=true, identity SystemDevAgent, runner perfil v2 verified,
   google-adk 1.27.5, errors=[], judge_called=false, database_connected=false, target_invoked=false.
6. Nada más: no arrancar, no evaluar, no commitear.

## Entregable

- Permiso literal del usuario.
- Hashes de control (15 `.py` y perfil v2) y resultado de verify_reference().
- Resultado del preflight del paso 5.
- BLOCKED con evidencia si algo no coincide.
