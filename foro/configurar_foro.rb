# Configura el foro Discourse de EthicalPyme (identidad, colores, categorías, reglas).
# Es idempotente: se puede volver a correr después de cambiar textos.
#
# Uso, dentro del contenedor de Discourse y como usuario discourse:
#   FORO_ADMIN_EMAIL=<correo del administrador> FORO_ASSETS=<carpeta con marca.png y logo.png> \
#     bundle exec rails runner configurar_foro.rb
#
# marca.png y logo.png se generan desde marca.svg y logo.svg (ver README.md).

ADMIN_EMAIL = ENV.fetch("FORO_ADMIN_EMAIL")
ASSETS = ENV.fetch("FORO_ASSETS", __dir__)

admin = User.find_by_email(ADMIN_EMAIL) or raise "No existe una cuenta con FORO_ADMIN_EMAIL; regístrala primero en el foro"
sys = Discourse.system_user

# --- Identidad ---
SiteSetting.title = "Foro EthicalPyme"
SiteSetting.site_description = "Comunidad de pymes sobre ética, responsabilidad social y seguridad industrial."
SiteSetting.short_site_description = "Aprende de otras pymes"
SiteSetting.default_locale = "es"
SiteSetting.notification_email = ENV.fetch("FORO_NOTIFICATION_EMAIL", "noreply@ethicalpyme.org")

up = ->(path, type) { UploadCreator.new(File.open(path), File.basename(path), type: type).create_for(sys.id) }
mark = Upload.find_by(original_filename: "marca.png") || up.call(File.join(ASSETS, "marca.png"), "site_setting")
logo = Upload.find_by(original_filename: "logo.png") || up.call(File.join(ASSETS, "logo.png"), "site_setting")
SiteSetting.logo = logo
SiteSetting.logo_small = mark
SiteSetting.favicon = mark
SiteSetting.large_icon = mark
SiteSetting.apple_touch_icon = mark
SiteSetting.manifest_icon = mark
SiteSetting.opengraph_image = mark

# --- Colores del sitio (styles.css) ---
cs = ColorScheme.find_by(name: "EthicalPyme") || ColorScheme.create_from_base(name: "EthicalPyme", via_wizard: false)
{ "primary"=>"182d28", "secondary"=>"f7f6ef", "tertiary"=>"1d5a4b", "quaternary"=>"133e34",
  "header_background"=>"133e34", "header_primary"=>"daf397", "highlight"=>"daf397",
  "selected"=>"e8f0dc", "hover"=>"eef3e6", "success"=>"1d5a4b", "danger"=>"8a4b0f" }.each do |k,v|
  c = cs.colors.find { |x| x.name == k }
  c ? c.update!(hex: v) : cs.color_scheme_colors.create!(name: k, hex: v)
end
cs.save!
theme = Theme.find(SiteSetting.default_theme_id)
theme.update!(color_scheme_id: cs.id)

# --- Lectura pública, publicar con correo verificado; moderación de nuevos ---
SiteSetting.login_required = false
SiteSetting.must_approve_users = false
SiteSetting.approve_post_count = 2            # primeros 2 mensajes de usuarios nuevos van a revisión
SiteSetting.allow_uncategorized_topics = false
SiteSetting.enable_local_logins = true

# --- Respaldos diarios (conviene además una copia fuera del servidor) ---
SiteSetting.backup_frequency = 1
SiteSetting.maximum_backups = 7
SiteSetting.backup_location = "local"

# --- Categorías de foro.html ---
cats = [
  ["Seguridad industrial", "133e34", "Inspecciones de maquinaria, permisos de trabajo, EPP, prevención de accidentes y NOM de la STPS.", "¿Cómo organizan las inspecciones de maquinaria?"],
  ["Ética y responsabilidad social", "1d5a4b", "Códigos de conducta, gobernanza, derechos laborales y relación con la comunidad.", "¿Qué incluir en el primer código de conducta?"],
  ["Capacitación", "445b51", "Inducción de personal nuevo, constancias DC-3, planes y evidencias de capacitación.", "¿Cómo documentan la inducción de personal nuevo?"],
  ["Auditorías de clientes", "8a4b0f", "SMETA, auditorías de proveedores, cuestionarios ESG y evidencias que piden los clientes.", "¿Qué les pidieron en su primera auditoría SMETA?"],
  ["Medio ambiente", "6b8f2a", "Residuos peligrosos, consumo de agua y energía, permisos e indicadores ambientales.", "¿Con qué gestor de residuos peligrosos trabajan?"],
]
cats.each_with_index do |(name, color, desc, ejemplo), i|
  c = Category.find_by(name: name) || Category.create!(name: name, user: admin, color: color, text_color: "FFFFFF", position: i)
  c.update!(color: color, text_color: "FFFFFF", position: i)
  c.set_permissions(everyone: :full)
  c.save!
  body = "#{desc}\n\nEjemplo de tema: «#{ejemplo}»\n\nAntes de publicar, revisa las [reglas de participación](/guidelines)."
  if (p = c.topic&.first_post)
    PostRevisor.new(p).revise!(sys, { raw: body }, skip_validations: true, bypass_bump: true)
  end
