# Independent reproduction of reported production inventory counts

Date2026-11-09. Read-only stdlib AST + gitshow/Path reads; no product imports/tests/privateenv/DB/provider/network/packages/services/writes. Explicit inventory from ANSWER234, not independently reconstructed dynamic/import closure. Counts independently reproduce exactly, not proof every definition executes or all features are implemented.

| Scope | Modules | Physical | NB/noncomment inclstrings | AST statements excludingbarestringExpr | Defined decision proxy |
|---|---:|---:|---:|---:|---:|
| Old explicit production inventory |34|4938|4171|2229|1082|
| Current corresponding inventory |13|2073|1767|1271|616|
| Old facade+command entry/drivers |4|1325|1141|547|347|
| Current host |1|844|757|643|444|

Difference across whole declared production scope:2865physical/958AST/466proxy removed (~58%physical/~43%AST orproxy). Host is denser than old four entry/driver modules:643vs547AST/444vs347proxy. Neither same844vs841nor58%overall alone proves minimumlogic/runtime efficiency/featureparity. Tests/docs/JSONdata/externalSDK/driver/runner excluded both sides. Missing CR015 delta is NOT simplification credit.

Reproduction: subprocess git-C/root/soarplus-agentics show HEAD:path for old; Path.read_text for current; ast.parse in python-I-S-B. Physical splitlines, NB excludesblank/firstnonspace#, docstringsincluded; ASTcount ast.stmt exceptExprConstantstr; decisionproxy counts If/IfExp/For/AsyncFor/While/ExceptHandler +len(BoolOp.values)-1 +1+len(ifs) eachcomprehension generator. Not standard McCabe/radon/performance measurement.

Explicit old inventory: facade agents/system-agent/tools_sre_quality.py; tools/sre-response-quality/ prefixes command{init,log_eval,runner}, configuration{init,paths,profiles,targets,triggers}, extraction{init,argument_evidence,construction_trace,evidence_catalog,evidence_projection,history,mongo,native_evidence,output_evidence}, sre_eval{init,evidence}, evaluation{adk_scoring,judge_diagnostics,judge_policy}; retainedfamilies sre_quality/rootinit,evaluationinit+window_stats,eval_environment,observability{init,eval_tracking,eval_timing,sre_usage_events},persistence{init,agent_eval_result,writer}. Current:host+samefamilies+native_logging, retiredfamiliesabsent. Eachmoduleonce. __init__ spelled fully in actual command; allsourceparses/countssuccessful.

Judgment: genuine removal of oldroundtrips/profiles/SDKcustomization is supported, but host minimality still needs one-flow plan with eliminated duplicatedvalidation/query/representations, not simplyfile movement/LOCcompression/83deletions/green144. AcceptedFIX232 intact;233held. New plan refinement can preserve CR015 allfeatures/contracts but requires own-session review before release. No arbitrary finalLOCtarget or sourceFK/runner change authorized.
