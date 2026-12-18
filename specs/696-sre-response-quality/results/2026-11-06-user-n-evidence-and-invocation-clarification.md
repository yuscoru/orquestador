# User direction: N with sufficient evidence; target delta retained; invocation meaning requested

User exact:
> ok. en el caso 1, seleccionar ejecuciones con evidencias suficientes. caso 2 no se aplaza y caso 3 sigo sin entender que te refieres si una task contiend dos invocaciones y una rubrica ... que son dos invocaciones?

Binding direction:
- R5 user chooses N executions with sufficient evidence, NOT selecting N first with no replacement. Need bounded evidence-eligibility selection design; no unbounded reads/retention, no scores0 for unavailable. Sufficient evidence is source eligibility, not passing judge/quality. AppDetails still not required. Exact scan/shortfall/exclusion/cursor policy must be specified honestly, not invented from this phrase.
- R4 target delta required, deferral rejected again.
- R2 user has NOT accepted fractional display waiver or authorized API/Quality changes; asks what two invocations means. Avoid claiming real multi-invocation Tasks from synthetic fixture.

Source verification in this turn: read pinned SDK evaluation_generator.py205–389. convert_events_to_eval_invocations groups Events by invocation_id, uses user content/final/intermediate tool/text Events for each group. One group can contain many model/tool interactions; individual tool calls or judge calls are NOT automatically new native invocation cases. Native proofs216/217 each showed ONE invocation per selected real Task. Multi-invocation Task example from DONE228 tests was synthetic; do not present it as observed production behavior or merge unrelated same-session/child Tasks.

Next source-only ASK696-agentics-230: prove actual current runner Task↔root invocation mapping including any resume/input-required/retry paths and distinguish session/child invocations. No imports/tests/env/private state/real DB/models/SDK patches/package/service/writes/branch/commit permitted. Need evidence before proposing consumer changes for a hypothetical native multi-invocation Task. No new implementation assigned; phasePLAN, T135 not closed.

## Subsequent user decision — keep current API contract

User exact: «pues nos quedamos con lo que adminte la api».

R2 direction settled: retain current API/Quality contract, no fractional case DTO expansion, no API/Quality code work. Global/per-case metric scores and window rubric rates may remain fractional where the existing API supports them; case rubric verdict remains binary0/1 per existing DTO. Never round/threshold/revote native results to force compatibility, never turn unavailable into0. Do NOT infer permission to discard attributed native invocations, collapse unrelated Tasks or change the scorer from this choice. Rare/unproven multi-invocation Task mapping still under source-only ASK230; distinguish existing binary representation from native unavailable.

This is scope/contract direction, not acceptance of DONE228, service startup, new implementation assignment or delivery authorization. R4 delta retained and R5 N with sufficient evidence remain binding. Need finish actual target-delta/eligibility bounded design and four provider corrections under proper workflow.
