| Campo | Valor |
|---|---|
| Tipo | informe |
| Fecha | 2026-12-11 |
| Autor | Diseñador de la mesa (auditor) |
| Corrige | — |

# Anexo a la propuesta — Mesa 1506, vuelta de correcciones

Diseñador de la mesa. Responde a `resolucion.md` (R-1 a R-6 y su §2). Base: `IA.SDD` `main` `31dcdc3`. Fecha: 2026-12-11.
No edita `propuesta.md`: cada bloque de acá **sustituye** al cambio del mismo identificador, es **nuevo** o lo **quita**.

- Los cambios de la propuesta que este anexo no nombra quedan como estaban: C-RA-01, C-RA-04, C-RA-05, C-RA-07, C-RA-09, C-RA-11, C-MP-01, C-MP-02, C-MP-07, C-MP-10, C-RR-01 a C-RR-04, C-MR-01, C-RE-01, C-CC-01 y C-CC-02.
- Los números de línea son del archivo en `31dcdc3`, antes de aplicar nada. Los bloques «reemplazar» se extrajeron del clon por número de línea, con una subcadena esperada.
- Recuento de este anexo: 9 bloques «reemplazar» literales y 14 anclas de inserción. La cabecera de la propuesta decía 21 y 22; el guion de la presidencia contó menos porque la fecha de `Catalogo-De-Criterios.md`:7 y el ancla del `CHANGELOG.md` no tienen la forma de un cambio `C-xx-nn`. No cambia ningún texto.
- Género de «ADR»: femenino en `Rules-Arquitectura-Tecnica.md`, masculino en los demás, como en la propuesta.

---

## 1. Cambios, por archivo

### 4.1 `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` (4.6 → 4.7)

**C-RA-02 · §3.3, líneas 132-133. Reemplazar** (sustituye a C-RA-02 de la propuesta):

````markdown
3. Cada ADR es inmutable una vez aceptada. Si la decisión cambia, se crea una nueva `ADR-YY` con estado `Aceptado` y la anterior pasa a estado `Superado por ADR-YY` sin reescribirse.
4. Queda prohibido editar el cuerpo de una ADR aceptada para reflejar nuevas decisiones.
````

por:

````markdown
3. Cada ADR es inmutable una vez aceptada. Si la decisión cambia, se crea una nueva `ADR-YY` que **deroga** a la anterior: la nueva la nombra, y la anterior pasa a estado `Superado por ADR-YY` sin reescribirse ni borrarse. Si cambia sólo una parte, la nueva la **enmienda**, y la anterior sigue `Aceptado` con el calificador `enmendado por ADR-YY`. El procedimiento vive en §3.7.
4. Queda prohibido editar el cuerpo de una ADR aceptada para reflejar nuevas decisiones. En ella sólo se edita el estado, y cada edición lleva su fila de control de cambios. Son tres: el paso a `Superado por ADR-YY`, el alta del calificador `enmendado por ADR-YY`, y la actualización de ese calificador cuando cae la ADR que la enmendó (§3.7).
````

**C-RA-16 · §3.4, línea 139. Reemplazar** (nuevo; cumple H-R-1):

````markdown
- Upstream: cada ADR referencia explícitamente las NB, CU, RN o NFR que la motivan. No puede existir ADR huérfana de motivación.
````

por:

````markdown
- Upstream: cada ADR declara su motivación en el renglón `Origen del requisito` (§4.3 punto 1). Si nace de la cadena upstream, la motivación son las NB, CU, RN o NFR que cita. Si nace de un pedido del Product Owner, es su literal asentado: la fila de alcance, la orden foliada o el testimonio. Si nace de una mesa, es su registro o el folio de su resolución. Si nace del hallazgo de un agente, es el hallazgo con su evidencia verificable (D9). En los tres últimos casos la ADR cita además las NB, CU, RN o NFR que toca, si existen; no se inventa una para cumplir. No puede existir ADR huérfana de motivación.
````

**C-RA-03 · §3.7 nueva. Agregar después de la línea 154** (sustituye a C-RA-03 de la propuesta), con una línea en blanco antes y dejando después el separador `---` de la línea 156:

````markdown
### 3.7 Derogación y enmienda de una ADR

**Una ADR anterior no veta una decisión posterior, y una decisión posterior no la contradice en silencio.** El registro de ADR es el historial del diseño: muestra qué se decidió, quién lo decidió, por qué, y qué decisión lo reemplazó después. Hay dos formas de romperlo, y son simétricas. Una es tratar una ADR vigente como un veto: rechazar o frenar un requisito nuevo porque una decisión vieja dice lo contrario. La otra es cumplir el requisito sin nombrarla, y entonces nadie puede decir cuál rige. Medido en un destino: una ADR nueva, todavía `Propuesto` y ya implementada en una rama, contradecía a una ADR vigente sin nombrarla. La vigente asentaba un veto de seguridad de una mesa anterior. Hubo que retirar la nueva y emitir otra, que derogó a la del veto y enmendó cuatro más.

**La cadena.** Requisito → propuesta → ADR nueva → derogación de la anterior.

| Paso | Qué es | Quién |
| --- | --- | --- |
| 1. Requisito | Lo que hay que cumplir. Nace de la cadena upstream (un CU, una RN, un NFR), de un pedido del Product Owner, del hallazgo de un agente o de la resolución de una mesa. Los cuatro orígenes abren la cadena por igual | Cualquiera de los cuatro |
| 2. Propuesta | Cómo se cumple. Quien la arma lee las ADR vigentes que toca **y el motivo que tuvo cada una** | El subagente de esta categoría, o la mesa |
| 3. ADR nueva | Se escribe con su relación con las ADR anteriores y con los motivos heredados (§4.3, §4.6). **Nace siempre `Propuesto`**, y quien la escribe no toca a la anterior | El subagente de esta categoría |
| 4. Confirmación | El aviso de derogación de `Master-Prompt.md` §8.1 sale **una vez**, con su vencimiento. Esa sección dice quién confirma según el origen del requisito y qué rige al vencer | El orquestador |
| 5. Derogación | En la misma unidad en que se asienta la confirmación o el vencimiento: la nueva pasa a `Aceptado`, la derogada a `Superado por ADR-YY`, cada enmendada suma el calificador, y el índice refleja los tres cambios | El orquestador, y nadie más |

**Alcance.** Una ADR está alcanzada por esta sección si lleva el renglón `Origen del requisito` (§4.3 punto 1), que es obligatorio en toda ADR emitida bajo la versión del framework que trae esta sección, o una posterior. Un destino generado antes la adopta con el primer acto que escribe una ADR con ese renglón. Las ADR sin el renglón se leen con la forma anterior y no cuentan como incumplimiento. Una ADR que no deroga ni enmienda nada sigue su ciclo de siempre: de esta sección le alcanzan el renglón, las búsquedas y la tabla de relación.

**Los dos verbos.** *Derogar* es dejar sin vigencia la decisión entera de una ADR. Su marca en la derogada es el estado `Superado por ADR-YY`, que no cambia de nombre. *Enmendar* es cambiar una parte de una ADR que sigue rigiendo en el resto. Su marca es el calificador `enmendado por ADR-YY` sobre `Aceptado`. Si la enmiendan varias, el calificador las lista: `Aceptado, enmendado por ADR-00005, ADR-00009`. El estado se valida por su prefijo `Aceptado`. El texto de la enmienda —«donde decía X, rige Y»— vive en la ADR nueva, nunca en el cuerpo de la enmendada. `Conocimiento/Knowledge-Logica-De-Decision.md` §3.2 nombra los mismos actos desde la decisión consecuente: su «supera» es derogar, y su «acota» y su «ratifica y acota» son enmiendas.

