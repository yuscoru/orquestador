# ASSIGN 696-agentics-319 — Extractor como instancia con dependencias inyectadas (cierre S10.2b paso 2)

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 1abec2d, local)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Objetivo

Convertir `Extractor` (hoy clase de 72 métodos estáticos en `tools_sre_quality.py`) en una clase con instancia
y dependencias inyectadas, en `sre_quality/extraction/extractor.py`:

- `Extractor(primary: EvidenceSource, fallback: EvidenceSource | None, selection=..., outputs=..., ...)`
  por constructor. Sin métodos estáticos. Sin estado global. Sin leer variables de entorno ni ficheros dentro.
- El cuerpo de `extract_window` pasa a `extraction/extractor.py` y usa el `EvidenceResolver` que ya existe
  (misma condición de fallback: `not complete and recover_native and fallback is not None`).
- Instancia por defecto en la fachada: primary = SyntheticSource, fallback = NativeSource, como hoy. Sin cambio de datos.
- Delegaciones de compatibilidad: los 72 nombres de `Extractor` que usan agent.py, la fachada y los tests siguen
  resolviendo. Opción recomendada: alias a funciones de módulo y, si un nombre requiere estado, método de instancia
  delegando en la instancia por defecto. Lista la tabla nombre → destino.
- Los parámetros actuales de extract_window (recover_native, native_sessions, collection, etc.) se mantienen con el
  mismo nombre y valor por defecto.

## Reglas

- Módulo ≤300 líneas. Sin ciclos de importación.
- Sin cambio de lógica. Sin cambio de condiciones de excluidos, fallback, orden de tasks ni contadores de auditoría.
- Sin código muerto salvo lista probada sin uso.

## Verificación

a) Snapshot: el de S10.2b (45 ficheros, /tmp/s318_snapshot.py), HEAD 1abec2d como before. Diff -r = 0 tras el cambio.
   Añade escenarios de la instancia: (1) Extractor por defecto con fallback; (2) Extractor con fallback=None; (3) dos
   instancias con fuentes distintas (sintética y nativa) para comprobar que la elección no depende de globales.
   Esos escenarios muestran que cambiar la fuente es cuestión de construir otra instancia.
b) Identidad: la instancia por defecto usa SyntheticSource y NativeSource; cada delegación apunta a la misma función o
   al mismo método de la instancia por defecto.
c) Imports por separado y sin ciclos.
d) Tests: `python -m pytest agents/system-agent/tests -q` (venv /tmp/sre-system-dev-venv). Base: 350 passed / 3 fallos previos.
e) Tabla: líneas antes/después de tools_sre_quality.py y del nuevo módulo; tabla de las 72 delegaciones con su destino.

## Fuera de alcance

- Evaluación (S10.3) y orquestación (S10.4).
- Cambiar la fuente principal ni hacer nativo el camino principal.
- targets.json: no commitear ni tocar.
- Reinicios, modelos, jueces, DB, .env, secretos o variables de proceso.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas, tablas (líneas y delegaciones), snapshot (0 diferencias), tests.
- Confirmación de la identidad de la instancia por defecto.
