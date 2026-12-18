# Revisión de `sync-ado-status.py` (paso 3, decisión 2)

Fecha: 2026-12-18. Solo lectura. Fichero revisado: `soarplus-agentics/.specify/scripts/python/sync-ado-status.py` (208 líneas).

## Qué hace

- Lee las casillas `- [x]` / `- [ ]` de `tasks.md` de una feature (identificadores `T\d+`).
- Lee `ado-mapping.json` de la feature, que asocia grupos de tareas a Work Items de ADO.
- Calcula el estado destino de cada Work Item: 0 % → New, 1–99 % → Active, 100 % → Closed.
- Lee el estado actual en ADO (GET) y, si cambia, lo actualiza (PATCH) con un PAT de `AZURE_DEVOPS_PAT`.
- Tiene `--dry-run`, que no hace GET ni PATCH, y `--verbose`.

## Lo que sirve

- La idea de espejo: tomar el estado de `specs/` y reflejarlo en ADO. Eso es lo que necesitamos.
- El modo `--dry-run` encaja con la regla de que el usuario aprueba antes de tocar ADO.
- El mapeo de grupos de tareas a Work Items es útil, aunque su formato hay que revisarlo.

## Lo que no sirve tal cual

1. **Semántica distinta de la nuestra.** Cierra un Work Item (Closed) cuando todas las casillas
   están marcadas. Nuestro flujo (sección 4.6) dice que una tarea se cierra cuando admiral ha
   verificado sus criterios y lo acepta, no cuando alguien marca una casilla. Con este script,
   una casilla marcada cerraría la tarea en ADO sin verificación.
2. **Fuente de estado equivocada.** Lee `tasks.md` (casillas) y no la tabla de estados de
   `tareas.md`. Hay que cambiar la fuente.
3. **Escribe en ADO sin confirmación.** Un PATCH sin `--dry-run` cambia ADO directamente. Según la
   clasificación de riesgo del flujo, cambiar ADO es riesgo alto y necesita tu confirmación explícita.
4. **Ubicación.** Vive en `.specify/` de `soarplus-agentics`, que está en `.gitignore`. No está
   versionado en ningún sitio. Si se conserva, debe moverse a la orquestación.
5. **Ligado a Spec Kit.** Busca `specs/<feature>/ado-mapping.json` con el formato de Spec Kit y
   usa identificadores `T\d+` de Spec Kit.
6. **Dos features con mapeo.** `specs/696-sre-response-quality/ado-mapping.json` y
   `specs/feature-527-healthcheck-agents/ado-mapping.json` existen en `soarplus-agentics`. Ninguno
   está en la orquestación.

## Recomendación

No retirar el script todavía. Cuando hagamos el espejo de ADO, reescribirlo en la orquestación con:

- fuente de estado: la tabla de estados de `tareas.md` (sección 4.6 del flujo),
- `--dry-run` por defecto, y actualización real solo con confirmación explícita tuya,
- regla de cierre: solo `cerrada` pasa a Closed; `implementada` pasa a Active; `verificada` no
  cambia el estado de ADO hasta que se acepta,
- sin dependencia de `.specify/` ni del formato de Spec Kit.

Esto se hace en el paso de espejo de ADO, cuando tengamos la plantilla de `export-ado/`.