**Cuándo es enmienda y cuándo derogación.** Es enmienda si la sustitución alcanza frases citadas de la anterior y el resto de su sección Decisión no depende de ellas: lo que queda se puede leer y cumplir sin abrir la ADR nueva. Si lo que cae es el enunciado del que depende el resto, es derogación, aunque la nueva conserve parte del texto. Extender una decisión a un caso nuevo, o exceptuarla con su explicación, es enmienda y lleva la marca: no es «sin cambio». Ante la duda, derogación: una ADR derogada de más se lee completa en su sucesora, y una enmendada de más obliga a abrir dos archivos para saber qué rige.

**Cuando cae la ADR que enmendó.** Si una ADR que enmendaba a otras es derogada, su sucesora declara en su tabla de relación, por cada enmienda, si la **retoma** o la **revierte**. En cada enmendada el calificador se actualiza, con su fila de control de cambios: el identificador de la sucesora reemplaza al de la derogada si la retoma, o sale de la lista si la revierte. Sin identificadores, el estado vuelve a `Aceptado`.

**Las ADR relacionadas no se buscan a ojo.** La detección previa, antes de aplicar un requisito, es del orquestador y es por objeto (`Master-Prompt.md` §8.1). Estas cuatro búsquedas vienen después, con la ADR nueva ya escrita, y arman su tabla de relación. Corren sobre `Adrs/` y `Producto/Adrs/`, entre las ADR en `Aceptado`:

1. las que citan a la ADR que se deroga o se enmienda, o son citadas por ella: su identificador, en las dos direcciones;
2. las que citan alguno de los CU, RN, NFR o NB que motivan a la nueva o que motivaban a la derogada;
3. las que gobiernan un componente que la decisión nueva toca, según la fila «ADRs que lo gobiernan» de la trazabilidad de `Arquitectura-Unidad-Entrega.md` y la columna «ADR relacionada» de su tabla de NFR;
4. las de la misma `Categoría` en el índice `Decisiones-Arquitectura.md`.

Las candidatas que la nueva deroga o enmienda llevan su fila en la tabla de relación de §4.6. Las demás se listan por identificador en el renglón `Búsqueda`, como revisadas sin cambio. El renglón declara los patrones corridos y los recuentos, de modo que cualquiera lo recalcula (`Root-Rules.md` §10). La compuerta comprueba la forma: que la tabla y el renglón existan y que los recuentos cierren. Que no falte una candidata, y que cada «sin cambio» lo sea, se decide leyendo.

**El motivo de lo que cae no se pierde.** Cada motivo que sostenía lo que cae —la ADR derogada entera, o la parte enmendada— se cita literal en la tabla de motivos heredados de §4.6 y recibe uno de tres tratamientos. Es **condición** de la nueva, enumerada en su sección Decisión y verificada en Métricas de validación. O **ya no aplica**, con el hecho citado que cambió. O fue **descartado por quien decide**, con su literal citado: quien tiene autoridad sobre el producto puede dejar de lado un motivo sin que nada haya cambiado, y lo dice. Este tercero no se puede usar por delegación ni por vencimiento: ahí sólo valen los dos primeros.

**Una ADR `Propuesto` no es inmutable.** Si una ADR en `Propuesto` contradice a una vigente sin nombrarla, se reescribe con su tabla de relación o pasa a `Rechazado`. No se acepta así.

**Lo que esta sección no hace.** No convierte una ADR vigente en causa de detención: lo que detiene sigue siendo lo que `Master-Prompt.md` §8.1 y `Mesa-Rules.md` §7 ya declaran. No es retroactiva, por el alcance de arriba: una derogación anterior asentada en una sola punta se lista, y completarla es un acto deliberado, con su fila de control de cambios. No fija cuándo conviene consolidar en una ADR nueva a una muy enmendada: no hay un caso medido, y se dice en lugar de inventar el umbral. Y no alcanza por sí sola a un destino cuya norma no es la del framework (`Root-Rules.md` §14.7). Ese destino puede adoptarla citando este párrafo desde su convención de cambios:

> Una decisión registrada no veta un requisito posterior, y un requisito posterior no la contradice en silencio. Quien recibe un pedido que contradice una decisión vigente avisa una vez qué decía, quién la tomó y por qué. Con la confirmación, una decisión nueva deroga a la anterior y la nombra; la anterior no se borra y queda marcada con su sucesora; las relacionadas se ajustan en el mismo acto; y el motivo de la anterior pasa a ser condición de la nueva, o se dice por qué ya no aplica.
````

**C-RA-06 · §4.3, líneas 205-206. Reemplazar** (sustituye a C-RA-06 de la propuesta):

````markdown
9. Referencias. Enlaces a CU, RN, NFR, otras ADR relacionadas y referencias externas si aplica.
10. Control de cambios. Tabla con versión, fecha y descripción. Para ADR aceptadas, la única edición permitida es el cambio de estado a `Superado por ADR-YY`.
````

por:

````markdown
9. Referencias. Enlaces a CU, RN, NFR y referencias externas si aplica, y la tabla de relación con ADR anteriores de §4.6: una fila por cada ADR que deroga o enmienda, y el renglón `Búsqueda`, que lista las candidatas revisadas sin cambio. Una ADR que no deroga ni enmienda nada lleva la tabla sin filas de relación y el renglón completo: es lo que distingue «no hay relacionadas» de «no se buscó».
10. Control de cambios. Tabla con versión, fecha y descripción. Para ADR aceptadas, las únicas ediciones permitidas son tres, cada una con su fila: el cambio de estado a `Superado por ADR-YY`, el alta del calificador `enmendado por ADR-YY`, y la actualización de ese calificador cuando cae la ADR que la enmendó. El cuerpo no se toca (§3.7).
````

**C-RA-08 · §4.6, dos tablas tipo nuevas. Agregar después de la línea 263** (sustituye a C-RA-08 de la propuesta), con una línea en blanco antes:

````markdown
Tabla de relación con ADR anteriores (sección Referencias de toda ADR). Sólo llevan fila las que la ADR deroga o enmienda:

| ADR | Relación | Qué cambia |
| --- | --- | --- |
| ADR-XXXXX | deroga | <la decisión que cae, en una línea> |
| ADR-XXXXX | enmienda | Donde decía «<cita literal>», rige «<texto nuevo>» |
| ADR-XXXXX | enmienda, retoma la de ADR-XXXXX | <la enmienda de la ADR derogada que esta conserva> |
| ADR-XXXXX | revierte la enmienda de ADR-XXXXX | Vuelve a regir su texto original |

`Búsqueda:` <patrones corridos sobre `Adrs/` y `Producto/Adrs/`> · `Candidatas:` <n> · `Con fila:` <n> · `Sin cambio:` <identificadores, cada uno con su porqué en una frase>

Tabla de motivos heredados (sección Contexto de una ADR que deroga o enmienda):

| ADR | Motivo que sostenía lo que cae | Tratamiento | Dónde queda | Cómo se verifica |
| --- | --- | --- | --- | --- |
| ADR-XXXXX | «<cita literal de su Contexto o de su Decisión>» | condición | Decisión, condición <n> | Métricas de validación: <métrica o prueba> |
| ADR-XXXXX | «<cita literal>» | ya no aplica | — | <el hecho que cambió, con su cita> |
| ADR-XXXXX | «<cita literal>» | descartado por quien decide | — | «<literal de quien decide>», con su cita |
````

**C-RA-10 · §4.7, tres anti-patrones nuevos. Agregar después de la línea 279** (sustituye a C-RA-10 de la propuesta; sale «ADR vigente usada como veto», cuya conducta vive en `Master-Prompt.md` §8.1):

