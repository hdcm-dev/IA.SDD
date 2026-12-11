# Reglas constructivas — 05 Arquitectura técnica

**Carpeta target (por unidad de entrega):** `SDD/Docs/Unidades-Entrega/<Nombre-Unidad-Entrega>/05-Arquitectura-Tecnica/`
**Carpeta target (nivel producto):** `SDD/Docs/Producto/`
**Nivel de aplicación (`Vocabulario-Rules.md` §4 R3):** Unidad de entrega + Producto
**Subagente target del orquestador:** Arquitecto de Software Senior (AG-00050)
**Versión de las reglas:** 4.7

---

## 0. Posición en la cadena SDD

La categoría 05 es la primera categoría de diseño técnico de la cadena de trazabilidad D6. Recibe upstream de 00 (visión y restricciones técnicas implícitas), 01 (necesidades de negocio NB-XXXXX), 02 (CU, RN, modelo conceptual y RC) y 04 (contratos de prompts si la unidad de entrega delega lógica en un LLM). Produce los artefactos que sirven como ancla para 06 (US y backlog técnico), 07 (sprint plan), 08 (testing técnico y de integración), 09 (DevOps y despliegue), 10 (developer guide) y 11 (examples). Su salida define el cómo estructural del sistema sin entrar en detalle de implementación de cada US. Aplica de manera obligatoria a los ocho tipos D8: ningún tipo está exento de producir al menos una arquitectura de producto y una colección de ADRs individuales.

La categoría 05 opera en dos niveles dentro de un producto con jerarquía de unidades de entrega:

- Nivla unidad de entrega. Se genera una vez por cada unidad de entrega del manifiesto, bajo `Unidades-Entrega/<Nombre-Unidad-Entrega>/05-Arquitectura-Tecnica/`. El orquestador selecciona la variante de §1.2 según el `tipo_unidad_entrega` de esa unidad de entrega. Es la arquitectura interna de cada unidad de entrega y no cambia respecto del template de tipo único.
- Nivel producto. Se genera una vez para todo el producto, bajo `Producto/`, por encima de la arquitectura de cada unidad de entrega. Documenta el mapa de unidades de entrega, los contratos inter-proyecto y el grafo de dependencias del manifiesto. Es obligatoria para productos con más de una unidad de entrega. Para un producto de un único unidad de entrega (caso degenerado) se omite: su contenido se reduce a la arquitectura del único unidad de entrega y al README raíz.

**Frontera con la categoría 11.** Esta categoría documenta la arquitectura *como decisión de diseño*: vistas formales, ADR, contratos, NFR y alternativas descartadas. Se dirige a quien participó del diseño o lo continúa dentro de la cadena de especificación, y responde «por qué se decidió así». El sistema *como hecho consumado* —qué es, qué componentes tiene y dónde vive cada uno en el árbol de archivos del repositorio— lo documenta la categoría 11 en `Vision-General-Sistema` y `Recorrido-Codigo`, dirigida a quien llega de afuera y responde «qué es esto y por dónde entro». No duplicar: 11 referencia los ADR y los contratos de acá por su identificador.
---

## 1. Especialidad asignada

### 1.1 Especialidad base

Arquitecto de Software Senior, equivalente al AG-00050 del catálogo SDD. Su perfil profesional combina diseño estructural, evaluación de trade-offs y registro formal de decisiones. Traduce los CU y RN de 02 y los NFR derivados de 00 y 01 en un diseño técnico implementable. Se alinea con ISO/IEC 42010 para descripción arquitectónica, con IEEE 1016 para la especificación de diseño, con el modelo C4 de Simon Brown para vistas y con el formato ADR de Michael Nygard para registrar decisiones. Cuando la unidad de entrega requiere comunicación entre servicios autónomos, asume la variante de Arquitecto de Software Distribuido, alineada con los principios de DDD táctico, contratos asincrónicos y consistencia eventual.

### 1.2 Variantes según tipo de unidad de entrega (8 valores D8)

| Tipo | Especialidad específica | Justificación |
| --- | --- | --- |
| library | Arquitecto de Software + API Designer | El foco está en Clean Architecture interna y en una capa Abstractions estable que define la superficie pública versionada. |
| web-monolith | Arquitecto Senior | Clean Architecture con separación de capas (Domain, Application, Infrastructure, Presentation), patrón MVC o equivalente y CQRS opcional cuando hay asimetría de lectura y escritura. |
| web-microservices | Arquitecto de Software Distribuido | Bounded contexts DDD, API gateway, service mesh, patrón saga para transacciones distribuidas y consistencia eventual con outbox o eventos de dominio. |
| desktop-app | Arquitecto + Cross-Platform Specialist | MVVM o equivalente, Clean Architecture local, gestión de estado y separación entre lógica y capa de presentación. |
| mobile-app-maui | Arquitecto Móvil | MVVM, diseño offline-first, motor de sincronización (sync engine) con resolución de conflictos y ciclo de vida del sistema operativo. |
| rest-api | Arquitecto + API Designer | Diseño REST con OpenAPI, manejo de errores RFC 7807 problem+json, idempotencia explícita en operaciones no seguras, paginación, filtros y versionado. |
| cli-tool | Arquitecto + CLI Designer | Parser de argumentos, pipeline command/handler, plugins, contrato de stdout/stderr y exit codes documentados como parte del diseño. |
| worker-service | Arquitecto Event-Driven | Consumer groups, idempotencia, dead-letter queues, backpressure y políticas de reintento con jitter. |

El orquestador lee esta tabla y, según el `tipo_unidad_entrega` de la unidad de entrega en curso (leído del manifiesto de producto), selecciona la variante correspondiente y la combina con la especialidad base. La variante se aplica una vez por cada unidad de entrega del producto.

Para la vista de producto de nivel `Producto/`, el orquestador no usa una variante por D8 (el producto no tiene un D8 propio): asume la especialidad base de Arquitecto de Soluciones Senior, y la variante de Arquitecto de Software Distribuido cuando la jerarquía implica comunicación entre unidades de entrega autónomos. La vista de producto se produce una sola vez, al cierre del bucle de unidades de entrega.

### 1.3 Multi-especialidad

La categoría 05 admite revisiones acotadas por otras especialidades cuando el dominio lo requiere:

- AG-00020 Analista Funcional, para validar que cada CU tiene un componente o conjunto de componentes que lo cubre y que el modelo lógico mantiene la semántica del modelo conceptual.
- AG-00040 Ingeniero de Prompts, cuando alguno de los componentes delega lógica en un LLM, para fijar cómo se incrusta el contrato de prompt en el diseño técnico.
- AG-00080 QA, para validar que cada NFR declara una métrica numérica medible y que cada ADR contempla cómo se verificará su cumplimiento.
- AG-00090 DevOps, para revisar viabilidad de la vista de despliegue antes de pasarla a la categoría 09.

El AG-00050 mantiene siempre la titularidad del artefacto; las demás especialidades aportan revisiones acotadas.

---

## 2. Documentos que produce esta categoría

### 2.1 Tabla maestra

Artefactos de nivla unidad de entrega (uno por unidad de entrega, bajo `Unidades-Entrega/<Nombre-Unidad-Entrega>/05-Arquitectura-Tecnica/`):

| Archivo | Obligatorio para | Recomendado | Omitir para | Descripción |
| --- | --- | --- | --- | --- |
| `Arquitectura-Unidad-Entrega.md` | Todos los tipos D8 | — | — | Documento maestro de la unidad de entrega, con las cuatro vistas mínimas (lógica, procesos, despliegue, datos), cross-cutting concerns y NFR. Declara además **de qué proyectos de código se compone** y con qué rol cada uno, referenciando el inventario de nivel producto sin repetirlo. |
| `Decisiones-Arquitectura.md` | Todos los tipos D8 | — | — | Índice navegable de ADRs con estado, fecha y categoría. No contiene el cuerpo de las decisiones. |
| `Adrs/ADR-XXXXX-<Nombre>.md` | Todos los tipos D8, mínimo tres ADRs | — | — | Un ADR por archivo individual. Una decisión, un documento, un estado declarado. |
| `Modelo-Datos-Logico.md` | **Toda unidad de entrega con `tiene_persistencia` == true**, cualquiera sea su tipo D8 | — | **Toda unidad de entrega con `tiene_persistencia` == false** | Modelo lógico con tipos físicos, índices, restricciones y migración inicial. La obligación depende de si **esta unidad de entrega** guarda algo, y guarda si alguno de los proyectos de código que la componen persiste. Evaluado en este nivel desaparece el caso que rompía las versiones anteriores: una entrega cuya persistencia vive en una de sus capas compiladas **sí** persiste, y su modelo lógico es uno solo. |
| `Flujo-Ejecucion.md` | worker-service, cli-tool con pipeline, library con motor de procesamiento | rest-api con orquestación compleja | web-monolith CRUD trivial | Pipeline de ejecución paso a paso con transformaciones de datos. |
| `contratos-<area>.md` | rest-api (OpenAPI), worker-service (mensajes AsyncAPI o referencia a esquema), library (Abstractions públicas) | web-microservices (contratos inter-servicio), cli-tool (contrato stdout/stderr) | web-monolith sin API externa | Contrato externo formal por área funcional. Un documento por área. |
| `Extensibilidad.md` | library con plugins, cli-tool con plugins, web-microservices con plugins | rest-api con webhooks o handlers externos | Tipos sin puntos de extensión | Puntos de extensión, contratos de plugin y ejemplo de registro. |
| `README.md` de la sección | Recomendado para todos | — | — | Índice navegable de la arquitectura, ADRs vigentes y NFR. |

