# Plan y tareas: nueva evaluación offline de ejecuciones históricas

**Feature:** 696-sre-response-quality · **Fecha:** 2026-12-03 · **Estado:** propuesta para revisión.
Este documento organiza el trabajo; no marca tareas como completadas ni autoriza llamadas a modelos,
lecturas de datos reales, cambios en ADO, publicación o despliegue. Los IDs `NE-*` son identificadores
locales de planificación, no IDs de Azure DevOps.

## 1. Qué queremos conseguir

Evaluar ejecuciones históricas de tres tipos de target: **orquestador**, **agente** y **playbook**.
El usuario puede elegir una o varias Tasks, incluso de distintos targets, o un target y una ventana
temporal. Cada Task tiene un resultado propio; los agregados se calculan por target y tipo, con sus
denominadores y estados.

El evaluador recupera la evidencia de DocumentDB, utiliza el conversor de eventos de ADK cuando
corresponda y aplica métricas ADK a la ejecución ya realizada. **No reejecuta el agente, sus tools ni
sus subagentes.** Las métricas LLM-as-a-judge sí llaman a un modelo juez.

### Decisiones del usuario — 2026-12-03

- **Ventanas:** Tasks completadas y fallidas; excluir canceladas y en curso. Las Tasks seleccionadas
  explícitamente deben aparecer en los resultados, incluso si no pueden puntuarse. Acordar cómo
  presentar una Task explícita cancelada o activa.
- **Respuesta:** evaluar ADK para agente/orquestador y entrega A2A para playbook, conservando ambas
  y su procedencia. Una salida bloqueada o ausente no debe presentarse como una entrega que ocurrió.
- **Varias invocaciones o asociación ambigua:** incluir la Task y señalar que no se pudo delimitar
  la evidencia; no escoger una silenciosamente.
- **Playbook:** evaluar la ejecución raíz e informar también del fallo de preparación cuando pueda
  asociarse.
- **AppDetails:** sin catálogo fiable, la métrica de tools queda no disponible; la Task y otras
  métricas no se descartan automáticamente.
- **Métrica de tools:** será obligatoria desde el principio. Si no puede evaluarse por falta de
  AppDetails fiables, la evaluación global queda **incompleta, sin veredicto**, no con un cero.
  Umbrales, política de otras ausencias y sus efectos operativos siguen pendientes.
- **Interfaz:** enfoque escalonado: primero núcleo y compatibilidad backend; después API/frontend
  para selección y visualización, con alcance concreto aún por acordar.
- **Acceso:** por ahora, el comando opera como servicio con permiso para evaluar todas las Tasks.
  Preparar una frontera extensible para un posible RBAC por rol; no confiar en un filtro o rol
  suministrado en el payload. La autorización del comando y el alcance real de lectura de
  sesiones deben verificarse antes de usar datos reales.
- **Identidad y catálogo (2026-12-04):** el usuario quiere eliminar el catálogo de targets del
  flujo nuevo; la visibilidad corresponde al RBAC de portal/API, todavía pendiente. El target
  se infiere de la Task: `metadata.source=playbook_invoke` identifica playbooks y, en las demás,
  `metadata.agent` con sufijo `-orchestrator` identifica orquestadores. La vista previa por ID
  ya usa esta regla sin catálogo; el evaluador anterior aún conserva su catálogo y comportamiento.
- **Comando por etapas (2026-12-04):** `sre_quality_eval` ejecuta solo selección por IDs,
  sin `eval_selection_only`; no cae al evaluador anterior. Por ahora no evalúa ni avanza
  checkpoints; los ciclos sin IDs fallan explícitamente. La orquestación antigua permanece
  aislada para pruebas y las otras superficies históricas no se han retirado.
- **Lectura para investigación (2026-12-04):** decisión posterior: devolver temporalmente
  proyección de Task y sesión ADK completa para estudiar correlación en DEV, sin atribuir
  eventos ni llamar al juez. La sesión puede incluir otras invocaciones y datos sensibles,
  y la respuesta puede persistirse en la Task del comando. RBAC Task/sesión no implementado:
  no exponerlo sin permiso para toda la sesión. La correlación inequívoca sigue pendiente.
- **Avance posterior NE-05/NE-06 (2026-12-04):** se sustituye el volcado completo por
  correlación histórica conservadora de entrada y salida exactas, autor y unicidad, seguida de
  validación y conversión con el SDK. La respuesta muestra la Invocation funcional con redacción
  limitada, no la Task o sesión completas; puede contener información sensible y no tiene RBAC.
  Tres muestras previamente compartidas dieron la invocación esperada sin llamadas externas.
  No se evalúa ni se usan todavía los IDs futuros del runner o AppDetails. NE-05/NE-06 no están
  completas: multipartes, Tasks sin respuesta y otras ambigüedades quedan explícitamente pendientes.
