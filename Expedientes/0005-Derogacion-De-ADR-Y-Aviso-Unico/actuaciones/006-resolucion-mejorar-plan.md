| Campo | Valor |
|---|---|
| Tipo | resolucion |
| Fecha | 2026-12-11 |
| Autor | Presidente de mesa |
| Corrige | — |

# Resolución de la presidencia — Mesa 1506 (marco base §5.5)

Fecha: 2026-12-11. Insumos: `propuesta.md` (diseñador), `revision.md` (revisor, a ciegas) y `refutacion.md` (refutador, a ciegas).
Los dos dictaminaron **MEJORAR_PLAN**, con independencia, y coinciden en la arquitectura: dos hogares y una cita en cada
puerta, el estado `Superado por ADR-YY` con «derogar» como el acto, la enmienda declarada en la ADR nueva, los motivos
heredados repartidos en tres secciones y la versión 13.24 minor. Ninguna de las siete decisiones cae.

**Resultado: MEJORAR_PLAN.** La propuesta vuelve al diseñador con las correcciones de abajo (una vuelta). El texto
corregido va como **anexo** (`propuesta-anexo.md`): por cada cambio tocado, el bloque completo que lo reemplaza, con el
mismo formato «reemplazar / por» o «agregar después de la línea N» y los números de línea del archivo en `31dcdc3`.

## 1. Decisiones de la presidencia sobre lo que la mesa dejó abierto

**R-1. El aviso lleva vencimiento (H-R-2, O-10).** Rige el literal del PO, que es la fuente de mayor rango: lo que nace
de agentes va «con aviso … y su vencimiento, así lo ves antes de que rija» (`po-literal.md`:65). Por lo tanto:

- El bloque del aviso suma el renglón `VENCE: {{fecha}}`. El plazo lo fija la carta o la delegación vigente; si no lo
  fija, el que use el destino para sus preguntas con fecha; si no hay ninguno, el texto da un default y dice que es un
  default.
- **Al vencer sin respuesta, decide la reversibilidad, no la ADR vieja** (como `Knowledge-Excepcion-A-Un-Conocimiento.md`
  §4): si el cambio es reversible y sin efecto externo, rige la nueva y se asienta «confirmada por vencimiento»; si no es
  reversible o tiene efecto externo, sigue esperando **por esa causa** (que es una detención por sí misma, `Mesa-Rules.md`
  §7), nunca porque la ADR anterior lo impida. Mientras tanto avanza como provisorio, sin pasos irreversibles.
- Esto vale igual para las filas 2 y 4. Decir qué prevalece entre esta tabla y `Root-Rules.md` §14.5.

**R-2. El corte entre las filas 3 y 4 (H-R-2, O-2).** La autoría de la ADR vieja **deja de ser el criterio**:

- Fila 3: requisito de agente o de mesa que no cae en una causa de detención ya declarada (`Master-Prompt.md` §8.1,
  `Mesa-Rules.md` §7). Rige la delegación, **con aviso y vencimiento** (R-1): no es una pregunta y no bloquea, y nada
  rige hasta que el humano lo ve o vence el plazo.
- Fila 4: sólo cuando hay un disparador nombrable de esa lista, y el aviso lo cita. La espera es por el disparador.
- La frase «decisión que el Product Owner tomó en persona» sale. «No consta» deja de importar para elegir la fila. Si la
  ADR vieja cita un literal del PO, el aviso lo transcribe en `QUIÉN LA TOMÓ`, para que el PO vea que deroga una decisión
  propia.
- `Master-Prompt.md`:1025-1029 (C-MP-03) y `Mesa-Rules.md`:570-574 (C-MR-02) se alinean con la tabla en el mismo cambio.
- **Diferencia con el conocimiento:** con el vencimiento, la decisión consecuente de la fila 3 queda `Aceptado` al
  confirmarse o al vencer, no en el acto (`Knowledge-Logica-De-Decision.md`:151 y 153). Se declara en la nota de
  coherencia §5 y se suma a la dependencia D-A, con el texto exacto para la fuente. La copia no se edita.

**R-3. Ejecutor y momento únicos de la transición (H-R-3, O-4).**

- **Ejecutor:** el orquestador. El subagente 05 devuelve siempre la ADR nueva en `Propuesto` y no toca la vieja.
- **Momento:** en la misma unidad en que se asienta la confirmación o el vencimiento, con las dos puntas y el índice
  juntos (D-6).
- **La fusión vale como confirmación sólo en la fila 2, y sólo si fusiona el mismo Product Owner que pidió.** En ese caso,
  la entrega ya lleva la transición aplicada y marcada provisoria (sin depender de una unidad siguiente). En las otras
  filas, la fusión no confirma nada.
- Se cita de dónde sale la fusión delegada (`Mesa-Rules.md` §7, disparador 9) o se quita la mención.

**R-4. El tercer tratamiento del motivo heredado (O-3).** `descartado por quien decide`, con el literal citado. No se
puede usar por delegación ni por vencimiento: ahí siguen sólo `condición` y `ya no aplica` (con el hecho que cambió). El
criterio interpretativo se reescribe con los tres.

