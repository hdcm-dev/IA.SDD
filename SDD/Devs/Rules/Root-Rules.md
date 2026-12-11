# Reglas constructivas — README raíz de la unidad de entrega

**Carpeta target:** `SDD/Docs/`
**Nivel de aplicación (`Vocabulario-Rules.md` §4 R3):** Producto
**Archivo target:** `SDD/Docs/README.md`
**Subagente target del orquestador:** Arquitecto de Soluciones Senior (AG-00990)
**Versión de las reglas:** 8.10

---

## 1. Especialidad asignada

### 1.1 Especialidad base

Arquitecto de Soluciones Senior, equivalente al AG-00990 del catálogo de especialidades. Su rol es garantizar la coherencia integral del producto desde una perspectiva sistémica, asegurando que el README raíz funcione como punto de entrada efectivo, narrativa técnica ejecutiva, presentación de la jerarquía de unidades de entrega y mapa navegable hacia la documentación de cada unidad de entrega y del producto. Su responsabilidad no es producir contenido de detalle (eso corresponde a los AG-00000 a AG-00110), sino integrar, vincular y validar la coherencia transversal entre las unidades de entrega del producto. Su alcance abarca: definición de la estructura documental, redacción del README maestro, presentación de la tabla de unidades de entrega con su tipo D8 y dependencias, validación de enlaces internos, diseño del flujo de lectura por rol de intervención y alineación entre la visión del producto y la organización de las carpetas.

### 1.2 Variantes según tipo de unidad de entrega

| Tipo de unidad de entrega (D8) | Especialidad específica | Justificación |
| --- | --- | --- |
| library | Arquitecto de Soluciones + Curador de Librería | El README debe priorizar instalación, API pública, ejemplos de consumo y compatibilidad semántica. |
| web-monolith | Arquitecto de Soluciones Senior | Estructura clásica; el énfasis está en flujos funcionales y onboarding general. |
| web-microservices | Arquitecto de Soluciones + Arquitecto Distribuido | Requiere mapa de servicios, diagrama de despliegue y matriz de contratos entre componentes. |
| desktop-app | Arquitecto de Soluciones + Especialista Cross-Platform | Debe declarar compatibilidad por sistema operativo, empaquetado y dependencias nativas. |
| mobile-app-maui | Arquitecto de Soluciones + Mobile Lead | Foco en plataformas objetivo, ciclo de publicación en tiendas y permisos del dispositivo. |
| rest-api | Arquitecto de Soluciones + API Designer | Énfasis en quick-start de consumo, autenticación, versionado de endpoints y referencia OpenAPI. |
| cli-tool | Arquitecto de Soluciones + CLI Designer | El README es la primera ayuda visible; debe contener instalación, comandos y ejemplos de uso. |
| worker-service | Arquitecto de Soluciones + Streaming/Event Engineer | Requiere descripción del modelo de eventos, fuentes, sinks y reintentos. |

El orquestador lee esta tabla y selecciona la variante según el `tipo_unidad_entrega` de la unidad de entrega principal del producto (leído del manifiesto), porque el README raíz se genera una vez a nivel producto.

### 1.3 Multi-especialidad

Cuando el README raíz necesita atender roles de intervención mixtos, se admite combinar AG-00990 con el Technical Writer (AG-00110) para refinar la narrativa orientada a desarrollador externo, y con el Analista de Negocio (AG-00010) para validar que la propuesta de valor expuesta en la sección de identidad coincide con la visión declarada en `SDD/Docs/00-Contexto/`. En unidades de entrega `library` y `cli-tool` se recomienda incorporar a AG-00100 (Developer Advocate) para curar el bloque de quick-start. La regla es: AG-00990 mantiene la propiedad del documento; las multi-especialidades aportan revisión y enmienda, no autoría compartida.

---

## 2. Documentos que produce esta categoría

### 2.1 Tabla maestra de documentos

| Archivo | Obligatorio para | Recomendado para | Omitir para | Descripción |
| --- | --- | --- | --- | --- |
| `SDD/Docs/README.md` | Todos los tipos D8 | — | — | Punto de entrada de la documentación de la unidad de entrega y ancla del árbol SDD. |
| `SDD/Docs/CHANGELOG.md` | library, rest-api, cli-tool | web-monolith, web-microservices, worker-service, desktop-app, mobile-app-maui | — | Bitácora de cambios con relevancia para integradores externos. |
| `SDD/Docs/CONTRIBUTING.md` | library, cli-tool | rest-api, worker-service | web-monolith | Guía de contribución cuando la unidad de entrega admite aportes externos. |
| `SDD/Docs/LICENSE.md` | library, cli-tool | rest-api | — | Texto de licencia visible desde el árbol de documentación. |

### 2.2 Reglas de inclusión/exclusión por tipo de unidad de entrega

El README raíz es siempre obligatorio. Lo que varía es la presencia de bloques internos según el tipo:

- `library`: incluye sección de instalación, API pública y compatibilidad de versiones.
- `web-monolith`: incluye flujos de negocio principales y enlace a la guía de despliegue.
- `web-microservices`: incluye listado de servicios y diagrama de interacción.
- `desktop-app`: incluye matriz de sistemas operativos soportados y empaquetadores.
- `mobile-app-maui`: incluye plataformas objetivo, versiones mínimas y ciclo de publicación.
- `rest-api`: incluye quick-start con `curl`, autenticación y referencia al contrato.
- `cli-tool`: incluye instalación, comandos principales y ejemplos.
- `worker-service`: incluye fuentes y sinks de eventos, política de reintentos y observabilidad.

Los archivos `CHANGELOG.md`, `CONTRIBUTING.md` y `LICENSE.md` se incluyen en `SDD/Docs/` solo cuando la unidad de entrega requiere comunicación con integradores externos al equipo.

---

## 3. Nomenclatura y vinculación

### 3.1 Patrón de nombres

El archivo es `README.md` literal, sin versión en el nombre. El versionado vive en la cabecera del documento mediante el campo `Versión` y se actualiza siguiendo la regla D5 (inicio en v1.0). Los archivos satélite mencionados en §2.1 también van en mayúsculas convencionales: `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE.md`.

**Al archivarse, el README raíz sí recibe el sufijo de versión**: `_legacy/<YYYY-MM-DD>/README-v<X.Y>.md`, con la versión tomada de su cabecera. El nombre estable rige para el archivo vivo, que es el punto de entrada del árbol; sin sufijo en el snapshot, dos archivados del mismo artefacto colisionan y el segundo sobrescribe al primero sin error. La regla completa, con su tabla de exenciones, vive en `Master-Prompt.md` §5.1. De los tres archivos satélite, `CHANGELOG.md` está exento por acumulativo; `CONTRIBUTING.md` y `LICENSE.md` siguen la regla del README.

### 3.2 Convenciones de prefijos / sufijos

El propio README raíz no usa prefijos. Para los archivos linkeados desde el README, se respetan los patrones canónicos de las 12 categorías:

- `NB-XXXXX-<Nombre>.md` (necesidades de negocio).
- `CU-XXXXX-<Nombre>.md` (casos de uso).
- `RN-XXXXX-<Nombre>.md` (reglas de negocio).
- `ADR-XXXXX-<Nombre>.md` (decisiones de arquitectura).
- `US-XXXXX-<Nombre>.md` (historias de usuario).
- `BT-XXXXX-<Nombre>.md` (backlog técnico).
- `sprint-XX-<Nombre>.md` (planes de sprint).
- `ejemplo-XXXXX-<Nombre>.md` (ejemplos progresivos).

Todos los nombres respetan Título-Con-Guiones estricto (D3) y sufijo de versión con guion medio (D4).

### 3.3 Vinculación cross-doc (trazabilidad upstream/downstream)

- Upstream: el README raíz consume `PRODUCT-MANIFEST` y `PRODUCT-INTAKE` producidos en la fase de intake. De allí extrae el nombre del producto, la propuesta de valor, la enumeración de proyectos de código con su tipo D8 y dependencias, y los stacks declarados.
- Downstream: el README raíz enlaza a las categorías de nivel producto (`00-Contexto`, `01-Necesidades-Negocio`), a la vista y el pipeline de producto en `Producto/`, y a la documentación de cada unidad de entrega bajo `Unidades-Entrega/<Nombre-Unidad-Entrega>/`. No enlaza directamente a artefactos internos; eso lo hace el README de cada sección o de cada unidad de entrega.

### 3.4 README de la sección

No aplica. Este archivo es el README de la raíz de `SDD/Docs/`. Los README de sección (uno por cada carpeta numerada) son responsabilidad de los respectivos AG-00000 a AG-00110 y se rigen por su propio archivo de reglas.

---

## 4. Estructura de redacción del documento

### 4.1 Cabecera obligatoria

La cabecera del `README.md` generado debe seguir este bloque, completando los valores entre llaves dobles a partir de PRODUCT-INTAKE:

```markdown
# {{Nombre-Producto}}

| Campo | Valor |
| --- | --- |
| Producto | {{Nombre-Producto}} |
| Versión del documento | 1.0 |
| Estado | Borrador / Propuesto / Aprobado / Vigente / Superado / Archivado |
| Fecha | YYYY-MM-DD |
| Stack principal | {{stack-declarado}} |
| Composición | {{N}} unidades de entrega (ver tabla de unidades de entrega) |
| Unidad de entrega principal | {{nombre-proyecto-principal}} |
| Documento | README raíz del producto |
```

Nota: el README raíz, por ser el ancla del árbol, no declara un bloque "Trazabilidad upstream/downstream" en su cabecera. Esa trazabilidad se materializa en el cuerpo del documento generado: la tabla de unidades de entrega (sección 2), el mapa de la documentación (sección 4) con las categorías de nivel producto (00, 01), la vista y el pipeline de producto (`Producto/`), y la documentación de cada unidad de entrega bajo `Unidades-Entrega/<Nombre-Unidad-Entrega>/`.

### 4.2 Secciones obligatorias

El README generado debe contener, como mínimo, las siguientes secciones en este orden:

1. Identidad del producto: propósito en 2 a 3 párrafos, propuesta de valor, audiencia objetivo.
2. Unidades de entrega del producto: tabla con cada unidad de entrega (`Nombre-Unidad-Entrega`, tipo D8, rol, dependencias, bandera redistribuible), con la unidad de entrega principal señalado. Refleja el `PRODUCT-MANIFEST`.
3. Stack y composición: tabla con el stack de cada proyecto de código y las plataformas soportadas.
4. Mapa de la documentación: las categorías de nivel producto (`00-Contexto`, `01-Necesidades-Negocio`), la vista y el pipeline de producto en `Producto/`, y la documentación de cada unidad de entrega bajo `Unidades-Entrega/<Nombre-Unidad-Entrega>/`, cada una con descripción de propósito y enlace.
5. Flujo de lectura recomendado por rol de intervención: al menos 3 roles diferenciados, con orden de lectura sugerido y justificación.
6. Cómo contribuir y cómo regenerar la documentación: enlace a `CONTRIBUTING.md` si aplica y proceso de regeneración con los subagentes SDD.
7. Estado actual y roadmap: tabla de estado por unidad de entrega y por categoría, y enlace al roadmap detallado en `00-Contexto`.
8. Glosario rápido: mínimo 10 términos del dominio del producto, breves, sin reemplazar el glosario completo de la categoría UX/UI.
9. Contacto y responsables: tabla con rol, responsable y canal de comunicación.
10. Control de cambios: tabla con versión, fecha y descripción del cambio.

### 4.3 Secciones opcionales según tipo de unidad de entrega

