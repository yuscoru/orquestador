# User-provided Monitoring sample — structural inventory only

2026-11-05. Only the USER-PASTED responses were inspected. No endpoint/DB/artifact/model called, no SDK import/conversion/test run. Not a sanitized native Event export. Do not copy raw pasted payload into files/messages: it includes apparent credentials and private business content. This note deliberately retains only safe structural facts and opaque execution IDs needed for scope.

## User direction

Launch evaluation DIRECTLY from a user's own Monitoring execution detail, without targets/tags catalog, global target selection or a mandatory preconfigured targets.json entry. Reuse ADK-style metric/criterion/threshold/rubric configuration in that contextual dialog. No agent/tool rerun. This is product intent/discussion, not approval of implementation, credential reuse, API/DB reads or judge calls.

## Claimed endpoint and identity references

- `/agents/tasks/540e19cf-6241-4444-9378-402a0bbd08f5` — full root Task supplied in chat.
- `/agents/agent-executions/context/b5f29bdb-5379-4601-9a65-7df469f98577?fields=graph` — contextual graph representation supplied in chat.
- Root agent metadata: callagent-orchestrator; playbook_name contract-analyzer; status completed. Observed execution timestamps approximately09:09:59–09:16:37UTC on2026-11-05.
- Graph has one superseded placeholder referencing real_task_id root, one preprocessing SystemAgent task, root, and four direct child task records (reviewer, two separate MyDocuments invocations, DataMining), linked by metadata.parent_id=root task ID.
- Child incoming history contextId values differ from top-level contextId in supplied graph. Shared logical context does not alone prove native session or invocation identity. Do not conflate Task.id/messageId/tool_call_id/native Event.id/invocation_id.

## What root full Task actually supplies

- history[0].parts includes expanded historical playbook text and uploaded-file part; original short natural-language query is a separate field in configuration (do not copy the configuration/state).
- load_skill result contains actual skill instructions returned during execution; load_skill_resource results contain actual delegation templates. This is recorded instruction material, not merely today's playbook/skill definition. Does NOT prove full effective system prompt/AppDetails/tool declarations captured.
- read_artifact tool result contains source document text with next_offset=null/truncated=false as reported by the tool. No PDF or external artifact independently read.
- Ten root tool-call/result pairs apparent in the supplied full history: load_skill1, read_artifact2, load_skill_resource3, call_sub_agent4. The four delegations are one reviewer, two document saves, one numeric check.
- Parent includes its actual delegation arguments/results; child internals belong to child records, not automatic parent observation. Root evaluation should include its own direct tools/skills and returned delegation results; evaluating child internals is a separate explicit unit.
- status.message.parts contains full final Markdown delivery; it is NOT the last tool-return message in history. Native ADK final must be compared to this published A2A final before assuming identical scope/text.
- metadata.tool_durations repeats output/timing facts already in history extensions. token_usage_details records model/usage observations; do not score duplicated copies as independent evidence.

## What graph supplies/changes

- Topology/parent links, preprocessing vs root vs children and superseded placeholder give navigation context, not an evaluable whole-context conversation.
- Some history/status text parts are shortened with ellipses while extension JSON can remain very large. fields=graph is not an evaluation export or guarantee of complete text.
- Some child tool response tool_call_id/duration are null; operation in a response payload differs from operation in the paired tool_args in examples. Source is insufficient to safely reconstruct every pair by matching appearance/order.
- Outer isError=false occurs with nested tool result declaring status:error. Neither completed Task nor false outer flag proves all internal operations succeeded. Do not infer failure of whole agent or evaluate its quality from these alone.
- Initial child request text can be truncated in graph; do not substitute configuration conversation_history (which also carries unrelated prior work/private state) as an unrestricted ground-truth history.

## Native ADK distinction

Both supplied responses use A2A Task.history.parts/extensions and metadata. They do not expose native ADK event.author/content.parts.function_call/function_response/invocation_id or complete AppDetails. JSON extensions retain useful source evidence, but direct use of stock native converter still requires actual Events or an adapter/reconstruction—the very intermediate work we seek to avoid.

This sample narrows historical-instruction uncertainty: expanded playbook and loaded skill/resources ARE in supplied task history. Native invocation identity, full effective instructions/declarations and native-record completeness remain unverified because no native event export has been supplied/authorized-read.

## Proposed minimal operation — not an existing accepted payload

Contextual UI submits selected source_task_id and native eval_config. Backend derives trusted context/agent/playbook from authorized source, resolves native invocation(s) and calls SDK evaluate-only. It does not require browser to send whole graph/Task/state or populate a targets catalog. Ambiguous or incomplete mapping returns explicit eligibility/selection feedback; no guessing from names/IDs.

UI exposes metric selection, thresholds (scores are OUTPUT), rubric id/text, allowed judge and samples where applicable; one native config document and backend typed validation. Existing read permission doesn't automatically grant costly command execution under current RBAC; owner-based direct-eval product policy must be agreed, not bypassed with pasted session.is_admin or credentials. Operator chooses scoring; preview/config validation has no model calls.

## Security

Root full-detail configuration extension contains apparent unmasked secrets whereas supplied graph masks those fields. Recorded separately as ISS-012; no values retained here, no validity checked or revocation performed. Never forward either raw response wholesale to judge.

## Evidence follow-ups

- Agentics214 received: `2026-11-05-agentics-214-contextual-task-native-source.md`. Source confirms Task translator mints UUID call IDs/pairs by last author/name, not native FunctionCall.id; current explicit task_ids flow still requires active targets specs/profile, so contextual source_task_id/native config needs new small entrypoint not a targets registration. Native record comparison still not performed.
- API104 received: `2026-11-05-api-104-contextual-eval-task-redaction.md`. Source confirms detail return omits existing redaction applied to context; candidate bug scope pending (ISS012), resolved-task auth edge separate (ISS013). No live retrieval.

All factual observations refer only to pasted representations, not independently inspected deployment. No formal feature delta, code, services, DB/model execution or CR-013 resumption authorized.
