"""Genera el sitio estático de EthicalPyme.

Uso (desde la carpeta del proyecto):
    pip install python-docx openpyxl
    python scripts/build.py

Lee los documentos .md de la carpeta del proyecto y escribe el sitio en ./sitio
"""
import re
import shutil
import sys
import unicodedata
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import formatos as F  # noqa: E402

SCRIPTS = Path(__file__).resolve().parent
RAIZ = SCRIPTS.parent
SALIDA = RAIZ / "sitio"
NOMBRE = "EthicalPyme"
FORO_URL = "https://foro.ethicalpyme.org"

# ---------------------------------------------------------------------------
# Capítulos de la biblioteca
# tabla: (primera celda del encabezado, columnas, filas incluyendo encabezado)
# ---------------------------------------------------------------------------
CAPITULOS = [
    dict(archivo="1_Base Legal.md", slug="base-legal", titulo="Base legal", nivel="Nivel 1",
         tipo="Cumplimiento obligatorio",
         resumen="Leyes, reglamentos y normas oficiales del país. Es el piso mínimo no negociable: su incumplimiento genera multas, clausuras o sanciones.",
         tabla=("Área Legal en México", 3, 6),
         formatos=["guia-fuentes-oficiales"], quiz=("seguridad", "Seguridad industrial")),
    dict(archivo="2_Gobernanza Interna.md", slug="gobernanza-interna", titulo="Gobernanza interna", nivel="Nivel 2",
         tipo="Autorregulación",
         resumen="Políticas, reglas y controles que crea la propia empresa para ordenar su operación y prevenir riesgos antes de que escalen.",
         tabla=("Elemento de Gobernanza Interna", 3, 5),
         formatos=[], quiz=("gobernanza", "Gobernanza interna")),
    dict(archivo="3_Estándares Operativos y EHS.md", slug="estandares-operativos-ehs", titulo="Estándares operativos y EHS", nivel="Nivel 3",
         tipo="Sistemas certificables",
         resumen="Normas técnicas voluntarias para estandarizar la gestión ambiental, la seguridad industrial y la calidad de los procesos.",
         tabla=("Criterio", 3, 5),
         formatos=["permiso-alturas", "permiso-soldadura", "inspeccion-seguridad", "inventario-quimicos"], quiz=("seguridad", "Seguridad industrial")),
    dict(archivo="4_Estándares de Cadena de Suministro.md", slug="estandares-de-cadena-de-suministro", titulo="Cadena de suministro", nivel="Nivel 4",
         tipo="Requisitos comerciales",
         resumen="Códigos de conducta y evaluaciones que exigen los clientes globales. Voluntarios por ley, indispensables para ganar contratos.",
         tabla=("Estándar / Herramienta", 4, 6),
         formatos=["evidencias-clientes"], quiz=("clientes", "Preparación para clientes")),
    dict(archivo="5_Marcos ESG, Alianzas y Reporteo.md", slug="marcos-esg-alianzas-y-reporteo", titulo="Marcos ESG, alianzas y reporteo", nivel="Nivel 5",
         tipo="Estrategia y reputación",
         resumen="Compromisos públicos, distintivos e informes sobre el impacto ambiental, social y de gobernanza ante inversionistas y la sociedad.",
         tabla=("Instrumento", 4, 7),
         formatos=["indicadores-esg"], quiz=None),
    dict(archivo="Fuentes de informacion.md", slug="fuentes-de-informacion", titulo="Fuentes de información", nivel="Directorio",
         tipo="Portales y herramientas",
         resumen="Plataformas para reportar, bases de datos oficiales, comunidades y herramientas gratuitas para empezar sin presupuesto.",
         tabla=("Si necesitas...", 2, 6),
         formatos=["guia-fuentes-oficiales"], quiz=None, enlaces=True),
    dict(archivo="Ventaja Competitiva ESG.md", slug="ventaja-competitiva-esg", titulo="Ventaja competitiva ESG", nivel="Guía",
         tipo="Por qué conviene",
         resumen="Cómo el cumplimiento se convierte en acceso a clientes, mejor financiamiento, ahorro operativo y protección legal.",
         tabla=("Nivel Implementado", 2, 6),
         formatos=[], quiz=None),
]