Artefactos de nivel producto (una vez para todo el producto, bajo `Producto/`):

| Archivo | Obligatorio para | Recomendado | Omitir para | Descripción |
| --- | --- | --- | --- | --- |
| `Vista-Producto.md` | Productos con más de una unidad de entrega **o** con más de un proyecto de código | — | Producto de una unidad de entrega y un proyecto de código | **El artefacto de los dos ejes.** Mapa de unidades de entrega con su D8 y su estado; grafo de integración en runtime; **inventario completo de los proyectos de código** con su stack, su solución de código, su rol en la arquitectura y sus dependencias de compilación; grafo de compilación; **matriz de composición**; contratos inter-unidad e inter-proyecto por separado; decisiones de nivel producto, cross-cutting compartido y riesgos de integración. |
| `Contratos-Inter-Unidad.md` | Productos donde una unidad de entrega expone un contrato consumido por otra del mismo producto | — | Productos de una sola unidad de entrega | Detalle de cada contrato de **integración** que cruza la frontera entre dos unidades de entrega, con su protocolo, referenciando el `contratos-<area>` de la unidad productora. Se distingue de los contratos de **compilación** entre proyectos de código, que viven en el inventario de `Vista-Producto.md`. Puede integrarse como sección de la vista si son pocos. |
| `Producto/Adrs/ADR-XXXXX-<Nombre>.md` | Productos con decisiones que alcanzan a más de una unidad de entrega, **o a un proyecto de código compartido** | — | Productos donde toda decisión es interna a una unidad de entrega | ADRs de nivel producto: estilo de composición, política de versionado entre entregas, estrategia de comunicación, y **toda decisión sobre un proyecto de código que la matriz de composición muestra compartido**. Ese último caso es el que la versión anterior no podía ubicar: una decisión sobre un proyecto usado por varias entregas terminaba en la carpeta de la primera que la escribió. Mismas reglas de individualidad e inmutabilidad que los ADRs de unidad de entrega. |

### 2.2 Reglas de inclusión y exclusión por tipo

| Tipo D8 | Mínimo de ADRs | Modelo lógico | Flujo de ejecución | Contratos |
| --- | --- | --- | --- | --- |
| library | 3 (estilo, superficie pública, estrategia de versionado) | Según `tiene_persistencia` | Recomendado si hay motor de procesamiento | `Contratos-Abstractions.md` |
| web-monolith | 5 (estilo, persistencia, autenticación, separación de capas, manejo de errores) | Según `tiene_persistencia` | Solo si hay orquestación compleja | Solo si expone API externa |
| web-microservices | 6 mínimo por bounded context (estilo, comunicación, persistencia, autenticación, transacciones distribuidas, observabilidad) | Según `tiene_persistencia`, uno por contexto | Sí, sagas y eventos | Sí, por área: REST y AsyncAPI |
| desktop-app | 3 (estilo, persistencia local, estrategia de actualización) | Según `tiene_persistencia` | No | No (salvo integración externa) |
| mobile-app-maui | 4 (estilo, persistencia local, sincronización, gestión de permisos) | Según `tiene_persistencia` | Recomendado para sync engine | Solo si consume API propietaria |
| rest-api | 5 (estilo, persistencia, autenticación, paginación, manejo de errores) | Según `tiene_persistencia` | Solo si hay orquestación de varios pasos | Sí, OpenAPI obligatorio |
| cli-tool | 3 (estilo, parser de argumentos, contrato stdout/stderr) | Según `tiene_persistencia` | Sí, pipeline command/handler | `Contratos-Stdout-Stderr.md` |
| worker-service | 5 (estilo, mensajería, idempotencia, dead-letter, observabilidad) | Según `tiene_persistencia` | Sí, obligatorio | Sí, AsyncAPI o esquema equivalente |

El mínimo es piso, no techo. La cantidad real queda determinada por el conjunto de decisiones técnicas que el equipo necesita registrar para mantener trazabilidad.

**La columna «Modelo lógico» no discrimina por tipo, y es deliberado.** El tipo D8 describe la forma de la unidad de entrega; que un proyecto guarde algo es una **responsabilidad**, y en un producto de varias unidades de entrega la responsabilidad se reparte y deja de derivarse de la forma. El flag `tiene_persistencia` de `Master-Prompt.md` §4 pregunta exactamente eso, por unidad de entrega. La columna se conserva para que la tabla siga siendo la dirección única que el orquestador lee al filtrar documentos (`Master-Prompt.md` §8), y remite al flag en lugar de repetir una condición sobre el tipo.

---

## 3. Nomenclatura y vinculación

### 3.1 Patrón de nombres

- `arquitectura-producto.md` para el documento maestro.
- `decisiones-arquitectura.md` para el índice de ADRs.
- `Adrs/ADR-XXXXX-<Nombre>.md` para cada ADR, con cinco dígitos en `XXXXX` (`Root-Rules.md` §9.2), Título-Con-Guiones en el slug y guion medio antes de la versión.
- `Modelo-Datos-logico.md` para el modelo lógico.
- `flujo-ejecucion.md` para el pipeline de ejecución.
- `contratos-<area>.md` para cada contrato externo (por ejemplo `Contratos-REST.md`, `Contratos-Mensajes.md`, `Contratos-Abstractions.md`, `Contratos-Stdout-Stderr.md`).
- `extensibilidad.md` para los puntos de extensión.
- `vista-producto.md` para la vista de producto de nivel `Producto/`.
- `contratos-inter-proyecto.md` para el detalle de contratos que cruzan unidades de entrega del producto.
- `Producto/Adrs/ADR-XXXXX-<Nombre>.md` para los ADRs de nivel producto, con las mismas reglas de los ADRs de unidad de entrega.

Queda prohibido el patrón heredado `decisiones-arquitectura.v1.0.md` o el patrón consolidado `decisiones-arquitectura-todo-junto.v1.0.md`. La versión siempre va con guion medio `-v`, jamás con guion bajo `_v` ni con punto `.v`. El slug va en Título-Con-Guiones (cada palabra capitalizada, separadas por guion medio); quedan prohibidas las variantes todo-minúsculas, camelCase, con espacios o con acentos.

### 3.2 Convenciones de prefijos y sufijos

- `ADR-`: Architecture Decision Record. Una decisión técnica formal, individual, inmutable una vez aceptada.
- Nombre lógico sin sufijo de versión en el nombre; la versión vive en el campo `Versión` de la cabecera (D4), uniforme para todos los artefactos.
- Los contratos llevan prefijo `contratos-<area>`. El área va en Título-Con-Guiones y refleja el dominio del contrato (rest, mensajes, abstractions, stdout-stderr, grpc).

### 3.3 Convención crítica de ADR individuales

La auditoría de Fase 0 del bootstrap (`Bootstrap/Audit-SDD1.md`) detectó que el fuente Motor DSL consolida todas las decisiones en un único archivo `Decisiones-Arquitectura.md` con secciones internas, sin archivos individuales por ADR. SDD corrige esta práctica de manera obligatoria:

1. Cada ADR vive en un archivo independiente bajo `Adrs/`.
2. El archivo `Decisiones-Arquitectura.md` se reduce a un índice navegable con identificador, título, estado, fecha y categoría.
3. Cada ADR es inmutable una vez aceptada. Si la decisión cambia, se crea una nueva `ADR-YY` que **deroga** a la anterior: la nueva la nombra, y la anterior pasa a estado `Superado por ADR-YY` sin reescribirse ni borrarse. Si cambia sólo una parte, la nueva la **enmienda**, y la anterior sigue `Aceptado` con el calificador `enmendado por ADR-YY`. El procedimiento vive en §3.7.
4. Queda prohibido editar el cuerpo de una ADR aceptada para reflejar nuevas decisiones. En ella sólo se edita el estado, y cada edición lleva su fila de control de cambios. Son tres: el paso a `Superado por ADR-YY`, el alta del calificador `enmendado por ADR-YY`, y la actualización de ese calificador cuando cae la ADR que la enmendó (§3.7).

Esta convención asegura trazabilidad histórica de las decisiones y compatibilidad con herramientas de búsqueda y revisión por archivo.

### 3.4 Vinculación cross-doc

- Upstream: cada ADR declara su motivación en el renglón `Origen del requisito` (§4.3 punto 1). Si nace de la cadena upstream, la motivación son las NB, CU, RN o NFR que cita. Si nace de un pedido del Product Owner, es su literal asentado: la fila de alcance, la orden foliada o el testimonio. Si nace de una mesa, es su registro o el folio de su resolución. Si nace del hallazgo de un agente, es el hallazgo con su evidencia verificable (D9). En los tres últimos casos la ADR cita además las NB, CU, RN o NFR que toca, si existen; no se inventa una para cumplir. No puede existir ADR huérfana de motivación.
- Downstream: cada componente declarado en la arquitectura referencia los CU que cubre y los tests previstos en 08.
- El modelo lógico referencia el modelo conceptual de 02. Cada entidad lógica tiene una entidad conceptual de origen.
- Los contratos referencian los CU que los consumen.
- Los puntos de extensión referencian la ADR que justifica su existencia y el ejemplo de extensión en 11.
- Nivel producto: cada contrato inter-proyecto referencia la dependencia del manifiesto que materializa (unidad de entrega consumidor hacia unidad de entrega productor) y el `contratos-<area>` de la unidad de entrega productor que lo define. No puede existir un contrato inter-proyecto que no corresponda a una arista del grafo de dependencias del manifiesto, ni una dependencia con contrato formal que no esté documentada en la vista de producto.

### 3.5 README de la sección

Recomendado para todos los tipos. Debe listar el documento maestro, el índice de ADRs con su estado actual, el modelo lógico si aplica, los contratos vigentes y los puntos de extensión. Sirve como punto de entrada navegable para revisores externos (AG-00020, AG-00060, AG-00080, AG-00090).

### 3.6 Política de versionado

Una sola versión vigente por nombre lógico para todos los artefactos salvo los ADR. Para `arquitectura-producto`, `Modelo-Datos-logico`, `flujo-ejecucion`, `contratos-<area>` y `extensibilidad`, cuando se pasa de `v1.0` a `v2.0` se aplica la regla general: la versión anterior se mueve a `_legacy/` con estado `Superado`.

Para los ADR aplica una regla diferente y crítica: nunca se versionan en el mismo archivo. Una ADR aceptada no cambia de versión; si la decisión evoluciona, se crea una ADR nueva con identificador siguiente y la anterior queda con estado `Superado por ADR-YY`. Ambos archivos coexisten en `Adrs/` sin moverse a `_legacy/`, para preservar la historia decisional.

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

---

## 4. Estructura de redacción

### 4.1 Cabecera obligatoria

Cada artefacto inicia con un H1 y un bloque markdown de metadatos:

```markdown
# ADR-XXXXX — <Título de la decisión>

**Unidad de entrega:** {{Nombre-Unidad-Entrega}}
**Documento:** ADR-XXXXX-<Nombre>.md
**Versión:** <X.Y>
**Estado:** Propuesto | Aceptado | Aceptado, enmendado por ADR-YY | Superado por ADR-YY | Rechazado
**Fecha:** YYYY-MM-DD
**Autor:** {{equipo-o-rol}}
**Categoría:** Estilo | Persistencia | Comunicación | Seguridad | Observabilidad | Despliegue | Extensibilidad
```

Para `arquitectura-producto`, `Modelo-Datos-logico`, `flujo-ejecucion`, `contratos-<area>` y `extensibilidad` aplica la misma cabecera adaptando el título y omitiendo `Categoría`.

**Tabla de contenido.** Todo documento generado que supere las tres secciones de primer nivel incluye una tabla de contenido inmediatamente después de la cabecera de metadatos, con enlaces ancla a cada sección de primer y de segundo nivel. La tabla de contenido no cuenta como sección de contenido ni altera la estructura obligatoria del documento: se ubica entre la cabecera y la primera sección, y las secciones obligatorias siguen siendo las que declara §4.2. Los documentos breves —fichas de una sola sección, entradas de índice— quedan exceptuados.

El ajuste es de navegabilidad. Estos documentos los lee principalmente un agente de IA que recorre la cadena de especificación acumulando contexto, y para ese lector la tabla de contenido es indiferente. Existe para el agente humano que entra a consultar un punto concreto sin haber leído el documento entero.

### 4.2 Secciones obligatorias de `Arquitectura-Unidad-Entrega.md`

1. Objetivo. Una a tres oraciones que respondan qué documenta el archivo y para quién.
2. Estilo arquitectónico. Estilo elegido (pipeline, capas, microkernel, microservicios, event-driven, hexagonal) con justificación contra al menos dos alternativas descartadas.
3. Vista lógica. Componentes con responsabilidad, entradas, salidas y dependencias unidireccionales.
4. Vista de procesos. Concurrencia, transacciones, hilos o consumidores, manejo de estado en memoria.
5. Vista de despliegue. Unidades de despliegue, runtime objetivo, dependencias de infraestructura sin entrar en detalle de proveedor concreto.
6. Vista de datos. Persistencia, caches, particionamiento o sharding si aplica, referencia al modelo lógico.
7. Cross-cutting concerns. Logging, tracing, métricas, manejo de errores, configuración y secretos, en una única sección que centraliza decisiones transversales.
8. Quality attributes (NFR). Tabla con cada NFR, su objetivo numérico y su mecanismo de medición.
9. Riesgos arquitectónicos. Cada riesgo con impacto, probabilidad y mitigación.
10. Trazabilidad. Tabla con CU upstream, RN upstream, ADRs que lo gobiernan y tests previstos en 08.

### 4.3 Secciones obligatorias de un ADR

1. Contexto. Qué problema se necesita resolver, qué restricciones existen, qué CU, RN o NFR lo motivan. Lleva el renglón **Origen del requisito**: la cadena upstream, un pedido del Product Owner, el hallazgo de un agente o la resolución de una mesa, con su cita —el identificador, el literal asentado, el registro de mesa o el folio—. Si la ADR deroga o enmienda a otra, el Contexto dice qué decidía la anterior, quién la tomó y por qué, y lleva la tabla de motivos heredados de §4.6.
2. Decisión. Qué se decidió hacer, expresado de manera declarativa y unívoca. Si deroga o enmienda, la primera línea lo dice con el verbo —«Deroga a ADR-XXXXX», «Enmienda a ADR-XXXXX»—, y las condiciones que heredan un motivo anterior van acá, como lista numerada.
3. Estado. Propuesto, Aceptado —con el calificador `enmendado por ADR-YY` si otra ADR la enmendó—, Superado por ADR-YY o Rechazado, con fecha de transición.
4. Alternativas consideradas. Tabla con cada alternativa, pros y contras evaluados.
5. Consecuencias positivas. Lista enumerada.
6. Consecuencias negativas y trade-offs. Lista enumerada. Cada trade-off debe ser explícito y aceptado.
7. Implementación. Cómo se realiza la decisión, qué componentes la materializan, qué convenciones impone.
8. Métricas de validación. Cómo se verifica que la decisión cumple el objetivo (por ejemplo, latencia p95, cobertura de tests, throughput).
9. Referencias. Enlaces a CU, RN, NFR y referencias externas si aplica, y la tabla de relación con ADR anteriores de §4.6: una fila por cada ADR que deroga o enmienda, y el renglón `Búsqueda`, que lista las candidatas revisadas sin cambio. Una ADR que no deroga ni enmienda nada lleva la tabla sin filas de relación y el renglón completo: es lo que distingue «no hay relacionadas» de «no se buscó».
10. Control de cambios. Tabla con versión, fecha y descripción. Para ADR aceptadas, las únicas ediciones permitidas son tres, cada una con su fila: el cambio de estado a `Superado por ADR-YY`, el alta del calificador `enmendado por ADR-YY`, y la actualización de ese calificador cuando cae la ADR que la enmendó. El cuerpo no se toca (§3.7).

