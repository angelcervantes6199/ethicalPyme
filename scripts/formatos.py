"""Definición de los formatos descargables.

Cada formato se describe una sola vez. A partir de esa descripción se generan
el archivo (Word o Excel) y la vista previa en HTML, para que siempre coincidan.
"""
from html import escape

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

VERDE = "133E34"
MARCO_STPS = "https://asinom.stps.gob.mx/centro/CentroMarcoNormativo.aspx"

ENCABEZADO = ["Empresa", "Centro de trabajo", "Área", "Elaboró", "Fecha", "Folio"]
CONTACTOS = [
    "Responsable de seguridad",
    "Brigada de primeros auxilios",
    "Brigada contra incendio",
    "Clínica u hospital más cercano",
    "Emergencias (911 en México)",
]

FORMATOS = [
    {
        "id": "permiso-alturas",
        "tipo": "word",
        "titulo": "Permiso de trabajo en alturas",
        "resumen": "Autoriza y controla tareas en escaleras, andamios, techos o plataformas, con verificaciones previas y cierre.",
        "capitulo": "estandares-operativos-ehs",
        "bloques": [
            ("campos", "Datos del trabajo", ["Descripción de la tarea", "Ubicación exacta", "Altura aproximada (m)", "Fecha y hora de inicio", "Fecha y hora de término", "Personal que ejecuta"]),
            ("lista", "Verificaciones antes de iniciar", [
                "El personal está capacitado y en condiciones físicas para trabajar en alturas",
                "Arnés de cuerpo completo y línea de vida inspeccionados, sin daños",
                "Punto de anclaje identificado y adecuado",
                "Escaleras, andamios o plataformas en buen estado y nivelados",
                "Área inferior delimitada y señalizada",
                "Herramientas sujetas para evitar caídas de objetos",
                "Condiciones del clima adecuadas (sin lluvia ni viento fuerte)",
                "Plan de rescate definido y comunicado",
            ]),
            ("texto", "Si alguna verificación es «No», el trabajo no debe iniciar hasta corregirla."),
            ("campos", "Trazabilidad de la inspección y del rescate", ["Folio del análisis de riesgos", "Identificación del equipo y registro de inspección", "Sistema de protección y referencia del anclaje", "Responsable y medio de comunicación para rescate", "Condiciones que obligan a suspender el trabajo"]),
            ("firmas", "Autorizaciones", ["Solicita", "Autoriza", "Responsable de seguridad"]),
            ("campos", "Cierre del permiso", ["Hora de término real", "Área limpia y sin riesgos (sí / no)", "Observaciones"]),
        ],
    },
    {
        "id": "permiso-soldadura",
        "tipo": "word",
        "titulo": "Permiso de corte y soldadura",
        "resumen": "Controla trabajos en caliente fuera de áreas designadas para prevenir incendios y lesiones.",
        "capitulo": "estandares-operativos-ehs",
        "bloques": [
            ("campos", "Datos del trabajo", ["Descripción de la tarea", "Ubicación exacta", "Equipo a utilizar (arco, oxicorte, esmeril)", "Fecha y hora de inicio", "Fecha y hora de término", "Personal que ejecuta"]),
            ("lista", "Verificaciones antes de iniciar", [
                "Materiales combustibles retirados o cubiertos con material no combustible",
                "Pisos, paredes y aberturas cercanas protegidos contra chispas",
                "Extintor adecuado y vigente al alcance",
                "Vigilante contra incendio asignado",
                "Ventilación o extracción adecuada para humos",
                "Cables, mangueras, reguladores y arrestaflamas inspeccionados",
                "Equipo de protección definido por el análisis de riesgos y verificado antes del inicio",
                "Recipientes o tuberías libres de residuos inflamables",
            ]),
            ("campos", "Vigilancia contra incendio", ["Nombre del vigilante", "Tiempo de vigilancia después de terminar (min)", "Hora de última revisión del área"]),
            ("campos", "Suspensión y cierre", ["Folio del análisis de riesgos", "Permisos relacionados", "Hora y motivo de suspensión, si aplica", "Resultado de la inspección final", "Nombre de quien recibe el área"]),
            ("firmas", "Autorizaciones", ["Solicita", "Autoriza", "Responsable de seguridad"]),
        ],
    },
    {
        "id": "inspeccion-seguridad",
        "tipo": "excel",
        "titulo": "Lista de inspección de seguridad",
        "resumen": "Recorrido mensual por áreas con hallazgos, acciones correctivas, responsables y fechas de cierre.",
        "capitulo": "estandares-operativos-ehs",
        "hoja": "Inspección",
        "columnas": [("Área", 16), ("Elemento a revisar", 38), ("Condición", 12), ("Hallazgo", 30), ("Acción correctiva", 30), ("Responsable", 18), ("Fecha compromiso", 15), ("Cerrado", 10)],
        "filas": [
            ["", e, "", "", "", "", "", ""] for e in [
                "Extintores vigentes, señalizados y sin obstrucción",
                "Salidas y rutas de evacuación despejadas",
                "Botiquín completo",
                "Señalización de seguridad visible",
                "Orden y limpieza",
                "Guardas y paros de emergencia en maquinaria",
                "Instalaciones eléctricas sin cables expuestos",
                "Almacenamiento de químicos etiquetado",
                "Uso de equipo de protección personal",
                "Escaleras y plataformas en buen estado",
            ]
        ],
        "validaciones": {"Condición": ["Correcto", "Corregir", "No aplica"], "Cerrado": ["Sí", "No"]},
    },
    {
        "id": "inventario-quimicos",
        "tipo": "excel",
        "titulo": "Inventario de químicos",
        "resumen": "Lista de productos químicos por área con su hoja de datos de seguridad, peligros y equipo de protección.",
        "capitulo": "estandares-operativos-ehs",
        "hoja": "Inventario",
        "columnas": [("No.", 6), ("Producto (nombre comercial)", 28), ("Fabricante o proveedor", 22), ("Uso", 20), ("Área", 14), ("Cantidad máxima", 12), ("Unidad", 9), ("Peligros (pictogramas)", 22), ("Hoja de datos de seguridad", 14), ("Enlace o ubicación de la hoja", 30), ("Equipo de protección", 22), ("Responsable", 18)],
        "filas": [[str(n), "", "", "", "", "", "", "", "", "", "", ""] for n in range(1, 16)],
        "ejemplo": ["1", "Producto ficticio (ejemplo)", "Proveedor", "Limpieza de piezas", "Mantenimiento", "20", "L", "Consultar HDS", "Solicitada", "Carpeta EHS / enlace del fabricante", "Definir según HDS y evaluación", "Jefe de mantenimiento"],
        "validaciones": {"Hoja de datos de seguridad": ["Sí", "No", "Solicitada"], "Unidad": ["L", "mL", "kg", "g", "pza"]},
    },
    {
        "id": "evidencias-clientes",
        "tipo": "excel",
        "titulo": "Lista de evidencias para auditorías de clientes",
        "resumen": "Prepara la carpeta para RBA, SMETA, EcoVadis u otras evaluaciones: qué documento se pide, dónde está y quién lo actualiza.",
        "capitulo": "estandares-de-cadena-de-suministro",
        "hoja": "Evidencias",
        "columnas": [("Pilar", 18), ("Evidencia", 46), ("¿La tenemos?", 13), ("Ubicación del archivo", 28), ("Responsable", 18), ("Vigencia", 13), ("Comentarios", 28)],
        "filas": [[p, e, "", "", "", "", ""] for p, e in [
            ("Trabajo", "Contratos individuales firmados"),
            ("Trabajo", "Registros de asistencia y horas extra"),
            ("Trabajo", "Recibos de nómina con pago de horas extra"),
            ("Trabajo", "Política de no cobro de cuotas de reclutamiento"),
            ("Trabajo", "Registro REPSE de contratistas y comprobantes de seguridad social"),
            ("Trabajo", "Política contra trabajo infantil y forzoso"),
            ("Salud y seguridad", "Actas de la Comisión de Seguridad e Higiene"),
            ("Salud y seguridad", "Análisis de riesgos por puesto"),
            ("Salud y seguridad", "Permisos de trabajo (alturas, soldadura)"),
            ("Salud y seguridad", "Registro de simulacros"),
            ("Salud y seguridad", "Constancias de capacitación"),
            ("Salud y seguridad", "Registro de accidentes e investigaciones"),
            ("Ambiente", "Permisos y licencias ambientales vigentes"),
            ("Ambiente", "Manifiestos de residuos peligrosos"),
            ("Ambiente", "Registro de consumo de energía y agua"),
            ("Ética", "Código de ética firmado por el personal"),
            ("Ética", "Canal de denuncia y registro de casos"),
            ("Ética", "Política anticorrupción y de regalos"),
            ("Ética", "Declaraciones de conflicto de interés"),
            ("Sistema de gestión", "Políticas firmadas por la dirección"),
            ("Sistema de gestión", "Responsables designados por tema"),
            ("Sistema de gestión", "Auditoría interna y plan de acciones correctivas"),
        ]],
        "validaciones": {"¿La tenemos?": ["Sí", "Parcial", "No"]},
    },
    {
        "id": "indicadores-esg",
        "tipo": "excel",
        "titulo": "Hoja de indicadores de energía, residuos y seguridad",
        "resumen": "Registro mensual de indicadores con unidad, responsable y fuente del dato, y total anual calculado.",
        "capitulo": "marcos-esg-alianzas-y-reporteo",
        "hoja": "Indicadores",
        "columnas": [("Indicador", 32), ("Unidad", 10), ("Responsable", 16), ("Fuente del dato", 22)] + [(m, 9) for m in ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]] + [("Total", 11)],
        "filas": [[i, u, "", f] + [""] * 12 + ["=SUM"] for i, u, f in [
            ("Energía eléctrica", "kWh", "Recibo de CFE"),
            ("Combustible líquido (por tipo)", "L", "Facturas"),
            ("Gas natural", "m³", "Facturas"),
            ("Agua", "m³", "Recibo de agua"),
            ("Residuos peligrosos", "kg", "Manifiestos"),
            ("Residuos no peligrosos", "kg", "Bitácora"),
            ("Residuos reciclados o vendidos", "kg", "Bitácora"),
            ("Horas trabajadas", "h", "Nómina"),
            ("Accidentes con incapacidad", "núm.", "Registro de accidentes"),
            ("Días perdidos por accidente", "días", "Incapacidades IMSS"),
            ("Casi accidentes reportados", "núm.", "Registro de incidentes"),
            ("Horas de capacitación", "h", "Listas de asistencia"),
            ("Inspecciones programadas", "núm.", "Programa de inspecciones"),
            ("Inspecciones realizadas", "núm.", "Registros de inspección"),
            ("Denuncias recibidas", "núm.", "Canal de denuncia"),
            ("Denuncias cerradas", "núm.", "Canal de denuncia"),
        ]],
    },
    {
        "id": "guia-fuentes-oficiales",
        "tipo": "word",
        "titulo": "Guía para localizar fuentes oficiales",
        "resumen": "Dónde verificar leyes, NOMs y obligaciones según el tema, y qué hacer si operas fuera de México.",
        "capitulo": "base-legal",
        "bloques": [
            ("texto", "Usa esta guía para confirmar la versión vigente de cada obligación antes de aplicarla. Anota la fecha de consulta: las normas cambian."),
            ("tabla", "Dónde buscar en México", ["Tema", "Qué buscar", "Fuente oficial", "Fecha de consulta"], [
                ["Leyes federales", "LFT, LGEEPA, LGPGIR, LGRA, LFPDPPP", "Cámara de Diputados (Leyes Federales Vigentes)", ""],
                ["Normas Oficiales Mexicanas", "NOM de STPS y SEMARNAT", "Diario Oficial de la Federación y SINEC", ""],
                ["Seguridad y salud", "NOM-019, NOM-002, NOM-035, NOM-030", "STPS", ""],
                ["Medio ambiente", "Permisos, residuos, Cédula de Operación Anual", "SEMARNAT y PROFEPA", ""],
                ["Accidentes de trabajo", "Avisos de accidente", "SIAAT (STPS) e IMSS", ""],
                ["Reglamentos locales", "Protección civil, uso de suelo, licencias", "Gobierno estatal y municipal", ""],
            ]),
            ("lista", "Si operas fuera de México", [
                "Identifica el ministerio de trabajo y el de medio ambiente de tu país",
                "Busca el diario o boletín oficial donde se publican las leyes",
                "Consulta los convenios de la OIT ratificados por tu país en NORMLEX",
                "Pregunta a tus clientes qué estándar internacional exigen",
            ]),
            ("campos", "Obligaciones que me aplican", ["Obligación 1 y fuente", "Obligación 2 y fuente", "Obligación 3 y fuente", "Responsable de dar seguimiento"]),
        ],
    },
]