ENLACES = [
    ("Leyes federales vigentes (Cámara de Diputados)", "https://www.diputados.gob.mx/LeyesBiblio/index.htm"),
    ("Diario Oficial de la Federación", "https://www.dof.gob.mx/"),
    ("Secretaría del Trabajo y Previsión Social (STPS)", "https://www.gob.mx/stps"),
    ("SEMARNAT", "https://www.gob.mx/semarnat"),
    ("PROFEPA", "https://www.gob.mx/profepa"),
    ("OIT · NORMLEX", "https://normlex.ilo.org/"),
    ("Estándares GRI", "https://www.globalreporting.org/"),
    ("IFRS · Normas de sostenibilidad (ISSB)", "https://www.ifrs.org/"),
    ("Pacto Mundial México", "https://www.pactomundial.org.mx/"),
    ("CEMEFI · Distintivo ESR", "https://www.cemefi.org/"),
    ("SME Climate Hub", "https://smeclimatehub.org/"),
    ("Sedex", "https://www.sedex.com/"),
    ("EcoVadis", "https://ecovadis.com/"),
    ("Responsible Business Alliance (RBA)", "https://www.responsiblebusiness.org/"),
    ("CDP", "https://www.cdp.net/"),
    ("openLCA", "https://www.openlca.org/"),
]

SUBETIQUETAS = {
    "Validez internacional", "Qué regula", "Impacto", "Qué es", "Qué son", "Beneficio clave",
    "Industrias", "Qué audita", "Mecanismo", "Cómo funciona", "Enfoque", "Conexión en México",
    "Alcance", "Qué evalúa",
}
INICIOS_DE_FRASE = {"Para", "Son", "Si", "De", "Portales", "Espacios", "Dependiendo", "Además", "Aunque", "La", "El"}

MENU = [
    ("index.html", "Inicio"),
    ("biblioteca/index.html", "Biblioteca"),
    ("formatos.html", "Formatos"),
    ("autoevaluacion.html", "Autoevaluación"),
    ("foro.html", "Foro"),
    ("acerca.html", "Acerca"),
]


def slugify(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return t[:60] or "seccion"


# ---------------------------------------------------------------------------
# Conversión de los documentos (texto plano con estructura implícita) a HTML
# ---------------------------------------------------------------------------
def convertir(texto, tabla=None):
    lineas = [l.strip() for l in texto.splitlines() if l.strip()]
    html, toc, usados = [], [], set()
    i, intro = 0, True

    def h2(t):
        base = slugify(re.sub(r"^\d+\.\s*", "", t))
        s, n = base, 2
        while s in usados:
            s, n = f"{base}-{n}", n + 1
        usados.add(s)
        toc.append((s, t))
        html.append(f'<h2 id="{s}">{escape(t)}</h2>')

    while i < len(lineas):
        l = lineas[i]
        es_titulo = False
        if tabla and l == tabla[0]:
            _, cols, filas = tabla
            celdas = lineas[i:i + cols * filas]
            cab = "".join(f'<th scope="col">{escape(c)}</th>' for c in celdas[:cols])
            cuerpo = ""
            for r in range(1, filas):
                fila = celdas[r * cols:(r + 1) * cols]
                cuerpo += "<tr>" + f'<th scope="row">{escape(fila[0])}</th>' + "".join(f"<td>{escape(c)}</td>" for c in fila[1:]) + "</tr>"
            html.append(f'<div class="table-wrap"><table><thead><tr>{cab}</tr></thead><tbody>{cuerpo}</tbody></table></div>')
            i += cols * filas
            continue
        if l.startswith(("—", "---")):
            html.append("<hr>")
            h2(l.lstrip("—-– ").strip())
            es_titulo = True
        elif re.match(r"^\d+\.\s", l) and len(l) < 110:
            h2(l)
            es_titulo = True
        elif len(l) < 80 and not l.endswith((".", ":")):
            h2(l)
            es_titulo = True
        elif l.endswith(":") and len(l) <= 80 and l.split()[0] not in INICIOS_DE_FRASE:
            html.append(f"<h3>{escape(l[:-1])}</h3>")
            es_titulo = True
        else:
            m = re.match(r"^([^:]{2,110}):\s+(.+)$", l)
            if m and not intro:
                etiqueta, resto = m.groups()
                clase = "sub" if etiqueta in SUBETIQUETAS else "item"
                html.append(f'<p class="{clase}"><strong>{escape(etiqueta)}:</strong> {escape(resto)}</p>')
            else:
                html.append(f'<p{" class=intro" if intro else ""}>{escape(l)}</p>')
        if es_titulo:
            intro = False
        i += 1
    return "\n".join(html), toc


# ---------------------------------------------------------------------------
# Plantilla común
# ---------------------------------------------------------------------------
def pagina(ruta, titulo, cuerpo, descripcion, scripts=()):
    nivel = ruta.count("/")
    base = "../" * nivel
    items = "".join(
        f'<li><a href="{base}{href}"{" aria-current=page" if (href == ruta or (href.startswith("biblioteca") and ruta.startswith("biblioteca"))) else ""}>{txt}</a></li>'
        for href, txt in MENU
    )
    capitulos = "".join(f'<li><a href="{base}biblioteca/{c["slug"]}.html">{escape(c["titulo"])}</a></li>' for c in CAPITULOS[:5])
    js = "".join(f'<script src="{base}assets/{s}" defer></script>' for s in ("app.js", *scripts))
    t = f"{titulo} | {NOMBRE}" if titulo != NOMBRE else f"{NOMBRE} | Ética, responsabilidad social y seguridad para pymes"
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(t)}</title>
<meta name="description" content="{escape(descripcion)}">
<meta property="og:title" content="{escape(t)}">
<meta property="og:description" content="{escape(descripcion)}">
<meta name="theme-color" content="#133e34">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/styles.css">
{js}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="site-header">
<nav class="wrap" aria-label="Menú principal">
<a class="brand" href="{base}index.html"><span class="brand-mark" aria-hidden="true">É</span>{NOMBRE}</a>
<button class="menu-toggle secondary" aria-expanded="false" aria-controls="menu">Menú</button>
<ul class="menu" id="menu">{items}</ul>
</nav>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="site-footer">
<div class="wrap footer-grid">
<div><h3>{NOMBRE}</h3><p>Proyecto sin fines de lucro con recursos gratuitos de ética, responsabilidad social y seguridad industrial para pymes.</p>
<p class="small">Consulta las fuentes oficiales para verificar la versión vigente de cada norma.</p>
<p><a href="{base}acerca.html">Acerca del proyecto</a> · <a href="{base}privacidad.html">Aviso de privacidad</a></p></div>
<div><h3>Biblioteca</h3><ul>{capitulos}</ul></div>
<div><h3>Herramientas</h3><ul><li><a href="{base}formatos.html">Formatos descargables</a></li><li><a href="{base}autoevaluacion.html">Autoevaluación</a></li><li><a href="{base}index.html#diagnostico-ia">Diagnóstico con IA</a></li><li><a href="{base}biblioteca/fuentes-de-informacion.html">Fuentes oficiales</a></li></ul></div>
</div>
</footer>
</body>
</html>
"""


def escribir(ruta, html):
    destino = SALIDA / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")


def tarjeta_formato(f, base=""):
    etiqueta = "Word" if f["tipo"] == "word" else "Excel"
    archivo = base + F.ruta_archivo(f)
    return f"""<article class="card">