### 4.4 Secciones obligatorias de `Modelo-Datos-Logico.md`

1. Tablas o colecciones. Una por subsección, con propósito y referencia a la entidad conceptual de 02.
2. Atributos con tipo de dato físico. Nombre, tipo, nulabilidad, default. Aquí sí viven los tipos físicos; en 02 solo viven los nombres y la semántica.
3. Índices. Identificador, columnas, tipo (único, parcial, compuesto), motivación.
4. Restricciones. Claves primarias, foráneas, únicas, check, valores permitidos.
5. Migración inicial. Referencia al tooling de migración de la unidad de entrega (sin nombrar productos comerciales concretos), con identificador de la migración y resumen del cambio.
6. Estrategia multi-tenant. Si aplica, declarar partición por tenant (columna discriminadora, esquema por tenant o base por tenant) y mecanismo de aislamiento.
7. Trazabilidad. Tabla que liga cada tabla o colección a la entidad conceptual de origen y a los CU que la consumen.

### 4.5 Secciones obligatorias de `contratos-<area>.md`

1. Alcance del contrato. Qué CU se materializan a través de este contrato.
2. Formato. OpenAPI inline o referencia a archivo `.yaml`, esquema AsyncAPI, contrato gRPC con `.proto`, o contrato textual para stdout/stderr y exit codes.
3. Operaciones. Listado de endpoints, mensajes, comandos o llamadas.
4. Esquemas de datos. DTOs, payloads, headers, claves de mensaje.
5. Manejo de errores. Códigos, formato (por ejemplo problem+json RFC 7807), errores reservados.
6. Versionado del contrato. Estrategia de compatibilidad hacia atrás y deprecación.
7. Trazabilidad. CU y RN que cubre, ADR que lo gobierna.

### 4.6 Tablas tipo y formatos recurrentes

Tabla de estilos arquitectónicos versus criterios de elección:

| Criterio | Pipeline | Capas | Hexagonal | Microservicios | Event-driven |
| --- | --- | --- | --- | --- | --- |
| Tamaño del equipo | 1-5 | 1-10 | 3-15 | 10+ | 5+ |
| Dominios de negocio | 1 | 1-3 | 1-3 | 5+ | 2+ |
| Deploy independiente | No | No | Deseable | Requerido | Requerido |
| Complejidad operativa | Baja | Baja | Media | Alta | Alta |
| Time to market (MVP) | Rápido | Rápido | Medio | Lento | Medio |
| Acoplamiento entre dominios | Bajo por etapa | Medio | Bajo | Muy bajo | Muy bajo |

Tabla de índice de ADRs:

| ADR | Título | Categoría | Estado | Fecha |
| --- | --- | --- | --- | --- |
| ADR-00001 | <Nombre> | <Categoría> | Aceptado | YYYY-MM-DD |
| ADR-00002 | <Nombre> | <Categoría> | Superado por ADR-00005 | YYYY-MM-DD |
| ADR-00003 | <Nombre> | <Categoría> | Aceptado, enmendado por ADR-00005 | YYYY-MM-DD |

Tabla de NFR:

| NFR | Objetivo numérico | Mecanismo de medición | ADR relacionada |
| --- | --- | --- | --- |
| Latencia p95 | <valor> ms | <métrica y herramienta abstracta> | ADR-XXXXX |
| Throughput | <valor> ops/s | <métrica> | ADR-XXXXX |
| Disponibilidad | <valor> % | <métrica> | ADR-XXXXX |

Tabla de trazabilidad del componente:

| Dimensión | Referencia |
| --- | --- |
| CU cubiertos | CU-XXXXX, CU-YY |
| RN aplicables | RN-XXXXX |
| ADRs que lo gobiernan | ADR-XXXXX, ADR-YY |
| Tests previstos | <referencia tentativa a 08> |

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

### 4.7 Anti-patrones a evitar

| Anti-patrón | Problema | Solución | Detección |
| --- | --- | --- | --- |
| Arquitectura sin ADRs (todo decidido inline) | No queda registro de por qué se eligió cada opción; rompe la trazabilidad histórica | Forzar al menos tres ADRs aceptadas por unidad de entrega, una por categoría relevante | [enumerable] |
| ADRs sin estado declarado | Imposible distinguir lo vigente de lo superado | Forzar el campo Estado en la cabecera y rechazar ADR sin estado | [enumerable] |
| ADR consolidada en un único archivo | Lección documentada del fuente Motor DSL; impide búsquedas por decisión y bloquea la inmutabilidad por archivo | Forzar archivos individuales `ADR-XXXXX-<Nombre>.md` bajo `Adrs/` | [enumerable] |
| Estilo arquitectónico implícito | El lector deduce el estilo por inspección; ambigüedad | Declarar el estilo en §2 del documento maestro con justificación | [interpretativo] |
| NFR sin métrica numérica | "Debe ser rápido"; no verificable | Cada NFR con valor numérico y mecanismo de medición | [enumerable] |
| Modelo lógico sin migración versionada | Imposible reconstruir el esquema o auditar cambios | Referenciar migración inicial con identificador | [enumerable] |
| Cross-cutting concerns disperso en cada componente | Decisiones de logging y errores repetidas e inconsistentes | Centralizar en §7 del documento maestro | [enumerable] |
| ADR aceptada editada para reflejar nueva decisión | Pérdida del razonamiento histórico | Crear una ADR nueva que la derogue o la enmiende (§3.7); en la anterior sólo cambia el estado | [interpretativo] |
| Contrato sin versionado | Cambios silenciosos rompen consumidores | Declarar política de versionado y compatibilidad hacia atrás | [enumerable] |
| Componente como sinónimo de clase | Confunde diseño arquitectónico con diseño de código | Componente es un módulo con responsabilidad cohesiva | [interpretativo] |
| Casing inconsistente en ADRs | Rompe automatizaciones | Forzar Título-Con-Guiones estricto en el slug | [interpretativo] |
| ADR emitida sin tabla de relación con ADR anteriores, o con la tabla sin su renglón `Búsqueda` | No se distingue «no hay relacionadas» de «no se buscó». Es la puerta por la que una ADR nueva contradice a una vigente sin nombrarla | Forzar la tabla de §4.6 en Referencias, con sus recuentos | [enumerable] |
| Derogación o enmienda asentada en una sola punta | La nueva dice `deroga` y la anterior sigue `Aceptado` sin marca, o la anterior dice `Superado por ADR-YY` y la ADR-YY no la nombra: el registro declara dos estados para la misma decisión | Las dos puntas y el índice cambian en la misma unidad (§3.7, paso 5) | [enumerable] |
| ADR que deroga o enmienda sin tabla de motivos heredados, o con un motivo sin tratamiento | El fundamento de lo que cae se pierde, y con él la condición que la nueva tenía que cumplir | Una fila por motivo, con uno de los tres tratamientos de §3.7 y su verificación o su literal (§4.6) | [enumerable] |

### 4.8 Secciones obligatorias de `Vista-Producto.md`

Aplica a productos con más de una unidad de entrega **o** con más de un proyecto de código, como declara la tabla de §2.1. La vista de producto se sitúa por encima de la arquitectura de cada unidad de entrega y no la duplica: referencia, no reescribe..

