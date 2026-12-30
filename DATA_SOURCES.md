# Catálogo y procedencia

El [catálogo de portales](data/metadata/sources.csv) reúne cuatro páginas oficiales. El [inventario](data/metadata/resources.csv) registra 21 referencias externas y 22 documentos propios simulados. En [fuentes reales](corpus/real/README.md) se distingue entre PDF abierto y enlace identificado solo en el listado. La fecha de acceso se refiere al catálogo cuando el archivo no pudo abrirse. No se ha verificado la vigencia normativa. El registro catalog-1 identifica la ficha, no una edición oficial.

| ID | Punto de partida | Criterio de selección para la etapa II |
|---|---|---|
| S001 | [ICE · Informes anuales](https://apps.grupoice.com/CenceWeb/CenceDescargaArchivos.jsf?init=true&categoria=3&codigoTipoArchivo=3008) | Empezar con años consecutivos para contrastar tablas y periodos |
| S002 | [ICE · Eventos](https://apps.grupoice.com/CenceWeb/CenceDescargaArchivos.jsf?categoria=3&codigoTipoArchivo=3011&init=true) | Seleccionar informes con cronologías, potencias, duraciones y unidades |
| S003 | [ARESEP · Normativa eléctrica](https://aresep.go.cr/electricidad/normativa/) | Identificar procedimientos, modificaciones y correcciones relacionadas |

S004 corresponde a la [normativa técnica nacional](https://aresep.go.cr/electricidad/normativa/normativa-tecnica-nacional/). Si caduca un enlace, acudir al portal y verificar la edición antes de sustituirlo.

## Alta de un recurso

1. Registrar un identificador estable y la versión. Conservar las revisiones anteriores. Distinguir publicación, consulta y vigencia.
2. Para fuentes externas, anotar portal, enlace específico, autor institucional y fecha de acceso. Si solo se dispone de una referencia, usar el modo de acceso `reference`.
3. Para material simulado, registrar creador y método. Para variantes experimentales, incluir el recurso de origen y el cambio introducido.
4. Guardar el archivo de trabajo en `local/` si procede. Antes de incorporar cualquier archivo al repositorio, revisar su procedencia y documentar el alcance de uso. Cuando exista una copia verificable, guardar su huella SHA-256.
5. Verificar encabezados, unidades, notas, páginas y tablas contra el original. Registrar cualquier pérdida durante la extracción.

Los campos y los estados admitidos se describen en la [guía de formatos](schemas/README.md).
