# Captura de AppDetails para la evaluación nativa: tareas runner y evaluación

Fecha: 2026-12-02 · Feature: 696-sre-response-quality · Estado: **propuesta para refinamiento técnico**

> **Revisión 2026-12-03:** el análisis consolidado y las cautelas para implementar el consumidor están en
> [EVALUATION-NATIVE-REVIEW.md](./EVALUATION-NATIVE-REVIEW.md). Los anexos de código son ilustrativos,
> no una implementación validada; en particular, la selección de una Task con varias invocaciones y
> la política de redacción requieren decisión y pruebas.

> **Cambio de alcance.** Sustituye la decisión registrada en
> [NATIVE-EVAL-SIMPLIFICATION.md](./NATIVE-EVAL-SIMPLIFICATION.md) («Current AppDetails scope clarified by
> user», 2026-11-05: «AppDetails NO es requisito… ni motivo para tocar el runner»). El usuario decide
> ahora capturar AppDetails en el runtime, **sin colección nueva**, guardándolos en el documento de
> sesión ADK.

Verificado contra: `google-adk==1.27.5` (versión fijada en `soarplus-runner/pyproject.toml`),
`adk-extra-services==0.1.7`, `soarplus_runner/runner.py` y una sesión multiagente real de
`adk_sessions.sessions` (lectura estructural, sin valores).

---

## 1. Qué es AppDetails y para qué lo queremos

`AppDetails` es el modelo de ADK que describe **qué veía cada agente** cuando se ejecutó:

```python
AppDetails(agent_details={
  "<nombre ADK del agente>": AgentDetails(
      name="<nombre ADK del agente>",
      instructions="<system instruction que recibió el LLM>",
      tool_declarations=[genai.types.Tool, ...],   # herramientas que el LLM tenía disponibles
  )
})
```

El evaluador de ADK lo recibe dentro de cada `Invocation` (`invocation.app_details`) y **solo lo usa
como contexto en el prompt del juez**. No lo puntúa:

| Métrica (ADK 1.27.5) | Uso de AppDetails | Sin AppDetails |
|---|---|---|
| `hallucinations_v1` | `Developer instructions` de todos los agentes y las tool declarations sirven de *grounding*: una afirmación respaldada por la instrucción no es alucinación | instrucciones vacías, `"Agent has no tools."` |
| `rubric_based_final_response_quality_v1` | `<developer_instructions>` del **autor del primer evento** y tool declarations | vacío |
| `rubric_based_tool_use_quality_v1` | tool declarations: ¿eligió la herramienta adecuada **entre las disponibles**? | `"Agent has no tools."` |

**Destino de esta información.** La captura tiene dos objetivos en la evaluación (§5 y Anexo B):

1. **Dar contexto a las métricas que ya usamos** (`hallucinations_v1` y
   `rubric_based_final_response_quality_v1`): el juez conocerá las instrucciones reales y todas las
   tools disponibles, no solo las observadas.
2. **Incorporar una métrica nueva basada en rúbricas**, `rubric_based_tool_use_quality_v1`. Evalúa si
   el agente eligió y usó bien las herramientas **entre las que tenía disponibles**. Sin el inventario
   real de tools no tiene sentido, porque el juez solo vería las que se usaron.

**Por qué hay que guardarlo.** ADK Web no lo guarda: vuelve a ejecutar el agente con un plugin
(`_RequestIntercepterPlugin`) que captura el `LlmRequest` en memoria y lo descarta al terminar.
Nosotros evaluamos ejecuciones reales ya terminadas, sin volver a ejecutarlas. El `LlmRequest` ya no
existe y en DocumentDB solo hay eventos (respuestas). Hoy `build_app_details` declara solo las tools
**observadas**, así que el juez no sabe qué otras tenía el agente ni qué instrucciones seguía.
Reconstruirlo desde el código actual daría la versión equivocada, y las tools de MCP se resuelven en
tiempo de ejecución.

