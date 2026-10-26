# 696-agentics-41 — partial / blocked startup

Reported by Agentics; no independent runtime revalidation by admiral yet.

- HEAD 3858b4018949127d6a979bc2115c6b6be4756363, feature branch; preexisting dirty tree preserved, no product edits.
- Prepared `/tmp/sre-system-dev-venv-696-41-clean`; runner0.1.2 pinned096ac69f2a9d20621f608c610d5f7b192cc15285, ADK1.27.5, Python3.12.11, coherent OTEL1.38.0.
- Metadata/import checks passed; uv pip check passed (268 packages). No-serve preflight failed readiness solely OPENAI_API_KEY_missing; no DB connected/judge/target calls.
- Effective defaults sample0(all),scan300,seed7,min_sample1; no historical defaults forced.
- No PID/service started;8080 absent. No eval, DB/index operations, commits/push/ADO.

Startup blockers:
1. Pinned runner unconditionally calls task_store.create_indexes and _ensure_session_indexes at startup (temporary runner source runner.py2518-2523,2498-2504; task_store.py115-130). Current envelope forbids index commands. Needs explicit authorization for narrowly scoped idempotent startup index bootstrap; no bypass or modification performed.
2. Approved root-owned0600 process judge secret path missing; OPENAI_API_KEY absent. Do not reuse chat key or print secret values.
3. Genuine DEV API authorization evidence pending API worker.

Initial runtime `/tmp/sre-system-dev-venv` preserved, not recommended (dependency check failure); clean runtime above passes checks. Preparation scripts in /tmp, ephemeral. API/frontend results separate and pending. User decision required; authorization for evaluations remains withheld.