- **Preparación NE-08 (2026-12-04):** se preparan en memoria Invocation y criterios ADK con los
  perfiles existentes, sin invocar `evaluate_invocations` ni el juez. No se han ejecutado pruebas
  de esta preparación por petición del usuario. La conexión ejecutable, la verificación de la
  ruta efectiva y AppDetails siguen pendientes; la preparación no es una evaluación ni un resultado.
- **Evidencia y juez:** el usuario indica que el juez será interno y decide no filtrar la evidencia
  funcional que admita el conversor de ADK antes de evaluarla, incluidas las credenciales que pueda
  contener. No se altera el original en DocumentDB ni se excluyen casos por este motivo. El conversor
  no elimina credenciales ni llama al juez por sí mismo. Antes de usar datos reales se debe verificar
  que el juez y todas las capas intermedias son internos y están autorizados para tratar los datos;
  no enviar datos sensibles a terceros. Proteger logs y diagnósticos sin modificar la evidencia
  enviada al juez. La redacción que aplique el productor R1 es independiente de esta decisión.

| Target | Evidencia propia | Foco |
|---|---|---|
| Orquestador | Input, respuesta, `call_sub_agent` y otras tools propias, respuestas y errores. | Selección y petición a subagentes, uso de resultados y comunicación de límites. |
| Agente | Input de su Task, tools del propio agente, outputs y respuesta. | Respuesta, selección y uso de tools; evaluación independiente aunque lo haya llamado un orquestador. |
| Playbook | Prompt efectivo y ejecución raíz del orquestador; información de preparación cuando exista. | Cumplimiento del objetivo del playbook, delegaciones y entrega. |

Una misma Task puede ser objeto de evaluaciones de orquestador y de playbook, con rúbricas y
resultados distintos; no se mezclan las herramientas internas de los hijos en la evaluación del
padre. Las Tasks fallidas o con respuesta de error **no se excluyen por ese motivo**; las canceladas
no se incluyen en la selección automática por ventana.
Si falta evidencia para una métrica, el caso sigue visible y esa métrica figura como no evaluada,
con motivo; no se fabrica una respuesta ni se asigna un cero por falta de datos.

## 2. Punto de partida y fuentes

- En la inspección local, Agentics estaba en `feature/696-sre-response-quality`, commit `9b67033`;
  la referencia remota conocida coincidía. No se ha hecho fetch ni probado qué versión está
  desplegada. Hay cambios ajenos en su árbol que hay que preservar.
- El código actual ya usa `evaluate_invocations` sin reejecutar el agente, pero reconstruye parte
  de la evidencia y excluye algunos casos con errores. El nuevo comportamiento es un cambio
  deliberado, no paridad idéntica en la selección.
- El checkpoint y tracker de Agentics contienen entradas de recuperación y trabajos anteriores
  fechados en noviembre que **no deben confundirse con el estado del HEAD actual**. Reconciliar
  fuente activa, decisiones y pendientes antes de modificar sus casillas.
- El usuario ha creado las dos tareas del runner para AppDetails y enlace Task→invocación:
  [definición y ejemplos](./APPDETAILS-CAPTURE-TASKS.md). Su implementación y despliegue no han
  sido comprobados. Son dependencias externas, no tareas que este plan vuelva a crear.
- [Estudio de evaluación nativa](./EVALUATION-NATIVE-REVIEW.md): evidencia y análisis técnico.
  Cuando proponga conservar la exclusión de errores, **prevalece la decisión posterior del usuario
  de incluirlos**. [Prueba 216](./results/2026-11-05-agentics-216-native-conversion-proof.md) y
  [prueba 217](./results/2026-11-05-agentics-217-native-conversion-proof.md) demuestran conversión
  de dos muestras, no paridad de evaluación ni cobertura de todos los tipos de target.

## 3. Estrategia de ramas y trabajo

Propuesta: rama de Agentics `feature/696-native-offline-evaluation` a partir de la cabecera
verificada de `feature/696-sre-response-quality`, en el **árbol de trabajo actual**, sin crear un
worktree adicional por la limitación de espacio indicada por el usuario. Al cambiar de rama,
los cambios locales existentes permanecen en ese árbol y no quedan aislados. Antes de trabajar,
inventariarlos y comprobar si afectan a los archivos o pruebas de esta tarea; preservarlos y no
incluirlos en commits por accidente. Si existe un conflicto que impida separarlos con seguridad,
detenerse y consultarlo; no limpiar, descartar ni guardar cambios con `stash` sin acuerdo.

El PR se revisaría inicialmente contra la rama 696; si esta se integra antes, acordar nuevamente la
base y estrategia de integración.

La convención de la skill liga `feature/<id>-<slug>` con `specs/<id>-<slug>`. La nueva rama se
creó para la misma US y el binding local se comprobó en NE-03: apunta al directorio existente
`specs/696-sre-response-quality`, no a una feature nueva. No ejecutar comandos de Spec Kit que
generen o sobrescriban artefactos sin revisar su efecto.

