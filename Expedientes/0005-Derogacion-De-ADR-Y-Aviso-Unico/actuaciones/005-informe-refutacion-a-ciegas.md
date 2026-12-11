| Campo | Valor |
|---|---|
| Tipo | informe |
| Fecha | 2026-12-11 |
| Autor | Refutador de la mesa (abogado del diablo) |
| Corrige | — |

# Refutación — Mesa 1506

Refutador, a ciegas. Base: `propuesta.md` (entera), `contrato.md`, `po-literal.md:28-120` y el clon de `IA.SDD` en `31dcdc3`.
Evidencia: E1 cita, E2 medición, E3 caso relatado, E4 juicio. Claves de archivo como en la propuesta (RA, MP, RR, MR, RE, CC, LdD, KEx).
No corrí ninguna medición nueva sobre el destino de origen: no tengo su registro. Donde eso pesa, lo digo.

## 1. El caso de origen, recorrido con el texto aplicado

| Paso | Quién | Qué manda el texto propuesto | ¿Lo detecta? |
| --- | --- | --- | --- |
| 0 | — | El destino trabajó con norma propia («IA.SDD no aplica», `po-literal.md:45`, `:113`) y el pedido entró directo | **Nadie lee el texto.** RR §14.7 (RR:945-951) sólo lo hace llegar por la mesa a pedido y por el expediente. La propuesta lo declara (H-9, riesgo 9) pero no lo asienta como veredicto (O-8) |
| 1 | Quien aplica, antes de aplicar | MP §8.1 «Cuándo corre»: contrastar el requisito con las ADR `Aceptado` «por las cuatro búsquedas de §3.7» | **Dudoso.** De las cuatro, sólo la 3 se puede correr sobre un requisito que todavía no es una ADR (O-1) |
| 2 | Subagente 05, al escribir la ADR nueva | Las cuatro búsquedas y la tabla de relación | **Probable para la 33** (por componente o por categoría), **no asegurado para la 29 y la 08**, que se relacionan por principio y no por cita ni por componente (`po-literal.md:75-76`) |
| 3 | Orquestador | Aviso único, fila 1 o fila 2 | Sí, si el paso 1 o el 2 encontró la 33. La segunda cara del caso (presentar el pedido como «el choque») queda prohibida por el punto 1 del aviso. Quien la cometió no era un actor de IA.SDD |
| 4 | 05, motivos heredados | El motivo del veto pasa a condición | Sí. Es lo mejor resuelto de la propuesta: coincide con `po-literal.md:99-104` |
| 5 | Audit de 05 | Criterio interpretativo «ninguna `Aceptado` contradice a otra» | Sólo leyendo pares; nada dice quién lee ni cuántos |

Conclusión del recorrido: con IA.SDD vigente en el destino, la corrección (pasos 3 y 4) sale bien **si** la detección (pasos 1 y 2) encuentra la ADR. La detección es la pieza menos probada, y es la que falló en el origen.

Un dato que el texto normativo cuenta mal: la ADR-42 estaba «sólo propuesta» (`po-literal.md:77`), no `Aceptado` (O-5).

## 2. Objeciones

### O-1 — La detección usa búsquedas que un requisito todavía no puede correr
- **Ataca:** C-MP-05 («Cuándo corre»), C-RA-03 (las cuatro búsquedas), pregunta 3.
- **Afirmación:** el contraste previo del orquestador se apoya en búsquedas pensadas para una ADR ya escrita, y para un pedido directo sólo una de las cuatro es ejecutable.
- **Evidencia:** E1, `propuesta.md:301-304` y `:524`. La búsqueda 1 pide el identificador de «la ADR que se deroga», que es justo lo que se está buscando. La 4 pide la `Categoría` de una ADR que no existe todavía. La 2 pide CU, RN o NFR, y un requisito nacido de un pedido del Product Owner, de un agente o de una mesa puede no tener ninguno (el propio H-5). Queda la 3, que depende de que la fila «ADRs que lo gobiernan» esté mantenida. E3: en el origen, la 29 y la 08 se relacionan por principio (`po-literal.md:75-76`). E4: no hay medición de que las cuatro búsquedas hubieran encontrado las cinco ADR del caso; los seis casos pedidos a la F3 (`propuesta.md:981`) no la incluyen.
- **Qué ADR mala la pasa:** una que contradice a otra de distinta categoría y distinto componente, sin CU en común. La tabla sale completa, el recuento cierra y los enumerables pasan.
- **Severidad:** P1. **Confianza:** 0,70.
- **Qué cambia:** (a) en MP §8.1, definir el contraste del requisito por su objeto, no por las cuatro búsquedas: leer el índice completo de `Aceptado` (una línea por ADR) y abrir la Decisión de las que tocan el mismo objeto, con `Leídas: n` igual al total de `Aceptado`. La alternativa b de la pregunta 3 se descartó porque «crece con el registro», pero el índice es una tabla de una línea por ADR. (b) En §3.7, sumar esa lectura como búsqueda propia o en lugar de la 4. (c) Caso obligatorio de la F3: correr las búsquedas sobre el registro del destino de origen y asentar cuántas de las cinco ADR aparecen (lo corre su sesión; el resultado viaja anonimizado).

