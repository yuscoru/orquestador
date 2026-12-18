# Baseline publicado — refactor sre_quality (S2–S10.5)

- Rama remota: origin/feature/696-sre-response-quality
- SHA publicado (punto de retorno): 3b7e8b672eb2855cd6ac3571228a21b2ece97fd7
- Punto de partida: f42d5f1 (remoto antes del push)
- Commits publicados: 50 (fast-forward, sin force, sin tags)
- Verificado por agentics (696-agentics-335): sin secretos reales en los diffs; sin targets.json ni .env en los commits.
- No incluido en el baseline (siguen fuera de git):
  - tools/sre-response-quality/targets.json (modificado, sin stage; copia efectiva en agents/system-agent/sre_quality/data/).
  - Verificador de arranque y tests en integration-pilot/ (specs/ está en .gitignore).
  - dev_eval_worker.py (integration-pilot/).
- Para volver a este punto: git checkout 3b7e8b672eb2855cd6ac3571228a21b2ece97fd7 (en un worktree o rama nueva; no reescribir la rama).

## Actualización: merge con origin/main publicado (2026-11-24)

- Nuevo punto de retorno publicado: 20a3fc80cffbf657dd0d498465d11417b4ec1bc9 (merge --no-ff de origin/main c26e2ca).
- Publicado desde 3b7e8b6 con fast-forward: 76 commits (merge + 75 de origin/main). Sin force ni tags.
- El merge no toca agents/system-agent ni sre_quality/: el runtime de SystemDevAgent no cambia con él.
- El baseline de refactor (S2–S10.5) sigue en 3b7e8b6 y es ancestro de 20a3fc8.

## Actualización: targets.json como fuente única publicado

- Nuevo punto de retorno publicado: 61dbf233ebedbb9147c93d5c2fc7c39eb1cc9c18 (commit 61dbf23).
- Fast-forward desde 20a3fc8: 1 commit (chore(sre): single source for targets.json in system-agent data (2.7.0)).
- targets.json queda versionado en agents/system-agent/sre_quality/data/ (2.7.0, 23 entradas; 22 activas). La copia de tools/sre-response-quality/ se retiró.
- Puntos de retorno: 3b7e8b6 (refactor), 20a3fc8 (+merge con origin/main), 61dbf23 (+targets.json).

## Actualización: retirada de tools/ y docstrings publicados (2026-11-26)

- Nuevo punto de retorno publicado: a0d8731ae4f62737e5949f95e6d96b54c91409fc.
- Fast-forward desde 61dbf23: 8 commits (ee8ecae, 68657f2, 7d3826e, 21574d4, 8eb30da, fd33adc, a62266d, a0d8731).
- Contenido: adaptador del comando, documentación del código, alta de whois-agent e image-analyzer-agent (catálogo 2.8.0) y retirada de tools/sre-response-quality.
- No publicados: README.md (cambios de otra tarea), agents/callagent-orchestrator/.env borrado, ficheros sin rastrear de tools/, specs/ (ignorado), dev_pod.py, verificador de arranque y tests de integration-pilot.

## Actualización: merge con origin/main publicado (2026-11-26)

- Nuevo punto de retorno publicado: 44973456a795549ae0d89aa5d3736a7a09f799f9 (merge 4497345).
- Fast-forward desde a0d8731: 29 commits (merge + 28 de origin/main, con origin/main en 5a6ef1a).
- Ningún fichero de main toca agents/system-agent ni sre_quality/. El runtime de SystemDevAgent no cambia con el merge.
- Nota: los tests de otros agentes (bitbucket-analyzer, servicenow) contienen asignaciones token/password de relleno, sin credenciales.

## Actualización: publicación previa a la PR a main (2026-11-26)

- Punto de retorno publicado: 9b67033c432474bdb9c3263c6a874aaa32ca04e1 (3 commits desde 4497345: dcacd60, ecf3aaa, 9b67033).
- Incluye: pyproject de system-agent igual que main (sin runner en base ni extra evaluation); búsqueda de la CA de Mongo
  (argumento o EVAL_TLS_CA_FILE sin respaldo; sin configuración, /work/certs y /etc); tests de la búsqueda de CA.
- Revisión de secretos previa: 19 coincidencias con patrón amplio, 0 reales (regex, variables y fixtures sintéticos).
- PR a main: borrador en PR-DRAFT-696.md; no creada.