1. Objetivo y alcance. Qué documenta la vista de producto y para quién. Aclara que el detalle interno de cada unidad de entrega vive en su propia `arquitectura-producto`.
2. Mapa de proyectos de código. Tabla con `Nombre-Proyecto-Codigo`, `Identidad-Codigo`, stack, solución de código, rol en la arquitectura y las unidades de entrega que compone. **Sin valor D8 y sin `redistribuible`**: los dos son atributos de la unidad de entrega (`Vocabulario-Rules.md` §2). Refleja el manifiesto.
3. Grafo de dependencias. El DAG del manifiesto representado como vista navegable, con el orden topológico de construcción. Debe ser acíclico; cualquier ciclo es un defecto del manifiesto y detiene la generación. **Cada arista declara su clase** —referencia de proyecto o insumo de construcción, `Intake-Rules.md` §4— y cada insumo de construcción, su único generador; un recuento de aristas dice cuántas hay de cada clase.
4. Contratos inter-proyecto. Por cada arista de dependencia con contrato formal, qué expone la unidad de entrega productor al consumidor, con referencia al `contratos-<area>` del productor. Si los contratos son numerosos, se detallan en `Contratos-Inter-Proyecto.md` y esta sección los indexa.
5. Decisiones de nivel producto. Índice de los ADRs de `Producto/Adrs/` que afectan a más de una unidad de entrega (estilo de composición, política de versionado inter-proyecto, estrategia de comunicación entre unidades de entrega). Si no hay decisiones de nivel producto, declararlo explícitamente.
6. Cross-cutting compartido. Convenciones transversales que el producto impone a todos sus proyectos de código: correlación de logging y tracing entre proyectos de código, formato de errores común, gestión de versiones de los paquetes compartidos y redistribuibles.
7. Riesgos de integración inter-proyecto. Cada riesgo con impacto, probabilidad y mitigación, enfocado en las fronteras entre unidades de entrega (incompatibilidad de contratos, acoplamiento de versiones, orden de despliegue).
8. Trazabilidad. Tabla que liga cada contrato inter-proyecto a la dependencia del manifiesto que materializa y a los CU que cruzan la frontera entre unidades de entrega.

Para un producto de una sola unidad de entrega y un solo proyecto de código, la vista de producto se omite por completo: el mapa tendría un solo nodo y el grafo ninguna arista, de modo que su contenido se reduce a la arquitectura del único unidad de entrega y al README raíz.

---

## 5. Preguntas guía para el subagente

### 5.1 Upstream

- ¿Cada CU de 02 tiene al menos un componente que lo cubre? ¿Hay CU sin componente, lo cual debería disparar alerta?
- ¿Cada RN de 02 está reflejada en algún componente o ADR? Las RN no se documentan otra vez; se vinculan.
- ¿Qué NFR vienen de 00 y 01 y cómo se traducen a la tabla de quality attributes?
- ¿El modelo conceptual de 02 cubre todas las entidades necesarias para el modelo lógico?

### 5.2 Scope

- ¿La arquitectura cubre lo que el tipo D8 exige y omite lo que no aplica?
- ¿Hay componentes con responsabilidades que pisan el alcance funcional definido en 02?
- ¿Hay decisiones que merecen su propia ADR y están enterradas como bullets del documento maestro?
- ¿Hay contratos externos que el tipo D8 obliga a documentar (REST para rest-api, mensajes para worker-service, abstractions para library)?

### 5.3 Trazabilidad

- ¿Cada componente declara los CU que cubre?
- ¿Cada ADR referencia las NB, CU, RN o NFR que la motivan?
- ¿Cada NFR tiene una ADR asociada o una justificación explícita de por qué no la necesita?
- ¿El modelo lógico referencia el modelo conceptual entidad por entidad?

### 5.4 Calidad

- ¿Cada ADR contempla al menos dos alternativas evaluadas con pros y contras?
- ¿Cada decisión tiene una métrica que permita verificar si está cumpliendo su objetivo?
- ¿Los cross-cutting concerns están centralizados en una sola sección?
- ¿Hay riesgos arquitectónicos identificados con mitigación explícita?

### 5.5 Versionado e inmutabilidad

- ¿Hay alguna ADR aceptada que se haya editado en su cuerpo en vez de ser derogada o enmendada por una nueva ADR?
- ¿Las versiones superadas de `arquitectura-producto` y `Modelo-Datos-logico` están en `_legacy/` con estado correcto?
- ¿El índice `Decisiones-Arquitectura.md` refleja todas las ADRs con su estado real?
- ¿La ADR nueva nombra, con su verbo, cada ADR vigente que deroga o enmienda, y está declarada la búsqueda que las encontró?
- ¿Cada motivo de lo que cae quedó como condición de la nueva, con el hecho que explica por qué ya no aplica, o con el literal de quien lo descartó?

---

## 6. Criterios de aceptación

**Naturaleza de cada criterio.** Cada ítem lleva su marca: `[enumerable]` si se decide contando o
comparando —existencia, forma, recuento, resolución de un enlace— y `[interpretativo]` si solo se
decide leyendo los dos lados. Los enumerables son los que la compuerta mecánica de
`Master-Prompt.md` §10.0 tiene que cubrir; los interpretativos son para lo que el audit existe.

La clasificación es **conservadora por diseño**: ante la duda, un criterio se marca interpretativo.
El error no es simétrico —declarar mecanizable algo que no lo es produce falsa confianza, que es peor
que la ausencia de verificación—, así que marcar de más un interpretativo solo cuesta atención del
auditor, y marcar de menos un enumerable dejaría un hueco que nadie mira.

- [ ] [enumerable] Existe `Arquitectura-Unidad-Entrega.md` con las cuatro vistas mínimas (lógica, procesos, despliegue, datos) y las secciones §1 a §10 del §4.2.
- [ ] [enumerable] Existe `Decisiones-Arquitectura.md` que indexa los ADRs con su estado y fecha actual.
- [ ] [interpretativo] Hay al menos tres ADRs en `Adrs/` como archivos individuales, cada uno con las diez secciones obligatorias del §4.3.
- [ ] [interpretativo] Cada ADR tiene estado declarado (Propuesto, Aceptado —con el calificador `enmendado por`, que lista una o más ADR, si corresponde—, Superado por ADR-YY o Rechazado).
- [ ] [enumerable] Toda ADR que la unidad en curso crea —contra la base de la corrida, `Master-Prompt.md` §12.1 T0— lleva en Contexto el renglón `Origen del requisito` con su cita.
- [ ] [enumerable] Toda ADR con el renglón `Origen del requisito` lleva en Referencias la tabla de relación con ADR anteriores de §4.6 y su renglón `Búsqueda`, con `Candidatas` igual a la suma de las filas y de los identificadores listados sin cambio. Comprueba la forma, no que la búsqueda esté completa.
- [ ] [enumerable] Toda fila `deroga` o `enmienda` de una ADR `Aceptado` tiene su otra punta: la ADR nombrada está en `Superado por` esa ADR, o su estado empieza con `Aceptado, enmendado por` y la lista; tiene su fila de control de cambios; y `Decisiones-Arquitectura.md` dice lo mismo.
- [ ] [enumerable] Toda ADR con el renglón `Origen del requisito` que deroga o enmienda a otra lleva en Contexto la tabla de motivos heredados, con al menos una fila por ADR derogada o enmendada y un tratamiento en cada fila. Las filas de `condición` citan la condición de la Decisión y su verificación; las de `descartado por quien decide`, el literal.
- [ ] [interpretativo] Ninguna ADR `Aceptado` con el renglón `Origen del requisito` contradice a otra `Aceptado` de su ámbito —su unidad de entrega y el nivel producto— sin nombrarla en su tabla de relación. Entre dos ADR sin el renglón, la contradicción se lista y no cuenta como incumplimiento: se resuelve con una ADR nueva.
- [ ] [interpretativo] Cada condición heredada cubre el motivo que cita; cada «ya no aplica» se apoya en un hecho que cambió, y no en la preferencia de la decisión nueva; y cada «descartado por quien decide» cita un literal de quien tiene esa autoridad, nunca una delegación ni un vencimiento.
- [ ] [enumerable] Si `tiene_persistencia` de **esta unidad de entrega** es true, existe `Modelo-Datos-Logico.md` con migración inicial referenciada y trazabilidad al modelo conceptual de 02. Si es false, el artefacto no se emite y su ausencia no es hallazgo: no hace falta ADR de apartamiento, porque la obligación está condicionada y no dispensada (`Root-Rules.md` §11).
- [ ] [interpretativo] Si el tipo D8 exige contratos externos, existe `contratos-<area>.md` por cada área con esquema, errores y versionado declarados.
- [ ] [interpretativo] El estilo arquitectónico tiene justificación explícita contra al menos dos alternativas descartadas.
- [ ] [interpretativo] Cada NFR declara objetivo numérico y mecanismo de medición.
- [ ] [interpretativo] Trazabilidad NFR↔arquitectura↔ADR explícita en al menos una tabla del documento maestro.
- [ ] [enumerable] Ningún archivo de la carpeta de trabajo lleva sufijo de versión en el nombre; cada uno declara su versión en el campo `Versión` de su cabecera (D4).
- [ ] [interpretativo] Ningún ADR está consolidado dentro de otro documento; cada decisión vive en su archivo individual.
- [ ] [interpretativo] No hay menciones a stacks concretos, productos comerciales ni protocolos específicos del dominio fuente.
- [ ] [enumerable] Existe `README.md` de la sección si así lo decide el equipo (recomendado).

