| Campo | Valor |
|---|---|
| Tipo | providencia |
| Fecha | 2026-12-11 |
| Autor | Presidente de mesa |
| Corrige | — |

# Mesa 1506 — IA.SDD: una ADR nueva deroga a la anterior; aviso único ante contradicción

Contrato de entrada según el marco base de la mesa evaluadora (§2).
Presidencia: el presidente de mesa. Fecha: 2026-12-11. Tramo 1 de 3 (F1: mesa; F2: construcción; F3: ensayo).

## 1. Objeto

- **Artefacto:** el conjunto normativo de `IA.SDD` (repo público `hdcm-dev/IA.SDD`), `main` `31dcdc3`, framework **13.23**.
  Clon local de sólo lectura en `31dcdc3`.
- **Capas derivadas:** las guías (`SDD/Guides/`), las notas de coherencia (`SDD/Devs/Guides/Coherencia-*.md`), el
  `CHANGELOG.md`, el `README.md` del framework, y los destinos ya generados (sus `Adrs/` con estados de la versión vieja).

## 2. Objetivo (una oración)

Que un agente que sólo lee `IA.SDD` aplique, sin preguntar nada, la regla del PO: **un requisito —venga del PO, de un
agente o de una mesa— lleva a una propuesta y a una ADR nueva que deroga a la anterior y ajusta las relacionadas; la
vieja no se borra y queda «derogada por ADR-NN»; y si un pedido contradice una ADR vigente, el orquestador avisa una
vez qué decía, quién la tomó y por qué, y con la confirmación rige la nueva y el motivo de la vieja pasa a ser
condición de la nueva, sin bloquear ni contradecir en silencio.**

## 3. Fuente: el literal del PO

Leelo entero (122 líneas): `po-literal.md` (la transcripción de trabajo de la mesa; lo que se cita de ella está en la actuación 001).
Es la conversación del 2026-12-11 entre el PO y su secretaria (otro agente). Lo esencial:

- 08:27, PO: «no se puede vetar el futuro — como mucho se puede alertar de que eso se vetó y por qué para producir una
  reafirmación o confirmación de la nueva decisión».
- 08:34, PO: la cadena es requisito → propuesta → ADR → derogación de la anterior; el requisito y la propuesta pueden
  venir de agentes o de una mesa, no sólo de él; la ADR nueva implica «agregar ADR colaterales para que no contradiga
  los ADR relacionados».
- 08:35, la secretaria le resume la cadena en cinco pasos (líneas 61-77 del archivo) y propone que las colaterales no
  necesiten una ADR cada una: «la nueva puede decir “deroga a la 33 y enmienda la 32 y la 36”».
- 08:42, PO: «genial y me gustaría que la mesa ajuste el orquestador correspondiente, tenés razón debería ser en IA.SDD».

**Caso de origen (sólo como ejemplo, anonimizado):** en un destino privado, una ADR nueva (la 42) cambió una regla sin
nombrar a la ADR que contradecía (la 33, que asentaba un veto de seguridad de una mesa anterior). En el registro las dos
quedaron vigentes y contradictorias. El destino ya lo corrigió por su cuenta: retiró la 42 y una ADR-43 deroga a la 33
y enmienda la 32, la 36, la 29 y la 08. Esa mesa trabajó con la norma propia del destino («IA.SDD no aplica»): el
pedido del PO es que la regla quede en IA.SDD, para todo producto que se genere con él.

## 4. Restricciones duras

1. **IA.SDD es público.** En lo que se proponga escribir en el repo no van nombres de proyectos, repos privados,
   sesiones, personas, hosts ni organizaciones. El caso de origen se cuenta como «un destino». Tampoco se agregan
   menciones nuevas a la base de conocimiento privada de la que sale la copia de `Knowledge-Logica-De-Decision.md`.
2. **`Conocimiento/Knowledge-Logica-De-Decision.md` es copia fiel de una fuente externa privada:** si cambia, el cambio
   va primero a la fuente. Preferí resolver en la norma (Rules y orquestadores). Si la mesa concluye que el conocimiento
   tiene que cambiar, lo declara como **dependencia** con el texto exacto, y no propone editar la copia sola.
3. Estilo del framework: español rioplatense, prosa normativa con cita de § y archivo, control de cambios por archivo,
   versión semántica por archivo y por framework (sube **minor** si una salida emitida bajo la versión anterior sigue
   cumpliendo; **major** si deja de cumplir — ver los registros de `Root-Rules.md` §15, líneas 955-989).
4. Una ADR aceptada no se reescribe (hoy: `Rules-Arquitectura-Tecnica.md` §3.3 punto 3-4). Si la mesa propone permitir
   otra edición (por ejemplo, una nota de enmienda), lo dice como cambio explícito de esa regla, con su porqué.