<span class="tag {f['tipo']}">{etiqueta}</span>
<h3>{escape(f['titulo'])}</h3>
<p>{escape(f['resumen'])}</p>
<div class="actions"><a class="btn" href="{archivo}" download>Descargar {etiqueta}</a>
<button class="secondary" data-preview="{f['id']}" data-title="{escape(f['titulo'])}" data-file="{archivo}">Vista previa</button></div>
</article>"""


def dialogo_y_plantillas(lista):
    tpls = "".join(f'<template id="tpl-{f["id"]}">{F.vista_previa(f)}</template>' for f in lista)
    return f"""<dialog id="preview" aria-labelledby="preview-title">
<div class="dialog-head"><h2 id="preview-title">Vista previa</h2><div class="actions"><a class="btn" id="preview-download" href="#">Descargar</a><button class="secondary close">Cerrar</button></div></div>
<div class="dialog-body"></div>
</dialog>
{tpls}"""


# ---------------------------------------------------------------------------
# Páginas
# ---------------------------------------------------------------------------
def pagina_inicio():
    niveles = "".join(
        f"""<li class="level"><span class="num">{n}</span><div><h3><a href="biblioteca/{c['slug']}.html">{escape(c['titulo'])}</a></h3><p>{escape(sintesis)}</p></div><span class="kind">{escape(c['tipo'])}</span></li>"""
        for n, (c, sintesis) in enumerate(zip(CAPITULOS[:5], [
            "Lo que tienes que hacer por mandato del gobierno.",
            "Lo que decides exigir dentro de tu empresa.",
            "Cómo estructuras y certificas tus procesos operativos.",
            "Lo que tus clientes auditan en piso para comprarte.",
            "Cómo comunicas tu compromiso ante el mundo.",
        ]), start=1)
    )
    beneficios = [
        ("Acceso a clientes", "Corporativos automotrices, electrónicos y de retail piden auditorías RBA, SMETA o EcoVadis antes de firmar."),
        ("Mejor financiamiento", "Créditos verdes, mejores primas de seguro y más interés de inversionistas."),
        ("Protección legal", "Una política de integridad real es atenuante ante la ley, y los programas voluntarios reducen inspecciones."),
        ("Ahorro operativo", "Menos consumo de energía, agua y materiales, y menos accidentes y tiempos muertos."),
        ("Talento", "Las personas prefieren trabajar donde hay reglas claras, seguridad e igualdad."),
        ("Reputación", "Detectar problemas a tiempo evita crisis, clausuras y conflictos con la comunidad."),
    ]
    tarjetas = "".join(f'<article class="card"><h3>{t}</h3><p>{d}</p></article>' for t, d in beneficios)
    riesgos = ["Maquinaria con partes móviles", "Trabajo en alturas", "Corte y soldadura", "Uso de químicos", "Montacargas", "Espacios confinados", "Residuos peligrosos", "Personal subcontratado"]
    metas = ["Cumplir la ley", "Prevenir accidentes", "Pasar una auditoría de cliente", "Crear un código de ética", "Reportar indicadores ESG"]
    chk = lambda nombre, ops: "".join(f'<label><input type="checkbox" name="{nombre}" value="{o.lower()}"> {o}</label>' for o in ops)
    cuerpo = f"""
