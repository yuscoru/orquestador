# Evidence parity v2 implementation

Status: implemented in Agentics working tree, no commit/push/ADO/runtime evaluation.

## Changes

- `EvidenceProjection.tool_records()` now preserves complete functional tool args and outputs/errors with ID, name, order and phase.
- Catalog/safe_input/allowlist no longer filter the judge payload.
- `build_invocation_events` no longer calls `allowed_tool_args`; JSON objects/lists/scalars and text retain their values, using the ADK-required response mapping wrapper where necessary.
- `user_text_parts` preserves text parts of the first local `role=user` message as separate ADK Parts; A2A `role=agent` status messages remain outside input.
- Execution/scoring path carries request parts and unredacted evaluation payload; persistence/audit redaction remains unchanged.
- Root/subtask selection and child isolation remain unchanged.
- Added `tests/test_evidence_parity_v2.py` and updated historical tests.

## Validation

Focal tests: 61 passed.
Global Agentics suite: 337 passed; 3 pre-existing failures in `test_similar_incidents_evidence.py` due legacy APIs. No judges/LLM/POST/persistence.
`git diff --check` only reports pre-existing README trailing whitespace.

ADK limitation: `FunctionResponse.response` requires a mapping; list/scalar/text outputs are wrapped as `{"output": value}` without changing the contained value.

Open follow-up: decide whether to remove publication allowlist audit metadata in a later phase and update checkpoint/task tracker. No persistence/API/frontend/v4 changes.