No usar `main` local como base sin verificar: en la última inspección estaba por detrás de su
referencia remota conocida. No modificar runner, API o frontend durante el trabajo de Agentics sin
acordar su alcance.

## 4. Puertas de control

| Puerta | Condición para avanzar |
|---|---|
| G0 · Diseño y baseline | NE-01–NE-03 revisadas: unidad de evaluación, seguridad/egress, estado real, rama y tests de base acordados. |
| G1 · Núcleo offline | NE-04–NE-08 pasan con datos sintéticos, sin agentes, DocumentDB real ni jueces reales. |
| G2 · Producto compatible | NE-09–NE-10 verifican persistencia/lectura/consumidores y reversibilidad. NE-11 solo si se acuerda mostrar la nueva métrica. |
| G3 · Datos o juez reales | Autorización explícita y separada: entorno, IDs/ventana, campos, permisos, destino y capas intermedias internas autorizadas, costes, persistencia y límites de observabilidad. Sin ella, solo pruebas offline. |
| G4 · Sustitución / entrega | Evidencia revisada, diferencias aceptadas, contratos y rollback aprobados; permisos específicos para PR, push o despliegue. |

Que una fase esté lista para revisión no implica que la siguiente esté autorizada. Las dependencias
del runner pueden bloquear la validación real de AppDetails sin bloquear el diseño y las pruebas
sintéticas del consumidor.

## 5. Tareas paso a paso

Cada tarea termina con evidencia verificable y revisión antes de asignar la siguiente. Los nombres de
ficheros son puntos de partida, no una obligación de conservar el diseño actual.

### NE-01 · Reconciliar alcance, decisiones e inventario

**Repo:** orquestación, con lectura de Agentics/API/frontend/runner · **Depende de:** ninguna.

1. Comparar el código activo, checkpoint, tracker y CR previas con el nuevo objetivo; distinguir
   lo implementado, lo histórico y lo pendiente. Confirmar que no se pierde comportamiento útil:
   resultados v4, ventana/checkpoint, tracking y consumo existentes.
2. Registrar el cambio deliberado: **incluir errores y respuestas cortas**, sin tratar evidencia
   insuficiente como puntuación cero. Definir qué estados terminales/incompletos entran en la
   selección de ventanas y cómo se informan.
3. Aplicar la decisión de respuesta según target y conservar ambas procedencias. Caso de guardrail
   de entrada: Task sin invocación ADK, no inventar una.
4. Aplicar la política acordada para varios IDs o asociación ambigua y revisar enlaces corruptos. El runner
   permite recuperar una Task existente; **no está demostrado que el uso real produzca varias
   invocaciones por Task ni que use `input-required`**.
5. Confirmar unidad de resultado por Task/target, agrupación, rúbricas, perfil/configuración y
   compatibilidad del endpoint. Reconciliar con CR-014/015/016 antes de alterar su alcance.

**Aceptación:** decisiones registradas o bloqueadas con responsable; diferencias de comportamiento
identificadas; no se asumen cambios de código o permisos como hechos.

### NE-02 · Contrato de datos y seguridad

**Repo:** orquestación + Agentics · **Depende de:** NE-01.

Definir solicitud por Tasks heterogéneas o target+ventana, selección y deduplicación, casos
parciales y estados de ejecución/evaluación por métrica, procedencia de respuestas y AppDetails,
distribuciones/denominadores y versionado. Documentar cuál es el contrato interno y qué se expone
externamente. Determinar comportamiento explícito de histórico sin snapshot y sin enlace exacto;
un ID presente pero incorrecto no debe activar un fallback silencioso.

Conservar sin filtrar la evidencia funcional seleccionada que admita el conversor y se utilice
para evaluar; esto no exige enviar documentos completos de Task o sesión. Definir selección,
permisos, acceso al juez, tratamiento seguro de logs, IDs con posibles firmas y persistencia de
resultados. Verificar el destino interno autorizado antes de usar datos reales; revisar por separado
la redacción que aplique el productor R1. Hasta superar G3, usar únicamente fixtures sintéticos.

**Aceptación:** ejemplos válidos de solicitud y resultado para los tres targets, fallo antes de ADK,
ausencia de respuesta, fuentes incompletas y Task multiinvocación; política de egress revisada.

#### Ejemplos de contrato para revisión

Los siguientes ejemplos usan **datos ficticios** y son una propuesta de contrato lógico del núcleo,
no una API existente ni un esquema de persistencia aprobado. Los nombres de campos y estados son
ilustrativos; NE-03 y NE-09 deberán contrastarlos con los contratos existentes. Las puntuaciones
son inventadas para explicar la forma del resultado, no umbrales ni resultados de una prueba.

