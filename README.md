# ethicalPyme

Portal "Ética en práctica": guía de ética, responsabilidad social y seguridad industrial para pymes, talleres y fábricas. Incluye una biblioteca por niveles, formatos descargables en Word y Excel, autoevaluaciones y un diagnóstico con IA.

## Estructura

- `*.md`: contenido fuente de la biblioteca y documentos de planeación.
- `scripts/`: generador del sitio (`build.py`, `formatos.py`) y archivos estáticos.
- `sitio/`: sitio estático generado, listo para publicar.

## Cómo generar el sitio

```bash
pip install markdown python-docx openpyxl
python scripts/build.py
```

Abre `sitio/index.html` para revisarlo. Para publicarlo en Cloudflare Pages usa `python scripts/build.py` como comando de compilación y `sitio` como carpeta de salida.

Más detalles en [Plan del sitio web.md](Plan%20del%20sitio%20web.md).