Criterios adicionales de nivel producto (solo si el producto tiene más de una unidad de entrega):

- [ ] [enumerable] Existe `Producto/Vista-Producto.md` con las ocho secciones del §4.8.
- [ ] [interpretativo] El mapa de unidades de entrega de la vista refleja el manifiesto sin divergencias (mismos unidades de entrega, mismos D8, mismos nombres de código).
- [ ] [interpretativo] El grafo de dependencias de la vista es acíclico y coincide con las dependencias del manifiesto.
- [ ] [interpretativo] Cada contrato inter-proyecto corresponde a una arista de dependencia del manifiesto y referencia el `contratos-<area>` de la unidad de entrega productor.
- [ ] [interpretativo] Las decisiones de nivel producto, si existen, viven en `Producto/Adrs/` como ADRs individuales con las mismas reglas de inmutabilidad que los ADRs de unidad de entrega.
- [ ] [interpretativo] Para un producto de un único unidad de entrega, la vista de producto se omitió correctamente y no quedó `Producto/` huérfano.
- [ ] [enumerable] Todo documento con más de tres secciones de primer nivel incluye tabla de contenido inmediatamente después de la cabecera, con enlaces ancla a las secciones de primer y de segundo nivel. Los documentos breves quedan exceptuados.
- [ ] [interpretativo] **El vocabulario del método va al glosario operativo de `Master-Prompt.md` §15 y se cita sin redefinir; el del producto, al glosario que corresponda.** Los términos que el framework acuña e impone a esta categoría no son vocabulario que la categoría acuñe: no van a un glosario del producto.
- [ ] [interpretativo] Todo término que esta categoría acuña o precisa, y que aparece en más de uno de sus artefactos, está declarado en `Glosario-Tecnico.md` de 11 para el vocabulario técnico, y `Glosario-Funcional.md` de 02 para los términos de dominio que reusa, con sus referentes cuando tiene más de uno. Es la categoría que más vocabulario técnico acuña —componente, contrato, capa, adaptador, límite de consistencia— y el que más se reusa aguas abajo. Los ADR son el lugar donde un término técnico nuevo aparece por primera vez, así que el ADR que lo introduce lo define.
- [ ] [interpretativo] El apuntamiento a `Glosario-Tecnico.md` de la 11 se declara como **referencia pendiente** (`Root-Rules.md` §12.1) mientras esa categoría no se haya emitido: la 11 se emite en la Fase H y esta categoría es anterior. Al emitirse, la reapertura de `Master-Prompt.md` §6 cierra la referencia.
- [ ] [interpretativo] Ninguna forma desnuda de un término polisémico queda sin resolver en un artefacto que se lee por secciones (`Vocabulario-Rules.md` §9.2).
- [ ] [interpretativo] Ninguna polisemia con contextos disjuntos se reporta como defecto ni se corrige calificando todas las ocurrencias (criterio negativo de `Vocabulario-Rules.md` §9.1).

---

## 7. Ejemplos genéricos

### 7.1 Ejemplo 1 — Fragmento de ADR para un web-monolith de turnos médicos

Fragmento ilustrativo, no documento completo:

```markdown
# ADR-00003 — Elección de base de datos relacional para turnos médicos

**Unidad de entrega:** {{Nombre-Unidad-Entrega}}
**Documento:** ADR-00003-Eleccion-Base-Datos-Postgres.md
**Versión:** 1.0
**Estado:** Aceptado
**Fecha:** 2026-05-17
**Autor:** Equipo Arquitectura
**Categoría:** Persistencia

## 1. Contexto
El sistema de turnos médicos requiere transacciones ACID, integridad referencial estricta entre paciente, agenda y reserva, e índices compuestos para búsquedas por profesional y rango horario. El volumen estimado es alto pero acotado a un único bounded context. NB-00002 exige consistencia inmediata; RN-00004 prohíbe la superposición de turnos.

## 2. Decisión
Se adopta una base de datos relacional como almacenamiento principal del bounded context de turnos.

## 4. Alternativas consideradas
| Alternativa | Pros | Contras |
| --- | --- | --- |
| Base relacional | Transacciones ACID, restricciones declarativas, madurez del ecosistema | Costo operativo de gestión del esquema |
| Base documental | Flexibilidad de esquema, escala horizontal trivial | No garantiza integridad referencial; complica la regla de no superposición |
| Almacenamiento clave-valor | Latencia muy baja | Requiere reimplementar consistencia transaccional en aplicación |

## 5. Consecuencias positivas
- RN-00004 se materializa mediante restricción única compuesta a nivel de motor de base de datos.
- CU-00003 obtiene atomicidad sin lógica adicional en la capa de aplicación.

## 6. Consecuencias negativas
- Requiere un plan de migraciones versionado desde el inicio.
- Acopla el bounded context al modelo relacional; un cambio futuro implica reescribir el repositorio.

## 8. Métricas de validación
- Latencia p95 de CU-00003 menor a 200 ms con 50 turnos concurrentes.
- Cero superposiciones de turnos en pruebas de concurrencia de 08.
```

### 7.2 Ejemplo 2 — Fragmento de arquitectura de producto para un microservicio de pagos

Fragmento ilustrativo, no documento completo:

```markdown
# Arquitectura de producto — Microservicio de pagos

**Unidad de entrega:** {{Nombre-Unidad-Entrega}}
**Documento:** Arquitectura-Unidad-Entrega.md
**Versión:** 1.0
**Estado:** Propuesto
**Fecha:** 2026-05-17

## 2. Estilo arquitectónico
Bounded context independiente con Clean Architecture interna (Domain, Application, Infrastructure, API) y comunicación asincrónica con otros contextos vía bus de eventos. Alternativas descartadas: monolito modular (no permite deploy independiente exigido por NFR-00002) y servicio sin separación de capas (impide testear el dominio sin infraestructura).

## 3. Vista lógica
| Componente | Responsabilidad | Entradas | Salidas | Dependencias |
| --- | --- | --- | --- | --- |
| API de pagos | Expone endpoints REST de intención y confirmación | HTTP | Eventos de dominio | Application |
| Application | Orquesta commands y queries | Comandos validados | Eventos | Domain, Infrastructure |
| Domain | Reglas de negocio de pagos | DTOs internos | Entidades y eventos | Ninguna |
| Infrastructure | Persistencia y publicación de eventos | Entidades | Filas en base; mensajes en bus | Domain |

## 4. Vista de procesos
Cada confirmación de pago se procesa en una transacción local que incluye la actualización del agregado y la inserción del evento en una tabla outbox. Un proceso de publicación asincrónica drena la outbox al bus de eventos. Patrón saga coordina con el contexto de reservas mediante eventos de compensación.

## 7. Cross-cutting concerns
- Logging estructurado con identificador de correlación propagado desde el gateway.
- Tracing distribuido con identificadores de span propagados en headers y en metadatos de mensajes.
- Manejo de errores con problem+json RFC 7807; cada error declara un código estable.

## 8. Quality attributes
| NFR | Objetivo | Mecanismo | ADR |
| --- | --- | --- | --- |
| Latencia p95 confirmación | < 300 ms | métrica del servicio | ADR-00002 |
| Disponibilidad mensual | >= 99,9 % | SLO con error budget | ADR-00004 |
| Idempotencia de confirmación | 100 % de operaciones repetidas | clave de idempotencia + tabla de claves vistas | ADR-00005 |
```

Los dos fragmentos son ilustrativos. Cada unidad de entrega adapta el dominio respetando la estructura.

---

## 8. Prompt-snippet sugerido

