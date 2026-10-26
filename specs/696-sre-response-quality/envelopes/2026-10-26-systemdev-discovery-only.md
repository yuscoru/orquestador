# 696-agentics-42 continuation — guarded discovery-only startup

User explicitly requested publishing SystemDevAgent through existing script and no evaluations. Genuine API auth check api26 now establishes valid credential but missing command capability. Never assert --api-authorization-verified.

Narrow startup42 to existing guarded discovery mode: dev_pod.py --serve WITHOUT --api-authorization-verified, --user-judge-key, --manual-dev-pilot, or --original-agent. Existing dev_agent wrapper returns unavailable/api_authorization_not_verified for calls, no evaluation. This is not gate bypass or product change; source supports serving AgentCard while commands remain disabled. See integration-pilot/dev_pod.py launch/dev_agent. Bootstrap permission from prior42 remains unchanged.

Start only if actual preflight ready and8080 absent. Existing approved process secret and clean runtime; no mode edits, permission writes or POST. Verify local AgentCard/listener; optional readonly service discovery check must distinguish visible mapping vs absence. Do not claim evaluation-ready. If guarded serving is not safe/possible under source, report blocker rather than use original-agent mode.

Reference results/2026-10-26-api-26-dev-auth.md. Assignment42 still requires one final DONE/BLOCKED. No evaluation request authorized.
