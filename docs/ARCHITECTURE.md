# Arquitectura y trazabilidad

Cada estudio parte de una versión del banco y conserva su propio protocolo. El catálogo permite referenciar fuentes externas aunque el paquete no contenga los archivos.

```mermaid
flowchart TD
    A["Fuentes reales"] --> B["Inventario por versión"]
    C["Empresa simulada"] --> B
    C --> D["Variantes experimentales"]
    D --> B
    B --> E["Corpus documental"]
    B --> F["Registros y series"]
    E --> G["Estudio independiente"]
    F --> G
    G --> H["Referencias revisadas"]
    H --> I["Evaluación reproducible"]
    I --> J["Aportes autorizados"]
    J -.-> B
```

## Límites entre repositorios

| Espacio | Conserva | Intercambio |
|---|---|---|
| ElectroEval-ES personal | Diseño, versiones propias y recursos aprobados | Entrega una versión identificada con su inventario |
| Adaptación académica prevista | Copia autorizada, procedencia y cambios locales | Registra el commit de partida y revisa los aportes |
| Estudio individual | Preguntas, evidencias, código y resultados del equipo | Propone componentes concretos con créditos y permisos |
| Curso profesional | Material docente y selección autorizada | Registra el origen de cada recurso y sus adaptaciones |

## Ejemplo de trazabilidad

Una modificación de DELVAC-PR-001 conserva el código del procedimiento, incrementa su versión y registra el cambio. Las evidencias del estudio anterior siguen apuntando a la versión original. Si una nueva redacción modifica la respuesta correcta, se revisan las referencias afectadas antes de comparar los métodos.

Los directorios de trabajo local y los resultados reservados permanecen fuera de los paquetes de distribución. Antes de compartir una versión, comprobar el inventario real de archivos incluidos.