La unidad de evaluación es `(tipo de target, target, task_id)`: la misma Task raíz puede evaluarse
como orquestador y como playbook sin fusionar sus resultados. El estado operativo de la Task se
mantiene separado del estado de su evaluación; una Task fallida puede evaluarse si hay evidencia
suficiente. Una métrica no evaluada lleva `score: null` y motivo, nunca un cero por ausencia.

**Solicitud por Tasks:** este ejemplo incluye una Task de agente y una raíz evaluada con dos
perspectivas. Una solicitud de una sola Task tendría un único elemento en `items`.

```json
{
  "selection": {
    "type": "tasks",
    "items": [
      {"target_type": "agent", "target": "agente-ejemplo", "task_id": "task-agente-1"},
      {"target_type": "orchestrator", "target": "orquestador-ejemplo", "task_id": "task-raiz-1"},
      {"target_type": "playbook", "target": "playbook-ejemplo", "task_id": "task-raiz-1"}
    ]
  }
}
```

La duplicación exacta de una misma unidad debe tratarse de forma explícita; cómo se comunica al
solicitante y cómo se resuelven identidades inexistentes o sin permiso queda por concretar sin
revelar información no autorizada. Identidades de target distintas no se deduplican entre sí.

**Solicitud por ventana:** un target y un intervalo con zona horaria. El ejemplo usa el intervalo
semiabierto `[from, to)` como propuesta para evitar duplicados entre ventanas consecutivas; el
campo temporal aplicado a la Task y el comportamiento en los límites se fijarán en implementación.

```json
{
  "selection": {
    "type": "window",
    "target_type": "agent",
    "target": "agente-ejemplo",
    "from": "2026-12-01T00:00:00Z",
    "to": "2026-12-02T00:00:00Z",
    "task_statuses": ["completed", "failed"]
  }
}
```

En ventanas se incluyen completadas y fallidas, no canceladas ni en curso. En selección explícita
se muestra cada Task solicitada, incluso si no puede puntuarse; la presentación concreta de una
Task cancelada o en curso sigue pendiente.

**Resultado individual ilustrativo:** un agente con ejecución fallida pero evidencia suficiente.
La nota mide la actuación observable, no el estado operativo. Las rúbricas y umbrales definitivos
se acordarán en NE-08; no se presupone que una puntuación determinada implique aprobado.

```json
{
  "target_type": "agent",
  "target": "agente-ejemplo",
  "task_id": "task-agente-1",
  "task_status": "failed",
  "evaluation_status": "evaluated",
  "verdict": null,
  "evidence": {
    "correlation": "validated_invocation_id",
    "invocation_id": "inv-ejemplo-1",
    "app_details": "historical_snapshot",
    "response_used": "adk_final",
    "responses_available": ["adk_final", "a2a_delivery"]
  },
  "metrics": {
    "hallucinations_v1": {"status": "evaluated", "score": 0.8},
    "rubric_based_final_response_quality_v1": {"status": "evaluated", "score": 0.7},
    "rubric_based_tool_use_quality_v1": {"status": "evaluated", "score": 0.6}
  }
}
```

La respuesta usada para agente y orquestador es la final ADK; para playbook, la entrega A2A.
Ambas se conservan con procedencia cuando existan, sin afirmar que se entregó una respuesta
bloqueada. Las delegaciones del orquestador son sus propias llamadas; las tools internas de un
agente hijo no se incorporan a su trayectoria.

**Caso parcialmente evaluable:** sin AppDetails fiables, otras métricas podrían puntuarse si
tienen evidencia suficiente, pero tools es obligatoria y el resultado global queda incompleto.

```json
{
  "target_type": "orchestrator",
  "target": "orquestador-ejemplo",
  "task_id": "task-raiz-1",
  "task_status": "completed",
  "evaluation_status": "incomplete",
  "verdict": null,
  "evidence": {
    "correlation": "unambiguous_historical_match",
    "app_details": "not_available",
    "response_used": "adk_final"
  },
  "metrics": {
    "hallucinations_v1": {"status": "evaluated", "score": 0.8},
    "rubric_based_final_response_quality_v1": {"status": "evaluated", "score": 0.7},
    "rubric_based_tool_use_quality_v1": {
      "status": "not_evaluated", "score": null, "reason": "app_details_not_reliable"
    }
  }
}
```

**Casos que deben permanecer visibles**, representados aquí como ejemplos de estados, no como
enums definitivos:

| Caso | Resultado propuesto |
|---|---|
| Correlación ambigua o varias invocaciones sin delimitar | Task visible; `not_evaluated`, motivo `ambiguous_invocation`; no elegir una invocación. |
| ID de invocación presente pero inválido | Task visible; `not_evaluated`, motivo `invalid_invocation_link`; no recurrir silenciosamente a otra asociación. |
| Fallo de preparación del playbook antes de ADK, asociado a la Task | Playbook visible; informar `preparation_failed`, sin inventar invocación, respuesta o puntuación. |
| Respuesta seleccionada ausente o bloqueada | Conservar estado y procedencia reales; métricas que la requieran `not_evaluated` con motivo. No inventar entrega; determinar por métrica si la evidencia restante basta. |
| Task explícita cancelada o en curso | Visible con su estado operativo; la posibilidad y presentación de su evaluación quedan pendientes. |
| Fallo de juez o parser | Distinguir `judge_error` de evidencia insuficiente; no convertir el fallo en cero. |

