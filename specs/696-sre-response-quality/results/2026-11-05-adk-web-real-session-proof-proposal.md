# ADK Web / native DocumentDB — user requests an executed proof

Status: DISCUSSION / source-only preparation. No live read, SDK import/conversion, target, tool, judge, Web startup, install or implementation authorized/executed in this turn. User explicitly wants empirical comparison rather than repeated source-only assumptions. CR-013 remains paused. Portal remains delivery direction; Web is a requested laboratory for understanding/verification.

## Reconfirmed installed source (ADK1.27.5)

- `google/adk/cli/adk_web_server.py:1334-1379`: add-session reads Session from its SessionService, calls `evals.convert_session_to_eval_invocations(session)`; loads root only afterwards to build initial empty state; writes EvalCase.conversation. It does not call a judge there.
- `google/adk/cli/utils/evals.py:43-54`: that wrapper passes session.events directly to `EvaluationGenerator.convert_events_to_eval_invocations(events)`. No agent runtime needed for this conversion alone.
- `google/adk/evaluation/evaluation_generator.py:271-330`: groups by native invocation_id, takes user events as user_content, last eligible final as final_response, retains intermediate content with function calls/responses/text. Not a lossless copy of every field. Exact final selection requires observed data and flags; do not simplify to last text/tool.
- `google/adk/cli/adk_web_server.py:1481-1530`: RunEval builds LocalEvalService, calls _collect_inferences FIRST and _collect_eval_results afterwards. Saved session is a case/reference, not proof RunEval evaluates the identical old capture as actuals.
- `evaluation_generator.py:224-269,333-364`: new inference uses SDK Runner with request-interceptor plugin and generates AppDetails from real requests before conversion. Session-to-case conversion above does not capture historical system instructions/tool declarations. This explains a real information difference between saved Events and full fresh-evaluation input.
- `google/adk/events/event.py:81-100`: final detection depends on skip_summarization, long_running_tool_ids, function call/response presence, partial and trailing code-execution result. A safe projection must preserve classification-relevant fields; suppress private reasoning/auth without claiming a universal byte-identical roundtrip.

## What this does and does not prove

Runner source persists Event.model_dump in embedded sessions.events (prior211). Thus SDK Event compatibility is source-supported, but an actual deployment document has not been read or validated, and Mongo dot/dollar sanitization may change payload keys. Task A2A/graph remains a separate translated representation, not these Events.

No native pointer/source attribution/completeness/AppDetails/final parity is magically established by source inspection. The user is right that an empirical proof is still missing.

## Smallest empirical comparison proposed (NOT authorized)

1. Narrow authorized, read-only projection of the completed selected Task's candidate native capture. No Session.state, auth/state deltas, signatures or private reasoning; no full context/conversation dump. Establish unambiguous task/session/invocation identity or report ambiguity, not guessed join.
2. Validate retained native Event fields/IDs against installed SDK; do not silently generate replacements for missing IDs. Account for storage key sanitization and projection differences.
3. Execute EXACT same SDK session.events→Invocation conversion used by Web, offline/no services/models/tools. Compare invocation grouping, authors/order, multipart final, native function IDs/args/responses, missing fields and native/A2A published final. Record only safe structural deltas, not raw business data/secrets. This is a real executable SDK proof, not a synthetic example or a hand-built adapter.
4. If user wants a separate real-agent Web laboratory, bootstrap the real CallAgent with authorized discovery, effective model/endpoint/provider key and runtime/tool/artifact context. Isolated single-identity dev process; no secrets in browser/state exports/logs/Git. Fresh execution cost/tool effects require separate explicit scope. Do not click Web RunEval expecting no reexecution. A later bounded judge run is separately authorized.

## Why CallAgent Web startup is not just root_agent export

Committed `agents/callagent-orchestrator/__main__.py:36-63`: authenticated async factory discovers allowed agents and fetches skills/subplaybooks from real request state. `main():65-83` starts A2A via run_agent; it is not the callable Web should invoke per message.

Installed `soarplus_runner/runner.py:1181-1274`: factory + auth/model-key resolution + artifact service precede SDK execution. `:1570-1670`: actual model/provider configuration and per-request env overrides are applied inside AdkAgentExecutor after SDK Runner construction. Factory alone therefore does not reproduce effective runtime configuration.

Subagents are discovered remote services called through call_sub_agent, not necessarily all BaseAgent children that must be imported into Web. Do not propose copying all agents into a giant ADK root tree.

Worker215 received: `2026-11-05-agentics-215-real-callagent-web-bootstrap.md`. No ready safe shared preparation helper; genuine single-identity text lab needs effective configuration and private tool-auth bridge, not full eventstream212. No real credentials in exportable Web Session.state. Remote subagents need not be imported. No implementation/read/conversion authorized yet.

Additional conditional fidelity limitation recorded first as ISS010/R18: read_artifact native image/PDF path appends bytes to model request only, not Session.events (installed artifact_tools.py175-196; capability gate70-78 and text branch145-173). Admiral reread source. Exact Web conversion of a real native capture is useful executed evidence, but not proof of every model-visible input nor full historical AppDetails. User example includes extracted text; do not claim its PDF content was absent. No actual artifact read or new capture initiated.
