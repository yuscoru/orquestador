# Flujo del equipo CAS — análisis, clarificación, especificación, implementación y operación

> **Estado: BORRADOR para revisión.** Todavía no se aplica. Sustituirá a los protocolos de
> `protocols/` cuando el usuario lo apruebe. Los protocolos antiguos están archivados en
> `protocols/archivo/`. Solo `worker-registry.md` sigue activo, porque lo leen los scripts de arranque.

## 1. Principios

1. **`specs/` es la fuente de verdad.** Lo que el equipo debe hacer (análisis, especificaciones,
   CR, tareas aprobadas) vive en `specs/` del repositorio de orquestación, versionado en Git.
2. **ADO es el espejo para el resto de CAS.** Lo mantiene el usuario a partir de `specs/`, con
   ayuda de exportaciones generadas por admiral.
3. **Ninguna implementación sin tarea aprobada y bien definida.** La aprobación del usuario es el
   permiso para implementar esa tarea, y solo esa.
4. **El riesgo se mide por lo que se toca, no por dónde corre el proceso.** Un proceso local que
   escribe en una base de datos compartida es riesgo medio.
5. **El proceso se adapta al objetivo.** No todo es una feature. El análisis es abierto, pero
   siempre declara su objetivo antes de empezar.

## 2. Roles

| Actor | Responsabilidad |
|---|---|
| **Usuario** | Aprueba análisis, especificaciones, CR, tareas y operaciones. Es el único que mantiene ADO. |
| **admiral** | Coordina en los tres repos. Redacta análisis, especificaciones y tareas. Vigila el backlog, asigna tareas, verifica resultados. No escribe código de producto. |
| **worker** (`agentics`, `api`, `frontend`) | Responde en `ANALYZE` (solo lectura). Implementa solo tareas aprobadas, en su repo. Ejecuta operaciones aprobadas en su repo. |

Un worker no recibe trabajo de otro repo. Admiral no escribe fuera de la orquestación.

## 3. Artefactos en `specs/`

Estructura en `specs/` de la orquestación:

```text
specs/
  _equipo/                 inventarios y documentos transversales
  <id>-<slug>/
    objetivo.md            objetivo declarado del análisis o de la feature
    analisis.md            hallazgos con evidencias por repo y veredicto
    clarificacion.md       registro de dudas, respuestas y estado (opcional)
    spec.md                especificación (solo features), con versión
    tareas.md              tareas por repo, con la versión de spec de la que parten
    changes/CR-NNN.md      cambios sobre una versión aprobada
    export-ado/            fichero por cada tarea o historia, listo para ADO
```

- `<id>` es el id de la User Story en ADO cuando exista. Mientras no exista, se usa un id
  provisional `PEND-<slug>` que se renombra al obtener el id real.
- Cada documento lleva cabecera con: `versión`, `estado` (borrador, en revisión, aprobado,
  superado), `id de ADO` (o pendiente), `última sincronización con ADO` y `aprobado por`.
- Los repos pueden tener una carpeta `specs/` con proyecciones de lo que les afecta. No son
  canónicas: si difieren de la orquestación, gana la orquestación.

## 4. Fases

### 4.1 Análisis

- **Entrada**: una petición, una incidencia o una duda. Admiral redacta `objetivo.md` con el fin
  del análisis y el resultado esperado. El objetivo puede ser:
  - planificar un cambio (resultado: tareas por repo),
  - resolver una incidencia (resultado: causa, propuesta y tareas si hace falta código),
  - entender un comportamiento (resultado: informe comprensible),
  - otro, definido en el propio objetivo.
- **Trabajo**: admiral consulta a los workers en modo `ANALYZE`. Cada respuesta cita evidencias:
  ficheros, líneas, commit leído y si el árbol está sucio.
- **Salida**: `analisis.md` con hallazgos, respuesta al objetivo y **veredicto**. El veredicto
  dice si procede tarea, si hace falta clarificación, o si el análisis termina ahí.
- **Aprobación**: el usuario aprueba el veredicto. Sin esa aprobación no se generan tareas.

### 4.2 Clarificación (opcional)

- Se usa cuando el análisis o la especificación tienen dudas, huecos o riesgos. No es obligatoria.
- La crítica la hace admiral o un worker, según el caso. Busca dudas abiertas, contradicciones,
  riesgos de seguridad, casos límite y criterios no verificables.
- Cada duda se registra en `clarificacion.md` con su categoría y su estado: **resuelta**,
  **aceptada como riesgo** (con motivo y aprobación del usuario) o **descartada** (con motivo).