end

# --- Reglas de participación (/guidelines) ---
reglas = <<~MD
  # Reglas de participación

  El foro de EthicalPyme es un espacio para que pymes, talleres y fábricas compartan experiencias sobre ética, responsabilidad social y seguridad industrial.

  - **Comparte experiencias, no datos personales** ni nombres de personas involucradas en un caso.
  - **Si quieres contar un incidente, publícalo como resumen anónimo**: sin nombres de personas, empresas identificables ni datos de contacto.
  - **Los moderadores pueden mover o cerrar temas y retirar datos identificables** sin previo aviso.
  - **Las respuestas del foro no sustituyen la asesoría legal** ni la consulta de fuentes oficiales (STPS, SEMARNAT, IMSS, etc.).
  - Trata a los demás con respeto. No se permite publicidad, spam ni ataques personales.
  - Los primeros mensajes de cada cuenta nueva los revisa un moderador antes de publicarse.

  Para leer el foro no necesitas cuenta. Para publicar debes registrarte y verificar tu correo.

  [Volver a EthicalPyme](https://ethicalpyme.org)
MD
gid = SiteSetting.guidelines_topic_id
if gid > 0 && (t = Topic.find_by(id: gid))
  PostRevisor.new(t.first_post).revise!(sys, { raw: reglas, title: "Reglas de participación" }, skip_validations: true, bypass_bump: true)
end

# --- Bienvenida ---
wid = SiteSetting.welcome_topic_id rescue 0
if wid.to_i > 0 && (t = Topic.find_by(id: wid))
  PostRevisor.new(t.first_post).revise!(sys, { title: "Bienvenida al foro de EthicalPyme", raw: <<~MD }, skip_validations: true, bypass_bump: true)
    Este foro es la comunidad de [EthicalPyme](https://ethicalpyme.org): un lugar para que pymes, talleres y fábricas aprendan unas de otras sobre seguridad industrial, ética, capacitación, auditorías de clientes y medio ambiente.

    **Cómo participar**
    1. Elige la categoría que mejor encaje con tu pregunta.
    2. Cuenta tu caso sin datos personales ni nombres de personas.
    3. Si alguien te ayudó, márcalo como solución o deja un ❤️.

    Lee las [reglas de participación](/guidelines) antes de publicar.
  MD
end

# --- Enlace de regreso al sitio en la barra lateral ---
unless SidebarSection.exists?(title: "EthicalPyme", public: true)
  s = SidebarSection.create!(title: "EthicalPyme", public: true, user: admin)
  [["Volver al sitio", "https://ethicalpyme.org"], ["Biblioteca", "https://ethicalpyme.org/biblioteca/"], ["Formatos descargables", "https://ethicalpyme.org/formatos.html"], ["Autoevaluación", "https://ethicalpyme.org/autoevaluacion.html"]].each_with_index do |(n,u),i|
    url = SidebarUrl.create!(name: n, value: u, icon: "link", external: true)
    SidebarSectionLink.create!(user: admin, linkable: url, sidebar_section: s, position: i)
  end
end

# Categorías creadas por Discourse al final de la lista
["General", "Sugerencias sobre el sitio"].each_with_index do |n, j|
  Category.find_by(name: n)&.update_column(:position, cats.size + j)
end
SiteSetting.fixed_category_positions = true

SiteSetting.wizard_enabled = false rescue nil
puts "OK categorias=#{Category.where(name: cats.map(&:first)).count} scheme=#{cs.id} logo=#{logo.id} guidelines=#{gid}"
