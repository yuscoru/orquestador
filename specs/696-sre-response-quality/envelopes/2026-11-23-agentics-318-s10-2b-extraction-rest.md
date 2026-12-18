# ASSIGN 696-agentics-318 — S10.2b: resto de extracción fuera de la fachada y Extractor como fachada con dependencias inyectadas

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD e9f70b2, local)
delivery: {update_ado: false, commit: true (un commit por módulo, sin targets.json), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Base

S10.2 (317) dejó hechos: source.py, synthetic.py, native.py, resolver.py y el cableado en extract_window.
Pendiente de esta fase: selection, evidencia, salidas y textos, y la forma final de Extractor.

## Objetivo

1. Mover fuera de `tools_sre_quality.py` a `sre_quality/extraction/`:
   - `text.py`: final_answer_from_task, first_user_text, user_text_parts.
   - `evidence.py`: EvidenceProjection, project_task_evidence, EvidenceRole, catálogo (carga del JSON de data/).
   - `evidence_contract.py`: EvidenceEvent, EvidenceTraceResult, infer_evidence_kind, correlate_evidence_events,
     sanitize_external_evidence, semantic_request_outline. Si pasa de 300 líneas, divídelo y dilo.
   - `outputs.py`: argumentos saneados (sanitize_arguments, argument_evidence, recorded_arguments), evidencia de salida
     (publication_requests, identity_evidence, output_audit, grounding_output, render_outputs), trazas de construcción
     (construction_contract, audit_construction).
   - `selection.py`: query, candidates, delta_window, monitoring_checkpoint, sample_window, split_by_evidence_budget,
     evidence_size, models_in_window, _is_playbook_root, _select_native_session, excluidos por motivo.
2. Convertir `Extractor` en fachada con dependencias inyectadas (clase con instancia):
   - `Extractor(selection, resolver, outputs, ...)` por constructor. Sus métodos llaman a los módulos; no contiene lógica.
   - Ninguna clase con solo métodos estáticos.
   - Sin leer variables de entorno ni ficheros dentro de la clase; se pasan al construir.
   - Instancia por defecto en la fachada: primary = SyntheticSource, fallback = NativeSource, como hoy.
3. Delegaciones de compatibilidad: los nombres públicos que usan agent.py, los tests y la fachada siguen resolviendo
   (alias de módulo o delegación). Documenta la lista.

## Reglas

- Módulo ≤300 líneas. Funciones de módulo sin estado. Sin ciclos de importación.
- Sin cambio de lógica. Código muerto solo si está probado sin uso (lista).
- Orden: text → redaction (ya existe) → evidence_contract → evidence → outputs → selection → Extractor.

## Verificación

a) Snapshot: el de S10.2 (escenarios 1-6 y 7 escenarios de extracción) más los escenarios de evidencia (proyección
   completa de agente y playbook, catálogo cargado, redacción de argumentos, salida de publicación, trazas de construcción
   con y sin contrato) y de selección (task_ids con orden, ventana delta, excluidos).
   Reutiliza /tmp/s317_snapshot.py si existe.
b) Tras cada módulo: diff -r = 0 en todos los ficheros del snapshot. Excluye solo ids, tiempos y SHA de git, declarados.
c) Identidad: Extractor de la fachada es la instancia por defecto; los alias apuntan a los mismos objetos.
d) Imports por separado, sin ciclos.
e) Tests: `python -m pytest agents/system-agent/tests -q` (venv /tmp/sre-system-dev-venv). Base: 350 passed / 3 fallos previos.
f) Tabla por módulo: líneas antes/después, funciones movidas, delegaciones mantenidas, código muerto eliminado.
g) Lista final de lo que queda en tools_sre_quality.py tras S10.2b.

## Fuera de alcance

- Evaluación (S10.3) y orquestación (S10.4).
- Hacer nativo el camino principal, cambiar fallback, condiciones de excluidos, umbrales, políticas o perfiles.
- targets.json: no commitear ni tocar.
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Por módulo: hash, rutas, tabla de líneas, snapshot (0 diferencias), tests.
- Lista de delegaciones y alias mantenidos.
- Dependencias que obliguen a cambiar el orden.
