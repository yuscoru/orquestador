# ASSIGN 696-agentics-335 — Publicar baseline del refactor en la rama del feature (push fast-forward)

mode: IMPLEMENT (solo publicación de commits ya existentes; sin cambios de código)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD 3b7e8b6, local)
delivery: {update_ado: false, commit: false, push: true (solo fast-forward a origin/feature/696-sre-response-quality), create_pr: false, deploy: false}
ado_task: null

## Motivo

El usuario quiere un baseline publicado al que volver en cualquier momento. Son 50 commits locales desde f42d5f1
(refactor S2-S10.5 y correcciones), sin push hasta ahora. El SHA publicado será el punto de retorno.

## Permiso (obligatorio)

Antes de publicar, pide al usuario en TU sesión confirmación explícita del push, indicando rama, número de commits y
SHA de HEAD. Sin esa confirmación: BLOCKED.

## Pasos

1. Preflight:
   - `git ls-remote origin refs/heads/feature/696-sre-response-quality`: anota el SHA remoto (si no existe, dilo).
   - Si el remoto tiene commits que NO están en local: BLOCKED (no forzar, no rebase). Reporta la diferencia.
   - Lista de commits a publicar: `git log --oneline <remoto>..HEAD` (o f42d5f1..HEAD si la rama no existe). Cuenta y SHAs.
   - Árbol: sin staged. Sin cambios de código. targets.json modificado y sin stage: NO se incluye ni se toca.
   - Verificación de secretos en los commits a publicar: búsqueda de claves, contraseñas y tokens reales (no referencias
     en código). Si encuentras un valor real: BLOCKED con la ruta y el commit, sin imprimir el valor.
2. Confirmación del usuario en tu sesión (ver arriba).
3. Push normal (sin --force, sin --force-with-lease, sin borrar ramas):
   `git push origin HEAD:refs/heads/feature/696-sre-response-quality`
   Si el push es rechazado (non-fast-forward): BLOCKED, no reintentar con fuerza.
4. Verificación: `git ls-remote origin refs/heads/feature/696-sre-response-quality` debe devolver el SHA de HEAD local.
5. Registro: crea en specs/696-sre-response-quality/results/ un fichero BASELINE-PUBLISHED.md con: fecha, SHA publicado,
   SHA de f42d5f1 (punto de partida), número de commits, lista de commits con su asunto, y la nota de que targets.json
   y el verificador de arranque NO están en el baseline. Sin secretos.
6. Tags: NO crear ni publicar tags en esta asignación (el tag de 696 fue rechazado antes por permisos). El SHA es el baseline.

## Fuera de alcance

- Pull, merge, rebase, force push, borrar ramas remotas.
- Publicar targets.json, el verificador de arranque, dev_eval_worker.py u otros ficheros fuera de git.
- ADO, PR, deploy. Reinicios, modelos, jueces, DB, .env.

## Entregable (DONE o BLOCKED)

- SHA remoto antes y después. Número de commits publicados y lista (SHA y asunto).
- Permiso literal del usuario en tu sesión.
- Resultado de la búsqueda de secretos (solo conteo y rutas).
- Ruta del BASELINE-PUBLISHED.md.