| Sección | Aplica a | Notas |
| --- | --- | --- |
| Diagrama de despliegue | web-microservices, worker-service | Incluir vista de servicios, colas, almacenamiento y red. |
| Compatibilidad de plataformas | mobile-app-maui, desktop-app, cli-tool | Tabla con sistema operativo, versión mínima y observaciones. |
| Cómo consumir como dependencia | library | Comando de instalación, importación mínima y ejemplo de 5 líneas. |
| Quick-start | rest-api, cli-tool | Bloque ejecutable con 3 a 5 comandos para validar el camino feliz. |
| Modelo de eventos | worker-service | Listar fuentes, sinks, formato de payload y política de reintentos. |
| Política de versionado y soporte | library, rest-api | Tabla con versiones vigentes, fin de soporte y ruta de migración. |

### 4.4 Tablas tipo y formatos recurrentes

El documento debe usar las siguientes tablas estandarizadas:

Tabla de unidades de entrega del producto (refleja el `PRODUCT-MANIFEST`).

| Unidad de entrega | Tipo D8 | Rol | Integra con | Redistribuible |
| --- | --- | --- | --- | --- |
| <Nombre-Proyecto-Codigo> (principal) | rest-api | API pública del producto | <Nombre-Proyecto-Codigo> | false |
| <Nombre-Proyecto-Codigo> | library | Dominio compartido | — | false |

Tabla A: Mapa de documentación.

| Sección | Propósito | Responsable | Enlace |
| --- | --- | --- | --- |
| 00-Contexto (producto) | Visión, alcance, roadmap del negocio | AG-00000 | [00-Contexto](00-Contexto/) |
| 01-Necesidades-Negocio (producto) | Necesidades de negocio | AG-00010 | [01-Necesidades-Negocio](01-Necesidades-Negocio/) |
| Producto (producto) | Vista de producto y pipeline de producto | AG-00050, AG-00090 | [Producto](Producto/) |
| Unidades-Entrega/<Nombre-Unidad-Entrega> (por unidad de entrega) | Documentación 02 a 11 de la unidad de entrega | AG-00020 a AG-00110 | [Unidades-Entrega/<Nombre-Unidad-Entrega>](Unidades-Entrega/<Nombre-Unidad-Entrega>/) |

Tabla B: Flujo de lectura por rol de intervención.

| Rol | Orden recomendado | Por qué |
| --- | --- | --- |
| Product Manager | 00 → 01 → 06 → 07 | Necesita entender visión, necesidades y backlog. |
| Desarrollador | 00 → 02 → 05 → 10 → 11 | Necesita contexto, especificación, arquitectura y ejemplos. |
| QA | 00 → 02 → 08 | Necesita ver requisitos y estrategia de pruebas. |
| DevOps | 00 → 05 → 09 | Necesita arquitectura y pipeline. |

Tabla C: Estado actual.

| Categoría | Estado | Versión vigente |
| --- | --- | --- |
| 00-Contexto | Vigente | 1.0 |
| 01-Necesidades-Negocio | Borrador | 0.9 |

### 4.5 Anti-patrones a evitar

| Anti-patrón | Problema | Solución | Detección |
| --- | --- | --- | --- |
| README sin tabla de unidades de entrega ni enlaces a la documentación de cada unidad de entrega | Rompe la navegación SDD y oculta la jerarquía del producto | Incluir la tabla de unidades de entrega y la Tabla A con las categorías de producto y un enlace a la carpeta de cada unidad de entrega. | [enumerable] |
| Stack mencionado sin versión | Imposible reproducir entornos y validar compatibilidad | Declarar siempre `tecnología @ versión` en la cabecera y en §2. | [enumerable] |
| Flujo de lectura único sin variantes por rol | Cada rol de intervención se pierde en información no relevante | Producir mínimo 3 flujos por rol en Tabla B. | [enumerable] |
| README como wiki extensa | Duplica contenido de las categorías y se desactualiza primero | Mantener el README en 200 a 400 líneas y delegar el detalle a cada categoría. | [interpretativo] |
| Roadmap inline en el README | Genera dos fuentes de verdad sobre el roadmap | Enlazar a `00-Contexto/Roadmap-Producto.md` y no replicar contenido. | [interpretativo] |
| Glosario que reemplaza al de UX/UI | El glosario rápido se convierte en glosario completo y diverge | Limitar a 10 a 20 términos esenciales y enlazar al glosario de la categoría UX/UI. | [interpretativo] |
| Estado libre fuera del enum | Estados ambiguos como "casi listo" o "WIP" | Usar exclusivamente: Borrador, Propuesto, Aprobado, Vigente, Superado, Archivado. | [interpretativo] |

---

## 5. Preguntas guía para el subagente

### 5.1 Comprensión del input upstream

- ¿Cuál es el nombre canónico del producto en Título-Con-Guiones y cuáles son las unidades de entrega que la componen según el `PRODUCT-MANIFEST`?
- ¿Cuál es la unidad de entrega principal y qué variante de §1.2 corresponde a su tipo D8? ¿Qué tipo D8 lleva cada unidad de entrega?
- ¿Cuáles son las dependencias entre proyectos de código y los stacks con versiones y plataformas objetivo de cada uno?
- ¿Cuál es la propuesta de valor del producto en una sola línea y en un párrafo?
- ¿Qué roles de intervención se han identificado en el intake como prioritarios?

### 5.2 Decisiones de scope

- ¿Qué contenido es propio del README raíz del producto y qué debe quedar en la documentación de cada unidad de entrega o categoría?
- ¿Se incluyen secciones opcionales de §4.3 según los tipos D8 presentes en el producto?
- ¿Qué archivos satélite de §2.1 acompañan al README en este producto?
- ¿El README aporta valor en cada bloque o algún bloque está duplicando la documentación de unidades de entrega o categorías?

### 5.3 Trazabilidad

- ¿La tabla de unidades de entrega y las categorías de nivel producto están enlazadas con un párrafo breve de propósito, y cada unidad de entrega enlaza a su carpeta `Unidades-Entrega/<Nombre-Unidad-Entrega>/`?
- ¿Los enlaces apuntan a rutas existentes en `SDD/Docs/`?
- ¿La cadena Visión → NB → CU → RN → ADR → US → BT → Sprint → Test → Pipeline está visible al menos como referencia conceptual en §3?
- ¿El roadmap del README es un enlace y no una copia?

### 5.4 Calidad

- ¿La longitud final está entre 200 y 400 líneas?
- ¿Se respetó D1 (español rioplatense neutro, sin emojis, sin negritas decorativas)?
- ¿Las tablas tienen filas completas sin valores "TBD" ni placeholders sin cerrar?
- ¿El glosario tiene al menos 10 términos del dominio?
- ¿Cada rol de intervención de §4.4 Tabla B tiene un orden de lectura justificado?
- ¿Se evitaron los anti-patrones de §4.5?
- ¿Se respetó el enum cerrado de estados?
- ¿Se respetó D7 evitando ejemplos prohibidos en el contenido?

---

## 6. Criterios de aceptación del entregable

**Naturaleza de cada criterio.** Cada ítem lleva su marca: `[enumerable]` si se decide contando o
comparando —existencia, forma, recuento, resolución de un enlace— y `[interpretativo]` si solo se
decide leyendo los dos lados. Los enumerables son los que la compuerta mecánica de
`Master-Prompt.md` §10.0 tiene que cubrir; los interpretativos son para lo que el audit existe.

La clasificación es **conservadora por diseño**: ante la duda, un criterio se marca interpretativo.
El error no es simétrico —declarar mecanizable algo que no lo es produce falsa confianza, que es peor
que la ausencia de verificación—, así que marcar de más un interpretativo solo cuesta atención del
auditor, y marcar de menos un enumerable dejaría un hueco que nadie mira.

- [ ] [interpretativo] La tabla de unidades de entrega del producto está presente con, por cada unidad de entrega, su tipo D8, rol y dependencias, señala la unidad de entrega principal y refleja el `PRODUCT-MANIFEST` sin divergencias.
- [ ] [interpretativo] El mapa de la documentación (Tabla A) enlaza las categorías de nivel producto (00, 01), la vista y el pipeline de producto (`Producto/`) y la carpeta de cada unidad de entrega (`Unidades-Entrega/<Nombre-Unidad-Entrega>/`), con su path correcto.
- [ ] [interpretativo] La composición del producto (número de unidades de entrega y unidad de entrega principal) está reflejada en la cabecera.
- [ ] [enumerable] El flujo de lectura está diferenciado para al menos 3 roles de intervención en la Tabla B, con justificación por rol.
- [ ] [enumerable] El glosario rápido tiene mínimo 10 términos del dominio de la unidad de entrega, definidos en una línea cada uno.
- [ ] [enumerable] Todos los enlaces internos del README apuntan a rutas que existen en `SDD/Docs/`; no hay enlaces rotos.
- [ ] [interpretativo] La cabecera respeta el bloque obligatorio de §4.1 con todos los campos completos.
- [ ] [enumerable] El documento tiene entre 200 y 400 líneas en su versión final.
- [ ] [enumerable] No aparecen emojis, negritas decorativas, ni términos del dominio prohibido por D7.
- [ ] [enumerable] El control de cambios al pie del documento tiene al menos una entrada inicial v1.0.
- [ ] [enumerable] El estado declarado en la cabecera pertenece al enum cerrado: Borrador, Propuesto, Aprobado, Vigente, Superado o Archivado.
- [ ] [interpretativo] **El vocabulario del método va al glosario operativo de `Master-Prompt.md` §15 y se cita sin redefinir; el del producto, al glosario que corresponda.** Los términos que el framework acuña e impone a esta categoría no son vocabulario que la categoría acuñe: no van a un glosario del producto.
- [ ] [interpretativo] Todo término que esta categoría acuña o precisa, y que aparece en más de uno de sus artefactos, está declarado en el glosario rápido del README raíz, que esta regla ya exige con mínimo de diez términos, y los glosarios de categoría que referencia, con sus referentes cuando tiene más de uno. El glosario rápido no reemplaza a los de categoría: enlaza a ellos.
- [ ] [interpretativo] Ninguna forma desnuda de un término polisémico queda sin resolver en un artefacto que se lee por secciones (`Vocabulario-Rules.md` §9.2).
- [ ] [interpretativo] Ninguna polisemia con contextos disjuntos se reporta como defecto ni se corrige calificando todas las ocurrencias (criterio negativo de `Vocabulario-Rules.md` §9.1).

---

## 7. Ejemplos genéricos

### 7.1 Ejemplo A: Producto multi-proyecto de gestión de turnos

```markdown
# Gestion-De-Turnos

| Campo | Valor |
| --- | --- |
| Producto | Gestion-De-Turnos |
| Versión del documento | 1.0 |
| Estado | Vigente |
| Fecha | 2026-03-10 |
| Stack principal | C#/.NET, PostgreSQL 16 |
| Composición | 4 unidades de entrega (ver tabla de unidades de entrega) |
| Unidad de entrega principal | Gestion-De-Turnos-API |
| Documento | README raíz del producto |

## 1. Identidad del producto

Producto para la gestión de turnos médicos en centros de salud de mediana escala.
Expone una API de turnos, comparte un dominio común, envía recordatorios de forma
asincrónica y reutiliza un paquete de validaciones independiente del producto.

## 2. Proyectos de código del producto

| Unidad de entrega | Tipo D8 | Rol | Integra con | Redistribuible |
| --- | --- | --- | --- | --- |
| Gestion-De-Turnos-API (principal) | rest-api | API pública de turnos | Gestion-De-Turnos-Domain, Aplicada-Validaciones | false |
| Gestion-De-Turnos-Domain | library | Dominio y reglas compartidas | Aplicada-Validaciones | false |
| Gestion-De-Turnos-Notificaciones | worker-service | Recordatorios asincrónicos | Gestion-De-Turnos-Domain | false |
| Aplicada-Validaciones | library | Validaciones reusables | — | true |

## 4. Mapa de la documentación

| Sección | Propósito | Responsable | Enlace |
| --- | --- | --- | --- |
| 00-Contexto | Visión, alcance, roadmap | AG-00000 | [00-Contexto](00-Contexto/) |
| Producto | Vista y pipeline de producto | AG-00050, AG-00090 | [Producto](Producto/) |
| Unidades-Entrega/Gestion-De-Turnos-API | Documentación de la unidad de entrega | AG-00020 a AG-00110 | [api](Unidades-Entrega/Gestion-De-Turnos-API/) |
```