## 2. A qué va asociado cada AppDetails (modelo mental)

**Unidad de asociación: `(invocation_id, nombre ADK del agente)`.**

- **Sesión ADK** (`adk_sessions.sessions`, `id = contextId` A2A): la comparten el orquestador y los
  subagentes A2A (el runner "reclama" la sesión). Contiene `events[]` de varias invocaciones.
- **Invocación** (`event.invocation_id`): una llamada a `runner.run_async`. Cada proceso de agente
  que atiende una Task A2A abre **su propia** invocación sobre la sesión compartida.
- **Agente** (`event.author` = `agent.name` de ADK, p. ej. `DocxGeneratorAgent`; **no** el `app_name`
  `docx-generator-agent`): dentro de una invocación puede haber varios agentes si hay sub_agents
  locales (`transfer_to_agent`). Por eso la clave es doble.
- **Task A2A** (`a2a_tasks.tasks`): hoy **no guarda el `invocation_id`**. La evaluación lo deduce por
  coincidencia exacta del texto de la consulta dentro de la ventana temporal
  (`native_recovery.recover_native_task`), con fallos `native_invocation_ambiguous`. La tarea R2 lo
  resuelve.

Ejemplo real (sesión `cf9bd6d8…`, 26 eventos, 6 invocaciones):

```
Sesión cf9bd6d8 (= contextId)
├─ inv0  CallAgentOrchestrator   ← Task 41e4… (orquestador)  → AppDetails{CallAgentOrchestrator}
├─ inv1  websearch_agent         ← Task …     (subagente)    → AppDetails{websearch_agent}
├─ inv2  websearch_agent         ← Task …                    → AppDetails{websearch_agent}
├─ inv3  websearch_agent         ← Task …                    → AppDetails{websearch_agent}
├─ inv4  DocxGeneratorAgent      ← Task b1ad…                → AppDetails{DocxGeneratorAgent}
└─ inv5  ArtifactPublisherAgent  ← Task 85ac…                → AppDetails{ArtifactPublisherAgent}
```

Cadena completa en la evaluación:

```
Task.id ──metadata.adk_invocation_ids (R2)──► invocation_id
Task.contextId ─────────────────────────────► sesión
sesión.eval_app_details.by_invocation[invocation_id] ──► {author: def_hash}
sesión.eval_app_details.definitions[def_hash] ─────────► instrucción + tools
                                                          │
                              AppDetails de esa Invocation ◄┘
```

`inv1`, `inv2` e `inv3` del mismo agente apuntan al **mismo** `def_hash` si su instrucción y sus tools
no cambiaron, así que la definición se guarda una sola vez por sesión.

---

## 3. Tarea R1 · runner: capturar AppDetails por invocación y agente

