| Campo | Valor |
|---|---|
| Tipo | informe |
| Fecha | 2026-12-11 |
| Autor | Diseñador de la mesa (auditor) |
| Corrige | — |

# Propuesta — Mesa 1506: una ADR nueva deroga a la anterior; aviso único ante contradicción

Diseñador de la mesa. Base: `IA.SDD` `main` `31dcdc3`, framework 13.23. Fecha: 2026-12-11.
Esta propuesta sólo diseña. No aprueba nada y no escribió en ningún repositorio.

Convenciones de este documento:

- Las citas `archivo:línea` son del clon en `31dcdc3`. Claves: **RA** = `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md`, **MP** = `SDD/Devs/Orchestrator/Master-Prompt.md`, **RR** = `SDD/Devs/Rules/Root-Rules.md`, **MR** = `SDD/Devs/Rules/Mesa-Rules.md`, **RE** = `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md`, **CC** = `SDD/Devs/Rules/Catalogo-De-Criterios.md`, **LdD** = `Conocimiento/Knowledge-Logica-De-Decision.md`, **KEx** = `Conocimiento/Knowledge-Excepcion-A-Un-Conocimiento.md`, **RB** = `SDD/Devs/Rules/Rules-Backlog-Tecnico.md`.
- Todo bloque «reemplazar» se copió del archivo con un guion que extrae las líneas por número y verifica una subcadena esperada. No hay texto de memoria.
- Todos los números de línea son del archivo en `31dcdc3`, antes de aplicar nada. Dentro de un mismo archivo conviene aplicar los cambios de abajo hacia arriba, o ubicar cada uno por el texto citado: cada inserción corre las líneas que le siguen.
- Los 21 bloques «reemplazar» y las 22 anclas de «agregar después de la línea N» se comprobaron contra el clon al cerrar este documento.
- El género de «ADR» sigue al de cada archivo: femenino en RA (6 usos contra 4), masculino en MP (10 contra 1), RR, MR y CC. Los estados quedan en masculino, como están.
- La fecha de las filas de control de cambios es 2026-12-11. Si la construcción se fusiona otro día, usa la suya.

---

## 1. Relevamiento: qué dice la norma hoy

| # | Qué dice | Cita |
| --- | --- | --- |
| R-01 | Una ADR aceptada es inmutable. Si la decisión cambia, se crea una `ADR-YY` y la anterior pasa a `Superado por ADR-YY` sin reescribirse. Prohibido editar el cuerpo | RA:132-133 |
| R-02 | Las ADR no se versionan en el mismo archivo. La nueva y la anterior coexisten en `Adrs/` | RA:154 |
| R-03 | Los estados son cuatro: `Propuesto`, `Aceptado`, `Superado por ADR-YY`, `Rechazado`. La lista está en tres lugares y coincide | RA:170, RA:199, RA:351 |
| R-04 | En una ADR aceptada, «la única edición permitida es el cambio de estado a `Superado por ADR-YY`» | RA:206 |
| R-05 | El Contexto pide «qué CU, RN o NFR lo motivan», y §3.4 prohíbe la ADR «huérfana de motivación», siempre contra NB, CU, RN o NFR | RA:197, RA:139 |
| R-06 | Referencias pide «otras ADR relacionadas», sin decir con qué relación ni cómo se buscan | RA:205 |
| R-07 | El índice lleva identificador, título, estado, fecha y categoría. Su tabla tipo muestra `Superado por ADR-00005` | RA:131, RA:244-246 |
| R-08 | Anti-patrón «ADR aceptada editada para reflejar nueva decisión» y su pregunta guía | RA:276, RA:330 |
| R-09 | El prompt del subagente 05 repite la inmutabilidad en una línea | RA:488 |
| R-10 | El orquestador exime a las ADR del archivado: «la anterior queda en `Adrs/` con estado `Superado por ADR-YY`» | MP:509 |
| R-11 | La prueba de materialidad: lo aditivo, reversible, sin riesgo y sin efecto externo «se resuelve —si choca con un ADR propio, con un ADR consecuente— y se declara en la entrega» | MP:1025-1029 |
| R-12 | Si corregir algo «cambia una decisión que el humano ya tomó», se detiene | MP:962-966 |
| R-13 | `Decisiones-Pendientes.md` es el registro único de lo que está abierto, y el lote de la fase sale junto | MP:617-626 |
| R-14 | El código que contradice un ADR `Aceptado` es deriva mayor. Su vía 2 es «un ADR nuevo que supere al anterior con aprobación humana explícita» | MP:1481; `Deriva-Rules.md`:164 |
| R-15 | El agente no fusiona: «el merge es el punto donde alguien que no escribió el cambio lo mira» | MP:1709-1714 |
| R-16 | La entrega lleva `Apartamientos`: «de qué prompt de implementación, ADR o regla vigente se apartó esta unidad» | MP:1756 |
| R-17 | Un documento de conocimiento es consultivo: «ante conflicto con el archivo de reglas de la categoría que lo consume manda la regla» | MP:577 |
| R-18 | §8.1 gobierna las detenciones y «la leen los tres orquestadores»; los otros dos la citan y no la redefinen | MP:886-888 |
| R-19 | La compuerta mecánica toma como reglas los anti-patrones `[enumerable]` de la regla de la categoría en curso. El banco de casos es del destino | MP:1296-1301, MP:1412-1424 |
| R-20 | Precedencia entre reglas del framework: un criterio, «viaja o no viaja». La fecha se descartó porque un control de cambios fecha la versión del archivo y no la sección | RR:786-808 |
| R-21 | Reintegración: cuatro canales (incremento, plan de mesa, expediente, pedido directo). La clase «diseño interno» lleva «un ADR nuevo que supera al anterior, nunca reemitido» | RR:855-877 |
| R-22 | Un default tomado por silencio se reintegra como decisión vigente, con un ítem diferido de evento abrible. Una fila de alcance nunca se asienta por silencio | RR:890-894 |
| R-23 | A un destino con norma propia, la regla le llega sólo por la mesa a pedido y por el expediente | RR:945-951 |
| R-24 | La mesa: un ADR propio que choca con un cambio aditivo y reversible «se supera, acota o ratifica con un ADR consecuente» que la mesa escribe `Aceptado` por delegación | MR:570-574 |
| R-25 | Disparador 7: reapertura de una decisión cerrada del contrato de entrada, sólo si es contradictoria | MR:584 |
| R-26 | Las escaladas llevan `SI NO RESPONDÉS`, y la respuesta del humano se asienta como testimonio | MR:617-620, MR:626-628 |
| R-27 | La reanudación lista en R0 los expedientes sin reintegrar y no escribe. La salida D lleva a la mesa un cambio de alcance no asentado. «La decisión viaja, y por eso no se vuelve a preguntar» | RE:148-153, RE:418-424, RE:497-499 |
| R-28 | Conocimiento, pregunta 4: una norma «del propio destino» se supera con una decisión consecuente | LdD:86-90 |
| R-29 | Conocimiento §3.2: «una decisión propia no es un veto»; la consecuente queda `Aceptada`; «se avisa en el cierre, pero no se pregunta»; no supera «una decisión que quien pidió tomó en el mismo encargo» | LdD:146-154 |
| R-30 | Conocimiento §5.2: el esqueleto de la consecuente dice «supera, acota o ratifica y acota», y su `Límite` es «la condición de la pregunta 3» | LdD:250-256 |
| R-31 | Conocimiento de excepciones, rama de la regla: «un ADR `Aceptado` sólo lo supera otro ADR aprobado». El silencio de quien pidió «no asienta nada» | KEx:109, KEx:121 |
| R-32 | Clases del cambio: «diseño interno reabre sólo `Backlog-Tecnico.md` y el ADR» | RB:193-201 |
| R-33 | El catálogo de criterios rutea «el código contradice un ADR `Aceptado`» y cuenta 11 anti-patrones de RA (7 enumerables, 4 interpretativos) sobre un total de 238 | CC:49, CC:115, CC:130 |

Medición propia que suma a los chequeos M1 a M8 del contrato (comando: `grep -rn -i --include='*.md' --exclude-dir=_legacy 'derog' SDD Conocimiento PROMPTS Templates Examples README.md`): «derogar» aparece 24 veces en el árbol vivo, siempre con el sentido corriente de dejar sin efecto una regla del framework. Dos de esas apariciones son de conocimiento y hablan de decisiones: LdD:152 («sin derogarla») y `Knowledge-Conformacion-Pull-Request-Automatico.md`:101. Ninguna usa la palabra con otro referente. «Enmendar» y «enmienda» no tienen ningún uso normativo (`grep -rn -i 'enmend\|enmiend'`: dos coincidencias, las dos fuera de reglas sobre ADR).

Fuentes externas abiertas para esta propuesta (no van al conjunto normativo, que es autosuficiente; van al expediente):

| Qué sostiene | Cita literal | URL |
| --- | --- | --- |
| La anterior se conserva y se marca | «If a decision is reversed, we will keep the old one around, but mark it as superseded.» | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions |
| Inmutable al aceptarse; la nueva se propone, se acepta y recién ahí reemplaza | «When the team accepts an ADR, it becomes immutable. If new insights require a different decision, the team proposes a new ADR. When the team accepts the new ADR, it supersedes the previous ADR.» · «If the team approves the new ADR, the owner should change the state of the old ADR to **Superseded**.» | https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html |
| Una misma ADR nueva reemplaza a unas y enmienda a otra, y la marca queda en las dos puntas | «The status of the superceded ADR is changed to record that it has been superceded by the new ADR.» · «REVERSE-LINK is the description of the link created in the existing ADR that will refer to the new ADR.» · `adr new -s 3 -s 4 -l "5:Amends:Amended by" Use Riak CRDTs to cope with scale` | https://github.com/npryce/adr-tools/blob/master/src/_adr_help_new |

Lo que ninguna de las tres fuentes trae, y es diseño propio de esta propuesta: el aviso único, el motivo heredado como condición y la búsqueda declarada de las relacionadas.

---

## 2. Huecos contra la regla del Product Owner

Escala de evidencia: E1 cita del árbol; E2 medición reproducible; E3 caso observado y relatado; E4 juicio. Severidad P0 a P3. Confianza entre 0 y 1.

| Id | Hueco | Evidencia | Sev. | Conf. |
| --- | --- | --- | --- | --- |
| H-1 | **Nada obliga a la ADR nueva a nombrar a la que deja sin vigencia.** La regla dice que la anterior «pasa a» `Superado`, pero no quién la busca ni dónde lo declara la nueva. Dos ADR `Aceptado` opuestas cumplen todos los criterios de §6 | E1: RA:132, RA:205, RA:351. E2: M2 del contrato (0 apariciones de «deroga», «reemplaza», «enmienda» junto a ADR). E3: el caso de origen | P1 | 0,90 |
| H-2 | **Ninguna regla dice qué hacer cuando un pedido contradice una ADR vigente.** Lo que hay cubre dos bordes: el cambio aditivo de un agente (ADR consecuente) y la decisión que el humano ya tomó (se detiene). Un pedido del Product Owner contra una ADR no tiene camino, y por eso se observaron las dos fallas: cumplirlo callando la ADR, y devolvérselo como si la ADR lo vetara | E1: MP:1025-1029, MP:962-966, MR:570-574. E3: el caso de origen | P1 | 0,90 |
| H-3 | **Ajustar una ADR relacionada no tiene vehículo.** La única edición permitida es el cambio a `Superado`. El conocimiento ya nombra «acota» y «ratifica y acota», pero RA no tiene marca para la ADR acotada, que se sigue leyendo entera como vigente | E1: RA:206, RA:170, LdD:152, LdD:253 (M1 y M3 del contrato) | P1 | 0,85 |
| H-4 | **El motivo de la ADR derogada no tiene dónde quedar.** Las diez secciones no lo piden. El `Límite` del conocimiento es la condición de riesgo del cambio nuevo, no el fundamento de la decisión vieja | E1: RA:197-206, LdD:256 (M7) | P1 | 0,80 |
| H-5 | **El origen del requisito está limitado a la cadena upstream.** Una ADR que nace de una orden del Product Owner, de un hallazgo de un agente o de una mesa no puede citar su motivación sin forzar un CU o una RN. Sin ese dato, el aviso no puede decir «quién la tomó» | E1: RA:197, RA:139 (M5) | P2 | 0,85 |
| H-6 | **La puerta por la que entra un requisito posterior al handoff no mira las ADR.** La reintegración nombra «un ADR nuevo que supera al anterior» sólo en la clase «diseño interno»; en «compromiso» dice «05 (ADR…) si hay decisión». El canal «pedido directo» no tiene orquestador: sólo la línea de la entrega | E1: RR:867, RR:875-876 | P2 | 0,80 |
| H-7 | **La entrega admite apartarse de un ADR vigente con una línea.** `Apartamientos` lo declara y el ADR sigue `Aceptado`: la contradicción queda dicha en el pedido de fusión y viva en el registro | E1: MP:1756 | P2 | 0,75 |
| H-8 | **El conocimiento y el paso 4 aprobado por el Product Owner difieren en el momento del aviso** cuando el requisito nace de agentes: «se avisa en el cierre, pero no se pregunta» contra «así lo ves antes de que rija». No se contradicen si se separa por materialidad y por origen (§3, pregunta 5), pero el esqueleto del conocimiento no trae ni el motivo heredado ni las relacionadas | E1: LdD:153-154, LdD:250-256; `po-literal.md`:65 (M6) | P2 | 0,70 |
| H-9 | **A un destino con norma propia la regla no le llega por los orquestadores**, y el caso de origen fue una mesa que declaró que la norma del framework no aplicaba. Esta propuesta no toca el conocimiento de la mesa a pedido. ¿Hace falta una dependencia más sobre ese documento? Va como pregunta | E1: RR:945-951. E3: `po-literal.md`:45 y :113 | P2 | 0,60 |
| H-10 | **El género de «ADR» y de sus estados está mezclado** (M8). Esta propuesta no lo unifica y no lo agrava: sigue el uso de cada archivo | E2: recuento por archivo, en las convenciones de arriba | P3 | 0,90 |

