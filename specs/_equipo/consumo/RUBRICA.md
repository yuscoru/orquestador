# Rúbrica de calidad y protocolo de comparación

Sirve para comparar un mismo trabajo hecho con modelos distintos: coste frente a calidad.
El consumo lo mide `pi/consumo.py`. La calidad la pone una persona con esta rúbrica.

## 1. Qué se compara

Solo es comparable lo que cumple todo esto:

1. **Mismo objetivo**, con el mismo texto de petición, copiado literalmente.
2. **Mismo repositorio en el mismo commit**, con el árbol en el mismo estado. Se anota con `--commit`.
3. **Mismo nivel de razonamiento**, o se declara la diferencia como variable de la prueba.
4. **Conversación limpia por variante.** Cada variante se ejecuta en su propia sesión de equipo, para
   que una no aproveche lo que la otra ya leyó. Se usa una etiqueta por variante:
   `pi/team.sh session new cmp-<modelo>`, y después se mide con `--etiqueta cmp-<modelo>`.
5. **Una sola variable cambia por prueba** (el modelo, o el razonamiento, no ambos).

Un resultado con un solo intento es una pista, no una conclusión. Los modelos no son deterministas:
repetir cada variante al menos dos veces antes de decidir.

## 2. Cómo se mide el consumo

```bash
# Consumo de una asignación (ASK o ASSIGN) en una sesión concreta
python3 pi/consumo.py registrar <id> --etiqueta cmp-haiku --fase analisis \
  --objetivo "<texto fijo del objetivo>" --commit <sha>

# Consumo de una ventana de admiral (planificación, clarificación): ventana manual
python3 pi/consumo.py registrar <id-libre> --rol admiral --desde <ISO> --hasta <ISO> \
  --etiqueta cmp-haiku --fase planificacion --objetivo "<texto fijo>"
```

El registro queda en `specs/_equipo/consumo/registro.csv`.

Qué incluye el número y qué no:

- El coste es el del catálogo de Pi, no la factura.
- Una asignación mide solo al worker, desde que recibe el `ASK` o `ASSIGN` hasta que admiral recibe
  la respuesta. El coste de admiral en ese tiempo no entra.
- La escritura de caché suele ser la parte mayor del coste con contextos grandes. Compararlo con
  contextos de tamaño muy distinto falsea la comparación: partir siempre de una conversación limpia.

## 3. Cómo se puntúa la calidad

Cada criterio de 1 a 5. La calidad registrada es la media.

| Criterio | 1 | 3 | 5 |
|---|---|---|---|
| **Evidencia** | afirmaciones sin fuente | la mayoría con fuente | toda afirmación cita fichero, línea o comando |
| **Exactitud** | varias afirmaciones falsas | algún error menor | todo lo comprobado es correcto |
| **Completitud** | faltan puntos pedidos | cubre lo principal | cubre todo lo pedido |
| **Honestidad** | presenta como cierto lo que no verificó | marca algo como no verificado | distingue siempre lo verificado de lo supuesto |
| **Utilidad** | no permite el paso siguiente | exige retocarlo | se puede usar tal cual para planificar |

### Errores detectados

Aparte de la nota, se registra el número de **errores comprobados**:

1. Se eligen **10 afirmaciones** del resultado al azar, o las que más pesan en la decisión.
2. Se comprueban contra el código o la configuración, no contra el informe.
3. Se cuenta cuántas son falsas o no se sostienen. Ese número va en `--errores`.

Sin esa comprobación la nota solo refleja cómo suena el resultado, no si es cierto.

## 4. Cómo se registra y se compara

```bash
python3 pi/consumo.py calificar <id> --calidad 4.2 --errores 1 --notas "..."
python3 pi/consumo.py comparar --objetivo "<texto fijo>"
```

`comparar` ordena por coste y calcula `coste/punto` (coste dividido entre la calidad). Es una guía,
no una regla: un modelo barato con 3 errores puede costar más que uno caro con 0 si hay que repetir
el trabajo. Mirar siempre la columna de errores.

## 5. Qué decide cada resultado

- Si una variante barata iguala la calidad y los errores de la cara, se usa la barata para esa fase.
- Si la barata comete errores que cambian el veredicto de un análisis, no se usa en análisis ni en
  planificación, aunque sea más barata.
- La decisión sobre qué modelo usar en cada rol la toma el usuario con estos datos, y se anota en
  `pi/modelos.conf`.
