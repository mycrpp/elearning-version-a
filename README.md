# Curso eLearning: ¿Quieres terminar tu contrato? (Wift)

Curso para Odoo eLearning (`website_slides`) generado a partir de la "Guía término de contrato Wift".

## Estructura

| Sección | Lecciones | Cuestionario |
|---|---|---|
| 1. ¿Puedo terminar antes? | Los 4 requisitos para terminar antes · Antes de decidir: renovar o comprar | 4 preguntas |
| 2. Paso a paso de la devolución | Los 5 pasos para devolver tu auto | 4 preguntas |
| 3. Preparación y revisión del auto | Cómo debe estar el auto el día de la devolución · Lo que revisamos | 4 preguntas |
| 4. Si algo no está bien | Daños no registrados y kilómetros extra | 4 preguntas |
| 5. Las cuentas, claras | Qué pasa con tus pagos el día de la devolución · Lo que puede llegar después | 4 preguntas |
| Material de apoyo | Guía completa en PDF (descargable, en vista previa) | — |

Total: 8 lecciones de texto, 5 cuestionarios (20 preguntas con retroalimentación), 1 PDF. Unos 35 minutos con los cuestionarios.

Demo navegable: `index.html` (lecciones y cuestionarios interactivos, se abre en cualquier navegador).

## Archivos

- `curso.json`: todo el contenido del curso (textos en HTML, preguntas, respuestas correctas y comentarios). Edítalo si quieres cambiar algo antes de cargar.
- `cargar_curso_odoo.py`: crea el curso en tu Odoo vía API (XML-RPC). Funciona con Odoo 16, 17 y 18.
- `guia_termino_contrato_wift.pdf`: la guía original, que se adjunta como lección descargable.

## Cómo cargarlo

1. En Odoo, instala **eLearning** desde Aplicaciones.
2. Crea una API key: tu avatar > Mi perfil > Seguridad de la cuenta > Nueva clave API.
3. Con los tres archivos en la misma carpeta, ejecuta:

```
python3 cargar_curso_odoo.py --url https://TU-EMPRESA.odoo.com --db TU-BASE --user TU-USUARIO --key TU-API-KEY
```

El curso queda **sin publicar** para que lo revises en eLearning > Cursos. Agrega `--publish` si quieres publicarlo directamente.

Nota: en Odoo Online la base de datos suele llamarse igual que el subdominio (por ejemplo `miempresa` para `miempresa.odoo.com`).

## Demo en línea

https://mycrpp.github.io/elearning-version-a/
