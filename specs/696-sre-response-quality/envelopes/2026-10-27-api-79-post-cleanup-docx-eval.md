# 696-api-79 — one post-cleanup historical DOCX evaluation (repeat of reference)

User explicitly authorized on 2026-10-27, in the admiral session, ONE evaluation to verify the evaluator after cleanup batches A–I (Agentics HEAD 0a01b33). Accepted: real judge cost (~70k tokens, as reference), DB write of one historical-validation result plus tracking/usage, no checkpoint advancement, no retries.

Reference to compare: task d95741b0-1b9a-4178-b72f-b01998e76dcc, run b8bc5c118c014ed38fe6cdb0a0fc161a (quality 1.0, hallucinations 1.0, 5 LLM calls, 68,272 tokens, accounting adk_events).

Body: identical to envelopes/2026-10-26-single-docx-traced-eval.md (docx-generator-agent, trigger scheduled, eval_historical_validation true, window (2026-10-26T08:59:59.999999Z, 2026-10-26T10:00:00.000000Z], sample 1).
Target URL and credential source: as in that envelope. Runtime: SystemDev PID 192219, standard mode, no trace wrapper (the trace arm conditions of api-28 do not apply).
Budget: EXACTLY ONE POST. No retry, no resubmit on timeout, no redirects. Ledger reserved before submission.
Afterwards: Agentics ANALYZE read-only verification of persistence, cursor, accounting and loaded code.
