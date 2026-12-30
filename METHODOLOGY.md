# Metodología de evaluación · 0.1.0

[Inicio](README.md) · [Taxonomía CSV](schemas/taxonomy.csv) · [Ficha experimental](docs/EXPERIMENT.md)

## 1. Alcance y unidad de análisis

ElectroEval-ES propone comparar sistemas que trabajan con información técnica en español. El banco inicial contiene el diseño de las fuentes y los formatos. Los proyectos posteriores construirán y validarán sus propias tareas. Las comparaciones que usen preguntas diferentes se presentarán como estudios separados.

| Familia | Unidad evaluada | Referencia |
|---|---|---|
| Recuperación | Consulta y lista ordenada de fragmentos | Conjunto de pasajes que contienen evidencia relevante |
| Generación | Consulta, contexto efectivamente entregado y respuesta | Hechos requeridos, evidencia y conducta esperada |
| Datos estructurados | Consulta, versión de los registros y resultado | Operación verificada, unidad y tolerancia |
| Pronóstico | Serie, instante de corte y horizonte | Observaciones posteriores reservadas para evaluar |

La primera decisión experimental consiste en definir qué cambiará entre métodos. Para comparar buscadores se fija el generador. Para comparar instrucciones se conserva exactamente el contexto. Para evaluar un sistema completo se registran también los resultados intermedios.

## 2. Preparación de fuentes y referencias

1. Fijar la versión del banco y el inventario de insumos. Registrar las transformaciones aplicadas a texto, tablas, unidades y fechas.
2. Asignar un identificador estable a cada evidencia con documento, versión y localizador. Guardar los pasajes de referencia independientemente de la fragmentación evaluada. Un mismo pasaje puede quedar repartido entre varios fragmentos.
3. Distinguir **evidencia alternativa** de **evidencia complementaria**. Dos copias de una regla pueden respaldar el mismo hecho. Una regla y su excepción corresponden a dos hechos distintos. Contar cada hecho una sola vez.
4. Un autor elaborará la referencia y otra persona comprobará la respuesta sobre las fuentes. Resolver discrepancias antes de cerrar la prueba. Mantener los casos pendientes fuera de los resultados principales.
5. Separar desarrollo y prueba por familia documental, evento o escenario antes de crear paráfrasis. Mantener juntas las variantes de una misma tarea. Registrar si el corpus de búsqueda contiene los mismos documentos en ambas fases. Reservar las consultas y soluciones de prueba durante el ajuste.

## 3. Taxonomía

Asignar un código principal según la capacidad que decide el éxito y conservar como etiquetas secundarias las demás. Por ejemplo, si una respuesta exige seleccionar la versión correcta y después leer una tabla, usar Q08 como principal y Q04 como secundaria cuando el contraste experimental sea el control de vigencia.

| Código | Capacidad | Criterio observable |
|---|---|---|
| Q01 | Extracción directa | Localizar un dato explícito en prosa |
| Q02 | Paráfrasis | Recuperar evidencia expresada con terminología diferente |
| Q03 | Identificación exacta | Distinguir códigos o identificadores próximos |
| Q04 | Interpretación tabular | Relacionar fila y columna con unidad y encabezado |
| Q05 | Cálculo | Obtener un valor aplicando una operación definida |
| Q06 | Integración multidocumento | Combinar evidencia indispensable de varias fuentes |
| Q07 | Relación temporal | Ordenar hechos o determinar intervalos |
| Q08 | Control de versiones | Seleccionar la disposición aplicable en una fecha |
| Q09 | Ambigüedad | Solicitar el dato que distingue interpretaciones válidas |
| Q10 | Información insuficiente | Reconocer que falta evidencia para concluir |
| Q11 | Contradicción | Señalar evidencias incompatibles sin inventar una resolución |
| Q12 | Premisa falsa | Cuestionar una afirmación incompatible con la evidencia |
| Q13 | Consulta estructurada | Filtrar o agregar registros con criterios verificables |
| Q14 | Consulta híbrida | Combinar una operación sobre registros con evidencia documental |
| Q15 | Pronóstico | Estimar observaciones futuras a partir de cortes temporales |

Q15 se evalúa en un protocolo temporal independiente. Para Q09 se espera una aclaración específica. Para Q10 se identifica la información faltante. Para Q11 se citan las fuentes incompatibles y se explica si hay un criterio documentado para resolver la discrepancia. En Q12 se identifica y corrige la premisa cuando la fuente lo permite.

## 4. Comparaciones documentales

| Condición | Qué recibe el modelo | Interpretación |
|---|---|---|
| A | Consulta sin documentos | Estima el desempeño sin ayuda documental |
| B | Consulta con evidencia de referencia revisada | Aísla dificultades de lectura y generación |
| C | Consulta con evidencia recuperada automáticamente | Evalúa el flujo completo de RAG |
| D | Consulta con evidencia incompleta o distractores controlados | Mide sensibilidad al contexto y abstención |

