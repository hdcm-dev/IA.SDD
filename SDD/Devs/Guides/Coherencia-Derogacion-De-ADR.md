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

Seis archivos normativos y uno de conocimiento propio, con su versión de salida:

- `SDD/Devs/Rules/Rules-Arquitectura-Tecnica.md` **4.7**;
- `SDD/Devs/Orchestrator/Master-Prompt.md` **8.23**;
- `SDD/Devs/Rules/Root-Rules.md` **8.10**;
- `SDD/Devs/Rules/Mesa-Rules.md` **1.7**;
- `SDD/Devs/Orchestrator/Master-Prompt-Reanudacion.md` **1.16**;
- `SDD/Devs/Rules/Catalogo-De-Criterios.md` **1.21**;
- `Conocimiento/Knowledge-Excepcion-A-Un-Conocimiento.md` **1.2**.

Se agregan esta nota y el expediente `0005`. Quedan afuera:

- `Knowledge-Logica-De-Decision.md`: es copia de una fuente, y la diferencia se declara en §5.
- `Deriva-Rules.md`: la fase de ensayo mide si hace falta tocarlo (caso F3-8 del expediente).
- La migración de los destinos: no hay renombres y lo nuevo alcanza sólo a los ADR con el renglón `Origen del requisito`.

## 2. El defecto, medido

En un destino, una ADR nueva, propuesta y ya implementada en una rama, contradecía a una ADR vigente sin nombrarla. La
vigente asentaba el veto de una mesa anterior. Cuando el Product Owner pidió lo contrario del veto, su pedido se le
presentó como «el choque», como si necesitara permiso de esa mesa. Tres causas:

- la ADR nueva no estaba obligada a nombrar a la anterior;
- ninguna regla decía qué hacer ante un pedido que contradice una ADR vigente;
- una ADR relacionada no se podía ajustar sin reescribirla: la única edición permitida era el estado.

## 3. Qué cambia, pieza por pieza

| Pieza | Antes | Después |
| --- | --- | --- |
| `Rules-Arquitectura-Tecnica.md` §3.3, §3.4, §3.7, §4.3, §4.6, §4.7, §5.5, §6, §8 | Una ADR aceptada se supera con otra; una sola edición permitida, el estado; sin regla para la contradicción ni para las relacionadas | §3.7 nueva: la cadena requisito → propuesta → ADR nueva → derogación, con el requisito de cualquier origen; dos verbos, derogar y enmendar; tres ediciones permitidas, todas sobre el estado; cuatro búsquedas y la tabla de relación; los motivos heredados con tres tratamientos; la ADR nueva nace `Propuesto` y la transición es del orquestador; alcance por el renglón `Origen del requisito` |
| `Master-Prompt.md` §5.1, §7.0, §8.1, §12.1 T4, §15, §16 | La prueba de materialidad no distinguía a quién se avisa; nada sobre una ADR vigente que el requisito contradice | El aviso de derogación en §8.1: lectura del índice por objeto con `Leídas: n de N`, un bloque con `VENCE`, cuatro filas según la causa de detención y no según la autoría, al vencer decide la reversibilidad, lo provisorio no es deriva mayor mientras el aviso está abierto. Cierre de unidad y T4 con la línea `Derogaciones`; §7.0 registra el aviso sin confirmar; §15, tres términos |
| `Root-Rules.md` §14.2 | El cambio posterior al handoff no decía qué hacer si contradice un ADR vigente | Lo dice, y remite al aviso de §8.1 |
| `Mesa-Rules.md` §7 | El ADR consecuente se escribía `Aceptado` por la delegación | Un ADR vigente no es un disparador; quién firmó el anterior no cambia la fila; el consecuente nace `Propuesto` |
| `Master-Prompt-Reanudacion.md` §2 | R0 no miraba derogaciones | R0 lista las derogaciones a medias y los avisos vencidos; no reemite ni hace la transición |
| `Catalogo-De-Criterios.md` §3 y §4 | 238 anti-patrones | Una situación nueva; 241 anti-patrones |
| `Knowledge-Excepcion-A-Un-Conocimiento.md` §4 | El ADR consecuente quedaba `Aceptado` en el acto | Deroga o enmienda, nace `Propuesto` y pasa a `Aceptado` al confirmarse o al vencer el aviso |

## 4. Lo que no cambia

