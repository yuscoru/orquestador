<!--
  PLANTILLA de AGENTS.md por repositorio (paso 4 del plan de implantación).
  Fuente única: /root/soarplus-dev-orchestration/pi/repo-agents/<repo>/AGENTS.md
  El arranque copia la versión vigente al repositorio. No se edita en el repositorio.
  Cada dato lleva una etiqueta: [verificado: <evidencia>] o [por confirmar].
  Si un dato no está verificado, no se da por cierto.
-->

# AGENTS.md — `<nombre del repo>`

Versión: `<n>` · Fecha: `<AAAA-MM-DD>` · Commit de referencia: `<sha>` · Redactado por: admiral, con datos de `<worker>`

## 1. Propósito y alcance

- Qué es este repositorio y qué no es (una frase cada cosa).
- Quién lo consume (otros repos, servicios, usuarios).
- Ramas de trabajo habituales y rama base.

## 2. Autoridad

Cuando dos fuentes se contradicen, gana la de arriba:

1. Reglas de seguridad y de coordinación del equipo (`pi/team.md` en la orquestación).
2. Este `AGENTS.md`.
3. Documentación del repositorio (`docs/`, `README.md`).
4. Especificaciones de la feature en `specs/` de la orquestación (son las que mandan sobre el trabajo concreto, nunca sobre estas reglas).

## 3. Arquitectura

- Mapa de componentes: directorios principales y para qué sirve cada uno.
- Flujo de una petición o de un proceso típico, de punta a punta.
- Contratos que este repositorio **provee** (endpoints, eventos, ficheros, esquemas) y que **consume**
  (de qué repos depende). Para cada contrato: dónde está definido.
- Persistencia: qué almacena, dónde, y si es compartida (por ejemplo, la base de datos de DEV).

## 4. Stack

- Lenguaje, runtime y versiones.
- Frameworks y librerías clave, con su versión y su papel.
- Gestor de dependencias y ficheros de bloqueo.

## 5. Comandos verificados

Cada comando se ha ejecutado en el repo o se ha leído de un fichero de configuración indicado.

| Acción | Comando | Verificado |
|---|---|---|
| Instalar dependencias | `<comando>` | `[verificado: ...]` |
| Ejecutar en local | `<comando>` | `[verificado: ...]` |
| Tests unitarios | `<comando>` | `[verificado: ...]` |
| Tests que requieren red o servicios | `<comando>` | `[verificado: ...]` |
| Lint / formato | `<comando>` | `[verificado: ...]` |
| Build | `<comando>` | `[verificado: ...]` |

Qué no se debe ejecutar sin autorización (escrituras, despliegues, evaluaciones, cambios en bases
compartidas): `<lista>`.

## 6. Convenciones de código

- Estilo, nombres, estructura de ficheros y de módulos.
- Patrones que el repositorio usa de forma consistente, con un ejemplo de fichero.
- Patrones que se evitan y por qué.

## 7. Buenas prácticas

- Cómo se escriben y se organizan los tests.
- Cómo se documenta un cambio (README del componente, docstrings, comentarios de contrato).
- Cómo se gestionan errores, logs y configuración.

## 8. Trampas conocidas

Cosas que han costado tiempo en este repo. Cada una con su síntoma y su solución.

- `<síntoma>` → `<causa>` → `<cómo evitarlo>` `[verificado: ...]`

## 9. Seguridad y secretos

- Qué ficheros contienen secretos y no se leen (`.env`, credenciales).
- Qué no se debe volcar nunca (URLs de remotos con credenciales, claves de API, tokens).
- Qué secretos llegan en tiempo de ejecución y cómo (no en el repositorio).

## 10. Forma de trabajar en una tarea

1. La asignación indica la rama, la tarea, la versión de spec y los criterios de aceptación.
2. Antes de implementar, comprobar que la tarea está aprobada y que la versión de spec es la vigente
   (`protocols/flujo-equipo.md`, sección 4.4). Si no, `BLOCKED`.
3. Implementar solo lo que la tarea pide.
4. Ejecutar la verificación indicada y registrar el resultado tal cual.
5. Commit con el id de la tarea y la versión de spec en el mensaje.
6. Reportar con `DONE`: qué se hizo, qué se verificó, qué no, y el hash del commit.

Push, PR, merge y despliegue no se hacen sin autorización explícita.

## 11. Criterio de terminado

Una tarea de este repositorio está terminada cuando cumple lo que define
`protocols/flujo-equipo.md`, sección 4.6. Aquí se añaden solo los puntos específicos del repo:

- `<comprobación específica, por ejemplo: regenerar el OpenAPI, actualizar el README del agente>`

## 12. Documentación de referencia

- `<ruta>`: `<para qué se consulta>`.
- Antes de programar en `<tecnología concreta>`, leer `<ruta>` si el repositorio lo exige.