# El catálogo comparte datos entre el archivo descargable y su vista previa.
FORMATOS += [
    {
        "id": "permiso-electrico", "tipo": "word",
        "titulo": "Permiso de mantenimiento eléctrico",
        "resumen": "Documenta la autorización, el equipo intervenido y la entrega del área a operación.",
        "capitulo": "estandares-operativos-ehs",
        "referencia": "NOM-029-STPS-2011",
        "bloques": [
            ("texto", "Úsalo con el plan y el procedimiento específico de la instalación. El alcance de esta plantilla es mantenimiento con la instalación desenergizada."),
            ("campos", "Alcance y vigencia", ["Equipo, circuito y ubicación", "Tensión nominal", "Folio del plan y diagrama aplicable", "Actividad y personal autorizado", "Fecha y hora de inicio y vencimiento"]),
            ("lista", "Verificaciones documentales previas", ["Personal autorizado y área delimitada", "Aislamiento y verificación de ausencia de tensión registrados por personal autorizado", "Equipo de protección y herramientas validados según la evaluación", "Plan de emergencia comunicado"]),
            ("campos", "Aislamiento y entrega", ["Folio del registro de aislamiento", "Responsable de verificar la condición segura", "Hora de entrega a operación", "Observaciones y trabajos pendientes"]),
            ("firmas", "Autorización y cierre", ["Responsable de mantenimiento", "Ejecutor autorizado", "Recibe el área"]),
        ],
    },
    {
        "id": "permiso-espacio-confinado", "tipo": "word",
        "titulo": "Autorización de ingreso a espacio confinado",
        "resumen": "Registra la clasificación del espacio, la vigilancia, los accesos y las mediciones atmosféricas.",
        "capitulo": "estandares-operativos-ehs",
        "referencia": "NOM-033-STPS-2015",
        "bloques": [
            ("texto", "El responsable debe aprobar el análisis de riesgos, los criterios de ingreso y el plan de rescate del espacio antes de autorizar el trabajo."),
            ("campos", "Identificación y vigencia", ["Espacio y ubicación", "Clasificación y folio del análisis de riesgos", "Trabajo autorizado", "Inicio y vencimiento", "Vigía y medio de comunicación", "Folio del plan de rescate y responsable"]),
            ("lista", "Controles previos al ingreso", ["Aislamiento, delimitación y controles revisados", "Mediciones y criterios de aceptación validados por el responsable", "Vigilancia, comunicación y recursos de rescate confirmados"]),
            ("tabla", "Registro de mediciones", ["Hora y punto", "Analito y unidad", "Lectura y criterio", "Instrumento", "Responsable"], [[""] * 5 for _ in range(4)]),
            ("tabla", "Registro de accesos", ["Persona", "Entrada", "Salida", "Permanencia"], [[""] * 4 for _ in range(4)]),
            ("campos", "Cierre", ["Hora de cierre o suspensión y motivo", "Personal contabilizado", "Observaciones para revalidación"]),
            ("firmas", "Autorización y cierre", ["Responsable de los trabajos", "Vigía", "Autoriza"]),
        ],
    },
    {
        "id": "registro-aislamiento", "tipo": "excel",
        "titulo": "Registro de aislamiento de energías",
        "resumen": "Relaciona cada fuente de energía y punto de aislamiento con el responsable y el permiso.",
        "capitulo": "estandares-operativos-ehs",
        "referencia": "NOM-004-STPS-1999 y NOM-029-STPS-2011, según la actividad",
        "hoja": "Aislamiento",
        "columnas": [("Folio de permiso", 18), ("Equipo y ubicación", 25), ("Tipo de energía", 19), ("Punto de aislamiento", 25), ("Identificación del bloqueo", 22), ("Resultado de verificación", 26), ("Responsable", 20), ("Fecha y hora de aplicación", 23), ("Fecha y hora de liberación", 23), ("Entrega a operación", 23)],
        "filas": [[""] * 10 for _ in range(15)],
        "nota": "Registra un punto por fila conforme al procedimiento del centro de trabajo. El registro documenta los controles aplicados por personal autorizado.",
    },
    {
        "id": "investigacion-incidente", "tipo": "word",
        "titulo": "Investigación de incidentes y causa raíz",
        "resumen": "Ordena la evidencia, la cronología y las acciones después de un incidente o casi accidente.",
        "capitulo": "estandares-operativos-ehs",
        "referencia": "NOM-019-STPS-2011 y NOM-030-STPS-2009",
        "bloques": [
            ("texto", "Conserva el registro con acceso restringido. Verifica por separado los avisos oficiales que correspondan."),
            ("campos", "Datos iniciales", ["Fecha y hora", "Centro de trabajo y área", "Tipo de incidente", "Actividad", "Consecuencias observadas", "Medidas inmediatas"]),
            ("tabla", "Cronología y evidencias", ["Fecha y hora", "Hecho observado", "Referencia de evidencia"], [[""] * 3 for _ in range(4)]),
            ("campos", "Análisis", ["Factores contribuyentes", "Barreras ausentes o que fallaron", "Causa raíz sustentada", "Información pendiente de verificar"]),
            ("tabla", "Acciones y seguimiento", ["Acción", "Responsable", "Fecha límite", "Evidencia esperada", "Folio de mejora"], [[""] * 5 for _ in range(4)]),
            ("firmas", "Revisión", ["Equipo investigador", "Responsable de seguimiento"]),
        ],
    },
    {
        "id": "acciones-mejora", "tipo": "excel",
        "titulo": "Registro de acciones correctivas y de mejora",
        "resumen": "Vincula los hallazgos con responsables, plazos, evidencias y verificación de eficacia.",
        "capitulo": "estandares-operativos-ehs",
        "referencia": "NOM-030-STPS-2009",
        "hoja": "Acciones",
        "columnas": [("Folio", 12), ("Origen o folio asociado", 25), ("Área", 16), ("Hallazgo", 30), ("Causa", 26), ("Acción", 32), ("Prioridad", 14), ("Responsable", 20), ("Fecha compromiso", 18), ("Estado", 18), ("Fecha de cierre", 16), ("Evidencia", 24), ("Fecha de verificación", 19), ("Eficacia", 17), ("Verificó", 18)],
        "filas": [[""] * 15 for _ in range(20)],
        "validaciones": {"Estado": ["Abierta", "En curso", "Implementada", "Cerrada", "Reabierta"], "Prioridad": ["Alta", "Media", "Baja"], "Eficacia": ["Pendiente", "Eficaz", "No eficaz"]},
        "nota": "Registra una acción por fila. Cierra el folio una vez documentadas la ejecución y la verificación de eficacia.",
    },
]