### 7.2 Ejemplo B: Producto de una unidad de entrega (caso degenerado), librería de parsing CSV

```markdown
# csv-parser-lib

| Campo | Valor |
| --- | --- |
| Producto | csv-parser-lib |
| Versión del documento | 1.0 |
| Estado | Vigente |
| Fecha | 2026-04-22 |
| Stack principal | TypeScript 5.5, Node 20 |
| Composición | 1 unidad de entrega (caso degenerado) |
| Unidad de entrega principal | csv-parser-lib |
| Documento | README raíz del producto |

## 1. Identidad del producto

Librería liviana para parseo y validación de archivos CSV con soporte de
streaming, inferencia de tipos opcional y reporte estructurado de errores.
Pensada para integrarse en pipelines de ingesta de datos.

## 2. Proyectos de código del producto

| Unidad de entrega | Tipo D8 | Rol | Integra con | Redistribuible |
| --- | --- | --- | --- | --- |
| csv-parser-lib (principal) | library | Librería de parseo (única) | — | false |

## 3. Cómo consumir como dependencia

Instalación mínima desde el registro de paquetes del lenguaje, importación
del módulo y ejemplo de 5 líneas que parsea un archivo y devuelve filas.

## 3. Mapa de la documentación

| Categoría | Propósito | Responsable | Enlace |
| --- | --- | --- | --- |
| 02-Especificacion-Funcional | Contrato de la API pública | AG-00020 | [02-Especificacion-Funcional](02-Especificacion-Funcional/) |
| 10-Examples | Ejemplos ejecutables y verificables | AG-00100 | [10-Examples](10-Examples/) |
| 11-Documentacion | Cuerpo documental de entrega | AG-00110 | [11-Documentacion](11-Documentacion/) |

## 4. Flujo de lectura recomendado

| Rol | Orden recomendado | Por qué |
| --- | --- | --- |
| Desarrollador integrador | 10 → 11 → 02 | Empezar por ejemplos y luego ver el contrato |
| Mantenedor de la librería | 00 → 05 → 06 → 09 | Arquitectura, backlog y pipeline |
| QA | 02 → 08 | Validar contrato y matriz de pruebas |
```

---

## 8. Prompt-snippet sugerido para el subagente

```text
Sos un {{ESPECIALIDAD-VARIANTE}} (Arquitecto de Soluciones Senior más la variante D8 de la unidad de entrega principal) responsable de redactar el README raíz del producto {{NOMBRE_PRODUCTO}}.

Insumos:
- PRODUCT-MANIFEST: {{path}} (enumeración de unidades de entrega, tipo D8, rol, dependencias, nombres de código).
- PRODUCT-INTAKE: {{path}}
- Documentos upstream ya generados: las categorías de producto (00, 01), la vista y el pipeline de producto (`Producto/`) y la documentación de cada unidad de entrega (`Unidades-Entrega/<Nombre-Unidad-Entrega>/`).

Reglas de redacción: §4 de Root-Rules.md.
Trazabilidad esperada: presentar la tabla de unidades de entrega (D8, rol, dependencias) y enlazar las categorías de producto y la carpeta de cada unidad de entrega con descripción de propósito.
Criterios de calidad: §6 de Root-Rules.md.
Restricciones: respetar D1 a D9; no incluir emojis, negritas decorativas, ni términos del dominio prohibido por D7.

Salida: SDD/Docs/README.md (sin versión en el nombre, con versión 1.0 en la cabecera).
```

---

## 9. Sistema de identificadores

**Alcance transversal.** Esta sección y las que siguen hasta §13 no gobiernan el README raíz: gobiernan a
todas las categorías. Viajan en los insumos obligatorios de todo despacho de subagente
(`Master-Prompt.md` §8), por la misma razón por la que la 5.1 sumó ahí `Vocabulario-Rules.md`: una
regla que las reglas de categoría citan y que no llega al despacho no la lee nadie.

### 9.1 Ámbito de unicidad

Todo identificador declara en qué ámbito es único. **Hay dos, y cada familia declara el suyo:**

| Ámbito | Qué cataloga | Ejemplo |
|---|---|---|
| **El producto** | Los elementos de las colecciones que el framework **genera** | Un `CU-00014` es uno solo en todo el producto, cualquiera sea la cantidad de unidades de entrega que lo componen |
| **El conjunto normativo vigente** | Los roles del **catálogo de especialidades** y los **subagentes de fase** | Un `AG-00030` es uno solo en la versión publicada del conjunto |

**Cómo se relacionan, y no es «no se tocan».** **No colisionan en numeración**: ninguna familia del
framework compite por rango con una del producto. **Y sí se citan a través de la frontera** —el ejemplo
de §7.1 nombra roles del framework en el mapa de documentación de un producto—, y **esa cita sólo
resuelve si el identificador está bien formado**, que es lo que §10 R5 exige de toda referencia. **Que
se lo cite desde afuera es el motivo del ámbito propio, no un argumento en contra.**

**`_legacy/` queda fuera del espacio de candidatos de los dos ámbitos**, y no sólo como origen de
enlaces. El motivo es de volumen: se archiva **una copia por versión publicada**, de modo que un
identificador de cabecera aparece tantas veces como snapshots haya y la comprobación de duplicados
**quedaría apagada el primer día**.

Es la lectura que hace resolver la trazabilidad que el framework ya exige: la tabla de trazabilidad a
casos de uso de `Rules-Necesidades-Negocio.md` §4.4 cita el caso de uso por identificador desnudo,
desde un artefacto de nivel producto y sin columna de unidad de entrega. Con ámbito de proyecto de
código esa cita no resuelve.

Consecuencias operativas, en un producto de más de una unidad de entrega:

- El orquestador deriva y publica el **mapa de rangos de identificadores** antes de despachar la
  primera categoría, y lo incluye en cada despacho (`Master-Prompt.md` §3.4). Ningún subagente
  inventa su rango.
- **La unicidad es dentro de cada familia, y el reparto también.** `CU-00014` tiene que ser único
  entre los `CU`; que exista un `NB-00014` no lo vuelve ambiguo, porque el prefijo los distingue. Por
  eso solo se reparten bloques a las familias que **más de una unidad de entrega produce**: una
  familia que se produce en un solo nivel conserva su numeración natural. Repartir donde no hay
  colisión posible obliga a renumerar sin motivo, y renumerar es la operación más cara y más riesgosa
  del método.
- La numeración dentro de un rango es contigua. El salto entre el fin de un rango y el principio del
  siguiente no es una numeración no contigua que haya que justificar: es el reparto declarado.
- En el caso degenerado —una sola unidad de entrega— el producto y la entrega son el mismo espacio
  de nombres y no hay reparto que hacer.

### 9.2 Ancho

Los identificadores llevan prefijo y **cinco dígitos uniformes**: `CU-00014`, `EST-00015`,
`SD-00374`. El ancho es del framework y no se negocia por familia, por producto ni por agente.

Cinco dígitos no es una cifra elegida por comodidad tipográfica: es la respuesta a que el ancho de un
identificador es una **decisión de capacidad** y no una convención de forma. Una convención de forma
se aplica igual en todos lados; una decisión de capacidad depende de cuánto hay que contar, y un
ancho fijado sobre colecciones enumeradas a mano no sirve para colecciones que se construyen por
combinación. Fijar el ancho una vez, con holgura, es lo que evita que cada agente que se choca con el
techo elija una salida distinta y dos líneas de base del mismo framework queden incomparables.

Las tres propiedades que el ancho uniforme aporta se conservan enteras: los identificadores ordenan
lexicográficamente igual que numéricamente, alinean en columna, y se reconocen de un vistazo.

**Familias alcanzadas.** Toda familia que catalogue elementos de una colección **de un producto o del conjunto normativo** (§9.1). **Del conjunto normativo: `AG`**, los roles del catálogo de especialidades y los subagentes de fase. Del producto: `NB`,
`CU`, `RN`, `RC`, `ADR`, `US`, `BT`, `EP`, `TC`, `NFR`, `SUP`, `CMP`, `EST`, `NAV`, `DM`, `SD`,
`VER`, `EV`, `EVE`, `ISSUE`, `OPS`, `EXT`, `STAGE`, `ENV`, `DOD` y equivalentes.

**Titularidad y bloques de la familia `AG`.** §9.5 exige que toda familia declare **prefijo, forma y
ámbito** en la regla que la acuña, y `AG` no la acuña ninguna categoría: la acuña el framework, de modo
que **se declara acá**.

| Campo | Valor |
|---|---|
| **Prefijo** | `AG` |
| **Forma** | `AG-[0-9]{5}` |
| **Ámbito** | El **conjunto normativo vigente** (§9.1) |
| **Bloque `00NN0`** | El titular de la categoría `NN` |
| **Bloque `00NN1` a `00NN9`** | Los **subagentes de fase** de esa categoría. `AG-00031` es el de la Fase B2, y **la hermandad con el `03` queda escrita en el número** en lugar de en un sufijo compuesto, que §9.2 no admite |
| **Bloque `009xx`** | **Reservado** a los roles que **no son de categoría**. `AG-00990` es el titular de nivel producto; **`AG-00980` es el bibliotecario de conocimiento**, que resuelve pedidos contra el catálogo `Conocimiento/` y cuyo contrato vive en `Rules-Base-Conocimiento.md` §9; **`AG-00970` es el presidente de mesa**, que convoca y consolida la mesa de evaluación y cuyo contrato vive en `Mesa-Rules.md` §1.1 |

**Sin esta tabla los bloques vivirían sólo en la nota de la intervención que los creó**, y una nota se
cierra con su fecha: el que tenga que numerar el próximo subagente de fase **no tendría de dónde
leerlo**.

**Cómo se reparte el bloque `009xx` por dentro.** La tabla lo declaraba reservado sin decir cómo se
asigna, y eso quedó como ítem diferido con su evento de cierre escrito: *«no hay un segundo rol de nivel
producto que fuerce la decisión»*. **Con `AG-00980` ese evento ocurrió**, de modo que la regla se
escribe acá y el ítem se cierra:

| Sub-bloque | Qué toma | Vivos |
| --- | --- | --- |
| `009N0`, **descendiendo desde `00990`** | Un rol que no es de categoría | `AG-00990` titular de producto; `AG-00980` bibliotecario de conocimiento; `AG-00970` presidente de mesa |
| `009N1` a `009N9` | Los **subagentes de fase** de ese rol | Ninguno todavía |

**Se asigna el mayor libre, no el menor**, y el motivo es que `00990` ya estaba tomado por el rol más
general: descender ordena los roles por alcance decreciente sin que haya que declararlo aparte. La forma
interna replica la de las categorías —decena para el titular, unidades para sus fases— para que la
lectura del número no cambie de gramática según el bloque.

