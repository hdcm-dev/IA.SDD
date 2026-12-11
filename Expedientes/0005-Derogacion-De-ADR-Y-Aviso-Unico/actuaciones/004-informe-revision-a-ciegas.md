| Campo | Valor |
|---|---|
| Tipo | informe |
| Fecha | 2026-12-11 |
| Autor | Revisor de la mesa (verificación e implementador ingenuo) |
| Corrige | — |

# Revisión — Mesa 1506 (verificación/QA e implementador ingenuo)

Revisor a ciegas. Base: `propuesta.md` (entera), `contrato.md`, `po-literal.md` 28-120, `chequeo-mecanico.txt` y el clon de `IA.SDD` en `31dcdc3`. No repetí el chequeo mecánico de literales y anclas.
Claves de archivo como en la propuesta: RA, MP, RR, MR, RE, CC, LdD, KEx.
Evidencia: E1 resultado ejecutable, E2 cita literal con ubicación, E3 contraejemplo construido, E4 regla declarada.

## 1. Trazabilidad D-1 a D-6

| Decisión | Dónde la cumple el texto propuesto | Estado |
| --- | --- | --- |
| D-1 cadena, requisito de cualquier origen | C-RA-03 (tabla «La cadena», paso 1), C-RA-05 (renglón `Origen del requisito`), C-RA-13 (criterio), C-RR-03, C-MR-02 | Tiene dónde, pero choca con RA:139 y RA:489, que no se tocan (H-R-1) |
| D-2 la vieja no se borra y nombra a su sucesora | C-RA-02, C-RA-03 («Los dos verbos»), C-MP-02, C-RA-13 (dos puntas) | Cumple |
| D-3 una ADR anterior no veta; a lo sumo se avisa | C-RA-03 (primer párrafo), C-RA-10 (anti-patrón «ADR vigente usada como veto»), C-MP-05, C-MR-02, C-RE-03 | Cumple en el texto; la frontera de la fila 4 lo reabre en un caso (H-R-2) |
| D-4 aviso único, con la confirmación rige la nueva, sin bloquear ni callar | C-MP-05 (bloque, tabla, «una vez por par»), C-MP-10, C-RE-02, C-MP-04/06 | Cumple; quién confirma queda sin criterio en un caso (H-R-2) y el momento de la transición queda abierto (H-R-3) |
| D-5 el motivo viejo pasa a condición, o se dice por qué ya no aplica | C-RA-03 («El motivo de lo que cae…»), C-RA-05, C-RA-08, C-RA-10, C-RA-13 | Cumple para la derogación; para la enmienda hay regla sin criterio (H-R-5) |
| D-6 colaterales en el mismo acto | C-RA-02, C-RA-03 (paso 5 y «Los dos verbos»), C-RA-04, C-RA-06, C-MP-05 («en el mismo acto») | Cumple en el camino con confirmación literal; no en el de confirmación por fusión (H-R-3); el ciclo de vida del calificador está incompleto (H-R-4) |

## 2. Hallazgos

### H-R-1 — Dos textos vigentes que no se tocan siguen exigiendo motivación upstream, contra los cuatro orígenes de D-1

- **Ubicación:** RA:139 (§3.4) y RA:489 (prompt del subagente 05), contra C-RA-03 (paso 1), C-RA-05 y la fila 4.7 de C-RA-15.
- **Afirmación:** la propuesta admite una ADR cuyo requisito no nace de la cadena upstream, pero deja en el mismo archivo dos frases que la declaran huérfana.
- **Evidencia (E2):** RA:139: «Upstream: cada ADR referencia explícitamente las NB, CU, RN o NFR que la motivan. No puede existir ADR huérfana de motivación.» RA:489: «Trazabilidad: cada ADR referencia NB, CU, RN o NFR que la motivan». Texto nuevo, C-RA-15: «§4.3 punto 1 admite además el requisito que no nace de la cadena upstream»; C-RA-03 paso 1: «Los cuatro orígenes abren la cadena por igual». El propio hueco H-5 de la propuesta cita RA:139 como parte del defecto, y ningún cambio C-RA-nn toca esa línea ni la 489 (E1: `chequeo-mecanico.txt` no trae ningún bloque sobre 139 ni 489).
- **Severidad:** P1. **Confianza:** 0,80.
- **Impacto:** el subagente 05 recibe en un mismo prompt «citá NB, CU, RN o NFR» y «el origen puede ser un pedido del Product Owner»; el audit puede marcar como huérfana a la ADR que la regla nueva pide. En la clase «diseño interno» de RR §14.2 la lista arranca en 05 y no hay CU ni RN que citar. El implementador tiene que preguntar si el renglón `Origen del requisito` reemplaza o se suma a la cita upstream.
- **Dirección:** que §3.4 y la línea de Trazabilidad del prompt digan lo mismo que §4.3 punto 1: qué cuenta como motivación para cada uno de los cuatro orígenes, y si una ADR de origen no upstream igual tiene que atarse a una NB o un NFR.