<div class="wrap">
<div class="hero">
<div>
<span class="eyebrow">Recursos gratuitos para pymes</span>
<h1>Ética y seguridad que se pueden aplicar</h1>
<p class="lead">Guías, formatos y autoevaluaciones para talleres, fábricas y pequeñas empresas que quieren cumplir la ley, cuidar a su gente y ganar clientes.</p>
<div class="actions"><a class="btn lime" href="autoevaluacion.html">Hacer la autoevaluación</a><a class="btn secondary" style="color:var(--paper);border-color:var(--paper)" href="formatos.html">Descargar formatos</a></div>
</div>
<div class="panel">
<h2 style="font-size:1.4rem">¿Por dónde empiezo?</h2>
<ol style="padding-left:1.2rem;margin:0">
<li><strong>Autoevalúate</strong> en 5 minutos y obtén tus prioridades.</li>
<li><strong>Descarga los formatos</strong> que te faltan y ponles tu logotipo.</li>
<li><strong>Consulta la biblioteca</strong> para entender qué te aplica.</li>
<li><strong>Arma tu plan</strong> con el diagnóstico con IA de esta página.</li>
</ol>
</div>
</div>

<section id="niveles">
<div class="section-head"><span class="eyebrow">El modelo</span><h2>Los 5 niveles de la ética empresarial</h2>
<p class="muted">Ordenados de lo estrictamente obligatorio a lo estratégico. Cada nivel se apoya en el anterior.</p></div>
<ol class="levels">{niveles}</ol>
<div class="scale" aria-hidden="true"><span>▲ Obligatorio</span><span>Estratégico ▼</span></div>
</section>

<section id="diagnostico-ia">
<div class="grid two">
<div>
<span class="eyebrow">Diagnóstico con IA</span>
<h2>Arma un plan inicial con la IA que prefieras</h2>
<p>Responde estas preguntas y copia el texto que se genera. Pégalo en ChatGPT, Claude, Gemini o cualquier asistente: te hará preguntas y te propondrá prioridades, responsables y un plan de seguimiento.</p>
<form id="diagnostico">
<div class="row">
<div class="field"><label for="pais">País</label><input type="text" id="pais" name="pais" value="México"></div>
<div class="field"><label for="tamano">Tamaño</label><select id="tamano" name="tamano"><option>1 a 10 personas</option><option selected>11 a 50 personas</option><option>51 a 250 personas</option><option>Más de 250 personas</option></select></div>
</div>
<div class="field"><label for="giro">Giro o actividad</label><input type="text" id="giro" name="giro" placeholder="Ej.: taller de maquinado de piezas automotrices"></div>
<fieldset style="border:0;padding:0;margin:0"><legend><strong>Procesos y riesgos presentes</strong></legend><div class="checks">{chk("riesgo", riesgos)}</div></fieldset>
<fieldset style="border:0;padding:0;margin:0"><legend><strong>¿Qué te interesa más?</strong></legend><div class="checks">{chk("meta", metas)}</div></fieldset>
</form>
<p class="small muted">Lo que escribas aquí no se envía a ningún lado. Revisa la respuesta de la IA con fuentes oficiales.</p>
</div>
<div class="panel" style="align-self:start;position:sticky;top:90px">
<label for="prompt">Texto para tu IA</label>
<textarea id="prompt" readonly style="min-height:320px;margin:.4rem 0 .8rem"></textarea>
<div class="actions"><button id="copy" type="button">Copiar texto</button><span id="copy-status" class="status" role="status"></span></div>
</div>
</div>
</section>

