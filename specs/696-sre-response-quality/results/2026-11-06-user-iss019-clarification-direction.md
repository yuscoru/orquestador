# User clarification direction — not a full delta approval

User exact message2026-11-06:

> necestio aclaracion : que quieres decir con selecconar N antes de leer eventos? No quiero aplazar delta programado, se debe poder lanzar le evaluacion por target para el delta. Y no se tampoco a que te refieres con conservar puntuacones fraccionarias y aplazar su representacin por rubbrica en Quality

## Binding direction / not inferred

- R4 delta DEFER proposal explicitly REJECTED. Must support launching evaluation by target for delta; retain requirement, design actual working path in same native engine. Do not treat user direction as authorization to invent wire fields/default periods, launch cron/services or implement API/CLI/runner changes.
- R5 selected-first policy NOT approved: user asks what it means. Explain N counts source Tasks/executions, not Events or judge numSamples. Metadata must resolve candidate/subject before sampling; selected-first avoids fetching native bodies of unsampled Tasks, but may yield fewer than N scored Tasks if evidence unavailable. Alternative N with usable evidence implies inspecting more candidate native sources, with explicit bounded eligibility/exclusion policy. Neither interpret low-quality response as unusable evidence nor unavailable as0.
- R2 fractional-case display waiver NOT approved: user asks what it means. Explain native per-Task multi-invocation rubric mean (e.g1/0→0.5) vs current API case-rubric Literal0|1, not blanket metrics incompatibility or a need to change ADK scores. Numeric metrics/distributions/window rubric rates support fractions; binary case DTO labels fraction unscored. API/Quality scope remains deferred unless user explicitly changes it; no assumption that user accepts display limitation.

No new implementation/ADO/commit/package/network/DB/provider/services authorization. Four provider defects R1/R3/R6/R7 remain recorded, no fixes assigned yet; T135 not closed. Need clarify choices/design, not quietly remove delta or coerce fractions. Possible design distinction to investigate: explicit business intent to evaluate delta is NOT caller identity/scope authority; server must derive actual window/scope/checkpoint under existing approved run permission. Do not reopen deferred ISS017 merely because an operation mode is requested.