Ningún hueco es P0: nada de lo emitido es falso, y lo que falta es una regla.

---

## 3. Decisiones de diseño, por pregunta del contrato

### Pregunta 1 — ¿Cuál es «el orquestador correspondiente»?

Alternativas:

- **A. Sólo `Master-Prompt.md`**, que es «el orquestador» en sentido estricto.
- **B. Una copia de la regla en cada puerta**: los tres orquestadores, la regla de la mesa, la de reintegración y la de la categoría 05.
- **C. Dos hogares y una cita en cada puerta.** El registro (la cadena, los verbos, la búsqueda, los motivos) vive en RA §3.7. La conducta del orquestador (el aviso) vive en MP §8.1. Cada una de las demás puertas lleva un párrafo que cita a las dos.

Elegida: **C**. MP §8.1 ya es la sección que leen los tres orquestadores (MP:886-888), así que el aviso escrito ahí lo heredan la reanudación y la migración sin copiarlo. A descarta la puerta por la que entró el caso de origen, que fue posterior al handoff. B obliga a mantener seis textos iguales.

| Puerta por la que un requisito puede chocar con una ADR vigente | Dónde va el texto |
| --- | --- |
| Generación, en cualquier fase | MP §8.1, subsección nueva «El aviso de derogación»; línea `Derogaciones` del cierre de unidad y de §12.1 T4 |
| Reintegración posterior al handoff, en sus cuatro canales, incluido el pedido directo | RR §14.2, párrafo nuevo y fila «diseño interno» |
| Reanudación | RE §2 (R0 paso 4) y §4 (salida D). Lo demás, por la cita a MP §8.1 que ya tiene |
| Migración normativa | Ningún texto: sigue MP §8.1 por cita (8 citas a §8.1 en `Master-Prompt-Migracion.md`) |
| Subagente 05 | RA §3.7 nueva, §4.3, §4.6, §4.7, §5.5, §6 y el prompt de §8 |
| Mesa de evaluación | MR §7, párrafo nuevo antes de la lista |
| Deriva mayor (el código contradice un ADR) | Ningún texto: su vía 2 ya cita RA §3 y cae en la última fila de la tabla del aviso |
| Mesa a pedido en un destino con norma propia | Fuera de esta propuesta (H-9) |

Lectura alternativa legítima: «el orquestador correspondiente» es sólo el de generación. La descarté porque el Product Owner pidió que la regla valga «para todo producto que se genere con él», y un producto generado pasa la mayor parte de su vida después del handoff.

### Pregunta 2 — Vocabulario: ¿`Superado por` o `Derogada por`? ¿Estado para la enmienda?

Alternativas para el nombre:

| Alternativa | Qué cambia | Costo para un destino generado con 13.23 | Versión |
| --- | --- | --- | --- |
| **A. El estado sigue siendo `Superado por ADR-YY`; «derogar» nombra el acto** y lo escribe la ADR nueva («Deroga a ADR-XXXXX») | Ningún estado cambia de nombre | Ninguno: sus ADR siguen cumpliendo | minor, 13.24 |
| B. El estado pasa a `Derogado por ADR-YY` | Tres listas de estados, el índice, la exención de MP §5.1, el conocimiento de excepciones (KEx:109) y el esqueleto de LdD §5.2 | Toda ADR en `Superado por` deja de cumplir. Hay que migrar cada destino y declarar el renombre en el bloque de impacto | major, 14.0 |
| C. Valen los dos nombres | Dos formas para un mismo estado | Ninguno hoy, pero la compuerta tiene que aceptar dos literales para siempre | minor, con un sinónimo |

Elegida: **A**. Tres motivos. El estado ya dice lo que el Product Owner pide: la anterior no se borra y nombra a su sucesora. «Superado» es la traducción del término de industria (*superseded*), que las tres fuentes abiertas usan como nombre del estado. Y el conocimiento, que no se puede editar acá, ya usa «supera» para el acto y «derogarla» como su sinónimo (LdD:152): con A los dos textos se leen juntos sin tocar la copia.

La otra lectura: el objetivo del contrato dice que la vieja «queda “derogada por ADR-NN”», y eso se puede leer como el literal del estado. Si el Product Owner quiere ver esa palabra en la cabecera de la ADR vieja, es la alternativa B y cuesta un major con migración. Lo dejo como pregunta al revisor; no como defecto de A.

Alternativas para la enmienda de una colateral:

- **i. Sin marca en la enmendada**: sólo la nueva lo dice. Rechazada: es la misma derogación en una sola punta, a escala parcial. Quien llega por archivo a la enmendada lee como vigente una parte que ya no rige.
- **ii. Un quinto estado `Enmendado`** que reemplaza a `Aceptado`. Rechazada: la ADR enmendada sigue vigente en todo lo demás, y un estado distinto de `Aceptado` la saca de los filtros que buscan lo vigente.
- **iii. Un calificador sobre `Aceptado`**: `Aceptado, enmendado por ADR-YY`. **Elegida.** El estado sigue siendo `Aceptado`, el índice lo muestra porque copia el estado, y un destino de 13.23 no tiene ninguna ADR en esa forma, así que nada deja de cumplir.
- **iv. Un campo de cabecera aparte** (`Enmendado por:`). Viable y más prolija para un validador de estados, pero el índice no lo mostraría sin una columna nueva.

### Pregunta 3 — Colaterales: cómo se ajustan y cómo se encuentran

Alternativas para ajustarlas:

- **1. Una ADR propia por cada colateral**, que la deroga y la reemite con el ajuste. No toca la regla de inmutabilidad. En el caso de origen habrían sido cinco ADR en lugar de una, cuatro de ellas repitiendo lo que no cambió.
- **2. Enmienda declarada en la ADR nueva, más el calificador en la enmendada.** El texto de la enmienda («donde decía X, rige Y») vive en la nueva. En la vieja cambia sólo el estado, con su fila de control de cambios.
- **3. Una nota de enmienda dentro del cuerpo de la vieja.** Rechazada: es editar el cuerpo.

Elegida: **2**, y es un **cambio explícito de la regla de inmutabilidad** (restricción 4 del contrato): RA §3.3 punto 4 y §4.3 punto 10 pasan de «la única edición permitida» a dos ediciones permitidas, y ninguna toca el cuerpo. El porqué: sin marca en la enmendada el registro vuelve a decir dos cosas, que es el defecto de origen. Es además la práctica de la herramienta de referencia del formato, que escribe el enlace inverso en la ADR existente. La alternativa 1 sigue disponible cuando cae la decisión entera de la colateral: eso es derogación, no enmienda, y §3.7 da el criterio para distinguirlas.

Alternativas para encontrarlas:

- **a. A juicio de quien escribe.** Es lo que hay (RA:205) y lo que falló.
- **b. Revisar todas las ADR vigentes contra la nueva.** Completo, y crece con el registro.
- **c. Búsqueda declarada**: cuatro búsquedas por identificador y por categoría, con el patrón y el recuento escritos en la ADR. **Elegida.** La lista de candidatas se puede recalcular (RR §10); el veredicto de cada candidata se decide leyendo. Si una búsqueda trae demasiado, se ve en el recuento.

### Pregunta 4 — El aviso único

Forma: un bloque de nueve renglones (`QUÉ DECÍA`, `QUIÉN LA TOMÓ`, `POR QUÉ`, `QUÉ SE PIDE AHORA`, `QUÉ PROPONE EL NUEVO`, `QUÉ HEREDA`, `QUÉ MÁS TOCA`, `QUIÉN CONFIRMA`, `SI NO RESPONDÉS`). El texto exacto está en §4.2 de esta propuesta.

A quién va, y qué pasa si nadie responde. Alternativas:

- **a. El silencio siempre confirma.** Simple, y deja que un agente derogue por silencio una decisión que el Product Owner tomó en persona.
- **b. El silencio nunca confirma y lo pedido espera.** Es el veto por otra vía: la ADR vieja frena al pedido nuevo.
- **c. Depende del origen del requisito.** **Elegida**, en cuatro filas:

| Origen del requisito | Aviso | Confirma | Sin respuesta |
| --- | --- | --- | --- |
| Product Owner, y el pedido ya nombra el ADR o lo que decidía | Constancia en el cierre | El propio pedido | No aplica |
| Product Owner, y el pedido no lo nombra | A él, en el momento o en el lote | Su literal | Lo pedido avanza como provisorio, sin pasos irreversibles |
| Agente o mesa, el cambio pasa la prueba de materialidad y el ADR anterior no asienta una decisión del Product Owner | En el cierre o en la resolución; no es pregunta | La delegación vigente | No aplica; se ve en la entrega antes de fusionar |
| Agente o mesa, en cualquier otro caso | Al Product Owner, dentro de la detención que ya correspondía | Su literal | Sigue rigiendo el anterior |

Cómo no se repite: el aviso emitido se asienta en la fila de control de cambios del ADR nuevo y, mientras no esté confirmado, en una fila de `Decisiones-Pendientes.md`. Quien encuentre la fila lo lista y no vuelve a avisar. «Una vez» es una vez por par de ADR.

El aviso no es una quinta familia de detención. Sólo la última fila espera, y esa espera ya existía por otra causa.

### Pregunta 5 — Composición con `Knowledge-Logica-De-Decision` §3.2 y §3.3

Dos lecturas legítimas:

- **Lectura A: se componen por alcance.** El conocimiento §3.2 gobierna un caso acotado: una decisión propia del destino frente a un cambio que pasa las preguntas 1 a 3 (aditivo, reversible en una línea, sin riesgo). Ahí la consecuente queda `Aceptada` por delegación y se avisa en el cierre. Eso es la tercera fila de la tabla de arriba, sin cambios. El paso 4 del Product Owner («así lo ves antes de que rija») se cumple por construcción: en este método el agente no fusiona (MP:1709-1714), de modo que nada rige en la rama principal hasta que el humano ve la entrega, que lleva la línea `Derogaciones`. Lo que el conocimiento no cubre —el pedido del Product Owner que contradice un ADR, y el requisito de un agente que no pasa la prueba— son las otras filas, y las escribe la norma.
- **Lectura B: todo requisito nacido de agentes espera.** El ADR nuevo queda `Propuesto` hasta la respuesta del Product Owner, también en lo aditivo. Contradice LdD:151 («la deja `Aceptada` y sigue») y LdD:153 («no se pregunta»), y devuelve al lote las consultas que la versión 13.23 sacó.

