# Runbook — modos de ejecución de evaluaciones

Referencia para la pregunta: **¿qué tipos de ejecución de evaluación existen y cómo se lanzan?**

No incluir API keys ni secretos en este documento.

## Reglas comunes

Todos los requests A2A necesitan un `query` superior. La selección real se expresa en los campos
`eval_targets`, `eval_task_ids` o `eval_historical_window`.

Endpoint del runbook DEV:

```text
POST /agents/dev-jcorujo-agent/invoke
Header: content-type: application/json
Header: x-api-key: <API key DEV>
```

El `trigger` válido usado en estos ejemplos es `scheduled`.

## 1. Delta normal desde checkpoint

```json
{
  "query": "Ejecutar evaluación normal",
  "command": "sre_quality_eval",
  "trigger": "scheduled",
  "eval_targets": ["jira-agent"]
}
```

Comportamiento:

```text
selección desde el último checkpoint
→ jueces
→ persiste resultado v4
→ puede avanzar checkpoint
```

No enviar `eval_task_ids` ni `eval_historical_window`.

## 2. Rango histórico con persistencia (validation)

```json
{
  "query": "Validar rango histórico",
  "command": "sre_quality_eval",
  "trigger": "scheduled",
  "eval_targets": ["jira-agent"],
  "eval_historical_validation": true,
  "eval_historical_window": {
    "from": "2026-10-01T00:00:00Z",
    "until": "2026-10-15T00:00:00Z",
    "sample": 5
  }
}
```

Comportamiento:

```text
selección por fechas + sample
→ jueces
→ persiste resultado v4
→ no avanza checkpoint
→ verifica read-back cuando aplica
```

Los límites deben ser timezone-aware y `from < until`; `sample` debe ser entero positivo.
La API exige `eval_historical_validation=true` para una selección histórica explícita.

## 3. Rango histórico dry-run interno

En ejecución interna/CLI se puede usar un `historical_window` con un writer dry-run:

```text
selección por fechas
→ prepara/ejecuta según el caller
→ no upsert
→ no checkpoint
```

La API DEV no expone actualmente un rango histórico API sin modo validation: exige la validación
explícita para evitar una evaluación histórica real accidental sin contrato de persistencia.

## 4. Task exacta por ID

```json
{
  "query": "Evaluar task dirigida y persistir resultado",
  "command": "sre_quality_eval",
  "trigger": "scheduled",
  "eval_targets": ["jira-agent"],
  "eval_task_ids": {
    "jira-agent": [
      "9ef1c400-ecfa-42f9-840c-79d57ef7b202"
    ]
  }
}
```

Comportamiento:

```text
query exacta por id
→ jueces
→ persiste resultado v4
→ no lee ni avanza checkpoint de ventana
```

`eval_task_ids` debe apuntar a un único target seleccionado y contener una lista no vacía de IDs
string únicos. La selección mantiene root-only para playbooks y task individual para agentes.

No usar ya `eval_task_dry_run` como requisito de producción; el modo `task_ids` comparte el contrato
normal de evaluación/persistencia y solo difiere en que no confirma checkpoint.

## Ejemplo real — playbook raíz (dry-run)

Target:

```text
securityalertanalysisv2
3c46e865-cf61-4e37-aa68-a3105bf67b85
```

Payload usado: igual al de task exacta, con target `securityalertanalysisv2`.

Resultado:

```text
A2A task: ae924cf7-3daf-492c-90c1-dd0299df1986
eval_run_id: 5dcb089395e04e9895ab9e6d4758e4b5
selection: task_ids
persisted: false
checkpoint_committed: false
hallucinations_v1: 1.0
rubric_based_final_response_quality_v1: 1.0
```

El payload trazado contenía 16.722 caracteres de input, 4.002 de output y 13 pares
`call_sub_agent`/`FunctionResponse`.

## Ejemplo real — `jira-agent` (dry-run)

