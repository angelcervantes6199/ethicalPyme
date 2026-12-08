# Foro EthicalPyme (Discourse)

Configuración del foro de la comunidad en `https://foro.ethicalpyme.org`, que es una instalación estándar de [Discourse](https://github.com/discourse/discourse_docker). En esta carpeta solo va lo que se puede publicar: textos, categorías, colores y logotipos. Las contraseñas, llaves, datos SMTP, `app.yml` y la información del servidor **no** se suben al repositorio (ver `.gitignore`).

## Contenido

| Archivo | Qué es |
|---|---|
| `configurar_foro.rb` | Script idempotente que aplica la identidad, el esquema de color, las 5 categorías, las reglas (`/guidelines`), el tema de bienvenida, la moderación de usuarios nuevos, los respaldos diarios y los enlaces al portal en la barra lateral. |
| `marca.svg` | Ícono «É» (favicon, ícono pequeño y de la app). |
| `logo.svg` | Logotipo del encabezado: «É EthicalPyme · Foro». |

Las categorías y reglas son las mismas que anuncia `sitio/foro.html` (`pagina_foro()` en `scripts/build.py`). Si cambian, hay que actualizar los dos lugares.

## Cómo aplicarlo

1. Registra en el foro la cuenta del administrador. El correo debe estar en `DISCOURSE_DEVELOPER_EMAILS` para que reciba el rol automáticamente.
2. Convierte los logotipos a PNG (la imagen de Discourse incluye ImageMagick):
   ```bash
   magick -background none -density 300 marca.svg -resize 512x512 marca.png
   magick -background none -density 300 logo.svg  -resize 1280x240 logo.png
   ```
3. Copia `configurar_foro.rb`, `marca.png` y `logo.png` a una carpeta que pueda leer el usuario `discourse` dentro del contenedor y ejecuta:
   ```bash
   cd /var/www/discourse
   FORO_ADMIN_EMAIL=<correo del administrador> FORO_ASSETS=<esa carpeta> \
     su discourse -c "bundle exec rails runner <esa carpeta>/configurar_foro.rb"
   ```
   La primera carga después de cambiar los colores tarda unos segundos, porque Discourse recompila las hojas de estilo.

## Pendiente antes de abrir el foro

- Aviso de privacidad del foro: quién es el responsable de los datos, para qué se usan, transferencias y canal para ejercer los derechos ARCO. Además, actualizar la sección «Cuentas, foro y reportes» de `privacidad.html`.
- Un segundo moderador.
- Una copia de los respaldos fuera del servidor.
