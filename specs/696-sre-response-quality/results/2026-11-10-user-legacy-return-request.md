# User requests legacy restoration, local validation, refactor replanning

ActualUTC2026-11-10T09:37:02Z.

User exact:
> me gustaría volver al commit anterior donde teníamos las evaluaciones funcionando. para poder levantar nuestro stack en local y hacer pruebas. No estoy convencido de que el refactor que estamos haciendo sea efectivo. sobre todo porque se ha cambiado mucho y no se ha probado, y veo que finalmente sigue habiendo mucho codigo que yo pensaba que se iba a simplificar con la utilizacion de los eventos de adk que teníamos guardados en mongo, y el proceso de convert events nativo de adk a las interfaces de los evaluate. asi que prefiero volver a lo que teniamos, asegurar su funcionamiento, y replantear el refactor

Binding direction:
- PAUSE nativeCR014/015/016 implementation. FIX232 localchanges preserved aswork, not active-recoverytarget.233superseded/noACKwork,236newNATIVEcode notassigned; doNOTresume refinementevenearlierapproved. Returnlegacyfirst, provefunction, thenreplanwithuser.
- CurrentfeatureHEADalreadyf42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e (checked09:37branch+SHA+stagedempty). No HEAD~1/reset/newbranch needed. RestoreownedWORKTREE frompreNativebaseline, notundoarbitraryhistoricalcommit.
- Safe minimum first action: non-destructive scopedpreservation/current+legacyrecoverypackage, no activecodeoverwrite/deletion/ref/index/commit changes. User's explicitreturnrequestauthorizesnecessarynondestructivepreparationwithinownedsource scope, NOT actualdestructiverestoreviarelay. T141/ASSIGN236 prepONLY.
- Actualrestore/quarantine/scopedgitrestore isdestructive: requires user's explicitgoahead inexecutingAgenticsOWNsession perrules, afterverifiedpackage/manifest. Admiral cannotrelaythatgoahead. T142executiongated. No actualrestore now; neverreset--hard/clean/broadstash orloseotherdirty/env/pilots.
- Legacybaseline chosenforPREPARATION:f42committedcode/config/tests only, targets7182B.0e4ee7608Bmanifestcandidate metadata retained asalternative, notbodyinspection/activation fromthisstep. Beforeactualactivationstatechoiceexplicit; no wholecheckpointtree/privateexport.
- Localstackstartup/realDB/model/evaluation tests laterseparately scoped AFTERlegacycodevalidation/preflight; user wants capability, notunboundedrealcalls now. Preservecurrent270env/old254metadata, no installs/reversal/venv/service/cron/deploy permission inprep.
- No manualfeaturecommit/push/delivery. Existinghostcheckpointfactnotdeleted/hidden/configchanged; refs retention/remoteunknown, notconditionalnewnativecodingnow. No promise codeSHAequalscurrentworkingruntime.

Next plans: RECOVERY-PLAN.md stagedpermissions/role-boundary, RECOVERY-READINESS.md auditedfacts andlimits. Baselinecurrent28/native111 andold104sourceobjects verified; packagecounter T141 only, no businessrefactor. PythoncommentsrequiredforanynewprepPythonhelperaswell. No userneed toapproveanotherrefactorplanuntilknownlegacyruntimeandlaterreplanning.