### O-2 — La cuarta fila detiene más de lo que ya se detenía, y ahí la ADR vieja veta
- **Ataca:** C-MP-05, tabla (filas 3 y 4); C-MR-02; preguntas 4 y 5.
- **Afirmación:** «cualquier otro caso» incluye un cambio que pasa la prueba de materialidad contra una ADR que «asienta una decisión que el Product Owner tomó en persona», y ese caso hoy se resuelve solo.
- **Evidencia:** E1. La fila 4 manda el aviso «dentro de la detención o la escalada que ya correspondía por la prueba de materialidad» (`propuesta.md:551`), pero en ese subcaso el cambio **pasa** la prueba: no hay detención previa. La única causa de la espera es la ADR anterior, contra el punto 1 del mismo texto («El ADR anterior no es una causa de detención», `:526`) y contra `:559` («esa ya era una detención por otra causa»). Hoy MR:570-574 y MP:1025-1029 no tienen esa excepción, y LdD:154 la limita a la decisión tomada «en el mismo encargo». El resultado, con silencio: «sigue rigiendo el anterior». Es la alternativa b que la propia propuesta rechaza en `:159` («el veto por otra vía»).
- **Agravante:** el discriminador no se puede evaluar en el parque instalado. `Origen del requisito` es nuevo y no retroactivo; para toda ADR anterior a 13.24 el aviso dirá «no consta» (`:534`), y el texto no dice a qué fila va un «no consta». Tampoco dice si una ADR aceptada en la confirmación de una fase cuenta como «tomada en persona».
- **Diferencia callada con el conocimiento:** la nota de coherencia §5 y D-A declaran dos diferencias (motivo heredado, relacionadas). Ésta —«en persona» contra «en el mismo encargo»— no está declarada, y C-MR-02 deja MR:570-574 sin la excepción que MP sí trae. La propuesta dice que la tercera fila es LdD §3.2 «sin cambios» (`:177`); no lo es.
- **Severidad:** P1. **Confianza:** 0,75.
- **Qué cambia:** (a) fila 3 = todo requisito de agente o mesa que no cae en una causa de detención ya declarada (MP §8.1, MR §7); fila 4 = sólo cuando hay un disparador nombrable, y el aviso lo cita. (b) La excepción por autoría del Product Owner se escribe con el alcance de LdD:154 («en el mismo encargo»), o más ancha pero **declarada** como diferencia en la nota §5 y en D-A, y definida por evidencia: `Origen del requisito` con literal citado; para las ADR sin ese renglón, el control de cambios, el registro de mesa o el historial del archivo; y «no consta» va a la fila 3. (c) MR:570-574 se alinea en el mismo cambio.

### O-3 — «Ya no aplica» exige un hecho que cambió: el motivo viejo ata también a quien decide
- **Ataca:** C-RA-03 (párrafo de motivos), C-RA-13 (último criterio), pregunta 6.
- **Afirmación:** el texto no deja descartar un motivo por autoridad, y eso convierte al motivo viejo en un veto de letra chica.
- **Evidencia:** E1, `propuesta.md:308`: «Que la decisión nueva prefiera otra cosa no es un fundamento: tiene que haber cambiado algo que se pueda abrir», y `:440`. D-5 dice «o la nueva dice por qué ya no aplica», sin esa restricción, y `po-literal.md:29` pide el aviso «para producir una reafirmación o confirmación de la nueva decisión». Caso: el Product Owner, avisado del motivo, lo acepta como riesgo. No cambió ningún hecho. Con el texto propuesto, 05 tiene que inventar una condición o el audit marca incumplimiento.
- **Severidad:** P1. **Confianza:** 0,70.
- **Qué cambia:** un tercer tratamiento en la tabla de motivos heredados: `descartado por quien decide`, con el literal citado. No se puede usar por delegación (filas 3): ahí siguen valiendo sólo `condición` y `ya no aplica` con hecho. El criterio interpretativo se reescribe con los tres.

