# ASSIGN 696-frontend-399 — Reinicio formal del frontend en 3000 (11-12-2026)

mode: operación de servicio local (sin cambios de código, sin commits, sin push)
repo: /root/soarplus-frontend-app1 (HEAD esperado 73f8812; no cambiar de rama)
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}
Sustituye a 696-frontend-395 (10-12). El frontend está levantado desde admiral sin permiso de tu sesión; hay que formalizarlo.

## Permiso (obligatorio)

Pide confirmación explícita de parada y arranque al usuario en TU sesión. Sin ella: BLOCKED.

## Pasos

1. Preflight: HEAD 73f8812. El árbol puede tener cambios sin commitear (sidebar.tsx, api.ts, types.ts, src/app/quality/individual/, src/lib/individual-quality.ts, tests/): ACTUALIZADO 11-12-2026, el usuario decide cargar el árbol tal cual, y el reinicio lo cargará. Anota los ficheros modificados y el mtime máximo. Confirma en TU sesión que el usuario acepta cargar esos cambios. node_modules presente. PID vivo en 3000 (lanzado a las 08:4x UTC por admiral; anótalo), cwd y comando.
2. mkdir -p /tmp/soarplus-frontend-next (no tocar nada más en /tmp).
3. Parada ordenada SOLO del PID vivo en 3000 (SIGTERM, esperar a que libere el puerto).
4. Arranque: cwd /root/soarplus-frontend-app1, node /root/.local/share/pi-node/node-v22.23.3-linux-x64/bin/node node_modules/next/dist/bin/next dev --hostname 127.0.0.1 --port 3000. Entorno mínimo: NEXT_PUBLIC_ENDPOINT=http://127.0.0.1:8000, NEXT_TELEMETRY_DISABLED=1, NODE_ENV=development, NODE_PATH=/root/soarplus-frontend-app1/node_modules. No heredes variables.
5. Verificación: GET http://127.0.0.1:3000/ → HTTP 200. Sin login ni pruebas funcionales.
6. No tocar 8000, 8080 ni el repo.

## Entregable (DONE o BLOCKED)

Permiso literal; PID antiguo y nuevo, cwd, hora, comando sin secretos, código HTTP. Si BLOCKED: paso y causa.
