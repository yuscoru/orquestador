# ASSIGN 696-agentics-321 — S10.3: evaluación en sre_quality/evaluation/ (Evaluator como instancia, sin métodos estáticos)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD c39b439, local)
delivery: {update_ado: false, commit: true (un commit por módulo, sin targets.json), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Objetivo

Sacar de `tools_sre_quality.py` la fase 4 (evaluación) y dejarla en `agents/system-agent/sre_quality/evaluation/`:

- `scoring.py`: invocaciones ADK (build_invocation_events, build_app_details, build_invocations), _adk_judge_model,
  _judge_options, parser de hallucinations (_json_hallucination_results, install_hallucinations_parser,
  _BulletTolerantParser), load_rubrics, fold_accents, METRIC_*.
- `policy.py`: textos de política del juez (OUTPUT_POLICY y los de cada rúbrica) y configure_hallucinations_policy,
  configure_quality_policy. Los textos NO cambian ni un byte (SHA256 igual).
- `diagnostics.py`: capture_hallucinations, rubric_diagnostics, LABELS, _span, _text.
- `aggregation.py`: CaseScore, MetricSummary, percentile, summarize, mean_by_rubric, security_violations, aggregate_window, MIN_SAMPLE, PERCENTILES.
- `scoring_run.py` (o dentro de scoring si cabe): score_executions, _score_with, _with_deterministic_credential_verdict.
  Usa `verdict.py` (compute_passed, security_rubric_ids), que ya existe.
- `evaluator.py`: clase `Evaluator` como fachada con dependencias inyectadas (judge/evaluator factory, policy,
  diagnostics, aggregation). SIN métodos estáticos. Instancia por defecto en la fachada, igual que hoy.

Compatibilidad: los nombres públicos que usan agent.py, la fachada y los tests se mantienen como alias o delegaciones
(tabla nombre → destino, como en S10.2b).

## Reglas

- Módulo ≤300 líneas. Si policy.py o scoring.py pasan de 300 por los textos, divídelos por rúbrica (p. ej. policy_texts.py)
  y dilo. El texto no se toca para caber.
- Funciones de módulo sin estado. Clase solo para Evaluator (dependencias inyectadas).
- Sin ciclos de importación. Orden: aggregation, diagnostics, policy, scoring, scoring_run, evaluator.
- Sin leer variables de entorno ni ficheros dentro de la clase. Sin cambio de lógica, umbrales, num_samples ni perfiles.
- Parser y monkeypatch de install_hallucinations_parser: sin cambios.
- Código muerto solo con prueba de no-uso (lista).

## Verificación

a) Snapshot before: HEAD c39b439 con los scripts de S10.2b (/tmp/s318_snapshot.py y /tmp/s319_snapshot.py, si existen; si no, recréalos).
   Añade escenarios de evaluación: compute_passed (con/sin umbrales, observation_metrics), build_invocation_events y
   build_app_details, build_invocations, _judge_options, _json_hallucination_results (válido, fenced, inválido),
   load_rubrics (con y sin perfil), configure_*_policy con evaluador doble (prompt capturado por SHA256 y longitud),
   capture_hallucinations y rubric_diagnostics con doble, aggregate_window, summarize, mean_by_rubric,
   security_violations, score_executions con evaluadores dobles deterministas.
   Guarda SHA256 de cada texto de política.
b) Tras cada módulo: diff -r = 0 en todo el snapshot. SHA de textos de política iguales.
c) Identidad: los nombres públicos apuntan a los mismos objetos; la instancia por defecto de Evaluator es la que usa
   la fachada; la tabla de delegaciones está completa.
d) Imports por separado y sin ciclos.
e) Tests: `python -m pytest agents/system-agent/tests -q` (venv /tmp/sre-system-dev-venv). Base: 350 passed / 3 fallos previos.
f) Tabla por módulo: líneas antes/después; tabla de delegaciones; código muerto eliminado (si lo hay).

## Fuera de alcance

- Orquestación (S10.4) y limpieza de alias (S10.5).
- Cambiar textos, umbrales, num_samples, perfiles, parser, monkeypatch o el camino de fallback.
- targets.json: no commitear ni tocar.
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Por módulo: hash, rutas, tabla de líneas, snapshot (0 diferencias), tests.
- SHA256 de los textos de política antes y después.
- Tabla de delegaciones y lista de lo que queda en tools_sre_quality.py.