REFERENCIAS = {
    "permiso-alturas": "NOM-009-STPS-2011",
    "permiso-soldadura": "NOM-027-STPS-2008",
    "inspeccion-seguridad": "NOM-019-STPS-2011 y NOM-030-STPS-2009",
    "inventario-quimicos": "NOM-018-STPS-2015",
}
for formato in FORMATOS:
    if formato["id"] in REFERENCIAS:
        formato["referencia"] = REFERENCIAS[formato["id"]]
    if formato["id"] == "inspeccion-seguridad":
        formato["columnas"] += [("Prioridad", 14), ("Folio de acción", 17), ("Evidencia de cierre", 25), ("Fecha de cierre", 18)]
        formato["validaciones"]["Prioridad"] = ["Alta", "Media", "Baja"]
    if formato["id"] == "inventario-quimicos":
        formato["columnas"] += [("Fecha o revisión de la HDS", 21), ("Fecha de verificación", 20), ("Ubicación de almacenamiento", 26)]
        formato["nota"] = "Sustituye la fila de ejemplo. Verifica que la HDS corresponda al producto y a su fabricante o proveedor."
    if formato["id"] == "evidencias-clientes":
        formato["columnas"] += [("Requisito del cliente", 26), ("Fecha de revisión", 18), ("Folio de acción", 16)]
    if formato["id"] == "indicadores-esg":
        formato["columnas"] += [("Meta anual", 13), ("Acción o folio asociado", 24)]
        formato["nota"] = "Registra el mismo alcance y unidad cada mes. Deja en blanco los meses sin dato y captura cero cuando esté confirmado. Revisa cuántos meses tienen dato antes de comparar el total con la meta."
        formato["columnas"].append(("Meses con dato", 16))
        formato["filas"] = [fila + ["", "", "=COUNT_MONTHS"] for fila in formato["filas"]]


