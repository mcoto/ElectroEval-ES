# Convenciones de intercambio

CSV en UTF-8 con encabezado, coma como separador y punto decimal. Fechas ISO 8601. Agregar la zona horaria a los registros con hora. Dejar en blanco campos no aplicables. Para permisos pendientes usar explícitamente `unknown`.

## Inventario de recursos

| Campos | Convención |
|---|---|
| resource_id, version | Clave conjunta única. Conservar el identificador entre revisiones, por ejemplo DELVAC-PR-001 y 2.0 |
| title, creator | Título completo y autoría o entidad responsable |
| origin | real, synthetic o experimental |
| kind | document, structured o timeseries |
| source_id, url | Enlace al catálogo de portales y dirección específica del original externo |
| publication_date, access_date | Publicación y consulta de fuentes externas |
| valid_from, valid_to | Intervalo de aplicación documentado, si existe |
| parent_id, transformation | Origen con versión y descripción de la modificación en recursos derivados |
| access_mode | reference, local o included |
| license | Identificador o referencia a condiciones específicas, o unknown |
| redistribution, commercial_use | allowed, restricted, denied o unknown de forma independiente |
| sha256 | Huella hexadecimal de 64 caracteres para el archivo disponible |
| review_status | pending, verified o excluded |

Una referencia sin archivo puede conservar su huella en blanco. Incorporar al paquete únicamente archivos con redistribución confirmada y condiciones cumplidas. Usar el mismo vocabulario de permisos para external_paid_use en el registro de aportes.

## Ampliación de la etapa II

organization identifica al emisor del escenario. scope distingue national y company. jurisdiction indica el contexto CR y simulation separa los recursos ficticios. path se completa para archivos locales. access_check admite pdf_opened, listing_only y local_checked. La revisión técnica permanece pendiente hasta validación independiente. La inclusión de documentos propios en el paquete de trabajo no implica autorización para redistribuirlos. Se registra parent_id como código@versión.

## Estudios posteriores

Los códigos de [taxonomía](taxonomy.csv) son estables. Una tarea tendrá identificador, categoría principal, etiquetas secundarias, partición, conducta esperada, hechos requeridos, evidencias con localizador, versión y revisión. Los resultados asociarán el identificador de tarea con el método, la configuración, la salida, las métricas y las incidencias. El inventario documental se mantiene separado de estas futuras anotaciones.