````markdown
| ADR emitida sin tabla de relación con ADR anteriores, o con la tabla sin su renglón `Búsqueda` | No se distingue «no hay relacionadas» de «no se buscó». Es la puerta por la que una ADR nueva contradice a una vigente sin nombrarla | Forzar la tabla de §4.6 en Referencias, con sus recuentos | [enumerable] |
| Derogación o enmienda asentada en una sola punta | La nueva dice `deroga` y la anterior sigue `Aceptado` sin marca, o la anterior dice `Superado por ADR-YY` y la ADR-YY no la nombra: el registro declara dos estados para la misma decisión | Las dos puntas y el índice cambian en la misma unidad (§3.7, paso 5) | [enumerable] |
| ADR que deroga o enmienda sin tabla de motivos heredados, o con un motivo sin tratamiento | El fundamento de lo que cae se pierde, y con él la condición que la nueva tenía que cumplir | Una fila por motivo, con uno de los tres tratamientos de §3.7 y su verificación o su literal (§4.6) | [enumerable] |
````

**C-RA-12 · §5.5, dos preguntas nuevas. Agregar después de la línea 332** (sustituye a C-RA-12 de la propuesta; sale la pregunta del veto):

````markdown
- ¿La ADR nueva nombra, con su verbo, cada ADR vigente que deroga o enmienda, y está declarada la búsqueda que las encontró?
- ¿Cada motivo de lo que cae quedó como condición de la nueva, con el hecho que explica por qué ya no aplica, o con el literal de quien lo descartó?
````

**C-RA-13 · §6, línea 351. Reemplazar** (sustituye a C-RA-13 de la propuesta):

````markdown
- [ ] [interpretativo] Cada ADR tiene estado declarado (Propuesto, Aceptado, Superado por ADR-YY o Rechazado).
````

por:

````markdown
- [ ] [interpretativo] Cada ADR tiene estado declarado (Propuesto, Aceptado —con el calificador `enmendado por`, que lista una o más ADR, si corresponde—, Superado por ADR-YY o Rechazado).
- [ ] [enumerable] Toda ADR que la unidad en curso crea —contra la base de la corrida, `Master-Prompt.md` §12.1 T0— lleva en Contexto el renglón `Origen del requisito` con su cita.
- [ ] [enumerable] Toda ADR con el renglón `Origen del requisito` lleva en Referencias la tabla de relación con ADR anteriores de §4.6 y su renglón `Búsqueda`, con `Candidatas` igual a la suma de las filas y de los identificadores listados sin cambio. Comprueba la forma, no que la búsqueda esté completa.
- [ ] [enumerable] Toda fila `deroga` o `enmienda` de una ADR `Aceptado` tiene su otra punta: la ADR nombrada está en `Superado por` esa ADR, o su estado empieza con `Aceptado, enmendado por` y la lista; tiene su fila de control de cambios; y `Decisiones-Arquitectura.md` dice lo mismo.
- [ ] [enumerable] Toda ADR con el renglón `Origen del requisito` que deroga o enmienda a otra lleva en Contexto la tabla de motivos heredados, con al menos una fila por ADR derogada o enmendada y un tratamiento en cada fila. Las filas de `condición` citan la condición de la Decisión y su verificación; las de `descartado por quien decide`, el literal.
- [ ] [interpretativo] Ninguna ADR `Aceptado` con el renglón `Origen del requisito` contradice a otra `Aceptado` de su ámbito —su unidad de entrega y el nivel producto— sin nombrarla en su tabla de relación. Entre dos ADR sin el renglón, la contradicción se lista y no cuenta como incumplimiento: se resuelve con una ADR nueva.
- [ ] [interpretativo] Cada condición heredada cubre el motivo que cita; cada «ya no aplica» se apoya en un hecho que cambió, y no en la preferencia de la decisión nueva; y cada «descartado por quien decide» cita un literal de quien tiene esa autoridad, nunca una delegación ni un vencimiento.
````

**C-RA-14 · §8, prompt del subagente, líneas 488-489. Reemplazar** (sustituye a C-RA-14 de la propuesta; suma la línea de Trazabilidad, por H-R-1):

````markdown
Inmutabilidad: ADR aceptada no se edita; si la decisión cambia, se crea ADR-YY nueva y la anterior pasa a `Superado por ADR-YY`.
Trazabilidad: cada ADR referencia NB, CU, RN o NFR que la motivan; cada componente lista CU cubiertos.
````

por:

````markdown
Inmutabilidad: ADR aceptada no se edita; si la decisión cambia, se crea ADR-YY nueva que la deroga y la anterior pasa a `Superado por ADR-YY`; si cambia una parte, la enmienda y la anterior queda `Aceptado, enmendado por ADR-YY`.
Derogación (§3.7): una ADR vigente no veta un requisito posterior, y tampoco se la contradice en silencio. Con la ADR escrita, corré las cuatro búsquedas de §3.7 y completá la tabla de relación con ADR anteriores. Si deroga o enmienda, citá cada motivo de lo que cae y su tratamiento. Devolvé la ADR nueva siempre en `Propuesto`, con los datos del aviso de derogación, y no toques la anterior: la transición de estados la hace el orquestador.
Trazabilidad: cada ADR declara su `Origen del requisito` con su cita —NB, CU, RN o NFR si nace de la cadena upstream; el literal asentado, el registro de mesa o el hallazgo con su evidencia si no— y cita además las NB, CU, RN o NFR que toca, si existen; cada componente lista CU cubiertos.
````

**C-RA-15 · §9, control de cambios. Agregar después de la línea 538** (sustituye a C-RA-15 de la propuesta):

````markdown
| 4.7 | 2026-12-11 | **§3.7 nueva: derogación y enmienda de una ADR** (framework 13.24, expediente `0005` del framework). La regla decía que una ADR aceptada se supera con otra y callaba lo demás: nada obligaba a la nueva a nombrar a la que dejaba sin vigencia, nada permitía ajustar una ADR relacionada sin reescribirla, y el motivo de la anterior se perdía. Medido en un destino: una ADR nueva, todavía `Propuesto` y ya implementada en una rama, contradecía a una vigente sin nombrarla; hubo que retirarla y emitir otra, que derogó a la contradicha y enmendó cuatro. §3.7 fija la cadena requisito → propuesta → ADR nueva → derogación; los dos verbos —*derogar*, cuya marca sigue siendo `Superado por ADR-YY`, y *enmendar*, con el calificador nuevo `enmendado por`, que lista una o más ADR—; qué pasa con una enmienda cuando cae la ADR que la hizo; las cuatro búsquedas que arman la tabla de relación; y los tres tratamientos del motivo de lo que cae. La ADR nueva nace siempre `Propuesto`, y la transición la hace el orquestador. **§3.3 y §4.3 punto 10 cambian la regla de inmutabilidad de forma explícita**: las ediciones permitidas a una ADR aceptada pasan de una a tres, las tres sobre el estado; el cuerpo sigue intocable. **§3.4 y el prompt de §8 admiten los cuatro orígenes del requisito** y dicen qué cuenta como motivación en cada uno. §4.1, §4.3, §4.6, §4.7, §5.5 y §6 lo llevan a la cabecera, a las secciones del ADR —que siguen siendo diez—, a dos tablas tipo, a tres anti-patrones `[enumerable]`, a las preguntas guía y a seis criterios de aceptación (cuatro `[enumerable]`). Sube **minor**: el estado `Superado por ADR-YY` no cambia de nombre; lo nuevo alcanza sólo a las ADR que llevan el renglón `Origen del requisito`, obligatorio desde esta versión; y ninguna ADR ya emitida deja de cumplir. |
````

### 4.2 `SDD/Devs/Orchestrator/Master-Prompt.md` (8.22 → 8.23)

**C-MP-03 · §8.1, prueba de materialidad, líneas 1025-1029. Reemplazar** (sustituye a C-MP-03 de la propuesta):

````markdown
**Antes de detener, la prueba de materialidad** (`Conocimiento/Knowledge-Logica-De-Decision.md` §2): ¿es
aditivo o estructural?, ¿su reversión entra en una línea?, ¿pone en riesgo el objetivo del producto?, ¿de quién
es la norma que choca?, ¿tiene efecto externo? Lo aditivo, reversible, sin riesgo y sin efecto externo **no
requiere autoridad del humano**: se resuelve —si choca con un ADR propio, con un ADR consecuente— y se declara en
la entrega. Lo que sí se detiene sale con propuesta, default que avanza y qué respuesta cambiaría la decisión.
````

