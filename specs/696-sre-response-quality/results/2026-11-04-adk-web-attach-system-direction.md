# Dirección aclarada por el usuario — ADK Web conectado al sistema SOAR+

2026-11-04. Architecture preference, not implementation/model/operations authorization. CR-013 remains paused.

User: «lo ideal es que adk web se pudiese enganchar a nuestro sistema de agentes». This supersedes the local restricted CallAgent factory harness as the preferred direction. Goal is native Web client access to actual A2A-published SOAR runtime, not a copied/local simplified orchestrator.

## Entrypoints

Python __main__.main is bootstrap: it calls run_agent, starts server and registers per-request factory; it is not the function called anew for each conversation turn. Web loader imports a concrete root_agent/App, does not invoke the product main. Calling product main while loading Web would start another blocking server/event loop instead of returning a loadable agent.

To preserve runtime semantics, use agents already bootstrapped normally (or a separately authorized DEV A2A instance), and make a private Web-loadable adapter act as client. Requests exercise the real server's permission/config/hydration/factory/tools/guardrails, rather than reproduce those behaviors in the Web process.

## Proposed bridge, not implemented

ADK Web → local BaseAgent/A2A adapter → authorized DEV agent/pod runtime → response/events back to Web. No extra planning LLM, no production root_agent replacement, no starting main from module import. lab_agents is only a directory containing a valid snake_case Python package for Web to load; it is not a deployment or a special protocol.

Start with CallAgent alone; discovery of all permitted targets via existing API could be a later explicit loader/catalog integration. Stock Web lists local apps, not Kubernetes/AgentCards automatically. Do not create one Web server per target/pod.

Reuse native SDK A2A transport but adapt the verified SOAR seams (208): auth/context outside persisted sensitive Web state; explicit sync or validated polling/terminal behavior; preserve all status.message parts and artifacts separately because stock Task converter can omit terminal text. No direct unvalidated tasks/get fallback or blind retries of target invocation.

## Coverage levels

1. Connection/behavior: selecting an adapter app, sending a real request, getting terminal response. Feasible by source with bridge; not plug-and-play verified in runtime.
2. Full observability: local/remote invocation mapping, native tool call/results/subtasks/instructions. Not automatic over current A2A Task return; Web sees only delivered events. Need explicit permitted evidence export/read projection if full internal trajectory is required. Do not fabricate/inject children as root-observed context. Metrics must declare actual coverage.

No live execution or new code implemented. Future adapter plan must specify exact DEV endpoint/identity/allowlist/timeout/budget, source compatibility and privacy-safe session/event behavior. Any separate DEV runner startup is an explicitly authorized operation, not part of loading the bridge.
