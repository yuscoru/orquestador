# ASSIGN 696-agentics-364 — Revisión de secretos, push fast-forward de 3 commits y preparación de la PR a main (sin crear la PR)

mode: IMPLEMENT (publicación y preparación; sin cambios de código)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD 9b67033, local)
delivery: {update_ado: false, commit: false, push: true (solo fast-forward), create_pr: false, deploy: false}

## Estado verificado (admiral)

- Remoto de la rama: 4497345 (ya publicado). Por publicar: dcacd60, ecf3aaa, 9b67033 (3 commits).
- main remoto = origin/main local = 5a6ef1a.
- Diff contra main: 103 ficheros, +11969 / −23. 102 en agents/system-agent, 1 en .gitignore.
- 349 commits de la rama no están en main (incluye el histórico del feature y los merges). Es lo esperado.
- Búsqueda de patrones de credencial en el diff: 3 líneas coinciden con patrones tipo api_key/password/secret/token con
  valor de 8+ caracteres. Pueden ser fixtures de test. HAY QUE VERIFICARLAS antes del push.

## Pasos

1. Revisión de secretos (OBLIGATORIA antes del push): para cada una de las 3 líneas, indica fichero y línea, y si es
   fixture/valor de test/placeholder o un secreto real. NO imprimas el valor: di solo el tipo de patrón y si es ficticio.
   Si alguna es un secreto real: BLOCKED y avisa; no publiques.
2. Confirmación del usuario en tu sesión del push (rama, remoto 4497345, HEAD 9b67033, 3 commits).
3. Push normal: git push origin HEAD:refs/heads/feature/696-sre-response-quality. Sin force ni tags.
   Verificación con ls-remote: debe devolver 9b67033.
4. Preparación de la PR (sin crearla): genera el texto de la PR en
   specs/696-sre-response-quality/results/PR-DRAFT-696.md (es fuera de git, en la orquestación; si no puedes escribir allí,
   repórtalo): título, resumen de cambios por fases (contrato, configuración, extracción, evaluación, observabilidad,
   persistencia, orquestación, adaptador, retirada de tools/sre-response-quality, pyproject como main, CA de Mongo), riesgos
   (runner en main en DEV, eval extras no instalados en la imagen, CA por defecto), pruebas realizadas (348+ tests,
   snapshots, pods local y DEV-like con evaluaciones) y lista de decisiones pendientes.
5. Comprueba si el entorno tiene herramientas para crear la PR en Azure DevOps. Si NO las hay: repórtalo y NO intentes
   crearla por otros medios.

## Fuera de alcance

- Crear la PR en Azure DevOps (requiere autorización explícita del usuario y, si no hay tooling, se hace a mano).
- Merge, deploy, tags, reinicios, evaluaciones, modelos, jueces, DB, .env, secretos.

## Entregable (DONE o BLOCKED)

- Resultado de la revisión de secretos (3 líneas: fichero, línea, tipo, ficticio/real).
- Permiso literal del push. SHA remoto antes y después (ls-remote).
- Ruta del borrador de la PR, o motivo si no se pudo escribir.
- Si hay o no tooling de ADO para crear la PR.
