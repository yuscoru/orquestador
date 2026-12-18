# ASSIGN 696-frontend-276 y 696-api-277 — arranque local tras reinicio del pod (sin cambios de código)

mode: operación de servicio local, cada worker en su propio repo y proceso
feature: 696-sre-response-quality
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Contexto: el pod se reinició. 3000, 8000 y 8080 están caídos, y /tmp está vacío.

## Permiso (obligatorio)

Antes de arrancar nada, pregunta al usuario en TU sesión y espera confirmación explícita. Sin ella: BLOCKED.

## 696-frontend-276 — frontend en 3000 (repo /root/soarplus-frontend-app1)

1. Preflight: HEAD esperado 73f8812; sin cambios en el código; `node_modules` presente; puerto 3000 libre.
2. Crear el directorio de caché que apunta `.next`: `mkdir -p /tmp/soarplus-frontend-next`. Nada más en /tmp.
3. Arranque con el comando documentado (LOCAL-SERVICES.md y runbook de frontend), desde cwd del frontend, con el node de `/root/.local/share/pi-node/node-v22.23.3-linux-x64/bin/node`:
   `node node_modules/next/dist/bin/next dev --hostname 127.0.0.1 --port 3000`.
   Entorno mínimo: NEXT_PUBLIC_ENDPOINT=http://127.0.0.1:8000, NEXT_TELEMETRY_DISABLED=1. No heredes variables de otros procesos.
4. Verificación: GET http://127.0.0.1:3000/ devuelve HTTP 200. No hagas login ni pruebas funcionales.
5. No tocar 8000, 8080 ni el repo.

## 696-api-277 — API de monitoring en 8000 (launcher de solo lectura)

1. Preflight: venv `/root/soarplus-api/.venv/bin/python` presente; repo /root/soarplus-api HEAD 97d806a (o el actual, decláralo); puerto 8000 libre.
2. Arranque con el launcher de solo lectura `/root/soarplus-dev-orchestration/scripts/run_api_local_monitoring.py` con el mismo intérprete y la configuración documentada en el runbook. No uses `run_api_local_ui.py` ni el perfil granted/8001.
3. Verificación: GET http://127.0.0.1:8000/ o el endpoint de salud documentado devuelve 200 sin errores en el log.
4. No hay invoke, cancel ni escrituras. No leer `.env` ni imprimir credenciales; solo declarar que se usó la configuración del runbook.
5. No tocar 3000, 8080 ni el repo.

## Entregable (DONE o BLOCKED)

- Permiso del usuario (texto literal de su respuesta en tu sesión).
- PID, puerto, cwd y hora de arranque.
- Código HTTP de la verificación.
- Errores del log de arranque (ninguno esperado), sin secretos.
- Si BLOCKED: en qué paso y por qué.
