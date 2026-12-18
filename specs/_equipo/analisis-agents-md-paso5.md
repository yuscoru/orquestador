# Análisis para los AGENTS.md por repo (paso 5)

Fecha: 2026-12-18. Fuente: respuestas `ANSWER` de los workers a `PEND-AGENTSMD-<worker>-1`.
Todo es lectura. No se ha modificado ningún repo. Los datos marcados como [PC] siguen por confirmar.

## 1. Estado de partida

| Repo | Rama | HEAD leído | Árbol | `AGENTS.md` en el índice |
|---|---|---|---|---|
| `soarplus-agentics` | `feature/696-native-offline-evaluation` | `ff8d6ab` | sucio, 122 entradas | no (ignorado) |
| `soarplus-api` | `feature/696-sre-response-quality` | `0f97722` | sucio, 14 entradas | no (sin rastrear) |
| `soarplus-frontend-app1` | `feature/696-sre-response-quality` | `457152a` | sucio solo en sin rastrear | no (sin rastrear) |

## 2. Hallazgos verificados por repo

### agentics
- 72 agentes en `agents/` (con `plantilla-agent/`), 20 servidores MCP en `mcp_servers/` (con `plantilla-mcp/`).
- Cada agente se sirve por A2A desde el runner (`soarplus-runner`). Tarjeta en `/.well-known/agent-card.json`.
- Esquema `AgentEvalResult` v4 con `extra="forbid"`, verificado por tests.
- Python según agente: 53 con `>=3.10`, 13 con `>=3.11`, 1 con `>=3.12`. El venv de `system-agent` usa 3.12.11.
- Tests: `pytest` según el README; para `system-agent`, 348 pasan y 3 fallan (conocidos).
- Sin configuración de lint ni CI.
- 359 commits con `fix` en el asunto. 14 marcadores TODO/FIXME/WORKAROUND/HACK en 8 ficheros.
- **46 ficheros `.env` versionados** (solo rutas, sin valores). No ignorados.

### api
- Capas: `routes/` (24) → `controllers/` (21) → `AWS/` (6) → `utils/models.py`. Autenticación en `utils/auth.py`.
- Descubrimiento de agentes en `lib/agent_discovery.py`.
- OpenAPI con 161 rutas. Grupos `/agents-quality/*`. `/quality/*` ya no existe en `0f97722`.
- Consume DocumentDB, Cognito, S3, OpenSearch, LiteLLM, agentes A2A y la API de Kubernetes.
- Dependen de ella: frontend, `soarplus-runner` y el SDK.
- Python 3.13 en la imagen, 3.12 en el venv local.
- Gestor `uv` con `requirements.txt`. No hay `pyproject` ni lockfile.
- Tests: `python -m unittest discover -s tests`.
- Trampas: `croniter` falta en el venv pese a estar en `requirements.txt`; `maxTimeMS` con código 11601; reverts de consultas de agentes.
- **Clave privada versionada**: `api/certs/clave.key`, en el HEAD y en el historial, sin ignorar.
- **`.env` versionado**: `api/.env`, sin ignorar.

### frontend
- 16 páginas en `src/app/`. `/quality` y `/quality/individual` ya no existen.
- Autenticación: tokens en `localStorage`. Un fallo temporal de refresco no cierra sesión; un rechazo real sí.
- Más de 150 rutas consumidas, agrupadas por familias, con tipos en `src/lib/types.ts` y `api.ts`.
- Next 16.2.3 resuelto (`package.json` dice `^16.1.1`), React 19.2, TypeScript 5.9.3, Zustand 5.0.8.
- Un test puro con `node:test`. No hay script de tests en `package.json`.
- `docs/DESIGN.md` es la norma de diseño vigente.
- Trampas: `.next` como enlace a `/tmp`; `NODE_PATH` para PostCSS; exclusión local de `/.next`.
- Sin `.env` en la raíz. Secretos del cliente (`accessToken`, `refreshToken`, `llm_api_key`) en `localStorage`.
- `api.ts:711` puede volcar un fragmento de respuesta SSE al fallar el parseo.

## 3. Alertas de seguridad consolidadas

| Repo | Fichero | Qué es | Estado |
|---|---|---|---|
| api | `api/certs/clave.key` | clave privada | versionada en HEAD e historial |
| api | `.env` | variables de entorno | versionado, sin ignorar |
| agentics | 46 ficheros `.env` | variables de entorno | versionados, sin ignorar |
| frontend | `localStorage` | tokens y clave de inferencia | en el navegador, sin Git |
| frontend | `api.ts:711` | posible volcado de SSE | revisar |

Sin revisar: el contenido de los `.env`. No se han leído valores. La regla de `AGENTS.md` de agentics
sobre qué variables admiten esos ficheros no está verificada.

## 4. Lo que hay que quitar de los AGENTS.md actuales

- Autoridad basada en la constitución de Spec Kit (`.specify/memory/constitution.md`), en los tres repos.
- Procesos de Spec Kit: `/speckit.*`, `GIT_BRANCH_NAME`, `SPECIFY_FEATURE_DIRECTORY`, `feature-delivery`.
- Referencias a Copilot: `copilot-instructions.md`, `.github/agents/`, `.github/prompts/`.
- Referencias rotas: `tailwind.config.ts` (frontend), `.agents/skills/speckit-*` (agentics no lo tiene).
- Afirmaciones obsoletas: "No automated test suite" (frontend).

## 5. Puntos [PC] que no se han verificado

- Qué documentos de `docs/` están obsoletos (agentics: 30 entradas, 6 mencionan Copilot o Spec Kit).
- Si existen los cuatro documentos que cita el `AGENTS.md` de agentics (líneas 117-119).
- Cuál es la relación entre el lock de agentes y el de la imagen (agentics).
- Política universal de documentación y cobertura de tests (frontend).
- Qué contiene realmente cada `.env` (los tres repos).

## 6. Decisiones que necesito antes del paso 6

1. **Alertas de seguridad**: ¿qué hacemos con la clave privada de la API, con `.env` de la API y con los 46 `.env` de agentics? Mi recomendación es empezar por rotar la clave y sacar los ficheros del índice, sin reescribir el historial. Reescribir el historial requiere tu autorización explícita.
2. **Ubicación de los `AGENTS.md`**: origen único en la orquestación, copiado al arrancar, tal como acordamos.
3. **Alcance de la plantilla**: ¿los tres `AGENTS.md` con todas las secciones, o empezamos por una versión mínima y la ampliamos después?

## 7. Decisión del usuario (2026-12-18)

1. **Alertas de seguridad: no se hace nada por ahora.** Clave privada y `.env` de la API, y 46 `.env`
   de agentics, se quedan como están. Riesgo aceptado por el usuario. Queda registrado aquí y se
   vuelve a plantear si cambia el contexto.
2. **Origen único en la orquestación, copiado al arrancar.** Los `AGENTS.md` por repo se editan en
   `pi/repo-agents/<repo>/AGENTS.md` y el arranque los copia al repo.
3. **Ficheros completos** (las 12 secciones de la plantilla), no versión mínima.
