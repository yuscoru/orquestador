# Aclaración — flujo nativo ADK Web / CLI eval / EvalSet / EvalConfig

2026-11-04. User correctly describes native developer evaluation workflow, not merely historical task scoring or universal post-call evaluation. Admiral independently inspected installed ADK1.27.5 source (no CLI/import/test/model/network/DB execution). CR-013 remains paused; no implementation authorization.

## Confirmed native model

- ADK Web supplies its own FastAPI+UI and agent/session/evalset/run/results routes. Existing UI supports session→evalcase creation; native Run performs inference then scoring. Exact UI controls can be a subset of SDK configuration; do not assert every config field has a wizard.
- `adk eval <agent-package-directory> <evalset-file-or-id> --config_file_path <config-file>` exists. Source: `google/adk/cli/cli_tools_click.py:695-825`, argument is click.Path directory-only despite help wording mentioning __init__.py. Supports multiple files or IDs (not mixed), optional :case1,case2 and --print_detailed_results. This is illustrative syntax, not executed.
- CLI agent path is an importable local Python package directory, NOT an agent's pod URL. Current CLI loads __init__.py then module.agent.root_agent (`cli/cli_eval.py:70-93`). Web loader is more flexible with app/root fallbacks; don't assume their loading contracts identical or all current SOAR agent folders compatible without a harness.
- EvalSet/EvalCase define cases/static conversations or simulated scenarios. Static Invocation may contain user input, expected final response and intermediate tool events; expected requirements depend on selected metric, not every metric needs a golden answer. Session input/rubrics may be supplied per case/invocation (`evaluation/eval_case.py:53-175`).
- EvalConfig defines criteria map metric→threshold or structured criterion, optional custom metrics/simulator config (`evaluation/eval_config.py:74-159`). `get_eval_metrics_from_config` materializes EvalMetric/criterion (`:180+`). Native defaults when config absent/missing: tool_trajectory_avg_score1.0 and response_match_score.8; never assume custom SOAR policies are loaded.
- Structured criteria support judge_model_options and rubrics; HallucinationsCriterion has evaluate_intermediate_nl_responses defaultFalse (`evaluation/eval_metrics.py:69-158`). Metric-specific settings vary; rubrics can additionally be supplied via case/invocation.
- CLI and Web both use LocalEvalService to collect inference then evaluation; CLI helpers in cli_eval.py:_collect_inferences/_collect_eval_results. This is reusable SDK functionality; no need to recreate metric formulas or judge pipeline to offer native evalsets/config in an existing portal.

## Corrected framing for SOAR+

Earlier minimum UI suggestion (historical task→score) is a different use case and should not replace the user's native dataset-driven workflow. Native developer testing can be exposed either through standalone private ADK Web+compatible harness or through our FastAPI/frontend using SDK EvalSet/EvalConfig/LocalEvalService. Existing API/Quality does not currently expose those workbench contracts, but lack of UI is not absence of SDK functionality.

Key integration point is supplying a compatible root_agent and deciding runtime fidelity:
- Local root: native test execution bypasses soarplus_runner A2A wrapper, may retain code-level imports/side effects; does not exercise full deployed runner authorization/config/guardrails.
- RemoteA2aAgent harness: native test execution invokes actual pod runtime with explicit SOAR auth/state adaptation; UI/metrics only have events returned remotely, not unobserved MCP/subagent internals.

Neither option automatically attaches native evals to every operational call. Native ADK Web/CLI evalset testing, historical direct evaluator scoring and post-execution automation are three distinct modes.

Security future design note: EvalConfig custom_metrics can reference Python CodeConfig paths. A native developer JSON file is trusted code/config; a portal must not blindly accept arbitrary custom metric import paths, agent filesystem paths, credentials or target execution without validation/permissions/sandbox. No such interface proposed/implemented here.

## Next discussion

Agree whether goal is native EvalSet+EvalConfig authoring/running/results in existing portal (as user now describes), rather than reduce it to historical inspector. Then analyze minimal SDK integration/harness and safe backend contract; no requirement to design custom policies/ETL anew or to resume paused trace tasks.
