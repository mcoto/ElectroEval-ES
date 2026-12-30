# DELVAC-MAN-002 · Catálogo de alarmas

> La Distribuidora Eléctrica del Valle Central (DELVAC) es una empresa ficticia, sin relación con ninguna empresa del sector eléctrico. Se crea exclusivamente con fines didácticos y de investigación.

**Operación · Edición 1.0 · Documento simulado**

### Alcance


Los códigos siguientes son etiquetas internas del simulador. Una alarma es una observación y puede formar parte de un evento sin demostrar que hubo una interrupción.

### Diccionario de señales

|Código|Descripción|Familia|
|---|---|---|
|COM-017|Ausencia de telemetría|Comunicación|
|COM-071|Desfase del reloj de origen|Tiempo|
|MED-017|Lectura fuera de rango|Medición|
|EST-024|Cambio de estado registrado|Estado|

### Agrupamiento


Se agrupan avisos consecutivos con el mismo activo y código mientras la separación sea inferior a 60 segundos. Se conservan el primer y el último instante y el número de avisos originales. A los 60 segundos comienza otro grupo.

### Calidad de la evidencia


Una alarma COM-017 mantiene desconocido el estado del suministro hasta cotejarlo con otra fuente. COM-071 exige conservar el tiempo original y el corregido en columnas separadas. La coincidencia del sufijo 017 entre familias no autoriza fusionar señales.