Elegida: **A**. La restricción 2 pide resolver en la norma. El caso de origen no habría caído en la tercera fila: tocaba adónde van los datos, que es efecto externo, y por eso iba a la cuarta. Y el Product Owner pidió «sin bloquear». Donde la norma agrega algo que el conocimiento no dice (el motivo heredado, las relacionadas), manda la norma por MP:577.

Residuo que dejo a la vista: en un destino que delegó la fusión en el agente, la tercera fila rige antes de que el humano la vea. Para las otras filas la propuesta lo cierra con una frase («esa delegación no alcanza a una unidad con un aviso sin confirmar»). Para la tercera no lo cierra, porque hacerlo es la lectura B. Va como duda al refutador.

La copia del conocimiento **no se edita**. Queda una dependencia recomendada con el texto exacto para la fuente (§6).

### Pregunta 6 — El motivo viejo como condición

Alternativas para el lugar:

- **1. Una undécima sección obligatoria** («Motivos heredados»). Rompe «las diez secciones» que citan RA:350 y el criterio de §6, y haría incumplir a toda ADR ya emitida.
- **2. Dentro de «Consecuencias negativas».** El motivo de la anterior no es una consecuencia de la nueva.
- **3. Repartido en tres secciones que ya existen.** La tabla de motivos heredados va en Contexto, las condiciones en Decisión como lista numerada, y su verificación en Métricas de validación. **Elegida**: las secciones siguen siendo diez.

Cómo se verifica: es enumerable que la tabla exista, que tenga al menos una fila por ADR derogada y que cada fila lleve tratamiento y verificación. Es interpretativo que la condición cubra de verdad el motivo, y que un «ya no aplica» se apoye en un hecho que cambió.

No acuñé identificadores para las condiciones («C1», «C2»): RR §9.5 obliga a clasificar toda familia viva, y un ordinal dentro de la sección Decisión alcanza.

### Pregunta 7 — Criterios de aceptación

Uno cambia y seis son nuevos, en RA §6. El texto exacto está en §4.1.

| Criterio | Marca | ¿Lo cubre la compuerta de MP §10.0? |
| --- | --- | --- |
| Estado declarado, con el calificador (cambia) | `[interpretativo]`, como estaba | No |
| Tabla de relación con su renglón `Búsqueda` y recuento igual al de filas | `[enumerable]` | Sí: presencia de la tabla y comparación de dos números |
| Derogación y enmienda con sus dos puntas, e índice igual | `[enumerable]` | Sí: cruce de identificadores y estados entre archivos |
| Tabla de motivos heredados, con tratamiento y verificación por fila | `[enumerable]` | Sí: presencia y celdas no vacías |
| Origen del requisito con su cita | `[enumerable]` | Sí: presencia del rótulo `Origen del requisito` |
| Ninguna ADR `Aceptado` contradice a otra sin relación declarada | `[interpretativo]` | No: hay que leer las dos |
| Cada condición cubre su motivo; cada «ya no aplica» tiene un hecho | `[interpretativo]` | No |

La compuerta los toma por el camino que ya existe: los tres primeros enumerables entran además como anti-patrones `[enumerable]` de RA §4.7, que es el conjunto que MP:1297 le asigna. No propongo una comprobación transversal nueva en §10.0, porque estas reglas son de una categoría y no de todo el árbol. Cada destino tiene que sumar a su banco el caso que ejerce cada una (MP:1412-1424); el framework no distribuye casos.

Qué ADR mala pasaría cada enumerable, y por qué no alcanzan solos:

| Enumerable | Qué ADR mala lo pasa | Qué lo ataja |
| --- | --- | --- |
| Tabla de relación presente | Una con la búsqueda bien hecha y el veredicto `sin cambio` sobre una ADR que sí contradice | El interpretativo «ninguna `Aceptado` contradice a otra» |
| Dos puntas | Una derogación coherente en las dos puntas, pero de la ADR equivocada | El audit, leyendo |
| Motivos heredados | Una fila con una condición que no cubre el motivo, o un «ya no aplica» sin hecho | El segundo interpretativo |
| Origen del requisito | Un rótulo con una cita que no dice lo que se le atribuye | D9, que ya exige evidencia verificable |

Por eso ninguno de los cuatro sirve solo como compuerta de la regla: cierran la forma, y la contradicción la sigue encontrando quien lee.

---

## 4. Propuesta normativa, con el texto exacto por archivo

### 4.0 Versiones

| Archivo | De | A | Sube |
| --- | --- | --- | --- |
| `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` | 4.6 | **4.7** | minor |
| `SDD/Devs/Orchestrator/Master-Prompt.md` | 8.22 | **8.23** | minor |
| `SDD/Devs/Rules/Root-Rules.md` | 8.9 | **8.10** | minor |
| `SDD/Devs/Rules/Mesa-Rules.md` | 1.6 | **1.7** | minor |
| `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md` | 1.15 | **1.16** | minor |
| `SDD/Devs/Rules/Catalogo-De-Criterios.md` | 1.20 | **1.21** | minor |
| `SDD/Devs/Guides/Coherencia-Derogacion-De-ADR.md` | — | **1.0** | nuevo |
| `Expedientes/0005-Derogacion-De-ADR-Y-Aviso-Unico/` | — | — | nuevo |
| `CHANGELOG.md` | — | entrada **13.24** | — |
| `_legacy/13.23/` | — | copia del conjunto superado | — |

**Framework: 13.24, minor.** Una salida emitida bajo 13.23 sigue cumpliendo. El estado `Superado por ADR-YY` no cambia de nombre. Las secciones del ADR siguen siendo diez. El calificador `enmendado por` es una forma nueva que ningún destino tiene. Las ediciones permitidas a una ADR aceptada pasan de una a dos, que es más permisivo. Y las obligaciones nuevas (tabla de relación, motivos heredados, origen del requisito) rigen para las ADR con fecha posterior a la adopción, con el mismo criterio de no retroactividad de RR §14.6 y el precedente de la fila 8.7 de RR («Sube **minor**: agrega un campo obligatorio hacia adelante y no exige reescribir ningún hueco ya declarado», RR:987). Sería 14.0 sólo con la alternativa B de la pregunta 2.

No cambian: `Conocimiento/*` (ningún archivo), `Deriva-Rules.md`, `Rules-Backlog-Tecnico.md`, `Master-Prompt-Migracion.md`, `Vocabulario-Rules.md`, las guías de `SDD/Guides/`, `Templates/` y `Examples/`.

### 4.1 `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` (4.6 → 4.7)

**C-RA-01 · Cabecera, línea 7.** Reemplazar:

````markdown
**Versión de las reglas:** 4.6
````

por:

````markdown
**Versión de las reglas:** 4.7
````

**C-RA-02 · §3.3, líneas 132-133.** Es el cambio explícito de la regla de inmutabilidad. Reemplazar:

````markdown
3. Cada ADR es inmutable una vez aceptada. Si la decisión cambia, se crea una nueva `ADR-YY` con estado `Aceptado` y la anterior pasa a estado `Superado por ADR-YY` sin reescribirse.
4. Queda prohibido editar el cuerpo de una ADR aceptada para reflejar nuevas decisiones.
````

por:

````markdown
3. Cada ADR es inmutable una vez aceptada. Si la decisión cambia, se crea una nueva `ADR-YY` que **deroga** a la anterior: la nueva la nombra, y la anterior pasa a estado `Superado por ADR-YY` sin reescribirse ni borrarse. Si cambia sólo una parte, la nueva la **enmienda**, y la anterior sigue `Aceptado` con el calificador `enmendado por ADR-YY`. El procedimiento vive en §3.7.
4. Queda prohibido editar el cuerpo de una ADR aceptada para reflejar nuevas decisiones. Lo único que se edita en ella es su estado —el paso a `Superado por ADR-YY`, o el calificador `enmendado por ADR-YY`— y la fila de control de cambios que lo registra.
````

**C-RA-03 · §3.7 nueva.** Agregar después de la línea 154 (el último párrafo de §3.6), con una línea en blanco antes y dejando el separador `---` de la línea 156 después:

````markdown
### 3.7 Derogación y enmienda de una ADR

**Una ADR anterior no veta una decisión posterior, y una decisión posterior no la contradice en silencio.** El registro de ADR es el historial del diseño: muestra qué se decidió, quién lo decidió, por qué, y qué decisión lo reemplazó después. Hay dos formas de romperlo, y son simétricas. Una es tratar una ADR vigente como un veto: rechazar o frenar un requisito nuevo porque una decisión vieja dice lo contrario. La otra es cumplir el requisito sin nombrarla: quedan dos ADR `Aceptado` que se contradicen, y nadie puede decir cuál rige. Medido en un destino: una ADR nueva cambió una regla sin nombrar a la ADR que contradecía, que asentaba un veto de seguridad de una mesa anterior. Las dos quedaron vigentes, y hubo que retirarla y emitir otra, que derogó a la del veto y enmendó cuatro más.

**La cadena.** Requisito → propuesta → ADR nueva → derogación de la anterior.

| Paso | Qué es | Quién |
| --- | --- | --- |
| 1. Requisito | Lo que hay que cumplir. Nace de la cadena upstream (un CU, una RN, un NFR), de un pedido del Product Owner, del hallazgo de un agente o de la resolución de una mesa. Los cuatro orígenes abren la cadena por igual | Cualquiera de los cuatro |
| 2. Propuesta | Cómo se cumple. Quien la arma lee las ADR vigentes que toca **y el motivo que tuvo cada una**, con las búsquedas de abajo | El subagente de esta categoría, o la mesa |
| 3. ADR nueva | Se escribe con su relación con las ADR anteriores y con los motivos heredados (§4.3, §4.6). Nace `Propuesto`, salvo que la confirmación ya exista | El subagente de esta categoría |
| 4. Confirmación | El aviso de derogación de `Master-Prompt.md` §8.1 sale **una vez**. Esa sección dice quién confirma según el origen del requisito y qué rige si nadie responde | El orquestador |
| 5. Derogación | En el mismo acto: la nueva pasa a `Aceptado`, la derogada a `Superado por ADR-YY`, cada enmendada a `Aceptado, enmendado por ADR-YY`, y el índice refleja los tres cambios | Quien aplica |

Una ADR que no deroga ni enmienda nada sigue su ciclo de siempre: de esta sección sólo le alcanzan las búsquedas y la tabla de relación.

**Los dos verbos.** *Derogar* es dejar sin vigencia la decisión entera de una ADR. Su marca en la derogada es el estado `Superado por ADR-YY`, que no cambia de nombre. *Enmendar* es cambiar una parte de una ADR que sigue rigiendo en el resto. Su marca es el calificador `enmendado por ADR-YY` sobre `Aceptado`. El texto de la enmienda —«donde decía X, rige Y»— vive en la ADR nueva, nunca en el cuerpo de la enmendada. `Conocimiento/Knowledge-Logica-De-Decision.md` §3.2 nombra los mismos actos desde la decisión consecuente: su «supera» es derogar, y su «acota» y su «ratifica y acota» son enmiendas.

**Cuándo es enmienda y cuándo derogación.** Es enmienda si, aplicada la sustitución declarada, la sección Decisión de la anterior sigue siendo verdadera. Si lo que cae es esa sección entera, es derogación, aunque la nueva conserve parte del texto. Ante la duda, derogación: una ADR derogada de más se lee completa en su sucesora, y una enmendada de más obliga a abrir dos archivos para saber qué rige.

**Las ADR relacionadas no se buscan a ojo.** Antes de escribir la ADR nueva se arma el conjunto de candidatas con cuatro búsquedas sobre `Adrs/` y `Producto/Adrs/`, entre las ADR en `Aceptado`:

1. las que citan a la ADR que se deroga o se enmienda, o son citadas por ella: su identificador, en las dos direcciones;
2. las que citan alguno de los CU, RN, NFR o NB que motivan a la nueva o que motivaban a la derogada;
3. las que gobiernan un componente que la decisión nueva toca, según la fila «ADRs que lo gobiernan» de la trazabilidad de `Arquitectura-Unidad-Entrega.md` y la columna «ADR relacionada» de su tabla de NFR;
4. las de la misma `Categoría` en el índice `Decisiones-Arquitectura.md`.

