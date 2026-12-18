---
name: levantar-stack-local
description: Levantar o reiniciar el stack local SOAR+ (SystemDevAgent 8080, API de monitoring 8000, frontend 3000) orquestando a los workers agentics, api y frontend por pi-link con envoltorios ASSIGN, permisos literales en cada sesión y verificación independiente. Usar cuando el usuario pida levantar, reiniciar o cargar cambios en los servicios locales.
disable-model-invocation: true
---

# Levantar el stack local (`levantar-stack-local`)

Skill de admiral. Coordina el arranque de los tres servicios locales a través de los workers.
Admiral no arranca, para ni instala nada por su cuenta: solo prepara, asigna, decide con el usuario y verifica.

## Fuentes de verdad

- Runbook de agentics: `/root/soarplus-agentics/specs/696-sre-response-quality/integration-pilot/RUNBOOK-LOCAL-POD.md`
  (`rebuild_devlike_env.sh`, preflight sin servir, `start_devlike_local.py restart-NNN`, readiness, parada).
- Envoltorios vigentes en `/root/soarplus-dev-orchestration/specs/696-sre-response-quality/envelopes/`:
  - `2026-12-11-agentics-398-start.md` (SystemDevAgent: instalación, captura, arranque).
  - `2026-12-11-frontend-399-start.md` (frontend 3000, con precondición de árbol modificado).
  - `2026-12-11-api-400-start.md` (API de monitoring 8000).
  - `2026-12-14-agentics-404-restart.md` (reinicio de SystemDevAgent para cargar cambios de código).
- Estado local vigente: `/root/soarplus-dev-orchestration/specs/696-sre-response-quality/LOCAL-SERVICES.md`.
- No usar `RUNBOOK-local-systemdev-api-frontend.md` para el arranque actual: es el perfil antiguo 8001/granted.

## Procesos correctos

| Servicio | Puerto | Proceso | Repo / cwd |
|---|---:|---|---|
| SystemDevAgent | 8080 | `/tmp/base-venv/bin/python` vía `start_devlike_local.py restart-NNN` | `/root/soarplus-agentics` |
| API de monitoring | 8000 | `/root/soarplus-api/.venv/bin/python -B /root/soarplus-dev-orchestration/scripts/run_api_local_monitoring.py` con `API_PORT=8000` | `/root/soarplus-api/api` |
| Frontend | 3000 | `/root/.local/share/pi-node/node-v22.23.3-linux-x64/bin/node node_modules/next/dist/bin/next dev --hostname 127.0.0.1 --port 3000`, `NEXT_PUBLIC_ENDPOINT=http://127.0.0.1:8000`, entorno mínimo | `/root/soarplus-frontend-app1` |

Prohibido: `run_api_local_ui.py`, `run_api_local_granted.py`, perfil 8001/granted, intérprete `.evn` (no existe).

## Paso 0: estado previo (solo lectura, admiral)

Ejecutar `bash /root/soarplus-dev-orchestration/.agents/skills/levantar-stack-local/scripts/estado.sh`.
Comprueba puertos, PIDs, `/tmp` y ramas/HEAD. Con su salida decide:

- Hay un PID vivo en un puerto: el reinicio es parada + arranque. El worker verifica el PID exacto antes de parar. Nunca matar por patrón.
- No hay PID: solo arranque.
- `/tmp` vacío (reinicio del pod): reconstruir `/tmp/base-venv` y `/tmp/deps` para agentics, y `mkdir -p /tmp/soarplus-frontend-next` para el frontend.
- Rama o HEAD de agentics distintos de lo esperado: es una decisión del usuario, no se resuelve sola (ver "Decisiones del usuario").

## Decisiones del usuario (siempre preguntar, en la sesión de admiral)

1. Rama de agentics: `feature/696-sre-response-quality` (9b67033) o la rama actual. Si difiere, el envoltorio no sirve tal cual.
2. Árbol sucio: el frontend y agentics pueden tener cambios sin commitear. El reinicio los carga tal cual; el usuario debe confirmarlo.
3. Captura de jueces: activa o no (`SRE_EVAL_JUDGE_CAPTURE_DIR=/tmp/sre-judge-capture`, datos sensibles).
4. Instalación (rebuild y `git fetch`): autorizar o no.
5. `MONGO_URI` de la shell para SystemDevAgent (decisión 306).

