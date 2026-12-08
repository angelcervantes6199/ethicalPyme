# Plan de alojamiento y crecimiento del portal

Ética en práctica puede crecer por módulos. Cloudflare Pages aloja el contenido público, Discourse alojado gestiona el foro y Supabase se incorpora cuando el portal esté listo para recibir reportes y ofrecer cuentas privadas.

## Lanzamiento y presupuesto

| Etapa de referencia | Qué se habilita | Costo mensual base estimado | Acumulado estimado |
|---|---|---:|---:|
| Hasta el mes 3 | Cloudflare Pages para la portada, la biblioteca, el prompt y las descargas. | US$0 | US$0 |
| Hasta el mes 6 | Discourse alojado para categorías, hilos y moderación comunitaria. | US$0 | US$0 |
| Meses 7 a 12 | Supabase Pro para cuentas privadas, registro de incidentes y formularios anónimos. | US$25 | US$150 |

El escenario supone que Pages y Discourse se mantienen en sus planes gratuitos y que Supabase Pro se contrata durante seis meses. El dominio, los impuestos y el uso adicional se presupuestan aparte. Los meses son referencias para estimar el costo. La apertura del foro depende de contar con moderadores, y la de los reportes depende de contar con responsables, permisos de acceso y un proceso de revisión.

## Cómo crece cada módulo

| Módulo | Señal de crecimiento | Siguiente paso |
|---|---|---|
| Portal público | Crecen las descargas, el tamaño de los archivos o la frecuencia de publicación. | Medir uso y límites de despliegue. Automatizar la publicación desde el repositorio y evaluar almacenamiento de archivos si el volumen de plantillas lo justifica. |
| Foro | Aumentan los temas sin respuesta, el tiempo de revisión o la carga de los moderadores. | Incorporar moderadores de la comunidad, usar la cola de revisión y añadir un resumen periódico. Evaluar un plan superior si hacen falta más capacidades. |
| Cuentas y reportes | Aumentan las empresas activas, las consultas de reportes o el tamaño de la base. | Medir consumo y tiempos de respuesta. Optimizar consultas, ampliar capacidad cuando los datos lo justifiquen y comprobar la recuperación de base y adjuntos. |

## Operación con poco mantenimiento

- Mantener los Markdown y el código en el repositorio del proyecto. Publicar el contenido público desde ahí y conservar la configuración y los cambios de base de datos bajo control de versiones.
- Dar al equipo del foro permisos para moderar publicaciones. Reservar el acceso a reportes e informes privados al equipo que revisa casos.
- Empezar con controles automáticos para señalar spam y duplicados y con resúmenes para moderación. Las sanciones y las decisiones sobre casos sensibles requieren revisión humana.
- Mantener el acceso al foro y al registro privado separado al inicio. Evaluar el inicio de sesión común cuando las cuentas duplicadas sean una dificultad habitual para los usuarios.
- Revisar mensualmente el costo, los temas pendientes y el volumen de reportes. Mantener exportaciones de los datos y verificar que los respaldos se puedan restaurar.

## Fuentes para revisar planes y límites

- [Límites de Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/)
- [Planes de Discourse](https://www.discourse.org/pricing)
- [Precios de Supabase](https://supabase.com/pricing)
- [Respaldos de Supabase](https://supabase.com/docs/guides/platform/backups)