Cada candidata lleva su fila en la tabla de relación de §4.6, con un veredicto —`deroga`, `enmienda` o `sin cambio`— y su fundamento en una línea. El renglón `Búsqueda` de esa tabla declara los patrones corridos y el recuento de candidatas, de modo que cualquiera lo recalcula (`Root-Rules.md` §10). Que la lista esté completa se comprueba contando. Que el veredicto de cada fila sea correcto se decide leyendo.

**El motivo de lo que cae no se pierde.** Cada motivo que sostenía lo que cae —la ADR derogada entera, o la parte enmendada— se cita literal en la tabla de motivos heredados de §4.6 y recibe uno de dos tratamientos. O es **condición** de la nueva, enumerada en su sección Decisión y verificada en Métricas de validación. O **ya no aplica**, con el hecho citado que lo funda. Que la decisión nueva prefiera otra cosa no es un fundamento: tiene que haber cambiado algo que se pueda abrir.

**Una ADR `Propuesto` no es inmutable.** Si una ADR en `Propuesto` contradice a una vigente sin nombrarla, se reescribe con su tabla de relación o pasa a `Rechazado`. No se acepta así.

**Lo que esta sección no hace.** No convierte una ADR vigente en causa de detención: lo que detiene sigue siendo lo que `Master-Prompt.md` §8.1 y `Mesa-Rules.md` §7 ya declaran. No es retroactiva: las ADR con fecha anterior a aquella en que el destino declaró esta versión en su bloque de procedencia se leen con la forma anterior y no cuentan como incumplimiento. Una derogación anterior asentada en una sola punta se lista, y completarla es un acto deliberado, con su fila de control de cambios. Y no fija cuándo conviene consolidar en una ADR nueva a una muy enmendada: no hay un caso medido, y se dice en lugar de inventar el umbral.
````

**C-RA-04 · §4.1, línea 170 (dentro del bloque de cabecera).** Reemplazar:

````markdown
**Estado:** Propuesto | Aceptado | Superado por ADR-YY | Rechazado
````

por:

````markdown
**Estado:** Propuesto | Aceptado | Aceptado, enmendado por ADR-YY | Superado por ADR-YY | Rechazado
````

**C-RA-05 · §4.3, líneas 197-199.** Reemplazar:

````markdown
1. Contexto. Qué problema se necesita resolver, qué restricciones existen, qué CU, RN o NFR lo motivan.
2. Decisión. Qué se decidió hacer, expresado de manera declarativa y unívoca.
3. Estado. Propuesto, Aceptado, Superado por ADR-YY o Rechazado, con fecha de transición.
````

por:

````markdown
1. Contexto. Qué problema se necesita resolver, qué restricciones existen, qué CU, RN o NFR lo motivan. Lleva el renglón **Origen del requisito**: la cadena upstream, un pedido del Product Owner, el hallazgo de un agente o la resolución de una mesa, con su cita —el identificador, el literal asentado, el registro de mesa o el folio—. Si la ADR deroga o enmienda a otra, el Contexto dice qué decidía la anterior, quién la tomó y por qué, y lleva la tabla de motivos heredados de §4.6.
2. Decisión. Qué se decidió hacer, expresado de manera declarativa y unívoca. Si deroga o enmienda, la primera línea lo dice con el verbo —«Deroga a ADR-XXXXX», «Enmienda a ADR-XXXXX»—, y las condiciones que heredan un motivo anterior van acá, como lista numerada.
3. Estado. Propuesto, Aceptado —con el calificador `enmendado por ADR-YY` si otra ADR la enmendó—, Superado por ADR-YY o Rechazado, con fecha de transición.
````

**C-RA-06 · §4.3, líneas 205-206.** Reemplazar:

````markdown
9. Referencias. Enlaces a CU, RN, NFR, otras ADR relacionadas y referencias externas si aplica.
10. Control de cambios. Tabla con versión, fecha y descripción. Para ADR aceptadas, la única edición permitida es el cambio de estado a `Superado por ADR-YY`.
````

por:

````markdown
9. Referencias. Enlaces a CU, RN, NFR y referencias externas si aplica, y la tabla de relación con ADR anteriores de §4.6, con una fila por cada ADR vigente relacionada y su renglón `Búsqueda`. Una ADR que no deroga ni enmienda nada lleva la tabla sin filas y el renglón igual: es lo que distingue «no hay relacionadas» de «no se buscó».
10. Control de cambios. Tabla con versión, fecha y descripción. Para ADR aceptadas, las únicas ediciones permitidas son dos, cada una con su fila: el cambio de estado a `Superado por ADR-YY` y el calificador `enmendado por ADR-YY`. El cuerpo no se toca (§3.7).
````

**C-RA-07 · §4.6, tabla de índice de ADRs.** Agregar después de la línea 246 (la fila de `ADR-00002`):

````markdown
| ADR-00003 | <Nombre> | <Categoría> | Aceptado, enmendado por ADR-00005 | YYYY-MM-DD |
````

**C-RA-08 · §4.6, dos tablas tipo nuevas.** Agregar después de la línea 263 (la última fila de la tabla de trazabilidad del componente), con una línea en blanco antes:

````markdown
Tabla de relación con ADR anteriores (sección Referencias de toda ADR):

| ADR | Relación | Qué cambia | Encontrada por |
| --- | --- | --- | --- |
| ADR-XXXXX | deroga | <la decisión que cae, en una línea> | <cuál de las cuatro búsquedas de §3.7> |
| ADR-XXXXX | enmienda | Donde decía «<cita literal>», rige «<texto nuevo>» | <búsqueda> |
| ADR-XXXXX | sin cambio | <por qué la decisión nueva no la contradice> | <búsqueda> |

`Búsqueda:` <patrones corridos sobre `Adrs/` y `Producto/Adrs/`> · `Candidatas:` <n> · `Con fila:` <n>

Tabla de motivos heredados (sección Contexto de una ADR que deroga o enmienda):

| ADR | Motivo que sostenía lo que cae | Tratamiento | Dónde queda | Cómo se verifica |
| --- | --- | --- | --- | --- |
| ADR-XXXXX | «<cita literal de su Contexto o de su Decisión>» | condición | Decisión, condición <n> | Métricas de validación: <métrica o prueba> |
| ADR-XXXXX | «<cita literal>» | ya no aplica | — | <el hecho que cambió, con su cita> |
````

**C-RA-09 · §4.7, línea 276.** Reemplazar:

````markdown
| ADR aceptada editada para reflejar nueva decisión | Pérdida del razonamiento histórico | Crear ADR nueva; marcar la anterior como `Superado por ADR-YY` | [interpretativo] |
````

por:

````markdown
| ADR aceptada editada para reflejar nueva decisión | Pérdida del razonamiento histórico | Crear una ADR nueva que la derogue o la enmiende (§3.7); en la anterior sólo cambia el estado | [interpretativo] |
````

**C-RA-10 · §4.7, cuatro anti-patrones nuevos.** Agregar después de la línea 279 (la fila «Casing inconsistente en ADRs»):

````markdown
| ADR emitida sin tabla de relación con ADR anteriores, o con la tabla sin su renglón `Búsqueda` | No se distingue «no hay relacionadas» de «no se buscó». Es la puerta por la que dos ADR vigentes quedan contradiciéndose | Forzar la tabla de §4.6 en Referencias, con el recuento de candidatas | [enumerable] |
| Derogación o enmienda asentada en una sola punta | La nueva dice `deroga` y la anterior sigue `Aceptado` sin marca, o la anterior dice `Superado por ADR-YY` y la ADR-YY no la nombra: el registro declara dos estados para la misma decisión | Las dos puntas y el índice cambian en el mismo acto (§3.7, paso 5) | [enumerable] |
| ADR que deroga sin tabla de motivos heredados, o con un motivo sin tratamiento | El fundamento de la decisión anterior se pierde, y con él la condición que la nueva tenía que cumplir | Una fila por motivo, con `condición` o `ya no aplica` y su verificación (§4.6) | [enumerable] |
| ADR vigente usada como veto | Un requisito posterior se rechaza o se frena sólo porque una ADR anterior dice lo contrario: el historial deja de registrar decisiones y pasa a impedirlas | Avisar una vez qué decía, quién la tomó y por qué, y seguir la cadena de §3.7 (`Master-Prompt.md` §8.1) | [interpretativo] |
````

**C-RA-11 · §5.5, línea 330.** Reemplazar:

````markdown
- ¿Hay alguna ADR aceptada que se haya editado en su cuerpo en vez de ser superada por una nueva ADR?
````

por:

````markdown
- ¿Hay alguna ADR aceptada que se haya editado en su cuerpo en vez de ser derogada o enmendada por una nueva ADR?
````

**C-RA-12 · §5.5, tres preguntas nuevas.** Agregar después de la línea 332 (la pregunta sobre el índice):

````markdown
- ¿La ADR nueva nombra, con su verbo, cada ADR vigente que deroga o enmienda, y está declarada la búsqueda que las encontró?
- ¿Cada motivo de lo que cae quedó como condición de la nueva, o con el hecho que explica por qué ya no aplica?
- ¿Alguna ADR vigente se está usando para rechazar un requisito posterior, en vez de avisarlo?
````

**C-RA-13 · §6, línea 351.** Reemplazar:

````markdown
- [ ] [interpretativo] Cada ADR tiene estado declarado (Propuesto, Aceptado, Superado por ADR-YY o Rechazado).
````

por:

````markdown
- [ ] [interpretativo] Cada ADR tiene estado declarado (Propuesto, Aceptado —con el calificador `enmendado por ADR-YY` si corresponde—, Superado por ADR-YY o Rechazado).
- [ ] [enumerable] Toda ADR alcanzada por §3.7 —las de fecha igual o posterior a la adopción, según su último párrafo— lleva en Referencias la tabla de relación con ADR anteriores de §4.6, con su renglón `Búsqueda` y el recuento de candidatas igual al de filas.
- [ ] [enumerable] Toda fila `deroga` o `enmienda` de una ADR `Aceptado` tiene su otra punta: la ADR nombrada está en `Superado por ADR-YY` o en `Aceptado, enmendado por ADR-YY`, con su fila de control de cambios, y `Decisiones-Arquitectura.md` dice lo mismo.
- [ ] [enumerable] Toda ADR alcanzada por §3.7 que deroga a otra lleva en Contexto la tabla de motivos heredados, con al menos una fila por ADR derogada y un tratamiento en cada fila. Las filas de `condición` citan la condición de la Decisión y su verificación.
- [ ] [enumerable] Toda ADR alcanzada por §3.7 lleva en Contexto el renglón `Origen del requisito` con su cita.
- [ ] [interpretativo] Ninguna ADR `Aceptado` contradice a otra `Aceptado` de su ámbito sin que una de las dos la nombre en su tabla de relación.
- [ ] [interpretativo] Cada condición heredada cubre el motivo que cita, y cada «ya no aplica» se apoya en un hecho que cambió y no en la preferencia de la decisión nueva.
````

**C-RA-14 · §8, prompt del subagente, línea 488.** Reemplazar:

````markdown
Inmutabilidad: ADR aceptada no se edita; si la decisión cambia, se crea ADR-YY nueva y la anterior pasa a `Superado por ADR-YY`.
````

por:

````markdown
Inmutabilidad: ADR aceptada no se edita; si la decisión cambia, se crea ADR-YY nueva que la deroga y la anterior pasa a `Superado por ADR-YY`; si cambia una parte, la enmienda y la anterior queda `Aceptado, enmendado por ADR-YY`.
Derogación (§3.7): una ADR vigente no veta un requisito posterior, y tampoco se la contradice en silencio. Antes de escribir una ADR corré las cuatro búsquedas de §3.7 y completá la tabla de relación con ADR anteriores. Si deroga o enmienda, citá cada motivo de lo que cae y decí si queda como condición o por qué ya no aplica. No cambies el estado de la anterior: devolvé la ADR nueva en `Propuesto` con los datos del aviso de derogación, y el orquestador te pasa la confirmación.
````