Un lote devuelve resultados individuales y agregados **separados por tipo y target**. Para cada
métrica, informar de cuántas unidades seleccionadas, evaluadas y no evaluadas hay y calcular la
media solo con puntuaciones disponibles; no hay media si no hay puntuaciones. El veredicto agregado
ante ausencias distintas de AppDetails, la política de duplicados y los criterios concretos de
checkpoint siguen pendientes. Una selección vacía debe indicarse explícitamente y no producir un
aprobado implícito.

El contrato canónico actual v4 no representa sin cambios todos estos ejemplos: por ejemplo,
`Summary.passed` y `UiDetailCase.passed` son booleanos obligatorios y `TargetType` actual solo
declara `agent` y `playbook`. No presentar estos ejemplos como compatibles con v4 sin diseñar y
verificar la adaptación, versionado y lectura histórica en NE-09/NE-10.

### NE-03 · Preparar rama en el árbol actual y baseline

**Repo:** Agentics · **Depende de:** NE-01 y NE-02.

Verificar base y estado sin imprimir secretos, inventariar cambios existentes y crear la rama
acordada en el árbol actual solo si es seguro conservarlos, y resolver el binding de la feature.
Identificar intérprete y versión **efectiva** de ADK; el manifiesto del runner fija 1.27.5, lo que
no prueba por sí solo el runtime desplegado. Ejecutar el subconjunto de tests offline que cubre
selección, extracción, scoring, persistencia y consumidores; registrar comando, resultado y fallos
preexistentes. Si cambios existentes afectan a la baseline, indicarlo: no presentarla como una
validación del commit limpio. No instalar paquetes salvo fallo real por dependencia ausente y
autorización aplicable. Preservar todos los cambios existentes.

**Aceptación:** rama/base e inventario de cambios preexistentes verificables; baseline reproducible
con su estado de árbol documentado, o bloqueo explícito, sin datos reales ni llamada a proveedor.

**Avance 2026-12-03:** rama local `feature/696-native-offline-evaluation` creada desde `9b67033`
en el árbol existente; los cambios locales preexistentes permanecen. Entorno temporal en
`/tmp/base-venv` y `/tmp/deps`, preparado con el lock DEV y el `pyproject.toml` local, idéntico al de
la referencia local `origin/main` inspeccionada; no se hizo fetch ni se cambió el runner. Python
3.12.11, ADK 1.27.5 y pytest 9.0.3 (añadido al faltar en el lock). `/tmp` y `/root` son sistemas de
archivos distintos; el entorno ocupa aproximadamente 856 MiB en `/tmp`.

Baseline parcial de selección, extracción, scoring, resultados y persistencia: **156 tests
pasaron, 3 avisos de API experimental de ADK**. Se ejecutó con entorno limpio, sin credenciales
cargadas y con autoload de plugins desactivado; no se arrancaron servicios ni se solicitaron
evaluaciones reales. El árbol no era limpio; este resultado no certifica el commit aislado ni
sustituye la verificación del binding de Spec Kit.

La baseline de consumidores internos de Agentics añadió **52 tests aprobados**, sin fallos
reportados. En total, los dos subconjuntos de Agentics suman **208 tests aprobados**; no son la
suite completa. El árbol conservaba [README.md](../../../soarplus-agentics/README.md) modificado,
un `.env` del orquestador marcado como eliminado y archivos no seguidos de configuración, agentes
y herramientas. No había cambios preparados para commit. No se verificaron todos los archivos
ignorados; el resultado corresponde al entorno y árbol existentes, no a una copia limpia del commit.

También se ejecutaron por anticipado 289 tests de consumidores de API, todos aprobados, sin cambios
en ese repositorio. Esa comprobación no era necesaria para el alcance actual ni autoriza trabajo en
API o frontend; la implementación de esta fase se limita a Agentics. No se han ejecutado tests,
build ni lint del frontend.

