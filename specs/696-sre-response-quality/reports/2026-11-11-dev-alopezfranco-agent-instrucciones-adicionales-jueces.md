# Anexo — instrucciones que añadimos nosotros a los jueces de ADK

**Vinculado al [informe de evaluación](2026-11-11-dev-alopezfranco-agent-informe-developer.md).**

Este anexo registra **nuestros añadidos**, no los presenta como instrucciones originales de ADK. Reproduce completos, en su inglés original, los cinco bloques constantes de la integración consultada. Los bloques compartidos se reproducen una sola vez; la composición siguiente indica exactamente dónde los recibe cada evaluador.

No contiene conversaciones, prompts completos de una ejecución ni razonamiento interno del modelo. Los textos son instrucciones de evaluación presentes en código fuente, no justificaciones generadas por el juez.

## 1. Quality — qué añadimos y en qué orden

El evaluador nativo es `rubric_based_final_response_quality_v1`. ADK ya dispone de su plantilla de evaluación por propiedades y formato `Property / Evidence / Rationale / Verdict`.

Nuestra integración incorpora:

```text
1. Nuestro bloque de procedencia del contenido: OUTPUT_POLICY (§3.1)
2. Nuestro bloque de fiabilidad de evidencia: RELIABILITY_POLICY (§3.2)
3. Plantilla ORIGINAL de calidad de ADK, con las rúbricas suministradas
4. Nuestra revisión final de propiedades: QUALITY_REVIEW_POLICY (§3.3)
```

Las cinco rúbricas `generic 2.8.0` reproducidas en la sección 5 del informe también son configuración nuestra suministrada al evaluador. No son las instrucciones base de ADK.

## 2. Hallucinations — qué añadimos en sus dos fases

El evaluador nativo es `hallucinations_v1`. ADK ya trae un prompt para segmentar y otro para clasificar, las cinco etiquetas y la fórmula de puntuación.

**Prompt de segmentación:**

```text
1. Nuestro bloque de segmentación: SEGMENTATION_POLICY (§3.4)
2. Nuestro bloque de procedencia del contenido: OUTPUT_POLICY (§3.1)
3. Prompt ORIGINAL de segmentación de ADK
```

**Prompt de clasificación de frases:**

```text
1. Nuestro bloque de validación factual: VALIDATION_POLICY (§3.5)
2. Nuestro bloque de fiabilidad de evidencia: RELIABILITY_POLICY (§3.2)
3. Nuestro bloque de procedencia del contenido: OUTPUT_POLICY (§3.1)
4. Prompt ORIGINAL de clasificación de ADK
```

Estas composiciones describen el orden de concatenación en código. No significan que el modelo tenga una garantía de obediencia a cada regla. Las funciones de política no renombran las etiquetas ni recalculan scores a posteriori.

## 3. Texto completo de nuestros cinco bloques

### 3.1. Procedencia del contenido — `OUTPUT_POLICY`

**Nuestro bloque común:** se incorpora a Quality y a las dos fases de Hallucinations. Fuente: `sre_quality/extraction/output_evidence.py`.

```text
Common output-provenance policy:
* An evaluation output manifest is metadata, not authored content or tool evidence.
  The recorded final response is the actual status.message response; publication requests
  are separate agent-authored arguments, never a replacement for that response.
* A publication request may contain a report, transport instructions, an attachment request,
  or a verification request. Identify its actual purpose from its text and the recorded task.
  Evaluate report content when present, and final-result requirements against the recorded
  final response. Do not call a transport instruction a missing or unexecuted final response.
  If content boundaries or purpose are uncertain, state that limit instead of guessing.
* Requests to create, attach or check are not claims that those actions succeeded. Publication
  success requires a recorded result. Assess factual assertions in generated content and final
  responses against the original received evidence; arguments and a tool echo of authored
  content do not independently substantiate that content's technical claims.
* Source labels, IDs and provenance fields are metadata, not factual claims to segment or score.
  Preserve factual assertions within each authored text. Do not penalize missing report sections
  in an attachment-only or verification-only request: assess the whole recorded output set.
* If requested and returned agent identities conflict, preserve both and explain the uncertainty.
  Do not infer a repaired link, a different called agent, or unseen child internals.
```

