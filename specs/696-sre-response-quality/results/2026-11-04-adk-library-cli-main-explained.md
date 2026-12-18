# Aclaración — ADK librería/SDK, CLI sin inferencia y lifecycle de __main__

2026-11-04. Explanation only, not implementation/operations authorization. CR-013 remains paused.

## SDK terminology

SDK here means the installed Python google-adk library: the same ADK engine used by Web and CLI, not a separate SOAR framework. Calling evaluate_invocations or LocalEvalService.evaluate uses ADK itself. Web is UI+API; adk eval is a CLI entrypoint; both sit on that Python library.

## Verified CLI behavior, version1.27.5

Admiral re-read installed cli/cli_tools_click.py:667-728,870-934. eval_options provides eval_storage_uri/log_level; cli_eval adds agent path, evalset file/ID, config_file_path and print_detailed_results. No skip-inference/eval-only flag in this entrypoint. Body unconditionally collects new inferences then eval results. No CLI/help/import/model invoked.

Re-running the same evalset with this command means generating another actual run against the same cases/reference/config, not merely recomputing scores of a previous actual run. EvalSet is not by itself an immutable full actual-run export.

The underlying ADK library has separate perform_inference and evaluate; direct evaluator evaluate_invocations accepts existing actuals. Evaluate-only skips target/tool inference, not LLM judge calls. No need to reinvent metric prompts/parsers/formulas; a small source adapter/entrypoint may be needed because the stock command/UI Run doesn't expose that historical-run operation.

## __main__ lifecycle in our code

Committed CallAgent __main__.py declares main that creates placeholder and calls run_agent(...,agent_factory=agent_factory); its if __name__=='__main__' guard calls main when run as entrypoint. It bootstraps the A2A server once and registers the per-request factory. Each incoming request is then handled by runner, which calls factory(session_state), applies execution context/config and executes the actual ADK agent. main is not re-run for each message.

Native Web imports a concrete root_agent/App via loader; it does not call product main. Calling main during import would start another server/event loop instead of returning a root to Web. The actual container CMD/entrypoint was not independently inspected in this check; do not claim exact image launcher beyond the verified source entrypoint.

To exercise the same full runtime, Web-loadable client adapter can call the already bootstrapped DEV A2A service; no simulated main or local empty catalog needed. Known208 seams remain: auth/state mapping, terminal wait and status.message conversion; full native inner events need explicit authorized evidence transfer/read, not automatic A2A task conversion. Alternative local shared factory is not equivalent to the whole runner envelope.

User wants both: use native Web to exercise CallAgent through SOAR runtime and inspect events, then evaluate those same captured actuals without target reinference. Do not conflate this with auto-eval per request or a new locally simplified orchestrator. No harness/main/SDK changed; no target or judge executed by team.
