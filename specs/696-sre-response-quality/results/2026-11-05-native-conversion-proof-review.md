# Admiral acceptance — bounded native SDK conversion proof216

Status: ACCEPTED for authorized read-only conversion evidence, not evaluation/implementation approval.

Received payload preserved unchanged in `2026-11-05-agentics-216-native-conversion-proof.md`; issued scope in `../envelopes/2026-11-05-agentics-216-authorized-native-conversion-proof.md`.

## Acceptance checked against request

- Real projected data: worker documents5 bounded read-only queries against exact Task and1 candidate native session. No related-task scan, private state/actions, HTTP/product/session-service calls or artifacts. Source identity, timestamps, sequence-level call/response hashes and initial input matched uniquely; no stored FK asserted.
- SDK validation/conversion actually run:22 original projected Events -> installed ADK1.27.5 `cli.utils.evals.convert_session_to_eval_invocations` ->1 Invocation/20 intermediate events,10 complete function pairs with native IDs and order; exit0. No synthetic Task-derived Events or replacement IDs. Expected count identities reconcile:1 user+20 intermediates+1 final=22; user2 text parts+final1=3 text parts.
- Functional comparison:10 calls/10 responses equal by names and canonical args/payloads; final15882 characters exact SHA256 match with published Task; additional native user text1073 characters retained in conversion. No raw text exposed/persisted.
- Scope disclosure: selected root view, not all55 Events/7 groups. Current session.app_name=data-mining-agent proves single current app_name cannot identify root history. Correlation is unique in this snapshot, not a durable pointer or proof of a universal resolver.
- Coverage/privacy disclosure: AppDetails=None; no claim model-visible request complete.33 other Events excluded; state/actions/private reasoning/signatures/binarios not read. Sanitizer reports0 functional replacements, not universal desensitization. Request-only image/PDF limitation remains conditional, not observed for this sample.
- Side effects: worker reports no DB/product/file write, no root/tools/provider/judge, no install/startup/commit/ADO. Initial SyntaxError/import temporary-directory write probes were disclosed and blocked; final isolated conversion had0 denied attempts. No SDK files patched.

## Independent checks by admiral

Re-read installed `cli/utils/evals.py:43-54` and `evaluation_generator.py:271-330`: confirms exact Web wrapper delegates session.events and structural reduction to author/content intermediates. Independently recomputed file SHA256s after receipt:
- evals.py `daebad3baab0dd7618e5fafee76ab51e834a402c5ca017a30ac6ef7997a9eff0`
- runner.py `80b077455c637ecf7d30ac6d26760d4e35bbd8e565f278fa71c1e3ac1e1903b5`
Both match worker-reported provenance. Admiral did not repeat DB reads or SDK conversion; runtime observations are the documented worker execution, not a second independent live reproduction.

## Distinct outcomes

Code written: NO. Real data read: YES (projected). SDK validation/conversion run: YES. SDK validation/conversion passed: YES. Judge/evaluator/scoring run: NO. EvalCase created/persisted: NO. Web UI started: NO. Raw capture retained: NO. Safe orchestration result persisted locally: YES. Commit/push/ADO: NO. CR013: PAUSED.

New observations recorded as ISS010/R19-R20 before classification. No FIX/CHANGE or product gates approved. Broader data availability, durable source linkage, historical AppDetails and provider-request completeness remain open; no zero scores fabricated.
