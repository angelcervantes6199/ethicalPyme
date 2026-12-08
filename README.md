# EthicalPyme

Portal sin fines de lucro de ética, responsabilidad social y seguridad industrial para pymes, talleres y fábricas. Incluye una biblioteca por niveles, formatos descargables en Word y Excel, autoevaluaciones y un diagnóstico con IA.

## Estructura

- `*.md`: contenido fuente de la biblioteca y documentos de planeación.
- `Colaboradores.md`: lista de colaboradores que aparece en la página «Acerca del proyecto» (`acerca.html`).
- `foro/`: configuración pública del foro Discourse.
- `scripts/`: generador del sitio (`build.py`, `formatos.py`) y archivos estáticos.
- `sitio/`: sitio estático generado, listo para publicar.

## Cómo generar el sitio

```bash
pip install markdown python-docx openpyxl
python scripts/build.py
```

Abre `sitio/index.html` para revisarlo.

Más detalles en [Plan del sitio web.md](Plan%20del%20sitio%20web.md).