Sin estas respuestas, no se envía ASSIGN de arranque.

## Asignaciones

Un envoltorio por servicio, nuevo en `envelopes/` con fecha y id nuevos. Nunca reutilizar un id.

- Ids por worker: `696-agentics-<n>`, `696-frontend-<n>`, `696-api-<n>`. Ultimos usados: agentics 405, frontend 406, api 407. Siguiente: 408 o el que toque.
- Envoltorio: `mode`, `delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}`, precondiciones, permisos necesarios, pasos, entregable.
- Mensaje `link_send` breve:
  `[ASSIGN id=696-<worker>-<n>]` + modo + ruta del envoltorio + qué permisos pide + "responde [ACK] y luego [DONE] o [BLOCKED]".
- Orden: agentics, frontend y API son independientes y pueden ir en paralelo.
- Cada worker pide sus permisos literales en su propia sesión. El usuario responde allí, no en admiral. Un permiso de una iteración anterior no vale.

## Qué hace cada worker

1. `[ACK]` y preflight sin parar nada.
2. Pide cada permiso literal en su sesión (instalación, captura, arranque, árbol modificado).
3. Sin permiso o con precondición rota: `[BLOCKED]` con paso y causa, sin ejecutar.
4. Con permiso: parada SOLO del PID verificado (SIGTERM), arranque, readiness, `[DONE]` con PID antiguo y nuevo, hora, comando sin secretos, árbol cargado (HEAD, ficheros modificados, mtime máximo) y resultado de readiness.

Readiness por servicio:

- SystemDevAgent: `curl http://127.0.0.1:8080/.well-known/agent-card.json` 200 con `name=SystemDevAgent`; `startup.log` sin ERROR, Traceback ni WARNING.
- API: `GET /health` 200; log sin errores.
- Frontend: `GET /` 200.

## Verificación de admiral (después de cada DONE)

- Repetir `estado.sh`.
- Confirmar que el PID que escucha coincide con el que reporta el worker (`ss -ltnp`).
- Confirmar que el otro servicio no se ha tocado (mismo PID).
- Anotar en el resumen que 200 no certifica funcionalidad, y que no hubo commit, push ni evaluaciones.

## Reglas

- Admiral no lanza ni para servicios. En la primera ronda del 11/12 admiral levantó frontend y API por su cuenta; no volver a hacerlo.
- No hay commit, push, PR, ADO ni deploy salvo autorización expresa y distinta.
- No leer `.env`, ni imprimir la clave de OpenAI, ni abrir capturas de `/tmp/sre-judge-capture`.
- No lanzar evaluaciones ni invocaciones (`/invoke`, cancel, replay).
- No reconstruir `/tmp/base-venv` ni `/tmp/deps` si ya existen; si falta algo, BLOCKED.

## Problemas conocidos

- `git fetch origin` de agentics: fallos de autenticación (dos veces). No reintentar en bucle; usar la referencia local y anotarlo.
- Reinicio del pod: borra `/tmp`, procesos y enlaces de caché. Siempre re-preflight.
- Clave de OpenAI en `/root/soarplus-agentics/agents/whois-agent/.env`, modo 0644 (ISS025 abierto). Usar solo en memoria.
- `createIndexes` al arrancar SystemDevAgent: son no-ops en la DB compartida, no escrituras de datos. Hay que declararlo.
- Entradas inexplicadas en `/tmp/sre-judge-capture` (4 vistas el 14/12, 0 el 15/12). Siguen abiertas.

## Informe final al usuario (admiral)

- Por servicio: PID, puerto, hora, qué árbol carga, resultado de readiness.
- Permisos pedidos y quién los dio (sesión de cada worker).
- Qué quedó BLOCKED y por qué.
- Lo que no se ha hecho: commits, push, evaluaciones.
