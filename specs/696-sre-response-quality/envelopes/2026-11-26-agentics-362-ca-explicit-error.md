# ASSIGN 696-agentics-362 — Ruta de CA explícita inexistente = error (sin búsqueda de respaldo)

mode: IMPLEMENT (cambio pequeño en config.py y tests; un commit local; sin push)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD ecf3aaa, local)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Decisión del usuario

Si la CA se indica de forma explícita (argumento tls_ca_file o variable EVAL_TLS_CA_FILE) y esa ruta NO existe o no es
legible, es un error: NO se busca en las rutas por defecto. La búsqueda por defecto (/work/certs/global-bundle.pem y
/etc/global-bundle.pem) solo se usa cuando no hay configuración explícita.

## Cambio

En agents/system-agent/sre_quality/config.py (load_eval_environment):
- Si tls_ca_file (argumento) no es None: usar solo esa ruta. Si no existe o no es legible: EVAL_TLS_CA_FILE_unreadable
  (con la ruta indicada en el detalle, sin secretos).
- Si no hay argumento pero EVAL_TLS_CA_FILE está definida (no vacía): usar solo esa. Mismo criterio de error.
- Si no hay ninguna de las dos: probar TLS_CA_FALLBACKS en orden (/work/certs/global-bundle.pem, /etc/global-bundle.pem)
  y usar la primera legible; si ninguna, EVAL_TLS_CA_FILE_unreadable con las rutas probadas.
- require_mongo=False: sin cambios (no exige CA).

## Tests

- Actualiza los tests de agents/system-agent/tests/test_tls_ca_search.py que asumían el respaldo con ruta explícita
  inexistente: deben esperar el error. NO debilites otras aserciones; cada cambio de test se lista con motivo.
- Añade: ruta explícita inexistente con respaldo disponible => error (no usa el respaldo); EVAL_TLS_CA_FILE inexistente
  con respaldo disponible => error; sin configuración y con respaldo => usa respaldo.

## Verificación

- pytest agents/system-agent/tests -q: base 356 passed / 3 fallos previos. Tras el cambio: 356 + los tests nuevos
  (o los que sustituyan) con los mismos 3 fallos previos. Reporta el número exacto.
- Imports de config, tools_sre_quality, agent y runtime_check.

## Fuera de alcance

- Reinicios, despliegue, ConfigMaps, overlays, targets.json, .env, dev_pod.py.

## Entregable (DONE o BLOCKED)

- Diff de config.py y de los tests (lista de cambios por test con motivo).
- Resultado de pytest y de los imports. SHA del commit.