### H-R-2 — La frontera entre las filas 3 y 4 de la tabla del aviso no tiene criterio, y un caso queda sin vehículo

- **Ubicación:** C-MP-05 (tabla «A quién va», filas 3 y 4; punto 1; «Por qué no es una quinta familia»), C-MP-03, C-MR-02.
- **Afirmación:** «una decisión que el Product Owner tomó en persona» decide quién confirma y no está definida en ningún lado; cuando el cambio pasa la prueba de materialidad y la ADR es del Product Owner, la fila 4 manda el aviso «dentro de la detención que ya correspondía», que no existe.
- **Evidencia:**
  - E1: `grep -n -i 'en persona'` sobre MP, MR, RA y LdD da cero. El término es nuevo y no tiene definición.
  - E2: la cabecera de ADR vigente lleva `**Autor:** {{equipo-o-rol}}` (RA:172) y no lleva origen; el bloque del aviso admite `"no consta" si el ADR no lo dice`. Para toda ADR anterior a 13.24 el dato no consta, y la tabla no dice a qué fila va un «no consta».
  - E2: el conocimiento usa otro criterio, operable: «una decisión que quien pidió tomó **en el mismo encargo**» (LdD:154). La norma no lo adopta ni lo reemplaza con otro igual de operable.
  - E3: un agente necesita un cambio aditivo, reversible en una línea, sin riesgo y sin efecto externo, que contradice una ADR que el Product Owner dictó. Fila 3 no aplica. Fila 4: «Va al Product Owner, dentro de la detención o la escalada que ya correspondía por la prueba de materialidad». La prueba pasó: no hay detención. Punto 1 del mismo texto: «El ADR anterior no es una causa de detención». Cierre: «Sólo en la última fila hay una espera, y esa ya era una detención por otra causa». En este caso la única causa de la espera es la ADR anterior.
  - E2 (contradicción entre textos nuevos): C-MP-03 dice que lo que pasa la prueba «**no requiere autoridad del humano**: se resuelve —si choca con un ADR propio, con un ADR consecuente que lo deroga o lo enmienda—», sin la salvedad de la fila 3. C-MR-02 repite: «si el cambio pasa la prueba de arriba, rige la delegación», también sin la salvedad, y omite la fila 2. MR:570-574, que no se toca, dice lo mismo.
- **Severidad:** P1. **Confianza:** 0,75.
- **Impacto:** «quién confirma» es una de las cuatro cosas que el implementador tiene que saber sin preguntar. Con la lectura laxa, un agente deroga por delegación una decisión del Product Owner (lo que la fila 4 dice impedir). Con la estricta, toda ADR «no consta» espera y la ADR vieja veta por otra vía (contra D-3).
- **Dirección:** un criterio decidible para «decisión del Product Owner» (por ejemplo, anclado a lo que la ADR cita: literal o testimonio asentado, o el criterio de LdD:154), una regla para el «no consta», y un vehículo declarado para el aviso de la fila 4 cuando no hay otra detención (hoy el más cercano es la fila de `Decisiones-Pendientes.md`). Alinear C-MP-03 y C-MR-02 con la tabla.
- **Pregunta (no afirmación):** el paso 4 que el Product Owner aprobó dice que lo de agentes va «con aviso … y su vencimiento, así lo ves antes de que rija» (`po-literal.md`:65). El bloque no tiene campo de fecha y la fila 4 deja al anterior rigiendo sin plazo. ¿El vencimiento quedó afuera a propósito?

### H-R-3 — La transición de estados no tiene un ejecutor ni un momento únicos, y la confirmación por fusión la separa del acto