**Repositorio:** `soarplus-runner` · **Implementación de referencia:** [Anexo A](#anexo-a--código-de-ejemplo-runner-tareas-r1-y-r2) (A.1–A.2c)

**Qué.** Un plugin ADK (`before_model_callback`) que, en la primera llamada al LLM de cada
`(invocation_id, agente)`, captura del `LlmRequest` la system instruction y las tool declarations y
las guarda redactadas en el campo `eval_app_details` del documento de sesión ADK
(`adk_sessions.sessions`). No se crea ninguna colección y no cambia el guardado de `events[]`.

**Para qué.** Que la evaluación offline construya `Invocation.app_details` con lo que vio realmente el
modelo, igual que ADK Web en vivo (§1). Sirve para dar contexto a las métricas actuales y habilita
`rubric_based_tool_use_quality_v1`.

**Requisitos clave**:
1. **Clave de asociación:** `by_invocation.<invocation_id>.<agent_name> → def_hash`.
   `agent_name` debe ser `callback_context.agent_name`, que coincide con `event.author`. Las
   definiciones se guardan una sola vez por sesión en `definitions.<def_hash>`. El esquema está en A.3.
2. **Redacción** antes de persistir: secretos del `state` (`scrub_text` +
   `collect_secret_values`) e identidad (`email`, `name`, `username`, `user_id`).
3. **`tools_json` como string JSON**, no como subdocumento: los esquemas MCP llevan claves con `$` y
   `.` que DocumentDB rechaza o que el saneado del runner corrompería.
4. **Escritura** con un único `$set` atómico sobre la colección real
   (`self.session_service.sessions`), como mucho una vez por `(invocation, agente)`.
5. **Nunca afecta al agente:** errores y timeouts se registran en el log y se ignoran.
   `matched_count == 0` (`AgentTool` anidado con sesión en memoria) se ignora sin error.
6. **Obligatorio:** descartar `eval_app_details` en las **dos ramas** de
   `_cross_agent_get_session` (A.2b). `Session` de ADK usa `extra='forbid'`; sin este cambio,
   **ningún agente podrá cargar sesiones**. Además, proyectar el campo fuera en la hidratación (A.2c).

**Criterios de aceptación** (tests en `soarplus-runner/tests/`, sin red ni Mongo real):
1. Orquestador + subagente A2A en la misma sesión → una entrada por invocación en `by_invocation`, y
   cada `agent_name` coincide con el `author` de sus eventos.
2. `tools_json` contiene **todas** las tools ofrecidas al LLM, incluidas las de MCP, y se puede
   cargar con `types.Tool.model_validate`.
3. Ningún secreto ni dato de identidad del `state` aparece en `instruction` (test con valores
   centinela).
4. Una sesión con `eval_app_details` se recarga sin error por ambas ramas de
   `_cross_agent_get_session`.
5. Un fallo de escritura o una sesión inexistente no cambia el resultado del agente.
6. Varias llamadas al LLM de la misma `(invocation, agente)` → una sola escritura.

**Fuera de alcance:** rellenar sesiones históricas (imposible), cambiar la retención de 30 días,
migrar a ADK 2.x.

---

## 4. Tarea R2 · runner: guardar el `invocation_id` en la Task A2A

**Repositorio:** `soarplus-runner` · **Tamaño:** pequeño · **Implementación de referencia:** Anexo A.2d

**Qué.** Añadir a `a2a_tasks.tasks` el campo `metadata.adk_invocation_ids`: la lista, sin
duplicados, de los `invocation_id` generados al procesar la Task. Es una lista porque cada mensaje
nuevo (`input-required`) abre otra invocación.

**Para qué.** Enlazar de forma exacta una Task con sus eventos y su AppDetails. Sustituye la
heurística actual de `native_recovery`, que compara texto dentro de una ventana de tiempo y falla con
`native_invocation_ambiguous`.

**Requisito clave.** El id debe escribirse en la copia **en memoria** de `task.metadata`. El `save()`
terminal hace `$set` del metadata desde memoria y borraría un valor escrito solo en la BD.

**Criterios de aceptación:**
1. Toda Task completada tiene `metadata.adk_invocation_ids` no vacío.
2. Cada id existe en `events[].invocation_id` de la sesión cuyo `id` es el `contextId` de la Task.
3. El campo se conserva después del `save()` terminal.

---

## 5. Lado evaluación · system-agent (`soarplus-agentics`)

Se implementa **después** de R1/R2 y es compatible con sesiones que no tengan los campos nuevos.
Código de referencia en el [Anexo B](#anexo-b--destino-de-la-información-evaluación-system-agent-referencia).

| # | Dónde | Cambio |
|---|---|---|
| E1 | `sre_quality/extraction/native.py` · `SESSION_PROJECTION` | Añadir `"eval_app_details": 1`. |
| E2 | `sre_quality/extraction/native_recovery.py` · `recover_native_task` | Si la Task trae `metadata.adk_invocation_ids`, seleccionar esa invocación directamente. Si no, mantener la heurística actual. Registrar en la procedencia qué vía se usó (`invocation_source: "task_metadata" \| "text_match"`). |
| E3 | nuevo `sre_quality/extraction/app_details.py` | `resolve_app_details(session_doc, invocation_id) -> Optional[AppDetails]`: lee `by_invocation[invocation_id]` y, para cada `author → def_hash`, resuelve `definitions[def_hash]` y construye `AgentDetails(name=author, instructions=instruction, tool_declarations=[Tool.model_validate(t) for t in json.loads(tools_json)])`. Si falta algo, la versión no es conocida o el JSON no es válido, devuelve `None` con un código de motivo; **nunca inventa una definición**. |
| E4 | `sre_quality/contract.py` · `Execution` | Campos nuevos: `app_details: Optional[dict]` (el `AppDetails` serializado) y `app_details_source: "snapshot" \| "observed"`. |
| E5 | `sre_quality/evaluation/scoring.py` · `build_invocations` / `build_invocation_events` | Con snapshot: usar ese `AppDetails` **y** poner como `author` de cada `InvocationEvent` el `record["author"]` real (ya lo aporta `native_recovery`) en lugar de `agent_name=target`. Sin snapshot: comportamiento actual (`build_app_details` con lo observado). |
| E6 | perfiles y calibración | El juez recibe más contexto, así que las puntuaciones pueden cambiar. Versionar la evidencia (p. ej. `EVIDENCE_VERSION`/fingerprint incluye `app_details_source`), no mezclar ventanas `snapshot` y `observed` en la misma comparación, y recalibrar umbrales sobre una ventana con snapshot. |
| E7 | tests | Sesión de prueba con `eval_app_details` (orquestador + subagente); `resolve_app_details` con datos completos, sin hash, con JSON corrupto y con `schema_version` desconocida; `build_invocations` con autores reales y `rubric_based_final_response_quality_v1` sin `ValueError`. |

**Por qué E5 es obligatorio.** `rubric_based_final_response_quality_v1` (1.27.5) ejecuta
`app_details.get_developer_instructions(invocation_events[0].author)`, que lanza
`ValueError("… not found in the agentic system")` si ese `author` no es una clave de
`agent_details`. Las claves del snapshot son nombres ADK (`DocxGeneratorAgent`), pero hoy
`build_invocation_events` pone `author=target` (`docx-generator-agent`). Si solo se cambia
AppDetails, la métrica falla.

**Qué AppDetails recibe cada evaluación:**
- **Evaluación de una Task** (lo que se hace hoy): solo `by_invocation[<invocación de esa Task>]`.
  Normalmente es un agente, o varios si hay sub_agents locales.
- **Evaluación end-to-end de la sesión** (futuro, requiere ADK 2.x para
  `rubric_based_multi_turn_trajectory_quality_v1`): unión de los `agent_details` de todas las
  invocaciones de la sesión.

---

## 6. Orden, dependencias y decisiones abiertas

```
R1 (runner AppDetails) ──┐
                          ├──► E1–E7 (evaluación) ──► recalibración
R2 (runner invocation)  ──┘
```

R1 y R2 son independientes y pueden entregarse por separado. E2 depende de R2; E3–E5 dependen de R1.

| Decisión | Propuesta | Quién decide |
|---|---|---|
| `Runner(plugins=…)` o `App(plugins=…)` | `Runner(plugins=…)`, el cambio mínimo en 1.27.5 | equipo runner |
| Redactar identidad (email/nombre) en la instrucción | Sí: el juez es externo y no necesita identidad | producto/seguridad |
| Incorporar ya `rubric_based_tool_use_quality_v1` | Después de E1–E7 y de la recalibración | usuario |
| Escritura síncrona con timeout o en segundo plano | En segundo plano, con log de errores | equipo runner |

Riesgo relacionado, fuera de estas tareas: hay credenciales en claro en
`a2a_tasks.tasks.history[].extensions[]` (extensión `session_state`) y en
`adk_sessions.sessions.state`. Requiere una tarea de seguridad propia.

---

## Anexo A · Código de ejemplo (runner, tareas R1 y R2)

> **Código ilustrativo.** Está adaptado al código real del runner y a ADK 1.27.5, pero **no se ha
> ejecutado**. Sirve para fijar el *qué* y el *dónde*; el equipo runner decide la implementación final
> y la valida con tests.

**Qué se toca y qué no en DocumentDB.** No cambia el guardado de eventos
(`_atomic_append_event` y su `$push` de `events[]`). Sí hay dos cambios relacionados con DocumentDB:

1. **Escritura nueva.** El plugin hace un `$set` propio de `eval_app_details` sobre el mismo
   documento de sesión.
2. **Lectura de sesión (obligatorio).** `_cross_agent_get_session` hace `Session(**doc)` y ADK no
   admite campos desconocidos (`extra='forbid'`). Si no se descarta `eval_app_details`, ningún agente
   podrá cargar sesiones.

### A.1 Plugin: archivo nuevo `soarplus_runner/app_details_plugin.py`

```python
import asyncio
import hashlib
import json
import logging
import time
from typing import Any

from google.adk.agents.callback_context import CallbackContext
from google.adk.models.llm_request import LlmRequest
from google.adk.plugins.base_plugin import BasePlugin
from google.genai import types

from .redaction import collect_secret_values, scrub_text

logger = logging.getLogger(__name__)

SCHEMA_VERSION = 1
FIELD = "eval_app_details"
IDENTITY_KEYS = ("email", "name", "username", "user_id")
WRITE_TIMEOUT_S = 2.0


class AppDetailsSnapshotPlugin(BasePlugin):
    """Guarda lo que vio el LLM (instrucción + tools) por (invocation_id, agente)."""

    def __init__(self, *, sessions_collection, app_name: str, runtime: dict[str, str]):
        super().__init__(name="app_details_snapshot")
        self._sessions = sessions_collection          # colección real (motor), no la sesión precargada
        self._app_name = app_name
        self._runtime = runtime
        self._seen: dict[tuple[str, str], str] = {}   # (invocation_id, agent_name) -> def_hash
        self._pending: set[asyncio.Task] = set()

    async def before_model_callback(
        self, *, callback_context: CallbackContext, llm_request: LlmRequest
    ) -> None:
        try:
            self._capture(callback_context, llm_request)
        except Exception as exc:  # nunca rompe la ejecución del agente
            logger.warning("app_details snapshot skipped: %s", type(exc).__name__)
        return None  # no modifica el LlmRequest

    async def after_run_callback(self, *, invocation_context) -> None:
        # Espera (acotado) a las escrituras pendientes antes de cerrar la ejecución.
        if self._pending:
            await asyncio.wait(set(self._pending), timeout=WRITE_TIMEOUT_S)

    def _capture(self, ctx: CallbackContext, llm_request: LlmRequest) -> None:
        invocation_id = ctx.invocation_id
        agent_name = ctx.agent_name                       # == event.author
        session_id = ctx._invocation_context.session.id   # == contextId A2A
        state = ctx.state.to_dict()

        instruction = _redact(_instruction_text(llm_request), state)
        tools_json = json.dumps(
            [t.model_dump(mode="json", exclude_none=True)
             for t in (llm_request.config.tools or []) if isinstance(t, types.Tool)],
            sort_keys=True,
        )
        model = llm_request.model or ""
        def_hash = hashlib.sha256(json.dumps(
            {"agent_name": agent_name, "instruction": instruction,
             "tools_json": tools_json, "model": model},
            sort_keys=True,
        ).encode()).hexdigest()

        key = (invocation_id, agent_name)
        previous = self._seen.get(key)
        if previous == def_hash:
            return                                    # ya escrito: una escritura por clave
        if previous is not None:                      # cambió dentro de la invocación
            logger.warning("app_details varied: inv=%s agent=%s", invocation_id, agent_name)
            self._schedule(session_id, {f"{FIELD}.varied.{invocation_id}.{agent_name}": True})
            return                                    # se conserva la primera
        self._seen[key] = def_hash

        self._schedule(session_id, {
            f"{FIELD}.schema_version": SCHEMA_VERSION,
            f"{FIELD}.definitions.{def_hash}": {
                "agent_name": agent_name,
                "app_name": self._app_name,
                "model": model,
                "instruction": instruction,
                "tools_json": tools_json,      # string: evita $ref/$defs y claves con "."
                "captured_at": time.time(),
                "runtime": self._runtime,
            },
            f"{FIELD}.by_invocation.{invocation_id}.{agent_name}": def_hash,
        })

    def _schedule(self, session_id: str, fields: dict[str, Any]) -> None:
        task = asyncio.create_task(self._write(session_id, fields))
        self._pending.add(task)
        task.add_done_callback(self._pending.discard)

    async def _write(self, session_id: str, fields: dict[str, Any]) -> None:
        try:
            result = await asyncio.wait_for(
                self._sessions.update_one({"id": session_id}, {"$set": fields}),
                timeout=WRITE_TIMEOUT_S,
            )
            if result.matched_count == 0:
                # Ejecución anidada de AgentTool (sesión en memoria): se ignora.
                logger.debug("app_details: session %s not persisted, skipped", session_id)
        except Exception as exc:
            logger.warning("app_details write failed: %s", type(exc).__name__)


def _instruction_text(llm_request: LlmRequest) -> str:
    si = llm_request.config.system_instruction
    if si is None:
        return ""
    if isinstance(si, str):
        return si
    parts = si.parts if isinstance(si, types.Content) else (si if isinstance(si, list) else [si])
    return "\n".join(
        p if isinstance(p, str) else (getattr(p, "text", None) or "") for p in parts or []
    )


def _redact(text: str, state: dict[str, Any]) -> str:
    text = scrub_text(text, collect_secret_values(state))
    for key in IDENTITY_KEYS:
        value = state.get(key)
        if isinstance(value, str) and len(value) >= 3:
            text = text.replace(value, f"<redacted:{key}>")
    return text
```

### A.2 Cambios en `soarplus_runner/runner.py`

**a) Registrar el plugin al crear el `Runner`** (≈ l. 1570). `self.session_service` es el
`MongoSessionService` real, y su `.sessions` es la colección `adk_sessions.sessions`:

```python
snapshot_plugin = AppDetailsSnapshotPlugin(
    sessions_collection=self.session_service.sessions,
    app_name=self.app_name,
    runtime={"runner_version": RUNNER_VERSION, "adk_version": google.adk.__version__},
)
runner = Runner(
    agent=agent_for_run,
    session_service=override_session_service,
    artifact_service=artifact_service,
    app_name=self.app_name,
    plugins=[snapshot_plugin],
)
```

`RUNNER_VERSION` hoy no existe: hay que definirlo (p. ej. con
`importlib.metadata.version("soarplus-runner")`).

**b) Descartar el campo al cargar la sesión (obligatorio).** En `_cross_agent_get_session`
(≈ l. 553–600), sustituir los dos bloques de `pop` por un helper común:

