# ASSIGN 696-agentics-351 — Retirar tools/sre-response-quality: mover check de runtime, borrar requirements y esquemas legacy, actualizar referencias

mode: IMPLEMENT (reorganización y borrado; sin cambios de lógica de producto)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD a62266d, local)
delivery: {update_ado: false, commit: true (uno o dos commits), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Decisiones del usuario

- Esquemas legacy: BORRAR, junto con los tests que los comprueban.
- Resto: el directorio tools/sre-response-quality debe quedar sin ficheros versionados.

## Estado verificado (admiral)

Ficheros versionados en tools/sre-response-quality (4):
1. `check_eval_runtime.py`: comprobación de runtime usada por el preflight de dev_pod.py (specs/, fuera de git). Ya carga la configuración desde system-agent.
2. `requirements.txt`: repite el extra `evaluation` de agents/system-agent/pyproject.toml. Solo lo cita el README para instalar.
3. `sre_quality/persistence/schemas/legacy-model-schema.json` (9 KB) y `migration.json` (1 KB): solo los leen tests (test_persistence_boundary y test_local_package_independence).

## Pasos

1. Preflight: HEAD a62266d; índice sin staged; anota el contenido de los 4 ficheros (hash) antes de tocar nada.
2. check_eval_runtime.py → agents/system-agent/sre_quality/runtime_check.py. Ajusta los imports internos para que sea
   importable como módulo del paquete (sin sys.path hacks). Mantén el comportamiento (mismas comprobaciones, mismo resultado).
   Añade docstring de módulo (idioma del proyecto: español).
   Actualiza el import de dev_pod.py (specs/696-sre-response-quality/integration-pilot/dev_pod.py, líneas 59-60: ya no
   debe añadir tools/ al path ni importar check_eval_runtime de ahí). Es un fichero fuera de git: edítalo y repórtalo.
3. requirements.txt: borrar. Actualiza agents/system-agent/README.md (línea ~219: instalar el extra evaluation de pyproject).
4. Esquemas legacy: borrar los dos JSON. Borrar los tests que los comprueban SOLO si quedan sin otra aserción:
   - test_persistence_boundary: quita las aserciones de existencia de los schemas; si el test queda vacío, bórralo y reporta.
   - test_local_package_independence: quita la comparación contra legacy-model-schema.json; si el resto del test sigue
     teniendo sentido, conserva el resto; si no, bórralo. Reporta motivo.
5. Referencias a rutas antiguas en tests (sin cambiar aserciones de producto):
   - test_eval_connection_ownership.py:187: quita el sys.path a tools/ y apunta al módulo nuevo (runtime_check).
   - test_directed_task_selection.py:15: revisa WORKER_PATH (integration-pilot dev_eval_worker); solo si apunta a tools/.
   - test_dimension_controls.py:92: revisa la ruta de specs (evidence/t106…); solo si apunta a tools/.
6. README de agents/system-agent: actualiza TODAS las referencias a tools/sre-response-quality (líneas 35, 37, 126, 129,
   156, 219): targets.json (ya está en sre_quality/data/), eval_profiles (sre_quality/data/), check (runtime_check.py), judge_policy
   (sre_quality/evaluation/policy.py), launch_eval.py (retirado en CR-010: di que está retirado sin ruta).
7. Borra tools/sre-response-quality/ completo (incluido __pycache__ no versionado si queda). Verifica que no quedan
   ficheros versionados allí (git ls-files tools/sre-response-quality → vacío).
8. Búsqueda final de referencias: grep -rn "sre-response-quality" en agents/, tools/ y scripts/ (código y docs
   del propio agente). Las menciones a specs/696-sre-response-quality NO se tocan (son documentación de feature).
9. Commit local (uno o dos): "refactor(sre): retire tools/sre-response-quality; runtime check to system-agent; remove legacy schemas (S9 cleanup)" + "Refs: #696".

## Verificación

a) Snapshot completo (/tmp/snapshot_full_v2.py si existe) con diff 0 en datos y código de producto. El borrado de
   schemas no debe afectar a ningún dato usado por el agente (confirma con grep: ningún import ni lectura de schemas en producto).
b) runtime_check: resultado de la comprobación igual antes y después (ejecútala con el mismo venv: mismo resultado y
   mismos campos; sin credenciales ni llamadas a modelos ni DB; si necesita credenciales, dilo).
c) pytest agents/system-agent/tests -q con /tmp/sre-system-dev-venv. Base: 350 passed / 3 fallos previos. Tests
   borrados: lista con motivo; el número final debe ser 350 − tests borrados, sin fallos nuevos.
d) git ls-files tools/sre-response-quality → vacío.
e) dev_pod.py: que el import de runtime_check sigue resolviendo (python -c desde el venv).

## Fuera de alcance

- Cambiar lógica de producto, contratos, datos, perfiles o targets.
- Reinicios, modelos, jueces, DB, .env, secretos. Push, PR, ADO, deploy.

## Entregable (DONE o BLOCKED)

- Hash de cada fichero antes del borrado. SHA del/los commits.
- Lista de tests borrados (y motivo) o modificados (fichero, línea, qué cambió).
- Resultado de pytest (passed/fallos), búsqueda final de referencias y resultado de runtime_check.
- Cambios fuera de git (dev_pod.py) y su ruta.
