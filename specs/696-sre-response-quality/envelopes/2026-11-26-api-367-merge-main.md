# ASSIGN 696-api-367 — Merge local de origin/main en feature/696-sre-response-quality (soarplus-api)

mode: IMPLEMENT (merge local; sin push)
feature: 696-sre-response-quality
repo: /root/soarplus-api, rama feature/696-sre-response-quality (HEAD 97d806a, local)
delivery: {update_ado: false, commit: true (solo el commit de merge), push: false, create_pr: false, deploy: false}

## Pasos

1. `git fetch origin` (solo refs). Anota el SHA de origin/main. No uses el origin/main local anterior (32a66529).
2. Calcula: commits de origin/main que no están en la rama; ancestro común; ficheros tocados en AMBOS lados desde el ancestro.
   Si hay solapamiento con ficheros de nuestra rama: BLOCKED con la lista, sin mergear.
3. Árbol con cambios sin commit que NO son de la PR (api/lib/agent_discovery.py, requirements.txt, .gitignore,
   tests/test_agent_registry_discovery.py y ficheros sin rastrear de governance/docs/scripts). No los incluyas, no los
   borres ni los reviertas. Si el merge los necesita tocar: BLOCKED.
4. Confirmación del usuario en tu sesión (rama, SHA de origin/main, número de commits de main que entran, HEAD).
5. `git merge --no-ff origin/main -m "Merge origin/main into feature/696-sre-response-quality" -m "Refs: #696"`.
   Sin rebase, sin force, sin squash. Si hay conflicto: `git merge --abort` y BLOCKED.
6. Verificación sin ejecutar servicios: lista de ficheros que toca el merge; importa los módulos de api que cambien;
   si hay tests ejecutables sin red ni credenciales, dilo (no los fuerces).
7. Entregable: SHA de origin/main, SHA del merge, nº de commits incorporados, ficheros tocados, resultado de la verificación.

Sin push, sin PR, sin deploy.
