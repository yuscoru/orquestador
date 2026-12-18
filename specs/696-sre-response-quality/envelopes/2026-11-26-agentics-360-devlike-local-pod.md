# ASSIGN 696-agentics-360 — Pod local tipo DEV: base del lock, deps de main en /tmp/deps, runner de main, código de nuestra rama, dev_pod sin comprobación del runner

mode: IMPLEMENT (montaje local; FASE A sin parar servicios; FASE B con parada y arranque, con permiso)
feature: 696-sre-response-quality
repos: /root/soarplus-agentics (rama feature/696-sre-response-quality, HEAD dcacd60, local),
       /root/soarplus-runner (repo del runner)
delivery: {update_ado: false, commit: true (solo dev_pod.py y tests de integration-pilot si los hay; el resto fuera de git), push: false, create_pr: false, deploy: false}

## Objetivo (acordado con el usuario)

Tener en el pod local un SystemDevAgent con el mismo montaje que DEV:
- Base: venv con el lock de la imagen (`/root/soarplus-infra/containers/adk/requirements.lock`), en /tmp.
- Dependencias del agente: `/tmp/deps`, instaladas con uv desde el pyproject de `main` de system-agent (solo `tiktoken`).
- Runner: `/root/soarplus-runner` en `main`.
- Código del agente: `/root/soarplus-agentics/agents/system-agent` de NUESTRA rama (no se copia).
- PYTHONPATH: `/tmp/deps:/root/soarplus-runner/src:/root/soarplus-agentics/agents/system-agent`; arranque con `python -m system-agent` desde `/root/soarplus-agentics/agents`.
- dev_pod.py sigue publicando el SystemDevAgent como hasta ahora, SIN la comprobación del runner (runner_check, runner_dependencies y verify_post_import).

## FASE A — preparación (sin parar servicios)

A1. Runner en main: `/root/soarplus-runner`.
   - `git fetch origin`. Si falla por credenciales: BLOCKED y avisar al usuario (no usar credenciales de otros repos).
   - Comprueba que el árbol no tiene cambios en ficheros versionados (solo `build/` sin rastrear, que se deja).
   - `git checkout main` y `git pull --ff-only origin main` (solo si es fast-forward). Anota el SHA de main.
   - Requiere permiso del usuario en TU sesión.
A2. Base: `uv venv /tmp/base-venv --python 3.12` (o la versión de la imagen, 3.12.11) y
   `uv pip install -r /root/soarplus-infra/containers/adk/requirements.lock --python /tmp/base-venv/bin/python`.
   Anota el número de paquetes y verifica google-adk 1.27.5, motor 3.7.1, pydantic 2.14.1, litellm 1.82.5.
   Requiere permiso de instalación en TU sesión.
A3. Deps del agente: obtén el pyproject de main sin tocar el árbol:
   `mkdir -p /tmp/sa-main && git -C /root/soarplus-agentics show origin/main:agents/system-agent/pyproject.toml > /tmp/sa-main/pyproject.toml`
   (si origin/main local está desfasado, usa la referencia que el fetch de A1 confirme).
   `uv pip install --target /tmp/deps -r /tmp/sa-main/pyproject.toml`. Anota los paquetes instalados.
   Verifica que en /tmp/deps NO hay soarplus_runner ni a2a-sdk u otras de runner (el runner va por PYTHONPATH).
A4. Verifica el montaje sin arrancar:
   `PYTHONPATH=/tmp/deps:/root/soarplus-runner/src:/root/soarplus-agentics/agents/system-agent /tmp/base-venv/bin/python -c "import soarplus_runner.runner, agent, tools_sre_quality; print('imports OK')"`
   (desde /root/soarplus-agentics/agents).

## FASE B — dev_pod y cambio de servicio (con permiso aparte)

B1. dev_pod.py (specs/.../integration-pilot/, fuera de git): quita SOLO la comprobación del runner:
   - preflight(): no llamar a runner_check() ni runner_dependencies(); quita las condiciones de 'runner_reference_unverified' y 'runner_dependency_errors'. Mantén runtime (check_runtime) y credenciales.
   - launch(): quita `from runner_reference import verify_post_import` y la comprobación que emite runner_unverified. Mantén `from soarplus_runner.runner import run_agent`.
   - Guarda copia previa de dev_pod.py (fuera de git, en .recovery/) y reporta el diff.
   - Si hay tests de dev_pod (integration-pilot/tests), actualízalos SOLO en lo que dependa de la comprobación del runner; no debilites otras aserciones. Reporta cada cambio.
B2. Parada del SystemDevAgent local actual (PID 14961) con permiso (MONGO_URI del entorno de la shell, decisión 306). 3000 y 8000 no se tocan.
B3. Arranque: `cd /root/soarplus-agentics/specs/696-sre-response-quality/integration-pilot` y
   `PYTHONPATH=/tmp/deps:/root/soarplus-runner/src:/root/soarplus-agentics/agents/system-agent PATH=/tmp/base-venv/bin:$PATH python dev_pod.py --serve --api-authorization-verified` con EVAL_SCAN=1000, EVAL_SAMPLE_SIZE=5 y la clave de whois-agent/.env en memoria (sin imprimirla).
   Ajusta el python/PYTHONPATH si dev_pod espera otra ruta; repórtalo.
B4. Readiness: tarjeta /.well-known/agent-card.json HTTP 200 (SystemDevAgent); log sin ERROR/Traceback; verificación de que el módulo cargado viene de /root/soarplus-agentics/agents/system-agent (pista: ruta de __file__ en un log de import o `python -c` con el mismo PYTHONPATH).
   NO lances evaluaciones.

## Reglas

- Nada de copias de runner ni de agentics en /tmp. Solo venv y deps en /tmp.
- No cambiar nuestro código de producto. No push. Sin PR, deploy ni ADO.
- No tocar targets.json, .env ni otros agentes.

## Entregable (DONE o BLOCKED)

- A1: SHA de main del runner, estado del árbol, resultado del fetch.
- A2/A3: paquetes instalados (número y versiones clave); confirmación de que runner no está en /tmp/deps.
- A4: resultado de los imports.
- B1: diff de dev_pod.py (qué líneas se quitaron) y tests tocados.
- B2/B3/B4: PID antiguo y nuevo, comando exacto de arranque, tarjeta, log, origen del módulo.
- Permisos literales del usuario (instalación, parada/arranque con nota de MONGO_URI).