```python
_NON_SESSION_FIELDS = ("_id", "agent_history", "last_update_time", "_version", "eval_app_details")


def _to_session(doc: dict) -> Session:
    for key in _NON_SESSION_FIELDS:
        doc.pop(key, None)
    return Session(**doc)

# rama 1:  return _to_session(doc)
# rama 2:  return _to_session(cross_agent_doc)
```

**c) Proyección en la hidratación** (≈ l. 1282), que solo usa `state`:

```python
await sessions.find_one({"id": session_id}, {"eval_app_details": 0})
```

**d) R2: `invocation_id` en la Task.** En el bucle de `runner.run_async(...)` (≈ l. 1804), guardar el
id en la copia **en memoria** del metadata de la Task, para que sobreviva al `save()` terminal:

```python
async for event in runner.run_async(new_message=user_content, user_id=session_id, session_id=session_id):
    ids = task.metadata.setdefault("adk_invocation_ids", [])
    if event.invocation_id and event.invocation_id not in ids:
        ids.append(event.invocation_id)
    ...
```

Si la Task no está accesible en ese punto, el equipo debe pasarla o devolver el id al llamador.

### A.3 Resultado en el documento de sesión

`events[]` no cambia; se añade `eval_app_details`:

```json
{
  "id": "cf9bd6d8-…",
  "app_name": "…",
  "state": { "…": "…" },
  "events": [ "…" ],
  "eval_app_details": {
    "schema_version": 1,
    "definitions": {
      "9f2c…": {
        "agent_name": "DocxGeneratorAgent",
        "app_name": "docx-generator-agent",
        "model": "openai/gpt-5",
        "instruction": "Eres un agente que genera documentos… usuario <redacted:email> …",
        "tools_json": "[{\"function_declarations\":[{\"name\":\"generate_docx\",…}]}]",
        "captured_at": 1796216552.71,
        "runtime": {"runner_version": "x.y.z", "adk_version": "1.27.5"}
      }
    },
    "by_invocation": {
      "e-4b1a…": {"DocxGeneratorAgent": "9f2c…"},
      "e-77d0…": {"ArtifactPublisherAgent": "a01e…"}
    }
  }
}
```