```text
task: 9ef1c400-ecfa-42f9-840c-79d57ef7b202
```

Resultado:

```text
A2A task: 179fb772-3696-4ef7-8adb-52863f22c878
eval_run_id: f947b985063b409bb197304a03dc63d9
selection: task_ids
evidence_role: individual
persisted: false
checkpoint_committed: false
hallucinations_v1: 1.0
rubric_based_final_response_quality_v1: 1.0
```

El payload tenía 257 caracteres de input, 3.938 de output y 2 pares de tools:
`load_skill` y `get_issue_fields`.

## Ejemplo real — `similar-incidents-analyser-agent` (dry-run)

```text
task: f1ba39fd-28c3-4091-9b16-71e802ea3a74
```

Resultado:

```text
A2A task: 603e6cce-93dc-43e0-afa0-35c141fec3ae
eval_run_id: 154a961693c247c1bd7e005099c64767
selection: task_ids
evidence_role: individual
persisted: false
checkpoint_committed: false
hallucinations_v1: 0.8125
rubric_based_final_response_quality_v1: 0.8
fidelidad_a_evidencia: 0.0
manejo_errores_dependencias: 1.0
```

El payload tenía 126 caracteres de input, 2.761 de output y 11 pares de
`execute_neptune_query`, incluyendo un error representado como `FunctionResponse/error`.

## Ejemplos reales — evaluaciones persistidas por task ID

Estas ejecuciones se lanzaron con el mismo payload de task ID, omitiendo `eval_task_dry_run`.
Persistieron el resultado v4 y mantuvieron `checkpoint_committed=false`.

| A2A task ID | Target | Task evaluada | eval_run_id | Resultado |
|---|---|---|---|---|
| `b7cf1f3d-fbfb-4b10-bae1-8bba882933f7` | `jira-agent` | `9ef1c400-ecfa-42f9-840c-79d57ef7b202` | `84693c0616954c1e9b5bf6e9629fe029` | measured, persisted=true, scores 1.0/1.0 |
| `e81d3683-e3b5-4ea9-9a3b-6ca4ceef1eb0` | `securityalertanalysisv2` | `3c46e865-cf61-4e37-aa68-a3105bf67b85` | `a44659016a7a494fa6c514c2d1aa7f53` | measured, persisted=true, scores 1.0/1.0 |
| `3863288b-5f69-430d-9cbb-f63f94998b8d` | `similar-incidents-analyser-agent` | `f1ba39fd-28c3-4091-9b16-71e802ea3a74` | `5baea329c2784dc0905b28b011de1ac1` | measured, persisted=true, scores 0.625/0.8 |

En los tres casos se confirmó:

```text
selection: task_ids
persisted: true
checkpoint_committed: false
```

La evaluación de `similar-incidents-analyser-agent` conservó además `fidelidad_a_evidencia=0.0`
y `manejo_errores_dependencias=1.0`.

## Verificación posterior

La respuesta terminal se obtiene mediante:

```text
GET /agents/dev-jcorujo-agent/task/<A2A_TASK_ID>
Header: x-api-key: <misma API key DEV>
```

Para una ejecución persistente por task ID hay que comprobar:

```text
persisted: true
checkpoint_committed: false
selection: task_ids
```

La persistencia del resultado v4 no implica modificar la task original ni incorporar subtasks al
score de un playbook.

## Trazas de payload

El evento `judge_payload_prepared` queda en el log del SystemDevAgent:

```text
/tmp/systemdevagent-696.log
```

Incluye digests, tamaños, roles/parts, IDs, nombres y orden de FunctionCall/FunctionResponse; no
imprime el texto completo del payload.

Resultados detallados relacionados:

```text
results/2026-10-29-directed-evaluation-securityalertanalysisv2.md
results/2026-10-29-directed-evaluation-jira-agent.md
results/2026-10-29-directed-evaluation-similar-incidents-agent.md
results/2026-10-29-directed-task-selection.md
```