# ---------- Word ----------

def _sombrear(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def _titulo_seccion(doc, texto):
    p = doc.add_paragraph()
    r = p.add_run(texto)
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor.from_string(VERDE)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)


def _tabla(doc, encabezados, filas, anchos=None):
    t = doc.add_table(rows=1, cols=len(encabezados))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(encabezados):
        c = t.rows[0].cells[i]
        c.text = ""
        run = c.paragraphs[0].add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        _sombrear(c, VERDE)
    for fila in filas:
        celdas = t.add_row().cells
        for i, v in enumerate(fila):
            celdas[i].text = v
    if anchos:
        for fila in t.rows:
            for i, w in enumerate(anchos):
                fila.cells[i].width = Cm(w)
    return t


def generar_word(f, ruta):
    doc = Document()
    estilo = doc.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(10)
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(1.8)
        s.top_margin = s.bottom_margin = Cm(1.6)

    # Encabezado con espacio para logotipo
    t = doc.add_table(rows=3, cols=3)
    t.style = "Table Grid"
    logo = t.cell(0, 0).merge(t.cell(2, 0))
    logo.text = "[Inserta aquí tu logotipo]"
    logo.width = Cm(4.5)
    for i, campo in enumerate(ENCABEZADO):
        c = t.cell(i % 3, 1 + i // 3)
        c.text = f"{campo}: "
        c.paragraphs[0].runs[0].bold = True

    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(14)
    r = h.add_run(f["titulo"])
    r.bold = True
    r.font.size = Pt(18)
    r.font.color.rgb = RGBColor.from_string(VERDE)

    if f.get("referencia"):
        doc.add_paragraph(f"Referencia de consulta: {f['referencia']} ({MARCO_STPS})")

    for b in f["bloques"]:
        tipo = b[0]
        if tipo == "campos":
            _titulo_seccion(doc, b[1])
            _tabla(doc, ["Dato", "Respuesta"], [[x, ""] for x in b[2]], [6, 11.4])
        elif tipo == "lista":
            _titulo_seccion(doc, b[1])
            _tabla(doc, ["Verificación", "Sí", "No", "N/A"], [[x, "☐", "☐", "☐"] for x in b[2]], [13.2, 1.4, 1.4, 1.4])
        elif tipo == "firmas":
            _titulo_seccion(doc, b[1])
            _tabla(doc, ["Rol", "Nombre", "Firma", "Hora"], [[x, "", "", ""] for x in b[2]], [4.4, 5.5, 4.5, 3])
        elif tipo == "tabla":
            _titulo_seccion(doc, b[1])
            _tabla(doc, b[2], b[3])
        elif tipo == "texto":
            p = doc.add_paragraph(b[1])
            p.paragraph_format.space_before = Pt(6)
            p.runs[0].italic = True

    _titulo_seccion(doc, "Contactos internos de emergencia")
    _tabla(doc, ["Rol", "Nombre", "Teléfono o extensión"], [[x, "", ""] for x in CONTACTOS], [6, 6.4, 5])

    pie = doc.sections[0].footer.paragraphs[0]
    pie.text = "Formato de EthicalPyme. Adáptalo a tu operación y a la normativa vigente que te aplique."
    pie.runs[0].font.size = Pt(8)
    doc.save(ruta)


# ---------- Excel ----------

def generar_excel(f, ruta):
    wb = Workbook()
    ws = wb.active
    ws.title = f["hoja"]
    borde = Border(*(Side(style="thin", color="B9C6B5"),) * 4)
    relleno = PatternFill("solid", fgColor=VERDE)
    ncol = len(f["columnas"])

    ws["A1"] = f["titulo"]
    ws["A1"].font = Font(size=16, bold=True, color=VERDE)
    ws["A2"] = "[Logotipo]"
    ws["A2"].font = Font(italic=True, color="777777")
    for i, campo in enumerate(ENCABEZADO):
        fila, col = 2 + i % 3, 3 + (i // 3) * 3
        ws.cell(fila, col, f"{campo}:").font = Font(bold=True)
    if f.get("nota"):
        ws["A5"] = f["nota"]
    fila_enc = 6
    for i, (nombre, ancho) in enumerate(f["columnas"], start=1):
        c = ws.cell(fila_enc, i, nombre)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = relleno
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = borde
        ws.column_dimensions[get_column_letter(i)].width = ancho
    ws.row_dimensions[fila_enc].height = 32

    filas = list(f["filas"])
    if f.get("ejemplo"):
        filas[0] = f["ejemplo"]
    for r, fila in enumerate(filas, start=fila_enc + 1):
        for c, v in enumerate(fila, start=1):
            if v == "=SUM":
                meses = f"E{r}:P{r}"
                v = f'=IF(COUNT({meses})=0,"",SUM({meses}))'
            elif v == "=COUNT_MONTHS":
                v = f"=COUNT(E{r}:P{r})"
            celda = ws.cell(r, c, v if v != "" else None)
            celda.border = borde
            celda.alignment = Alignment(wrap_text=True, vertical="top")
            if f.get("ejemplo") and r == fila_enc + 1:
                celda.font = Font(italic=True, color="777777")
    ultima = fila_enc + len(filas)

    nombres = [n for n, _ in f["columnas"]]
    for col, opciones in f.get("validaciones", {}).items():
        letra = get_column_letter(nombres.index(col) + 1)
        dv = DataValidation(type="list", formula1='"' + ",".join(opciones) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{letra}{fila_enc + 1}:{letra}{ultima + 50}")

    ws.freeze_panes = ws.cell(fila_enc + 1, 2)
    ws.auto_filter.ref = f"A{fila_enc}:{get_column_letter(ncol)}{ultima}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True

    ce = wb.create_sheet("Contactos de emergencia")
    for i, h in enumerate(["Rol", "Nombre", "Teléfono o extensión"], start=1):
        c = ce.cell(1, i, h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = relleno
        ce.column_dimensions[get_column_letter(i)].width = 34
    for r, rol in enumerate(CONTACTOS, start=2):
        ce.cell(r, 1, rol)
    if f.get("referencia"):
        ref = wb.create_sheet("Referencia")
        ref["A1"] = f["referencia"]
        ref["A2"] = "Marco normativo de la STPS"
        ref["A2"].hyperlink = MARCO_STPS
        ref["A2"].style = "Hyperlink"
        ref.column_dimensions["A"].width = 68
    wb.save(ruta)


# ---------- Vista previa HTML ----------

def vista_previa(f):
    e = escape
    h = ['<div class="doc-sheet">', '<div style="display:flex;gap:1rem;flex-wrap:wrap;align-items:center">',
         '<div class="logo-box">Tu logotipo</div><div class="small">']
    h.append(" · ".join(f"<strong>{e(c)}:</strong> ____" for c in ENCABEZADO))
    h.append("</div></div>")
    if f.get("referencia"):
        h.append(f'<p class="small">Referencia de consulta: <a href="{MARCO_STPS}">{e(f["referencia"])}</a>.</p>')
    if f.get("nota"):
        h.append(f'<p class="small">{e(f["nota"])}</p>')
    if f["tipo"] == "word":
        for b in f["bloques"]:
            if b[0] == "texto":
                h.append(f'<p class="small"><em>{e(b[1])}</em></p>')
                continue
            h.append(f"<h4>{e(b[1])}</h4>")
            if b[0] == "campos":
                filas = "".join(f'<tr><th scope="row">{e(x)}</th><td></td></tr>' for x in b[2])
                h.append(f'<div class="table-wrap"><table><tbody>{filas}</tbody></table></div>')
            elif b[0] == "lista":
                filas = "".join(f"<tr><td>{e(x)}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for x in b[2])
                h.append(f'<div class="table-wrap"><table><thead><tr><th>Verificación</th><th>Sí</th><th>No</th><th>N/A</th></tr></thead><tbody>{filas}</tbody></table></div>')
            elif b[0] == "firmas":
                filas = "".join(f"<tr><td>{e(x)}</td><td></td><td></td><td></td></tr>" for x in b[2])
                h.append(f'<div class="table-wrap"><table><thead><tr><th>Rol</th><th>Nombre</th><th>Firma</th><th>Hora</th></tr></thead><tbody>{filas}</tbody></table></div>')
            elif b[0] == "tabla":
                cab = "".join(f"<th>{e(x)}</th>" for x in b[2])
                filas = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in b[3])
                h.append(f'<div class="table-wrap"><table><thead><tr>{cab}</tr></thead><tbody>{filas}</tbody></table></div>')
    else:
        cab = "".join(f"<th>{e(n)}</th>" for n, _ in f["columnas"])
        filas = list(f["filas"])
        if f.get("ejemplo"):
            filas[0] = f["ejemplo"]
        calculos = {"=SUM": "Suma", "=COUNT_MONTHS": "Conteo"}
        cuerpo = "".join("<tr>" + "".join(f"<td>{e(calculos.get(c, c))}</td>" for c in r) + "</tr>" for r in filas[:8])
        h.append(f'<p class="small muted">Hoja «{e(f["hoja"])}» · se muestran las primeras filas</p>')
        h.append(f'<div class="table-wrap"><table><thead><tr>{cab}</tr></thead><tbody>{cuerpo}</tbody></table></div>')
        if f.get("validaciones"):
            h.append('<p class="small">Incluye listas desplegables en: ' + e(", ".join(f["validaciones"])) + ".</p>")
    h.append("<h4>Contactos internos de emergencia</h4>")
    filas = "".join(f"<tr><td>{e(x)}</td><td></td><td></td></tr>" for x in CONTACTOS)
    h.append(f'<div class="table-wrap"><table><thead><tr><th>Rol</th><th>Nombre</th><th>Teléfono</th></tr></thead><tbody>{filas}</tbody></table></div>')
    h.append("</div>")
    return "".join(h)


def ruta_archivo(f):
    return f"descargas/{f['id']}.{'docx' if f['tipo'] == 'word' else 'xlsx'}"


def generar(f, carpeta):
    destino = carpeta / ruta_archivo(f)
    destino.parent.mkdir(parents=True, exist_ok=True)
    (generar_word if f["tipo"] == "word" else generar_excel)(f, destino)