```text
Sos un {{ESPECIALIDAD-VARIANTE}} responsable de redactar la arquitectura técnica de la unidad de entrega {{NOMBRE_UNIDAD_ENTREGA}}.

Insumos:
- PRODUCT-INTAKE: {{path}}
- Upstream: 00 (visión, restricciones), 01 (NB-XXXXX), 02 (CU, RN, modelo conceptual, RC), 04 (contratos de prompts si aplica).

A generar (según tipo {{TIPO}} de D8):
- Arquitectura-Unidad-Entrega.md con las cuatro vistas mínimas y NFR con métricas numéricas.
- Decisiones-Arquitectura.md como índice navegable de ADRs.
- Adrs/ADR-XXXXX-<Nombre>.md, uno por decisión, mínimo según §2.2. Crítico: archivos individuales, no consolidado.
- Modelo-Datos-Logico.md si `tiene_persistencia` de esta unidad de entrega es true.
- Flujo-Ejecucion.md si el tipo D8 tiene pipeline o motor de procesamiento.
- contratos-<area>.md por cada contrato externo según §2.2.
- Extensibilidad.md si el tipo D8 tiene puntos de extensión.
- README.md de la sección (recomendado).

Reglas de redacción: §4 de Rules-Arquitectura-Tecnica.md.
Nomenclatura: `ADR-XXXXX-<Nombre>.md` con guion medio `-v` (no `_v` ni `.v`); slug en Título-Con-Guiones estricto.
Convención crítica: cada ADR es un archivo individual bajo Adrs/. Prohibido consolidar todas las decisiones en un único archivo (corrección del antecedente Motor DSL).
Inmutabilidad: ADR aceptada no se edita; si la decisión cambia, se crea ADR-YY nueva que la deroga y la anterior pasa a `Superado por ADR-YY`; si cambia una parte, la enmienda y la anterior queda `Aceptado, enmendado por ADR-YY`.
Derogación (§3.7): una ADR vigente no veta un requisito posterior, y tampoco se la contradice en silencio. Con la ADR escrita, corré las cuatro búsquedas de §3.7 y completá la tabla de relación con ADR anteriores. Si deroga o enmienda, citá cada motivo de lo que cae y su tratamiento. Devolvé la ADR nueva siempre en `Propuesto`, con los datos del aviso de derogación, y no toques la anterior: la transición de estados la hace el orquestador.
Trazabilidad: cada ADR declara su `Origen del requisito` con su cita —NB, CU, RN o NFR si nace de la cadena upstream; el literal asentado, el registro de mesa o el hallazgo con su evidencia si no— y cita además las NB, CU, RN o NFR que toca, si existen; cada componente lista CU cubiertos.
Criterios de calidad: §6 de Rules-Arquitectura-Tecnica.md.

Restricciones: no introducir stacks concretos, productos comerciales ni protocolos del dominio fuente. Idioma rioplatense técnico, tildes correctas, sin emojis.

Salida: SDD/Docs/Unidades-Entrega/{{NOMBRE_UNIDAD_ENTREGA}}/05-Arquitectura-Tecnica/<estructura>.
```

Prompt-snippet de la vista de producto (se despacha una sola vez, al cierre del bucle de unidades de entrega, solo si el producto tiene más de una unidad de entrega):

```text
Sos un Arquitecto de Soluciones Senior (variante Arquitecto de Software Distribuido si la jerarquía implica comunicación entre unidades de entrega autónomos) responsable de redactar la vista de producto de {{NOMBRE_PRODUCTO}}.

Insumos:
- PRODUCT-MANIFEST: {{path}} (mapa de unidades de entrega, dependencias, nombres de código).
- Las arquitecturas de cada unidad de entrega ya generadas y aprobadas en Unidades-Entrega/<Nombre>/05-Arquitectura-Tecnica/.

A generar:
- Producto/Vista-Producto.md con las ocho secciones del §4.8.
- Producto/Contratos-Inter-Proyecto.md si los contratos que cruzan unidades de entrega son numerosos.
- Producto/Adrs/ADR-XXXXX-<Nombre>.md por cada decisión que afecte a más de una unidad de entrega.

Reglas: el mapa y el grafo reflejan el manifiesto sin divergencias; cada contrato inter-proyecto corresponde a una arista de dependencia; no duplicar la arquitectura interna de cada unidad de entrega, referenciarla.
Criterios de calidad: §6 de Rules-Arquitectura-Tecnica.md (criterios de nivel producto).

Salida: SDD/Docs/Producto/<estructura>.
```

---

## 9. Control de cambios