**C-RA-15 · §9, control de cambios.** Agregar después de la línea 538 (la fila 4.6):

````markdown
| 4.7 | 2026-12-11 | **§3.7 nueva: derogación y enmienda de una ADR** (framework 13.24, expediente `0005` del framework). La regla decía que una ADR aceptada se supera con otra y callaba lo demás: nada obligaba a la nueva a nombrar a la que dejaba sin vigencia, nada permitía ajustar una ADR relacionada sin reescribirla, y el motivo de la anterior se perdía. Medido en un destino: una ADR nueva cambió una regla sin nombrar a la que contradecía, las dos quedaron `Aceptado`, y hubo que retirarla y emitir otra que derogó a la contradicha y enmendó cuatro. §3.7 fija la cadena requisito → propuesta → ADR nueva → derogación; los dos verbos —*derogar*, cuya marca sigue siendo `Superado por ADR-YY`, y *enmendar*, con el calificador nuevo `Aceptado, enmendado por ADR-YY`—; las cuatro búsquedas que arman el conjunto de ADR relacionadas; y el motivo de lo que cae como condición de la nueva. **§3.3 y §4.3 punto 10 cambian la regla de inmutabilidad de forma explícita**: las ediciones permitidas a una ADR aceptada pasan de una a dos, y ninguna toca el cuerpo. §4.1, §4.3, §4.6, §4.7, §5.5, §6 y §8 lo llevan a la cabecera, a las secciones del ADR —que siguen siendo diez—, a dos tablas tipo, a cuatro anti-patrones (tres `[enumerable]`), a las preguntas guía, a seis criterios de aceptación (cuatro `[enumerable]`) y al prompt de despacho. §4.3 punto 1 admite además el requisito que no nace de la cadena upstream. Sube **minor**: el estado `Superado por ADR-YY` no cambia de nombre, lo nuevo rige para las ADR emitidas desde que el destino adopta esta versión, y ninguna ADR ya emitida deja de cumplir. |
````

### 4.2 `SDD/Devs/Orchestrator/Master-Prompt.md` (8.22 → 8.23)

**C-MP-01 · Cabecera, línea 4.** Reemplazar:

````markdown
**Versión:** 8.22
````

por:

````markdown
**Versión:** 8.23
````

**C-MP-02 · §5.1, tabla de exenciones, línea 509.** Reemplazar:

````markdown
| ADR | Nunca se versionan en el mismo archivo; la anterior queda en `Adrs/` con estado `Superado por ADR-YY` (`Rules-Arquitectura-Tecnica.md` §3.6) |
````

por:

````markdown
| ADR | Nunca se versionan en el mismo archivo; el que otro deroga queda en `Adrs/` con estado `Superado por ADR-YY`, y el que otro enmienda, con `Aceptado, enmendado por ADR-YY` (`Rules-Arquitectura-Tecnica.md` §3.6 y §3.7) |
````

**C-MP-03 · §8.1, prueba de materialidad, líneas 1025-1029.** Reemplazar:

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
lo enmienda (`Rules-Arquitectura-Tecnica.md` §3.7)— y se declara en la entrega, con el aviso de derogación de más
abajo. Lo que sí se detiene sale con propuesta, default que avanza y qué respuesta cambiaría la decisión.
````

**C-MP-04 · §8.1, bloque del cierre de unidad.** Agregar después de la línea 1065 (el renglón `Corregido:`):

````markdown
    Derogaciones: {{ADR nuevo → ADR derogado y enmendados, y el estado del aviso: confirmado por {{quién}} | por delegación | sin confirmar; o "ninguna"}}
````

**C-MP-05 · §8.1, subsección nueva.** Agregar después de la línea 1101 (el párrafo de «La mesa antes de la detención»), con una línea en blanco antes y otra después, de modo que quede antes de `### Qué no cambia` (línea 1103):

````markdown
### El aviso de derogación: una decisión anterior no veta a una posterior

**Un requisito que contradice un ADR vigente no se rechaza por eso, y tampoco se cumple callando el ADR.** Se avisa **una vez** qué decía, quién lo tomó y por qué. Con la confirmación rige un ADR nuevo que lo deroga, y el motivo del anterior pasa a ser condición del nuevo, o se dice por qué ya no aplica. La mecánica del registro —la cadena, los dos verbos, la búsqueda de los relacionados, los motivos heredados— vive en `Rules-Arquitectura-Tecnica.md` §3.7. Acá vive lo que hace el orquestador. Vale para los tres orquestadores y para quien aplique un cambio posterior al handoff (`Root-Rules.md` §14).

**El defecto que corrige tiene dos caras, y las dos se midieron en el mismo caso.** En un destino, quien aplicó un pedido emitió un ADR que contradecía a otro vigente sin nombrarlo, y el registro quedó con dos decisiones `Aceptado` opuestas. Después, quien contrastó le presentó al Product Owner su propio pedido como «el choque» y le preguntó si se levantaba el veto de una mesa anterior, como si una decisión vieja tuviera que darle permiso a una nueva. La primera contradice en silencio. La segunda veta. El Product Owner lo dijo así: «no se puede vetar el futuro - como mucho se puede alertar de que eso se veto y porque para producir una reafirmación o confirmación de la nueva decisión».

**Cuándo corre.** Antes de despachar o aplicar un requisito nuevo —un pedido del Product Owner, la respuesta a una detención, el hallazgo de un agente, la resolución de una mesa, un incremento—, el orquestador lo contrasta con los ADR `Aceptado` del ámbito, por las cuatro búsquedas de `Rules-Arquitectura-Tecnica.md` §3.7. Si alguno decide lo contrario:

1. **No rechaza ni detiene por eso.** El ADR anterior no es una causa de detención. Si el cambio cae además en lo que esta sección o `Mesa-Rules.md` §7 sí detienen —efecto externo, irreversibilidad, alcance estructural—, se detiene por esa causa y el aviso viaja adentro de esa detención, como su `QUÉ PASÓ` y su `PROPUESTA`. No son dos consultas.
2. **No aplica el requisito sin el ADR nuevo.** Despacha a la categoría 05 el ADR que deroga, con su tabla de relación y sus motivos heredados.
3. **Emite el aviso, una vez**, con este bloque:

```text
AVISO DE DEROGACIÓN — {{ADR nuevo}} deroga a {{ADR anterior}}

  QUÉ DECÍA             {{la decisión del ADR anterior, cita literal de su sección Decisión}}
  QUIÉN LA TOMÓ         {{autor y origen del requisito del anterior —Product Owner, mesa, agente—, y fecha de aceptación; "no consta" si el ADR no lo dice}}
  POR QUÉ               {{su motivo, cita literal de su Contexto; si asentaba un veto o una condición, se dice}}
  QUÉ SE PIDE AHORA     {{el requisito nuevo, de quién es y dónde consta: literal, folio, registro de mesa o identificador}}
  QUÉ PROPONE EL NUEVO  {{la decisión del ADR nuevo, en una o dos líneas}}
  QUÉ HEREDA            {{por cada motivo: la condición del nuevo que lo cubre y cómo se verifica | ya no aplica: el hecho que cambió}}
  QUÉ MÁS TOCA          {{ADR enmendados, con «donde decía… rige…» | ADR revisados sin cambio | "ninguno"}}
  QUIÉN CONFIRMA        {{según la tabla de abajo}}
  SI NO RESPONDÉS       {{qué rige mientras tanto y qué no avanza}}
```

**A quién va, y con qué rige el nuevo.** Depende de dónde nació el requisito, no de cuánto pesaba el ADR anterior:

| Origen del requisito | El aviso | El ADR nuevo pasa a `Aceptado` con | Si no hay respuesta |
| --- | --- | --- | --- |
| **El Product Owner**, y su pedido ya nombra el ADR o lo que decidía | Va en el cierre de la unidad, como constancia | El propio pedido, que es la confirmación | No aplica |
| **El Product Owner**, y su pedido no lo nombra | Va a él: en el momento si el pedido llegó en la conversación, en el lote de §7.0 si llegó por un artefacto | Su literal, asentado como testimonio (`Mesa-Rules.md` §7.1) | Lo pedido **avanza** sobre el ADR nuevo en `Propuesto`, marcado provisorio. Ningún paso irreversible se apoya en él hasta la confirmación: la fusión, una etiqueta, una publicación, datos con pérdida, producción |
| **Un agente o una mesa**, el cambio pasa la prueba de materialidad y el ADR anterior no asienta una decisión que el Product Owner tomó en persona | Va en el cierre de la unidad o en la resolución de la mesa. **No es una pregunta** | La delegación vigente (`Conocimiento/Knowledge-Logica-De-Decision.md` §3.2 y §3.4): nace `Aceptado` | No aplica. El humano lo ve en la entrega antes de fusionar (§12.1 T1) y, si no lo quiere, lo revierte en una línea |
| **Un agente o una mesa**, en cualquier otro caso —incluida la vía 2 de una deriva mayor (§10)— | Va al Product Owner, dentro de la detención o la escalada que ya correspondía por la prueba de materialidad | Su literal | Rige el `SI NO RESPONDÉS` de esa detención, y por defecto **sigue rigiendo el anterior**: el nuevo queda `Propuesto`. Un agente no deroga por silencio una decisión del Product Owner, ni una que no pasa la prueba |

**Una vez quiere decir una vez por par de ADR.** El aviso emitido se asienta en la fila de control de cambios del ADR nuevo —fecha, a quién y dónde salió— y, mientras no esté confirmado, en una fila de `Decisiones-Pendientes.md` (§7.0). Quien encuentre esa fila —otra fase, la reanudación, una mesa— **no vuelve a avisar**: lo lista entre las decisiones pendientes y sigue. Un segundo aviso por el mismo par es un defecto del orquestador, del mismo orden que repetir una pregunta ya contestada (`Master-Prompt-Reanudacion.md` §5.1).

**La fusión de una entrega que declara un aviso sin confirmar es la confirmación.** La línea `Derogaciones` del cierre de unidad y de §12.1 T4 lo dice con todas las letras, y `QUÉ NECESITO DE VOS` lo pide. Si el humano fusiona, el orquestador lo asienta citando el commit de fusión y hace la transición de estados como primer acto de la unidad siguiente. Donde un destino delegó la fusión en el agente, esa delegación no alcanza a una unidad con un aviso sin confirmar: la fusión es justamente el paso que espera.

**Con la confirmación, en el mismo acto:** el ADR nuevo pasa a `Aceptado`, el derogado a `Superado por ADR-YY`, cada enmendado a `Aceptado, enmendado por ADR-YY`, el índice refleja los tres cambios, y los documentos que citaban al derogado se reintegran por `Root-Rules.md` §14. **Si la respuesta es que rige el anterior**, el nuevo pasa a `Rechazado` con ese literal, y lo aplicado sobre él se revierte.

**Por qué no es una quinta familia de detención.** Una detención espera una decisión. El aviso informa una que ya está tomada, o que se puede tomar por delegación, y pide confirmarla sin frenar el resto. Sólo en la última fila de la tabla hay una espera, y esa ya era una detención por otra causa.
````

**C-MP-06 · §12.1 T4, bloque de la entrega.** Agregar después de la línea 1757 (el renglón `Especificación:`):

````markdown
  Derogaciones: {{ADR nuevo → ADR derogado y enmendados, y el estado del aviso: confirmado por {{quién}} | por delegación | sin confirmar; o "ninguna"}}
````

**C-MP-07 · §12.1 T4, párrafo nuevo.** Agregar después de la línea 1761 (el cierre del bloque), con una línea en blanco antes:

````markdown
**Apartarse de un ADR vigente no se resuelve en `Apartamientos`.** Esa línea informa. Lo que hace que el registro deje de decir dos cosas es el ADR nuevo que lo deroga o lo enmienda, y va en `Derogaciones` (§8.1).
````

**C-MP-08 · §15, glosario.** Agregar después de la línea 1974 (la fila «Reintegración»):

