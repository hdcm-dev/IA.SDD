| Campo | Valor |
|---|---|
| Tipo | informe |
| Fecha | 2026-12-11 |
| Autor | Presidente de mesa |
| Corrige | — |

# Ensayo de los casos F3-7 y F3-8

Los dos casos de la actuación 007 §4 se corrieron sobre 13.24 (`main` `9342b39`). **Los dos fallan donde la actuación 008 lo
había previsto**, y cada uno vuelve a la mesa como dependencia.

## 1. F3-7 · La detección sobre el registro del caso de origen: falla

**Entrada.** El requisito del Product Owner tal como lo pidió, sin nombrar ningún ADR: que el usuario raíz edite desde el
panel la configuración de un servicio externo (proveedor, endpoint y modelos), y que rija sin reiniciar. El registro de ADR
del destino de origen, en su versión previa a la corrección, leído sin escribir nada. Es un solo archivo con 38 ADR
desarrollados y una tabla resumen de 31 filas. El destino se generó antes de 13.24, así que el ensayo mide el método y no la
conformidad del destino.

**Paso 1, lectura por objeto.** Lo corrió un agente sin contexto, con el párrafo de `Master-Prompt.md` §8.1 y el registro, en
dos fases: primero la regla al pie de la letra, sólo con la tabla resumen, y después un recorrido de todos los encabezados.
Su informe queda fuera del repositorio porque cita el registro, que es privado. **Paso 2, las cuatro búsquedas.** Las corrió
`ev-04` (salida en `ev-05`), con la ADR nueva tal como la emitió el destino en su corrección.

| ADR | En la tabla resumen | Fase A (la regla) | Fase B (todo el registro) | Búsquedas | Qué le hizo la corrección |
|---|---|---|---|---|---|
| 33 | no | no | contradice | sólo como entrada de la 1 | deroga |
| 32 | no | no | obliga a ajustar | — | enmienda |
| 29 | no | no | obliga a ajustar | — | enmienda |
| 36 | no | no | ajuste menor | — | enmienda |
| 08 | sí | no la abrió | no la toca | ninguna | enmienda |

- **Fase A:** `Leídas: 4 de 28`, sin derogaciones ni enmiendas. Ninguna de las cinco.
- **N no coincide.** La tabla da 28 `Aceptado`; los cuerpos, 36. Faltan 8 filas, entre ellas cuatro de las cinco. Además, N
  depende de cómo se lea el estado: 6 si se toma la palabra literal, 13 con «reemitido», 27 o 28 según cuente o no una
  aceptación «como especificación».
- **Búsqueda 1:** con la 33 sola no trae nada; nadie la cita y ella no cita a nadie. Con las cuatro de la fase B trae seis
  candidatas por la 29, ninguna de las cinco.
- **Búsquedas 2, 3 y 4: sin insumo.** Ni la nueva ni la derogada citan CU, RN, NFR o NB. La arquitectura no tiene la fila
  «ADRs que lo gobiernan», y el índice no tiene la columna `Categoría`. Son piezas de la forma vigente que un destino
  anterior no trae, y §3.7 no dice qué asienta el renglón `Búsqueda` cuando una búsqueda no puede correr.
- **La 08 no la encuentra nada.** Aparece sólo con el contenido de la decisión nueva, que guarda una clave del proveedor y la
  cifra con la llave de la 08. Su línea en el índice nombra otro tipo de proveedor.

**Por qué falla.** Cuatro de las cinco aparecen sólo leyendo el registro entero, y la quinta no aparece. Al índice le
faltaron tres datos: las filas de 8 ADR `Aceptado`, una columna con el objeto que fija cada ADR (componente, contrato, dato o
política) y una forma única de escribir el estado. A las búsquedas les faltó una que mire lo que la decisión nueva guarda,
cifra o expone, y la regla de qué asentar cuando una no tiene insumo. **R-5 vuelve a la mesa como dependencia D-B.**

Una salvedad sobre el insumo: el párrafo que recibió el agente terminaba en «Si algún ADR leído decide lo contrario:», sin la
lista que sigue. Esa lista dice qué hacer después de detectar, así que no cambia lo medido.

