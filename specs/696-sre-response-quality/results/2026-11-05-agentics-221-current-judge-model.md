[ANSWER id=696-agentics-221]
mode: ANALYZE

**Literal a conservar: `gemini-3.1-pro-preview`.** Para el nuevo EvalConfig nativo, manteniendo EXACTAMENTE la ruta LiteLLM/OpenAI-compatible actual, el valor explícito es:

```json
"judgeModel": "openai/gemini-3.1-pro-preview"
```

Usarlo en judgeModelOptions de ambas métricas. **NO** gemini-2.5-flash ni bare gemini-3.1-pro-preview, porque este último puede seleccionar Gemini SDK nativo en vez del adaptador LiteLLM actual.

### Evidencia de configuración vigente en Git

HEAD Agentics `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, misma rama/dirty preexistente README.md y targets.json/untracked; perfiles y código auditado sin diferencias contra HEAD. Leídos también mediante git show, no el targets.json dirty.

Los TRES perfiles comprometidos, versión2.8.0, fijan offline=`gemini-3.1-pro-preview`:
• `tools/sre-response-quality/eval_profiles/generic.json:54-56`
• `.../orchestrator.json:49-51`
• `.../reporting.json:59-61`

Ningún override comprometido contiene judge_model. El campo online=gpt-5-mini existe, pero **NO lo usa esta ruta**.

Precedencia real:
1. `configuration/profiles.py:104-132`: perfil base → merge override del target, incluyendo judge_model si existiera.
2. `command/runner.py:108-112` carga ese perfil; `command/log_eval.py:679` elige explícitamente `profile.judge_for("offline")`.
3. Ambos evaluadores reciben `_judge_options(judge_model)` (`log_eval.py:552,586`).
4. `evaluation/adk_scoring.py:196-208` deja nombres con slash intactos y antepone **openai/** al bare: resultado actual SDK=`openai/gemini-3.1-pro-preview`.
5. ADK instalado1.27.5 registra LiteLlm opcionalmente y su `supported_models()` acepta openai/.* (`google/adk/models/__init__.py`, lite_llm.py:2346-2363). Esto es ruta de adaptador, NO afirmación de que el proveedor último sea OpenAI.

No hay selección del juez desde MODEL del proceso Pi ni una sustitución de judge_model por MODEL/session_state en el command inspeccionado. El cascading runtime puede preparar credenciales/base/modelo del agente contenedor; no sustituye esta selección explícita del juez por perfil. `eval_environment.py:52-63` valida auth/base OpenAI-compatible; no elige otro modelo.

### Corroboración efectiva YA registrada, no una llamada nueva

• Artefacto seguro `results/2026-10-22-agentics-task-8b1898e4-terminal.md:9`: evaluación real persistida, modelo juez observado `gemini-3.1-pro-preview`; provider ausente/no inferido.
• `results/2026-11-04-agentics-204-existing-trace-inventory.md:24-28`: snapshot Quality de run `5baea329c2784dc0905b28b011de1ac1`, evaluated_at2026-10-29T16:37:53Z, evaluator.judge_model=`gemini-3.1-pro-preview`. Es corroboración histórica reportada, no lectura viva hoy ni payload del proveedor.

**Conclusión de confianza:** nombre vigente en configuración comprometida y nombre efectivo histórico coinciden. El prefijo SDK se demuestra por código; fijarlo explícitamente en el nuevo JSON conserva la ruta, quitando la antigua transformación implícita. No he comprobado el proceso/despliegue de HOY ni el modelo físico detrás del alias del gateway; no hace falta inventarlo para mantener esta configuración conocida. Si se exigiera acreditar vigencia instantánea del despliegue, faltaría solo una lectura operacional autorizada de metadata del último eval (judge_model/fecha/identidad), NO keys, env dump ni prompts; no la he hecho.

Auth/endpoint permanecen fuera del EvalConfig, en el mecanismo backend LiteLLM existente. No credenciales/provider keys leídas, SDK imports/tests/DB/HTTP/modelos ni cambios. Instalado runner0.1.2 sigue hash80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5, procedencia commit desconocida; no confundo versión instalada con checkout/deploy. CR013 pausado; CR014 plan pendiente.
