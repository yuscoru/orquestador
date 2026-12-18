# ASSIGN 696-agentics-317 — S10.2: extracción en sre_quality/extraction/ con interfaz EvidenceSource

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 4d3f4f4 + lo que tengas tras 316, local)
delivery: {update_ado: false, commit: true (un commit por módulo), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Objetivo

Sacar de `tools_sre_quality.py` la fase 3 (extracción) y dejarla en `agents/system-agent/sre_quality/extraction/`,
con interfaz de fuente de evidencia. Sin cambio de comportamiento: el camino principal sigue siendo el sintético y el
fallback nativo sigue activándose con la misma condición (decisión del usuario 2026-11-11).

## Estructura

```
sre_quality/extraction/
├── __init__.py        # reexporta lo público
├── source.py          # interfaz EvidenceSource (Protocol) + resultado común
├── synthetic.py       # SyntheticSource: proyección de la Task (hoy project_task_evidence)
├── native.py          # NativeSource: recover_native_task (eventos ADK de Mongo)
├── selection.py       # Extractor: query, candidates, delta_window, sample_window, split, excluidos
├── evidence.py        # EvidenceProjection, catálogo (carga del JSON de data/)
├── evidence_contract.py  # contrato sre_eval: EvidenceEvent, EvidenceTraceResult, infer, correlate, sanitize, outline
├── outputs.py         # argumentos saneados, evidencia de salida, trazas de construcción
└── text.py            # final_answer_from_task, first_user_text, user_text_parts
```

Redacción ya está en `sre_quality/redaction.py` (fase S10.1): no se mueve, se importa.

## Interfaz (obligatoria)

- `EvidenceSource`: un método `evidence(task, session) -> EvidenceResult`, donde `EvidenceResult` tiene al menos
  `complete: bool`, `tool_records`, `source` (nombre del camino) y los campos que hoy devuelve la proyección.
- `SyntheticSource` y `NativeSource` implementan la interfaz con el MISMO comportamiento que el código actual.
- `Extractor` recibe por constructor `primary: EvidenceSource`, `fallback: EvidenceSource | None` y el resto de
  dependencias (colección, reloj si aplica). La lógica de fallback queda en el Extractor con la MISMA condición que hoy:
  usar `fallback` solo cuando `not primary_result.complete` y el fallback está habilitado (`recover_native`).
- La configuración por defecto reproduce el comportamiento actual: primary = SyntheticSource, fallback = NativeSource.
- Sin estado global: no leer variables de entorno ni ficheros dentro de las clases; eso se pasa al construir.

## Reglas

- Módulo ≤300 líneas. Si `evidence_contract.py` o `evidence.py` pasan de 300, divídelos y dilo.
- Funciones de módulo cuando no hay estado. Clase solo para `Extractor`, las fuentes y el resultado si hace falta.
- Sin ciclos de importación. Orden: text → redaction/contract → outputs/evidence → source/synthetic/native → selection → extractor.
- `Extractor` y sus métodos de fase 3 que hoy existen en `tools_sre_quality.py` se mantienen como delegaciones para que
  `agent.py`, la fachada y los tests no cambien.
- Sin cambio de lógica. Reducción solo de código muerto probado (lista).

## Verificación obligatoria por módulo

a) Snapshot before (reutiliza /tmp/s311-before si existe, o recréalo): datos, perfiles, catálogo, contratos, documentos
   v4, deliverable_audit, JSON schema, eventos de tracking deterministas y los 22 escenarios de orquestación.
   AÑADE escenarios de extracción: (1) Task completa con proyección completa (sin fallback); (2) Task incompleta que
   activa el fallback nativo, con sesión nativa fija; (3) Task incompleta sin sesión (unavailable); (4) fallback
   deshabilitado (recover_native=False); (5) selection por task_ids y ventana delta; (6) excluidos por motivo.
   Guarda el resultado de cada escenario: fuente usada, complete, tool_records, excluidos.
b) Snapshot after: diff -r = 0. Excluye solo ids, tiempos, SHA de git, declarados.
c) Comprobación de identidad: el Extractor por defecto usa SyntheticSource y NativeSource; las delegaciones de la
   fachada apuntan al mismo objeto o a la misma función.
d) Imports: cada módulo importado por separado; sin ciclos.
e) Tests: `python -m pytest agents/system-agent/tests -q` con /tmp/sre-system-dev-venv. Base: 350 passed / 3 fallos previos.
f) Tabla por módulo: líneas antes/después, funciones movidas, código muerto eliminado.

## Fuera de alcance

- Hacer que el camino nativo sea el principal (fase aparte, con sus bloqueos: privacidad ISS014, AppDetails, cobertura, puntuación).
- Cambiar la política de fallback, condiciones de excluidos, umbrales, políticas del juez o perfiles.
- Evaluación (S10.3) y orquestación (S10.4).
- targets.json: no commitear ni tocar.
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Por módulo: hash del commit, rutas, tabla de líneas, snapshot (0 diferencias), tests.
- Escenarios de extracción del snapshot con su fuente y resultado.
- Lista de lo que queda en tools_sre_quality.py tras S10.2.
- Dependencias que obliguen a cambiar el orden.