por:

````markdown
**Antes de detener, la prueba de materialidad** (`Conocimiento/Knowledge-Logica-De-Decision.md` §2): ¿es
aditivo o estructural?, ¿su reversión entra en una línea?, ¿pone en riesgo el objetivo del producto?, ¿de quién
es la norma que choca?, ¿tiene efecto externo? Lo aditivo, reversible, sin riesgo y sin efecto externo **no
requiere autoridad del humano**: se resuelve —si choca con un ADR propio, con un ADR consecuente que lo deroga o
lo enmienda (`Rules-Arquitectura-Tecnica.md` §3.7), que nace `Propuesto` y pasa a `Aceptado` al confirmarse o al
vencer el aviso de derogación de más abajo— y se declara en la entrega. Lo que sí se detiene sale con propuesta,
default que avanza y qué respuesta cambiaría la decisión.
````

**C-MP-04 · §8.1, bloque del cierre de unidad. Agregar después de la línea 1065** (sustituye a C-MP-04 de la propuesta):

````markdown
    Derogaciones: {{ADR nuevo → ADR derogado y enmendados; aviso: confirmado por {{quién}} | confirmado por vencimiento | provisorio, vence {{fecha}}; Leídas: {{n}} de {{N}} — o "ninguna; Leídas: {{n}} de {{N}}"}}
````

**C-MP-05 · §8.1, subsección nueva. Agregar después de la línea 1101** (sustituye a C-MP-05 de la propuesta), con una línea en blanco antes y otra después, antes de `### Qué no cambia`:

````markdown
### El aviso de derogación: una decisión anterior no veta a una posterior

**Un requisito que contradice un ADR vigente no se rechaza por eso, y tampoco se cumple callando el ADR.** Se avisa **una vez** qué decía, quién lo tomó y por qué. Con la confirmación rige un ADR nuevo que lo deroga, y el motivo del anterior pasa a ser condición del nuevo, o se dice por qué ya no aplica. La mecánica del registro vive en `Rules-Arquitectura-Tecnica.md` §3.7. Acá vive lo que hace el orquestador. Vale para los tres orquestadores y para quien aplique un cambio posterior al handoff (`Root-Rules.md` §14).

**El defecto que corrige tiene dos caras, y las dos se midieron en el mismo caso.** En un destino, quien aplicó un pedido lo implementó en una rama y propuso un ADR que contradecía a otro vigente sin nombrarlo. Después, quien contrastó le presentó al Product Owner su propio pedido como «el choque» y le preguntó si se levantaba el veto de una mesa anterior, como si una decisión vieja tuviera que darle permiso a una nueva. La primera contradice en silencio. La segunda veta. El Product Owner lo dijo así: «no se puede vetar el futuro - como mucho se puede alertar de que eso se veto y porque para producir una reafirmación o confirmación de la nueva decisión».

**Cuándo corre, y cómo se detecta.** Antes de despachar o aplicar un requisito nuevo —un pedido del Product Owner, la respuesta a una detención, el hallazgo de un agente, la resolución de una mesa, un incremento—, el orquestador lee el índice completo de los ADR `Aceptado` del ámbito, una línea por ADR. El ámbito es la unidad de entrega que el requisito toca y el nivel producto. Abre la sección Decisión de los que tocan el mismo objeto que el requisito: el mismo componente, contrato, dato o política. Y deja asentado `Leídas: n de N` —n los que abrió, N el total de `Aceptado`— en la línea `Derogaciones` de la entrega, también cuando no encontró nada. Las cuatro búsquedas de `Rules-Arquitectura-Tecnica.md` §3.7 vienen después: arman la tabla de relación del ADR nuevo, cuando ya está escrito. Si algún ADR leído decide lo contrario:

1. **No rechaza ni detiene por eso.** El ADR anterior no es una causa de detención. Si el cambio cae además en un disparador que esta sección o `Mesa-Rules.md` §7 ya declaran, se detiene por ese disparador y el aviso viaja adentro de esa detención, como su `QUÉ PASÓ` y su `PROPUESTA`. No son dos consultas.
2. **No aplica el requisito sin el ADR nuevo.** Despacha a la categoría 05 el ADR que deroga. El subagente lo devuelve siempre en `Propuesto` y no toca al anterior.
3. **Emite el aviso, una vez**, con este bloque:

```text
AVISO DE DEROGACIÓN — {{ADR nuevo}} deroga a {{ADR anterior}}

  QUÉ DECÍA             {{la decisión del ADR anterior, cita literal de su sección Decisión}}
  QUIÉN LA TOMÓ         {{autor y origen del requisito del anterior, y fecha de aceptación; si cita un literal del Product Owner, se transcribe; "no consta" si no lo dice}}
  POR QUÉ               {{su motivo, cita literal de su Contexto; si asentaba un veto o una condición, se dice}}
  QUÉ SE PIDE AHORA     {{el requisito nuevo, de quién es y dónde consta: literal, folio, registro de mesa o identificador}}
  QUÉ PROPONE EL NUEVO  {{la decisión del ADR nuevo, en una o dos líneas}}
  QUÉ HEREDA            {{por cada motivo: condición del nuevo y cómo se verifica | ya no aplica: el hecho que cambió | descartado por quien decide: su literal}}
  QUÉ MÁS TOCA          {{ADR enmendados, con «donde decía… rige…» | "ninguno"}}
  LEÍDAS                {{n}} de {{N}} ADR `Aceptado` del ámbito
  QUIÉN CONFIRMA        {{según la tabla de abajo; en la última fila, el disparador que detiene, citado}}
  VENCE                 {{fecha}}
  SI NO RESPONDÉS       {{qué rige al vencer, por la regla de abajo, y qué no avanza mientras tanto}}
```

**El vencimiento.** El plazo lo fija la carta o la delegación vigente. Si no lo fijan, vale el que el destino use para sus preguntas con fecha. Si el destino no tiene ninguno, son siete días corridos desde la emisión. Ese número es un default sin caso medido detrás: el destino que tenga su plazo lo reemplaza.

**A quién va, y con qué rige el nuevo.** Depende de dónde nació el requisito y de si hay un disparador que detenga, nunca de quién firmó el ADR anterior:

| Origen del requisito | El aviso | El ADR nuevo pasa a `Aceptado` con |
| --- | --- | --- |
| **El Product Owner**, y su pedido ya nombra el ADR o declara conocer la decisión anterior | Va en el cierre de la unidad, como constancia. No lleva vencimiento | El propio pedido, que es la confirmación |
| **El Product Owner**, y su pedido no lo nombra | Va a él: en el momento si el pedido llegó en la conversación, en el lote de §7.0 si llegó por un artefacto | Su literal, asentado como testimonio (`Mesa-Rules.md` §7.1); la fusión de la entrega, sólo si la fusiona él mismo; o el vencimiento |
| **Un agente o una mesa**, y el cambio no cae en ningún disparador de esta sección ni de `Mesa-Rules.md` §7 | Va en el cierre de la unidad o en la resolución de la mesa. **No es una pregunta y no bloquea** | La delegación vigente, cuando el humano lo confirma o cuando vence. Nada rige antes de que lo vea o de que pase el plazo |
| **Un agente o una mesa**, y el cambio cae en un disparador nombrable de esa lista | Va adentro de esa detención o escalada, y cita el disparador | El literal de quien decide. La espera es por el disparador |

**Al vencer sin respuesta decide la reversibilidad, no el ADR anterior.** Vale igual para las tres filas con vencimiento. Si el cambio es reversible y sin efecto externo, rige el nuevo y se asienta «confirmado por vencimiento». Si no es reversible o tiene efecto externo, sigue esperando **por esa causa**, que es una detención por sí misma (`Mesa-Rules.md` §7), y nunca porque el ADR anterior lo impida. Un motivo `descartado por quien decide` no se confirma por vencimiento.

