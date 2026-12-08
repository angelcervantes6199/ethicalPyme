# Plan del sitio web: Ética en práctica

Este plan convierte la propuesta del portal para pymes y el plan de alojamiento en un sitio público que ya se puede publicar. Corresponde a la primera etapa del plan de alojamiento (portada, biblioteca, prompt y descargas en Cloudflare Pages, sin costo). El foro, los reportes y las cuentas quedan preparados en la navegación y se activan en las etapas siguientes.

## Objetivo

Que una pyme, taller o fábrica entienda en pocos minutos qué le aplica en ética, responsabilidad social y seguridad industrial, descargue formatos listos para usar y sepa por dónde empezar.

## Mapa del sitio

| Página | Contenido | Origen |
|---|---|---|
| Inicio (`index.html`) | Presentación, los 5 niveles, diagnóstico con IA (arma un prompt según país, giro, tamaño y riesgos), beneficios y ejemplo de uso. | 0_Categorias, Ventaja Competitiva ESG, Propuesta |
| Biblioteca (`biblioteca/`) | Índice y una página por capítulo: 5 niveles, fuentes de información y ventaja competitiva. Cada página tiene índice lateral, tablas y recursos relacionados. | Los 8 documentos .md |
| Formatos (`formatos.html`) | 7 plantillas en Word y Excel con vista previa y descarga. Todas tienen espacios para logotipo, centro de trabajo, responsables y contactos de emergencia. | Propuesta, capítulos 1, 3, 4 y 5 |
| Autoevaluación (`autoevaluacion.html`) | 3 cuestionarios (gobernanza interna, seguridad industrial, preparación para clientes). Calculan un puntaje y recomiendan capítulos. Las respuestas no salen del navegador. | Capítulos 2, 3 y 4 |
| Foro (`foro.html`) | Categorías previstas y reglas de participación. Se conecta a Discourse en la etapa 2. | Propuesta, plan de alojamiento |
| Reportes y Mi cuenta | Se explican en Autoevaluación y Foro como "próximamente". Necesitan base de datos (Supabase, etapa 3). | Plan de alojamiento |

## Decisiones técnicas

- **Sitio estático** en HTML, CSS y JavaScript sin frameworks. Carga rápido, funciona sin servidor y se publica gratis en Cloudflare Pages.
- **Generador en Python** (`scripts/build.py`). Lee los .md de esta carpeta y produce la carpeta `sitio/`. Si editas un documento, vuelves a ejecutar el generador y la biblioteca se actualiza.
- **Formatos reales** en .docx y .xlsx generados con python-docx y openpyxl, a partir de la misma definición que alimenta las vistas previas.
- **Privacidad**: no hay formularios que envíen datos, cookies ni analítica en esta etapa.
- **Accesibilidad**: navegación con teclado, contraste suficiente, textos alternativos y diseño adaptable a celular.
- **Seguridad**: archivo `_headers` para Cloudflare Pages con cabeceras de seguridad básicas.

## Etapas

1. **Etapa 1 (este código)**: portada, biblioteca, formatos, autoevaluación y diagnóstico con IA. Costo US$0.
2. **Etapa 2**: foro en Discourse con moderadores. Se cambia el enlace de `foro.html` por el del foro.
3. **Etapa 3**: reportes anónimos y cuentas privadas con Supabase, cuando haya responsables y proceso de revisión.

## Cómo publicar

1. Instala Python 3 y ejecuta `pip install markdown python-docx openpyxl`.
2. Desde esta carpeta ejecuta `python scripts/build.py`.
3. Abre `sitio/index.html` para revisarlo.
4. En Cloudflare Pages, crea un proyecto y sube la carpeta `sitio/` (o conecta el repositorio y usa `python scripts/build.py` como comando de compilación y `sitio` como carpeta de salida).

## Pendientes antes del lanzamiento

- Revisar con un especialista los datos legales de los capítulos (artículos, vigencias y montos cambian).
- Definir el dominio y el nombre final.
- Añadir aviso de privacidad cuando se habiliten reportes y cuentas.