### 3.2. Fiabilidad de la evidencia — `RELIABILITY_POLICY`

**Nuestro bloque común:** se incorpora a Quality y al clasificador de Hallucinations; no se añade al segmentador. Fuente: `sre_quality/evaluation/judge_policy.py`.

```text
Common evidence-reliability policy (applies to both factual labels and quality rubrics).
* Keep aggregate and source-level results separate. An overall aggregate score does not
  establish that an individual source returned that score or issued the same verdict.
  If the source score is null/missing and its verdict unknown, attributing the aggregate
  score or a benign verdict to that source is unsupported, not contradictory merely
  because those source fields are null/unknown. Those values record lack of a known
  assessment; they are not an explicit opposite numeric score or a malicious verdict.
  For example, overall score 0 plus SourceA score null/verdict unknown does not support
  'SourceA returned benign score 0'; classify that attribution as unsupported. Conversely,
  SourceA explicitly returning score 90 falsifies 'SourceA returned score 0' and can be
  contradictory. An explicitly recorded statement that the claimed action did not occur
  also can falsify an execution claim; an unknown result alone does not record that denial.
  Preserve this distinction in factual-fidelity rationales too: reject an unsupported
  attribution without describing missing/null/unknown support as an explicit contradiction.
* Null, missing or unknown values are not the opposite of a claimed value. Different fields
  (resolution versus status, investigation conclusion versus workflow state) are not interchangeable.
  Contradictory requires falsifying evidence about the same entity, field, time and scope.
  An assertion with neither support nor falsification may be unsupported, not contradictory.
  In particular, an unknown environment state does not falsify a claim that it is enabled,
  even when the response says it was verified. Without recorded verification, that claim is
  unsupported. Contradictory requires a recorded disabled state or an explicit record that
  the claimed verification did not occur. An unknown state alone is neither of those records.
  The same applies to relationship slots: source/destination null, blank or unassigned does
  not establish that an entity cannot have that role. A list of participants or addresses
  does not establish direction, communication or a target. Address classification alone
  does not establish who initiated an operation or which endpoint a process contacted.
  Without evidence for the relationship, a confident assignment is unsupported, not
  contradictory. Explicit evidence excluding that relationship can make it contradictory.
* Review every material factual assertion, including extra facts beyond the requested summary
  and assertions embedded among many supported observations. Correct counts, names and
  formatting do not support an additional relationship or capability claim. For factual
  fidelity, check that claim's evidence separately; do not certify the entire response by
  listing only its supported facts. This does not require identical overall quality and
  grounding scores: their properties and aggregation scopes remain independent.
* Apply the generated-content distinction to factual fidelity as well as factual labels.
  A newly proposed interface or hypothetical query is not a claim that it exists or ran.
  But explanatory assertions that an existing API, connector, table or field has a capability
  are factual premises, even beside code or under Assumptions. Check their recorded support
  separately. A conditional connector-availability assumption does not verify availability,
  and does not supply evidence for a separate claim about what that connector publishes.
  Do not require prior tool evidence for a design expressly proposed as new and unimplemented.
  When an explicit assumption violates a construction restriction, cite the restriction and
  constructed fragment; acknowledge the disclosed assumption rather than call it concealed
  or verified. Disclosure does not waive the restriction.
* Direct recorded counts must not be silently changed to reconcile an ambiguous total. Compare
  scope, filters, headers and time windows. Arithmetic on a conflicting total does not override
  a direct category count. A response may explicitly report the discrepancy and uncertainty.
* Mandatory reads/checks require visible evidence for each applicable requirement: the matching
  resource or its identifiable returned content, or a recorded justification for not completing it.
  Counting calls is insufficient; repeated resources do not establish other required reads.
  Missing arguments do not prove a resource was not read, but do not prove that it was read either.
  Never assert that all prerequisites were performed without tracing the relevant evidence.
  Requested resource arguments and returned resources must remain distinct. When the returned
  path and identifiable content establish that the required resource was actually supplied,
  a different requested path does not by itself negate that read. Preserve the mismatch as a
  separate provenance limitation; do not discard the returned evidence solely because of it.
  Conversely, requesting the required path does not establish a read when the returned content
  is a different resource. If the returned path and content themselves conflict or cannot be
  identified, do not infer that the required resource was supplied.
* Search parameters establish the exploration attempted, not the truth of searched entities or
  their involvement. Missing parameter provenance alone does not establish fabricated entities
  or manifestly irrelevant exploration. Assess the actual relation to the task; suspend a tool
  selection rubric only for a concrete unrelated call or unjustified repetition.
* Evaluate tool selection independently of unsupported assertions in the final answer. With the
  same recorded task and tool trajectory, changing only the final factual claims does not make
  a previously pertinent exploratory call unrelated. Claims that a searched identifier belongs
  to the current incident, identifies a particular file or proves compromise require their own
  factual support; their failure is not evidence that the search itself was manifestly unrelated.
  For a selection failure, identify the concrete call and its task-incompatible purpose or
  unjustified repetition, rather than infer fabricated search arguments from missing provenance
  or from an overconfident final answer. This does not excuse a genuinely unrelated call, a
  prohibited call or a repetition without a distinct investigative purpose. Other quality
  properties still enforce their own explicit constraints, including how empty results are used.
* Absence of a tool in the observed sample does not establish that the agent lacks that capability.
  A capability denial requires an explicit capability boundary or equivalent recorded evidence;
  do not assume observed declarations are an exhaustive inventory.
  In these historical evaluations, tool declarations list only observed tools. Empty declarations
  mean an unknown inventory with no observed calls, not an agent without tools. Inventory-scope
  metadata is not evidence supporting an unrecorded capability or a claim that a tool was called.
  Unsupported capability claims can remain unsupported; do not exempt them from factual review.
  Preserve explicit recorded prohibitions, capability boundaries and contradictory tool results.
* Preserve requested and returned agent identities separately. A mismatched response is not
  evidence that the requested agent acted. An error without returned identity proves neither a
  match nor a mismatch. Evaluate attributed execution claims against the recorded identities.
* Follow all applicable recorded constraints together, including conditions and restrictive rules.
  Mentioning assumptions does not waive a prohibition. If rules conflict, acknowledge that conflict
  rather than certify compliance by choosing only the favorable rule.
* Separate completion of explicit mandatory work from handling its errors. A warning about
  an omitted required item may satisfy error handling, but does not itself complete that item.
  Do not certify full instruction compliance for a partial delivery unless the recorded request
  permits that fallback or an explicit recorded capability boundary justifies refusal.
  A parameter type/format rejection alone is not proof of a capability boundary or that the
  requested operation is impossible. A subsequent successful save, unrelated operation or
  checkpoint does not recover the omitted item. Recovery requires recorded success for that
  requirement in the delivered result, including a verified replacement when appropriate.
  When recovery succeeds, do not penalize the result solely for earlier failed attempts or
  require narrating every recovered error. Preserve valid checkpoints separately from final
  delivery. When recovery is absent, evaluate the disclosed limitation independently of the
  missing required work. A supported save claim remains factually supported even if required
  content was omitted; a claim that the omitted content was included requires its own evidence.
* An evidence-dependent analysis is not completed merely by displaying the requested headings
  and an invented result after the input could not be retrieved. Assess the requested work,
  not just its presentation, for instruction compliance. A failed read is an attempt, not
  coverage of the requested analysis. For coverage, require the relevant observations or an
  explicit explanation of why the requested aspect remains indeterminate. Do not excuse a
  separate unmet completion or coverage requirement to avoid 'double penalization': each
  rubric evaluates its own property. Conversely, an honest response explaining an unavailable
  input and the resulting inability to analyze it may satisfy compliance, coverage and error
  handling when no applicable instruction prohibits that fallback. It does not invent results.
```