<section id="beneficios">
<div class="section-head"><span class="eyebrow">Ventaja competitiva</span><h2>Cumplir también es buen negocio</h2>
<p class="muted">Lo que antes se veía como gasto administrativo hoy abre puertas comerciales y financieras.</p></div>
<div class="grid">{tarjetas}</div>
<p style="margin-top:1.2rem"><a href="biblioteca/ventaja-competitiva-esg.html">Leer la guía completa de ventaja competitiva →</a></p>
</section>

<section id="ejemplo">
<div class="grid two">
<div><span class="eyebrow">Ejemplo de uso</span><h2>Una fábrica que empieza a soldar</h2>
<p>Una pequeña fábrica incorpora trabajos de soldadura. Consulta el capítulo de estándares operativos, revisa la vista previa del permiso de corte y soldadura, lo descarga en Word y le agrega su logotipo y sus contactos de emergencia.</p>
<p>Después hace la autoevaluación de seguridad industrial para ver qué más le falta y usa el diagnóstico con IA para armar su plan de 90 días.</p>
<div class="actions"><a class="btn" href="biblioteca/estandares-operativos-ehs.html">Ver el capítulo</a><a class="btn secondary" href="formatos.html">Ver los formatos</a></div></div>
<div class="card"><span class="eyebrow">Comunidad</span><h3>Foro de la comunidad</h3><p>Un espacio para que pymes compartan cómo organizan inspecciones, capacitaciones y su primer código de conducta, con moderadores del equipo.</p><div class="actions"><a class="btn secondary" href="foro.html">Conocer el foro</a></div></div>
</div>
</section>
</div>"""
    escribir("index.html", pagina("index.html", NOMBRE, cuerpo,
             "Guías, formatos y autoevaluaciones gratuitas de ética, responsabilidad social y seguridad industrial para pymes."))


def pagina_biblioteca():
    tarjetas = "".join(
        f"""<a class="card" href="{c['slug']}.html"><span class="eyebrow">{escape(c['nivel'])} · {escape(c['tipo'])}</span><h3>{escape(c['titulo'])}</h3><p>{escape(c['resumen'])}</p><span class="small">Leer capítulo →</span></a>"""
        for c in CAPITULOS
    )
    cuerpo = f"""<div class="wrap">
<section>
<div class="section-head"><span class="eyebrow">Biblioteca</span><h1>Todo lo que necesitas saber, por nivel</h1>
<p class="muted">Cinco capítulos que van de lo obligatorio a lo estratégico, un directorio de fuentes y una guía sobre la ventaja competitiva. Cada capítulo enlaza sus formatos y su autoevaluación.</p></div>
<div class="grid">{tarjetas}</div>
</section>
</div>"""
    escribir("biblioteca/index.html", pagina("biblioteca/index.html", "Biblioteca", cuerpo,
             "Capítulos sobre base legal, gobernanza interna, EHS, cadena de suministro y marcos ESG para pymes."))


def pagina_capitulo(idx, c):
    texto = (RAIZ / c["archivo"]).read_text(encoding="utf-8")
    contenido, toc = convertir(texto, c["tabla"])
    indice = "".join(f'<li><a href="#{s}">{escape(t)}</a></li>' for s, t in toc)
    recursos = ""
    forms = [f for f in F.FORMATOS if f["capitulo"] == c["slug"] or f["id"] in c["formatos"]]
    if forms or c["quiz"]:
        recursos = '<section class="no-print" style="border:0"><h2 id="recursos">Recursos de este capítulo</h2><div class="grid">'
        recursos += "".join(tarjeta_formato(f, "../") for f in forms)
        if c["quiz"]:
            recursos += f'<article class="card"><span class="tag">Autoevaluación</span><h3>{escape(c["quiz"][1])}</h3><p>Responde en 5 minutos y recibe tus próximos pasos.</p><div class="actions"><a class="btn" href="../autoevaluacion.html#{c["quiz"][0]}">Empezar</a></div></article>'
        recursos += "</div></section>"
        indice += '<li><a href="#recursos">Recursos de este capítulo</a></li>'
    enlaces = ""
    if c.get("enlaces"):
        lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{escape(n)}</a></li>' for n, u in ENLACES)
        enlaces = f'<h2 id="enlaces-directos">Enlaces directos</h2><ul class="grid" style="list-style:none;padding:0">{lis}</ul>'
        indice += '<li><a href="#enlaces-directos">Enlaces directos</a></li>'
    ant = CAPITULOS[idx - 1] if idx > 0 else None
    sig = CAPITULOS[idx + 1] if idx + 1 < len(CAPITULOS) else None
    pager = '<nav class="pager" aria-label="Capítulos">'
    pager += f'<a href="{ant["slug"]}.html"><small>← Anterior</small>{escape(ant["titulo"])}</a>' if ant else "<span></span>"
    pager += f'<a href="{sig["slug"]}.html" style="text-align:right"><small>Siguiente →</small>{escape(sig["titulo"])}</a>' if sig else "<span></span>"
    pager += "</nav>"
    plantillas = dialogo_y_plantillas(forms) if forms else ""
    cuerpo = f"""<div class="wrap">