- **Ubicación:** C-MP-05 («La fusión … es la confirmación»; fila 3), C-RA-03 (pasos 3 y 5), C-RA-14, C-RR-03.
- **Afirmación:** tres textos nuevos nombran a tres ejecutores distintos, y en el camino de la fusión la rama principal queda con las dos decisiones a la vista hasta una «unidad siguiente» que puede no existir.
- **Evidencia:**
  - E2: paso 5 de C-RA-03: «Quien aplica». C-RA-14: «No cambies el estado de la anterior: devolvé la ADR nueva en `Propuesto` … y el orquestador te pasa la confirmación». C-MP-05: «el orquestador lo asienta citando el commit de fusión y hace la transición de estados como primer acto de la unidad siguiente».
  - E2: fila 3 de C-MP-05: «nace `Aceptado`»; C-RA-14 manda devolverla siempre en `Propuesto`; C-RA-03 paso 3: «Nace `Propuesto`, salvo que la confirmación ya exista».
  - E3: canal «pedido directo por pedido de fusión» (RR:866), fila 2 de la tabla. El Product Owner no contesta el aviso y fusiona. En la rama principal quedan el cambio aplicado, la ADR nueva en `Propuesto`, la anterior en `Aceptado` y el índice sin tocar. No hay «unidad siguiente» ni orquestador que haga la transición. El criterio enumerable de dos puntas no lo ve, porque sólo mira filas de una ADR `Aceptado`.
- **Severidad:** P2. **Confianza:** 0,75.
- **Impacto:** el estado que la regla quiere eliminar (dos decisiones opuestas en el registro) queda en la rama principal, declarado pero sin dueño que lo cierre; y D-6 («en el mismo acto») no se cumple en el camino más probable.
- **Dirección:** un solo ejecutor nombrado para la edición de estados; y que el camino de la fusión no dependa de una unidad posterior (por ejemplo, que la entrega ya lleve la transición y la fusión la haga regir, o que se nombre quién la hace cuando no hay unidad siguiente).

### H-R-4 — El calificador `enmendado por` no tiene ciclo de vida: varias enmiendas y enmendadora derogada

- **Ubicación:** C-RA-02, C-RA-04, C-RA-06 (punto 10), C-RA-13 (criterio de dos puntas).
- **Afirmación:** la forma literal admite una sola enmendadora, y ninguna de las dos ediciones permitidas sirve para actualizar o quitar el calificador.
- **Evidencia (E3):** (a) ADR-08 queda `Aceptado, enmendado por ADR-43`; después ADR-50 también la enmienda. El texto no dice cómo se escribe el estado, y el criterio enumerable exige el literal `Aceptado, enmendado por ADR-YY`. El riesgo 5 de la propuesta da por hecho que una ADR «acumula enmiendas». (b) ADR-43 enmendó a la 32 y más tarde ADR-60 deroga a la 43. La 32 sigue diciendo «enmendado por ADR-43», que está `Superado`. ¿La enmienda cae, la hereda la 60, la 32 vuelve a su texto? La búsqueda 1 la trae como candidata, pero C-RA-06 sólo permite dos ediciones («el cambio de estado a `Superado por ADR-YY` y el calificador `enmendado por ADR-YY`») y ninguna es retirar o reemplazar un calificador.
- **Severidad:** P2. **Confianza:** 0,80.
- **Impacto:** dos preguntas seguras del implementador en cuanto el registro tenga una segunda vuelta; y un falso incumplimiento del enumerable con dos enmendadoras.
- **Dirección:** fijar la forma con varias enmendadoras y qué le pasa a una enmienda cuando su ADR portadora se deroga (y qué edición lo asienta).

### H-R-5 — Motivos heredados de una enmienda: la regla los pide y ni el criterio ni el anti-patrón los miran

- **Ubicación:** C-RA-03, C-RA-05, C-RA-08 contra C-RA-10 (tercer anti-patrón) y C-RA-13 (cuarto criterio).
- **Afirmación:** regla sin criterio para la mitad del alcance.
- **Evidencia (E2):** regla: «Cada motivo que sostenía lo que cae —la ADR derogada entera, **o la parte enmendada**— se cita literal en la tabla»; «Si la ADR deroga **o enmienda** a otra, el Contexto … lleva la tabla»; título de la tabla: «de una ADR que deroga o enmienda». Criterio: «Toda ADR alcanzada por §3.7 **que deroga a otra** lleva en Contexto la tabla …, con al menos una fila **por ADR derogada**». Anti-patrón: «ADR **que deroga** sin tabla de motivos heredados».
- **Severidad:** P2. **Confianza:** 0,85.
- **Impacto:** en el caso de origen cuatro de las cinco ADR tocadas eran enmiendas: sus motivos pueden perderse sin que ninguna comprobación lo marque (D-5 en las colaterales de D-6).
- **Dirección:** que criterio y anti-patrón tengan el mismo alcance que la regla, o que la regla diga que en la enmienda la tabla es optativa y por qué.