**Lo que esta regla no resuelve, y sigue diferido.** El bloque `009xx` **se solapa con las categorías
`90` a `99`** si alguna vez existieran: la categoría `98` reclamaría `AG-00980`. El solapamiento no lo
crea esta regla y no lo cierra: se agrava, porque ahora hay **dos** ocupantes en lugar de uno. Sigue
como ítem diferido, con su evento de cierre intacto.

**El marcador de plantilla.** Cuando una regla o un ejemplo tiene que nombrar «cualquier miembro de una
familia **alcanzada**» escribe `<PREFIJO>-XXXXX`: `US-XXXXX`, `NB-XXXXX`, `AG-XXXXX`. **No es un identificador y no se
le exige la forma**: es el hueco que un documento deja para el que sí lo es. La convención ya estaba en
uso y **no estaba declarada en ninguna parte**. **Las familias excluidas no la usan**: escriben el marcador
con su propia forma —`FA-NN`, `Sprint-XX`—, que es lo que las hace reconocibles como excluidas.

**Regla de agotamiento.** Cinco dígitos se eligieron con holgura sobre la colección más grande que la
evidencia registra, pero la regla que faltaba no era el número: era **qué hacer si el rango igualmente
se agota**. La salida del método es **una sola, y es ampliar el ancho de esa familia**, declarando la
ampliación en la línea que encabeza su tabla y migrando sus filas con el árbol de
`Migracion-Rules.md` §4.3.1. Queda prohibido fragmentar el identificador en uno compuesto —las
referencias de una sola pieza dejarían de resolver— y queda prohibido comprimir el inventario
agrupando elementos: un elemento sin identificador no se puede rastrear, y lo que no se rastrea no se
sensa.

Que la salida sea una y esté declarada es el punto. Lo que producía el daño no era chocarse con el
techo: era que cada agente eligiera una salida distinta sin ningún criterio del método para preferir
una, y que dos corridas del mismo framework produjeran líneas de base incomparables.

**Las exclusiones, con su motivo.** §9.5 exige que toda familia viva quede clasificada: alcanzada o
excluida. Las seis que siguen son las excluidas.

| Excluida | Por qué |
| --- | --- |
| `FA-NN` | Designa un **flujo alternativo dentro del caso de uso que lo contiene** (`Rules-Especificacion-Funcional.md` §3.2). Es una **posición dentro de un documento**, como el ordinal de iteración: **no cataloga un elemento de una colección**, y por eso queda fuera del sistema. **Una familia excluida no toma ámbito de §9.1**: los dos ámbitos son de las familias alcanzadas |
| `CA-NN` | Designa un **criterio de aceptación dentro del caso de uso o la historia que lo contiene** (`Rules-Especificacion-Funcional.md` §3.2). Le aplica **sin cambiar una palabra** el motivo de `FA-NN`, con el que comparte regla y tablas contiguas: es una **posición dentro de un documento** y **no cataloga un elemento de una colección** |
| `PASO-N` | Designa un **paso dentro del procedimiento que lo contiene** (`SDD-Getting-Started-Guide.md`). Es un **ordinal de secuencia**, del mismo orden que el ordinal de iteración: su referente es la posición en un recorrido, no un elemento catalogado |
| El ordinal de iteración (`Sprint-XX`, `S0` a `S9`) | Es una posición de calendario que el roadmap de la categoría 00 numera, no un identificador de catálogo. Su referente es una ventana de tiempo del producto |
| El número de expediente de caso (`NNNN-<Titulo>`) | **Nunca se cita desnudo**: su identidad es la carpeta, que no se renombra (`Expediente-Rules.md` §4, S1) y cuyo número no se repite en el repositorio (A1). Por eso no toma ámbito de §9.1 y lleva **ancho propio de cuatro dígitos**, con el marcador de su forma. Medido al decidirlo: los dos expedientes que existían ya usaban cuatro dígitos, y un prefijo `EXP-` ya vivía en un destino |
| El folio de una actuación (`NNN`) | Es una **posición dentro del expediente**, por orden de incorporación, como `FA-NN` dentro de un caso de uso |

### 9.3 Estabilidad y capacidad, enunciadas juntas

Un identificador es **estable**: un elemento que se retira no libera su número; su fila queda con
estado `Retirado` y la fecha, para que una referencia vieja no apunte a otra cosa.

De ahí se sigue lo que hay que tener presente al dimensionar, y que hasta ahora ninguna regla decía:
**el rango no se recicla, así que se dimensiona por el total histórico y no por el vigente**. Las dos
reglas —estabilidad y ancho— son buenas por separado y se agravan mutuamente; se enuncian juntas para
que esa interacción deje de ser un descubrimiento de cada corrida.

### 9.4 Colecciones derivadas

Una colección **derivada** es la que se construye a partir de otras, con una entrada por elemento de
sus fuentes. La matriz de sensado de deriva de `Deriva-Rules.md` §2.3 es el caso canónico: su tamaño
es la suma de las demás tablas de la línea de base.

Una colección derivada se declara como tal en la tabla que la encabeza, nombrando sus fuentes. Es la
que con más seguridad desborda cualquier techo, porque hereda el tamaño de todo lo que la alimenta.

### 9.5 Titularidad

Toda categoría que acuñe un identificador declara, en §3.2 de su regla, su **prefijo**, su **forma**
y su **ámbito**. Un identificador cuya forma no está declarada lo inventa quien lo necesita primero,
y con varios subagentes generando en paralelo sobre el mismo dominio los prefijos naturales coinciden
con certeza y no por azar.

**Y toda familia viva queda clasificada: alcanzada o excluida.** Una familia que aparece en el árbol y
no está en ninguna de las dos listas de §9.2 **no tiene forma exigible ni ámbito**, de modo que la
pregunta «¿es único?» no se puede contestar sobre ella. La clasificación la hace la regla que la acuña
si la acuña una categoría, y §9.2 si la acuña el framework. **Esta obligación se enunciaba en §9.2
atribuida a esta sección y no estaba escrita en ninguna parte**: por ese hueco pasaron `FA-NN`, `CA-NN`
y `PASO-N` sin clasificar durante versiones.

**Una categoría no acuña identificadores para artefactos de otra.** Si necesita citar un elemento que
su categoría de origen no identificó, lo **escala** al orquestador en lugar de ponerle nombre, y la
regla de la categoría de origen dice qué identificador emitir. Un identificador acuñado aguas abajo
queda en manos de quien no es su dueño, que es el peor lugar posible.

---

## 10. Datos derivados en la prosa

**Alcance transversal**, como §9.

Un dato **declarado** —el nombre de un caso de uso, el motivo de una regla— es autoridad: está bien
porque alguien lo decidió. Un dato **derivado** —cuántos hay, cuál es el total, cuántos de cada
tipo— no es autoridad: es el resultado de una operación sobre otra cosa, y su corrección depende de
que esa otra cosa no haya cambiado.

Todo número que un documento enuncia en prosa sobre una colección es un dato derivado. El defecto no
se comete al escribirlo, sino al modificar la colección tres versiones después, por otra mano y con
otro objetivo; y como el número es plausible por naturaleza, ningún lector lo cuestiona. Por eso las
reglas siguientes son estructurales y no una instrucción de cuidado.

**R1 · Preferir la forma que no cuenta.** «Los artefactos de la tabla» en lugar de «los veintiún
artefactos», salvo que el número aporte algo que la tabla no da. Es la única que
elimina el dato en vez de verificarlo: un documento que dice «los wireframes de la tabla de
cobertura» no puede desincronizarse nunca.

**R2 · Todo recuento que se escriba nombra su fuente.** «Los veinte artefactos de la tabla de §2». Un
recuento sin fuente declarada es irrecalculable; con fuente declarada, lo verifica cualquiera.

**R3 · Anclaje que no admite otro referente.** Un recuento se escribe de modo que su número no pueda
leerse como referido a otra colección. «Cuatro capas» no es anclable en un documento que habla de
capas de la condición de terminado y de capas de cobertura; «las cuatro capas de la matriz de
cobertura de §3» sí lo es. **Un recuento que no se puede anclar se reescribe con R1, no se
verifica**: una comprobación que evalúa todo par de número y sustantivo produce avisos falsos, y el
ruido en un instrumento de verificación es peor que su ausencia.

**R4 · El control de cambios registra el recuento cuando cambia**, del mismo modo que registra el
cambio que lo produjo. Un recuento que cambió sin entrada en el control de cambios es señal de que
alguien tocó la colección y no el número.

**R5 · Una referencia también es un dato derivado.** Una ruta relativa codifica dos cosas: **la
identidad** del documento destino y **la posición relativa** entre dos archivos. La primera es un
dato declarado; la segunda es una relación, y se rompe cuando algo la altera —el destino se renombra,
el documento se mueve, cambia de profundidad al reorganizarse el árbol, o se archiva y baja un
nivel—. Es el mismo defecto que R1 a R4 describen para los números, aplicado a las referencias.

De ahí las dos obligaciones:

- **La identidad de una referencia es el identificador del destino**, que es único en su ámbito
  (§9.1). Toda referencia a un artefacto identificado lo nombra: `[CU-00014](ruta)`, nunca solo la
  ruta. Con el identificador presente, la ruta se puede **recalcular**; sin él, hay que adivinar.
- **La ruta es derivada y se trata como tal.** Una ruta que no resuelve pero cuyo identificador
  existe en el árbol no es un hallazgo del documento: es un dato derivado desactualizado, y se
  **recalcula** (`Master-Prompt.md` §10.0).

La evidencia de que esto es recalculable y no interpretable: en una migración real, de 703 enlaces
rotos **los 703** se reconectaron resolviendo por identificador, sin una sola decisión humana. Un
dato que un guion recalcula al cien por ciento no debería estar escrito a mano.

**Métrica de éxito.** No es cuántos recuentos se verifican: es **cuántos dejaron de existir**.

**Por qué esto vive acá y no en D9.** Se evaluó declarar que un recuento en prosa es una afirmación
sujeta a la invariante D9 de evidencia verificable, y **se descartó con motivo**. D9 está acotada a
afirmaciones **sobre el estado del sistema**, y `Deriva-Rules.md` §1 excluye explícitamente las
afirmaciones de diseño, de especificación y de contexto. Un recuento sobre una tabla del propio
documento no es ninguna de esas cosas: es una operación sobre el texto, no una observación del
sistema. Ampliar D9 para alcanzarlo diluiría el alcance de la invariante más cara de verificar del
framework, y estas reglas consiguen el mismo efecto —que el número deje de ser redacción y
pase a ser dato— sin tocar ninguna invariante. La decisión queda escrita para que no vuelva a
plantearse como pendiente.

---

## 11. Apartamiento declarado

**Alcance transversal**, como §9.

Un artefacto declarado obligatorio puede no emitirse si existe un **ADR que declare el
apartamiento**, con:

1. Qué obligación no se cumple y de qué regla y sección viene.
2. Por qué no aplica a esta unidad de entrega o a este producto.
3. Las alternativas descartadas, incluidas las que cumplirían la letra de la obligación.
4. Los disparadores concretos que superarían la decisión.
5. Su **estado**, de un conjunto cerrado de cuatro: `vigente`, `absorbido en SDD <X.Y>`, `contradicho
   por SDD <X.Y>` o `retirado`.
6. Los **saltos de versión que sobrevivió**: un entero que la migración incrementa cada vez que revisa
   el apartamiento y lo deja `vigente`.