### O-4 — La fusión como confirmación vale para todas las filas y contradice «su literal»
- **Ataca:** C-MP-05, párrafo «La fusión… es la confirmación».
- **Afirmación:** tal como está, fusionar una entrega que sólo lleva la ADR `Propuesto` y el aviso deroga un veto de la fila 4 sin literal de nadie.
- **Evidencia:** E1, `propuesta.md:555` no distingue filas; la fila 4 exige «Su literal» (`:551`) y MR:626-628 pide la respuesta asentada como testimonio. Quien fusiona puede no ser el Product Owner. Además T1 dice «No hay excepción» a que el agente no fusione (MP:1709-1714), y el párrafo introduce «donde un destino delegó la fusión» sin citar de dónde sale esa delegación (MR §7 disparador 9, LdD §3.4).
- **Severidad:** P2. **Confianza:** 0,70.
- **Qué cambia:** limitar la confirmación por fusión a la fila 2 (el pedido es del propio Product Owner y quien fusiona es él), o quitarla (la reversión parcial ya está prevista en `:1014`). Citar la fuente de la fusión delegada.

### O-5 — El texto normativo afirma como «medido» algo que el literal desmiente
- **Ataca:** C-RA-03 (`:281`), C-MP-05 (`:522`), C-RA-15 (`:459`), CHANGELOG (`:782`).
- **Afirmación:** dice «dos decisiones `Aceptado` opuestas»; la ADR nueva estaba sólo propuesta.
- **Evidencia:** E1, `po-literal.md:77`: «42 | Está sólo propuesta». El contrato §3 dice «vigentes», pero el literal es la fuente de mayor rango.
- **Severidad:** P2. **Confianza:** 0,80.
- **Qué cambia:** redactar el caso como fue: una ADR nueva, propuesta y ya implementada en una rama, contradecía a una vigente sin nombrarla. Importa para el diseño: el estado real del origen es el «provisorio» que la fila 2 legitima (O-6).

### O-6 — La ventana provisoria choca con la deriva mayor, y nadie lo dice
- **Ataca:** C-MP-05, fila 2; §4.0 («No cambian: `Deriva-Rules.md`»).
- **Afirmación:** código que avanza sobre una ADR `Propuesto` mientras la contraria sigue `Aceptado` es, por la regla vigente, deriva mayor.
- **Evidencia:** E1, MP:1481 y `Deriva-Rules.md` §3: una contradicción entre el código y un ADR `Aceptado` es deriva mayor, y su vía 2 pide «aprobación humana explícita». La fila 2 hace avanzar lo pedido sin esa aprobación. ¿El sensado de deriva lo marcaría durante la ventana? Va como pregunta: no corrí el caso.
- **Severidad:** P2. **Confianza:** 0,60.
- **Qué cambia:** una oración en MP §8.1: mientras exista la fila del aviso en `Decisiones-Pendientes.md`, lo provisorio no cuenta como deriva; si la respuesta es que rige el anterior, se revierte y deja de estar amparado.

### O-7 — La enmienda queda a medio definir
- **Ataca:** C-RA-02, C-RA-03, C-RA-04, C-RA-08; preguntas 2 y 3.
- **Afirmación:** el calificador no dice cómo se acumula ni qué pasa cuando cae la ADR que enmendó, y el criterio enmienda/derogación no discrimina.
- **Evidencia:** E1. (a) Ninguna forma para dos enmiendas sobre la misma ADR. (b) Si ADR-YY se deroga, las enmendadas quedan con `enmendado por ADR-YY` apuntando a una `Superado`, y el texto de la enmienda vive ahí; cambiar el calificador no es una de las «dos ediciones permitidas». (c) `propuesta.md:297`: «es enmienda si, aplicada la sustitución declarada, la Decisión de la anterior sigue siendo verdadera»: aplicada la sustitución, cualquier Decisión lo es. (d) E3: en el origen, la 29 recibe una excepción explicada y la 08 una extensión (`po-literal.md:75-76`); con `deroga | enmienda | sin cambio` no queda claro si llevan marca.
- **Severidad:** P2. **Confianza:** 0,65.
- **Qué cambia:** forma de lista (`enmendado por ADR-05, ADR-09`) y validación por prefijo `Aceptado`; regla para la caída de la enmendante (la sucesora declara, por cada enmienda, si la retoma o la revierte, y el calificador se actualiza con su fila); criterio operativo (enmienda = la sustitución alcanza una frase citada y el resto de la Decisión no depende de ella); y decir que una extensión o una excepción explicada es `sin cambio` con fundamento, sin marca, o `enmienda`, pero una de las dos.