- El nombre del estado `Superado por ADR-YY`. «Derogar» es el nombre del acto.
- Las diez secciones de un ADR.
- La lista de disparadores de la mesa y las cuatro familias de detención.
- La delegación sobre lo aditivo y reversible.
- Ningún insumo obligatorio nuevo en el despacho.

## 5. El conocimiento, y las diferencias declaradas

`Conocimiento/Knowledge-Logica-De-Decision.md` no se toca: es copia fiel de su fuente, y un cambio va primero ahí. Queda en 1.0 con tres diferencias respecto de la norma. Ante cada una manda la regla (`Master-Prompt.md` §6, «Precedencia del conocimiento»).

| Dónde | Qué dice el conocimiento | Qué dice la norma | Clase |
| --- | --- | --- | --- |
| §3.2, «Una decisión propia no es un veto», y §5.2, renglón `Estado` | La decisión consecuente queda `Aceptada` y se sigue | Nace `Propuesto` y pasa a `Aceptado` cuando se confirma o cuando vence el aviso; mientras tanto avanza como provisoria (`Master-Prompt.md` §8.1) | **Contradicción** |
| §3.2, «La decisión consecuente es pública» | Se avisa en el cierre, sin preguntar | Igual, y además el aviso es uno, lleva vencimiento y dice qué decía la anterior, quién la tomó y por qué | La norma agrega |
| §5.2, esqueleto | `Límite`: la condición de la pregunta 3 | Además, el motivo de la anterior con uno de tres tratamientos, y las decisiones relacionadas que se ajustan | La norma agrega |

Lo que no difiere: la prueba de materialidad, las cinco salidas y que una decisión propia no es un veto. El pedido de cambio a la fuente lleva el texto exacto y está asentado en el expediente `0005` (actuación 007, §3.3). Cuando la fuente suba a 1.1, la copia se actualiza y esta sección se cierra con su fecha.

`Conocimiento/Knowledge-Excepcion-A-Un-Conocimiento.md` repetía la misma diferencia en su §4. Ése sí es propio del
framework, con versión propia (1.1, 1.2), y se alinea en esta misma intervención.

## 6. Barrido declarado

Sobre el árbol vivo, sin `_legacy/`, `Expedientes/` ni `CHANGELOG.md`:

| Forma anterior (patrón) | Forma vigente | Residuo de la corrida | Exclusiones, con su motivo |
| --- | --- | --- | --- |
| `única edición permitida` (`grep -rniE`) | «… ediciones permitidas son tres, cada una con su fila» (§4.3 punto 10) | 0 | `_legacy/` y los historiales: registran lo que fue |
| `Superado por ADR-YY o Rechazado` y `Propuesto \| Aceptado \| Superado por ADR-YY \| Rechazado` | La lista con el calificador `enmendado por` | 0 en la forma vieja. Las dos ocurrencias que quedan (`Rules-Arquitectura-Tecnica.md` §4.3 punto 3 y §6) ya traen el calificador | `_legacy/`, `Expedientes/` |

«Supera» no se barre: sigue siendo válido como nombre del acto, y lo usan el conocimiento, `Deriva-Rules.md` §3 y `Master-Prompt.md` §10.

## 7. Colisiones, con su medición

Medido con `grep -rliE '<término>'` sobre el mismo árbol de §6:

| Término | Dónde aparece | Colisión |
| --- | --- | --- |
| `derog` | Los siete archivos de §1 y nueve más: cuatro notas de coherencia, `Rules-Backlog-Tecnico.md`, `SDD-Development-Guide.md` y tres conocimientos. `Root-Rules.md` y `Mesa-Rules.md` ya lo usaban antes de esta versión | **Ninguna.** Los usos anteriores dicen «dejar sin efecto una regla o una decisión» («sin derogar nada», «no deroga la detención», «lo deroga sin decisión»), que es el sentido que esta versión le da |
| `enmiend` / `enmend` | Los archivos tocados (`Root-Rules.md` ya decía «revisión y enmienda») y una nota de coherencia, que habla de la enmienda a la convención de cambios de un destino | **Ninguna.** El uso anterior es genérico y compatible |
| `aviso de derogación` | Sólo los archivos tocados | Término nuevo, sin uso previo |
| `motivo heredado` | Sólo los archivos tocados | Término nuevo, sin uso previo |
| `Origen del requisito` | Sólo los archivos tocados | Renglón nuevo, sin uso previo |
| `Leídas:` | Sólo `Master-Prompt.md` | Renglón nuevo, sin uso previo |