- Si queda una duda crítica abierta, no se aprueban tareas que dependan de ella.

### 4.3 Especificación y tareas

- Solo para features. `spec.md` describe qué se quiere, por qué y los criterios de aceptación,
  incluidos los contratos entre repos.
- `tareas.md` divide el trabajo por repo. Una historia padre con una tarea por repo, y subtareas
  si hace falta. Cada tarea cumple la lista de **tarea bien definida** (anexo A).
- Cada tarea referencia la **versión de spec** de la que parte.
- **Aprobación**: el usuario aprueba `spec.md` y `tareas.md`. Solo entonces una tarea pasa a
  estado **aprobada** y puede entrar en el backlog.

### 4.4 Backlog e implementación

- El backlog es la lista de tareas aprobadas que aún no están hechas.
- Admiral selecciona la siguiente tarea disponible y la asigna al worker del repo, con una
  asignación que cita la tarea, la versión de spec y los criterios de aceptación.
- **Antes de implementar, el worker comprueba** que la tarea está aprobada y que su versión de
  spec es la vigente. Si no, responde `BLOCKED` y no implementa.
- El worker implementa, verifica contra los criterios de aceptación y reporta. Admiral comprueba
  el reporte contra esos criterios antes de dar la tarea por cerrada.
- **Commit**: sí, en la rama de la feature, con el id de la tarea y la versión de spec en el
  mensaje. **Push, PR y merge no están incluidos**: requieren autorización explícita del usuario.

### 4.5 Operación

Operación es arrancar, reiniciar, parar o instalar algo, o cualquier acción sobre servicios,
entornos o datos. Se clasifica por lo que toca:

| Nivel | Qué toca | Aprobación | Ejecución |
|---|---|---|---|
| **Bajo** | Solo archivos del entorno local, sin bases de datos ni servicios compartidos | Usuario en admiral | Worker, según la acción aprobada |
| **Medio** | Servicios que se conectan a DEV (lectura o escritura en base compartida), o reconstruir entornos | Usuario en admiral, con la lista exacta de acciones y la base de datos afectada | Worker, siguiendo el runbook correspondiente |
| **Alto** | Push, PR, merge, despliegue, cambios en ADO, escrituras en base compartida fuera de una operación aprobada, borrados fuera de la máquina local | Confirmación explícita del usuario, sin atajos | Worker, solo esa acción |

- Los procedimientos de arranque viven en los runbooks (por ejemplo `RUNBOOK-LOCAL-POD.md`) y en
  la skill `levantar-stack-local`. Ambos se citan, no se copian.
- Antes de ejecutar, admiral comprueba el estado (puertos, PIDs, ramas, cambios sin commitear) y
  lo presenta al usuario.
- Tras ejecutar, admiral verifica el resultado y lo anota en el registro de operaciones.

### 4.6 Estados y criterio de terminado

Cada elemento tiene un estado, y solo se cambia con la evidencia que indica la tabla.

**Análisis**

| Estado | Significado | Quién lo pasa al siguiente |
|---|---|---|
| abierto | objetivo declarado, sin trabajo | admiral |
| en curso | consultas a workers en marcha | admiral |
| con veredicto | `analisis.md` escrito, pendiente de tu revisión | usuario |
| aprobado | veredicto aprobado; genera tareas o queda como informe | usuario |
| cerrado | resultado entregado (tareas creadas, informe o incidencia resuelta) | admiral |
| descartado | no procede, con motivo | usuario |

**Especificación**: borrador → en revisión → aprobada → superada (cuando un CR crea una versión nueva).

**Tarea**

| Estado | Significado | Evidencia necesaria |
|---|---|---|
| borrador | redactada, sin aprobar | ninguna |
| aprobada | lista para el backlog | aprobación del usuario en `tareas.md` |
| pendiente de revisión | su versión de spec ha sido superada por un CR | referencia al CR |
| asignada | admiral la ha dado a un worker | referencia a la asignación |
| bloqueada | el worker no puede avanzar | motivo y quién debe resolverlo |
| implementada | código escrito y commiteado en la rama de la feature | hash del commit |
| verificada | criterios de aceptación comprobados | resultado de la verificación, con evidencia |
| cerrada | verificada y aceptada por admiral | nota de cierre en `tareas.md` |

La diferencia entre **implementada** y **cerrada** es importante: una tarea implementada no está
terminada hasta que sus criterios se han verificado y admiral la acepta.

**Criterio de terminado de una tarea** (todas las condiciones, sin excepciones):

