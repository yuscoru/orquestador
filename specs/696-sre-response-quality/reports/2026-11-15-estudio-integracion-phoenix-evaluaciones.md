# Estudio de Viabilidad e Integración: Arize Phoenix en la Evaluación de Agentes (`system-agent` / `log_eval`)

**Fecha:** 15 de noviembre de 2026  
**Contexto:** Evaluación offline de agentes en `system-agent` (SRE Response Quality / US #696).  
**Entorno de pruebas considerado:** Phoenix en Dev (`https://metrics-cas-test.es.deloitte.com/apis`).  
**Estado:** Propuesta técnica / Estudio de arquitectura.

---

## 1. Contexto y Problemática Actual en `log_eval.py`

En la arquitectura actual de SRE Response Quality ([tools_sre_quality.py](/root/soarplus-agentics/agents/system-agent/tools_sre_quality.py) y [sre_quality/command/log_eval.py](/root/soarplus-agentics/tools/sre-response-quality/sre_quality/command/log_eval.py)), el módulo `log_eval.py` asume de forma monolítica cinco responsabilidades de alta complejidad:

1. **Extracción y correlación de trazas:** Parseo manual e inversa de documentos en `a2a_tasks.tasks` (MongoDB), correlación de `call_id`, `tool_args`, `tool_output`, envelopes de evidencia (`publish_external_evidence`) y ensamblado de objetos `Execution`.
2. **Evaluación / Juez LLM:** Invocación de evaluadores ADK (`rubric_based_final_response_quality_v1`, `hallucinations_v1`).
3. **Estadísticas y agregación:** Cálculo de deltas, métricas de ventana y descarte de ejecuciones no aptas (`window_stats`).
4. **Telemetría y observabilidad casera:** Control manual de concurrencia, recuento de tokens del juez (`usage_summary`), medición de latencias (`timed`), picos de threads de SO y heartbeats en bucles asíncronos (`Observability` / `current_tracking`).
5. **Persistencia oficial:** Escritura de resultados de auditoría y métricas consolidadas en colecciones de MongoDB para el consumo del portal SOAR+ (`soarplus-frontend-app1` / `soarplus-api`).

### Principales cuellos de botella identificados:
- **Complejidad de ingeniería inversa:** Cientos de líneas dedicadas a reconstruir lo que el agente ejecutó a partir de eventos y partes históricas dispersas.
- **Opacidad en el diagnóstico de notas:** Cuando una ejecución recibe un score bajo o un `0` en fidelidad/alucinaciones, diagnosticar el motivo exacto requiere consultar colecciones en DocumentDB, inspeccionar logs de tracking serializados o bucear en JSONs sin una interfaz visual unificada.
- **Dificultad para calibrar jueces:** Falta un banco de pruebas estandarizado (golden datasets) donde contrastar el impacto de cambiar un prompt de rúbrica o el modelo del juez sin depender exclusivamente del muestreo de ventanas temporales vivas.

---

## 2. Dónde Arize Phoenix Aporta Valor Real

La presencia de una instancia de Phoenix en desarrollo (`https://metrics-cas-test.es.deloitte.com/apis`) abre oportunidades concretas:

### A. Diagnóstico visual interactivo de evaluaciones (Evals & Annotations UI)
* **Aporte:** Phoenix permite registrar anotaciones y evaluaciones vinculadas a los spans o trazas (`client.log_evaluations(...)`).
* **Impacto:** En lugar de revisar logs JSON o consultar MongoDB, cualquier desarrollador o responsable de SRE puede entrar en la interfaz web de Phoenix, filtrar por ejecuciones con baja nota y ver en un panel unificado:
  - Input inicial del usuario.
  - Secuencia de llamadas a herramientas (con inputs, outputs y latencias).
  - Respuesta final del agente.
  - Notas de las rúbricas y la justificación textual devuelta por el juez LLM.

### B. Simplificación potencial de la extracción de trazas (Extractor)
* **Aporte:** Si los agentes están instrumentados mediante OpenInference/OTel (como ya se contempla en [soarplus_runner.monitor](/root/soarplus-runner/src/soarplus_runner/monitor.py)), Phoenix ya posee la estructura jerárquica canónica:
  $$\text{Root Run} \longrightarrow \text{Agent} \longrightarrow \text{LLM Call} \longrightarrow \text{Tool Call} \longrightarrow \text{Tool Output}$$
* **Impacto:** Permite extraer ejecuciones completas mediante la API/SDK de Phoenix en lugar de mantener un extractor MongoDB frágil sujeto a cambios en el formato interno de `a2a_tasks.tasks`.

### C. Creación de Datasets y Golden Runs para calibrar el Juez
* **Aporte:** Phoenix soporta la gestión de *Datasets* y la ejecución de *Experiments*.
* **Impacto:** Casos de prueba representativos o patológicos pueden congelarse como datasets dentro de Phoenix. Al ajustar las instrucciones de las rúbricas o migrar de modelo de juez, se pueden ejecutar benchmarks comparativos directos (*A/B evaluation*) sin riesgo de sesgo por ventanas temporales disjuntas.

### D. Descarga de la telemetría manual de `Observability`
* **Aporte:** Al instrumentar las llamadas del propio juez hacia Phoenix, el desglose de tokens de entrada/salida, latencias por caso y costes se calculan y visualizan de forma nativa en la plataforma sin necesidad de mantener wrappers manuales de profiling en `Observability`.

---

## 3. Limitaciones, Fricciones y Puntos de Atención

A pesar de sus ventajas, Phoenix no puede ni debe sustituir todos los componentes actuales:

| Área | Situación en SOAR+ | Consideración con Phoenix |
| :--- | :--- | :--- |
| **Persistencia oficial y Portal SOAR+** | El frontend (`soarplus-frontend-app1`) y la API (`soarplus-api`) consumen contratos cerrados en MongoDB (`to_eval_result`, vistas de métricas). | **Phoenix no sustituye a MongoDB:** debe actuar como capa de observabilidad, auditoría visual y analítica para desarrolladores, manteniendo la persistencia canónica en el backend de SOAR+. |
| **Seguridad y Redacción de Secretos** | `log_eval.py` implementa `redact_secrets` (filtrado de STS presigned URLs de AWS, tokens JWT, cabeceras Bearer, credenciales asignadas). | Las trazas y spans enviados a Phoenix (`metrics-cas-test`) deben garantizar que las cabeceras de autorización y parámetros sensibles han sido ofuscados antes de viajar a una plataforma compartida. |
| **Activación de Tracing en Dev** | Los agentes condicionan Phoenix a la variable de entorno `DEBUG_PHOENIX=True` ([agent.py](/root/soarplus-agentics/agents/system-agent/agent.py)). | Si los agentes en Dev no tienen el flag activado por defecto, la base de trazas en Phoenix estará vacía o incompleta para extraer históricos. |
| **Framework de Rúbricas** | Las rúbricas actuales están montadas sobre Google ADK (`adk_scoring.py`). | No es necesario reescribir los jueces en `phoenix.evals`: se pueden mantener los evaluadores ADK actuales y limitarse a volcar sus salidas como anotaciones a Phoenix. |

---

## 4. Hoja de Ruta de Adopción Recomendada (Roadmap Pragmático)

```
[ Agente / Task Ejecutada ]
           │
           ▼
[ Evaluador ADK en system-agent / tools_sre_quality ]
           │
   ┌───────┴────────────────────────┐
   ▼                                ▼
[ MongoDB / Portal SOAR+ ]    [ Arize Phoenix API ]
(Persistencia canónica        (Anotaciones, Rúbricas,
 y consumo de portal)          UI gráfica de diagnóstico)
```

### Fase 1: Feedback Loop de Diagnóstico (Recomendada / Corto Plazo)
* **Objetivo:** Ganar visibilidad gráfica inmediata con el mínimo cambio estructural.
* **Acciones:**
  1. Mantener el motor de evaluación actual en `system-agent`.
  2. Al puntuar cada caso, enviar una llamada ligera a la API de Phoenix (`client.log_evaluations(...)` o POST OTel) vinculando el score y la justificación del juez al `task_id` o `context_id`.
* **Resultado:** Capacidad inmediata de examinar en la UI de Phoenix el porqué exacto de notas bajas en rúbricas o alucinaciones.

### Fase 2: Datasets y Calibración de Jueces (Medio Plazo)
* **Objetivo:** Desacoplar la calibración del juez de las ventanas temporales aleatorias.
* **Acciones:**
  1. Exportar a Phoenix un conjunto de 20-30 ejecuciones límite (*golden dataset*).
  2. Utilizar Phoenix Experiments para comparar versiones del juez (prompts de rúbricas, modelos de base) de manera repetible.

### Fase 3: Sustitución de Extracción Manual por OTel Spans (Largo Plazo / Opcional)
* **Objetivo:** Simplificar el código de extracción en `log_eval.py`.
* **Acciones:**
  1. Una vez consolidada la instrumentación OpenInference en todos los agentes vía runner.
  2. Sustituir el parseo de colecciones crudas de MongoDB por la consulta directa del árbol de spans en Phoenix.

---

## 5. Conclusión

**La presencia de Phoenix en dev aporta una mejora sustancial en diagnóstico, trazabilidad visual y calibración de calidad.**  
La estrategia óptima no pasa por sustituir la base de datos de SOAR+ ni rehacer los contratos de datos existentes, sino por **utilizar Phoenix como un sumidero de anotaciones (*evaluation sink*) y plataforma de depuración visual**, resolviendo de raíz el problema de opacidad al analizar las evaluaciones de agentes.