### H-R-6 — La tabla de relación pasa la compuerta vacía: el caso de origen la habría pasado

- **Ubicación:** C-RA-06 (punto 9), C-RA-03 («Las ADR relacionadas…»), C-RA-13 (segundo criterio), tabla «qué ADR mala lo pasa» de la propuesta (§3, pregunta 7).
- **Afirmación:** el enumerable compara dos números que declara la propia ADR, y un texto nuevo normaliza la tabla sin filas.
- **Evidencia:**
  - E2 (contradicción entre textos nuevos): C-RA-06: «Una ADR que no deroga ni enmienda nada lleva la tabla **sin filas** y el renglón igual». C-RA-03: «**Cada candidata lleva su fila** …, con un veredicto —`deroga`, `enmienda` o `sin cambio`». Una ADR que no deroga pero tiene candidatas lleva filas `sin cambio`; la búsqueda 4 (misma `Categoría`) trae candidatas casi siempre.
  - E3: una ADR que contradice a otra y escribe `Búsqueda: … · Candidatas: 0 · Con fila: 0` cumple los cuatro enumerables nuevos (no declara `deroga`, así que tampoco le alcanzan los de dos puntas ni el de motivos). Es la ADR del caso de origen con una línea más. La tabla de la propuesta sobre «qué ADR mala lo pasa» no considera esta, que es la más barata.
  - E4: RA:343-346, sobre la marca: «declarar mecanizable algo que no lo es produce falsa confianza».
- **Severidad:** P2. **Confianza:** 0,80.
- **Impacto:** la compuerta da por cubierta la búsqueda cuando sólo cubre la forma; el defecto de origen sigue dependiendo del audit.
- **Dirección:** corregir la frase de C-RA-06; y hacer que al menos las búsquedas recalculables por guion (la 1, por identificador, y la 4, por `Categoría` del índice) se recalculen y se comparen con las filas, o declarar en el criterio que comprueba forma y no completitud.

### H-R-7 — La «fecha de adopción» que acota tres enumerables no está escrita en ningún lado

- **Ubicación:** C-RA-03 («Lo que esta sección no hace»), C-RA-13 (criterios 2, 4 y 5), §4.0 y §5 de la propuesta, C-RE-02.
- **Afirmación:** el alcance «ADR de fecha igual o posterior a la adopción» depende de una fecha que el bloque de procedencia no lleva, y la propuesta no dice cómo adopta un destino que no migra.
- **Evidencia (E2):** `PRODUCT-MANIFEST-template.md` §1.1: la tabla es «Artefacto del framework | Versión», sin fecha; y «**Cuándo se actualiza.** Solo cuando el árbol se regenera bajo una versión distinta». Propuesta §5: «No hace falta migración normativa. La reanudación de un destino en 13.23 puede elegir seguir en su versión». C-RA-03: «las ADR con fecha anterior a aquella en que el destino declaró esta versión en su bloque de procedencia».
- **Severidad:** P2. **Confianza:** 0,70. (RR §14.6 y RE:151-152 usan la misma fórmula, pero para listar, no para un criterio `[enumerable]` que una compuerta tiene que calcular.)
- **Impacto:** la compuerta no puede decidir a qué ADR le aplican los criterios sin ir al historial de git; y el implementador de un destino ya generado —el caso de origen— no sabe con qué acto empieza a regirle §3.7. La justificación del minor descansa en esta frontera.
- **Dirección:** una fecha de adopción que se pueda leer del árbol, o un corte que no dependa de fecha; y decir con qué acto adopta 13.24 un destino en 13.23 sin migración.

### H-R-8 — La detección previa usa búsquedas que presuponen lo que tiene que encontrar

