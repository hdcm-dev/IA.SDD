| Campo | Valor |
|---|---|
| Tipo | constancia |
| Fecha | 2026-12-11 |
| Autor | Presidente de mesa, como implementador |
| Corrige | — |

# Construcción de 13.24

Rama `mesa/derogacion-de-adr`, sobre `main` `31dcdc3` (13.23). Cumple la resolución de la actuación 008.

## 1. Lo aplicado

| Pieza | Qué se hizo | Cómo se comprueba |
|---|---|---|
| Seis archivos normativos | Los 41 cambios: los 43 de la propuesta (actuación 003), con 21 sustituidos por el anexo (actuación 007), uno nuevo (C-RA-16) y uno que sale (C-RE-03). Se aplicaron por guion, no a mano | `evidencia/ev-02-aplicar-propuesta-y-anexo.py`. Corrido sobre un árbol limpio en `31dcdc3`, deja los seis archivos idénticos byte a byte a los de la rama (`evidencia/ev-03-salida-de-la-aplicacion.out`) |
| `Conocimiento/Knowledge-Excepcion-A-Un-Conocimiento.md` 1.1 → 1.2 | §4, rama de la regla: el ADR consecuente deroga o enmienda, nace `Propuesto` y pasa a `Aceptado` al confirmarse o al vencer el aviso | La actuación 008 dejó la decisión a la procedencia. La cabecera dice `Naturaleza: propio` y el documento se versiona en este repositorio (1.0 en 13.22, 1.1 en 13.23), aparte de su par en la base de conocimiento. Por eso se alinea acá |
| `CHANGELOG.md` | Entrada 13.24: el borrador de la actuación 003 §4.7 con las partes que sustituye la actuación 007 §3.1, más la fila del conocimiento propio | — |
| `SDD/Devs/Guides/Coherencia-Derogacion-De-ADR.md` 1.0 | El esqueleto de la actuación 003 §4.9, completo, con §2, §5 y §8 de la actuación 007 §3.2 y las mediciones de §6 y §7 | Las catorce comprobaciones, en su §9 |
| `_legacy/13.23/` | El conjunto superado: `Conocimiento`, `Examples`, `PROMPTS`, `SDD`, `Templates` y `README.md` de `31dcdc3`, como en 13.22 | `git archive 31dcdc3` |
| Este expediente | Carátula, folios 001 a 009 y tres piezas de evidencia | A1 a A11 de `Expediente-Rules.md` §6 |

## 2. Lo que no se hizo, y por qué

- **El conocimiento `Logica-De-Decision` no se toca.** Es copia fiel de su fuente, y el cambio va primero ahí
  (dependencia D-A, actuación 007 §3.3). Queda pendiente en la fuente. La diferencia, mientras tanto, está declarada en
  la nota de coherencia §5 y manda la regla.
- **Las filas 8.21 y 8.22 del historial de `Master-Prompt.md` quedan donde estaban**, después del renglón de fin. La
  actuación 003 lo señaló fuera de alcance y la 008 no lo incorporó. La fila 8.23 las sigue.
- **El calificador de `Rules-Arquitectura-Tecnica.md` §4.3 punto 3** dice `enmendado por ADR-YY` en singular, y el de
  §6 lo dice en lista. Se deja como lo aprobó la mesa: se valida por prefijo, y el singular es el caso de una sola
  enmienda.

## 3. La compuerta S2

- **001:** se asientan sólo las palabras del Product Owner y los pasajes que los folios citan, con su número de línea
  en la transcripción de trabajo. Los nombres de los productos van como `<producto-privado>` y
  `<otro-producto-privado>`. La transcripción entera no se asienta, porque nombra productos y repositorios privados.
- **002:** salen las rutas locales del entorno de trabajo y el nombre de la sesión y del plan de quien presidió.
- **003 a 008:** son copia de los folios de la mesa con su cabecera y su pase. El barrido de nombres privados y de rutas
  del host dio cero.
- **No se asientan** el registro de ADR del destino de origen ni sus expedientes: son de un repositorio privado. Los
  folios citan sus ADR sólo por número.

## 4. Verificaciones

- `.github/scripts/verificar.py` sobre la rama, con las piezas nuevas en el índice: 0 fallas.
- A1 a A11 de `Expediente-Rules.md` §6: vacíos, con dos salvedades.
  - A7 no es evaluable antes del primer push: el expediente todavía no está en `main`.
  - A10 trae dos citas a expedientes de un destino (`SDD/Expedientes/0001-…`) que ya estaban en `main` en `31dcdc3`,
    en el `CHANGELOG.md` y en los expedientes 0001 y 0004. No las escribe esta intervención.
- Integridad del registro en los siete archivos tocados y en la nota: la cabecera es la última fila, en orden y sin
  repetidas.

Sigue: ensayo de los casos F3-7 y F3-8 de la actuación 007 §4 · presidente de mesa · Cierra con: el informe del ensayo, con el resultado de los dos casos y lo que se le informa al Product Owner
