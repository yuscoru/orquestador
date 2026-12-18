# ASSIGN 696-agentics-338 — Fuente única de targets.json: versionar agents/system-agent/sre_quality/data/targets.json y retirar la copia de tools/

mode: IMPLEMENT (cambio de datos y de .gitignore; un commit)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD 20a3fc8, local, publicada)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Decisión del usuario

Fuente única de targets.json: `agents/system-agent/sre_quality/data/targets.json`, la ruta que lee el código desde S9.
Se versiona su contenido ACTUAL (versión 2.7.0, 23 targets, sha256 ec61df9b9c12a6fa8d71…). Se retira la copia de
`tools/sre-response-quality/targets.json`. Ningún otro contenido cambia.

## Estado verificado (admiral)

- Ambas copias son idénticas (mismo sha256). La de tools/ está versionada con cambios sin stage (2.6.0, 18 targets).
- La de agents/ (2.7.0, 23 targets) está ignorada por `.gitignore` línea 69: `data/`.
- Diferencia frente al commit: 5 entradas nuevas (dev-alopezfranco-agent, gast-agent, gast-conclusiones,
  gast-conclusiongeneratorusingsubp, srdc-operate-naturgy). Ninguna entrada del commit falta en el disco.

## Pasos

1. Preflight: HEAD 20a3fc8; sha256 de agents/system-agent/sre_quality/data/targets.json = ec61df9b9c12a6fa8d71…;
   sha256 de tools/sre-response-quality/targets.json anotado (será retirado). Si el sha de la copia de agents/ no
   coincide: BLOCKED.
2. Excepción en .gitignore: añade SOLO la ruta del fichero, sin cambiar la regla general `data/`. Por ejemplo:
   `!agents/system-agent/sre_quality/data/` seguido de `!agents/system-agent/sre_quality/data/**` ANTES de la línea
   `data/`, o la forma equivalente que git honre. Verifica con `git check-ignore -v` que ya NO está ignorado
   (targets.json y los demás ficheros de data/). No excluyas ningún otro fichero del repo.
3. `git add agents/system-agent/sre_quality/data/targets.json .gitignore`.
4. Retirar la copia antigua: `git rm tools/sre-response-quality/targets.json` (queda staged como borrado).
5. Verificación ANTES del commit:
   - `git diff --cached --stat`: solo targets.json (alta), .gitignore (excepción) y el borrado de tools/…/targets.json.
   - sha256 del fichero staged = ec61df9b9c12a6fa8d71….
   - Imports y carga: EvalModel.targets() devuelve 23 targets; resolve de la ruta TARGETS_MANIFEST apunta al fichero de data/.
   - pytest agents/system-agent/tests -q: 350 passed / 3 fallos previos. Si cambia algo: BLOCKED.
6. Commit local con mensaje: `chore(sre): single source for targets.json in system-agent data (2.7.0)` y `Refs: #696`.
   Sin push, sin tags, sin tocar otros ficheros, sin targets.json fuera de git.
7. Registro: anota el SHA del commit para el usuario. No publiques.

## Fuera de alcance

- Cambiar el contenido de targets.json (ni versión, ni entradas, ni perfiles).
- Push, PR, ADO, deploy. Reinicios, modelos, jueces, DB, .env, secretos.
- Otros ficheros de data/ (ya están versionados o fuera de este cambio: repórtalos si encuentras alguno ignorado).

## Entregable (DONE o BLOCKED)

- sha256 antes y después. Diff staged (ficheros y líneas).
- Resultado de check-ignore y de los imports/carga (23 targets).
- Resultado de pytest. SHA del commit.
- Permiso: el commit lo pides al usuario en tu sesión si el procedimiento de la rama lo requiere (es un commit local; confirma tú si aplica).
