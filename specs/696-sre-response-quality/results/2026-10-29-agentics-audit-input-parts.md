# Audit of task inputs and ADK parts

Read-only audit at Agentics commit `7a1d0475e9262b037e692ea3f897a549483ede77`, using existing API snapshots and Mongo read-only. No judges/LLM/POST/writes.

## Findings

- Root `securityalertanalysisv2`: 27 history messages/parts/extensions (`user=1`, `agent=26`), first user part 16,722 chars, final status one text part 4,002 chars.
- `similar-incidents-analyser-agent`: 23 history messages/parts, `user=1`, `agent=22`, first user part 126 chars, final status 2,761 chars, 11 complete tool pairs.
- Current `first_user_text()` selects only the first user message's first non-empty text part.
- Current `build_invocations()` creates one user `Content` with one `Part(text=query)` and one final response Content. Agent turns, later user messages/parts, non-text parts and status parts after the first text are not passed to the judge.
- Tool records remain separately correlated via extensions and are not lost when present.
- Frontend joins parts for display (`run-inspector.tsx`); raw Mongo/API does not contain a pre-concatenated input. The simple API projection also selects the first user/status part. Full API history is not byte-identical to Mongo in observed digests despite matching counts/roles/lengths; contract must be fixed before treating API text as raw-equivalent.

## Approved direction

Preserve ordered `(role, message_index, part_index, kind, text)` units. Do not join strings. Map text units to separate ADK parts where the evaluator supports it. Do not mix child task histories into a root playbook invocation. Keep root and individual task semantics.

Need decide separately whether agent history turns become model Content or remain structured transcript/provenance; ADK's current `Invocation` builder exposes user content, final response and intermediate tool events, so this requires a contract-aware implementation rather than simply adding a list. Maintain legacy `Execution.query` until the evidence contract is versioned.
