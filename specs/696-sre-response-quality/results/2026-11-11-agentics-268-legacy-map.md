# ANSWER 696-agentics-268 — mapa legacy → SDK (solo lectura, resumen)

Fuente: worker agentics, respuesta completa en el link. Repo HEAD f42d5f1, índice vacío. [V]=verificado por lectura, [A]=supuesto.

## Estado [V]
- targets.json difiere del committed (version 2.6.0→2.7.0; 4 altas: gast-agent, dev-alopezfranco-agent, srdc-operate-naturgy, gast-conclusiones, gast-conclusiongeneratorusingsubp). Los 4 ficheros del camino legacy están sin cambios.
- stash@{0} = 696-native-before-legacy-242-2026-11-10 (base 5dab7ec). No tocado.

## Camino legacy → sustituto SDK
- log_eval.py: score_executions (:501) construye a mano los evaluadores; sustituto posible DEFAULT_METRIC_EVALUATOR_REGISTRY.get_evaluator + get_eval_metrics_from_config. Riesgo medio: el HEAD inyecta políticas de juez que el registro no pone.
- native_evidence.py: recover_native_task (:57) selecciona y correlaciona; convert_events_to_eval_invocations solo convierte. Riesgo medio.
- adk_scoring.py: build_invocation_events (:63) y build_app_details (:107) sintéticos. Riesgo ALTO: cambian lo que ve el juez, no hay paridad automática.
- adk_scoring.py: install_hallucinations_parser (:238) y _BulletTolerantParser (:295) parchean símbolos privados. Riesgo medio.
- Lo demás (ventanas, muestreo, persistencia, veredictos, credenciales) no tiene sustituto SDK y se conserva.
- tools_sre_quality.py (46 líneas) es solo un shim de importación.

## Stash nativo [V]
- No usa el CLI `adk eval`. Usa evaluadores en proceso (registry + evaluate_invocations) y convert_events_to_eval_invocations.
- No contiene: configure_*_policy, capture_hallucinations, _BulletTolerantParser, fold_accents, install_hallucinations_parser, build_invocation_events, build_app_details. Tomarlo tal cual perdería políticas y el grounding de app details.

## ADK 1.27.5 [V]
- Solo existe convert_events_to_eval_invocations (evaluation_generator.py:271). No existe convert_session_to_eval_invocations.
- get_eval_metrics_from_config (eval_config.py:183); get_evaluator (metric_evaluator_registry.py:52).
- [A] que SystemDevAgent 8080 usa /tmp/sre-system-dev-venv: no comprobado.

## Orden propuesto (cada paso verificable offline)
1. Test de contrato de firmas ADK (sin cambio de API).
2. Extraer en score_executions la creación de evaluadores a una función única (sin cambio de comportamiento).
3. Sustituir solo la creación por el registro SDK; comparar EvalMetric por model_dump con el HEAD.
4. build_invocations → convert_events solo si los Invocation resultantes son idénticos a los del HEAD en fixture; si no, el paso no se hace.
5. recover_native_task → convert_events sobre Event reconstruidos, con diff de conversión contra HEAD.
Reinicio 8080 solo si cambia el arranque o el import.