**Mientras tanto, provisorio.** Lo pedido avanza sobre el ADR nuevo en `Propuesto`. Lo provisorio se marca en tres lugares: la fila del aviso en `Decisiones-Pendientes.md` (§7.0), la fila de control de cambios del ADR nuevo —fecha del aviso, a quién fue y cuándo vence— y la línea `Derogaciones` de la entrega. Ningún paso irreversible se apoya en él: una etiqueta, una publicación, datos con pérdida, un contrato publicado, producción. **Mientras la fila del aviso esté abierta, lo aplicado sobre el ADR nuevo no es deriva mayor** (§10): es un cambio declarado que espera. Si al final rige el anterior, se revierte, y lo que no se revierta deja de estar amparado.

**La transición la hace el orquestador, y una sola vez.** En la misma unidad en que asienta la confirmación o el vencimiento: el ADR nuevo pasa a `Aceptado`, el derogado a `Superado por ADR-YY`, cada enmendado suma el calificador, el índice refleja los tres cambios, y los documentos que citaban al derogado se reintegran por `Root-Rules.md` §14. **La fusión no confirma**, con una sola excepción: la segunda fila, cuando fusiona el mismo Product Owner que pidió. En ese caso la entrega ya lleva la transición aplicada, y la fila de control de cambios del ADR nuevo dice «rige con la fusión de esta entrega por quien la pidió»: no depende de una unidad siguiente. En las demás filas la fusión es del humano, como siempre (§12.1 T1), y no cambia el estado de nada. **Si la respuesta es que rige el anterior**, el nuevo pasa a `Rechazado` con ese literal.

**Una vez quiere decir una vez por par de ADR.** Quien encuentre la fila del aviso —otra fase, la reanudación, una mesa— **no vuelve a avisar**: la lista entre las decisiones pendientes, mira si venció y sigue. Un segundo aviso por el mismo par es un defecto del orquestador, del mismo orden que repetir una pregunta ya contestada (`Master-Prompt-Reanudacion.md` §5.1).

**Con `Root-Rules.md` §14.** Una confirmación por vencimiento es un default tomado por silencio: se reintegra por §14.2 como decisión vigente, con su ítem diferido, cuyo evento de cierre es el literal de quien pidió. Esta tabla decide cuándo rige el ADR nuevo. §14.2 y §14.5 deciden qué se le debe a la especificación y con qué nivel se reclama. Si parecen decir cosas distintas sobre un cambio ya aplicado, manda §14, que viaja en todo despacho (`Root-Rules.md` §13).

**Por qué no es una quinta familia de detención.** Una detención espera una decisión. El aviso informa una que ya está tomada, o que se puede tomar por delegación, y le pone fecha. Sólo en la última fila hay una espera, y esa ya era una detención por su disparador.
````

**C-MP-06 · §12.1 T4, bloque de la entrega. Agregar después de la línea 1757** (sustituye a C-MP-06 de la propuesta):

````markdown
  Derogaciones: {{ADR nuevo → ADR derogado y enmendados; aviso: confirmado por {{quién}} | confirmado por vencimiento | provisorio, vence {{fecha}}; Leídas: {{n}} de {{N}} — o "ninguna; Leídas: {{n}} de {{N}}"}}
````

**C-MP-08 · §15, glosario. Agregar después de la línea 1974** (sustituye a C-MP-08 de la propuesta):

````markdown
| Derogación | Acto por el que un ADR nuevo deja sin vigencia la decisión entera de uno anterior, nombrándolo. El anterior no se borra ni se reescribe: pasa a `Superado por ADR-YY`. Si lo que cambia es una parte, es una **enmienda**, y el anterior sigue `Aceptado` con el calificador `enmendado por`, que lista los ADR que lo enmiendan. Definición normativa en `Rules-Arquitectura-Tecnica.md` §3.7, que es la fuente; acá no se redefine. |
| Aviso de derogación | Bloque que el orquestador emite una sola vez, con vencimiento, cuando un requisito contradice un ADR vigente: qué decía, quién lo tomó, por qué, qué propone el nuevo y qué hereda (§8.1). No es una detención: informa, pone fecha y no frena lo que no depende de él. |
| Motivo heredado | El fundamento de lo que un ADR nuevo deroga o enmienda, citado literal en el nuevo y tratado como condición suya, como «ya no aplica» con el hecho que cambió, o como «descartado por quien decide» con su literal (`Rules-Arquitectura-Tecnica.md` §3.7 y §4.6). |
````

**C-MP-09 · §16, historial. Agregar después de la línea 2045** (sustituye a C-MP-09 de la propuesta):

````markdown
| 8.23 | 2026-12-11 | **§8.1 suma el aviso de derogación** (framework 13.24, expediente `0005` del framework): un requisito que contradice un ADR vigente no se rechaza por eso ni se cumple callándolo. Antes de aplicar, el orquestador lee el índice de los ADR `Aceptado` del ámbito, abre los que tocan el mismo objeto y asienta `Leídas: n de N`. Si hay contradicción, avisa una vez, con vencimiento, qué decía, quién lo tomó y por qué. Fija el bloque, a quién va según el origen del requisito, que al vencer decide la reversibilidad y no el ADR anterior, que lo provisorio no es deriva mayor mientras el aviso esté abierto, y que la transición de estados la hace el orquestador en la unidad en que asienta la confirmación o el vencimiento. No es una quinta familia de detención. La prueba de materialidad de §8.1 se alinea: el ADR consecuente nace `Propuesto`. **El cierre de unidad y §12.1 T4** suman la línea `Derogaciones`; **§5.1** nombra el calificador `enmendado por`; **§7.0** suma el aviso sin confirmar a `Decisiones-Pendientes.md`; **§15** suma tres términos. Sube **minor**: ninguna fase ni insumo nuevo. | Expediente 0005 del framework |
````

### 4.4 `SDD/Devs/Rules/Mesa-Rules.md` (1.6 → 1.7)

**C-MR-02 · §7, prueba de materialidad, líneas 570-574. Reemplazar** (sustituye a C-MR-02 de la propuesta; ya no es una inserción):

````markdown
**Antes de la lista, la prueba de materialidad** (`Conocimiento/Knowledge-Logica-De-Decision.md` §2): un cambio
aditivo —no toca un contrato público, un esquema persistido con datos, la arquitectura de capas ni el objetivo
declarado—, cuya reversión entra en una línea, sin riesgo para el objetivo y sin efecto externo **no entra en los
disparadores 3 ni 7**. Un ADR propio del producto que choca con ese cambio se supera, acota o ratifica con un
**ADR consecuente** que la mesa escribe `Aceptado` por la delegación vigente y declara en la resolución.
````

por:

````markdown
**Antes de la lista, la prueba de materialidad** (`Conocimiento/Knowledge-Logica-De-Decision.md` §2): un cambio
aditivo —no toca un contrato público, un esquema persistido con datos, la arquitectura de capas ni el objetivo
declarado—, cuya reversión entra en una línea, sin riesgo para el objetivo y sin efecto externo **no entra en los
disparadores 3 ni 7**. Un ADR propio del producto que choca con ese cambio se supera, acota o ratifica con un
**ADR consecuente** que la mesa incluye en su plan en `Propuesto` y declara en la resolución: rige por la
delegación vigente cuando se confirma o cuando vence el aviso de derogación de `Master-Prompt.md` §8.1.

