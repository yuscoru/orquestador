# ASSIGN 696-agentics-292 — S6d: argumentos, salida, trazas, redacción y sre_eval/evidence dentro de log_eval.py

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 3a7bd6b, local)
delivery: {update_ado: false, commit: true (solo rutas tocadas), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Objetivo

Última fase de extracción. Al terminar, deben desaparecer `tools/sre-response-quality/sre_quality/extraction/`
y `tools/sre-response-quality/sre_eval/`. Todo su código alcanzable pasa a `command/log_eval.py`:

- `extraction/argument_evidence.py` (78 l.): `sanitize_arguments`, `argument_evidence`, `recorded_arguments`.
- `extraction/output_evidence.py` (142 l.): `publication_requests`, `identity_evidence`, `output_audit`,
  `grounding_output`, `render_outputs` (solo lo alcanzable).
- `extraction/construction_trace.py` (139 l.): `construction_contract`, `audit_construction`. El JSON
  `construction_trace_contracts.json` se queda como DATO en su ruta (lo lee el código con `parents[2]`; ajusta la
  ruta para que apunte al mismo fichero desde log_eval).
- `extraction/mongo.py` (110 l.): `redact_secrets`, `redact_structure`, `leaks_credentials`, `REDACTED`, `_CREDENTIAL_MARKERS`.
- `sre_eval/evidence.py` (196 l.) entero: `EVIDENCE_VERSION`, `infer_evidence_kind`, `correlate_evidence_events`,
  `sanitize_external_evidence`, `semantic_request_outline`, `EvidenceEvent`, `EvidenceTraceResult`.
- `sre_eval/__init__.py` (55 l.): reexporta el contrato v4 de forma perezosa. Ese reexport ya no hace falta si
  nada lo importa fuera de `log_eval`; si los tests lo usan, se adaptan a `log_eval`.

## Dependencias y ciclos

Las únicas referencias externas a `sre_eval` son `log_eval.py`, `extraction/argument_evidence.py` y
`tests/test_local_package_independence.py`. Tras moverlo, no debe quedar ningún import de `sre_eval` ni de `extraction`.

## Datos que se quedan

- `eval_profiles/` y JSON de contratos: no se mueven ni se modifican.
- `construction_trace_contracts.json`: sigue en su ruta. Confirma que el ajuste de ruta resuelve el mismo fichero.

## Requisito duro

Mismo resultado para las mismas entradas: mismos argumentos saneados, mismas evidencias de salida, mismas trazas de
construcción, mismas redacciones (secretos, estructuras, credenciales) y mismos eventos de evidencia.

## Verificación obligatoria (offline, sin DB ni modelos)

a) Antes: script en /tmp con entradas fijas que ejerciten: argumentos con secretos y sin ellos; salidas de publicación
   y de identidad; trazas de construcción con contrato y sin contrato; redacción de estructuras anidadas y
   credenciales; `infer_evidence_kind`, `correlate_evidence_events`, `sanitize_external_evidence`,
   `semantic_request_outline`. Guarda en JSON canónico en /tmp/s6d-before/.
b) Después: mismo script contra log_eval. `diff -r`: 0 diferencias. Sin exclusiones.
c) Verificación de independencia: `grep -rn "sre_eval\|sre_quality.extraction" tools agents/system-agent --include=*.py`
   sin resultados fuera de tests que hayas adaptado (reporta cuáles).
d) Suite offline antes y después en `tools/sre-response-quality` (python de /tmp/sre-system-dev-venv,
   `python -m pytest tests -q -p no:cacheprovider`) y `agents/system-agent` (`python -m pytest tests -q`).
   Base: 348 passed / 3 fallos pre-existentes en tools; 2 passed en system-agent.

## Tests

Adapta imports y nombres. No debilitar aserciones. Si un test solo comprueba la existencia de un módulo que se
elimina (p. ej. `test_local_package_independence`, `test_extraction_boundary`), se adapta a comprobar el mismo
comportamiento desde log_eval, o se elimina con motivo si no tiene sentido sin el módulo.

## Eliminar

`sre_quality/extraction/` completo y `sre_eval/` completo, cuando no queden referencias. Reporta cualquier
fichero que no puedas eliminar y por qué.

## Fuera de alcance

- Cambiar contratos JSON, catálogo, perfiles o políticas de juez.
- Las decisiones FR-028 y los campos de perfil (pendientes, no tocar).
- `targets.json` (modificado, propiedad del usuario): no tocar ni incluir.
- Reinicios, modelos, jueces, DB, `.env`, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas tocadas, ficheros eliminados.
- Líneas antes/después de `log_eval.py`, `extraction/`, `sre_eval/` y tests.
- Resultado del diff before/after: diferencias 0.
- Resultado de la comprobación de independencia (grep).
- Tests antes/después; adaptados y eliminados, con motivo.
- Si queda algo sin eliminar: qué y por qué.
