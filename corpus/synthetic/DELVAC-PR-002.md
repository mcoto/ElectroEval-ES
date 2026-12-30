# DELVAC-PR-002 · Clasificación de interrupciones

> La Distribuidora Eléctrica del Valle Central (DELVAC) es una empresa ficticia, sin relación con ninguna empresa del sector eléctrico. Se crea exclusivamente con fines didácticos y de investigación.

**Calidad · Edición 1.0 · Documento simulado**

### Convención interna del ejercicio


La duración se calcula por tramo entre la pérdida confirmada del suministro y su restitución. El registro en segundos precede al redondeo. Las categorías siguientes se usan únicamente para analizar la muestra simulada.

### Categorías de duración

|Clase|Duración del tramo|Tratamiento|
|---|---|---|
|B|Menor que 180 s|Breve|
|I|Desde 180 hasta 600 s inclusive|Intermedia|
|P|Mayor que 600 s|Prolongada|
|U|Inicio o fin sin verificar|Pendiente|

### Restitución parcial


Separar grupos disjuntos de puntos con distinta hora de restitución. Para contar eventos, utilizar el identificador único. Para medir exposición, sumar los productos de puntos por minutos de cada tramo.

### Exclusiones


Una ausencia de telemetría sin confirmación de pérdida se excluye del conteo de interrupciones. La clase U se informa por separado y nunca se transforma en duración cero. Las clases no representan umbrales regulatorios.