```bash
cd /root/soarplus-agentics
env -i PATH=/tmp/base-venv/bin:/usr/local/bin:/usr/bin:/bin \
  HOME=/tmp/s-devlike-scratch/home TMPDIR=/tmp/s-devlike-scratch/tmp \
  PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  PYTHONPATH=/tmp/deps:/root/soarplus-runner/src:/root/soarplus-agentics/agents/system-agent \
  /tmp/base-venv/bin/python -m pytest -q -p no:cacheprovider \
  agents/system-agent/tests/test_directed_task_selection.py \
  agents/system-agent/tests/test_extract.py \
  agents/system-agent/tests/test_native_evidence.py \
  agents/system-agent/tests/test_evidence_contract.py \
  agents/system-agent/tests/test_output_evidence.py \
  agents/system-agent/tests/test_adk_scoring.py \
  agents/system-agent/tests/test_judge_diagnostics.py \
  agents/system-agent/tests/test_judge_policy.py \
  agents/system-agent/tests/test_local_agent_eval_result.py \
  agents/system-agent/tests/test_local_writer.py \
  agents/system-agent/tests/test_window_stats.py
```

Consumidores internos, con el mismo `cd`, entorno y opciones anteriores:

```bash
env -i PATH=/tmp/base-venv/bin:/usr/local/bin:/usr/bin:/bin \
  HOME=/tmp/s-devlike-scratch/home TMPDIR=/tmp/s-devlike-scratch/tmp \
  PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  PYTHONPATH=/tmp/deps:/root/soarplus-runner/src:/root/soarplus-agentics/agents/system-agent \
  /tmp/base-venv/bin/python -m pytest -q -p no:cacheprovider \
  agents/system-agent/tests/test_sre_quality_orchestration.py \
  agents/system-agent/tests/test_target_history.py \
  agents/system-agent/tests/test_system_eval_command.py \
  agents/system-agent/tests/test_evaluation_boundary.py \
  agents/system-agent/tests/test_extraction_boundary.py \
  agents/system-agent/tests/test_local_package_independence.py \
  agents/system-agent/tests/test_eval_tracking.py \
  agents/system-agent/tests/test_sre_usage_events.py
```

**Binding de Spec Kit verificado:** con la rama `feature/696-native-offline-evaluation`, la función
local `get_feature_paths` resuelve la feature, `spec.md`, `plan.md` y `tasks.md` en el directorio
existente `specs/696-sre-response-quality`. También se comprobó que la validación del nombre de rama
pasa y que la variable `SPECIFY_FEATURE_DIRECTORY=specs/696-sre-response-quality` resuelve la misma
ruta. No se crearon ni modificaron artefactos de Spec Kit.

La resolución predeterminada usa `.specify/feature.json`; tanto ese archivo como `specs/` están
ignorados por Git. Por tanto, el binding está comprobado **solo en este árbol local** y no se
garantiza en otro clon. Antes de usar Spec Kit en otro entorno, verificar el binding o pasar la
variable explícita. El `setup-plan.sh` inspeccionado puede sobrescribir `plan.md`: no ejecutarlo
como simple comprobación. El checkpoint y tracker existentes contienen historial que requiere
reconciliación; no se han marcado tareas como terminadas.

### NE-04 · Selección de casos y tratamiento de errores

**Repo:** Agentics · **Depende de:** NE-02 y NE-03.

Implementar selección por IDs explícitos y por ventana de target según el contrato. Admitir
orquestador/agente/playbook y lotes heterogéneos sin confundir identidad o mezclar agregados;
recuperar Tasks fallidas o con respuesta breve según la política aprobada; no seleccionar por
ventana Tasks canceladas o en curso. Distinguir
Task raíz de playbook de preprocessing y de hijos; reflejar fallos de preparación cuando estén
asociados de forma demostrable. Proyectar los futuros `adk_invocation_ids`.

**Aceptación:** tests de los tres tipos, lote mixto, ventana, duplicados, permisos y casos fallidos;
cada Task solicitada aparece con resultado o motivo explícito, sin filtrar por texto de disculpa.

**Avance 2026-12-03 — parcial, no integrado:** se añadió en Agentics un selector interno y pruebas
sintéticas para los tres tipos, selección mixta, Tasks fallidas o con respuesta breve, ausencia/
falta de acceso indistinguibles, exclusión de estados no terminales en ventanas, duplicados, límite
de escaneo y proyección de IDs ADK. Para playbooks selecciona `playbook_invoke` y deja fuera hijos
y preprocessing. El filtro de acceso se inyecta por un llamador confiable; esto no acredita una
implementación de permisos efectiva ni validación con datos reales.

El selector no está conectado al comando existente ni devuelve aún resultados evaluados; faltan
integración, estados de Tasks explícitas no evaluables, asociación comprobable de fallos de
preparación y validación del formato de timestamps históricos. El código usa `(since, until]`
como el proceso actual; el ejemplo semiabierto de NE-02 no se ha aprobado como cambio. Las pruebas
offline de selector y regresión de Agentics dieron **223 aprobadas, 3 avisos ADK experimentales**.
No se ejecutaron agentes, jueces ni servicios. NE-04 permanece pendiente.

### NE-05 · Lectura histórica y correlación Task→invocación

**Repo:** Agentics · **Depende de:** NE-02, NE-03 y NE-04.

