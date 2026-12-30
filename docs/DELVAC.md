# DELVAC · Guía de uso

> La Distribuidora Eléctrica del Valle Central (DELVAC) es una empresa ficticia, sin relación con ninguna empresa del sector eléctrico. Se crea exclusivamente con fines didácticos y de investigación.

El escenario representa una red imaginaria en contexto costarricense. Sus entidades, registros y plazos son simulados. Los datos nacionales se conservan en su propio universo. Se pueden contrastar curvas normalizadas o comparar definiciones indicando fecha y alcance. No sumar la demanda, usuarios o eventos de DELVAC a los totales oficiales. Ninguna disposición interna demuestra cumplimiento regulatorio.

## Selección del corpus

|Perfil|Selección por inventario|Uso|
|---|---|---|
|C1|real|Solo fuentes oficiales obtenidas por separado|
|C2|synthetic|Doce documentos de la empresa|
|C3|real y synthetic|Contraste de ámbitos, citando cada procedencia|
|C4|Una variante experimental y sus apoyos|Aislar una dificultad|
|C5|Las tres colecciones con control de escenarios|Medir interferencia de distractores|

C1, C3 y C5 requieren obtener antes los documentos reales autorizados. Filtrar por identificador, versión y escenario. Indexar únicamente el contenido de los archivos de la prueba. Excluir los README, el PDF compilado, este protocolo y las columnas de control. El campo transformation revela la intervención experimental. Los avisos de ficción se conservan en las copias para lectura. Si se excluyen de la indexación, registrar esa transformación y mantener el origen visible en la interfaz.

## Matriz de experimentos

Cada fila parte de la variante citada. Los apoyos se refieren a archivos DELVAC. Para el control, usar el documento original que figura en el inventario. El archivo de prueba y el de control se ejecutan por separado salvo indicación expresa.

|Variante|Apoyo de la prueba|Efecto controlado|
|---|---|---|
|EXP-001|Ninguno|Dos copias con la misma fecha y autoridad, sin criterio de precedencia.|
|EXP-002|Ninguno, usar el PDF con salto físico|Regla y excepción en páginas distintas del PDF.|
|EXP-003|Ninguno|Capacidad y marca únicamente en la tabla.|
|EXP-004|MAN-002|Permutación de dígitos y coincidencia parcial de sufijos.|
|EXP-005|INF-001, TEC-001 y PR-001|La cadena requiere INF-001, TEC-001 y PR-001.|
|EXP-006|Ninguno, excluir INF-002, INF-003 y EXP-008|Supresión de la restitución del grupo B. Evaluar aislado del original.|
|EXP-007|Ninguno|Distractores con vocabulario similar. Único registro objetivo en medio del lote.|
|EXP-008|INF-003 para contraste|Potencia y energía expresadas en unidades de distinta escala.|
|EXP-009|INF-001 y PR-001|La cifra depende de una exclusión en nota al pie.|
|EXP-010|Ninguno|Versión antigua con repeticiones y sustitución inequívoca.|

## Parámetros para la siguiente etapa

El [inventario maestro](../data/metadata/delvac_substations.csv) fija las 12 subestaciones, sus zonas y los totales por fila. La etapa III debe conservar las claves, la adscripción histórica de los tres activos y los registros de noviembre ya descritos. Generar solo el resto, sin duplicar ejemplos. Las zonas simétricas facilitan validar sumas y no constituyen una muestra estadística de redes reales.

En el caso EVT-2026-00127 hay dos grupos disjuntos y un solo evento. Conciliar la duración por grupo, los puntos-minuto acumulados y la energía en unidades consistentes. Antes de utilizar el expediente en investigaciones, revisar de forma independiente los supuestos técnicos y cerrar las referencias de prueba fuera del banco inicial.