**R-5. La detección por objeto (O-1, H-R-8).** Antes de aplicar un requisito, el orquestador lee el índice completo de
ADR `Aceptado` del ámbito (una línea por ADR) y abre la Decisión de las que tocan el mismo objeto (componente, contrato,
dato o política). Deja asentado `Leídas: n de N` (n = las que abrió; N = el total de `Aceptado`), también cuando el
resultado es negativo. Definir el ámbito: la unidad de entrega y el nivel producto. Las cuatro búsquedas de §3.7 quedan
para la tabla de relación de la ADR nueva, ya escrita.

**R-6. Corte de alcance sin fecha (H-R-7).** Una ADR está alcanzada por §3.7 si lleva el renglón `Origen del requisito`,
que es obligatorio para toda ADR emitida bajo 13.24 o posterior. Un destino de 13.23 adopta con el primer acto que
escribe una ADR bajo 13.24. Los criterios enumerables se acotan con ese renglón, y el interpretativo «ninguna `Aceptado`
contradice a otra» dice si vale para todo el registro o sólo para lo alcanzado (H-R-10).

## 2. Correcciones aceptadas como las propusieron revisor y refutador

| Id | Corrección |
|---|---|
| H-R-1 | Alinear `Rules-Arquitectura-Tecnica.md`:139 (§3.4) y :489 (Trazabilidad del prompt del 05) con los cuatro orígenes. Decir qué cuenta como motivación para cada uno |
| H-R-4 / O-7 | El calificador se escribe en forma de lista (`Aceptado, enmendado por ADR-05, ADR-09`) y se valida por prefijo. Cuando cae la ADR que enmendó, la sucesora declara, por cada enmienda, si la retoma o la revierte, y el calificador se actualiza con su fila de control de cambios. Es una tercera edición permitida, y se dice. El criterio de enmienda vs. derogación se vuelve operativo. Una extensión o una excepción explicada son **enmienda**, con marca |
| H-R-5 | Criterio y anti-patrón de motivos heredados con el mismo alcance que la regla: derogación **y** enmienda |
| H-R-6 / O-9c | Las filas de la tabla de relación van sólo para `deroga` y `enmienda`. Las candidatas `sin cambio` se listan por identificador en el renglón `Búsqueda`. Se corrige la frase «sin filas», y el enumerable declara que comprueba la forma, no la completitud |
| H-R-9 / O-5 | **El caso de origen se cuenta como fue (E1, verificado por la presidencia en el índice del destino: «ADR-42 … Propuesta»):** una ADR nueva, propuesta y ya implementada en una rama, contradecía a una ADR vigente sin nombrarla. Se corrige en los cuatro lugares; sin «dos `Aceptado`» |
| O-6 | Una oración en `Master-Prompt.md` §8.1: mientras la fila del aviso esté abierta en `Decisiones-Pendientes.md`, lo provisorio no es deriva mayor. Si al final rige la anterior, se revierte y deja de estar amparado |
| O-8 | H-9 deja de ser pregunta: el veredicto es «no alcanzado por los orquestadores», y se ofrece el párrafo que un destino con norma propia puede citar desde su convención de cambios (`Root-Rules.md` §14.7) |
| O-9a,b,d,e | Sale el anti-patrón «ADR vigente usada como veto» y su pregunta guía (la conducta vive en `Master-Prompt.md` §8.1). Sale C-RE-03 si la reanudación ya lo hereda por cita. Se corrigen los descalces |
| H-R-10 | Los cuatro P3: el «marcado provisorio» dice dónde se marca; C-RE-03 resuelto por O-9b; el recuento de bloques en la cabecera; la tensión con T1 (`Master-Prompt.md`:1711-1713) por R-3 |
| Fila 1 (refutador) | «o lo que decidía» pasa a «o declara conocer la decisión anterior» |

## 3. Lo que no cambia

- **Vocabulario (A):** el estado sigue siendo `Superado por ADR-YY`. El verbo del PO es «derogar» (`po-literal.md`:54), y
  la propuesta lo usa para el acto. «Derogada por ADR-NN» fue la redacción de la secretaria, aprobada en bloque. No se le
  pregunta al PO: el informe de la F3 dice qué se eligió y qué costaría la otra opción (14.0, con migración).
- La versión 13.24 minor, condicionada a R-6.
- Lo que no verificó nadie: si las búsquedas y la lectura por objeto encuentran las cinco ADR del caso de origen, y qué
  hace el sensado de deriva en la ventana provisoria. **Las dos van a la F3 como casos de ensayo.** El primero se corre en
  sólo lectura sobre el registro del destino, y el resultado viaja anonimizado.

## 4. Registro de la convocatoria (marco base §5.1c, apartamiento declarado)

- **Panel reducido por presupuesto:** un diseñador (auditor), un revisor (verificación e implementador ingenuo) y un
  refutador (abogado del diablo). Los chequeos mecánicos y la verificación por guion de los 20 reemplazos y las 25 anclas
  los corrió la presidencia (E1).
- **Sin jurado de cinco ni voto de convocatoria:** la presidencia resolvió con los dos dictámenes independientes. Es un
  apartamiento del marco base, declarado acá.
- **Aporte:** revisor 10 hallazgos (2 P1); refutador 10 objeciones (3 P1). Coincidieron en 7 de los 10 temas sin verse.

Sigue: anexo con el texto corregido · diseñador · Cierra con: actuación 007