Leer Task y sesión de forma acotada y sin efectos laterales; seleccionar eventos por invocación en
sesión compartida. Usar IDs del runner cuando estén disponibles y se validen; para históricos,
aplicar correlación documentada solo cuando sea inequívoca. No tratar `session.app_name` mutable
como identidad histórica concluyente. Conservar en el resultado la vía de correlación y motivos.
Aplicar la política aprobada para multiinvocación; no elegir la última sin justificación.

**Aceptación:** pruebas de padre e hijos A2A intercalados, eventos de agentes locales, IDs válidos/
ausentes/ajenos/ambiguos y sesiones duplicadas, sin cruce de evidencia ni scoring inventado.

### NE-06 · Convertir eventos a Invocation ADK

**Repo:** Agentics · **Depende de:** NE-05.

Validar eventos y usar `EvaluationGenerator.convert_events_to_eval_invocations` de la versión ADK
efectiva sobre la invocación seleccionada. Conservar orden, autores, input multipartes y pares
call/response; decidir explícitamente qué hacer con errores, llamadas sin respuesta y múltiples
user/final antes de convertir. Mantener por separado final ADK, entrega A2A y procedencia de
artefactos; aplicar la decisión de NE-01. No exigir tools cuando no eran necesarias.

**Aceptación:** tests con el conversor SDK real sobre fixtures sintéticos y aserciones exactas de
input, final, autores y tools; sin crear Runner, invocar agente, llamar tools o conectar a red.
Se registra qué no puede reconstruirse desde los datos persistidos.

### NE-07 · Consumir AppDetails

**Repo:** Agentics · **Depende de:** NE-05 y NE-06.

Diseñar el lector del snapshot y validación de versión, referencias, autores, instrucciones y
declaraciones según el contrato **real** entregado por R1; añadir lectura también cuando la
evidencia principal de Task sea completa. Inyectar `AppDetails` por invocación, distinguir snapshot
completo, desconocido, corrupto y variante; no fingir que el inventario observado es exhaustivo.
No leer `state` como atajo para reconstruir secretos o instrucciones históricas.

**Aceptación:** fixtures con snapshot válido/inexistente/dañado/variable, múltiples autores y
sesión compartida; la calidad de respuesta no falla por desacuerdo entre autor y clave. Integración
con runner real queda pendiente hasta comprobar R1/R2.

### NE-08 · Evaluadores y rúbricas por tipo de target

**Repo:** Agentics · **Depende de:** NE-06 y NE-07; rubricado/configuración aprobados en NE-02.

Mantener `hallucinations_v1` y `rubric_based_final_response_quality_v1`, y añadir
`rubric_based_tool_use_quality_v1` con `RubricsBasedCriterion` y objetos `Rubric`. Diseñar rúbricas
para los tres targets, que permitan no usar tools cuando no se necesiten y no atribuyan al padre las
tools internas del hijo. Para `call_sub_agent`, no afirmar que se conoce la lista histórica de
capacidades si no está capturada. La métrica de tools de ADK 1.27.5 no recibe la respuesta final
como tal: evaluar la comunicación final del error con la métrica de respuesta.

La tercera métrica es obligatoria; sin catálogo fiable queda no disponible y la evaluación global
incompleta, sin veredicto. Determinar umbral y efecto en checkpoints. Mantener los fallos de juez/parser distintos de datos
insuficientes; IDs de rúbrica y diagnósticos sin colisiones entre métricas.

**Aceptación:** dobles de juez demuestran evaluaciones de los tres targets, errores reales como
evidencia, estados `no evaluada`, configuración ADK y no reejecución; cobertura de concurrencia,
cancelación y tracking útil. Sin llamadas reales al proveedor.

### NE-09 · Resultados, estadísticas y persistencia

**Repo:** Agentics · **Depende de:** NE-04 y NE-08.

Guardar resultados individuales y agregados por target/tipo con conteos de selección, estado
operativo, `score` o motivo, cobertura por métrica y procedencia/versiones. Conservar lectura del
histórico y el escritor canónico v4 cuando el contrato lo permita; cualquier cambio incompatible
requiere decisión y migración explícitas. Revisar impacto en veredictos y checkpoints: la nueva
selección de casos fallidos altera la población y la comparación histórica.

**Aceptación:** round-trip con fixtures v4 antiguos y nuevos, lotes mixtos y evaluación parcial;
sin ceros inventados, medias con denominador correcto ni avance indebido de checkpoint ante fallos.

### NE-10 · Integración, compatibilidad y retirada de redundancias

**Repo:** Agentics · **Depende de:** NE-04–NE-09.

Integrar el núcleo con el punto de entrada existente, sin romper consumidores ni prometer
compatibilidad de un contrato que aún no la tenga. Comparar la evidencia antes/después para las
capacidades que deben preservarse y documentar las diferencias intencionales, especialmente errores
incluidos y respuesta ADK/A2A. Retirar solo código y tests de reconstrucción obsoletos cuando su
sustitución esté acreditada; no mantener dos motores permanentes. Preservar cancelación, observabilidad,
contabilidad, límites y escritura canónica donde sigan aplicando.