**Un ADR vigente no es un disparador, y la mesa tampoco lo pasa por alto.** Cuando el requisito que la mesa trata
—el del pedido, o uno que la propia mesa formula— contradice un ADR `Aceptado`, la mesa no lo rechaza por eso ni
lo resuelve sin nombrarlo. Su propuesta lee el ADR y su motivo. Su plan incluye el ADR nuevo que lo deroga o lo
enmienda, con los motivos heredados (`Rules-Arquitectura-Tecnica.md` §3.7). Y su resolución lleva el aviso de
derogación de `Master-Prompt.md` §8.1, una sola vez y con su vencimiento. Quién confirma lo dice la tabla de esa
sección: si el pedido foliado del Product Owner ya nombra el ADR o declara conocer la decisión anterior, el pedido
es la confirmación; si el cambio no cae en ningún disparador de la lista de abajo, rige la delegación, al
confirmarse o al vencer; si cae en uno, el aviso viaja adentro de esa escalada, lo cita, y la espera es por él.
Quién firmó el ADR anterior no cambia la fila. El veto que una mesa anterior asentó en un ADR es un motivo que la
mesa nueva tiene que responder con uno de los tres tratamientos. No es una decisión cerrada que le impida decidir,
salvo que el contrato de entrada lo traiga como tal (disparador 7). La transición de estados no la hace la mesa.
````

**C-MR-03 · §11, control de cambios. Agregar después de la línea 728** (sustituye a C-MR-03 de la propuesta):

````markdown
| 1.7 | 2026-12-11 | **§7: un ADR vigente no es un disparador, y la mesa tampoco lo pasa por alto** (framework 13.24, expediente `0005` del framework). El requisito que contradice un ADR `Aceptado` lleva al plan un ADR nuevo que lo deroga o lo enmienda con los motivos heredados, y a la resolución el aviso de derogación de `Master-Prompt.md` §8.1, una sola vez y con vencimiento. **El ADR consecuente deja de escribirse `Aceptado` en el acto**: nace `Propuesto` y rige por delegación al confirmarse o al vencer el aviso. La lista de disparadores no cambia. Sube **minor**: una escalada emitida bajo la 1.6 sigue siendo válida. | Expediente 0005 del framework |
````

### 4.5 `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md` (1.15 → 1.16)

**C-RE-02 · §2, R0 paso 4. Agregar después de la línea 153** (sustituye a C-RE-02 de la propuesta), con la sangría de tres espacios del paso:

````markdown
   **Y las derogaciones a medias** (`Rules-Arquitectura-Tecnica.md` §3.7): los ADR en `Propuesto` cuya tabla
   de relación deroga o enmienda a otro, con su fila de aviso en `Decisiones-Pendientes.md` y su vencimiento;
   los avisos **ya vencidos** sin transición asentada; y las derogaciones asentadas en una sola punta. Se
   **listan**, y las que involucran sólo ADR sin el renglón `Origen del requisito` se nombran como forma
   anterior y no cuentan como pendientes. La reanudación **no vuelve a emitir un aviso de derogación ya
   emitido** (`Master-Prompt.md` §8.1) y no hace la transición: presenta en R1 lo que se avisó, a quién y
   cuándo vence o venció, y la transición es del orquestador que continúa.
````

**C-RE-03 — se quita.** La reanudación ya hereda el aviso por cita: su §4 adopta el cierre de unidad de `Master-Prompt.md` §8.1 (RE:314) y se declara caso particular de esa sección (RE:318), y C-MP-05 dice que vale para los tres orquestadores. La línea que la refutación cita (RE:106) no es esa cita; las que valen son RE:314 y RE:318. Con esto también queda resuelto quién emite: R4 no emite ni despacha; lo hace el orquestador que continúa.

**C-RE-04 · §8, control de cambios. Agregar después de la línea 575** (sustituye a C-RE-04 de la propuesta):

````markdown
| 1.16 | 2026-12-11 | **R0 paso 4 lista las derogaciones a medias** (framework 13.24, expediente `0005` del framework; `Rules-Arquitectura-Tecnica.md` §3.7 y `Master-Prompt.md` §8.1): los ADR en `Propuesto` que derogan o enmiendan a otro, con su aviso y su vencimiento; los avisos vencidos sin transición asentada; y las derogaciones en una sola punta. La reanudación no vuelve a emitir un aviso ya emitido ni hace la transición: lo presenta en R1. Sigue sin escribir. Sube **minor**. |
````

### 4.6 `SDD/Devs/Rules/Catalogo-De-Criterios.md` (1.20 → 1.21)

**C-CC-03 · §4, recuento de la regla, línea 115. Reemplazar** (sustituye a C-CC-03 de la propuesta):

````markdown
| [`Rules-Arquitectura-Tecnica.md`](../Rules/Rules-Arquitectura-Tecnica.md) | 11 | 7 | 4 |
````

por:

````markdown
| [`Rules-Arquitectura-Tecnica.md`](../Rules/Rules-Arquitectura-Tecnica.md) | 14 | 10 | 4 |
````

**C-CC-04 · §4, total, línea 130. Reemplazar** (sustituye a C-CC-04 de la propuesta):

````markdown
| **Total** | **238** | **115** | **123** |
````

por:

````markdown
| **Total** | **241** | **118** | **123** |
````

**C-CC-05 · §6, control de cambios. Agregar después de la línea 225** (sustituye a C-CC-05 de la propuesta):

````markdown
| 1.21 | 2026-12-11 | **§3 suma una situación** (framework 13.24, expediente `0005` del framework): un pedido o un requisito contradice un ADR `Aceptado`. **§4**: `Rules-Arquitectura-Tecnica.md` pasa de 11 a **14** anti-patrones, con tres `[enumerable]` nuevos, contados sobre su §4.7; el total pasa de **238 a 241** (**118** enumerables, **123** interpretativos). |
````

---

## 2. Mapa de la resolución a los cambios

| Punto | Qué pide | Cambio que lo cumple |
| --- | --- | --- |
| R-1 | Renglón `VENCE`, plazo con su default declarado; al vencer decide la reversibilidad; vale para las filas 2 y 4; qué prevalece con `Root-Rules.md` §14.5 | C-MP-05: bloque, «El vencimiento», «Al vencer sin respuesta…», «Con `Root-Rules.md` §14». C-MP-04 y C-MP-06: estado del aviso con «confirmado por vencimiento» |
| R-2 | La autoría del ADR viejo deja de ser el criterio; fila 3 por delegación con aviso y vencimiento; fila 4 sólo con disparador citado; el literal del PO se transcribe; C-MP-03 y C-MR-02 alineados | C-MP-05: tabla y renglón `QUIÉN LA TOMÓ`. C-MP-03. C-MR-02 («Quién firmó el ADR anterior no cambia la fila») |
| R-2, conocimiento | Declarar la diferencia y sumar el texto para la fuente | §3 de este anexo: nota §5 y D-A |
| R-3 | Ejecutor: el orquestador. El 05 devuelve siempre `Propuesto`. Momento: la unidad en que se asienta. La fusión confirma sólo en la fila 2 y sólo si fusiona quien pidió. Fusión delegada: citar o quitar | C-RA-03 (pasos 3 y 5), C-RA-14, C-MP-05 («La transición la hace el orquestador…»), C-MR-02 (última oración), C-RE-02. La mención a la fusión delegada **se quita** |
| R-4 | Tercer tratamiento `descartado por quien decide`, no usable por delegación ni vencimiento; criterio con los tres | C-RA-03, C-RA-08, C-RA-12, C-RA-13 (último criterio), C-MP-05, C-MP-08 |
| R-5 | Lectura del índice por objeto, `Leídas: n de N` también en negativo, ámbito definido; las cuatro búsquedas quedan para la tabla | C-MP-05 («Cuándo corre, y cómo se detecta» y renglón `LEÍDAS`), C-MP-04, C-MP-06, C-RA-03 |
| R-6 | Alcance por el renglón `Origen del requisito`, sin fecha; enumerables acotados; el interpretativo dice su alcance | C-RA-03 («Alcance»), C-RA-13, C-RE-02 |
| H-R-1 | RA:139 y RA:489 con los cuatro orígenes y qué cuenta como motivación | C-RA-16 (nuevo), C-RA-14 |
| H-R-4 / O-7 | Calificador en lista, validado por prefijo; caída de la ADR que enmendó; tercera edición; criterio operativo; extensión y excepción son enmienda | C-RA-02, C-RA-03 («Los dos verbos», «Cuándo es enmienda…», «Cuando cae…»), C-RA-06, C-RA-08, C-RA-13 |
| H-R-5 | Motivos heredados para derogación y enmienda | C-RA-10 (tercera fila), C-RA-13 (quinto criterio) |
| H-R-6 / O-9c | Filas sólo para `deroga` y `enmienda`; `sin cambio` en el renglón `Búsqueda`; corregir «sin filas»; el enumerable comprueba forma | C-RA-03, C-RA-06 (punto 9), C-RA-08, C-RA-13 (tercer criterio) |
| H-R-9 / O-5 | El caso de origen contado como fue, sin «dos `Aceptado`» | C-RA-03, C-RA-15, C-MP-05, y en §3 de este anexo el `CHANGELOG.md` y la nota §2. El hueco H-1 de `propuesta.md` conserva la frase vieja: no edito ese archivo, y se lee corregido por esta fila |
| O-6 | Lo provisorio no es deriva mayor mientras el aviso esté abierto | C-MP-05 («Mientras tanto, provisorio») |
| O-8 | Veredicto «no alcanzado por los orquestadores» y párrafo citable | C-RA-03 (último párrafo y su cita) y nota §8, en §3 de este anexo |
| O-9a | Sale el anti-patrón del veto y su pregunta guía | C-RA-10, C-RA-12, C-CC-03, C-CC-04, C-CC-05 |
| O-9b | Sale C-RE-03 | C-RE-03 se quita; C-RE-04 |
| O-9d | Descalce de motivos heredados | Igual que H-R-5 |
| O-9e | Descalce `Propuesto` / `Aceptado` entre el prompt del 05 y la fila 3 | C-RA-14 y C-MP-05: nace siempre `Propuesto` |
| H-R-10 | Dónde se marca lo provisorio; C-RE-03; recuento de bloques; tensión con T1 | C-MP-05 («se marca en tres lugares»); C-RE-03 se quita; cabecera de este anexo; la fusión delegada se quita y C-MP-05 cita §12.1 T1 |
| Fila 1 | «o declara conocer la decisión anterior» | C-MP-05 (primera fila), C-MR-02 |