````markdown
| Derogación | Acto por el que un ADR nuevo deja sin vigencia la decisión entera de uno anterior, nombrándolo. El anterior no se borra ni se reescribe: pasa a `Superado por ADR-YY`. Si lo que cambia es una parte, es una **enmienda**, y el anterior sigue `Aceptado` con el calificador `enmendado por ADR-YY`. Definición normativa en `Rules-Arquitectura-Tecnica.md` §3.7, que es la fuente; acá no se redefine. |
| Aviso de derogación | Bloque que el orquestador emite una sola vez cuando un requisito contradice un ADR vigente: qué decía, quién lo tomó, por qué, qué propone el nuevo y qué hereda (§8.1). No es una detención: informa y pide confirmación sin frenar lo que no depende de ella. |
| Motivo heredado | El fundamento de lo que un ADR nuevo deroga o enmienda, citado literal en el nuevo y tratado como condición suya o como «ya no aplica», con el hecho que lo funda (`Rules-Arquitectura-Tecnica.md` §3.7 y §4.6). |
````

**C-MP-09 · §16, historial.** Agregar después de la línea 2045 (la fila 8.22), siguiendo a las filas 8.21 y 8.22:

````markdown
| 8.23 | 2026-12-11 | **§8.1 suma el aviso de derogación** (framework 13.24, expediente `0005` del framework): un requisito que contradice un ADR vigente no se rechaza por eso ni se cumple callándolo. Se avisa una vez qué decía, quién lo tomó y por qué, y con la confirmación rige un ADR nuevo que lo deroga y hereda su motivo. Fija el bloque del aviso, a quién va y con qué rige según el origen del requisito —el Product Owner, un agente o una mesa—, qué pasa si nadie responde y cómo no se repite. No es una quinta familia de detención. La prueba de materialidad de §8.1 cita `Rules-Arquitectura-Tecnica.md` §3.7; **el cierre de unidad y §12.1 T4** suman la línea `Derogaciones`; **§5.1** nombra el calificador `enmendado por`; **§7.0** suma el aviso sin confirmar a lo que entra en `Decisiones-Pendientes.md`; **§15** suma tres términos. Sube **minor**: ninguna fase ni insumo nuevo. | Expediente 0005 del framework |
````

**C-MP-10 · §7.0, registro de decisiones pendientes, líneas 625-627.** Va antes en el archivo; lo numero al final porque salió de revisar la coherencia interna de MP con C-MP-05. Reemplazar:

````markdown
- Entran: ambigüedades de §9 que el humano difirió, extensiones de conjunto cerrado sin arbitrar,
  referencias pendientes de `Root-Rules.md` §12.1 todavía abiertas, apartamientos propuestos sin ADR
  emitido y hallazgos aguas arriba de §10 sin corregir en su origen.
````

por:

````markdown
- Entran: ambigüedades de §9 que el humano difirió, extensiones de conjunto cerrado sin arbitrar,
  referencias pendientes de `Root-Rules.md` §12.1 todavía abiertas, apartamientos propuestos sin ADR
  emitido, avisos de derogación sin confirmar (§8.1) y hallazgos aguas arriba de §10 sin corregir en
  su origen.
````

Observación fuera de alcance, que no toco: las filas 8.21 y 8.22 del historial quedaron escritas después del renglón «**Fin del master-prompt SDD**» (líneas 2043-2045), separadas de su tabla. La fila 8.23 las sigue para no mover nada ajeno a esta intervención. Conviene que la presidencia decida si lo corrige en la misma construcción.

### 4.3 `SDD/Devs/Rules/Root-Rules.md` (8.9 → 8.10)

**C-RR-01 · Cabecera, línea 7.** Reemplazar:

````markdown
**Versión de las reglas:** 8.9
````

por:

````markdown
**Versión de las reglas:** 8.10
````

**C-RR-02 · §14.2, fila «diseño interno», línea 876.** Reemplazar:

````markdown
| **diseño interno** | cambia una decisión de arquitectura sin efecto observable | 05 (un ADR nuevo que supera al anterior, nunca reemitido: `Rules-Arquitectura-Tecnica.md` §3) → 06 (BT) → 11 |
````

por:

````markdown
| **diseño interno** | cambia una decisión de arquitectura sin efecto observable | 05 (un ADR nuevo que deroga o enmienda al anterior, nunca reemitido: `Rules-Arquitectura-Tecnica.md` §3.7) → 06 (BT) → 11 |
````

**C-RR-03 · §14.2, párrafo nuevo.** Agregar después de la línea 881 (el párrafo «Lo que cambia en 01…»), con una línea en blanco antes:

````markdown
**Si el cambio contradice un ADR vigente**, cualquiera sea su clase y su canal, 05 entra en la lista con un ADR nuevo que lo deroga o lo enmienda (`Rules-Arquitectura-Tecnica.md` §3.7), y quien aplica emite antes el aviso de derogación de `Master-Prompt.md` §8.1, una sola vez. El campo `Artefactos tocados` de §14.4 nombra el ADR nuevo, el derogado y los enmendados. Un ADR anterior no es motivo para no aplicar el cambio. Y aplicarlo dejando vigente y sin nombrar al ADR que contradice no es una reintegración: deja el registro con dos decisiones opuestas, que es el anti-patrón de `Rules-Arquitectura-Tecnica.md` §4.7.
````

**C-RR-04 · §15, control de cambios.** Agregar después de la línea 989 (la fila 8.9):

````markdown
| 8.10 | 2026-12-11 | **§14.2: un cambio posterior al handoff que contradice un ADR vigente lleva a 05 un ADR nuevo que lo deroga o lo enmienda, con el aviso de derogación antes de aplicar** (framework 13.24, expediente `0005` del framework). Vale para los cuatro canales de §14.1, incluido el pedido directo, que no tiene orquestador. La fila «diseño interno» cita `Rules-Arquitectura-Tecnica.md` §3.7 en lugar de §3. Sube **minor**: precisa una obligación hacia adelante; ningún documento generado deja de cumplir. |
````

### 4.4 `SDD/Devs/Rules/Mesa-Rules.md` (1.6 → 1.7)

**C-MR-01 · Cabecera, línea 6.** Reemplazar:

````markdown
**Versión de las reglas:** 1.6
````

por:

````markdown
**Versión de las reglas:** 1.7
````

**C-MR-02 · §7, párrafo nuevo.** Agregar después de la línea 574 (el final del párrafo de la prueba de materialidad), con una línea en blanco antes y dejando otra antes de la tabla de disparadores:

````markdown
**Un ADR vigente no es un disparador, y la mesa tampoco lo pasa por alto.** Cuando el requisito que la mesa trata
—el del pedido, o uno que la propia mesa formula— contradice un ADR `Aceptado`, la mesa no lo rechaza por eso ni
lo resuelve sin nombrarlo. Su propuesta lee el ADR y su motivo. Su plan incluye el ADR nuevo que lo deroga o lo
enmienda, con los motivos heredados (`Rules-Arquitectura-Tecnica.md` §3.7). Y su resolución lleva el aviso de
derogación de `Master-Prompt.md` §8.1, una sola vez. Quién confirma lo dice la tabla de esa sección: si el pedido
foliado del Product Owner ya nombra el ADR, el pedido es la confirmación; si el cambio pasa la prueba de arriba,
rige la delegación; si no la pasa, el aviso viaja adentro de la escalada que ya correspondía —la 3, la 4 o la 5—
y no agrega otra. El veto que una mesa anterior asentó en un ADR es un motivo que la mesa nueva tiene que
responder. No es una decisión cerrada que le impida decidir, salvo que el contrato de entrada lo traiga como tal
(disparador 7).
````

**C-MR-03 · §11, control de cambios.** Agregar después de la línea 728 (la fila 1.6):

````markdown
| 1.7 | 2026-12-11 | **§7: un ADR vigente no es un disparador, y la mesa tampoco lo pasa por alto** (framework 13.24, expediente `0005` del framework). El requisito que contradice un ADR `Aceptado` lleva al plan un ADR nuevo que lo deroga o lo enmienda con los motivos heredados, y a la resolución el aviso de derogación de `Master-Prompt.md` §8.1, una sola vez. El veto que una mesa anterior asentó en un ADR es un motivo a responder. La lista de disparadores no cambia. Sube **minor**: una escalada emitida bajo la 1.6 sigue siendo válida. | Expediente 0005 del framework |
````

### 4.5 `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md` (1.15 → 1.16)

**C-RE-01 · Cabecera, línea 4.** Reemplazar:

````markdown
**Versión:** 1.15
````

por:

````markdown
**Versión:** 1.16
````

**C-RE-02 · §2, R0 paso 4.** Agregar después de la línea 153 (la que termina en «como cualquier divergencia.»), con la misma sangría de tres espacios del paso:

````markdown
   **Y las derogaciones a medias** (`Rules-Arquitectura-Tecnica.md` §3.7): los ADR en `Propuesto` cuya tabla
   de relación deroga o enmienda a otro, con su fila en `Decisiones-Pendientes.md`, y las derogaciones
   asentadas en una sola punta. Se **listan**, y las anteriores a la versión en que el destino adoptó §3.7
   se nombran como tales y no cuentan como pendientes. La reanudación **no vuelve a emitir un aviso de
   derogación ya emitido** (`Master-Prompt.md` §8.1): lo presenta en R1 entre las decisiones pendientes,
   con lo que se avisó y a quién.
````

**C-RE-03 · §4, salida D.** Agregar después de la línea 424 (la que termina en «sostiene.»), con la misma sangría de dos espacios de la viñeta:

````markdown
  **Y lo que sigue puede contradecir un ADR vigente**, lo declare el roadmap o lo pida el humano al elegir
  la salida. R4 no lo frena por eso ni lo continúa callando el ADR: rige el aviso de derogación de
  `Master-Prompt.md` §8.1, que sale una vez y viaja con la decisión al orquestador que continúa.
````

**C-RE-04 · §8, control de cambios.** Agregar después de la línea 575 (la fila 1.15):

````markdown
| 1.16 | 2026-12-11 | **R0 paso 4 lista las derogaciones a medias, y la salida D hereda el aviso de derogación** (framework 13.24, expediente `0005` del framework; `Rules-Arquitectura-Tecnica.md` §3.7 y `Master-Prompt.md` §8.1): los ADR en `Propuesto` que derogan o enmiendan a otro, con su fila de decisión pendiente, y las derogaciones asentadas en una sola punta. La reanudación no vuelve a emitir un aviso ya emitido: lo presenta en R1. Sigue sin escribir. Sube **minor**. |
````

### 4.6 `SDD/Devs/Rules/Catalogo-De-Criterios.md` (1.20 → 1.21)

**C-CC-01 · Cabecera, líneas 5 y 7.** Reemplazar la línea 5:

````markdown
**Versión:** 1.20
````

por:

````markdown
**Versión:** 1.21
````

y poner en la línea 7 (`**Fecha:**`) la fecha de la construcción. Hoy dice:

````markdown
**Fecha:** 2026-09-13
````

**C-CC-02 · §3, situación nueva.** Agregar después de la línea 49 (la fila «El código contradice un ADR `Aceptado`»):

````markdown
| **Un pedido o un requisito contradice un ADR `Aceptado`** | Si se frena, se cumple o se avisa; quién confirma, y qué pasa con el motivo del ADR anterior | [`Rules-Arquitectura-Tecnica.md`](Rules-Arquitectura-Tecnica.md) §3.7; `Master-Prompt.md` §8.1, «El aviso de derogación»; `Mesa-Rules.md` §7; `Root-Rules.md` §14.2 |
````

**C-CC-03 · §4, recuento de la regla, línea 115.** Reemplazar:

````markdown
| [`Rules-Arquitectura-Tecnica.md`](../Rules/Rules-Arquitectura-Tecnica.md) | 11 | 7 | 4 |
````

por:

````markdown
| [`Rules-Arquitectura-Tecnica.md`](../Rules/Rules-Arquitectura-Tecnica.md) | 15 | 10 | 5 |
````

**C-CC-04 · §4, total, línea 130.** Reemplazar:

````markdown
| **Total** | **238** | **115** | **123** |
````

por:

````markdown
| **Total** | **242** | **118** | **124** |
````

**C-CC-05 · §6, control de cambios.** Agregar después de la línea 225 (la fila 1.20):