5. El PO pidió que lo haga la mesa y que ajuste el orquestador: esto **cambia el conjunto normativo**, no sólo la base de
   conocimiento.

## 5. Decisiones cerradas (no se reabren salvo contradicción demostrada E1/E2)

- D-1. La cadena: requisito (de cualquier origen) → propuesta → ADR nueva → derogación de la anterior.
- D-2. La vieja no se borra; queda marcada con su sucesora.
- D-3. Una ADR anterior no veta una decisión posterior: a lo sumo se avisa qué decía, quién la tomó y por qué.
- D-4. El aviso es **uno**; con la confirmación rige la nueva; no se bloquea ni se contradice en silencio.
- D-5. El motivo de la ADR vieja no se pierde: pasa a ser condición (o límite) de la nueva, o la nueva dice por qué ya no
  aplica.
- D-6. Las ADR colaterales se ajustan en el mismo acto (la forma —ADR propia o enmienda declarada en la nueva— la decide
  la mesa).

## 6. Fuera de alcance

- Aplicarlo a las ADR del destino de origen (lo hace el destino).
- El panel de configuración del modelo de IA de ese destino.
- IA.CDD (otro framework, que ya tiene su mecanismo de `reemplazado`/enmienda: no se toca).
- Escribir en cualquier repo: esta fase **sólo diseña**. La construcción es la F2.

## 7. Umbral y presupuesto

- Severidades del framework: P0–P3 (no S1–S4). Bloquean el cierre P0 y P1.
- Un ciclo. Hasta 10 hallazgos. Lectura dirigida: usá `offset`/`limit`; no leas archivos enteros de más de 300 líneas
  salvo que lo declares.

## 8. Chequeos mecánicos ya corridos por la presidencia (E1)

| Id | Chequeo | Resultado |
|---|---|---|
| M1 | Lista de estados de una ADR | Igual en los tres lugares: `Rules-Arquitectura-Tecnica.md:170`, `:199`, `:351` → `Propuesto · Aceptado · Superado por ADR-YY · Rechazado`. No existe estado parcial (enmendada, derogada en parte) |
| M2 | `deroga`, `reemplaza`, `enmienda` cerca de «ADR» en `SDD/`, `Conocimiento/`, `PROMPTS/` | **0 apariciones.** El único verbo es «superar» (`:132`, `:154`, `:206`, `:276`, `:330`, `:488`; `Master-Prompt.md:509`) |
| M3 | Única edición permitida a una ADR aceptada | `:206`: «la única edición permitida es el cambio de estado a `Superado por ADR-YY`». Ajustar una colateral sin ADR propia no tiene vehículo |
| M4 | Contradicción entre un pedido y una ADR vigente | Ninguna regla la detecta ni manda avisar. §4.3 punto 9 pide «otras ADR relacionadas» en Referencias, pero nada obliga a la nueva a nombrar la que supera |
| M5 | Origen del requisito en §4.3 punto 1 | «qué CU, RN o NFR lo motivan»: no contempla un requisito nacido de una mesa, de un agente o de una orden del PO |
| M6 | Tensión con el conocimiento | `Knowledge-Logica-De-Decision.md` §3.2 (`:146-154`): la decisión consecuente sobre una decisión propia se deja `Aceptada` y «se avisa en el cierre, pero no se pregunta»; y «Lo que no supera: … una decisión que quien pidió tomó en el mismo encargo». El paso 4 aprobado por el PO (`po-literal.md:65`) dice: si el pedido es del PO ya está confirmado; si viene de agentes, aviso con vencimiento **antes** de que rija |
| M7 | Motivo viejo como condición | `Knowledge-Logica-De-Decision.md` §5.2 (`:250-256`) tiene «Límite: la condición de la pregunta 3», que no es el motivo de la ADR derogada. En Rules no hay nada |
| M8 | Género del estado | Rules usa `Aceptado`/`Superado` (masculino, «el ADR»… pero dice «una ADR»); el conocimiento usa `Aceptada` |

## 9. Lectura dirigida (rutas relativas al clon de IA.SDD)

- `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md`: §3.3 (126-135), §3.6 (150-156), §4.1 (158-180), §4.3 (195-206),
  §4.6 (228-264), §4.7 (265-280), §5.5 (328-334), §6 (336-378), §8 (466-538: el snippet del subagente 05).
- `SDD/Devs/Orchestrator/Master-Prompt.md`: §5.1 (475-517; la fila de `:509`), §8.1 (884-1111; en especial 1016-1032),
  §9 (1159-1247), §16 (1978-2045, sólo las dos últimas filas para el formato).