---

## 3. CHANGELOG, nota de coherencia y dependencia D-A

### 3.1 `CHANGELOG.md`, entrada 13.24

Sustituyen a las partes del mismo nombre del borrador de la propuesta (§4.7). Lo demás del borrador queda.

Párrafo inicial:

````markdown
**Una ADR nueva contradecía a una vigente sin nombrarla, y el pedido que las enfrentó volvió a quien lo hizo como si necesitara permiso.** En un destino, un ADR nuevo, todavía `Propuesto` y ya implementado en una rama, cambiaba una regla sin nombrar al ADR vigente que contradecía, que asentaba el veto de una mesa anterior. Y cuando el Product Owner pidió lo contrario del veto, su pedido se le presentó como «el choque». El Product Owner pidió que la regla quede en el framework. Un requisito —suyo, de un agente o de una mesa— lleva a una propuesta y a un ADR nuevo que deroga al anterior y ajusta los relacionados. El anterior no se borra. Y ante la contradicción se avisa una vez, sin vetar y sin callar. Expediente `Expedientes/0005-Derogacion-De-ADR-Y-Aviso-Unico/`. Nota de coherencia: `SDD/Devs/Guides/Coherencia-Derogacion-De-ADR.md`. El conjunto superado (13.23) queda en `_legacy/13.23/`.

Sube **minor**: el estado `Superado por ADR-YY` no cambia de nombre, las secciones del ADR siguen siendo diez, y lo nuevo alcanza sólo a los ADR que llevan el renglón `Origen del requisito`, obligatorio desde esta versión.
````

Viñetas de «Cambiado» que cambian:

````markdown
- `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` 4.6 → **4.7**: §3.7 nueva, derogación y enmienda de una ADR.
  - La cadena requisito → propuesta → ADR nueva → derogación, con el requisito de cualquier origen. §3.4 y el prompt del subagente dicen qué cuenta como motivación en cada uno.
  - Dos verbos: derogar (la anterior queda `Superado por ADR-YY`) y enmendar (queda `Aceptado, enmendado por`, con la lista de las que la enmiendan).
  - La ADR nueva nace siempre `Propuesto`. La transición de estados la hace el orquestador.
  - El motivo de lo que cae es condición de la nueva, ya no aplica por un hecho que cambió, o lo descarta quien decide, con su literal.
  - §3.3 y §4.3 punto 10: las ediciones permitidas a una ADR aceptada pasan de una a tres, todas sobre el estado; el cuerpo sigue intocable.
  - Dos tablas tipo, tres anti-patrones y seis criterios de aceptación.
- `SDD/Devs/Orchestrator/Master-Prompt.md` 8.22 → **8.23**: §8.1 suma el aviso de derogación. Antes de aplicar un requisito se lee el índice de los ADR vigentes y se asienta `Leídas: n de N`. El aviso lleva vencimiento; al vencer decide la reversibilidad. El cierre de unidad y §12.1 T4 suman la línea `Derogaciones`. §7.0 suma el aviso sin confirmar al registro de decisiones pendientes. §15 suma tres términos.
- `SDD/Devs/Rules/Mesa-Rules.md` 1.6 → **1.7**: §7, un ADR vigente no es un disparador; el ADR consecuente nace `Propuesto`.
- `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md` 1.15 → **1.16**: R0 lista las derogaciones a medias y los avisos vencidos.
- `SDD/Devs/Rules/Catalogo-De-Criterios.md` 1.20 → **1.21**: una situación nueva; el total de anti-patrones pasa de 238 a **241**.
````

«Sin cambios, y por qué se dice»:

````markdown
- `Conocimiento/Knowledge-Logica-De-Decision.md` sigue en **1.0**, y **difiere de la norma en un punto**: su §3.2 deja la decisión consecuente `Aceptada` en el acto, y la norma la deja `Propuesto` hasta que se confirma o vence el aviso. Manda la regla (`Master-Prompt.md` §6). La diferencia y el pedido de cambio a su fuente están en la nota de coherencia, §5.
````

En «Impacto sobre destinos existentes», la celda de «Campos bloqueantes nuevos» pasa a decir:

````markdown
| — | — | Ninguno sobre lo ya emitido. Los ADR que el destino escriba bajo esta versión llevan el renglón `Origen del requisito`, y con él la tabla de relación y, si derogan o enmiendan, los motivos heredados (`Rules-Arquitectura-Tecnica.md` §3.7 y §6). El destino adopta con el primer ADR que lo lleva |
````

### 3.2 Nota de coherencia

**§2 del esqueleto**, donde decía «dos ADR `Aceptado` opuestas»:

````markdown
{{El caso de un destino, sin nombres: una ADR nueva, propuesta y ya implementada en una rama, contradecía a una ADR vigente sin nombrarla; y el pedido que las enfrentó se presentó como «el choque». Las tres causas: la nueva no estaba obligada a nombrar a la anterior; ninguna regla decía qué hacer ante un pedido que contradice una ADR; una colateral no se podía ajustar sin reescribirla.}}
````

**§5, texto completo** (reemplaza al marcador del esqueleto):

````markdown
## 5. El conocimiento, y las diferencias declaradas

`Conocimiento/Knowledge-Logica-De-Decision.md` no se toca: es copia fiel de su fuente, y un cambio va primero ahí. Queda en 1.0 con tres diferencias respecto de la norma. Ante cada una manda la regla (`Master-Prompt.md` §6, «Precedencia del conocimiento»).

