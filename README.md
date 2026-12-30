<p align="center"><img src="assets/electroeval-es.png" width="540" alt="ElectroEval-ES"></p>

# ElectroEval-ES

**Banco de evaluación en español para modelos fundacionales aplicados al sector eléctrico**

[Metodología](METHODOLOGY.md) · [Origen](PROJECT_ORIGIN.md) · [Fuentes](DATA_SOURCES.md) · [Arquitectura](docs/ARCHITECTURE.md) · [Hoja de ruta](ROADMAP.md)

**0.5.0 · Etapa II · Banco documental**

> La Distribuidora Eléctrica del Valle Central (DELVAC) es una empresa ficticia, sin relación con ninguna empresa del sector eléctrico. Se crea exclusivamente con fines didácticos y de investigación.

[Perfil y reglas de simulación](docs/DELVAC.md) · [12 documentos de DELVAC](corpus/synthetic/README.md) · [10 variantes](corpus/experimental/README.md) · [21 referencias externas](corpus/real/README.md)

El paquete incluye los documentos simulados en Markdown y un [compendio en PDF](docs/DELVAC.pdf). Las fuentes oficiales se catalogan por enlace. El banco se entrega sin preguntas ni respuestas de evaluación. Los generadores y cuadernos se desarrollarán en etapas posteriores.

## Origen y propósito

En diciembre de 2026, Marvin Coto Jiménez concibió ElectroEval-ES como iniciativa personal durante la preparación de un curso de formación profesional sobre modelos fundacionales e inteligencia artificial generativa para el sector eléctrico. El diseño parte de casos de Costa Rica y admite incorporar documentación técnica en español de otros países.

Este repositorio documenta el diseño original y su evolución. El objetivo es que diferentes equipos puedan partir de una misma versión del banco, desarrollar experimentos independientes y comparar resultados sin perder la referencia a los documentos y datos utilizados.

## Qué se podrá evaluar

| Área | Experimento propuesto | Qué se medirá |
|---|---|---|
| Modelos de lenguaje | Comparar respuestas sin contexto, con un fragmento pertinente y con el documento completo | Exactitud, afirmaciones sin respaldo y latencia |
| Recuperación de información | Comparar búsqueda léxica, semántica e híbrida ante códigos técnicos y paráfrasis | Presencia y posición de la evidencia relevante |
| Generación aumentada por recuperación (RAG) | Variar la fragmentación, el solapamiento y los metadatos | Recuperación de condiciones, excepciones y referencias cruzadas |
| Respuestas verificables | Introducir información incompleta, ambigua o contradictoria | Fidelidad a las fuentes, calidad de las citas y abstención |
| Consultas estructuradas | Resolver consultas sobre eventos mediante documentos, Python, SQL o una combinación de métodos | Exactitud de los cálculos y selección de la fuente adecuada |
| Pronóstico | Comparar modelos preentrenados con persistencia y métodos estacionales | Error por serie, horizonte y periodo de prueba |

## Composición del banco inicial

| Colección | Contenido previsto | Uso experimental |
|---|---|---|
| Documentos reales | Informes de operación, eventos del sistema eléctrico, normativa y procedimientos | Analizar terminología, tablas, referencias y versiones reales |
| Documentos ficticios | Manuales, inventarios y procedimientos de una distribuidora simulada | Comprobar si el modelo utiliza información específica de la organización |
| Documentos experimentales | Variantes con excepciones, datos ausentes o contradicciones deliberadas | Aislar el efecto de un cambio y reproducir fallas |
| Registros estructurados | Eventos, alarmas, activos y órdenes de mantenimiento | Filtrar, agregar y contrastar datos con informes técnicos |
| Series temporales | Demanda y generación eléctrica | Evaluar pronósticos en ventanas temporales sucesivas |

