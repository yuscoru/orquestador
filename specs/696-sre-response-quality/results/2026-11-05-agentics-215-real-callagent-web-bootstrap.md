# Agentics215 — minimal genuine CallAgent Web laboratory

[ANSWER id=696-agentics-215], mode ANALYZE. Summary of received response; source-only, not executed proof.

## Provenance and limits

Agentics HEAD f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e; preexisting README/targets.json/untracked unchanged, inspected source matches HEAD. Installed ADK1.27.5, runner0.1.2, runner.py SHA25680b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5; origin commit unknown, not inferred from checkoutdbd0. Installed source root `/tmp/sre-system-dev-venv/lib/python3.12/site-packages/`.

No imports/tests/DB/network/models/artifacts/startup/product edits/commit/ADO. CR013 paused. User has not yet granted the requested real capture read/local conversion.

## Answer

No eventstream/runtime refactor212 needed for a learning lab, but no ready safe `adk web CallAgent` bootstrap exists. Factory is real; full preparation remains inline in AdkAgentExecutor. Public prepare_configured_agent/prepare_invocation composition helper was not found.

Smallest genuine scope is one DEV identity, text, no concurrency:
1. Authenticated backend context and fresh root from actual `agents/callagent-orchestrator/__main__.py:36-63` factory, authorized discovery/skills/subplaybooks. Do not call main/run_agent or present placeholder as real root.
2. Effective config for original agent identity (not harness name): model/provider/base/key/reasoning. Installed runner.py1181-1212,1592-1670. Factory initial LiteLlm comes from MODEL/default (`agent.py899-908`); factory alone does not prove effective SOAR config.
3. Private tool-auth bridge: call_sub_agent rediscovers and propagates tool_context.state (`agent.py273,334,380-408`), so auth at root construction alone is insufficient. Do not put keys/auth in exportable Session.state/EventActions.state_delta/EvalCase/SSE/logs. Existing safe composition helper not found. ContextVar override at module load is task-local and not guaranteed in Web's SSE/model task.
4. Prepared App/loader for normal SDK Web Runner/SessionService, isolated lab sessions, rebuild per authorized experiment, no multiuser private-root cache. First test without files/publications and only an explicitly allowed read-only delegation.

Useful minimal extraction would share preparation of root/config/services/identity bindings between existing executor and harness, not tasks/stream/persistence. An independent harness could compose factory+APIconfig+explicit LiteLlm kwargs (SDK lite_llm.py2064-2084), but that is new preparation code, not an existing supported command or proof of full runtime parity. It still needs private auth bridge. Do not recommend real credentials until that boundary is solved/tested.

CallAgent's children remain remote A2A services, not BaseAgents to import into one giant Web root. A2A wrapper208 would expose wrapper Events, not automatically internal CallAgent load_skill/call_sub_agent observations.

## Lab fidelity boundaries

A genuine scoped harness could retain real CallAgent instructions/skills/tools, resolved user/model and allowed A2A calls. It does not automatically preserve SOAR history hydration, envelope guardrails, Task lifecycle/usage/final publication, attachments or other execution steps. Do not call it a production-runtime replacement.

For attachments, additional artifact service/registry/capability/context bindings are needed. Important conditional source finding: installed artifact_tools.py187-196 injects image/PDF bytes only into model request, not Session.events. AppDetails instructions/declarations cannot recover those bytes. Admiral independently reread70-196: native path is gated by model vision/pdf_input capability; textual extraction branch returns text/chunk in tool response. This DOES NOT prove the user's sample PDF took native path; supplied Task already reports text. Native Event schema compatibility alone cannot certify full model-visible context.

## Recommended first empirical proof

Existing real native export -> exact Web session converter offline. No agent/root/bootstrap required by cli/utils/evals.py43-54. Can empirically compare grouping, IDs, authors, parts and final against captured source/Task, without model/tool effects. Still requires narrow read/local import/conversion authorization, not currently given. It does not prove a new Web execution, full historical AppDetails or every request-only model input. Save-as-case does not judge; RunEval runs NEW inference and needs separate authorization.
