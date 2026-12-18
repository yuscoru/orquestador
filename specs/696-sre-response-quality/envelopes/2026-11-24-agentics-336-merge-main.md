# ASSIGN 696-agentics-336 — Merge de origin/main en feature/696-sre-response-quality (local) para evitar conflictos en el futuro PR

mode: IMPLEMENT (merge local; sin push en esta asignación)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD 3b7e8b6, publicada en origin)
delivery: {update_ado: false, commit: true (solo el commit de merge), push: false, create_pr: false, deploy: false}

## Contexto (verificado por admiral, solo lectura)

- Commits de origin/main que no tiene la rama: 75. Commits de la rama que no tiene main: 335.
- Ancestro común: d27109a.
- Ficheros cambiados en AMBOS lados desde el ancestro: 0 (posibles conflictos de contenido: ninguno según las refs actuales).
  Esta cifra depende de que origin/main esté actualizado: confírmalo.

## Permiso (obligatorio)

El merge necesita confirmación explícita del usuario en TU sesión (regla de equipo: merges con go-ahead del ejecutor).
Sin ella: BLOCKED. El push posterior necesitará OTRA confirmación aparte.

## Pasos

1. `git fetch origin` (solo refs; sin pull, sin cambios en el árbol). Anota el SHA de origin/main antes y después.
2. Recalcula: commits de main no presentes en la rama, commits de la rama no presentes en main, ancestro común, y
   ficheros cambiados en ambos lados desde el ancestro. Si hay ficheros en conflicto potencial: lista y para (BLOCKED
   con la lista) antes de mergear.
3. Confirmación del usuario en tu sesión (rama, SHA de origin/main, número de commits de main que entran, SHA de HEAD).
4. `git merge --no-ff origin/main -m "Merge origin/main into feature/696-sre-response-quality" -m "Refs: #696"`.
   Sin --squash, sin rebase, sin force, sin reescritura de historia.
   Si hay conflictos: NO resolverlos a ciegas. Aborta (`git merge --abort`) y BLOCKED con la lista de ficheros y el
   motivo. Si hay conflictos triviales de un fichero del refactor, decide con el admiral antes de resolverlos.
5. Tras el merge (sin push), verificación:
   - Imports: agents/system-agent (tools_sre_quality, agent, sre_quality.*) con el venv /tmp/sre-system-dev-venv.
   - pytest: `python -m pytest agents/system-agent/tests -q`. Compara con 350 passed / 3 fallos previos. Si el merge
     trae cambios que rompen tests: lista cada fallo y su origen (fichero del main o del refactor). NO corrijas en esta
     asignación.
   - Diff de los ficheros que el merge toca en agents/system-agent/ y sre_quality/: resumen (ficheros y líneas).
   - Diff de tools/sre-response-quality/ (si queda algo): ninguno esperado.
6. Entregable: SHA del merge, SHA de origin/main, número de commits de main incorporados, ficheros tocados por el
   merge, resultado de imports y pytest, y la lista de cambios en agents/system-agent que vienen de main (para que
   el usuario sepa qué entra en el runtime al reiniciar).

## Fuera de alcance

- Push (asignación aparte, con su propia confirmación). Tags. PR. ADO. Deploy.
- Reinicio de SystemDevAgent: el proceso vivo sigue con 3b7e8b6 hasta que se reinicie en otra asignación.
- targets.json, verificador de arranque, dev_eval_worker.py (fuera de git).
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Permiso literal del usuario en tu sesión.
- SHA de origin/main antes y después del fetch. SHA del merge.
- Número de commits de main incorporados. Ficheros tocados por el merge.
- Imports y pytest tras el merge (con comparación a la base).
- Si BLOCKED: ficheros en conflicto y motivo exacto.
