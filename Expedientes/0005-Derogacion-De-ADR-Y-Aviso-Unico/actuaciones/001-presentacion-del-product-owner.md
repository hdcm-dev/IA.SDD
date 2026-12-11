| Campo | Valor |
|---|---|
| Tipo | presentacion |
| Fecha | 2026-12-11 |
| Autor | Product Owner (literal asentado por el presidente de mesa) |
| Corrige | — |

# Presentación del caso

## Visibilidad (S2)

| Repositorio | Visibilidad | Cómo se observó |
|---|---|---|
| `hdcm-dev/IA.SDD` | pública | `git ls-remote` sin credenciales sobre `HEAD`, salida 0, 2026-12-11 17:34 -0300 (`31dcdc3`) |
| El destino del caso | privada | No se asienta su nombre ni el de su organización. Se usa el concepto con una descripción: «un destino privado» |

## Antecedente en la misma conversación

El Product Owner revisaba con su secretaria, un agente, la devolución de un expediente de un destino privado. Al
contrastarla apareció un caso:

1. El destino tenía una ADR `Aceptado` (la 33) que asentaba el veto de seguridad de una mesa anterior.
2. Una ADR nueva (la 42), sólo propuesta pero ya implementada en una rama, cambiaba esa regla sin nombrar a la 33.
3. La secretaria le presentó el pedido del Product Owner, que iba contra el veto, como «el choque», y le preguntó si
   se levantaba el veto. Lo trató como si su pedido necesitara permiso de una mesa anterior.
4. La mesa del veto había trabajado con la norma propia del destino. Su acta dice «IA.SDD no aplica» (líneas 45 y 113
   de la transcripción de trabajo).

## Pedido (literal)

Las palabras del Product Owner, en orden. Se redactan sólo los nombres: `<producto-privado>` es el destino del caso y
`<otro-producto-privado>` es otro producto suyo. Entre corchetes va lo omitido, que no es parte de este caso. El número
de línea es el de la transcripción de trabajo, que los folios 002 a 008 citan como `po-literal.md:<línea>`. Esa
transcripción no se asienta entera porque nombra productos y repositorios privados.

> (línea 4) respecto a los adr, eran las decisiones de diseño , sino me equivoco, - porque no un adr que retifique o
> sobreesciba el original - el software va evolucionando, no es así? - el ciclo del software es cicliclo, y puede que
> una etapa vuelva en una etapa anterior y reajuste - el adr me parecio un mecanismo que muestra el historrial del
> diseño , o no? - creo que el CDD framework no contempla esa idea

> (línea 29) claro , mas arriba lei - y decis de veto que  rechaza el adr-33  - pregunta , ese veto es posterior al
> adr-33 y ademas te estoy pidiendo ahora, asíque ahí una nueva decición de diseño posterior al veto - no se puede
> vetar el futuro - como mucho se puede alertar de que eso se veto y porque para producir una reafirmación o
> confirmación de la nueva decisión - no es así? ahi veo la falla en el razanimeinto del orquestador de CDD

> (línea 52) entonces vendria un nuevo ADR- con el requisito a cumplir o demandando, y eso implica o agregar ADR
> colaterales para que no contradiga los ADR relacionados y el veto fue sobre ADR anteriores
>
> (línea 54) supongamos que si se necesita levantar el vecto por mi pedido - tengamos en cuenta que hubo una mesa que
> analizo el caso minuciosamente y al hacer un veto tiene sus fundamentos - pero hasta ahi es la linea donde se
> encuentra hoy el proyecto - ahora viene una nueva propuesta o nace una nueva propuesta para cumplir un requisito - y
> la propuesta no necesariamente puede venir de mi - incluso ni el requisito puede llegar de mi - pudo haber venido de
> agentes que necesitan cumplir con un objetivo , y plantean una mesa, y la mesa llega un requisito que deriva en una
> propuesta - y luego, viene el ADR - y ahi la derogación de un adr anterior! - jaja - así lo entendí , derogar un adr
> anterior

> (línea 86) tenes razon - <producto-privado> fue confeccionado con IA.SDD - bien ahí! - esta funcioanndo bien -
> entonces en concreto como quedo este puntos  antes de pasar al siguiente

> (línea 118) genial y me gustaria que la mesa ajuste el orquestador correspondeinte , tenes razon debería ser  en
> IA.SDD ,  y esto implica crear un panel de configuración de  modelo, [lo que sigue encarga a otra mesa el diseño de
> pantallas de <producto-privado> y de <otro-producto-privado>; no es parte de este caso]
>
> (línea 120) confirmado y pasemos al punto 3

## Lo que el Product Owner aprobó en bloque

Con «genial … confirmado» (líneas 118 y 120), el Product Owner aprobó la cadena que la secretaria le resumió. Se
transcribe porque los folios citan sus líneas. Se omite sólo la remisión de la línea 65 a una regla de la casa de la
secretaria, que no es del framework:

> (61) **La cadena, como la describiste:**
> (62) 1. **Requisito.** Puede venir de vos, de un agente que necesita cumplir un objetivo o de una mesa.
> (63) 2. **Propuesta.** La mesa lee las ADR vigentes que toca y los fundamentos que tuvieron.
> (64) 3. **ADR nueva, en estado Propuesta.** Dice qué deroga y responde el fundamento viejo: o ya no aplica, o la nueva
> lo cubre con condiciones.
> (65) 4. **Confirmación.** Si el pedido es tuyo, ya está. Si viene de agentes, va con aviso [de una regla de la casa]
> y su vencimiento, así lo ves antes de que rija.
> (66) 5. **Aceptada.** La anterior queda «derogada por ADR-NN». No se borra, y el historial muestra el ciclo.

Y, sobre el caso:

- Las relacionadas no necesitan una ADR cada una: la nueva puede decir «deroga a la 33 y enmienda la 32 y la 36»
  (línea 68).
- La 42 «está sólo propuesta: se retira o se reescribe como la nueva» (líneas 77 y 98).
- El motivo del veto pasa a ser condición de la nueva, con cinco condiciones del producto (líneas 99 a 104).
- La regla, en una línea: «si un pedido contradice una ADR vigente, avisa una vez qué decía, quién la tomó y por qué.
  Con la confirmación, la nueva deroga a la vieja. Ni bloquea ni contradice en silencio» (línea 105).

Sigue: convocatoria de la mesa · presidente de mesa · Cierra con: actuación 002