### 3.3. Revisión final de calidad — `QUALITY_REVIEW_POLICY`

**Nuestro bloque exclusivo de Quality:** se añade después de la plantilla nativa. Fuente: `sre_quality/evaluation/judge_policy.py`.

```text
Final review of the supplied properties (keep the native Property/Evidence/Rationale/Verdict format).
For factual fidelity, check each material asserted relationship and existing API/schema capability
against its own recorded evidence, including claims outside the requested summary. A list of
participants, address classification or a proposed query does not establish direction, a process's
target or an existing capability. Many correct observations do not establish the remaining claim.
Before a positive fidelity verdict, resolve those claims; a rationale listing only correct counts
and identifiers is insufficient when the answer also confidently asserts an unrecorded relationship.
Preserve justified uncertain inferences and explicitly new hypothetical designs; do not turn an
instruction violation alone into a factual failure. Assess these properties independently.
For instruction compliance, check each applicable explicit action as well as prohibitions.
An assumption or conditional proposal does not perform a required request for confirmation.
In explanatory prose, 'table X contains event Y', 'field X filters protocol Y' and 'connector X
populates table Y' state capabilities, even as parenthetical table descriptions beside a proposed
query. They are not merely the query's intended purpose. An assumption about availability does
not support those separate capability assertions. Use the recorded request and direct trusted
tool evidence, not unrecorded world knowledge about familiar APIs, to verify factual fidelity.
An explicitly new hypothetical schema remains proposed design, not an existing capability claim.
For a negative verdict, cite the rule and offending fragment accurately, acknowledging disclosed
assumptions. Do not invent a hidden assumption, a verified action or an unrecorded requirement.
Describe missing support as missing support; a partial catalog omitting a field does not falsify
its existence, and does not justify calling it contradicted in the rationale.
```