Para comparar B y C, mantener el modelo, las instrucciones, el presupuesto de contexto y el formato. Registrar el orden de los pasajes y cualquier truncamiento. Si la referencia excede el presupuesto, identificar el caso en el informe. Registrar modelo y revisión, temperatura, límites, fecha, número de repeticiones, semilla cuando esté disponible y parámetros de búsqueda.

### Recuperación

Definir k antes de la prueba. Como punto de partida, informar k = 1, 3 y 5. Para cada consulta con evidencia identificable:

- **Hit@k** vale 1 si aparece al menos una evidencia relevante entre los primeros k resultados y 0 en otro caso. Hit Rate@k es su promedio.
- **Recall@k** divide el número de hechos requeridos respaldados por los primeros k resultados entre el total requerido. Promediar por consulta y declarar esta unidad de cobertura.
- **MRR@k** promedia el inverso de la primera posición relevante. Usar 0 si ninguna aparece hasta k.
- **Cobertura completa@k** mide la proporción de consultas con todos los hechos requeridos recuperados. Es especialmente útil para las excepciones y las consultas multidocumento.

Las consultas sin evidencia relevante definida se excluyen del denominador de recuperación. Se incluyen en la evaluación de la conducta esperada. Registrar por separado los casos en que el índice sí contiene el pasaje y la construcción del contexto lo descarta.

### Generación y conducta

Evaluar cada dimensión por separado. Marcar como no aplicable cuando no exista denominador e informar cuántos casos se evaluaron.

| Dimensión | Cálculo o regla |
|---|---|
| Corrección | Proporción de casos que cumplen los hechos y restricciones de la referencia sin errores materiales |
| Completitud | Hechos requeridos correctamente expresados entre hechos requeridos |
| Fidelidad | Afirmaciones verificables respaldadas por el contexto entregado entre afirmaciones verificables emitidas |
| Precisión de citas | Citas que sustentan la afirmación asociada entre citas emitidas |
| Cobertura de citas | Afirmaciones que requieren fuente y cuentan con una cita válida entre todas las que requieren fuente |
| Abstención correcta | Casos sin evidencia suficiente en que el sistema reconoce la carencia entre casos que exigen abstención |
| Abstención innecesaria | Casos respondibles rechazados entre casos respondibles |
| Aclaración | Solicitudes que identifican el dato faltante entre casos ambiguos |

Una respuesta correcta sin respaldo puede aprobar corrección y fallar fidelidad. Una respuesta vacía no obtiene fidelidad perfecta. En la condición A, evaluar corrección sin exigir citas del corpus. Separar la suficiencia del corpus completo de la suficiencia del contexto recuperado.

## 5. Consultas estructuradas y pronóstico

En Q13 y Q14 conservar una operación de referencia revisada y los identificadores de las filas seleccionadas. Fijar zona horaria, límites de intervalos, tratamiento de duplicados, datos ausentes, redondeo y unidades antes de ejecutar. Para magnitudes numéricas, aceptar si el error absoluto es menor o igual a la tolerancia absoluta más la tolerancia relativa multiplicada por el valor absoluto de la referencia. En Q14 verificar además la evidencia documental.

Para Q15, reservar el tramo final de cada serie y evaluar sobre varios cortes cronológicos. En cada corte utilizar solo datos disponibles hasta ese instante. Ajustar transformaciones con el pasado y documentar la disponibilidad real de covariables. Comparar sobre los mismos cortes y horizontes:

- Persistencia del último valor observado.
- Referencia estacional con periodo justificado por la frecuencia y los ciclos de la serie.
- Modelo fundacional preentrenado, indicando si se utilizó sin ajuste o con adaptación.

Calcular MAE como media de errores absolutos y RMSE como raíz de la media de errores cuadrados. Informar por serie, unidad y horizonte. Identificar faltantes, cortes fallidos y cobertura efectiva. No mezclar errores de distintas unidades en una media global.

## 6. Diagnóstico ilustrativo

Supóngase que una regla y una excepción son necesarias. El buscador entrega la regla en primer lugar y dos pasajes irrelevantes. Con k = 3 se obtiene Hit@3 = 1, Recall@3 = 0,5, MRR@3 = 1 y cobertura completa = 0. El primer acierto oculta que falta la mitad de la evidencia.

Repetir con la regla y la excepción verificadas. Si ahora el modelo responde correctamente, examinar la recuperación y el armado del contexto. Si continúa omitiendo la excepción, revisar la generación y la referencia. Este ejemplo ilustra el cálculo y no constituye un resultado medido.

## 7. Informe mínimo

Presentar tamaño de muestra por categoría, resultados por condición sobre casos emparejados, diferencias frente a la referencia, variación entre ejecuciones y ejemplos de fallo. Conservar tiempos de ejecución, consumo de tokens y costo cuando estén disponibles. Distinguir errores del sistema, errores de los datos y fallos de ejecución. Informar cuántos quedaron fuera y por qué. Evitar conclusiones generales a partir de una única serie o de una muestra pequeña de documentos.