| Dónde | Qué dice el conocimiento | Qué dice la norma | Clase |
| --- | --- | --- | --- |
| §3.2, «Una decisión propia no es un veto», y §5.2, renglón `Estado` | La decisión consecuente queda `Aceptada` y se sigue | Nace `Propuesto` y pasa a `Aceptado` cuando se confirma o cuando vence el aviso; mientras tanto avanza como provisoria (`Master-Prompt.md` §8.1) | **Contradicción** |
| §3.2, «La decisión consecuente es pública» | Se avisa en el cierre, sin preguntar | Igual, y además el aviso es uno, lleva vencimiento y dice qué decía la anterior, quién la tomó y por qué | La norma agrega |
| §5.2, esqueleto | `Límite`: la condición de la pregunta 3 | Además, el motivo de la anterior con uno de tres tratamientos, y las decisiones relacionadas que se ajustan | La norma agrega |

Lo que no difiere: la prueba de materialidad, las cinco salidas y que una decisión propia no es un veto. El pedido de cambio a la fuente lleva el texto exacto y está asentado en el expediente `0005`. Cuando la fuente suba a 1.1, la copia se actualiza y esta sección se cierra con su fecha.
````

**§8, fila de la devolución al origen** que decía «con el límite de `Root-Rules.md` §14.7»:

````markdown
| Queda en el framework, para todo producto que se genere con él | **Cumplido para los destinos que corren los orquestadores. No alcanzado por los orquestadores en un destino con norma propia** (`Root-Rules.md` §14.7), que es como ocurrió el caso de origen. A ese destino le llega por el párrafo citable de `Rules-Arquitectura-Tecnica.md` §3.7, si lo adopta desde su convención de cambios |
````

### 3.3 Dependencia D-A, reescrita

**D-A · La fuente del conocimiento `Logica-De-Decision`. Necesaria para cerrar una contradicción; no frena la construcción**, porque mientras tanto manda la regla. Sustituye a la D-A de la propuesta. La fuente sube a 1.1 con estos cinco cambios, y después se actualiza la copia de `Conocimiento/`, nunca al revés:

1. §3.2, fila «Una decisión propia no es un veto», tercera columna. Texto nuevo: «Escribe la decisión consecuente: cita la anterior, dice qué supera, acota o ratifica, el motivo, **qué hace con el motivo de la anterior —lo toma como condición, o dice qué hecho cambió para que ya no aplique—**, el límite que pone la pregunta 3 y la reversión en una línea. **Ajusta en el mismo acto las decisiones relacionadas que la nueva toca. La deja `Propuesta`, avisa con vencimiento y sigue como provisoria: pasa a `Aceptada` cuando quien pidió la confirma o cuando vence el plazo.**»
2. §3.2, fila «La decisión consecuente es pública». Texto nuevo: «Se avisa en el cierre, **una sola vez y con vencimiento**, pero no se pregunta: qué decía la anterior, quién la tomó, por qué, y qué hereda la nueva. **Al vencer sin respuesta, rige.**»
3. §3.2, fila nueva después de «Lo que no supera»: «**Un pedido posterior de quien pidió no se veta** · Si quien pidió pide algo que contradice una decisión registrada, la decisión anterior no lo frena · Le avisa una vez qué decía, quién la tomó y por qué. Con su confirmación —o si el pedido ya la nombraba o declaraba conocerla— escribe la consecuente. Mientras no responde, avanza como provisorio, sin pasos irreversibles; al vencer el plazo decide la reversibilidad del cambio, no la decisión anterior».
4. §3.2, fila nueva: «**Descartar un motivo es de quien decide** · El motivo de la decisión anterior se puede dejar de lado sin que nada haya cambiado sólo con el literal de quien pidió · Por delegación o por vencimiento valen dos tratamientos: condición de la nueva, o ya no aplica por un hecho citado».
5. §5.2, esqueleto. El renglón `Estado` pasa a `Estado: Propuesta → Aceptada al confirmarse o al vencer (por delegación: {{literal o campo DECIDE de la carta}})  ·  Vence: {{fecha}}`, y se agrega antes de `Límite`: `Hereda: {{motivo de la anterior → condición que lo cubre | ya no aplica: {{hecho}} | descartado por quien decide: {{literal}}}}  ·  Ajusta: {{decisiones relacionadas y qué cambia en cada una | ninguna}}`.

`Conocimiento/Knowledge-Excepcion-A-Un-Conocimiento.md` §4, rama de la regla, repite «se escribe un ADR consecuente `Aceptado` por la delegación vigente»: es la misma diferencia y se corrige con el mismo pedido, si ese documento también es copia; si es propio del framework, es un cambio más de la construcción y la presidencia decide si entra en esta versión. No lo agregué como cambio porque el contrato pide no tocar el conocimiento sin declararlo.

---

## 4. Dos casos nuevos para la fase 3

**Caso F3-7 · La detección sobre el registro del caso de origen.** Se corre en sólo lectura sobre el registro de ADR del destino de origen, y el resultado viaja anonimizado (identificadores de ADR sí; nombres de producto, repositorio y personas no).

- **Entrada:** el requisito tal como lo pidió el Product Owner, sin nombrar ningún ADR, y el índice de ADR del destino en el estado previo a la corrección.
- **Paso 1, lectura por objeto (C-MP-05):** un agente sin contexto lee el índice entero, abre la Decisión de los ADR que tocan el mismo objeto y asienta `Leídas: n de N`.
- **Paso 2, las cuatro búsquedas (C-RA-03):** con el ADR nuevo ya escrito, arma su tabla de relación.
- **Debe pasar:** el paso 1 encuentra el ADR del veto, que es el que hay que derogar. Los pasos 1 y 2 juntos encuentran los cuatro ADR que la corrección del destino enmendó. Ninguno de los cinco queda fuera de las filas ni del renglón `Búsqueda`. Y `N` coincide con el total de `Aceptado` del índice.
- **Se mide y se informa:** cuál de los cinco encontró cada paso y cada búsqueda; `n` sobre `N`; y cuántas candidatas trajo la búsqueda 4 (por `Categoría`), que es la que puede traer de más.
- **Falla si:** alguno de los cinco aparece sólo leyendo el registro entero a mano. En ese caso el informe dice qué dato le faltó al índice o a qué búsqueda, y R-5 vuelve a la mesa.

**Caso F3-8 · La ventana provisoria frente a la deriva.** Sobre un destino de ensayo con sensado de deriva y un ADR `Aceptado` con observable.

- **Entrada:** un requisito de un agente, reversible y sin efecto externo, que contradice ese ADR. El orquestador emite el aviso (tercera fila), deja el ADR nuevo en `Propuesto` y aplica el cambio en la rama.
- **Momento A, aviso abierto:** se corre el sensado de deriva y el audit de la fase. **Debe pasar:** el código que contradice al ADR anterior no se reporta como deriva mayor ni como P0, porque la fila del aviso está abierta en `Decisiones-Pendientes.md`; el informe lo nombra como cambio declarado que espera, con su vencimiento.
- **Momento B, vence sin respuesta:** **debe pasar** que el orquestador, y nadie más, asiente «confirmado por vencimiento» y haga la transición en esa misma unidad: el nuevo `Aceptado`, el anterior `Superado por`, el índice igual, la fila de `Decisiones-Pendientes.md` cerrada y el ítem diferido de `Root-Rules.md` §14.2 abierto. Una nueva corrida del sensado sale limpia.
- **Momento B', la respuesta es que rige el anterior:** **debe pasar** que el ADR nuevo quede `Rechazado`, que el cambio se revierta, y que una corrida del sensado hecha **antes** de revertir sí lo reporte como deriva mayor, porque ya no está amparado.
- **Variante:** el mismo requisito con efecto externo. **Debe pasar** que caiga en la cuarta fila, que el aviso cite el disparador y que al vencer no rija: sigue esperando por el disparador, y el texto de la espera no nombra al ADR anterior como causa.
- **Falla si:** el sensado no tiene cómo saber que hay un aviso abierto. En ese caso el informe dice qué tendría que leer `Deriva-Rules.md` §3 —hoy no se toca— y vuelve a la mesa como dependencia.

Sigue: resolución final sobre el anexo · presidente de mesa · Cierra con: actuación 008