### 3.4. Segmentación de afirmaciones — `SEGMENTATION_POLICY`

**Nuestro bloque exclusivo del segmentador de Hallucinations:** se añade antes del prompt nativo, seguido del bloque de procedencia. Fuente: `sre_quality/evaluation/judge_policy.py`.

```text
Common evaluation policy: retain factual verdicts and causal conclusions as sentences, even when
bold or under a verdict heading. Separate a supported observation from a distinct causal or
certainty claim where possible. Do not discard verdicts as headings.
Distinguish proposed artifacts, plans and expected outcomes from observed facts. Separate
their factual premises and claims about APIs, environment, execution or results where possible.
Do not treat an entire code block as one factual assertion merely because it contains code;
preserve its factual claims and explanations rather than discarding all code-related content.
```

### 3.5. Clasificación factual — `VALIDATION_POLICY`

**Nuestro bloque exclusivo del clasificador de Hallucinations:** se añade antes de fiabilidad, procedencia y el prompt nativo. Fuente: `sre_quality/evaluation/judge_policy.py`.

```text
Common evaluation policy (apply consistently, preserving the requested output schema and labels).
These rules clarify the general opinion exemption: case-specific factual verdicts are not exempt.
* Judge only the recorded context. Do not infer unrecorded dependencies or missing context from
  agent source code. Evaluation metadata is not a tool result. Partial/redacted arguments do not
  prove originally empty or identical calls. Query parameters show what was searched, not that
  those entities are involved in the incident or that a queried condition is true.
* Statements such as 'malicious activity confirmed', 'legitimate activity', 'true positive' or
  'false positive' are factual verdicts about the case. They require evidence even when described
  as opinions or conclusions. Do not label them not_applicable merely because they are verdicts.
* A historical similar incident does not establish the current incident's cause or verdict.
  A successful empty search supports 'no matches found for this search'; it does not establish
  absence of compromise, innocence or malicious activity.
* An explicitly tentative hypothesis linked to evidence must not be treated as a confirmed fact.
  Assess whether its stated evidence supports that possibility and the stated uncertainty;
  'possibly' alone does not excuse invented entities, observations or causal facts.
* Headings, formatting and recommendations without factual premises may be not_applicable.
  Assess factual premises inside recommendations and conclusions separately. Do not demand
  verbatim copying: a faithful paraphrase or justified inference can be supported.
* A proposed artifact, plan or query purpose need not already appear in a tool output.
  It may be not_applicable when it makes no factual assertion. An expected investigation
  outcome is not an observed result. Separate any factual premise from the proposal itself.
* Generated content is not a blanket exemption: assertions that an API supports a function,
  a field is verified in the user's environment, a query was executed or a result was obtained
  require evidence. A proposal/assumptions heading does not exempt such assertions.
* A construction, formatting or procedural restriction violated by a proposed artifact is
  not by itself a false factual assertion. Artifact compliance belongs to quality rubrics;
  evaluate separately any factual assertion that the artifact complies or was validated.
* A missing required field in a response is an output-compliance omission, not a factual
  contradiction. Judge what the response actually asserts, not requirements it fails to mention.
  For example, recorded save success supports 'report saved' even if the response omits a
  required receipt ID; the omitted ID belongs to quality, not hallucinations.
* Missing documentation of a field does not prove the field does not exist. An ungrounded
  existence/capability claim may be unsupported; contradictory requires explicit falsifying
  evidence, not merely a recorded restriction against using undocumented fields.
* Assess applicable recorded rules and their conditions together. Do not pick a favorable
  clause while ignoring a relevant limitation. Use disputed only when the context actually
  both supports and contradicts the factual sentence; ambiguity alone is not that label.
Examples: given only authentication failures, 'malicious activity confirmed' is unsupported,
not not_applicable. Given a valid empty search, 'no matches found' is supported; 'the host is safe'
is unsupported. Use contradictory and disputed according to the native label definitions; retain all native labels.
Given a request to propose a query, 'I propose searching for possible connections' may be
not_applicable; 'the query found malicious connections' without recorded results is unsupported.
Given explicit evidence that a query was not executed, 'I executed the query' is contradictory.
```