### O-8 — El caso de origen, tal como ocurrió, queda fuera, y la devolución no lo dice
- **Ataca:** pregunta 1, H-9, nota de coherencia §8.
- **Afirmación:** el pedido del Product Owner es «para todo producto que se genere con él», y el destino de origen, con norma propia y pedido directo, no recibe la regla.
- **Evidencia:** E1, RR:945-951; `Knowledge-Mesa-De-Expertos-A-Pedido.md`:143 lleva §14 sólo al paso de aplicación de una mesa a pedido. E3, `po-literal.md:113`.
- **Severidad:** P2. **Confianza:** 0,60.
- **Qué cambia:** el veredicto de esa fila en la devolución al origen se escribe «no alcanzado por los orquestadores», y la propuesta ofrece el párrafo que un destino con norma propia puede citar desde su convención de cambios (RR §14.7 ya lo sugiere). H-9 deja de ser una pregunta.

### O-9 — Sobra algo, y hay dos descalces menores
- **Ataca:** C-RA-10, C-RA-12, C-RA-13, C-RA-14, C-RE-03, C-CC-03/04.
- **Afirmación:** la versión puede ser más chica sin perder D-1 a D-6.
- **Evidencia:** E1/E4. (a) El anti-patrón «ADR vigente usada como veto» y su pregunta guía describen una conducta del orquestador que el audit de 05 no puede ver en los artefactos; ya vive en MP §8.1. Sin él, RA queda en 14/10/4 y el total en 241/118/123. (b) C-RE-03 repite lo que RE ya hereda por cita (`:106`). (c) Una fila por cada candidata `sin cambio` engorda toda ADR (riesgo 3 y 4 admitidos): alcanza con listar los identificadores en el renglón `Búsqueda` y dejar filas sólo para `deroga` y `enmienda`. (d) El criterio de motivos heredados cubre sólo `deroga`; §4.3 lo pide también para `enmienda`. (e) El prompt de 05 dice «devolvé la ADR nueva en `Propuesto`» y la fila 3 dice «nace `Aceptado`».
- **Severidad:** P3. **Confianza:** 0,70.

### O-10 — El silencio se decide por origen, y pisa la regla vigente del default
- **Ataca:** C-MP-05, columna «Si no hay respuesta»; pregunta 4.
- **Afirmación:** la fila 4 fija «sigue rigiendo el anterior» aunque el `SI NO RESPONDÉS` de la detención tenga un default que avanza.
- **Evidencia:** E1. RR:890-892: «Un default tomado por silencio… se reintegra como decisión vigente… sólo si es arquitectónico, un ADR». MP:1029: lo que se detiene sale con «default que avanza». KEx §4 ya separa por reversibilidad: camino reversible, provisorio; no reversible, se espera. `po-literal.md:65`: si viene de agentes, «aviso… y su vencimiento, así lo ves antes de que rija», es decir, con un plazo tras el cual rige. La fila 4 no tiene plazo ni salida.
- **Severidad:** P2. **Confianza:** 0,65.
- **Qué cambia:** decidir el silencio por reversibilidad, como KEx §4, para las filas 2 y 4 por igual: camino reversible, avanza como provisorio sin pasos irreversibles; no reversible o con efecto externo, espera por esa causa. Y decir qué prevalece entre esta tabla y RR §14.5.

## 3. Las siete decisiones de diseño