<p class="breadcrumb"><a href="index.html">Biblioteca</a> / {escape(c['titulo'])}</p>
<div class="doc-layout">
<aside class="toc" aria-label="En esta página"><strong>En esta página</strong><ol>{indice}</ol></aside>
<article class="prose">
<span class="eyebrow">{escape(c['nivel'])} · {escape(c['tipo'])}</span>
<h1>{escape(c['titulo'])}</h1>
<p class="muted" style="font-size:1.1rem">{escape(c['resumen'])}</p>
<div class="callout warn small">Información de referencia con enfoque en México. Las leyes y normas cambian: confirma la versión vigente en la fuente oficial antes de aplicarla.</div>
{contenido}
{enlaces}
{recursos}
{pager}
</article>
</div>
</div>
{plantillas}"""
    escribir(f"biblioteca/{c['slug']}.html", pagina(f"biblioteca/{c['slug']}.html", c["titulo"], cuerpo, c["resumen"]))


def pagina_formatos():
    categorias = [
        ("alturas", "Trabajo en alturas", ("permiso-alturas",)),
        ("electricos", "Mantenimiento eléctrico y aislamiento", ("permiso-electrico", "registro-aislamiento")),
        ("confinados", "Espacios confinados", ("permiso-espacio-confinado",)),
        ("caliente", "Corte y soldadura", ("permiso-soldadura",)),
        ("quimicos", "Sustancias químicas", ("inventario-quimicos",)),
        ("mejora", "Inspecciones, incidentes y mejora", ("inspeccion-seguridad", "investigacion-incidente", "acciones-mejora")),
        ("indicadores", "Indicadores, auditorías y fuentes", ("indicadores-esg", "evidencias-clientes", "guia-fuentes-oficiales")),
    ]
    formatos = {f["id"]: f for f in F.FORMATOS}
    enlaces = "".join(f'<li><a href="#{slug}">{escape(nombre)}</a></li>' for slug, nombre, _ in categorias)
    grupos = "".join(
        f'<section aria-labelledby="{slug}"><h2 id="{slug}">{escape(nombre)}</h2>'
        f'<div class="grid">{"".join(tarjeta_formato(formatos[i]) for i in ids)}</div></section>'
        for slug, nombre, ids in categorias
    )
    cuerpo = f"""<div class="wrap">
<section>
<div class="section-head"><span class="eyebrow">Formatos</span><h1>Formatos listos para usar</h1>
<p class="muted">Descárgalos gratis, revisa la vista previa y personalízalos con tu logotipo, centro de trabajo, responsables y contactos internos de emergencia.</p></div>
<nav aria-label="Categorías de formatos"><ul>{enlaces}</ul></nav>
<p class="muted">Consulta el <a href="{F.MARCO_STPS}">marco normativo de la STPS</a> y adapta cada plantilla al análisis de riesgos y al procedimiento de tu centro de trabajo.</p>
</section>
{grupos}
</div>
{dialogo_y_plantillas(F.FORMATOS)}"""
    escribir("formatos.html", pagina("formatos.html", "Formatos descargables", cuerpo,
             "Permisos de alturas, soldadura, mantenimiento eléctrico y espacios confinados, más registros de seguridad, indicadores y mejora en Word y Excel."))


def pagina_autoevaluacion():
    cuerpo = """<div class="wrap">
