# 696-agentics-45 — prepare runtime cleanup trace, no evaluation

User approved preparing capture and selecting a DOCX activity window, explicitly before any evaluation. Goal: evidence-based cleanup of tools/sre-response-quality/sre_eval and surrounding runtime, not semantic changes or immediate removals.

ANALYZE scope: inspect existing instrumentation and design minimal safe Python file/function/line trace/coverage for standard in-process runtime; separate imported vs executed, application vs library, conditional/error paths. Do not modify running process, code, shared env/config or restart now. No evaluation/POST/LLM/writes/index commands.

User-approved read-only activity selection: narrow aggregate/query of source task metadata for docx-generator-agent, fields/counts/time boundaries only; do not fetch/export prompts/payloads/responses/credentials. Use approved existing DB configuration silently, collection projection/time-limited query; avoid full scans where possible. Report timezone-aware candidate range, completed/eligible distinction, scan threshold risk, source timestamp and limits. Do not call scoring/extraction routines that may invoke judges or write tracking. If eligibility cannot be known from metadata say so, do not inspect raw payloads just to infer it.

Deliver tracing plan: supported runtime launch/instrumentation method, no secrets captured (no locals/args/source data), concurrency attribution to specific run/task, footprint/timeouts, required restart or wrapper/local file modifications and later authorization, outputs outside Git until sanitized, comparison with static census. Demonstrate no reliance on observed absence as proof of dead code, preserve exception/recovery/other target branches. Explicitly distinguish sre_eval subpackage from whole tools runtime. Return proposed exact JSON historical window sample1, no request execution. Current SystemDev runtime PID62635 remains untouched.

No implementation/commit/push/ADO, no cleanup deletions. Results recorded by admiral on receipt. Branch feature/696-sre-response-quality.