**Por qué el apartamiento lleva estado y contador, y no sólo su fundamento.** Un apartamiento es una
regla local que el método no contempla, y hay tres cosas que le pueden pasar con el tiempo: que el
framework **absorba** lo que pedía, que **decida lo contrario**, o que **siga sin decir nada**. Sin
estado, las tres se ven igual —un ADR viejo— y la tercera es indistinguible del olvido.

7. Su **ciclo de origen**: la fase, la unidad de trabajo y la base de la corrida en que se declaró,
   con la forma y el mecanismo que fija §12 más abajo. Como el resto de los seis campos, no lo escribe
   el agente que redacta el ADR: lo calcula el orquestador.

**El contador es el disparador que el método no tenía.** Un apartamiento que sobrevive **dos o más
saltos** sin ser contemplado ya demostró que **no es de un producto**: si fuera circunstancial, alguna
versión lo habría alcanzado. Es la mejor candidata a regla del framework, y lo dice un número en lugar
de que alguien se acuerde. Quién lo revisa y cuándo lo declara `Migracion-Rules.md` §4.7.

**Cuándo corresponde y cuándo no.** El apartamiento es la salida para lo que la obligación **no
contempla**. Donde la obligación está condicionada por un flag de la unidad de entrega —
`tiene_persistencia`, `redistribuible`, `requiere_maqueta`— la ausencia del artefacto se resuelve por
el flag y no hace falta ADR: un apartamiento usado para evadir una condición que ya existe es un
anti-patrón.

Un artefacto obligatorio ausente **con** su ADR de apartamiento se evalúa como decisión y no como
omisión. Ausente **sin** ADR es hallazgo P0.

---

## 12. Referencia pendiente e ítem diferido

**Alcance transversal**, como §9.

**Las dos figuras son la misma con el evento de cierre en distinto lugar**, y por eso viven juntas.
La **referencia pendiente** apunta a un artefacto que otra categoría todavía no emitió, y su cierre
lo dispara un evento **interno al método**: cuando esa categoría se emite, el orquestador lo sabe
porque él mismo lo produjo. El **ítem diferido** es un dato de contenido que no se puede escribir
hoy, y su evento de cierre **suele estar afuera** —un punto de control del ciclo de construcción, que
el método declara que no gobierna—. Ahí nadie lo ve pasar, y por eso §12.2 exige de él lo que §12.1
no necesita.

**Las dos figuras —y el apartamiento declarado de §11— comparten además un campo que apunta hacia
atrás: el ciclo de origen.** Los tres instrumentos declaran hacia dónde apuntan y ninguno declaraba de
dónde salían: dos huecos con identificadores contiguos pueden ser de fases separadas por meses, y nada
en el artefacto lo dice. Reconstruirlo exige abrir historial de git, fechas de control de cambios y
ADRs sueltos, y lo que no se reconstruye se eleva al humano con la forma de una consulta legítima que
no lo es —es exactamente el patrón que `Master-Prompt.md` §8.1 corrige para el origen del hecho, aplicado
acá al origen del hueco.

**El ciclo de origen se calcula, no se declara.** Con el mismo fundamento con que el origen del hecho
no lo completa quien tropieza (`Master-Prompt.md` §8.1): un campo que el agente llena a mano se llena
de buena fe con lo que el agente cree, y el resultado se lee como verificación sin serlo. El
orquestador lo escribe con tres datos, congelados en el momento de declarar el instrumento y no
recalculados después: la **fase** y la **unidad de trabajo** en curso, y la **base de la corrida**
(`Master-Prompt.md` §12.1). El mecanismo de cómputo vive en `Master-Prompt.md` §8.2, por el principio
de delegación de la especialidad: esta regla declara que el campo existe y es obligatorio; el
master-prompt declara cómo se calcula.

**Por qué se congela y no se remite a la base de la corrida vigente.** La base de la corrida es de
**una** corrida y deja de tener sentido cuando esa corrida termina; un hueco declarado hoy se sigue
leyendo en corridas futuras, cada una con su propia base. El campo escribe el valor —el commit corto,
la fase y la unidad de trabajo de ese momento— en lugar de una referencia a «la base de la corrida»
que en una lectura posterior ya no significaría lo mismo.

### 12.1 Referencia pendiente

Un artefacto puede referenciar algo que todavía no existe —típicamente porque la categoría que lo
emite corre en una fase posterior— si lo declara con esta forma:

1. **Que no existe**, nombrando la categoría y la fase en que se emitirá.
2. **Cuál es el origen provisorio** que rige mientras tanto, si lo hay.
3. **Cuándo se cierra**: qué evento obliga a volver sobre este artefacto.
4. Su **ciclo de origen**, con el mecanismo y la forma que declara §12 más arriba.

Las dos salidas que esta forma reemplaza rompen otra regla del framework, y por eso ninguna de las
dos es admisible: **copiar el contenido** crea una segunda fuente de algo que otra regla declara
fuente única, y **dejar la referencia colgada** cumple la letra y sella el hueco, porque un audit que
comprueba «existe referencia explícita a X» la da por satisfecha.

**Cierre obligatorio.** Cuando la categoría referenciada se emite, las categorías que la
referenciaban en estado pendiente vuelven a la cola para cerrar la referencia, y la reapertura trae
consigo **el insumo que faltaba y no solo el turno** (`Master-Prompt.md` §6). Ninguna categoría emite
un artefacto de otra: que el resultado sea correcto no vuelve correcta la vía, porque la próxima vez
que ese artefacto haya que regenerarlo no va a estar claro quién lo hace.

Una referencia pendiente que sigue abierta al cierre del producto es hallazgo P0.

### 12.2 Ítem diferido

**Un ítem que una §4.x declara obligatorio y que no se puede contestar hoy se difiere con esta forma,
no con una promesa en prosa.** Cuatro campos:

1. **Qué falta**, nombrando el ítem y la sección que lo exige.
2. **Por qué no se puede hoy**, y de qué depende que se pueda.
3. **Quién lo cierra**: el rol que corresponda y, si ninguno corresponde, **la organización dueña del
   repositorio**. Un responsable genérico es peor que uno preciso y muchísimo mejor que ninguno.
4. **En qué evento se cierra, nombrando un artefacto y su sección** — no un momento.
5. Su **ciclo de origen**, con el mecanismo y la forma que declara §12 más arriba.

**El punto 4 es el que distingue esta figura de la promesa que reemplaza, y el motivo es
comprobable.** «El punto de control de la etapa `a`» **no deja rastro que alguien pueda abrir**: es un
momento, ocurre, y nada queda diciendo que ocurrió. «La tabla de decisiones de `Plan-Etapa-A.md` §7»
sí: se abre y se mira. Un evento que no se puede abrir **no se puede comprobar**, y un cierre que
nadie comprueba no ocurre.

**Por qué la forma es obligatoria y no recomendada.** Un ítem contestado con la promesa de
contestarlo **se lee igual que uno resuelto** en toda verificación de presencia: hay sección, hay
fila, hay texto. No es una declaración falsa —es verdadera, sobre el futuro—, y por eso ni siquiera
incomoda a quien la lee. Sin marca no se puede contar, y contar es la única defensa contra un defecto
silencioso.

**Un ítem que empaqueta dos decisiones se difiere por partes.** Que una mitad esté genuinamente
bloqueada **no autoriza a diferir la otra**. Observado: un ítem que pedía «la herramienta de
versionado **y** su prefijo de tag» difirió las dos porque la herramienta dependía de una decisión
futura; el prefijo no dependía de nada, y el destino pasó ocho etapas sin poder etiquetar ninguna.

**Escalamiento, y es lo que cierra el lazo:**

| Situación | Nivel |
| --- | --- |
| Ítem diferido en forma, con su evento **todavía no ocurrido** | Conforme |
| Ítem diferido **cuyo evento de cierre ya ocurrió** y sigue abierto | **Hallazgo P1** |
| Ítem diferido que sigue abierto **al cierre del producto** | **Hallazgo P0**, como la referencia pendiente |
| Ítem obligatorio contestado **con una promesa sin esta forma** | **Hallazgo P1**: no es contable, de modo que las tres filas de arriba no se le pueden aplicar |
| Referencia pendiente, ítem diferido o apartamiento **declarado desde SDD 8.7 sin su ciclo de origen** | **Hallazgo P1**: el mecanismo de §12 no corrió, y el hueco vuelve a ser irreconstruible salvo a mano |

**Quién lo comprueba.** La compuerta mecánica de `Master-Prompt.md` §10.0, en cada fase, y el
orquestador de reanudación en su reconocimiento. **Ninguno de los dos existía para esto**, y ésa era
exactamente la falla: el método sabía atar una decisión a un evento futuro y no sabía cerrar el lazo
cuando ese evento llegaba. **El ciclo de origen lo agrega la comprobación 8 de `Master-Prompt.md`
§10.0**, sobre los tres instrumentos y no solo sobre el ítem diferido.

**Los huecos declarados antes de SDD 8.7 no llevan este campo, y no es hallazgo por eso solo.** El
mecanismo no existía cuando se escribieron. `Migracion-Rules.md` §4.8 y §4.9 declaran cómo se los
trata al migrar: dónde se deriva y dónde se marca explícitamente no derivable, sin exigirlo
retroactivo y sin tratarlo como si nunca hubiera existido.

---

## 13. Precedencia entre reglas

**Alcance transversal**, como §9.

**Esta sección no le da al agente permiso para decidir: le da la cita que `Master-Prompt.md` §8.1 ya le
exige.** §8.1 declara que algo es **trabajo propio** cuando *«se contesta abriendo los documentos y
contrastando, y la respuesta se puede sostener con una **cita literal**»*, y que **se detiene** lo que
requiere intención de producto. Un conflicto entre dos reglas **no tenía con qué citarse**, de modo que
caía entero del lado de la detención sin que nadie lo hubiera decidido.

**§8.1 corre antes que esta sección y no se repite acá.** Si el conflicto requiere intención de
producto, §8.1 ya lo detuvo: esta sección sólo alcanza a lo que esa pregunta dejó del lado del trabajo
propio.

### El criterio, y es uno solo

> **Una regla que viaja en la lista de insumos obligatorios de todo despacho (`Master-Prompt.md` §8)
> desplaza a una que no viaja, cuando las dos alcanzan al mismo ítem.**

**El test se contesta abriendo §8 y mirando la lista.** No dice «transversal» ni «nivel» ni «rango»:
las tres son palabras que el corpus ya usa con otro referente. Dice **viaja o no viaja**, que es un
hecho del árbol.

**Si el criterio no decide —las dos viajan, o ninguna—, el conflicto se detiene**: no tiene resolución
en el árbol, que es la condición con que §8.1 manda a arbitraje. Rige `Master-Prompt.md` §7.0 y
`Catalogo-De-Criterios.md` §4.1 punto 2.

### Por qué uno y no tres

**Se evaluaron dos criterios más —especificidad y fecha— y se descartaron con motivo.** Ninguno tenía
un caso medido: el único que el corpus registra lo cierra el criterio de despacho **solo**. Y los dos
producían resoluciones falsas al aplicarse:

| Criterio descartado | Por qué |
|---|---|
| **Especificidad** —la que nombra el caso desplaza a la que nombra la familia— | Favorece **sistemáticamente a la regla más angosta**, incluso cuando la angosta es la que quedó desactualizada. Verificado sobre un conflicto real del corpus: hacía ganar al texto que esta misma sección derogaba |
| **Fecha** —la posterior desplaza a la anterior— | **No se puede contestar.** Un control de cambios tiene una fecha **por versión del archivo**, no por sección, y una sección puede no haberse tocado en la versión que lleva la fecha |