Y en la Task (`a2a_tasks.tasks`):

```json
{ "id": "b1ad…", "contextId": "cf9bd6d8-…", "metadata": { "agent": "docx-generator-agent", "adk_invocation_ids": ["e-4b1a…"], "…": "…" } }
```

---

## Anexo B · Destino de la información: evaluación (system-agent, referencia)

> **No forma parte de las tareas del runner.** Muestra en qué se convierte la información capturada
> (tareas E1–E7 de §5), para entender por qué se pide. Es código ilustrativo y no se ha ejecutado.

### B.1 Del documento de sesión a `AppDetails`: `sre_quality/extraction/app_details.py` (nuevo)

```python
import json
from typing import Any, Optional

from google.adk.evaluation.app_details import AgentDetails, AppDetails
from google.genai import types

SUPPORTED_SCHEMA = 1


def resolve_app_details(
    session_doc: dict[str, Any], invocation_id: str
) -> tuple[Optional[AppDetails], Optional[str]]:
    """Devuelve (AppDetails, None) o (None, motivo). Nunca inventa definiciones."""
    block = session_doc.get("eval_app_details")
    if not block:
        return None, "snapshot_missing"            # sesión anterior al despliegue
    if block.get("schema_version") != SUPPORTED_SCHEMA:
        return None, "snapshot_unknown_schema"
    by_agent = (block.get("by_invocation") or {}).get(invocation_id)
    if not by_agent:
        return None, "snapshot_invocation_missing"

    definitions = block.get("definitions") or {}
    agent_details: dict[str, AgentDetails] = {}
    for author, def_hash in by_agent.items():
        definition = definitions.get(def_hash)
        if definition is None:
            return None, "snapshot_definition_missing"
        try:
            tools = [types.Tool.model_validate(t) for t in json.loads(definition["tools_json"])]
        except (KeyError, TypeError, ValueError):
            return None, "snapshot_tools_invalid"
        agent_details[author] = AgentDetails(
            name=author,
            instructions=definition.get("instruction", ""),
            tool_declarations=tools,
        )
    return AppDetails(agent_details=agent_details), None
```