- **Ubicación:** C-MP-05 («Cuándo corre»), C-RA-03 (las cuatro búsquedas).
- **Afirmación:** el orquestador tiene que contrastar un pedido «por las cuatro búsquedas de §3.7», y esas búsquedas se definen a partir de la ADR derogada y de la ADR nueva, que todavía no existen.
- **Evidencia (E2/E3):** búsqueda 1: «las que citan a **la ADR que se deroga** o se enmienda»; búsqueda 2: los CU, RN, NFR o NB «que motivan a **la nueva** o que motivaban a la derogada»; búsqueda 4: «las de la misma `Categoría`». Ante un pedido en prosa del Product Owner no hay ADR derogada conocida, ni ADR nueva, ni categoría. «Del ámbito» tampoco está definido (¿unidad de entrega, producto, las dos carpetas?). El resultado negativo de la detección no deja rastro.
- **Severidad:** P2. **Confianza:** 0,60.
- **Impacto:** la primera cara del defecto (cumplir callando) depende de un paso que el implementador no sabe cómo ejecutar; el respaldo que queda es la deriva mayor, después de aplicado.
- **Dirección:** decir cómo se arma el contraste a partir del pedido (qué componentes, CU o materias toca) antes de que exista la ADR nueva, y qué ámbito de ADR se mira.

### H-R-9 — El caso «medido» dice `Aceptado` donde la fuente dice «sólo propuesta»

- **Ubicación:** C-RA-15 («las dos quedaron `Aceptado`»), C-MP-05 («dos decisiones `Aceptado` opuestas»), CHANGELOG («las dos decisiones `Aceptado`»), C-RA-03 («Las dos quedaron vigentes, y hubo que retirarla»).
- **Afirmación:** el texto normativo presenta como medido un estado que el literal del pedido contradice.
- **Evidencia (E2):** `po-literal.md`:77: «| 42 | Está sólo propuesta: se retira o se reescribe como la nueva. |»; :98: «la 42, que está sólo propuesta». El contrato (§3) dice «las dos quedaron vigentes», sin estado. La propuesta lo afinó a `Aceptado` en tres lugares.
- **Severidad:** P2. **Confianza:** 0,65 (no pude abrir el destino; puede haber un dato que la presidencia tenga y yo no).
- **Impacto:** un «medido» que no se sostiene en un repo público; y el ejemplo muestra «retirar» una ADR vigente, acto que la norma no tiene (si estaba `Propuesto`, el camino que aplica es el del párrafo «Una ADR `Propuesto` no es inmutable»).
- **Dirección:** confirmar con la presidencia el estado real de la ADR retirada y redactar el caso con lo que conste.

### H-R-10 — Menores

- **Ubicación y evidencia:**
  - C-RA-13, sexto criterio (`[interpretativo]`, «Ninguna ADR `Aceptado` contradice a otra…») no lleva la acotación «alcanzada por §3.7», mientras §3.7 dice «No es retroactiva … no cuentan como incumplimiento» y la propuesta §5 dice que el audit lo encuentra igual en un destino de 13.23 (E2). Conviene decir cuál de las dos vale; toca la justificación del minor.
  - C-MP-05 habla de un destino que «delegó la fusión en el agente»; MP:1711-1713 dice «La fusión y el borrado de la rama son del humano … No hay excepción» (E2). La tensión es anterior (MR disparador 9 ya nombra el merge automático), pero el texto nuevo la trae a MP.
  - «Marcado provisorio» (fila 2) no dice dónde se marca.
  - C-RE-03: «sale una vez y viaja con la decisión»: no dice si lo emite R4 —que no escribe ni despacha a 05, y el bloque necesita el identificador de la ADR nueva— o el orquestador que continúa.
  - La cabecera de la propuesta dice «21 bloques reemplazar y 22 anclas»; el chequeo trae 20 y 21 (E1). La diferencia son la fecha de CC:7 y el ancla del `CHANGELOG.md`, que quedaron sin comprobar por guion.
- **Severidad:** P3. **Confianza:** 0,70.
- **Dirección:** una frase por punto; ninguno bloquea.

## 3. Verificabilidad, versión y formato (pregunta 4)