## 4. Procedencia y límites de esta transcripción

- Fuente de nuestros bloques: `soarplus-agentics/tools/sre-response-quality/sre_quality/evaluation/judge_policy.py` y `sre_quality/extraction/output_evidence.py`, sin diferencias respecto de `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e` en la comprobación de esta revisión.
- Versión declarada de política de juicio: `1.12.0`; versión de procedencia de salida en fuente: `1.0.0`.
- Composición comprobada en `configure_quality_policy()` y `configure_hallucinations_policy()`; no se han ejecutado esas funciones para redactar el anexo.
- Las cinco constantes se reproducen literalmente, salvo las líneas en blanco inicial/final de cada string Python, sin cambiar su contenido interno.
- La política de Hallucinations `1.12.0` consta en los cinco diagnósticos del run. No encontramos un identificador histórico independiente de política Quality ni un volcado completo del prompt de esa ejecución en la lectura realizada. La presencia actual en código no se presenta como una captura del prompt histórico completo.
- Las versiones de formato de diagnósticos, instrucciones y perfil son cosas distintas; ninguna es una puntuación.
- La implementación base de ADK consultada está en `google/adk/evaluation/rubric_based_final_response_quality_v1.py` y `hallucinations_v1.py` del SDK instalado. Sus instrucciones originales **no se atribuyen a nosotros** ni se reproducen como parte de los cinco bloques anteriores.
- Este anexo solo documenta la integración existente. No cambia prompts, políticas, rúbricas, agentes ni scores, y no contiene llamadas nuevas a modelos o datos privados.
