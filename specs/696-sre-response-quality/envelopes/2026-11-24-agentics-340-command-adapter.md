# ASSIGN 696-agentics-340 — tools_sre_quality.py como adaptador del comando (sin lógica de negocio); agent.py importa desde ahí

mode: IMPLEMENT
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD 61dbf23, local, publicada)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (no reiniciar SystemDevAgent)

## Decisión del usuario

`agents/system-agent/tools_sre_quality.py` hace de ADAPTADOR DEL COMANDO `sre_quality_eval`. La lógica de evaluación
se queda en `sre_quality/` (orquestación de dominio en sre_quality/orchestration/). No hay dos orquestadores.

## Estado actual (verificado)

- tools_sre_quality.py: 47 líneas, reexporta `Observability` (módulo observability) y `run_sre_quality_eval`
  (orchestration.defaults). Ningún consumidor del agente lo importa desde S10.5.
- agent.py (líneas 72-83): importa `run_sre_quality_eval` de `.sre_quality.orchestration.defaults` y `observability`
  de `.sre_quality`, y llama `observability.sre_quality_events(session_state, author=..., run_eval=run_sre_quality_eval)`.

## Objetivo

1. `tools_sre_quality.py` como adaptador del comando, con 30-50 líneas aprox., responsabilidades:
   a) Recibir `session_state` y validar lo mínimo que exige el comando (sin reglas de negocio nuevas).
   b) Obtener las dependencias por defecto desde `sre_quality/orchestration/defaults.py` (no reimplementarlas).
   c) Ejecutar `run_sre_quality_eval` (dominio, sin cambiar su lógica).
   d) Entregar los eventos de progreso con `sre_quality_events` y convertir fallos en el estado `failure` que el agente
      ya espera (mismo JSON de error: status failure, reason, error_type).
   Expón una función de entrada del comando (p. ej. `sre_quality_eval_command(session_state, author)`) que agent.py llame.
   Solo lo que necesita agent.py.
2. `agent.py` importa SOLO desde `.tools_sre_quality` (la función de comando). Sin importar de sre_quality/ directamente
   en el bloque del comando. El comportamiento (eventos, error, return) se mantiene idéntico.
3. Sin lógica de evaluación en el fichero del comando (ni validaciones de dominio, ni selección, ni agregados).

## Reglas

- Sin cambio de lógica de dominio. Sin cambio del contrato de eventos ni del JSON de error.
- Sin ciclos: tools_sre_quality → sre_quality.*; nunca al revés.
- Tests: si alguno parchea `run_sre_quality_eval` en el fichero del comando, el parche debe apuntar al nombre que
  realmente usa el adaptador. Documenta cada cambio de ruta de parche test por test. No cambies aserciones.
- Verifica que el snapshot de comando (sre_quality_eval desde agent.py con session_state falso y run_eval doble) produce
  la misma secuencia de eventos antes y después.

## Verificación

a) Snapshot before (HEAD 61dbf23): (1) comando sre_quality_eval con session_state válido y evaluación doble que emite
   eventos; (2) con excepción en la evaluación → JSON de failure; (3) con el puente de observabilidad. Guarda eventos
   normalizados (sin ids ni tiempos, declarados).
b) Snapshot after: diff = 0.
c) Imports por separado (agent, tools_sre_quality, sre_quality.*) sin ciclos.
d) pytest agents/system-agent/tests -q con /tmp/sre-system-dev-venv: 350 passed / 3 fallos previos.
e) Tabla: líneas antes/después de tools_sre_quality.py y agent.py; parches de test cambiados (fichero, línea, ruta antes/después).

## Fuera de alcance

- Mover lógica de dominio; cambiar orquestación, extracción, evaluación o persistencia.
- Reinicios, modelos, jueces, DB, .env, secretos. Push, PR, ADO, deploy.
- targets.json y fichero fuera de git.

## Entregable (DONE o BLOCKED)

- Hash del commit, rutas, líneas, snapshot (0), tests, cambios de parches (lista).
- Contenido final de tools_sre_quality.py (funciones expuestas) y del bloque del comando en agent.py.
