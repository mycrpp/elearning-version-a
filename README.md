# Término de contrato Wift: clientes en el momento justo + capacitación interna

Dos formatos a partir de la "Guía término de contrato Wift", con la estética de wift.cl:

- **Clientes:** información en el momento justo. 9 mensajes cortos (WhatsApp o correo) en los momentos clave del contrato, cada uno con una página de ayuda de 1 minuto, calculadoras y checklist. Demo: https://mycrpp.github.io/elearning-version-a/cliente/
- **Equipo interno:** el curso eLearning completo en Odoo. Demo: https://mycrpp.github.io/elearning-version-a/

Propuesta completa: https://claude.ai/artifact/LWbKuYeuTwyxgCBwbWP28Y

`cliente/momentos.json` tiene el texto de los 9 mensajes y sus páginas de ayuda.

---

## Capacitación interna (curso eLearning)

## Estructura

| Módulo | Lecciones | Cuestionario |
|---|---|---|
| 1. ¿Puedo terminar antes? | Los 4 requisitos · Renovar o comprar | 4 preguntas |
| 2. Paso a paso de la devolución | Los 5 pasos para devolver tu auto | 4 preguntas |
| 3. Preparación y revisión del auto | Cómo debe estar el auto · Lo que revisamos | 4 preguntas |
| 4. Si algo no está bien | Daños no registrados y kilómetros extra | 4 preguntas |
| 5. Las cuentas, claras | Pagos el día de la devolución · Lo que llega después | 4 preguntas |
| Material de apoyo | Guía completa en PDF | — |

8 lecciones, 20 preguntas con retroalimentación, 1 PDF. Unos 35 minutos.

## Archivos

- `index.html` + `wift.css` + `assets/`: la demo navegable (portada, módulos, lecciones, cuestionarios de una pregunta a la vez, avance guardado y asistente).
- `curso.json`: todo el contenido del curso. Edítalo y vuelve a cargar.
- `cargar_curso_odoo.py`: crea el curso en Odoo vía API (Odoo 16, 17 y 18), con su imagen de portada.
- `odoo/estilo_wift_elearning.scss`: el estilo Wift para el módulo eLearning de Odoo.
- `assets/portada-curso.png`: imagen de portada del curso (1920×1080).
- `guia_termino_contrato_wift.pdf`: la guía original.

## Llevarlo a Odoo con la misma estética

1. Instala **eLearning** desde Aplicaciones.
2. **Tema**: en el editor del sitio web, pestaña Tema, pon el color principal `#507182` y la fuente Inter.
3. **Estilo**: activa el modo desarrollador, ve a Sitio web > Sitio > Editor HTML/SCSS, abre `user_custom_rules.scss`, pega el contenido de `odoo/estilo_wift_elearning.scss` y guarda. Esto da los colores Wift a la cabecera, botones y cuestionarios, y el diseño de tarjetas, pasos y ejemplos dentro de las lecciones.
4. **Curso**: crea una API key (tu avatar > Mi perfil > Seguridad de la cuenta) y ejecuta:

```
python3 cargar_curso_odoo.py --url https://TU-EMPRESA.odoo.com --db TU-BASE --user TU-USUARIO --key TU-API-KEY
```

El curso queda sin publicar y solo para miembros invitados, para que lo revises en eLearning > Cursos. Agrega `--publish` para publicarlo directo.

Diferencias con la demo: en Odoo, los cuestionarios muestran todas las preguntas juntas (así funciona el módulo) y el botón del asistente se agrega aparte, como fragmento de código en el sitio.

## Asistente (chatbot)

La demo trae un botón "¿Dudas?". Sin servidor, responde con preguntas frecuentes que llevan a la lección correcta. Para conectarlo al chatbot de clientes (`servidor_chatbot.py`), abre la demo con `?chat=https://TU-SERVIDOR/api/chat`. El servidor tiene que permitir llamadas desde otro dominio (CORS).
