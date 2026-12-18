# ASSIGN 696-agentics-341 — Documentación del código: docstrings y comentarios en agents/system-agent/sre_quality/ y tools_sre_quality.py

mode: IMPLEMENT (solo documentación; CERO cambios de comportamiento)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (HEAD ee8ecae, local)
delivery: {update_ado: false, commit: true (un commit por bloque), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED

## Objetivo

Que cada .py del paquete esté documentado de forma que alguien sin contexto entienda qué hace, por qué y cómo se
usa. Alcance: `agents/system-agent/sre_quality/**/*.py` (36 ficheros con tools_sre_quality.py, ~4.700 líneas) y, si
cambia, el bloque del comando en agent.py (solo comentarios).

## Estado de partida (verificado)

- 36 ficheros. Todos tienen docstring de módulo.
- 166 funciones/clases públicas; 60 sin docstring.
- Idioma mixto: parte en español, parte en inglés. Se unifica en ESPAÑOL (idioma del equipo y del resto del repo).

## Estándar a aplicar

1. **Docstring de módulo** (PEP 257): primera línea que resume; párrafo con: qué responsabilidad tiene el módulo,
   qué fase del proceso cubre (contrato, configuración, extracción, evaluación, observabilidad, persistencia,
   orquestación, adaptador de comando), qué dependencias principales usa y qué NO hace. Si el módulo es parte de un
   paquete con fases: nombra el fichero hermano que hace lo siguiente en el flujo.
2. **Funciones y métodos públicos**: docstring en estilo Google (PEP 257 + secciones `Args:`, `Returns:`, `Raises:`
   cuando aplique). Describe el contrato: qué recibe, qué devuelve, qué excepciones lanza y qué efectos tiene
   (I/O, Mongo, reloj, variables de entorno). Sin repetir el nombre de la función como primera frase.
3. **Clases**: docstring con propósito, invariantes y cómo se construye (dependencias inyectadas).
4. **Funciones privadas** (`_nombre`): docstring SOLO si la lógica no es obvia. Comentario de una línea en el punto
   donde hace falta el "por qué".
5. **Comentarios en código**: explican el PORQUÉ (regla de negocio, restricción, decisión, referencia a FR/CR/ISS
   cuando exista). Nunca paráfrasis del código. Quita comentarios obsoletos o históricos ("absorbido de...", "S6b", "T054",
   "antes..."): describe el estado actual, no la historia.
6. **Sin lenguaje de proceso en el código**: nada de "S10.5", "envelope", "asignación", nombres de worker ni fechas de
   commit en los docstrings. La historia va en git y en specs/.
7. Si un docstring necesita mencionar un dato sensible (credenciales, ruta de secreto), NO lo escribas: describe la
   fuente sin el valor.

## Reglas (no negociables)

- SOLO docstrings y comentarios. Ninguna línea de código, import, nombre, valor, orden de definiciones ni formato
  de cadenas de datos cambia (ni las que contienen JSON/prompts: los textos de política NO se tocan, y su SHA256 debe
  seguir igual).
- Verificación obligatoria: compara el AST de cada fichero antes y después eliminando SOLO los nodos docstring
  (ast.get_docstring / primer Expr con Constant str). Debe ser IDÉNTICO. Ese es el criterio de "sin cambio de código".
  Documenta el resultado por fichero.
- Verificación de textos de política: SHA256 de OUTPUT_POLICY, SEGMENTATION_POLICY, VALIDATION_POLICY, RELIABILITY_POLICY,
  QUALITY_REVIEW_POLICY igual que antes (93ef8d235fe9, c623640998b9, 5c5a847baf93, 6418dc41a3a4, 3ea140b56598).
- Tests: `python -m pytest agents/system-agent/tests -q` con /tmp/sre-system-dev-venv: 350 passed / 3 fallos previos.
- Snapshot completo (si existe /tmp/snapshot_full_v2.py): diff -r = 0.
- Un commit por bloque. Bloques sugeridos: (1) contrato, configuración, tracking, observabilidad, redacción, veredictos,
  persistencia; (2) extracción; (3) evaluación; (4) orquestación y adaptador de comando.

## Fuera de alcance

- Cambiar código, nombres, firmas, imports, lógica o textos de datos.
- Reducir líneas (S11). Renombrar módulos.
- targets.json y ficheros fuera de sre_quality/ y tools_sre_quality.py.
- Reinicios, modelos, jueces, DB, .env, secretos. Push, PR, ADO, deploy.

## Entregable (DONE o BLOCKED)

- Por bloque: hash del commit, ficheros tocados, número de docstrings añadidos/reescritos, comentarios eliminados
  (historia) y verificación AST (IDÉNTICO por fichero).
- SHA256 de las 5 políticas tras el cambio.
- Resultado de pytest y, si aplica, del snapshot.
- Lista de funciones públicas que aún no tienen docstring (debe ser 0) y de comentarios dudosos que requieran
  decisión del usuario.