- `SDD/Devs/Rules/Root-Rules.md`: §13 Precedencia (772-832), §14 Reintegración de un cambio posterior al handoff
  (833-954): es la puerta por la que entra un requisito nuevo después de la generación.
- `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md`: §3.1 (227-309) y §4 (310-448), para ver si la reanudación recibe
  pedidos que pueden contradecir una ADR.
- `SDD/Devs/Rules/Mesa-Rules.md` §7 (564-635): la lista cerrada de escalada.
- `Conocimiento/Knowledge-Logica-De-Decision.md`: §2 (73-131), §3.2-§3.3 (146-163), §5.2 (250-258).
- `Conocimiento/Knowledge-Excepcion-A-Un-Conocimiento.md` §4 (102-125).
- `SDD/Devs/Rules/Rules-Backlog-Tecnico.md:190-205` (clases del cambio; «diseño interno reabre … el ADR»).
- `SDD/Devs/Rules/Vocabulario-Rules.md` y `SDD/Devs/Guides/Coherencia-Sustitucion-Lexica-Y-Gobierno-Glosario.md`, sólo si
  proponés cambiar el nombre del estado (`Superado` → `Derogada`): qué exige un cambio de término.
- Formato de expediente y de nota de coherencia: `Expedientes/0004-*/README.md` (carátula) y una nota corta de
  `SDD/Devs/Guides/` a elección.

## 10. Preguntas que la propuesta tiene que contestar

1. **¿Cuál es «el orquestador correspondiente»?** Todo punto de entrada donde un pedido o un requisito puede chocar con
   una ADR vigente (generación, reintegración posterior al handoff, reanudación, el subagente 05, una mesa). Para cada
   uno, dónde va el texto.
2. **Vocabulario:** ¿se conserva `Superado por ADR-YY` y «derogar» queda como el acto, o el estado pasa a
   `Derogada por ADR-NN`? ¿Hace falta un estado para la enmienda de una colateral? Costo de cada opción para los destinos
   ya generados (¿sube major?).
3. **Colaterales:** ¿cómo se ajusta una ADR relacionada sin reescribir su cuerpo? (ADR propia, o enmienda declarada en
   la nueva más un cambio de estado o una nota en la vieja). Cómo se encuentran las relacionadas (no a ojo).
4. **El aviso único:** su forma exacta (qué decía, quién la tomó, por qué, qué propone la nueva, qué condición hereda) y
   a quién va según el origen del pedido (PO, agente, mesa); qué pasa si nadie responde; cómo no se repite.
5. **Composición con `Knowledge-Logica-De-Decision` §3.2-§3.3** (M6): si hay contradicción, cómo se resuelve sin editar
   sólo la copia (restricción 2).
6. **El motivo viejo como condición** (M7): dónde se escribe en la ADR nueva (§4.3) y cómo se verifica.
7. **Criterios de aceptación** nuevos o cambiados en §6 de `Rules-Arquitectura-Tecnica.md`, marcados `[enumerable]` o
   `[interpretativo]`, y si alguno lo puede cubrir la compuerta mecánica de `Master-Prompt.md` §10.0.

## 11. Entregable

Escribí **un solo archivo**: `propuesta.md`, con:

1. **Relevamiento:** lo que dice la norma hoy, en una tabla con cita `archivo:línea`.
2. **Huecos contra la regla del PO:** `H-n`, con evidencia (E1-E4; una conjetura sólo como pregunta), severidad P0-P3 y
   confianza [0,1].
3. **Decisiones de diseño:** por pregunta de §10, las alternativas (al menos dos), la elegida y por qué.
4. **Propuesta normativa con el texto exacto por archivo:** para cada cambio, `archivo`, § y líneas, «reemplazar» (texto
   literal actual) / «por» (texto nuevo), o «agregar después de la línea N». Incluí la fila de control de cambios de cada
   archivo y la versión nueva de cada uno, la versión del framework (13.24 o 14.0) con el motivo, el borrador de la
   entrada del `CHANGELOG.md`, la carátula del expediente `0005` y el esqueleto de la nota de coherencia.
5. **Derivados a revalidar** y **retrocompatibilidad** (un destino generado con 13.23 que tiene `Superado por`).
6. **Dependencias** (si el conocimiento copiado tiene que cambiar: el texto exacto para la fuente).
7. **Riesgos** y la **reversión** de cada cambio en una línea.
8. Al final: las secciones que leíste fuera de la lista del §9, si las hubo.

Sigue: propuesta normativa con el texto exacto por archivo · diseñador · Cierra con: actuación 003