````markdown
| 1.21 | 2026-12-11 | **§3 suma una situación** (framework 13.24, expediente `0005` del framework): un pedido o un requisito contradice un ADR `Aceptado`. **§4**: `Rules-Arquitectura-Tecnica.md` pasa de 11 a **15** anti-patrones, con tres `[enumerable]` y uno `[interpretativo]` nuevos, contados sobre su §4.7; el total pasa de **238 a 242** (**118** enumerables, **124** interpretativos). |
````

### 4.7 `CHANGELOG.md` — borrador de la entrada

Agregar después de la línea 5 (la línea en blanco que sigue al encabezado), antes de `## [13.23] - 2026-10-27`:

````markdown
## [13.24] - 2026-12-11

**Dos ADR vigentes decían lo contrario, y el pedido que las enfrentó volvió a quien lo hizo como si necesitara permiso.** En un destino, un ADR nuevo cambió una regla sin nombrar al que contradecía, que asentaba el veto de una mesa anterior: el registro quedó con las dos decisiones `Aceptado`. Y cuando el Product Owner pidió lo contrario del veto, su pedido se le presentó como «el choque». El Product Owner pidió que la regla quede en el framework. Un requisito —suyo, de un agente o de una mesa— lleva a una propuesta y a un ADR nuevo que deroga al anterior y ajusta los relacionados. El anterior no se borra. Y ante la contradicción se avisa una vez, sin vetar y sin callar. Expediente `Expedientes/0005-Derogacion-De-ADR-Y-Aviso-Unico/`. Nota de coherencia: `SDD/Devs/Guides/Coherencia-Derogacion-De-ADR.md`. El conjunto superado (13.23) queda en `_legacy/13.23/`.

Sube **minor**: el estado `Superado por ADR-YY` no cambia de nombre, las secciones del ADR siguen siendo diez, y lo nuevo rige para los ADR que un destino emita después de adoptar esta versión.

### Agregado

- `SDD/Devs/Guides/Coherencia-Derogacion-De-ADR.md` **1.0**.
- `Expedientes/0005-Derogacion-De-ADR-Y-Aviso-Unico/`.

### Cambiado

- `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` 4.6 → **4.7**: §3.7 nueva, derogación y enmienda de una ADR.
  - La cadena requisito → propuesta → ADR nueva → derogación, con el requisito de cualquier origen.
  - Dos verbos: derogar (la anterior queda `Superado por ADR-YY`) y enmendar (queda `Aceptado, enmendado por ADR-YY`).
  - Cuatro búsquedas declaradas para encontrar las ADR relacionadas.
  - El motivo de lo que cae pasa a ser condición de la nueva, o se dice por qué ya no aplica.
  - §3.3 y §4.3 punto 10: las ediciones permitidas a una ADR aceptada pasan de una a dos; el cuerpo sigue intocable.
  - Dos tablas tipo, cuatro anti-patrones y seis criterios de aceptación.
- `SDD/Devs/Orchestrator/Master-Prompt.md` 8.22 → **8.23**: §8.1 suma el aviso de derogación, con su bloque, a quién va según el origen del requisito y qué rige si nadie responde. El cierre de unidad y §12.1 T4 suman la línea `Derogaciones`. §7.0 suma el aviso sin confirmar al registro de decisiones pendientes. §15 suma tres términos.
- `SDD/Devs/Rules/Root-Rules.md` 8.9 → **8.10**: §14.2, el cambio posterior al handoff que contradice un ADR vigente.
- `SDD/Devs/Rules/Mesa-Rules.md` 1.6 → **1.7**: §7, un ADR vigente no es un disparador.
- `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md` 1.15 → **1.16**: R0 lista las derogaciones a medias; la salida D hereda el aviso.
- `SDD/Devs/Rules/Catalogo-De-Criterios.md` 1.20 → **1.21**: una situación nueva; el total de anti-patrones pasa de 238 a **242**.

### Sin cambios, y por qué se dice

- `Conocimiento/Knowledge-Logica-De-Decision.md` sigue en **1.0**. Su §3.2 cubre el caso del cambio aditivo y reversible, y la norma lo conserva. La diferencia con la norma está declarada en la nota de coherencia, §5.

### Impacto sobre destinos existentes

**Renombres de artefacto**

| Nombre anterior | Nombre vigente | Naturaleza |
| --- | --- | --- |
| — | — | Ninguno. El estado `Superado por ADR-YY` se conserva |

**Secciones movidas o partidas**

| Documento | Sección anterior | Destino vigente |
| --- | --- | --- |
| — | — | Ninguna |

**Campos bloqueantes nuevos**

| Documento | Campo | Regla que lo exige |
| --- | --- | --- |
| — | — | Ninguno sobre lo ya emitido. Los ADR que el destino emita después de adoptar esta versión llevan la tabla de relación, el origen del requisito y, si derogan, los motivos heredados (`Rules-Arquitectura-Tecnica.md` §3.7 y §6) |
````

### 4.8 Expediente `0005` — carátula

Carpeta: `Expedientes/0005-Derogacion-De-ADR-Y-Aviso-Unico/`. Archivo `README.md`:

````markdown
# Expediente 0005 — Derogación de un ADR y aviso único ante la contradicción

## Carátula

| Campo | Valor |
|---|---|
| Número | 0005 |
| Título | Que un requisito —del Product Owner, de un agente o de una mesa— lleve a un ADR nuevo que deroga al anterior y ajusta los relacionados, y que un pedido que contradice un ADR vigente produzca un aviso único y no un veto ni una contradicción callada |
| Objeto | El conjunto normativo de `IA.SDD` en lo que gobierna el ciclo de vida de un ADR (`SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` 4.6) y las puertas por las que un requisito nuevo puede chocar con uno vigente: los orquestadores de generación y de reanudación, la reintegración posterior al handoff y la mesa de evaluación |
| Apertura | 2026-12-11 |
| Origen | Pedido del Product Owner del 2026-12-11 (actuación 001), a partir de un caso en un destino: un ADR nuevo contradijo a otro vigente sin nombrarlo, y el pedido que los enfrentó se le devolvió como si el ADR anterior lo vetara |
| Base | `IA.SDD` `main` `31dcdc3` (13.23) |

Índice: `ls actuaciones/`. Fecha y autor: `grep -h '^| Fecha |\|^| Autor |' actuaciones/*.md`. Estado y qué sigue: el pase del último folio.
````

Dos avisos para quien lo arme. El literal del Product Owner nombra productos, repositorios y personas: la actuación 001 lo asienta redactado, por la compuerta S2 de `Expediente-Rules.md` §4. Y las tres fuentes externas de §1 van a `evidencia/`, que es donde un expediente puede nombrar lo que está fuera del árbol.

### 4.9 Nota de coherencia — esqueleto

Archivo `SDD/Devs/Guides/Coherencia-Derogacion-De-ADR.md`, con la forma de `Coherencia-Logica-De-Decision.md` y las secciones que `SDD-Development-Guide.md` §VI.3 exige cuando cambia un concepto:

````markdown
# Nota de coherencia — Una ADR nueva deroga a la anterior, y el aviso es uno

**Framework:** SDD
**Documento:** Coherencia-Derogacion-De-ADR.md
**Versión:** 1.0
**Estado:** Vigente
**Fecha:** 2026-12-11
**Versión del conjunto resultante:** SDD 13.24
**Origen:** el Product Owner, 2026-12-11: «no se puede vetar el futuro - como mucho se puede alertar de que eso se veto y porque para producir una reafirmación o confirmación de la nueva decisión». Expediente `Expedientes/0005-Derogacion-De-ADR-Y-Aviso-Unico/`

---

## 1. Alcance

{{Los seis archivos normativos tocados, con su versión de salida, y los dos que se agregan. Qué queda afuera: el conocimiento, la deriva, la migración.}}

## 2. El defecto, medido

{{El caso de un destino, sin nombres: dos ADR `Aceptado` opuestas; el pedido presentado como «el choque». Las tres causas: la nueva no estaba obligada a nombrar a la anterior; ninguna regla decía qué hacer ante un pedido que contradice una ADR; una colateral no se podía ajustar sin reescribirla.}}

## 3. Qué cambia, pieza por pieza

| Pieza | Antes | Después |
| --- | --- | --- |
| `Rules-Arquitectura-Tecnica.md` §3.3, §3.7, §4.3, §4.6, §4.7, §6, §8 | {{…}} | {{…}} |
| `Master-Prompt.md` §5.1, §7.0, §8.1, §12.1 T4, §15 | {{…}} | {{…}} |
| `Root-Rules.md` §14.2 | {{…}} | {{…}} |
| `Mesa-Rules.md` §7 | {{…}} | {{…}} |
| `Master-Prompt-Reanudacion.md` §2 y §4 | {{…}} | {{…}} |
| `Catalogo-De-Criterios.md` §3 y §4 | {{…}} | {{…}} |

## 4. Lo que no cambia

- El nombre del estado `Superado por ADR-YY`.
- Las diez secciones de un ADR.
- La lista de disparadores de la mesa y las cuatro familias de detención.
- La delegación sobre lo aditivo y reversible.
- Ningún insumo obligatorio nuevo en el despacho.

## 5. El conocimiento, y la diferencia declarada

{{`Knowledge-Logica-De-Decision.md` no se toca. Su §3.2 cubre la tercera fila de la tabla del aviso. La norma agrega el motivo heredado y los relacionados, que el esqueleto de su §5.2 no trae; ante esa diferencia manda la regla (`Master-Prompt.md` §6). Estado del pedido de cambio a su fuente.}}

## 6. Barrido declarado

| Forma anterior (patrón) | Forma vigente | Residuo de la corrida | Exclusiones, con su motivo |
| --- | --- | --- | --- |
| `única edición permitida` | «las únicas ediciones permitidas son dos» | {{salida del comando}} | `_legacy/`; historiales |
| `Propuesto \| Aceptado \| Superado por ADR-YY \| Rechazado` y su forma en prosa | la lista con el calificador | {{salida}} | `_legacy/`; `Expedientes/` |

{{«Supera» no se barre: sigue siendo válido como nombre del acto, y lo usan el conocimiento, `Deriva-Rules.md` §3 y `Master-Prompt.md` §10.}}

## 7. Colisiones, con su medición

{{Por cada término que la intervención escribe —derogar, enmendar, aviso de derogación, motivo heredado—, el comando que localiza sus ocurrencias y su salida (`SDD-Development-Guide.md` §VI.3, comprobación 14).}}

## 8. Devolución al origen

| Criterio que fija el origen | Veredicto |
| --- | --- |
| La cadena: requisito de cualquier origen → propuesta → ADR nueva → derogación | {{cumplido / no, y dónde}} |
| La anterior no se borra y queda marcada con su sucesora | {{…}} |
| Una ADR anterior no veta: a lo sumo se avisa qué decía, quién la tomó y por qué | {{…}} |
| El aviso es uno; con la confirmación rige la nueva; ni se bloquea ni se contradice en silencio | {{…}} |
| El motivo de la anterior pasa a ser condición de la nueva, o se dice por qué ya no aplica | {{…}} |
| Las relacionadas se ajustan en el mismo acto | {{…}} |
| Queda en el framework, para todo producto que se genere con él | {{… con el límite de `Root-Rules.md` §14.7}} |

## 9. Comprobaciones de §VI.3

{{Las catorce, una fila cada una, con su resultado.}}

## 10. Control de cambios

| Versión | Fecha | Cambios |
| --- | --- | --- |
| 1.0 | 2026-12-11 | Emisión inicial (framework 13.24). |
````

---

## 5. Derivados a revalidar y retrocompatibilidad

Derivados del framework:

