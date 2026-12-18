# ASSIGN 696-agentics-356 — Publicar 8 commits locales (61dbf23 → a0d8731) en origin/feature/696-sre-response-quality (fast-forward)

mode: IMPLEMENT (solo publicación; sin cambios de código)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD a0d8731, local)
delivery: {update_ado: false, commit: false, push: true (solo fast-forward), create_pr: false, deploy: false}
ado_task: null

## Contenido a publicar (verificado por admiral)

8 commits, desde el remoto 61dbf23 hasta a0d8731:
ee8ecae, 68657f2, 7d3826e, 21574d4, 8eb30da, fd33adc, a62266d, a0d8731.

NO se publica (fuera de este push):
- README.md modificado y agents/callagent-orchestrator/.env borrado (cambios previos de otra tarea).
- Ficheros sin rastrear de tools/ (capability-sweep, audit-agent-cards/.env) y cualquier cosa de specs/ (ignorado).
- dev_pod.py, verificador de arranque y tests de integration-pilot (fuera de git, por decisión).

## Permiso (obligatorio)

Pide al usuario en TU sesión confirmación explícita del push, indicando rama, SHA remoto esperado (61dbf23), SHA a
publicar (a0d8731) y número de commits (8). Sin ella: BLOCKED.

## Pasos

1. `git ls-remote origin refs/heads/feature/696-sre-response-quality`: el SHA debe ser 61dbf233ebedbb9147c93d5c2fc7c39eb1cc9c18.
   Si no: BLOCKED, no publicar.
2. `git merge-base --is-ancestor 61dbf23 a0d8731` debe ser cierto; `git rev-list --count 61dbf23..a0d8731` debe dar 8.
3. Comprobación de secretos en los diffs de los 8 commits (patrones de claves, tokens, URLs con credenciales reales). Si
   hay un valor real: BLOCKED, sin imprimirlo.
4. Confirmación del usuario en tu sesión (rama, SHA remoto esperado, SHA a publicar, 8 commits).
5. `git push origin HEAD:refs/heads/feature/696-sre-response-quality`. Sin --force, sin --force-with-lease, sin tags.
   Si es rechazado: BLOCKED, sin reintentar con fuerza.
6. Verificación: `git ls-remote` debe devolver a0d8731.
7. Entregable: SHA remoto antes y después; los 8 commits; resultado de la comprobación de secretos; resultado del push.

## Fuera de alcance

- PR, ADO, deploy, tags, reinicios, evaluaciones, modelos, jueces, DB, .env, secretos.
- Commitear o publicar los ficheros ajenos o fuera de git.

## Entregable (DONE o BLOCKED)

- Lo indicado arriba. Si BLOCKED: motivo exacto.
