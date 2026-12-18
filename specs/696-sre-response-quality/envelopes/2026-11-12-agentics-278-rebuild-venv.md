# ASSIGN 696-agentics-278 — Reconstruir el venv de SystemDevAgent (sin arrancar)

mode: IMPLEMENT (instalación de entorno local, sin cambios de código ni commits)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 5777595, local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Autorizado por el usuario en la sesión de admiral (2026-11-12): "reconstruimos el venv antes de hacer el refactor de Persister".
El permiso de instalación lo das TÚ en tu sesión antes de instalar nada; sin esa confirmación, BLOCKED.

## Contexto (verificado por admiral)

- /tmp está vacío tras el reinicio del pod: no existe /tmp/sre-system-dev-venv ni /tmp/sre-runner-source-*.
- El runbook (sección 4) reconstruye el venv desde el commit runner `096ac69…`. NO es el runtime aprobado.
- El runtime aprobado es CR-017: runner 0.1.2 con perfil `soarplus-runner-0.1.2-local-content-2026-11-10-v1`,
  provenance `local_content_no_vcs_claim`, SIN afirmación VCS 096. Ver
  `specs/696-sre-response-quality/changes/CR-017-runtime-reference.candidate.json` (SHA256 df2f6036…)
  y `specs/696-sre-response-quality/results/2026-11-10-agentics-244-current-runtime-review.md`.
- dev_pod.py rechaza cualquier runner que no sea ese perfil exacto. No se puede "arreglar" con
  metadatos ni con la versión 0.1.2 sola.

## Objetivo

Dejar /tmp/sre-system-dev-venv listo para que `dev_pod.py` pase el preflight con el perfil CR-017,
SIN arrancar el servicio y SIN cambiar el commit del repo.

## Pasos

1. Preflight: HEAD 5777595; sin cambios en el repo; /tmp/sre-system-dev-venv y fuentes temporales ausentes.
2. Localizar la fuente del runner aprobado (paquete 0.1.2 con los 15 ficheros fuente y 15 de caché del perfil CR-017).
   Candidatos: copias preservadas en el repo (`.recovery/`, paquetes preservados según LOCAL-SERVICES.md), o el
   `/root/soarplus-runner` tal como estaba aprobado. Verifica cada fichero contra los hashes del perfil CR-017.
   Si no hay fuente con TODOS los hashes exactos: BLOCKED con la lista de lo que falta. No uses 096 como sustituto.
3. Crear el venv con Python 3.12 y las dependencias del pyproject de system-agent (extra `evaluation`,
   google-adk==1.27.5 incluido), instalando el runner desde la fuente verificada.
4. Validación sin arrancar: el mismo preflight que usa dev_pod.py (ready=true, identity SystemDevAgent,
   runner perfil CR-017 verified, google-adk 1.27.5, errors=[], judge_called=false,
   database_connected=false, target_invoked=false). Sin servir HTTP.
5. Declarar: ruta de la fuente del runner, hashes verificados, tamaño del venv, comandos de instalación y el
   índice/fuente de paquetes usado. Nada de claves ni variables de entorno.

## Fuera de alcance

- Arrancar SystemDevAgent (será un paso aparte, con su propio permiso).
- Cambiar código, commits, push, ADO, PR, deploy.
- Tocar `targets.json`, 3000, 8000, `.env` o cualquier otro agente.
- Usar el perfil VCS 096 o modificar metadatos del runner para pasar el preflight.

## Entregable (DONE o BLOCKED)

- Permiso literal del usuario en tu sesión.
- Fuente del runner usada y su verificación por hash (los 30 ficheros de los 15+15 del perfil).
- Resultado del preflight del paso 4.
- Tamaño del venv y lista de paquetes clave con versión.
- BLOCKED si no existe fuente exacta: qué falta y qué alternativa propones (sin ejecutarla).