**Aceptación:** pruebas de integración offline y regresión de selección, entregables, writer y
tracking; lista de diferencias aceptadas y estrategia de activación/rollback revisada.

### NE-11 · Exponer la nueva métrica en Quality — condicional

**Repos:** API y frontend, tras acuerdo explícito · **Depende de:** NE-09 y decisión de producto.

Si se quiere mostrar la métrica nueva, ampliar modelos/proyecciones de API y tipos/componentes de
frontend. Mantener los puntos históricos con solo las dos métricas actuales; no añadir la nueva
métrica al filtro de punto válido sin una decisión y migración. Tests API/frontend y SDK si el
contrato público cambia.

**Aceptación:** se muestran tanto resultados nuevos como históricos; falta de tercera métrica se
representa sin cero y no desaparecen series previas. Si no se solicita exposición, documentar que
la persistencia por sí sola no la hace visible.

### NE-12 · Phoenix: estudio de evidencia, no dependencia del MVP

**Repo:** orquestación; posible tarea posterior en runner/Agentics · **Depende de:** NE-01;
lecturas reales solo tras G3 y permisos.

Diseñar comparación Task→DocumentDB→Phoenix para los tres targets y errores: cobertura, correlación
por Task/contexto, propagación entre servicios A2A, inputs/outputs/errores, retención y
disponibilidad de AppDetails. La instrumentación y atributos configurados no prueban cobertura
histórica. Primero usar fuentes/capturas sintéticas o documentación; una inspección de Phoenix
real necesita autorización separada.

**Aceptación:** informe que distinga lo observado de lo supuesto y recomiende Phoenix como
diagnóstico, fuente complementaria o alternativa solo si se demuestra cobertura. No se bloquea el
MVP por una integración no demostrada.

### NE-13 · Validación controlada y entrega

**Repos:** Agentics y, si aplica, API/frontend · **Depende de:** NE-10; NE-11 solo si está en alcance;
G3 para datos/juez reales y G4 para entrega.

Preparar una matriz acotada por target y caso: ejecución correcta, fallo de tool, fallo sin
invocación, entregable y evidencia histórica incompleta. Separar pruebas sintéticas, lectura
histórica y llamadas al juez; especificar costes, permisos, datos y si se persisten resultados.
Comparar estructura y cobertura, no exigir igualdad byte a byte de notas de un juez probabilístico.
Registrar revisión, riesgos, migración y rollback; ejecutar integración real solo con autorización.

Al completar cada tarea de implementación, seguir la skill `feature-delivery`: tests pertinentes,
actualizar tareas y checkpoint de Agentics con la evidencia real y, cuando estén autorizados y
disponibles, comentario/estado en ADO y commit con los trailers requeridos. **No marcar como hecho
ni afirmar actualización de ADO sin confirmación.** Push, PR y despliegue requieren la autorización
que corresponda; `Closed` solo tras merge.

**Aceptación:** evidencias y límites revisados, compatibilidad y rollback demostrados en el alcance
aprobado, sin confundir pruebas offline con validación real.

## 6. Dependencias resumidas

```text
NE-01 → NE-02 → NE-03 → NE-04 → NE-05 → NE-06 → NE-07 → NE-08
                         │                            │
                         └────────────────────────────┴→ NE-09 → NE-10 → NE-13
                                                               └→ NE-11* → NE-13
NE-01 → NE-12* (Phoenix; lectura real solo con G3)

R1/R2 runner: entrega real necesaria para validar integración real NE-07,
no para desarrollar con fixtures; NE-11 y NE-12 son condicionales.
```

La secuencia es deliberadamente conservadora. NE-09 también depende de NE-04 y NE-08; NE-10
requiere NE-04–NE-09. NE-13 requiere NE-11 solo si se ha incluido la exposición de la nueva métrica.

## 7. Decisiones para la siguiente revisión

1. Alcance y estados exactos de las Tasks incluidas en ventanas; resultado de casos sin invocación.
2. Concretar casos sin respuesta seleccionada y el tratamiento de un enlace inválido.
3. Concretar lectura, permisos, observabilidad y persistencia; comprobar el destino interno
   autorizado antes de usar datos reales y verificar por separado la redacción del productor.
4. Contrato y rollout de selección mixta; umbral de la tercera métrica y cuándo se expone en
   API/frontend.
5. Confirmar nombre/base de rama y binding de Spec Kit; obtener IDs de las Tasks de runner cuando
   se vaya a coordinar su entrega.

**Siguiente paso recomendado:** revisar la baseline y el binding documentados en NE-03 y, cuando se
autorice la implementación, comenzar NE-04 en Agentics. Concretar los detalles pendientes en la
tarea correspondiente y preservar los cambios locales preexistentes.