1. Todos los criterios de aceptación tienen resultado, no solo "hecho": cumplido, o no cumplido con motivo.
2. La verificación indicada en el anexo A se ha ejecutado, y su resultado está registrado.
3. El commit referencia el id de la tarea y la versión de spec.
4. La documentación del repo que afecta al cambio está al día, si aplica.
5. No quedan dudas críticas abiertas en `clarificacion.md` que afecten a la tarea.
6. Admiral ha comprobado los puntos anteriores contra los artefactos, no contra el informe del worker.

**Lo que no significa "terminado"**: que se haya hecho push, PR, merge o despliegue. Esos pasos
son operaciones aparte, con su propia aprobación (sección 4.5). Un "cerrado" en `specs/` dice qué
se ha conseguido en el repo, no qué está desplegado.

**Dónde se ve el estado**

- `tareas.md` tiene una tabla con id de tarea, repo, estado, versión de spec y evidencia.
- Cada cambio de estado lo registra admiral en `tareas.md` con la fecha.
- El espejo en ADO copia el estado al sincronizar. Si ADO y `specs/` difieren, gana `specs/`.

## 4.7 Ramas

El nombre y la base de la rama se fijan en la asignación. Las reglas son estas:

| Trabajo | Rama | Id que lleva | Base por defecto |
|---|---|---|---|
| Nueva feature | `feature/<US>-<slug>` | id de la User Story | `main` |
| Issue o bug | `fix/<id>-<slug>` | id del bug o de la tarea en ADO | `main` |
| Hotfix en producción | `hotfix/<id>-<slug>` | id del bug o de la tarea | la indica el usuario |
| Mantenimiento sin historia | `chore/<slug>` | sin id; se registra en `specs/` | `main` |
| Análisis o informe | sin rama | id del análisis en `specs/` | no aplica |

- **Base**: `main` salvo que el usuario indique otra en la asignación. Un hotfix siempre tiene base
  indicada por el usuario.
- **Mismo nombre en cada repo** que participe en un mismo trabajo. Si una issue afecta a varios repos,
  usa un único id.
- **Quién crea la rama**: el worker, al recibir la asignación IMPLEMENT, desde la base indicada.
  Antes de crearla comprueba que no existe con ese nombre.
- **Qué no hace el worker**: no sube la rama al remoto, no abre PR y no hace merge sin autorización
  explícita del usuario (sección 4.5).
- **Cierre**: cuando un trabajo se da por cerrado, admiral lo anota en `specs/`. La rama no se reutiliza
  para otro trabajo.
- **Ramas heredadas**: las ramas anteriores a este flujo no se usan como base de trabajo nuevo sin
  decisión del usuario.

## 4.8 Sesiones

Una sesión de Pi es la conversación de cada rol. No es una fuente de verdad: lo importante vive en
`specs/` y en Git.

- **Una sesión de equipo por User Story** (o por trabajo que no sea historia), con su id como etiqueta.
  Cada rol tiene su propia conversación dentro de esa sesión.
- **Admiral deja en `specs/` todo lo que debe sobrevivir a la sesión**: análisis, veredicto, spec,
  tareas y su estado. Una sesión nueva empieza vacía y se reconstruye desde esos ficheros.
- **Resumen de contexto (compactación)**: se hace solo en los límites del trabajo, nunca en mitad de
  una asignación.
  - **Cuándo**: al cerrar una asignación, cuando admiral ya ha registrado el resultado en `specs/`, si
    el rol supera **300K tokens** de contexto (umbral provisional, sin medir). Admiral comprueba el
    tamaño con `pi/consumo.py resumen` o con `link_list`.
  - **Condiciones**: el worker está en reposo y no tiene ningún `ASK` ni `ASSIGN` sin respuesta.
  - **Quién**: admiral lo pide a un worker con `link_compact`. La compactación de admiral la hace el
    usuario con `/compact` en su sesión; admiral avisa cuando conviene.
  - **Instrucciones**: admiral pide conservar ids de asignación, commits, rutas con línea, decisiones
    y dudas abiertas.
  - **Después**: admiral pide al worker un resumen del estado en pocas líneas y lo contrasta con
    `specs/`. Si falta algo, se recupera de `specs/`, no de la memoria del rol.
  - **Red de seguridad**: Pi compacta solo al llegar a casi el 98 % del contexto, y puede hacerlo entre
    turnos de una tarea. Se deja activada, pero compactar en los límites hace que casi nunca ocurra.
  - El resumen no sustituye a `specs/`: lo que debe sobrevivir está guardado fuera de la conversación.
