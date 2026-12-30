# DELVAC-MAN-001 · Identificación de activos

> La Distribuidora Eléctrica del Valle Central (DELVAC) es una empresa ficticia, sin relación con ninguna empresa del sector eléctrico. Se crea exclusivamente con fines didácticos y de investigación.

**Activos · Edición 1.0 · Documento simulado**

### Claves y alcance


La subestación tiene una clave global SE seguida de tres dígitos. El circuito lleva la clave de su subestación y el sufijo C con dos dígitos. En Los Cipreses, SE-004-C03 identifica el circuito 03. La etiqueta C03 aislada no basta para localizarlo.

### Identificadores del escenario

|Entidad|Ejemplo|Alcance|
|---|---|---|
|Transformador|TR-00472|Global|
|Reconectador|REC-00125|Global|
|Evento|EVT-2026-00127|Año y consecutivo|
|Orden|OT-2026-00428|Año y consecutivo|

### Cambios de adscripción


Si un equipo cambia de circuito, conserva su código global. La relación con el circuito lleva fechas de inicio y fin. Una consulta histórica utiliza la relación existente en la fecha del evento.

### Importación de registros


Conservar ceros iniciales. Un registro sin subestación puede vincularse mediante una relación histórica inequívoca. Si hay dos coincidencias posibles, el vínculo queda pendiente de revisión.
