# Inventario de referencias a Spec Kit, Copilot y protocolos antiguos

Fecha: 2026-12-17. Paso 3 del plan de implantación de `protocols/flujo-equipo.md`.
Método: solo lectura. Búsqueda de `speckit`, `spec kit`, `.specify`, `GIT_BRANCH_NAME`,
`SPECIFY_FEATURE_DIRECTORY`, `.github/(skills|instructions|agents)`, `copilot`, `feature-delivery`,
`protocols/`, `workflow-state`, `feature-branching` en los tres repos de workers y en la orquestación.
No se ha modificado ningún repositorio de worker.

## 1. Hallazgo principal: las instrucciones que leen los workers no están versionadas

| Repo | `AGENTS.md` | `.specify/` | `.github/` | Motivo |
|---|---|---|---|---|
| `soarplus-agentics` | ignorado (`.gitignore:96`) | ignorado (`.gitignore:92`) | ignorado (`.gitignore:91`) | reglas de `.gitignore` |
| `soarplus-api` | sin rastrear en HEAD | sin rastrear (43 ficheros) | sin rastrear (33 ficheros) | no están en el índice de la rama actual |
| `soarplus-frontend-app1` | sin rastrear en HEAD | sin rastrear (37 ficheros) | sin rastrear (35 ficheros) | no están en el índice de la rama actual |

Consecuencia: las reglas que cada worker lee al arrancar (su `AGENTS.md` de repo) no forman parte del
historial de Git de la rama actual. Si un cambio en esas reglas se pierde, no hay forma de recuperarlo
desde Git. Esto contradice el principio de que el estado vive en Git. Hay que decidir, antes de
reescribir los `AGENTS.md`, dónde se versionan (ver sección 5).

## 2. Referencias vivas por repo

### 2.1 `soarplus-agentics`

| Ruta | Referencias | Clasificación | Acción propuesta |
|---|---|---|---|
| `AGENTS.md` | 24 | autoridad: constitución de Spec Kit, flujo con `feature-delivery`, rama con `GIT_BRANCH_NAME` | reescribir (plantilla por repo) |
| `README.md` | 5 | menciones a Spec Kit | revisar |
| `.specify/` (completo) | ~110 | Spec Kit: constitución, plantillas, scripts `bash/` y `python/sync-ado-status.py`, manifiestos de integración, hook `before_specify` | retirar del flujo; revisar `sync-ado-status.py` antes de borrar |
| `.github/` (completo) | 154 en 34 ficheros | Copilot: `copilot-instructions.md`, `agents/`, `instructions/`, `prompts/`, `skills/feature-delivery` | retirar del flujo; `feature-delivery` se sustituye |
| `docs/` | 35 en 7 ficheros | documentación técnica con referencias a Spec Kit o a Copilot | revisar uno a uno |
| `.agents/tools/` | 2 | `harvester_client.py`, `mem-tracker.py` | revisar (no es Spec Kit) |
| `.agents/mem-logs/` | 2 | registros de memoria | sin acción |
| `specs/696-sre-response-quality/` (historial) | 14 | historial de la feature | no tocar |

Referencias rotas: `.agents/skills/speckit-*` no existe en este repo, pero el `AGENTS.md` del equipo
dice que se use "where the repository has them".

### 2.2 `soarplus-api`

| Ruta | Referencias | Clasificación | Acción propuesta |
|---|---|---|---|
| `AGENTS.md` | 23 | autoridad: constitución, `copilot-instructions.md`, `instructions/*`, flujo de Spec Kit | reescribir |
| `.agents/skills/speckit-*` (9 skills) | 9 a 27 cada una | skills de Spec Kit instaladas | retirar del flujo |
| `.specify/` | sin rastrear | Spec Kit completo | retirar del flujo |
| `.github/` | sin rastrear, 155 referencias | Copilot completo | retirar del flujo |
| `docs/` | 1 | revisar | revisar |

### 2.3 `soarplus-frontend-app1`

| Ruta | Referencias | Clasificación | Acción propuesta |
|---|---|---|---|
| `AGENTS.md` | 23 | autoridad: constitución, Spec Kit, `feature-development` | reescribir |
| `.specify/` (incluye `extensions/git/` con el hook de rama) | sin rastrear | Spec Kit, con la creación automática de rama | retirar del flujo |
| `.github/` | sin rastrear, 146 referencias | Copilot completo | retirar del flujo |

### 2.4 Orquestación (`soarplus-dev-orchestration`)

| Ruta | Estado | Acción propuesta |
|---|---|---|
| `.specify/` (38 ficheros versionados) | Spec Kit | retirar del flujo |
| `.github/agents/` (37 ficheros versionados) | agentes de Copilot (`admiral.agent.md`, `captain.agent.md`, etc.) | retirar del flujo |
| `.pi/prompts/speckit.*` (9 ficheros) | comandos de Spec Kit | retirar del flujo |
| `.agents/skills/ado-work-items/` | skill propia de ADO | **conservar** |
| `.agents/skills/levantar-stack-local/` | skill propia de operación | **conservar** |
| `protocols/*.md` (8 ficheros) | protocolos antiguos | archivar; `flujo-equipo.md` los sustituye |
| `pi/team.md`, `pi/roles/*.md` | ya ajustados en el paso 2 | revisar al relanzar los roles |
| `pi/team-config/*/AGENTS.md` | plantillas antiguas de los `AGENTS.md` generados | revisar en el paso 4 |

## 3. Referencias en código y tests

| Repo | Ficheros de código o test con referencias | Qué son |
|---|---|---|
| `soarplus-agentics` | 14 | mayormente scripts de `.specify/` y `.agents/tools/` |
| `soarplus-api` | 7 | revisar cuáles citan Spec Kit en comentarios o rutas |
| `soarplus-frontend-app1` | 8 | revisar; probablemente comentarios y scripts |

Estas referencias no bloquean nada, pero conviene revisarlas antes de retirar `.specify/`, porque
algunos scripts pueden estar siendo usados.

## 4. Referencias rotas o inconsistentes

- `.agents/skills/speckit-*` citado en el `AGENTS.md` del equipo, pero ausente en `soarplus-agentics`.
- `GIT_BRANCH_NAME` y `SPECIFY_FEATURE_DIRECTORY` en los `AGENTS.md` de los repos, en `pi/roles/admiral.md`
  (ya retirado en el paso 2) y en `protocols/feature-branching.md`.
- `protocols/workflow-state.md` citado desde `pi/roles/admiral.md` (línea de registro de asignaciones).
  Ya no es la referencia del flujo, pero sigue citado.

## 5. Decisiones que necesito antes del paso 4

1. **Dónde se versionan los `AGENTS.md` de los repos.** Tres opciones:
   - Commitearlos en la rama de la feature de cada repo (quedan en Git, pero cambian con cada feature).
   - Dejarlos fuera de Git y mantenerlos solo en la orquestación, copiados a cada repo al arrancar.
   - Versionarlos en una rama propia de configuración por repo, que no se mezcle con las features.
   Mi recomendación es la segunda: un único origen en la orquestación, con versión, y que el arranque
   copie la versión vigente al repo. Así no dependen de la rama de cada feature.
2. **Qué hacer con `.specify/` y `.github/` en los repos.** Propuesta: retirarlos del flujo, sin
   borrarlos todavía. Primero se revisa `sync-ado-status.py`, que podría servir para el espejo de ADO.
3. **Archivar o borrar los protocolos antiguos.** Propuesta: archivar en `protocols/archivo/`.

## 6. Próximo paso

Paso 4: plantilla de `AGENTS.md` por repo, con las decisiones de la sección 5 aplicadas.