- **Quién decide y quién ejecuta**: el usuario decide cuándo cambiar de sesión. Admiral la
  ejecuta con `pi/team.sh session new <etiqueta>` (o `resume <etiqueta>`). Admiral no cambia de sesión
  por iniciativa propia.
- **Antes de cambiar**: admiral deja en `specs/` el estado de los trabajos abiertos, comprueba que los
  workers están en reposo y avisa al usuario de que su propia sesión se reiniciará.
- **Cierre**: al cerrar una User Story, el usuario decide la sesión siguiente. Las sesiones
  antiguas se conservan como historial.

## 4.9 Modelos y consumo

**Provisional.** El reparto de modelos es una hipótesis hasta que se mida (`specs/_equipo/consumo/RUBRICA.md`).

- **Configuración**: `pi/modelos.conf` fija el modelo y el razonamiento de cada rol. Se aplica al
  lanzar o relanzar el rol. Una prueba puntual se hace con `SOARPLUS_MODEL_<ROL>="<proveedor>/<modelo>:<razonamiento>"`
  al relanzar, sin editar el fichero.
- **Por tarea**: la asignación puede llevar un campo `model:` recomendado. El cambio de modelo dentro
  de una sesión (`/model`) lo hace una persona en esa terminal; admiral no puede hacerlo por el enlace.
- **Medición**: `pi/consumo.py` lee el consumo de las sesiones de Pi, por rol, modelo y asignación.
  Admiral registra el consumo de cada análisis y de cada tarea al cerrarlos, en
  `specs/_equipo/consumo/registro.csv`.
- **Comparación**: para cambiar de modelo en una fase, se repite el mismo trabajo con el nuevo modelo
  y se compara coste, errores y calidad con la rúbrica. El usuario decide con esos datos.
- **El coste no es la factura**: es el del catálogo de Pi. Con contextos grandes, la escritura de
  caché es la parte mayor del coste, y el tamaño del contexto pesa más que la elección de modelo.

## 5. Cambios sobre una especificación aprobada

Cualquier cambio sobre una `spec.md` o `tareas.md` aprobadas se hace con un CR en
`changes/CR-NNN.md`, con:

- motivo del cambio,
- versión anterior y versión propuesta,
- tareas afectadas y repos afectados,
- riesgos y dudas abiertas (si las hay),
- estado: propuesto, aprobado, rechazado.

**El usuario aprueba todos los CR.** Un CR aprobado crea una nueva versión de la spec. Las tareas
que apuntaban a la versión anterior quedan marcadas como **pendientes de revisión** y no entran en
el backlog hasta que se actualizan.

Un CR no es una implementación. Pasa por el mismo análisis y clarificación que cualquier otro
trabajo, y no se implementa hasta que el usuario lo apruebe.

En CI/CD, cada commit o build referencia el CR o la versión de spec que cubre (en el mensaje de
commit y en la descripción del build).

## 6. Espejo en ADO

- El usuario copia a ADO lo que está en `specs/`, usando los ficheros de `export-ado/`.
- Cada fichero de exportación lleva el id de ADO una vez existe, y se actualiza al sincronizar.
- Si ADO no está disponible, el trabajo continúa contra `specs/`. Al recuperar la conexión, se
  reconcilia usando la fecha de última sincronización de cada documento.
- Si en el futuro se automatiza, se hará con la skill `ado-work-items` y con aprobación previa.

## 7. Reglas transversales

- No se implementa sin tarea aprobada, aunque alguien lo pida en una sesión.
- No se hace push, PR, merge ni despliegue sin autorización explícita del usuario.
- No se afirma que ADO se ha actualizado si no se ha confirmado.
- El estado vive en `specs/` y en Git, no en la memoria de una conversación.
- Todo commit de implementación referencia el id de la tarea y la versión de spec.

## Anexo A. Tarea bien definida

Una tarea está lista para implementar cuando tiene:

- repo asignado,
- objetivo en una frase,
- criterios de aceptación verificables (un test, una comprobación o una lectura de logs),
- dependencias explícitas, incluidos los contratos entre repos,
- versión de spec de la que parte,
- comando o procedimiento de verificación,
- estado **aprobada** por el usuario.

## Pendiente de definir

- Formato exacto de `export-ado/` y de las cabeceras de los documentos.
- Detalle del registro de operaciones.
- Plantilla de `AGENTS.md` por repo (paso 4 del plan de implantación).
- Retirada de los protocolos actuales y de las referencias a Spec Kit (pasos 2 y 3).