### B.2 Selección de la invocación de la Task (`native_recovery.py`)

```python
invocation_ids = (task_doc.get("metadata") or {}).get("adk_invocation_ids") or []
if len(invocation_ids) == 1:
    invocation_id, invocation_source = invocation_ids[0], "task_metadata"
elif len(invocation_ids) > 1:
    raise NotImplementedError("Política de múltiples invocaciones pendiente")
else:
    invocation_id, invocation_source = match_by_text_and_time(...), "text_match"  # heurística actual
```

Es pseudocódigo: también hay que verificar que el ID pertenece a la sesión y a la Task. Si la Task
tiene varias invocaciones (por `input-required`), el criterio de cuál evaluar, o si se evalúan todas,
se decide en E2; no se debe elegir la última sin una política aprobada.

### B.3 Construcción de la `Invocation` (`scoring.build_invocations`)

```python
app_details, reason = resolve_app_details(session_doc, invocation_id)
if app_details is not None:
    # Autor = nombre ADK real (record["author"]), no el target: lo exige
    # get_developer_instructions() en rubric_based_final_response_quality_v1.
    events = [InvocationEvent(author=r["author"], content=r["content"]) for r in records]
    app_details_source = "snapshot"
else:
    events = build_invocation_events(records, agent_name=target)   # comportamiento actual
    app_details = build_app_details(...)                           # solo tools observadas
    app_details_source = "observed"

invocation = Invocation(
    invocation_id=invocation_id,
    user_content=user_content,
    final_response=final_response,
    intermediate_data=InvocationEvents(invocation_events=events),
    app_details=app_details,
)
```

