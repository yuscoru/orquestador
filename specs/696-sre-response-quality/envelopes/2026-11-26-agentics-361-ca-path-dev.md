# ASSIGN 696-agentics-361 — Búsqueda de la CA de Mongo en la ruta del pod de DEV (/work/certs/global-bundle.pem)

mode: IMPLEMENT (cambio pequeño de configuración en código; un commit local; sin push)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD dcacd60, local)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar)

## Motivo (verificado en el pod de DEV)

- En el pod, `EVAL_TLS_CA_FILE` no está definida, y `/etc/global-bundle.pem` no existe.
- La CA que funciona está en `/work/certs/global-bundle.pem` (la descarga el initContainer fetch-code).
- Con el código actual, `load_eval_environment` usa `/etc/global-bundle.pem` por defecto y devuelve
  `EVAL_TLS_CA_FILE_unreadable`: la evaluación no llega a conectar en DEV.
- Comprobado: conexión y conteo a Mongo desde el pod con esa CA (ping ok, 165 documentos en agent_eval_results).

## Cambio

En `agents/system-agent/sre_quality/config.py`, en `load_eval_environment` (línea ~65) y en cualquier otro punto que
resuelva la CA por defecto, el orden de búsqueda pasa a ser:
1. `tls_ca_file` explícita (argumento), si se pasa.
2. Variable `EVAL_TLS_CA_FILE`, si está definida.
3. `/work/certs/global-bundle.pem` (pod de DEV).
4. `/etc/global-bundle.pem` (entorno local).

Usa la primera ruta que exista. Si ninguna existe, se mantiene el error `EVAL_TLS_CA_FILE_unreadable`, con la ruta
que se intentó en el mensaje (sin valores de secretos). No cambies nada más.

## Verificación

a) Tests offline (agents/system-agent/tests, con /tmp/sre-system-dev-venv o el base-venv de la fase A):
   - Con EVAL_TLS_CA_FILE definida y existente: usa esa.
   - Sin variable y con /work/certs simulado (ruta temporal sustituida por monkeypatch de la lista de búsqueda): usa /work/certs.
   - Sin ninguna ruta existente: devuelve EVAL_TLS_CA_FILE_unreadable.
   Añade estos tests; no debilites los existentes. Base: 348 passed / 3 fallos previos.
b) Imports de config, tools_sre_quality y agent.
c) En este host (local): `load_eval_environment(require_mongo=False)` o equivalente debe seguir funcionando con /etc/global-bundle.pem o
   con la variable, sin cambios de comportamiento.

## Fuera de alcance

- Reinicios, despliegue, ConfigMap, overlays de soarplus-kubernetes/soarplus-infra.
- Cambiar la URI de Mongo, credenciales o el manejo de secretos.
- targets.json, .env, otros agentes, dev_pod.py.

## Entregable (DONE o BLOCKED)

- Diff de config.py y de los tests añadidos.
- Resultado de pytest (passed/fallos) y de los imports.
- SHA del commit local.