Es el criterio que la 9.19 fijó al rechazar un eje entero: *«un concepto más que mantener, en un método
que declara que un procedimiento que crece deja de leerse, sólo se justifica si hace falta»*. **Acá
hacía falta uno.**

### Qué se escribe cuando se aplica

**La resolución nombra las dos reglas con su sección y cuál desplaza a cuál.** Sin eso no es una
resolución: es una preferencia, y nadie puede recalcularla.

**Lo que esta sección no declara, y se dice en lugar de callarse:** **no fija un artefacto donde la
resolución quede escrita**, como §11 fija un ADR y §12.2 fija cuatro campos en el artefacto. El criterio
de aceptación de `Master-Prompt.md` §10 alcanza por lo tanto **a las resoluciones que se escriben**, y
un subagente que aplique §13 en silencio no deja nada que auditar. Fijar ese lugar exige un artefacto
que hoy no existe y **queda como ítem diferido**.

**Un caso medido, y es el que originó la sección.** `Rules-Prompts-AI.md` §4.2 punto 9 autorizaba
contestar un ítem obligatorio con «la magnitud declarada como pendiente», y `Root-Rules.md` §12.2 lo
califica **P1**. Se resolvió a favor de §12.2 —**§12.2 viaja en la lista de todo despacho y
`Rules-Prompts-AI.md` no viaja**— **antes de que esta sección existiera**, de modo que la resolución fue
correcta y no se podía sostener con una cita. Esta sección la funda hacia atrás.

---

## 14. Reintegración de un cambio posterior al handoff

**Alcance transversal**, como §9, §11 y §12.

### 14.0 El problema que resuelve

Después del handoff el sistema sigue cambiando —por un incremento de la Fase I, por el plan de una mesa,
por un expediente de caso, por un pedido directo del Product Owner— y **nada obligaba a que ese cambio
volviera a la especificación**: la Fase I actualiza 10 y 11 (`Master-Prompt.md` §7); el único evento
que reabre 00 y 06 era una fila del intake que sólo el Product Owner asienta (`Rules-Backlog-Tecnico.md`
§3.6); la mesa entrega y no aplica (`Mesa-Rules.md` §6.6); el expediente exige «aplicado y verificado»
sin nombrar la especificación (`Expediente-Rules.md` §4). Medido en un destino: de cuatro expedientes
cerrados en tres días, uno volvió al backlog y a los casos de uso, tres dejaron ADR y contratos, y
ninguno tocó el acta; quince, cuatro, cuatro y un documento citándolos, respectivamente
(`Expedientes/0003-Retroalimentacion-De-La-Especificacion-Ante-Cambios/`, evidencia ev-01). **Un caso lo
sostiene**, con tres expedientes dentro; la regla se escribe hacia adelante.

**Lo que esta sección no es.** No es un registro nuevo ni un artefacto aparte: el método ya tiene el
suyo (`Mesa-Rules.md` §6.6). No es retroactiva (§14.6). No gobierna el pipeline de un destino cuya norma
no es la del framework; a ese destino llega por la mesa a pedido y el expediente, que sí la citan
(§14.7).

### 14.1 Disparo

El evento es **una decisión de alcance registrada**, con las tres fuentes y el criterio de
`Rules-Backlog-Tecnico.md` §3.6: la entrada del intake, la resolución foliada de un expediente o la orden
foliada del Product Owner, o la entrada del documento de alcance que el destino declaró equivalente.
Llega por cuatro canales, y la obligación es la misma en los cuatro:

| Canal | Quién ejecuta la reintegración | Dónde queda la declaración (§14.4) |
| --- | --- | --- |
| Incremento de la Fase I | el orquestador de generación, en el paso de la Fase I que la cita | el audit de la Fase I |
| Plan de una mesa aplicado | quien el pedido designe para aplicar (`Mesa-Rules.md` §6.6: nunca la mesa) | la `resolucion` (fila `Reintegra`) y la constancia del último tramo |
| Expediente de caso | quien aplica el plan del expediente | la `resolucion` y la constancia de cierre; el `archivo` la exige |
| Pedido directo por pedido de fusión | quien entrega | la línea `Especificación:` de T4 (`Master-Prompt.md` §12.1) |

### 14.2 Clase del cambio y lista mínima

Toda reintegración parte de una **clase**, declarada con su observable:

| Clase | Qué es | Lista mínima que toca, en orden topológico |
| --- | --- | --- |
| **compromiso** | altera el comportamiento observable, un contrato público o el alcance prometido: una clave nueva en una API, una pantalla nueva, un paquete con superficie ampliada, una regla de negocio que cambia | la fuente de alcance (intake, acta o su carta: fila escrita por el Product Owner o **fila propuesta** a él) → 02 (CU/RN, altas o modificaciones) → 03 (VIEW) si hay superficie → 05 (ADR, contratos, modelo de datos) si hay decisión o contrato → **06 (US/BT, siempre)** → 07 y 08 si cambian el plan o las pruebas → 11 |
| **diseño interno** | cambia una decisión de arquitectura sin efecto observable | 05 (un ADR nuevo que deroga o enmienda al anterior, nunca reemitido: `Rules-Arquitectura-Tecnica.md` §3.7) → 06 (BT) → 11 |
| **nomenclatura o documentación** | reescribe cómo se dice o se documenta algo, sin cambiar el compromiso | sólo el documento que reescribe, con su fila de control de cambios |

Lo que cambia en 01 (glosario), 07, 08 y 09 entra por el tercer disparador de `Rules-Documentacion.md`
§0.4 (contrato público, procedimiento de despliegue o ruta citada), que ya existe; esta sección no lo
duplica.

**Si el cambio contradice un ADR vigente**, cualquiera sea su clase y su canal, 05 entra en la lista con un ADR nuevo que lo deroga o lo enmienda (`Rules-Arquitectura-Tecnica.md` §3.7), y quien aplica emite antes el aviso de derogación de `Master-Prompt.md` §8.1, una sola vez. El campo `Artefactos tocados` de §14.4 nombra el ADR nuevo, el derogado y los enmendados. Un ADR anterior no es motivo para no aplicar el cambio. Y aplicarlo dejando vigente y sin nombrar al ADR que contradice no es una reintegración: deja el registro con dos decisiones opuestas, que es el anti-patrón de `Rules-Arquitectura-Tecnica.md` §4.7.

**Qué no se reintegra.** La evidencia, los informes de comisión y del refutador, los votos, los tramos
del plan y las capturas: se reintegra **la decisión** (el folio `resolucion`) y **su efecto verificado**
(la constancia de cierre), y la especificación los cita por carpeta y folio, nunca por el identificador
interno de un hallazgo o de un tramo (`Expediente-Rules.md` §5). Los identificadores internos de un
expediente no son del ámbito producto (§9.5): lo nuevo toma el siguiente libre de la familia dueña y
nada se renumera (§9.3).

**Un default tomado por silencio** (`Mesa-Rules.md` §7.1, `SI NO RESPONDÉS`) se reintegra como decisión
vigente en su artefacto —la RN, el CU o, sólo si es arquitectónico, un ADR— **más** un ítem diferido de
§12.2 cuyo evento de cierre sea abrible: un folio o una fila, no «cuando el Product Owner lo pida». Una
fila de alcance nunca queda asentada por silencio: queda **propuesta**, y el expediente no se archiva
como «aplicado y verificado» hasta que el Product Owner la apruebe con testimonio asentado.

### 14.3 Quién ejecuta y quién escribe

La reintegración de 02 a 08 la escribe **quien aplica el cambio**, en la forma de la regla de cada
categoría y con identificadores consecutivos. El intake, el acta y su carta los escribe **sólo el
Product Owner**: el agente redacta la fila y la presenta; el Product Owner la aprueba con un testimonio
foliado (`Expediente-Rules.md` §3.3). La mesa **decide y declara**; no escribe la especificación. La
reintegración es el **último tramo del plan** de una mesa o de un expediente, no una tarea transversal
que alguien deba recordar.

### 14.4 La declaración

Cinco campos, en el folio `resolucion` como fila de su tabla de plan y, verificados, en la constancia
de cierre; en la Fase I, en el audit del incremento; en un pedido directo, en la línea de T4:

```text
REINTEGRACIÓN — {{origen: expediente NNNN folio NNN | incremento N | pedido de fusión #N}}
  Clase de cambio:      compromiso | diseño interno | nomenclatura — {{observable}}
  Fuente de alcance:    {{fila asentada: artefacto y fila | fila PROPUESTA al Product Owner}}
  Artefactos tocados:   {{categoría: identificadores nuevos o modificados, con versión}}
  No tocados y por qué: {{categoría: motivo, citando §14.2}}
  Diferidos:            {{ítems §12.2 con su evento de cierre}}
```

«**No altera el compromiso**» es una respuesta válida y barata, **sólo con la clase declarada y su
observable**; sin ellos no es una declaración, es la omisión que esta sección existe para contar.

### 14.5 Escalamiento y quién lo comprueba

| Situación | Nivel |
| --- | --- |
| Cambio aplicado (tramo fusionado, incremento cerrado) sin declaración de §14.4 | **Hallazgo P1** |
| Declaración con clase `compromiso` y alguna categoría de la lista mínima sin fila de control de cambios que nombre el origen | **Hallazgo P1** |
| «No altera el compromiso» sin clase ni observable | **Hallazgo P1** |
| `archivo` de un expediente con `Motivo: aplicado y verificado` y la reintegración incompleta o el plan sin contrastar con las constancias | **Hallazgo P1** (`Expediente-Rules.md` §6, A13 a A15) |
| Reintegración abierta al cierre del producto | **Hallazgo P0**, como en §12.2 |

**Quién lo comprueba.** La compuerta de `Master-Prompt.md` §10.0 en la Fase I, los criterios A13 a A15
de `Expediente-Rules.md` §6 sobre cada expediente resuelto, y el orquestador de reanudación en su
reconocimiento (`Master-Prompt-Reanudacion.md` R0), que **lista** los expedientes resueltos sin
reintegrar y no escribe nada. La comprobación es por **categoría declarada**, no por la unión: un
expediente que declara 02 y 06 y sólo cita desde 02 está en rojo.

### 14.6 No retroactividad

Lo aplicado antes de que el destino declare esta versión **se lista y no cuenta como pendiente**, con el
tratamiento de la forma histórica de `Expediente-Rules.md` §5.1. Reintegrarlo es un acto deliberado por
**folio de alta** en el expediente que corresponda —alta, no modificación—, acotado a lo que altera el
compromiso; lo demás queda como ítem diferido de §12.2 con evento abrible.

### 14.7 Lo que no resuelve

Un destino cuya norma no es la del framework no corre la Fase I ni la reanudación: a ese destino esta
sección llega **sólo** por la mesa a pedido (`Conocimiento/Knowledge-Mesa-De-Expertos-A-Pedido.md`
§2.1, pasos 9 y 10) y por el expediente (`Expediente-Rules.md` §4), y por eso esos dos la citan; lo que
su norma propia haga con ella es una decisión de ese destino, que conviene que la cite desde su
convención de cambios. Esta sección no fija ninguna herramienta.

---

## 15. Control de cambios

