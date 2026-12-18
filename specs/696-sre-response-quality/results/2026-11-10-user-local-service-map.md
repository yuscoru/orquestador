# User-confirmed local services / required target stack

Recorded UTC2026-11-10T11:52:26Z. This is USER identification/current-intent evidence, not fresh independent argv/HTTP/runtime validation or permission to signal/restart a service.

Exact user message:
> te voy a confirmar los servicios levantados y a quien corresponden, es importante porque es lo que necesitamos en local levantado. y si hacemos alguna modificacion en nuestro evaluator seguramente tendremos que reiniciar el servicio del 8080, que te confirmo corresponde al SytemDevAgent. localhost:3000 es el frontal : next-server - 18572
> localhost:8000 es la api para local : root/soarplus-api/.evn/bin/python/ /root/soarplus-dev-orchestration/scripts/run_api_local_monitoring.py - 16661
> localhsot:8080 es SystemDevAgent publicado en el pod: /tmp/sre-system-dev-venv/bin /root/soarplus-agentics/specs/696-sre-response-quality/integration-pilot/dev_pod.py --serve --api-authorization-verified 26738

## Facts and scope

-3000 frontend next-server/PID18572, user-confirmed only; leave untouched/running.
-8000 local API/PID16661, launcher `/root/soarplus-dev-orchestration/scripts/run_api_local_monitoring.py`; user interpreter spelling `.evn` recorded literally, NOT normalized/verified. Leave untouched/running; do not switch to historical8001/granted profile.
-8080/PID26738 is SystemDevAgent, confirmed by user. Prior237 independently observed matching port/cwd/python metadata but did not establish application identity. Environment directory `/tmp/sre-system-dev-venv/bin`, launch script `specs/696-sre-response-quality/integration-pilot/dev_pod.py --serve --api-authorization-verified`. No launcher body/private integration-pilot/.env/argv/environ read by admiral. Full executable/options/environment must not be guessed from this abbreviated command.

Target end state ALLTHREEup. Evaluator code changes need coordinated restart8080 to load changed imports; file/HEAD equality alone is not loaded-code/runtime proof. Do not stop/restart3000/8000 or change launchers, envs, ports, packages, credentials or pilots.

ISS023identity part resolved by USER confirmation. Remaining coordination: temporary stop8080 -> separately bounded selective111 stash+source checks -> restart8080 using same approved launcher/config/env -> readiness checks. No stop/start performed or authorization inferred here. Stop/restart is destructive/operational and still needs actual direct own-Agentics user gate and explicit assignment; bootstrap may connect Mongo/ensure indexes (not pure read-only), disclose before scope. No actual judge/provider evaluations implied. Revalidate PID/port/exe/cwd before signal, no pattern/group/SIGKILL/unknown service stop. Recovery236/237/currentnative unchanged so far.

## Additional verified SOURCE fact — API8000 is MONITORING READ-ONLY

Read launcher211lines completely, not imported/executed. It declares read-only inspection, guards Mongo writes before app import, suppresses index/migration/backfill/discovery startup steps, synthetic local-only identities. Its docstring explicitly prohibits invoke/cancel/write use. Thus service-map confirmation is not evidence that this API profile can launch and persist actual evaluator runs. Keep this monitor service unchanged; choose an explicitly authorized execution path later, do not disable safeguards or swap profile silently. No API/frontend changes or runtime request performed.
