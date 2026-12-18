# ASSIGN 696-agentics-357 — Traer origin/main actual y merge local en feature/696-sre-response-quality (sin push)

mode: IMPLEMENT (merge local; sin push)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD a0d8731, publicada en origin)
delivery: {update_ado: false, commit: true (solo el commit de merge), push: false, create_pr: false, deploy: false}

## Estado verificado (admiral)

- origin/main remoto: 5a6ef1a28a8c… (ls-remote).
- Ancestro común con la rama: c26e2ca (merge anterior).
- main tiene 28 commits que la rama no tiene.
- Ficheros tocados en AMBOS lados desde el ancestro: 0.
- Ninguno de los cambios de main toca agents/system-agent ni sre_quality/.

## Permiso (obligatorio)

El merge necesita confirmación explícita del usuario en TU sesión (rama, SHA de origin/main, número de commits de main
que entran, SHA de HEAD). Sin ella: BLOCKED. El push irá en otra asignación.

## Pasos

1. `git fetch origin` (solo refs; sin pull; árbol sin tocar). Anota el SHA de origin/main (debe ser 5a6ef1a…).
2. Recalcula: commits de main ausentes en la rama (28), ancestro, y ficheros tocados en ambos lados. Si hay solapamiento:
   BLOCKED con la lista (no mergear).
3. Confirmación del usuario en tu sesión.
4. `git merge --no-ff origin/main -m "Merge origin/main into feature/696-sre-response-quality" -m "Refs: #696"`.
   Sin rebase, sin force, sin squash. Si hay conflicto: `git merge --abort` y BLOCKED con la lista.
5. Verificación tras el merge (sin push):
   - Imports: agent, tools_sre_quality, sre_quality.runtime_check y los módulos de sre_quality con /tmp/sre-system-dev-venv.
   - pytest agents/system-agent/tests -q: comparar con 348 passed / 3 fallos previos. Si cambia por algo traído de main:
     lista cada fallo y su origen. NO corrijas.
   - Ficheros que el merge trae en agents/system-agent o sre_quality (esperado: ninguno; confírmalo).
   - Cambios de main en otros agentes: resumen (rutas, cantidad).
6. Entregable: SHA del merge; SHA de origin/main; commits incorporados; ficheros tocados; resultado de imports y pytest.

## Fuera de alcance

- Push (asignación aparte, con su confirmación). PR, ADO, deploy, tags.
- Reinicio de SystemDevAgent (no hace falta si el merge no toca el runtime; confírmalo).
- README.md, .env borrado, ficheros sin rastrear de tools/, specs/ (no tocar).

## Entregable (DONE o BLOCKED)

- Lo indicado arriba. Si BLOCKED: fichero y motivo exacto.