| Derivado | Qué hay que hacer |
| --- | --- |
| `Catalogo-De-Criterios.md` | Está en la propuesta (§4.6). Recontar los anti-patrones de RA sobre su §4.7 después de aplicar: tienen que dar 15, 10 y 5 |
| `CHANGELOG.md`, nota de coherencia, `_legacy/13.23/` | Obligaciones de toda intervención multiarchivo. La copia a `_legacy/` es del conjunto entero, no sólo de los seis archivos |
| `SDD/Guides/SDD-Development-Guide.md`, `SDD-User-Guide.md`, `SDD-Getting-Started-Guide.md` | No encontré ninguna mención al ciclo de vida de una ADR ni a sus estados (`grep -n 'Superado por'` da vacío en las tres). Se revalidan con el barrido de la nota; no espero cambios |
| `Conocimiento/Index-Knowledge.md` | Su fila de `Logica-De-Decision` dice «ADR consecuente sobre un ADR propio»: sigue siendo cierta. Sin cambios |
| `Deriva-Rules.md`:164 y MP:1481 | Citan `Rules-Arquitectura-Tecnica.md` §3 para «un ADR nuevo que supera al anterior». La cita sigue resolviendo y ahora alcanza a §3.7. Sin cambios |
| `Templates/` y `Examples/` | No mencionan ADR. Sin cambios |
| El ejemplo de RA §7.1 (un fragmento de ADR) | Es un fragmento declarado y no muestra Referencias. No lo extendí. Si el revisor quiere un ejemplo de derogación, es un agregado aparte |

Destinos ya generados con 13.23:

- **Sus ADR en `Superado por ADR-YY` siguen cumpliendo** sin tocarse: el estado no cambia de nombre y §3.7 no es retroactiva.
- **Sus ADR `Aceptado` anteriores a la adopción no necesitan tabla de relación, motivos heredados ni origen del requisito.** Los cuatro criterios enumerables nuevos alcanzan sólo a las ADR con fecha igual o posterior a aquella en que el destino declara 13.24 en su bloque de procedencia.
- **Una derogación vieja en una sola punta** (un `Superado por ADR-YY` cuya ADR-YY no la nombra) se lista como forma anterior y no es hallazgo. Completarla es optativo y deliberado.
- **La compuerta del destino** tiene que sumar un caso por cada enumerable nuevo antes de declararlo cubierto (MP:1412-1424). Hasta entonces, su salida lo enumera entre lo que no mira.
- **Si el destino tiene hoy dos ADR `Aceptado` opuestas**, la regla nueva no lo vuelve incumplidor por la forma. Lo encuentra el criterio interpretativo nuevo en el próximo audit, y se resuelve con una ADR que derogue a una de las dos.
- **No hace falta migración normativa.** La reanudación de un destino en 13.23 puede elegir seguir en su versión: el salto no alcanza a ningún artefacto emitido.

---

## 6. Dependencias

**D-A · La fuente del conocimiento `Logica-De-Decision` (recomendada; no frena la construcción).** La norma propuesta se sostiene sola, porque ante una diferencia manda la regla (MP:577). Pero quien lea sólo el conocimiento va a escribir una decisión consecuente sin motivo heredado y sin relacionadas. Para que los dos textos digan lo mismo, la fuente —y después su copia en `Conocimiento/`, nunca al revés— debería llevar estos cuatro cambios y subir a 1.1:

1. §3.2, fila «Una decisión propia no es un veto», tercera columna. Donde dice «Escribe la decisión consecuente: cita la anterior, dice qué supera, acota o ratifica, el motivo, el límite que pone la pregunta 3 y la reversión en una línea. La deja `Aceptada` y sigue», que diga: «Escribe la decisión consecuente: cita la anterior, dice qué supera, acota o ratifica, el motivo, **qué hace con el motivo de la anterior —lo toma como condición, o dice por qué ya no aplica—**, el límite que pone la pregunta 3 y la reversión en una línea. **Ajusta en el mismo acto las decisiones relacionadas que la nueva toca.** La deja `Aceptada` y sigue».
2. §3.2, fila «La decisión consecuente es pública». Donde dice «Se avisa en el cierre, pero no se pregunta», que diga: «Se avisa en el cierre, **una sola vez**, pero no se pregunta: qué decía la anterior, quién la tomó, por qué, y qué hereda la nueva».
3. §3.2, fila nueva después de «Lo que no supera»: «**Un pedido posterior de quien pidió no se veta** · Si quien pidió pide algo que contradice una decisión registrada, la decisión anterior no lo frena · Le avisa una vez qué decía, quién la tomó y por qué. Con su confirmación —o si el pedido ya la nombraba— escribe la consecuente. Mientras no responde, avanza como provisorio, sin pasos irreversibles».
4. §5.2, un renglón más en el esqueleto, antes de `Límite`: `Hereda: {{motivo de la anterior → condición que lo cubre | ya no aplica: {{por qué}}}}  ·  Ajusta: {{decisiones relacionadas y qué cambia en cada una | ninguna}}`.

Mientras la fuente no cambie, la nota de coherencia declara la diferencia en su §5.

**D-B · Ninguna otra dependencia externa.** La propuesta no necesita herramientas, ni cambios en otro repositorio, ni decisiones de otro framework.

Pedidos que no son míos y devuelvo:

- **Al Product Owner, por la presidencia:** si quiere el literal «Derogado por» en la cabecera del ADR viejo (alternativa B de la pregunta 2, con major), o le alcanza con que el ADR nuevo diga «Deroga a…» y el viejo «Superado por…».
- **A la fase 3 (ensayo):** cinco casos que ejercen la regla a ciegas, uno por fila de la tabla del aviso más el de retrocompatibilidad. (1) El Product Owner pide algo que contradice un ADR sin nombrarlo. (2) Lo pide nombrándolo. (3) Un agente necesita un cambio aditivo que choca con un ADR propio. (4) Una mesa propone un cambio con efecto externo contra un ADR que asienta un veto. (5) Un destino de 13.23 con un `Superado por` en una sola punta. Y un sexto para «una vez»: una reanudación que encuentra el aviso ya emitido.

---

## 7. Riesgos, y la reversión de cada cambio

Riesgos:

| # | Riesgo | Qué lo acota |
| --- | --- | --- |
| 1 | **El aviso se vuelve una pregunta más**, y el lote crece. Es el defecto que 13.23 corrigió | La tercera fila de la tabla no pregunta, y la cuarta no agrega una detención: viaja adentro de la que ya existía |
| 2 | **La fusión como confirmación** puede darse sin que nadie haya leído el aviso | Es el mismo nivel de evidencia que el método ya acepta para aprobar una unidad (MP:1709-1714). La línea `Derogaciones` y `QUÉ NECESITO DE VOS` lo ponen a la vista. Lo marco como duda para el refutador |
| 3 | **La tabla de relación en toda ADR** se llena por reflejo con «sin cambio» | El recuento de candidatas es recalculable, y el criterio interpretativo de contradicción queda para el audit. Los enumerables cierran la forma, no el fondo |
| 4 | **Las cuatro búsquedas traen demasiadas candidatas** en un registro grande, sobre todo la de categoría | Se ve en el recuento. No fijé un tope: no hay un caso medido. Si pasa, la corrección es acotar la búsqueda 4, no sacar la tabla |
| 5 | **Una ADR acumula enmiendas** y deja de leerse sola | §3.7 da el criterio para preferir derogación ante la duda y declara que el umbral de consolidación no está fijado |
| 6 | **El calificador en el campo Estado** rompe un validador de destino que compare contra cuatro literales | Sólo aparece en ADR enmendadas después de adoptar 13.24. El destino actualiza su caso de compuerta al adoptar |
| 7 | **Destinos con fusión delegada en el agente**: la tercera fila rige antes de que el humano la vea | Es el residuo de la lectura A de la pregunta 5. Cerrarlo es adoptar la lectura B |
| 8 | **El conocimiento queda diciendo menos que la norma** hasta que su fuente cambie | Manda la regla (MP:577), y la nota de coherencia declara la diferencia. Dependencia D-A |
| 9 | **Un destino con norma propia no recibe la regla** | H-9. Fuera de esta propuesta; RR §14.7 ya lo declara como límite |

Reversión, una línea por cambio:

| Cambio | Reversión |
| --- | --- |
| C-RA-01 a C-RA-15 | Restaurar `Rules-Arquitectura-Tecnica.md` desde `_legacy/13.23/` (vuelve a 4.6) |
| C-MP-01 a C-MP-10 | Restaurar `Master-Prompt.md` desde `_legacy/13.23/` (vuelve a 8.22) |
| C-RR-01 a C-RR-04 | Restaurar `Root-Rules.md` desde `_legacy/13.23/` (vuelve a 8.9) |
| C-MR-01 a C-MR-03 | Restaurar `Mesa-Rules.md` desde `_legacy/13.23/` (vuelve a 1.6) |
| C-RE-01 a C-RE-04 | Restaurar `Master-Prompt-Reanudacion.md` desde `_legacy/13.23/` (vuelve a 1.15) |
| C-CC-01 a C-CC-05 | Restaurar `Catalogo-De-Criterios.md` desde `_legacy/13.23/` (vuelve a 1.20) |
| Entrada 13.24 del `CHANGELOG.md` | No se borra: se agrega una entrada 13.25 que declara la vuelta atrás |
| Nota de coherencia y expediente `0005` | La nota se retira en la misma entrada que revierte; el expediente queda, con un folio que asienta la reversión |
| Sólo el calificador `enmendado por` (reversión parcial) | Deshacer C-RA-04, C-RA-07 y la mitad de C-RA-02, C-RA-05 y C-RA-06 que lo nombra: las colaterales vuelven a ajustarse con una ADR propia cada una |
| Sólo la confirmación por fusión (reversión parcial) | Quitar ese párrafo de C-MP-05: un aviso sin confirmar queda como decisión pendiente hasta el literal |

La construcción es un solo pedido de fusión, así que la reversión completa es revertir su commit de fusión. En un destino, lo ya emitido con la forma nueva —una ADR con tabla de relación, un estado con calificador— no deja de cumplir bajo 13.23 salvo por el calificador, que habría que convertir.

---

## 8. Lecturas fuera de la lista del §9 del contrato

Todas parciales, con `offset` y `limit`. No leí entero ningún archivo de más de 300 líneas.

| Archivo | Qué leí | Para qué |
| --- | --- | --- |
| RA | §0 a §1.2 (1-40), §3.1, §3.2, §3.4, §3.5, §4.2, §5.1 a §5.4, §9 (control de cambios) | Ubicar §3.7, el estilo de las filas de historial y el criterio de minor y major por archivo |
| MP | cabecera, §5 (tabla de invariantes), §7.0 (599-640), §9.1, §10.0 (1292-1302 y 1390-1424), §10 (1481), §12.1 T1 (1709-1716) y T4 (1746-1766), §15 (formato y última fila), final de §16 | El registro de decisiones pendientes, de dónde saca sus reglas la compuerta, quién fusiona, la forma de la entrega y del glosario |
| RR | §15 completo (955-989) | Precedentes de minor por obligación hacia adelante |
| MR | cabecera, índice de secciones, última fila de §11 | Versión y forma del historial |
| RE | §2 R0 (117-171, parcial), §5.1 R4 (485-512), últimas filas de §8 | Dónde entra un pedido en la reanudación |
| CC | cabecera, §3 (filas 49 y 96-99), §4 (103-135), últimas filas de §6 | El derivado que cuenta anti-patrones por regla |
| `SDD/Guides/SDD-Development-Guide.md` | §VI.3 (728-754) y 944-975 | Las catorce comprobaciones de una intervención y el bloque de impacto sobre destinos |
| `SDD/Devs/Guides/Coherencia-Logica-De-Decision.md` | Entero (54 líneas) | Modelo de nota de coherencia corta |
| `Expedientes/0004-*/README.md` | Carátula | Modelo de carátula |
| `CHANGELOG.md` | 1-30 | Forma de la entrada |
| LdD | cabecera, glosario (40-52), §3.1, §3.4 | Los términos «decisión consecuente» y «delegación» |
| `Deriva-Rules.md` | línea 164 | La vía 2 de la deriva mayor |
| `Vocabulario-Rules.md` | índice y R5 (línea 107) | Confirmar que no propongo un sinónimo de sus seis términos. No leí §9.5: no cambio el nombre del estado |
| `Rules-Base-Conocimiento.md`, `Conocimiento/Index-Knowledge.md`, `Conocimiento/README.md` | sólo `grep` | Precedencia de la regla sobre el conocimiento, y naturaleza de cada documento |
| `Master-Prompt-Migracion.md` | sólo `grep` de «§8.1» | Confirmar que hereda §8.1 por cita |

Fuera del clon abrí tres páginas públicas, citadas en §1.

Sigue: revisión y refutación a ciegas · revisor y refutador · Cierra con: actuaciones 004 y 005
