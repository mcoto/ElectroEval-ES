# Catálogo y procedencia

El [catálogo de portales](data/metadata/sources.csv) contiene tres puntos de partida identificados durante el diseño. El [inventario de recursos](data/metadata/resources.csv) solo contiene encabezados. La inclusión de un portal no acredita que sus documentos estén disponibles para redistribución.

| ID | Punto de partida | Criterio de selección para la etapa II |
|---|---|---|
| S001 | [ICE · Informes anuales](https://apps.grupoice.com/CenceWeb/CenceDescargaArchivos.jsf?init=true&categoria=3&codigoTipoArchivo=3008) | Empezar con años consecutivos para contrastar tablas y periodos |
| S002 | [ICE · Eventos](https://apps.grupoice.com/CenceWeb/CenceDescargaArchivos.jsf?categoria=3&codigoTipoArchivo=3011&init=true) | Seleccionar informes con cronologías, potencias, duraciones y unidades |
| S003 | [ARESEP · Normativa eléctrica](https://aresep.go.cr/electricidad/normativa/) | Identificar procedimientos, modificaciones y correcciones relacionadas |

## Alta de un recurso

1. Registrar un identificador estable y la versión. Conservar las revisiones anteriores. Distinguir publicación, consulta y vigencia.
2. Para fuentes externas, anotar portal, enlace específico, autor institucional y fecha de acceso. Si solo se dispone de una referencia, usar el modo de acceso `reference`.
3. Para material simulado, registrar creador y método. Para variantes experimentales, incluir el recurso de origen y el cambio introducido.
4. Guardar el archivo de trabajo en `local/` si procede. Antes de incorporar cualquier archivo al repositorio, revisar su procedencia y documentar el alcance de uso. Cuando exista una copia verificable, guardar su huella SHA-256.
5. Verificar encabezados, unidades, notas, páginas y tablas contra el original. Registrar cualquier pérdida durante la extracción.

Los campos y los estados admitidos se describen en la [guía de formatos](schemas/README.md).