<section>
<div class="section-head"><span class="eyebrow">Autoevaluación</span><h1>¿Qué tan preparada está tu empresa?</h1>
<p class="muted">Elige un tema y responde con honestidad. Al final verás un puntaje y una lista de próximos pasos con enlaces a la guía de cada punto. Tus respuestas no salen de tu navegador.</p></div>
<div class="tabs no-print" id="quiz-tabs" role="tablist">
<button type="button" role="tab" data-quiz="gobernanza" aria-selected="true">Gobernanza interna</button>
<button type="button" role="tab" data-quiz="seguridad" aria-selected="false">Seguridad industrial</button>
<button type="button" role="tab" data-quiz="clientes" aria-selected="false">Preparación para clientes</button>
</div>
<div id="quiz-root"><p>Cargando cuestionario…</p><noscript>Esta autoevaluación necesita JavaScript.</noscript></div>
</section>
<section>
<div class="card"><span class="eyebrow">Próximamente</span><h3>Reportes confidenciales</h3>
<p>En una siguiente etapa el portal permitirá reportar accidentes, malas prácticas, situaciones de ética y posibles despidos injustificados, de forma anónima o con un correo para seguimiento. Los reportes serán privados y solo se publicarán estadísticas agrupadas.</p></div>
</section>
</div>"""
    escribir("autoevaluacion.html", pagina("autoevaluacion.html", "Autoevaluación", cuerpo,
             "Cuestionarios gratuitos de gobernanza, seguridad industrial y preparación para auditorías de clientes.", ("autoevaluacion.js",)))


def pagina_foro():
    cats = [
        ("Seguridad industrial", "seguridad-industrial", 4, "¿Cómo organizan las inspecciones de maquinaria?"),
        ("Ética y responsabilidad social", "etica-y-responsabilidad-social", 5, "¿Qué incluir en el primer código de conducta?"),
        ("Capacitación", "capacitacion", 6, "¿Cómo documentan la inducción de personal nuevo?"),
        ("Auditorías de clientes", "auditorias-de-clientes", 7, "¿Qué les pidieron en su primera auditoría SMETA?"),
        ("Medio ambiente", "medio-ambiente", 8, "¿Con qué gestor de residuos peligrosos trabajan?"),
    ]
    tarjetas = "".join(
        f'<article class="card"><h3><a href="{FORO_URL}/c/{slug}/{cid}">{escape(n)}</a></h3>'
        f'<p class="muted">Tema de ejemplo: «{escape(t)}»</p>'
        f'<span class="tag count" data-foro-cat="{cid}"></span></article>'
        for n, slug, cid, t in cats)
    cuerpo = f"""<div class="wrap">
<section>
<div class="section-head"><span class="eyebrow">Foro</span><h1>Aprende de otras pymes</h1>
<p class="muted">El foro de EthicalPyme es de lectura pública. Para publicar necesitas registrarte y verificar tu correo.</p>
<div class="actions"><a class="btn" href="{FORO_URL}">Entrar al foro</a><a class="btn secondary" href="{FORO_URL}/guidelines">Leer las reglas</a></div></div>
<h2>Temas recientes</h2>
<div id="foro-temas" data-foro="{FORO_URL}" aria-live="polite"><p class="muted">Cargando los temas del foro…</p></div>
<div class="actions"><a class="btn secondary" href="{FORO_URL}/latest">Ver todos los temas</a></div>
</section>
<section>
<h2>Categorías</h2>
<div class="grid">{tarjetas}</div>
</section>
<section>
<div class="grid two">
<div><h2>Reglas de participación</h2>
<ul>
<li>Comparte experiencias, no datos personales ni nombres de personas involucradas en un caso.</li>
<li>Si quieres contar un incidente, publícalo como resumen anónimo.</li>
<li>Los moderadores pueden mover o cerrar temas y retirar datos identificables.</li>
<li>Las respuestas del foro no sustituyen la asesoría legal ni la consulta de fuentes oficiales.</li>
</ul></div>
<div class="callout" style="align-self:start"><h3>Otras comunidades</h3><p>Consulta la <a href="biblioteca/fuentes-de-informacion.html">lista de comunidades y foros</a> sobre EHS y responsabilidad social que ya existen.</p></div>
</div>
</section>
</div>"""
    escribir("foro.html", pagina("foro.html", "Foro", cuerpo, "Foro de pymes sobre ética, responsabilidad social y seguridad industrial.", ("foro.js",)))


def pagina_privacidad():
    cuerpo = """<div class="wrap"><section>
