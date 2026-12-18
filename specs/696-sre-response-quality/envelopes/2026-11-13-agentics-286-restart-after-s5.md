# ASSIGN 696-agentics-286 — Arranque de SystemDevAgent con S2-S5 (HEAD 412428a) y readiness

mode: operación de servicio en tu propio repo y proceso (sin commits, sin evaluaciones)
repo: /root/soarplus-agentics, HEAD 412428a (local)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Motivo: validar en el proceso vivo los refactors S2-S5 antes de lanzar evaluaciones.

## Permiso (obligatorio)

Antes de arrancar, pide al usuario en TU sesión confirmación explícita. Sin ella: BLOCKED.
Arrancar en un proceso libre no requiere parar nada: si el 8080 está caído, no hay PID que parar.

## Pasos

1. Preflight: HEAD 412428a; sin cambios staged; /tmp/sre-system-dev-venv presente (282 + pytest de 285);
   puerto 8080 libre; targets.json sin tocar (hash registrado).
2. Import limpio con el venv: agents.system-agent.tools_sre_quality, sre_quality.command.log_eval y agent (sin errores).
3. Arranque con el mismo comando y configuración del runbook que en 274 (dev_pod.py --serve --api-authorization-verified,
   clave desde whois-agent/.env en memoria, sin imprimirla). Declara los efectos en Mongo (createIndexes).
4. Readiness: PID y hora nuevos; tarjeta SystemDevAgent HTTP 200; log sin ERROR/Traceback/WARNING; runner v2 verified
   en el arranque; número de targets: no verificable sin llamada (carga perezosa): decláralo.
5. NO lances evaluaciones. Lo haces el usuario por la API DEV después.

## Entregable (DONE o BLOCKED)

- Permiso literal del usuario en tu sesión.
- PID, hora de arranque, HEAD cargado, hash de targets.json.
- Resultado del import del paso 2 y del readiness del paso 4.
- Efectos declarados en Mongo.