Las fuentes iniciales de referencia incluyen los [informes anuales](https://apps.grupoice.com/CenceWeb/CenceDescargaArchivos.jsf?init=true&categoria=3&codigoTipoArchivo=3008) y los [informes de eventos](https://apps.grupoice.com/CenceWeb/CenceDescargaArchivos.jsf?init=true&categoria=3&codigoTipoArchivo=3011) de la División Operación y Control del Sistema Eléctrico del ICE, así como la [normativa de electricidad de la ARESEP](https://aresep.go.cr/electricidad/normativa/).

Cada recurso tendrá un identificador estable, procedencia, fecha, versión y condiciones de uso. Los materiales simulados se identificarán expresamente. Cuando corresponda, el catálogo remitirá a la fuente oficial para obtener el documento.

## Ejemplo de experimento

Una distribuidora ficticia actualiza su procedimiento de inspección de transformadores. La nueva versión modifica la frecuencia de inspección y mantiene una excepción para ciertos equipos. La excepción aparece en la página siguiente a la regla general.

El experimento consiste en mantener fijos el modelo y la consulta, y variar cómo se prepara y recupera la documentación.

1. Indexar ambas versiones del procedimiento mediante fragmentos de longitud fija.
2. Repetir la prueba con fragmentos organizados por sección.
3. Aplicar un filtro de vigencia y registrar qué fragmentos se recuperan.
4. Comprobar si la respuesta cita la versión aplicable, recoge la excepción y solicita el dato del equipo cuando resulta necesario.

Registrar la evidencia recuperada antes de generar la respuesta permite distinguir un error de búsqueda de un error de interpretación.

## Organización del repositorio

| Ruta | Contenido |
|---|---|
| `corpus/real/` | Catálogo de fuentes y documentos autorizados |
| `corpus/synthetic/` | Documentación de la empresa ficticia |
| `corpus/experimental/` | Variantes controladas y descripción de los cambios |
| `data/structured/` | Registros tabulares y diccionarios de datos |
| `data/timeseries/` | Series, unidades, frecuencias y periodos de observación |
| `schemas/` | Formatos comunes y reglas de validación |
| `src/` | Funciones reutilizables de Python |
| `notebooks/` | Plantillas para experimentos completos y demostraciones breves |
| `benchmarks/` | Futuras colecciones de preguntas, respuestas y evidencias verificadas |
| `docs/` | Metodología, procedencia e historial de versiones |

## Reproducibilidad y contribuciones

La primera versión del banco servirá como punto de partida común. Cada estudio deberá identificar la versión o el *commit* utilizado, los recursos seleccionados, el entorno de ejecución, los modelos, los parámetros y las métricas. Cuando se generen datos simulados, se registrarán el generador y la semilla aleatoria.

Las futuras colecciones de evaluación deberán distinguir los casos de desarrollo de los reservados para prueba. Cada pregunta se asociará con la evidencia esperada o con una justificación de por qué la información disponible resulta insuficiente.

Las adaptaciones académicas podrán evolucionar en repositorios independientes. Para distinguir el material de partida de los aportes posteriores, cada adaptación deberá documentar la versión de origen, la fecha de incorporación, los cambios, las personas responsables y las condiciones de reutilización. La integración de aportes en ElectroEval-ES se revisará por separado.

## Autoría, licencias y uso

**Concepción y diseño inicial** · Dr. Marvin Coto Jiménez, diciembre de 2026.

Las licencias del código, los documentos originales y los conjuntos de datos están pendientes de definición. Este documento no concede una licencia general de reutilización. Los materiales de terceros conservan sus condiciones de uso y sus créditos de origen.

Los casos simulados se destinan a investigación y formación. Para decisiones operativas o regulatorias se debe consultar la documentación oficial aplicable.

## Cómo citar el proyecto

> Coto Jiménez, M. (2026). *ElectroEval-ES. Banco de evaluación en español para modelos fundacionales aplicados al sector eléctrico* [Proyecto en desarrollo].

Al citar un experimento, añada la URL del repositorio y la versión o el identificador del *commit* consultado. Reconozca también las fuentes de datos y las contribuciones específicas utilizadas.

## Guía de trabajo

- Para incorporar un documento, consulte el [protocolo de fuentes](DATA_SOURCES.md) y el [inventario de recursos](data/metadata/resources.csv).
- Para diseñar una comparación, use la [ficha experimental](docs/EXPERIMENT.md) y la [taxonomía](schemas/taxonomy.csv).
- Para proponer una adaptación, revise las [condiciones de contribución](CONTRIBUTING.md) y el [estado de las licencias](LICENSE.md).
- Para identificar la versión, consulte el [historial](CHANGELOG.md) y la [ficha de citación](CITATION.cff).