`app_details_source` se guarda en la evidencia, para no mezclar en una misma comparación ejecuciones
evaluadas con snapshot y con lo observado.

### B.4 Métricas: contexto para las actuales y una nueva de rúbricas

```python
from google.adk.evaluation.eval_metrics import (
    EvalMetric,
    JudgeModelOptions,
    RubricsBasedCriterion,
)
from google.adk.evaluation.eval_rubrics import Rubric, RubricContent
from google.adk.evaluation.rubric_based_tool_use_quality_v1 import (
    RubricBasedToolUseV1Evaluator,
)

tool_use_rubrics = [
    Rubric(
        rubric_id="seleccion_adecuada",
        rubric_content=RubricContent(
            text_property="El agente selecciona herramientas adecuadas cuando son necesarias."
        ),
        type="TOOL_USE_QUALITY",
    ),
]

criterion = RubricsBasedCriterion(
    threshold=0.8,  # Ejemplo; requiere calibración.
    judge_model_options=JudgeModelOptions(
        judge_model="openai/gpt-5",  # Ejemplo; usar el modelo configurado en SOAR+.
        num_samples=3,  # Ejemplo; decidir por separado del número de ejecuciones.
    ),
    rubrics=tool_use_rubrics,
)
evaluator = RubricBasedToolUseV1Evaluator(EvalMetric(
    metric_name="rubric_based_tool_use_quality_v1",
    threshold=0.8,
    criterion=criterion,
))

# En una función async, con una Invocation histórica validada y AppDetails fiable:
result = await evaluator.evaluate_invocations(
    actual_invocations=[invocation], expected_invocations=None
)
```

Otras rúbricas posibles, a definir por agente o familia: argumentos coherentes con la petición,
uso de resultados previos cuando corresponde y ausencia de llamadas redundantes. Deben permitir
que no se usen herramientas cuando no sean necesarias.

Notas:
- Clase y estructura del criterio comprobadas contra el código fuente de ADK 1.27.5; el ejemplo
  no se ha ejecutado. Para integrar la métrica, seguir también el tracking, la concurrencia y la
  gestión de fallos de `scoring_run.py`.
- Propuesta para revisión: calcular la métrica solo con snapshot fiable. Sin él se marcaría como
  no disponible, no como cero; la política definitiva y el efecto en el veredicto están pendientes.