| Versión | Fecha | Descripción |
| --- | --- | --- |
| 1.0 | 2026-05-17 | Versión inicial de las reglas constructivas de la categoría 05. Establece la convención obligatoria de ADRs individuales bajo `Adrs/` como corrección del antecedente Motor DSL, define las cuatro vistas mínimas del documento maestro, las diez secciones obligatorias del ADR, las variantes por tipo D8 y los criterios de aceptación. |
| 1.1 | 2026-06-09 | Reformulación a solución más jerarquía (ST-05). La categoría 05 opera en dos niveles: por proyecto (bajo `Proyectos/<Nombre>/05-Arquitectura-Tecnica/`, con la variante §1.2 del D8 del proyecto, sin cambios respecto del template de tipo único) y de solución (bajo `Solucion/`). Se introduce la vista de solución `Vista-Solucion.md` con sus ocho secciones (§4.8): mapa de proyectos, grafo de dependencias, contratos inter-proyecto, decisiones de nivel solución, cross-cutting compartido, riesgos de integración y trazabilidad. Se agregan `Contratos-Inter-Proyecto.md` y `Solucion/Adrs/`. La vista de solución es obligatoria para soluciones de más de un proyecto y se omite en el caso degenerado de un proyecto. | Reformulación SDD |
| 1.2 | 2026-06-10 | Migración de referencias de intake al documento unificado SOLUTION-INTAKE (unificación de intake). | Migración SDD |
| 1.3 | 2026-07-26 | Se declara en §0 la frontera con la categoría 11: esta categoría documenta la arquitectura como decisión de diseño; el sistema como hecho consumado, con la ubicación de cada componente en el repositorio, lo documenta la categoría 11. Sin cambios de artefactos ni de gating.  Reformulación SDD |
| 1.4 | 2026-07-26 | Navegabilidad para lectores humanos: §4.1 y §6 exigen tabla de contenido en todo documento generado que supere las tres secciones de primer nivel, con enlaces ancla de primer y segundo nivel y excepción para documentos breves. Es el único cambio: no se altera la estructura obligatoria de los documentos, no se agregan artefactos ni carga narrativa. |
| 2.0 | 2026-07-28 | Normalización del versionado (framework 4.0). El archivo vivo pierde el sufijo de versión del nombre y pasa a declarar su versión en el campo `Versión` de su cabecera; el sufijo `-v<X.Y>.md` queda reservado a las copias archivadas en `_legacy/`. Se actualizan los patrones de nombre, los ejemplos, las cabeceras modelo, los anti-patrones y los criterios de aceptación de la categoría. Sube major porque la documentación generada con la nomenclatura anterior deja de cumplir. Deriva de la reformulación de D4 y D5 en el `README.md` del framework. |
| 3.0 | 2026-07-29 | Renombre de vocabulario normativo (framework 5.0). El nivel superior pasa de «solución» a **producto**, la unidad de compilación de «proyecto» a **proyecto de código**, y los cuatro planos de identidad del producto se separan en campos propios (`Nombre-Producto`, `Slug-Producto`, `Raiz-Codigo`, `Artefacto-Agrupacion`). Se declara el nivel de aplicación de la regla en su cabecera, según `Vocabulario-Rules.md` §4 R3. Sube major porque los identificadores y los nombres de artefacto cambian, y la documentación generada con la nomenclatura anterior deja de cumplir. |
| 3.1 | 2026-07-29 | Criterio de gobierno del glosario en §6. Sube minor: agrega criterios de aceptación verificables sin cambiar el conjunto de artefactos de la categoría ni ninguna invariante, y ninguna documentación ya emitida deja de cumplir por sí sola. Los tres criterios exigen que todo término que la categoría acuña o precisa y usa en más de uno de sus artefactos esté declarado en el glosario que le corresponde, que ninguna forma desnuda de un término polisémico quede sin resolver en un artefacto que se lee por secciones, y —criterio negativo— que ninguna polisemia con contextos disjuntos se reporte como defecto. Materializan `Vocabulario-Rules.md` §9 en la categoría. **Origen**: el audit verificaba «glosario sin contradicciones», que un glosario incompleto cumple trivialmente, y esta regla no mencionaba la palabra «glosario» ni una vez. |
| 3.2 | 2026-08-15 | La obligatoriedad del modelo lógico se condiciona sobre el proyecto de código y no sobre el tipo (intervención reportes 00 a 11). Las tres menciones del mismo artefacto decían tres cosas distintas: §2.1 condicionaba con «con almacenamiento» pegado al último de una lista de cinco tipos, §2.2 lo declaraba incondicional para `web-monolith`, y §6 y §7 preguntaban «si el tipo D8 exige persistencia», que es una condición sobre el tipo y no sobre el proyecto. Las cuatro pasan a leer el flag **`tiene_persistencia`** del proyecto de código, que `Master-Prompt.md` §4 ya deriva y cuyo impacto declarado ya era activar este artefacto. El defecto no era teórico: un `web-monolith` correctamente tipado, cuya persistencia vive completa en otro proyecto de código del mismo producto, incumplía la normativa, y las dos salidas disponibles para cumplir la letra —copiar el modelo ajeno o emitir un documento que remite— producían peor documentación que el incumplimiento. Sube **minor**: la condición nueva es más permisiva que la vigente y ninguna documentación ya emitida deja de cumplir. Origen: reporte `06`. Además, **§6 clasifica cada criterio de aceptación** como `[enumerable]` o `[interpretativo]`, con la nota que declara la política conservadora: ante la duda se marca interpretativo, porque declarar mecanizable lo que no lo es produce falsa confianza. Los enumerables son lo que la compuerta mecánica de `Master-Prompt.md` §10.0 debe cubrir. Origen adicional: reportes `09` y `10`. Se incorpora además el tratamiento de las obligaciones hacia una fase posterior que la comprobación del grafo de `Master-Prompt.md` §6 detectó al correrse sobre las doce reglas: las referencias afectadas se declaran con la forma de `Root-Rules.md` §12. |
| 4.0 | 2026-08-15 | **El nivel intermedio pasa a ser la unidad de entrega** (framework 8.0). La cabecera declara el nivel nuevo, la carpeta target pasa de `Proyectos/<Nombre-Proyecto-Codigo>/` a `Unidades-Entrega/<Nombre-Unidad-Entrega>/`, las variantes de §1.2 se seleccionan por `tipo_unidad_entrega` —que es el nombre nuevo de la variable D8, porque los ocho valores son formas de **entrega**— y la prosa normativa pasa a nombrar la unidad de entrega donde el referente era el nivel intermedio, conservándola donde el referente es la unidad de compilación. Sube **major**: cambia el nivel de aplicación de la categoría, su ruta de salida y el nombre de una variable bloqueante; la documentación generada con la versión anterior deja de cumplir. Origen: el pendiente declarado en `Vocabulario-Rules.md` §8 desde la 5.0, con la evidencia medida sobre tres destinos reales. |
| 4.1 | 2026-08-16 | Corrige la **ruta de salida** de su prompt de despacho de referencia, que seguía emitiendo a `SDD/Docs/Proyectos/{{NOMBRE_PROYECTO_CODIGO}}/` —el layout que la 8.0 reemplazó— y que además citaba un marcador que el contexto de despacho ya no define. Pasa a `SDD/Docs/Unidades-Entrega/{{NOMBRE_UNIDAD_ENTREGA}}/`. Corrige además las concordancias de género que la sustitución léxica de la 8.0 dejó al pasar «proyecto» a «unidad de entrega» (`Vocabulario-Rules.md` §9.5). Sube **patch**: ningún documento generado deja de cumplir. |
| 4.2 | 2026-08-16 | **Dos correcciones del mismo molde.** (1) La cabecera obligatoria de §4.1 declaraba `**Proyecto de código:**` cuando los documentos de esta categoría pertenecen a una **unidad de entrega**; pasa a `**Unidad de entrega:** {{Nombre-Unidad-Entrega}}`. Vivía dentro de un bloque de ejemplo cercado, que ningún barrido abría. (2) **§2.1 había renombrado el artefacto a `Arquitectura-Unidad-Entrega.md` y el renombre no se propagó dentro del propio archivo**: §4.2, el criterio de aceptación de §6, el ejemplo de §7 y los insumos de §5 seguían nombrando `Arquitectura-Proyecto-Codigo.md`. El criterio de aceptación es lo grave: **el audit verificaba la existencia del nombre viejo**, de modo que un documento generado con el nombre correcto lo habría reprobado. Sube **patch**. |
| 4.3 | 2026-08-16 | El prompt de despacho de referencia decía «de la **unidad de entrega** `{{NOMBRE_PROYECTO_CODIGO}}`»: la prosa se migró en la 8.0 y **el marcador no**, con lo cual la primera línea que el subagente lee nombra el nivel correcto con la variable del nivel anterior, que el contexto de despacho ya no define. Pasa a `{{NOMBRE_UNIDAD_ENTREGA}}`. Sube **patch**. |
| 4.4 | 2026-08-17 | Sus anti-patrones suman la columna **Detección**, con la marca `[enumerable]` o `[interpretativo]` que el método ya usaba en los criterios de aceptación: dice **quién puede aplicar el criterio** —la compuerta mecánica de `Master-Prompt.md` §10.0 los enumerables, el audit y el humano los interpretativos—. Sube **minor**: agrega información verificable a una tabla existente sin cambiar ningún criterio, ningún artefacto ni ningún gating. Índice: `Catalogo-De-Criterios.md`. |
| 4.5 | 2026-08-22 | **La familia `AG` se renumera al ancho de cinco dígitos** de `Root-Rules.md` §9.2, por el mapeo declarado y evaluado antes de aplicarse: los titulares de categoría toman `AG-00NN0`, el subagente de fase de la B2 toma **`AG-00031`** —la hermandad con el `03` queda escrita en el número—, `AG-ROOT` toma **`AG-00990`** en el bloque reservado a roles que no son de categoría, y el marcador de plantilla pasa a `AG-XXXXX`. Sube **minor**: cambia la forma de una cita y **ningún documento generado deja de cumplir por este archivo**. |
| 4.6 | 2026-09-13 | **§4.8 declara la clase de cada arista del grafo de dependencias** —referencia de proyecto o insumo de construcción, `Intake-Rules.md` §4— y el único generador de cada insumo, con un recuento por clase: una vista de producto que tenía un proyecto de otro ecosistema **tuvo que inventar la clase** para que su recuento cerrara. **Barrido del interior de la sección tocada**: el punto 2 pedía `tipo_unidad_entrega` D8 y `redistribuible` por proyecto de código, contra `Vocabulario-Rules.md` §2 y contra el inventario sin D8 de `Master-Prompt.md` §11, y pasa a pedir stack, solución de código y unidades que compone; y la aplicabilidad de §4.8 decía «más de una unidad de entrega» contra la tabla de §2.1 del mismo archivo, que dice «o más de un proyecto de código». Sube minor: la clase sin marca es la referencia de proyecto, de modo que una vista sin insumos cumple igual; el D8 por proyecto contradecía el modelo de dos ejes desde la 8.0. |
| 4.7 | 2026-12-11 | **§3.7 nueva: derogación y enmienda de una ADR** (framework 13.24, expediente `0005` del framework). La regla decía que una ADR aceptada se supera con otra y callaba lo demás: nada obligaba a la nueva a nombrar a la que dejaba sin vigencia, nada permitía ajustar una ADR relacionada sin reescribirla, y el motivo de la anterior se perdía. Medido en un destino: una ADR nueva, todavía `Propuesto` y ya implementada en una rama, contradecía a una vigente sin nombrarla; hubo que retirarla y emitir otra, que derogó a la contradicha y enmendó cuatro. §3.7 fija la cadena requisito → propuesta → ADR nueva → derogación; los dos verbos —*derogar*, cuya marca sigue siendo `Superado por ADR-YY`, y *enmendar*, con el calificador nuevo `enmendado por`, que lista una o más ADR—; qué pasa con una enmienda cuando cae la ADR que la hizo; las cuatro búsquedas que arman la tabla de relación; y los tres tratamientos del motivo de lo que cae. La ADR nueva nace siempre `Propuesto`, y la transición la hace el orquestador. **§3.3 y §4.3 punto 10 cambian la regla de inmutabilidad de forma explícita**: las ediciones permitidas a una ADR aceptada pasan de una a tres, las tres sobre el estado; el cuerpo sigue intocable. **§3.4 y el prompt de §8 admiten los cuatro orígenes del requisito** y dicen qué cuenta como motivación en cada uno. §4.1, §4.3, §4.6, §4.7, §5.5 y §6 lo llevan a la cabecera, a las secciones del ADR —que siguen siendo diez—, a dos tablas tipo, a tres anti-patrones `[enumerable]`, a las preguntas guía y a seis criterios de aceptación (cuatro `[enumerable]`). Sube **minor**: el estado `Superado por ADR-YY` no cambia de nombre; lo nuevo alcanza sólo a las ADR que llevan el renglón `Origen del requisito`, obligatorio desde esta versión; y ninguna ADR ya emitida deja de cumplir. |