| Pregunta | Veredicto | Cómo |
| --- | --- | --- |
| 1. Orquestador correspondiente (dos hogares y una cita por puerta) | **ACOTAR** | La estructura sostiene. Falta definir el contraste del requisito (O-1) y asentar el límite de RR §14.7 como veredicto (O-8). C-RE-03 es prescindible |
| 2. Vocabulario (`Superado por` se conserva; «deroga» es el acto; calificador `enmendado por`) | **SOSTIENE**, con el calificador acotado | El literal propio del Product Owner es el verbo: «derogar un adr anterior», «la derogación» (`po-literal.md:54`). «Derogada por ADR-NN» es frase de la secretaria (`:66`), aprobada en bloque. La propuesta respeta el literal, no lo reemplaza. La otra opción cuesta un major, migrar destinos y tocar KEx:109 y LdD §5.2, que son copia (restricción 2). La pregunta al Product Owner tiene que salir con default A y sin frenar la F2. Dato que la propuesta calla: su propio calificador ya obliga a los validadores de destino a aceptar un literal nuevo (riesgo 6), así que «costo ninguno» vale para lo emitido, no para las compuertas. Calificador: O-7 |
| 3. Colaterales (enmienda declarada en la nueva; búsqueda declarada) | **ACOTAR** | La enmienda no debilita la inmutabilidad más de lo necesario: el cuerpo no se toca, y es la práctica aprobada en `po-literal.md:59` («la vieja quedó con una nota»). Un camino más simple (sólo fila de control de cambios, sin calificador) es menos visible y no lo recomiendo. Falta O-7. La búsqueda: O-1 |
| 4. Aviso único (cuatro filas por origen) | **ACOTAR** | Filas 1 y 2 sostienen. Fila 1: «o lo que decidía» es ambiguo; precisar «o declara conocer la decisión anterior». Filas 3 y 4: O-2 y O-10. Fusión como confirmación: O-4. Ninguna fila aplica la nueva en silencio (D-4 se cumple). La fila 4 sí deja vetar a la vieja en el subcaso de O-2 (D-3) |
| 5. Composición con LdD «por alcance» | **ACOTAR** | Es una diferencia declarada en dos puntos (motivo heredado, relacionadas) y con dependencia D-A bien armada. Hay una tercera diferencia sin declarar (O-2). Se alinea o se declara, y se suma a D-A |
| 6. Motivo viejo como condición (repartido en tres secciones) | **ACOTAR** | El lugar sostiene y las secciones siguen siendo diez. Falta el tercer tratamiento (O-3) |
| 7. Criterios de aceptación | **ACOTAR** | Los enumerables cierran la forma y la propuesta lo admite. Ajustes de O-9, más el criterio que nazca de O-1 (`Leídas` igual al total de `Aceptado`) |

Autonomía (punto 7 del encargo): el aviso no agrega preguntas en las filas 1 y 3. Agrega una en la fila 2, que es la que el Product Owner pidió. Agrega una indebida en el subcaso de O-2.

Tamaño (punto 6): siete archivos es proporcionado al número de puertas. La versión más chica sale de O-9 y no cambia la arquitectura.

## 4. Dictamen

**MEJORAR_PLAN.** La arquitectura de la propuesta sostiene y cumple D-1, D-2 y D-6. No cierra del todo D-3, D-4 ni D-5. Lista:

1. O-1: contraste del requisito por objeto con lectura completa del índice y recuento; ensayo de F3 sobre el registro de origen. **Bloquea.**
2. O-2: rehacer el corte entre las filas 3 y 4; alinear o declarar la diferencia con LdD:154 y MR:570-574; definir «no consta». **Bloquea.**
3. O-3: tercer tratamiento `descartado por quien decide`, con literal. **Bloquea.**
4. O-4: fusión como confirmación sólo en la fila 2, o fuera.
5. O-5: corregir el relato del caso («propuesta», no `Aceptado`) en los cuatro lugares.
6. O-6: una oración sobre la ventana provisoria y la deriva.
7. O-7: acumulación del calificador, caída de la enmendante, criterio enmienda/derogación, extensión y excepción.
8. O-8: veredicto «no alcanzado» y párrafo ofrecido a destinos con norma propia.
9. O-10: silencio por reversibilidad; precedencia con RR §14.5.
10. O-9: recortes y descalces menores.

Lo que no verifiqué: que las cuatro búsquedas encuentren o no las cinco ADR del origen (no tengo el registro), y el comportamiento real del sensado de deriva en la ventana provisoria. Las dos van como caso de la F3.

Sigue: resolución de la presidencia · presidente de mesa · Cierra con: actuación 006