- **Enumerables.** Los cuatro se pueden comprobar por guion **en su forma**: presencia de tabla y renglón, igualdad de dos números, cruce de estados entre archivos, celdas no vacías, presencia de un rótulo. No comprueban completitud (H-R-6) y su alcance depende de una fecha que no está en el árbol (H-R-7). El de motivos heredados no alcanza a las enmiendas (H-R-5).
- **13.24 minor.** Justificada por `SDD-Development-Guide.md` §VI.1 («Incorporación que no invalida lo vigente → Minor: … un anti-patrón, un criterio de aceptación, una pregunta guía») y por el precedente que la propuesta cita, que existe literal (RR:987, E1: una coincidencia). Condición: que la no retroactividad sea calculable (H-R-7) y que el criterio interpretativo sin acotar se aclare (H-R-10). No encontré nada que obligue a 14.0 con la alternativa A.
- **Filas de control de cambios.** El número de columnas coincide con la última fila de cada archivo (E1): RA 3, MP 4, RR 3, MR 4, RE 3, CC 3. Llevan versión, fecha, titular en negrita, «framework 13.24, expediente `0005`» y «Sube **minor**» como las anteriores.
- **CHANGELOG.** Sigue la forma de `[13.23]`: titular en negrita, nota de coherencia, `_legacy/`, «Agregado», «Cambiado». El bloque «Impacto sobre destinos existentes» sólo es obligatorio en un major; ponerlo con las tres tablas vacías es correcto y ya se hizo en minors anteriores.
- **Recuento del catálogo.** RA §4.7 hoy: 11 = 7 + 4 (contado sobre RA:269-279). Con C-RA-10: 15 = 10 + 5. Total 242 = 118 + 124. Correcto.

## 4. Lo que revisé y está bien

1. **Lo que la propuesta afirma del texto vigente.** MP:577 («manda la regla», en §6), LdD:150-154 y 250-256, KEx:109 y 121, MP:1025-1029, MR:570-574, RR:866-877 y 938-943, RE:148-153 y 418-424, y las referencias cruzadas del texto nuevo (`Mesa-Rules.md` §7.1, MP §7.0, §12.1 T1 y T4, `QUÉ NECESITO DE VOS`, `Producto/Adrs/`, «ADRs que lo gobiernan», «ADR relacionada») existen y dicen lo que se les atribuye. Ninguna cita previa a `Rules-Arquitectura-Tecnica.md` §3.7 choca con la sección nueva (cero coincidencias).
2. **Vocabulario y versión.** Conservar `Superado por ADR-YY` y usar «derogar» para el acto no invalida ninguna salida de 13.23 y deja la copia del conocimiento sin tocar (restricción 2); la dependencia D-A va a la fuente y no a la copia. El cambio de la regla de inmutabilidad está declarado como tal (restricción 4).
3. **Repo público.** En la prosa nueva no hay nombres, y los detalles del caso (un veto de una mesa anterior, cuatro enmiendas, «el choque») no identifican al destino por sí solos ni combinados; el relato «en un destino» es la forma que el `CHANGELOG.md` ya usa. El literal del Product Owner va sin nombres. Único reparo, dentro de H-R-9: que lo que se cuente como «medido» sea exacto.

## 5. Dictamen

**MEJORAR_PLAN.** El diseño es el correcto (dos hogares y citas, estado conservado, calificador, tabla de relación, motivos heredados, tabla del aviso por origen) y la versión minor se sostiene. Antes de construir hay que corregir:

1. **H-R-1 (P1):** alinear RA §3.4 (línea 139) y la línea de Trazabilidad del prompt del 05 (489) con los cuatro orígenes.
2. **H-R-2 (P1):** criterio decidible para «decisión del Product Owner», regla para el «no consta», vehículo del aviso de la fila 4 cuando no hay otra detención, y C-MP-03 y C-MR-02 alineados con la tabla. Contestar la pregunta del vencimiento.
3. **H-R-3 (P2):** un ejecutor y un momento para la transición de estados, también cuando la confirmación es la fusión y no hay unidad siguiente.
4. **H-R-4 a H-R-8 (P2):** ciclo de vida del calificador; motivos heredados de la enmienda con su criterio; la frase «sin filas» y lo que el enumerable de la tabla comprueba de verdad; la fecha de adopción; la detección previa.
5. **H-R-9 (P2):** confirmar el estado de la ADR retirada antes de escribir «medido».

Los P3 de H-R-10 pueden ir en la misma pasada.

Sigue: refutación a ciegas y resolución · refutador y presidente de mesa · Cierra con: actuación 006
