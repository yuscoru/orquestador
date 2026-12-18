# ASSIGN 696-agentics-359 — pyproject.toml de system-agent igual que main (sin runner base ni extra evaluation); README alineado; commit local

mode: IMPLEMENT (cambio de empaquetado y documentación; un commit local; sin push)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD a0d8731+merge 4497345, local)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Motivo

El pyproject de la rama añade `soarplus-runner>=0.1.2` a las dependencias base y un extra `evaluation`. Ninguno de los
dos debe llegar a main: el runner lo aporta el clon de runner/src (no debe instalarse en deps, porque sombrearía el
código clonado) y el extra no se instala en DEV (el fetch-code instala solo la base). Las dependencias de evaluación
vienen del lock de la imagen.

## Pasos

1. Preflight: HEAD actual; índice sin staged; anota sha256 de agents/system-agent/pyproject.toml actual.
2. Sustituye agents/system-agent/pyproject.toml por el de origin/main, sin tocar nada más:
   `git checkout origin/main -- agents/system-agent/pyproject.toml`.
   Verifica: `git diff origin/main -- agents/system-agent/pyproject.toml` vacío.
3. README de system-agent (línea ~218): elimina la instrucción de instalar el extra `system-agent[evaluation]`. Sustitúyela
   por una nota breve: las dependencias de evaluación las aporta la imagen (lock de soarplus-infra); el runner se
   clona aparte. No cambies otras secciones.
4. Búsqueda de referencias al extra o a la dependencia del runner en el repo (grep "\[evaluation\]", "soarplus-runner"
   en pyproject, README, tests, scripts del agente). Lista lo que encuentres. NO cambies código; si algo depende del
   extra, repórtalo.
5. Verificación:
   - Imports del agente con el entorno actual (solo para comprobar que el código no dependía del pyproject modificado; si
     el entorno local no basta, repórtalo sin reconstruir nada).
   - pytest agents/system-agent/tests -q: mismo resultado que antes (348 passed / 3 fallos previos). Si algo cambia: lista y para.
6. Commit local: "chore(sre): system-agent pyproject as in main; evaluation deps come from the image" + "Refs: #696".
   Sin push.

## Fuera de alcance

- dev_pod.py y el verificador (fuera de git; se tratan aparte).
- Cualquier cambio en soarplus-kubernetes o soarplus-infra.
- Reinicios, modelos, jueces, DB, .env, secretos.

## Entregable (DONE o BLOCKED)

- sha256 antes/después del pyproject; diff vacío contra origin/main.
- Resultado del README (líneas cambiadas) y de la búsqueda de referencias al extra y al runner.
- Resultado de pytest. SHA del commit.