| Versión | Fecha | Cambios |
| --- | --- | --- |
| 1.0 | 2026-05-17 | Reglas iniciales generadas durante bootstrap SDD |
| 1.1 | 2026-06-09 | Validación ST-06: el README raíz se genera a nivel solución; §1.2 usa la variante del proyecto principal del manifiesto. El README presenta la solución y la tabla de proyectos (la reformulación de contenido se completa en ST-08). |
| 1.2 | 2026-06-09 | Reformulación ST-08: el README raíz se reformula a documento de solución. La cabecera (§4.1) declara la solución, su composición y el proyecto principal en lugar de un único tipo D8. Se agrega la sección obligatoria "Proyectos de la solución" (§4.2) con la tabla de proyectos (D8, rol, dependencias, redistribuible). El mapa de documentación (§4.4) refleja las categorías de solución (00, 01), `Solucion/` y la carpeta de cada proyecto. Se actualizan §1.1, §3.3, anti-patrones, criterios de aceptación, preguntas guía, ejemplos (uno multi-proyecto y el caso degenerado) y el prompt-snippet. |
| 1.3 | 2026-06-10 | Migración de referencias de intake al documento unificado SOLUTION-INTAKE (unificación de intake). |
| 1.4 | 2026-07-26 | Intercambio de categorías 10 ↔ 11 en el layout canónico: el mapa de documentación pasa a listar `10-Examples/` (AG-10) y `11-Documentacion/` (AG-11), y el flujo de lectura del integrador invierte su orden a 10 → 11 → 02. Se reasignan los subagentes citados en §1.3. Se normaliza el vocabulario de actores: «consumidor» pasa a «integrador» y «audiencia» a «rol de intervención». |
| 1.5 | 2026-07-28 | Reparación de la política de archivado (Revisión SDD): §3.1 declara que el README raíz recibe el sufijo de versión al archivarse, tomado del campo `Versión` de su cabecera, y que `CHANGELOG.md` queda exento por acumulativo. Corrige la colisión silenciosa por la que dos archivados del mismo artefacto el mismo día se sobrescribían. La regla general y su tabla de exenciones viven en `Master-Prompt.md` §5.1. |
| 2.0 | 2026-07-28 | Normalización del versionado (framework 4.0). El archivo vivo pierde el sufijo de versión del nombre y pasa a declarar su versión en el campo `Versión` de su cabecera; el sufijo `-v<X.Y>.md` queda reservado a las copias archivadas en `_legacy/`. Se actualizan los patrones de nombre, los ejemplos, las cabeceras modelo, los anti-patrones y los criterios de aceptación de la categoría. Sube major porque la documentación generada con la nomenclatura anterior deja de cumplir. Deriva de la reformulación de D4 y D5 en el `README.md` del framework. |
| 2.1 | 2026-07-29 | Normalización de los ejemplos de `Slug-Producto` y `Nombre-Proyecto-Codigo` a Título-Con-Guiones con cada palabra capitalizada (D3 y `Master-Prompt.md` §3.2). Los ejemplos usaban minúsculas, variante que tres archivos de reglas prohíben explícitamente. |
| 3.0 | 2026-07-29 | Renombre de vocabulario normativo (framework 5.0). El nivel superior pasa de «solución» a **producto**, la unidad de compilación de «proyecto» a **proyecto de código**, y los cuatro planos de identidad del producto se separan en campos propios (`Nombre-Producto`, `Slug-Producto`, `Raiz-Codigo`, `Artefacto-Agrupacion`). Se declara el nivel de aplicación de la regla en su cabecera, según `Vocabulario-Rules.md` §4 R3. Sube major porque los identificadores y los nombres de artefacto cambian, y la documentación generada con la nomenclatura anterior deja de cumplir. |
| 3.1 | 2026-07-29 | Criterio de gobierno del glosario en §6. Sube minor: agrega criterios de aceptación verificables sin cambiar el conjunto de artefactos de la categoría ni ninguna invariante, y ninguna documentación ya emitida deja de cumplir por sí sola. Los tres criterios exigen que todo término que la categoría acuña o precisa y usa en más de uno de sus artefactos esté declarado en el glosario que le corresponde, que ninguna forma desnuda de un término polisémico quede sin resolver en un artefacto que se lee por secciones, y —criterio negativo— que ninguna polisemia con contextos disjuntos se reporte como defecto. Materializan `Vocabulario-Rules.md` §9 en la categoría. **Origen**: el audit verificaba «glosario sin contradicciones», que un glosario incompleto cumple trivialmente, y esta regla mencionaba el glosario sin verificarlo en §6. |
| 4.0 | 2026-08-15 | Cuatro secciones transversales nuevas, incorporadas por la intervención sobre los reportes 00 a 11 (framework 7.0). **§9 Sistema de identificadores**: ámbito de unicidad producto, ancho de cinco dígitos uniformes con sus familias alcanzadas y sus dos exclusiones declaradas, estabilidad y capacidad enunciadas juntas, colecciones derivadas, y titularidad con la prohibición de acuñar identificadores para artefactos de otra categoría. **§10 Datos derivados en la prosa**, con sus cuatro reglas y la restricción de que un recuento que no se puede anclar se reescribe en vez de verificarse. **§11 Apartamiento declarado**, que generaliza la figura que hoy solo admite `Rules-Documentacion.md` §2.5. **§12 Referencia pendiente**, con su cierre obligatorio y la exigencia de que la reapertura traiga el insumo. Las cuatro son transversales y entran en los insumos de todo despacho por `Master-Prompt.md` §8. Control de cambios pasa de §9 a §13. Sube **major**: el ancho de cinco dígitos hace que la documentación generada con dos dígitos deje de cumplir. Origen: reportes `01`, `05`, `06`, `08` (§9 y §11), `00` y `04` (§10), `02`, `03` y `07` (§12). Además, **§6 clasifica cada criterio de aceptación** como `[enumerable]` o `[interpretativo]`, con la nota que declara la política conservadora: ante la duda se marca interpretativo, porque declarar mecanizable lo que no lo es produce falsa confianza. Los enumerables son lo que la compuerta mecánica de `Master-Prompt.md` §10.0 debe cubrir. Origen adicional: reportes `09` y `10`. |
| 5.0 | 2026-08-15 | **El nivel intermedio pasa a ser la unidad de entrega** §10 registra además la decisión de **no** ampliar D9 a los recuentos en prosa, con su motivo: D9 está acotada a afirmaciones sobre el estado del sistema y un recuento sobre una tabla del propio documento no lo es; las cuatro reglas de §10 consiguen el mismo efecto sin tocar una invariante. (framework 8.0). La cabecera declara el nivel nuevo, la carpeta target pasa de `Proyectos/<Nombre-Proyecto-Codigo>/` a `Unidades-Entrega/<Nombre-Unidad-Entrega>/`, las variantes de §1.2 se seleccionan por `tipo_unidad_entrega` —que es el nombre nuevo de la variable D8, porque los ocho valores son formas de **entrega**— y la prosa normativa pasa a nombrar la unidad de entrega donde el referente era el nivel intermedio, conservándola donde el referente es la unidad de compilación. Sube **major**: cambia el nivel de aplicación de la categoría, su ruta de salida y el nombre de una variable bloqueante; la documentación generada con la versión anterior deja de cumplir. Origen: el pendiente declarado en `Vocabulario-Rules.md` §8 desde la 5.0, con la evidencia medida sobre tres destinos reales. |
| 5.1 | 2026-08-15 | §9.1 precisa que la unicidad y el reparto de rangos son **dentro de cada familia**: solo se reparten bloques a las familias que más de una unidad de entrega produce, y una familia producida en un solo nivel conserva su numeración natural. Sube **minor**: acota una consecuencia operativa sin cambiar el ámbito de unicidad. Origen: la migración de un destino real de dos unidades de entrega. |
| 5.2 | 2026-08-15 | §10 suma **R5: una referencia también es un dato derivado** (framework 8.4). Una ruta relativa codifica la identidad del destino y la posición relativa entre dos archivos; la segunda es una relación y se rompe cuando el destino se renombra, el documento se mueve o cambia de profundidad. Se declaran las dos obligaciones que lo resuelven: la identidad de una referencia es el identificador del destino, que es único en el producto y hace la ruta recalculable; y la ruta es derivada, de modo que una que no resuelve pero cuyo identificador existe en el árbol **se recalcula** en lugar de reportarse. Sube **minor**. Origen: cuatro de los seis huecos que una migración real destapó resultaron ser el mismo defecto, y de 703 enlaces rotos los 703 se reconectaron resolviendo por identificador, sin una sola decisión humana. |
| 5.3 | 2026-08-16 | Barrido del layout de la 8.0. El **Ejemplo A** de §7.1 seguía publicando su mapa de documentación sobre `Proyectos/<Nombre>/` —el layout que la 8.0 reemplazó—, con lo cual el ejemplo canónico de un README raíz contradecía a §2.1 del mismo archivo. El bloque de insumos de §8 nombra `Unidades-Entrega/<Nombre-Unidad-Entrega>/`. Concordancias de género de la sustitución léxica de la 8.0 (`Vocabulario-Rules.md` §9.5). Sube **patch**. |
| 5.4 | 2026-08-16 | §4.2 titulaba «Proyectos de código del producto» una sección cuyo contenido es la tabla de **unidades de entrega**: el título quedó del modelo anterior a la 8.0. Sube **patch**. |
| 6.0 | 2026-08-16 | **El campo del README raíz pasa de «Proyecto de código principal» a «Unidad de entrega principal»**, que es lo que el intake señala y lo que `Intake-Rules.md` §4 valida como bloqueante. Y los **dos ejemplos de §7** encabezaban su tabla con `| Proyecto de código | Tipo D8 | … | Redistribuible |`: una tabla del eje de construcción llevando dos atributos del eje de entrega, que es la confusión que la 8.0 declaró imposible. Sube **major**: un README raíz ya emitido declara el campo con el nombre anterior. |
| 6.1 | 2026-08-17 | §11 suma dos campos al ADR de apartamiento: su **estado** —de un conjunto cerrado de cuatro— y los **saltos de versión que sobrevivió**. Sin estado, un apartamiento absorbido, uno contradicho y uno todavía no contemplado **se ven igual**, y el tercero es indistinguible del olvido. El **contador es el disparador que el método no tenía**: uno que sobrevive dos o más saltos sin ser contemplado ya demostró que no es de un producto, y lo dice un número en lugar de que alguien se acuerde. Sube **minor**: agrega dos campos a un artefacto existente sin cambiar cuándo corresponde emitirlo. |
| 6.2 | 2026-08-17 | Sus anti-patrones suman la columna **Detección**, con la marca `[enumerable]` o `[interpretativo]` que el método ya usaba en los criterios de aceptación: dice **quién puede aplicar el criterio** —la compuerta mecánica de `Master-Prompt.md` §10.0 los enumerables, el audit y el humano los interpretativos—. Sube **minor**: agrega información verificable a una tabla existente sin cambiar ningún criterio, ningún artefacto ni ningún gating. Índice: `Catalogo-De-Criterios.md`. |
| 7.0 | 2026-08-19 | **§12 pasa de una figura a dos y se parte en §12.1 y §12.2**, por el reporte `14` de `IA.SDD.Documentacion`. La cabecera declara que **son la misma figura con el evento de cierre en distinto lugar**: la referencia pendiente lo tiene **adentro** del método —el orquestador ve emitirse la categoría porque él mismo la produce— y el ítem diferido lo tiene **afuera**, en el ciclo de construcción que el método no gobierna, donde nadie lo ve pasar. **§12.2 es nueva**: un ítem que una §4.x declara obligatorio y no se puede contestar hoy **se difiere con forma de cuatro campos y no con una promesa en prosa**, y el cuarto —**el evento se nombra por un artefacto y su sección, no por un momento**— es el que la distingue: un momento no deja rastro que alguien pueda abrir, y un cierre que nadie comprueba no ocurre. Declara que **un ítem que empaqueta dos decisiones se difiere por partes**, y una tabla de escalamiento con **P1 para el ítem cuyo evento ya ocurrió** y P0 al cierre del producto. Evidencia: un destino real pasó **ocho etapas sin poder etiquetar ninguna** porque el prefijo de tag viajaba empaquetado con la herramienta de versionado, y el punto de control al que se difirió cerró sin registrarlo. Sube **major**: un documento generado antes que difiera un ítem en prosa **deja de cumplir**. |
| 7.1 | 2026-08-21 | **§13 nueva, precedencia entre reglas, con un solo criterio**, y el control de cambios pasa a §14. El corpus no declaraba **ningún criterio para resolver un conflicto entre dos reglas**, y `Master-Prompt.md` §8.1 exige **cita literal** para que algo sea trabajo propio: sin criterio, el agente no podía sostener ninguna resolución y **todo conflicto caía en la detención por arbitraje sin que nadie lo hubiera decidido**. El criterio es **viaja o no viaja en la lista de insumos de todo despacho**, un hecho del árbol que se contesta abriendo §8. **Se evaluaron dos criterios más —especificidad y fecha— y se descartaron con motivo**: ninguno tenía caso medido y los dos producían resoluciones falsas. Si el criterio no decide, se detiene por §7.0. Funda hacia atrás la resolución de `Rules-Prompts-AI.md` §4.2 punto 9 contra §12.2, aplicada en la 11.0 sin cita posible. **§10 se reescribe además sin contar sus propias reglas** —decía «las cuatro» y son cinco desde que entró R5—, que es R1 aplicada a sí misma. Sube **minor**: agrega un criterio de resolución y ningún documento generado deja de cumplir. |
| 8.0 | 2026-08-22 | **La familia `AG` entra al sistema de identificadores y se renumera al ancho de cinco dígitos.** Hasta acá §9.2 la excluía con motivo escrito —«no cataloga un elemento de una colección de un producto»—, y el motivo era correcto: dejaba al framework **sin forma de nombrarse a sí mismo**, que es lo que §10 **R5** declara que no es identidad. **§9.1 declara dos ámbitos** —el producto y el conjunto normativo vigente— y **cómo se relacionan**: no colisionan en numeración, **y sí se citan a través de la frontera**, que es el motivo del ámbito propio y no un argumento en contra. **`_legacy/` queda fuera del espacio de candidatos de los dos.** §9.2 **enumera `AG`** entre las familias alcanzadas —ya cumple el ancho cuando se la declara, no antes— y su tabla de exclusiones **suma `FA-NN`**, el flujo alternativo, que es una **posición dentro de un documento** como el ordinal de iteración. §10 R5 pasa de «único en el producto» a «único en su ámbito». Sube **major**: un `SDD/Docs/README.md` emitido antes **publica `AG-00` en su mapa de documentación** y deja de cumplir la comprobación 4 de `Master-Prompt.md` §10.0. |
| 8.1 | 2026-08-23 | **§9.2 declara el marcador de plantilla `<PREFIJO>-XXXXX`**, que el corpus ya usaba en `US-XXXXX`, `NB-XXXXX` y `AG-XXXXX` **sin que ninguna regla lo escribiera**: no es un identificador y no se le exige la forma. Y la fila de `FA-NN` **deja de atribuirle un ámbito**: §9.1 declara **dos**, y los dos son de las familias **alcanzadas** — una familia excluida no toma ninguno. Las dos las levantó la cuarta ronda de auditoría, la segunda como daño que la reemisión anterior había introducido. Sube **minor**: declara una convención en uso y quita una atribución que contradecía a §9.1. |
| 8.2 | 2026-08-23 | **Dos familias vivas quedaban sin clasificar**, y §9.5 exige que toda familia lo esté: `CA-NN` —el criterio de aceptación de `Rules-Especificacion-Funcional.md` §3.2— y `PASO-N`. `CA-NN` es **gemela de `FA-NN`**: misma regla, tablas contiguas, y el motivo escrito para `FA-NN` le aplica sin cambiar una palabra —es una **posición dentro de un documento** y no cataloga un elemento de una colección—. `PASO-N` es un **ordinal de secuencia**, del mismo orden que el ordinal de iteración. Las dos entran a la tabla de exclusiones. Y **§9.1 decía «los roles del framework»** mientras §9.2 sólo alcanza a los del catálogo de especialidades y a los subagentes de fase: **el orquestador y el auditor quedaban prometidos y no cubiertos**. El enunciado se acota a lo que §9.2 cubre. Lo levantó la sexta ronda. Sube **minor**: clasifica familias que ya existían y acota un enunciado que prometía de más. |
| 8.3 | 2026-08-23 | **§9.2 fundaba su tabla de exclusiones en una exigencia que §9.5 no contenía.** Decía «§9.5 exige que toda familia viva quede clasificada» y §9.5 sólo exigía, a **toda categoría que acuñe un identificador**, declarar prefijo, forma y ámbito en §3.2 de su regla: nada sobre clasificar familias. La obligación **se escribe en §9.5**, que es donde §9.2 y el registro de la 8.2 la invocan, en lugar de corregir las citas — porque sin ella **ninguna regla obliga a clasificar la próxima familia viva que aparezca**, que es el hueco por el que `FA-NN`, `CA-NN` y `PASO-N` pasaron sin clasificar durante versiones. Lo levantaron cinco jueces por unanimidad en el primer ciclo de mejora continua. Sube **minor**: escribe una obligación que ya se citaba y no deroga nada. |
| 8.4 | 2026-08-23 | **Alta de `AG-00980` en el bloque `009xx`** (framework 13.2), el bibliotecario de conocimiento. El bloque estaba reservado desde la 12.0 a los roles que no son de categoría y sólo nombraba a `AG-00990`; el identificador estaba libre y se verificó antes de acuñarlo. **No se acuña familia nueva**: `AG` ya existe y su ámbito es el conjunto normativo vigente. El contrato del rol —entra una necesidad en prosa, sale una lista de alias con fundamento, y tiene prohibido devolver texto o proponer fuera del índice— vive en `Rules-Base-Conocimiento.md` §9 y esta regla lo cita, no lo duplica. Sube **minor**: agrega una entrada a una tabla y **ningún documento generado deja de cumplir**. |
| 8.5 | 2026-08-23 | **§9.2 escribe la regla de asignación interna del bloque `009xx`, y con eso cierra un ítem diferido cuyo evento de cierre ya había ocurrido.** El ítem 4 de `Coherencia-Renumeracion-AG.md` §8 declaraba que la regla no se escribía porque *«no hay un segundo rol de nivel producto que fuerce la decisión: fijarla ahora sería inventar el caso»*. **`AG-00980`, acuñado en la 13.2, es ese segundo rol**, y el ítem quedó abierto tres versiones después de que su condición se cumpliera — que es exactamente el **hallazgo P1** que §12.2 califica. La regla: los roles toman `009N0` **descendiendo desde `00990`**, y sus subagentes de fase `009N1` a `009N9`, con la misma gramática que las categorías usan en `00NN0`. Se asigna el mayor libre y no el menor, con lo que los roles quedan ordenados por alcance decreciente sin declararlo aparte. **Se declara además lo que la regla no resuelve**: el solapamiento del bloque con las categorías `90` a `99` sigue diferido y **se agrava**, porque ahora hay dos ocupantes. Sube **minor**: agrega una regla de acuñación y ningún identificador vivo cambia. |
| 8.6 | 2026-08-27 | **Alta de `AG-00970` en el bloque `009xx`**, el presidente de la mesa de evaluación. Se aplicó la regla de acuñación que la 8.5 escribió —el **mayor libre descendiendo desde `00990`**— y se verificó que el identificador estuviera libre antes de acuñarlo. Se verificó además la condición que la 8.5 declara como instructiva: **a qué ítem diferido le cumple la condición esta acuñación**. A ninguno; el único abierto del bloque es el solapamiento con las categorías `90` a `99`, que **se agrava** —tres ocupantes en lugar de dos— y sigue diferido con su evento de cierre intacto. El contrato del rol vive en `Mesa-Rules.md` §1.1 y esta regla lo cita, no lo duplica. Sube **minor**: agrega una entrada a una tabla y ningún documento generado deja de cumplir. |
| 8.7 | 2026-09-12 | **§11, §12.1 y §12.2 suman el ciclo de origen** (framework 13.13), por el reporte `27` de `IA.SDD.Documentacion`: los tres instrumentos para lo que falta declaran hacia dónde apuntan y ninguno de dónde salen, y una migración no podía distinguir un hueco que el propio ciclo no llegó a escribir de un hueco que la norma exige recién después. El campo se calcula —fase, unidad de trabajo y base de la corrida, congelados al declararse— y no lo completa el agente; el mecanismo vive en `Master-Prompt.md` §8.2, que reutiliza la base de la corrida de la intervención del reporte `26` en lugar de crear una paralela. La clasificación que la migración deriva de él vive en `Migracion-Rules.md` §4.8, y el tratamiento de los huecos anteriores al mecanismo en §4.9. Nueva fila de escalamiento en §12.2: un hueco declarado desde esta versión sin su ciclo de origen es **hallazgo P1**. Sube **minor**: agrega un campo obligatorio hacia adelante y no exige reescribir ningún hueco ya declarado. **Corregido de paso**: las filas 8.3 a 8.6 de este mismo control de cambios estaban en orden inverso, contra la comprobación 10 de `SDD-Development-Guide.md` §VI.3; se reordenan sin cambiar el texto de ninguna. |
| 8.8 | 2026-09-13 | **§9.2 suma dos familias excluidas**, el número de expediente de caso y el folio (framework 13.18, reporte `31`), con su motivo: el número nunca se cita desnudo porque su identidad es la carpeta, que no se renombra, y lleva ancho propio de cuatro dígitos; el folio es posición. **No se agrega un tercer ámbito a §9.1 ni se toca D3**. El recuento de exclusiones pasa de cuatro a seis. Sube **minor**. | Intervención del reporte `31` |
| 8.9 | 2026-09-16 | **§14 nueva, «Reintegración de un cambio posterior al handoff»** (framework 13.20, expediente `0003` del framework); el control de cambios pasa a §15. Cierra el lazo que §12 dejaba abierto del otro lado: el método sabía atar una decisión a un evento futuro y diferir lo que no podía contestar, pero un cambio ya aplicado al sistema después del handoff no tenía dueño que lo devolviera a 02–06 ni a la fuente de alcance. Fija el disparo (las tres fuentes de `Rules-Backlog-Tecnico.md` §3.6) y sus cuatro canales, la clase del cambio con su lista mínima en orden topológico, quién ejecuta y quién escribe (el intake y el acta, sólo el Product Owner; el agente propone la fila), la declaración de cinco campos, el escalamiento con quién lo comprueba, la no retroactividad y su límite en destinos con norma propia. Medido: en un destino, tres expedientes de cuatro cerraron sin volver al backlog ni a los casos de uso; con el criterio binario vigente eran «nomenclatura». Sube **minor**: agrega una obligación hacia adelante; ningún documento generado deja de cumplir. |
| 8.10 | 2026-12-11 | **§14.2: un cambio posterior al handoff que contradice un ADR vigente lleva a 05 un ADR nuevo que lo deroga o lo enmienda, con el aviso de derogación antes de aplicar** (framework 13.24, expediente `0005` del framework). Vale para los cuatro canales de §14.1, incluido el pedido directo, que no tiene orquestador. La fila «diseño interno» cita `Rules-Arquitectura-Tecnica.md` §3.7 en lugar de §3. Sube **minor**: precisa una obligación hacia adelante; ningún documento generado deja de cumplir. |