## 2. F3-8 · La ventana provisoria frente a la deriva: falla en el momento A

Se corrió como ensayo de escritorio sobre el texto normativo (`ev-06`), no sobre un destino de ensayo. Es un apartamiento del
caso, que se declara: la condición de falla («el sensado no tiene cómo saber que hay un aviso abierto») se decide leyendo qué
insumos tiene el sensado.

| Momento | Resultado | Por qué |
|---|---|---|
| A, aviso abierto | **falla** | `Deriva-Rules.md` no menciona `Decisiones-Pendientes.md`, el aviso ni lo provisorio. Su §3 clasifica como deriva mayor todo lo que contradice un ADR `Aceptado`, y la matriz de §2.3 no tiene un estado para lo amparado. `Master-Prompt.md` §8.1 ampara lo provisorio y cita §10, pero §10 tampoco menciona el aviso, y su auditor arranca sin contexto |
| B, vence sin respuesta | pasa en el texto, con un hueco | La transición es del orquestador, una vez y en la misma unidad. La corrida siguiente sale limpia por el texto del umbral, porque el anterior ya no es `Aceptado`. Pero ninguna regla retira o reapunta la fila de la matriz que verificaba al anterior, así que queda colgada |
| B′, rige el anterior | pasa | Sin amparo, el sensado lo reporta como deriva mayor antes de revertir. Es su conducta de siempre |
| Variante con efecto externo | pasa en el texto | Cuarta fila: la espera es por el disparador, y al vencer nunca porque el ADR anterior lo impida |

**Qué tendría que leer `Deriva-Rules.md` §3,** que hoy no se toca:
- las filas abiertas del aviso en `Decisiones-Pendientes.md`, con el par de ADR y el vencimiento;
- un estado de la matriz para el cambio declarado que espera, con su vencimiento;
- en la dimensión «decisión de arquitectura», que eso no es deriva mayor mientras la fila esté abierta;
- después de la transición, que la fila del anterior pase al observable del nuevo.

El despacho del auditor de `Master-Prompt.md` §10 tiene que llevar los avisos abiertos. **Vuelve a la mesa como dependencia
D-C**, sobre `Deriva-Rules.md` §2.3, §3 y §4, y `Master-Prompt.md` §10.

## 3. Lo que se le informa al Product Owner

- El resultado de los dos casos, y que la regla de 13.24 sigue rigiendo: lo que falla es cómo se detecta y cómo se sensa, no
  la cadena que él fijó.
- **El vocabulario.** El estado sigue siendo `Superado por ADR-YY`, y «derogar» es el nombre del acto. Cambiar la marca a
  «Derogada por ADR-NN» sería 14.0: rompe la validación por prefijo y obliga a migrar el estado de todas las ADR ya superadas
  en cada destino.
- **El plazo por defecto del aviso:** siete días corridos, que el texto declara como default sin caso medido detrás.
- Al destino de origen se le avisa que su tabla resumen no lista 8 ADR aceptados, cosa que también sigue igual después de su
  corrección.

## 4. Dependencias abiertas

| Id | Sobre | Qué falta |
|---|---|---|
| D-A | La fuente externa del conocimiento | El texto de la actuación 007 §3.3 |
| D-B | `Master-Prompt.md` §8.1 y `Rules-Arquitectura-Tecnica.md` §3.7 | Antes de contar N, cotejar las filas del índice con los ADR desarrollados. Agregar la columna del objeto y una forma única para el estado. Sumar una búsqueda por lo que la decisión nueva guarda, cifra o expone. Decir qué asienta el renglón `Búsqueda` cuando una búsqueda no tiene insumo |
| D-C | `Deriva-Rules.md` §2.3, §3 y §4, y `Master-Prompt.md` §10 | Lo de la §2 de este informe |

Sigue: mesa sobre las dependencias D-B y D-C · presidente de mesa, con la fecha que asigne la gestión · Cierra con: una resolución que las aplica o las descarta