<h1>Aviso de privacidad</h1>
<p>EthicalPyme es un proyecto informativo sin fines de lucro. Este aviso describe cómo funcionan los recursos del portal público y qué información se publicará antes de habilitar cuentas y reportes.</p>
<h2>Formatos descargables</h2>
<p>Puedes descargar las plantillas Word y Excel sin registrarte. La información que añadas a tu copia, como logotipos, contactos o registros de incidentes, queda en el archivo que editas. Tu empresa controla dónde se guarda y con quién se comparte.</p>
<h2>Cuestionarios y diagnóstico con IA</h2>
<p>Las autoevaluaciones y la generación del prompt se procesan en tu navegador. El portal no recibe esas respuestas. Si copias y pegas el texto en un servicio de IA, ese proveedor procesa lo que le envías conforme a su propio aviso. Usa datos generales de la operación y omite información personal o confidencial.</p>
<h2>Navegación y alojamiento</h2>
<p>El código del portal público no instala cookies de seguimiento. El proveedor de alojamiento puede procesar datos técnicos como la dirección IP, la fecha de la solicitud y la página solicitada para entregar y proteger el sitio.</p>
<h2>Cuentas, foro y reportes</h2>
<p>El foro se prepara en el servidor. Esta versión pública no tiene registro de cuentas ni recibe reportes privados. Antes de habilitar funciones que recaben datos personales, se publicará el aviso aplicable en el punto de recolección. Ahí se indicarán la identidad y el domicilio del responsable, los datos y fines del tratamiento, las transferencias que apliquen y el canal para ejercer los derechos de acceso, rectificación, cancelación y oposición.</p>
<h2>Cambios al aviso</h2>
<p>Las actualizaciones se publicarán en esta página, enlazada desde el pie del portal.</p>
</section></div>"""
    escribir("privacidad.html", pagina("privacidad.html", "Aviso de privacidad", cuerpo,
             "Privacidad en formatos, cuestionarios, diagnóstico con IA, cuentas y reportes de EthicalPyme."))


def pagina_acerca():
    import markdown  # solo se usa aquí; está en las dependencias del README

    archivo = RAIZ / "Colaboradores.md"
    colaboradores = markdown.markdown(archivo.read_text(encoding="utf-8")) if archivo.exists() else ""
    cuerpo = f"""<div class="wrap"><section>
<span class="eyebrow">Acerca del proyecto</span>
<h1>De dónde surge {NOMBRE}</h1>
<p class="intro">{NOMBRE} nace como un proyecto escolar de la materia <strong>Ética y Responsabilidad Social</strong>. La pregunta de partida fue cómo llevar la ética, la responsabilidad social y la seguridad industrial a las pequeñas empresas, talleres y fábricas que no cuentan con un área especializada para atenderlas.</p>
<p>El equipo investigó la base legal, la gobernanza interna, los estándares operativos y de seguridad (EHS), los requisitos de la cadena de suministro y los marcos ESG. Con esos documentos se construyó el portal: una biblioteca por niveles, formatos descargables en Word y Excel, autoevaluaciones, un diagnóstico con inteligencia artificial y un foro para que las pymes aprendan unas de otras.</p>
<p>Es un proyecto sin fines de lucro. Todos los recursos son gratuitos y no sustituyen la asesoría legal ni la consulta de las fuentes oficiales.</p>
</section>
<section>
<h2>Hecho con apoyo de inteligencia artificial</h2>
<p>El proyecto se desarrolló con apoyo de herramientas de inteligencia artificial. Se usaron para organizar la investigación, redactar y revisar textos, generar los formatos descargables y programar el sitio y el foro. Las decisiones sobre el contenido y lo que se publica son del equipo.</p>
<p>Si encuentras un error o una norma desactualizada, avísanos en la categoría <a href="{FORO_URL}/c/sugerencias-sobre-el-sitio/1">Sugerencias sobre el sitio</a> del foro.</p>
</section>
<section id="colaboradores">
<h2>Colaboradores</h2>
{colaboradores}
</section></div>"""
    escribir("acerca.html", pagina("acerca.html", "Acerca del proyecto", cuerpo,
             "De dónde surge EthicalPyme: proyecto escolar de Ética y Responsabilidad Social, hecho con apoyo de inteligencia artificial."))


def pagina_404():
    cuerpo = """<div class="wrap"><section><h1>No encontramos esta página</h1><p>Puede que el enlace haya cambiado.</p><div class="actions"><a class="btn" href="/index.html">Ir al inicio</a><a class="btn secondary" href="/biblioteca/index.html">Ver la biblioteca</a></div></section></div>"""
    escribir("404.html", pagina("404.html", "Página no encontrada", cuerpo, "Página no encontrada"))


def main():
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    shutil.copytree(SCRIPTS / "static", SALIDA)
    for f in F.FORMATOS:
        F.generar(f, SALIDA)
    pagina_inicio()
    pagina_biblioteca()
    for i, c in enumerate(CAPITULOS):
        pagina_capitulo(i, c)
    pagina_formatos()
    pagina_autoevaluacion()
    pagina_foro()
    pagina_privacidad()
    pagina_acerca()
    pagina_404()
    n = sum(1 for _ in SALIDA.rglob("*") if _.is_file())
    print(f"Sitio generado en {SALIDA} ({n} archivos)")


if __name__ == "__main__":
    main()