## 8. Devolución al origen

| Criterio que fija el origen | Veredicto |
| --- | --- |
| La cadena: requisito de cualquier origen → propuesta → ADR nueva → derogación | **Cumplido.** `Rules-Arquitectura-Tecnica.md` §3.7 y §3.4 |
| La anterior no se borra y queda marcada con su sucesora | **Cumplido.** Queda `Superado por ADR-YY` y la nueva la nombra en su tabla de relación. Que el nombre del estado no pase a «Derogada por» es decisión de la mesa (expediente `0005`, actuación 006 §3), y el informe del ensayo se la explica al Product Owner con el costo de la otra opción |
| Una ADR anterior no veta: a lo sumo se avisa qué decía, quién la tomó y por qué | **Cumplido.** `Master-Prompt.md` §8.1, aviso de derogación, renglón `QUIÉN LA TOMÓ` |
| El aviso es uno; con la confirmación rige la nueva; ni se bloquea ni se contradice en silencio | **Cumplido**, con vencimiento. El plazo por defecto es de siete días corridos, sin un caso medido que lo respalde, y el texto lo dice |
| Si el requisito viene de agentes, va con aviso y su vencimiento, para que el Product Owner lo vea antes de que rija | **Cumplido.** Fila 3 de la tabla de §8.1 |
| El motivo de la anterior pasa a ser condición de la nueva, o se dice por qué ya no aplica | **Cumplido**, con un tercer tratamiento («descartado por quien decide») reservado al literal de quien decide |
| Las relacionadas se ajustan en el mismo acto | **Cumplido.** La enmienda, con su calificador en lista, y la tabla de relación |
| Queda en el framework, para todo producto que se genere con él | **Cumplido para los destinos que corren los orquestadores. No alcanzado por los orquestadores en un destino con norma propia** (`Root-Rules.md` §14.7), que es como ocurrió el caso de origen. A ese destino le llega por el párrafo citable de `Rules-Arquitectura-Tecnica.md` §3.7, si lo adopta desde su convención de cambios |

Lo que esta nota no verifica, y va al ensayo del expediente:

- si la lectura por objeto y las cuatro búsquedas encuentran las cinco ADR del caso de origen (F3-7);
- qué hace el sensado de deriva en la ventana provisoria (F3-8). Puede fallar por diseño, y entonces vuelve a la mesa
  como dependencia sobre `Deriva-Rules.md` §3.

## 9. Comprobaciones de §VI.3

| # | Comprobación | Resultado |
| --- | --- | --- |
| 1 | Invariantes D1–D9 | Sin violaciones: no hay artefactos nuevos del método; los cambios son de texto normativo dentro de secciones existentes y una subsección nueva por archivo |
| 2 | Autosuficiencia | Cero referencias fuera del árbol en el conjunto normativo. El expediente nombra sólo el repositorio público `hdcm-dev/IA.SDD` |
| 3 | Referencias internas | `.github/scripts/verificar.py`: 0 fallas |
| 4 | Contradicción con lo que ya estaba | Una, declarada en §5: el conocimiento copiado frente a la norma, con la regla de precedencia |
| 5 | Control de cambios | Una fila por archivo modificado: los siete de §1 |
| 6 | Caso degenerado | No aplica: no cambia el layout |
| 7 | Nada fuera del alcance | Sin cambios colaterales. Las filas 8.21 y 8.22 del historial de `Master-Prompt.md`, escritas después del renglón de fin, se dejan como estaban; la 8.23 las sigue |
| 8 | Barrido por concepto | §6: residuo 0 |
| 9 | Coherencia interna | La mesa la revisó en dos dictámenes independientes y una vuelta de correcciones (expediente `0005`, actuaciones 004 a 008) |
| 10 | Integridad del registro | La versión de cabecera es la última fila en los siete archivos, en orden y sin repetidas |
| 11 | Cobertura de la nota | Esta nota, para la entrada 13.24 |
| 12 | Cobertura del catálogo | `Catalogo-De-Criterios.md` 1.21: la situación nueva y el recuento de anti-patrones (241) |
| 13 | Devolución al origen | §8 |
| 14 | Colisiones con su medición | §7 |

## 10. Control de cambios

| Versión | Fecha | Cambios |
| --- | --- | --- |
| 1.0 | 2026-12-11 | Emisión inicial (framework 13.24). |
