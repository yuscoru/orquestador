# ASSIGN 696-agentics-279 — Implementar CR-019: perfil de runner v2 con .pyc determinista (offline, sin arrancar)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 5777595, local)
decision: /root/soarplus-dev-orchestration/specs/696-sre-response-quality/changes/CR-019.md (APROBADO por el usuario 2026-11-12)
delivery: {update_ado: false, commit: true (local, solo rutas del verificador y tests), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no arrancar SystemDevAgent en esta asignación)

## Permisos

- Instalar paquetes: pide permiso al usuario en TU sesión antes de instalar. Sin permiso = BLOCKED en ese paso.
- Parar/arrancar servicios: no en esta asignación.

## Objetivo

1. Venv nuevo `/tmp/sre-system-dev-venv` (Python 3.12.11), con los 15 `.py` del runner exactos del commit
   `3a02a0ab0e41cb742ef4e07cfb12e6be778e61a6` (verifica cada hash contra CR-017 antes de usarlos) y las
   dependencias del extra `evaluation` de system-agent (google-adk==1.27.5 incluido).
2. Caché `.pyc` determinista: compilar con invalidación por hash (`PycInvalidationMode.UNCHECKED_HASH` o
   `CHECKED_HASH`, elige y justifica). Probar determinismo offline: dos compilaciones en rutas distintas
   producen bytes idénticos.
3. Perfil `soarplus-runner-0.1.2-local-content-2026-11-12-v2` en `runner_reference.py`: los 15 `.py` con los
   mismos hashes de CR-017 y los 15 `.pyc` regenerados con el hash fijado. Mantener v1 como histórico (sin borrar).
4. Verificador: cualquier `.py` alterado, fichero extra, faltante o simbólico sigue rechazando el arranque.
   Añadir tests: (a) perfil v2 acepta el árbol correcto, (b) rechaza un `.py` alterado, (c) rechaza `.pyc`
   distinto del pinado, (d) rechaza fichero extra. Los tests se escriben antes de ejecutar la validación real.
5. Preflight de `dev_pod.py` sin servir HTTP: ready=true, identity SystemDevAgent, runner perfil v2 verified,
   google-adk 1.27.5, errors=[], judge_called=false, database_connected=false, target_invoked=false.

## Fuera de alcance

- Arrancar SystemDevAgent o cualquier servicio. Lanzar evaluaciones o llamar a modelos.
- Commits fuera de las rutas del verificador y sus tests. Sin push, ADO, PR ni deploy.
- Usar el commit 096, modificar metadatos del runner, tocar `targets.json`, 3000, 8000, `.env`.
- Relajar cualquier check de `.py`, extra, faltante o simbólico.

## Entregable (DONE o BLOCKED)

- Permiso de instalación literal del usuario en tu sesión.
- Determinismo: resultado de la prueba de dos compilaciones (bytes idénticos sí/no) y modo elegido.
- Hashes de los 15 `.py` y de los 15 `.pyc` del perfil v2.
- Tests añadidos y resultado (pasados/fallidos).
- Preflight del paso 5, sin servir.
- Commit local: hash y rutas. Si el determinismo falla: BLOCKED con la evidencia, sin cambiar el perfil.
