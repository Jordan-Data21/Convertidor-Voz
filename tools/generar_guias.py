"""Genera las guías de descarga en PDF (español e inglés).

Uso:  pip install reportlab  &&  python tools/generar_guias.py
Crea docs/Guia_de_descarga.pdf y docs/Download_guide.pdf
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Flowable, Image, KeepTogether, PageBreak, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
URL = "github.com/Jordan-Data21/Convertidor-Voz/releases/latest"
MORADO = colors.HexColor("#6C4DF6")
MORADO_CLARO = colors.HexColor("#EFEBFF")
GRIS = colors.HexColor("#5F6368")
AZUL_WIN = colors.HexColor("#0E63B5")

FUENTES = Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("Sans", str(FUENTES / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("Sans-Bold", str(FUENTES / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans", boldItalic="Sans-Bold")

E = {
    "cuerpo": ParagraphStyle("cuerpo", fontName="Sans", fontSize=10.5, leading=15, spaceAfter=4),
    "titulo": ParagraphStyle("titulo", fontName="Sans-Bold", fontSize=24, leading=28, textColor=MORADO),
    "sub": ParagraphStyle("sub", fontName="Sans", fontSize=12, leading=16, textColor=GRIS),
    "h1": ParagraphStyle("h1", fontName="Sans-Bold", fontSize=17, leading=21, spaceBefore=4, spaceAfter=6,
                         textColor=MORADO),
    "h2": ParagraphStyle("h2", fontName="Sans-Bold", fontSize=12.5, leading=16, spaceBefore=8, spaceAfter=4),
    "nota": ParagraphStyle("nota", fontName="Sans", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#3C3C3C")),
    "pie": ParagraphStyle("pie", fontName="Sans", fontSize=8.5, leading=11, textColor=GRIS, alignment=TA_CENTER),
    "url": ParagraphStyle("url", fontName="Sans-Bold", fontSize=12, leading=16, textColor=MORADO, alignment=TA_CENTER),
}


# ------------------------------------------------------------ ilustraciones
class Paso(Flowable):
    """Círculo numerado + texto."""

    def __init__(self, n, texto, ancho=170 * mm):
        super().__init__()
        self.n, self.p, self.ancho = n, Paragraph(texto, E["cuerpo"]), ancho

    def wrap(self, aw, ah):
        _, self.h = self.p.wrap(self.ancho - 12 * mm, ah)
        self.h = max(self.h, 8 * mm)
        return self.ancho, self.h + 2 * mm

    def draw(self):
        c = self.canv
        c.setFillColor(MORADO)
        c.circle(3.5 * mm, self.h - 3 * mm, 3.4 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Sans-Bold", 10)
        c.drawCentredString(3.5 * mm, self.h - 4.2 * mm, str(self.n))
        self.p.drawOn(c, 10 * mm, self.h - self.p.height + 1 * mm)


class Recuadro(Flowable):
    """Caja de color con texto (consejo o aviso)."""

    def __init__(self, texto, fondo=MORADO_CLARO, borde=MORADO, ancho=170 * mm):
        super().__init__()
        self.p, self.fondo, self.borde, self.ancho = Paragraph(texto, E["nota"]), fondo, borde, ancho

    def wrap(self, aw, ah):
        _, h = self.p.wrap(self.ancho - 10 * mm, ah)
        self.h = h + 7 * mm
        return self.ancho, self.h

    def draw(self):
        c = self.canv
        c.setFillColor(self.fondo)
        c.setStrokeColor(self.borde)
        c.roundRect(0, 0, self.ancho, self.h, 3 * mm, fill=1, stroke=0)
        c.setFillColor(self.borde)
        c.rect(0, 0, 1.6 * mm, self.h, fill=1, stroke=0)
        self.p.drawOn(c, 6 * mm, 3.5 * mm)


def marca(c, x, y, n):
    """Círculo rojo numerado para señalar dónde hacer clic."""
    c.setFillColor(colors.HexColor("#E53935"))
    c.circle(x, y, 4 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Sans-Bold", 11)
    c.drawCentredString(x, y - 1.4 * mm, str(n))


class SmartScreen(Flowable):
    """Dibujo simplificado del aviso azul de Windows, en sus dos estados."""

    def __init__(self, t):
        super().__init__()
        self.t = t
        self.w, self.h = 170 * mm, 62 * mm

    def wrap(self, aw, ah):
        return self.w, self.h

    def panel(self, x, ancho, segundo):
        c, t = self.canv, self.t
        y, alto = 6 * mm, 52 * mm
        c.setFillColor(AZUL_WIN)
        c.rect(x, y, ancho, alto, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Sans-Bold", 10.5)
        c.drawString(x + 4 * mm, y + alto - 9 * mm, t["ss_titulo"])
        c.setFont("Sans", 7)
        for i, linea in enumerate(t["ss_texto"]):
            c.drawString(x + 4 * mm, y + alto - 16 * mm - i * 3.6 * mm, linea)
        if not segundo:
            c.setFont("Sans-Bold", 7.5)
            c.drawString(x + 4 * mm, y + alto - 30 * mm, t["ss_mas"])
            w = pdfmetrics.stringWidth(t["ss_mas"], "Sans-Bold", 7.5)
            c.setStrokeColor(colors.white)
            c.line(x + 4 * mm, y + alto - 30.8 * mm, x + 4 * mm + w, y + alto - 30.8 * mm)
            marca(c, x + 4 * mm + w + 7 * mm, y + alto - 29 * mm, 1)
        else:
            c.setFont("Sans", 7)
            c.drawString(x + 4 * mm, y + alto - 27 * mm, t["ss_app"])
            c.drawString(x + 4 * mm, y + alto - 30.6 * mm, t["ss_editor"])
        # botones
        bx = x + ancho - 4 * mm
        botones = [t["ss_no"]] + ([t["ss_ejecutar"]] if segundo else [])
        for i, txt in enumerate(botones):
            bw = pdfmetrics.stringWidth(txt, "Sans", 7.5) + 8 * mm
            bx -= bw
            c.setStrokeColor(colors.white)
            c.setFillColor(AZUL_WIN)
            c.rect(bx, y + 4 * mm, bw, 7 * mm, fill=1, stroke=1)
            c.setFillColor(colors.white)
            c.setFont("Sans", 7.5)
            c.drawCentredString(bx + bw / 2, y + 6.5 * mm, txt)
            if i == 1:
                marca(c, bx + bw / 2, y + 16 * mm, 2)
            bx -= 3 * mm

    def draw(self):
        ancho = 82 * mm
        self.panel(0, ancho, False)
        self.panel(ancho + 6 * mm, ancho, True)
        c = self.canv
        c.setFillColor(GRIS)
        c.setFont("Sans", 8)
        c.drawCentredString(ancho / 2, 1.5 * mm, self.t["ss_antes"])
        c.drawCentredString(ancho * 1.5 + 6 * mm, 1.5 * mm, self.t["ss_despues"])


class Telefono(Flowable):
    """Dibujo simplificado de los avisos de Android."""

    def __init__(self, titulo, lineas, botones, marcado, ancho=70 * mm, alto=62 * mm):
        super().__init__()
        self.titulo, self.lineas, self.botones, self.marcado = titulo, lineas, botones, marcado
        self.w, self.h = ancho, alto

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        c = self.canv
        c.setFillColor(colors.HexColor("#202124"))
        c.roundRect(0, 0, self.w, self.h, 6 * mm, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#F1F3F4"))
        c.roundRect(2.5 * mm, 2.5 * mm, self.w - 5 * mm, self.h - 5 * mm, 4.5 * mm, fill=1, stroke=0)
        # diálogo
        dx, dy, dw, dh = 5 * mm, 12 * mm, self.w - 10 * mm, self.h - 26 * mm
        c.setFillColor(colors.white)
        c.roundRect(dx, dy, dw, dh, 3 * mm, fill=1, stroke=0)
        c.setFillColor(colors.black)
        c.setFont("Sans-Bold", 7.5)
        yy = dy + dh - 7 * mm
        for linea in self.titulo:
            c.drawString(dx + 3 * mm, yy, linea)
            yy -= 3.8 * mm
        c.setFont("Sans", 6.3)
        c.setFillColor(GRIS)
        yy -= 1 * mm
        for linea in self.lineas:
            c.drawString(dx + 3 * mm, yy, linea)
            yy -= 3.2 * mm
        by = dy + 4 * mm
        for i, b in enumerate(self.botones):
            c.setFont("Sans-Bold", 6.8)
            c.setFillColor(colors.HexColor("#1A73E8"))
            c.drawRightString(dx + dw - 3 * mm, by + i * 6 * mm, b)
            if i == self.marcado:
                wb = pdfmetrics.stringWidth(b, "Sans-Bold", 6.8)
                marca(c, dx + dw - 3 * mm - wb - 5 * mm, by + i * 6 * mm + 1 * mm, 1)


def imagen(ruta, ancho):
    img = Image(str(ruta))
    img.drawWidth, img.drawHeight = ancho, ancho * img.imageHeight / img.imageWidth
    return img


# ------------------------------------------------------------ textos
TEXTOS = {
    "es": {
        "archivo": "Guia_de_descarga.pdf",
        "titulo": "VOCES STUDIO",
        "sub": "Guía fácil para descargar e instalar la app",
        "intro": "No hace falta saber de computadoras. Sigue los pasos en orden. Todo es gratis.",
        "pagina": "Página de descargas:",
        "cual": [["Si tienes…", "Descarga este archivo"],
                 ["Computadora con Windows", "VOCES_STUDIO-Instalador-Windows.exe"],
                 ["Teléfono Android", "VOCES_STUDIO-Android.apk"]],
        "cual_nota": "Los archivos están al final de la página, en la sección <b>Assets</b>.",
        "win": "En la computadora (Windows 10 u 11)",
        "win_pasos": [
            "Abre la página de descargas y, en <b>Assets</b>, haz clic en <b>VOCES_STUDIO-Instalador-Windows.exe</b>. "
            "Se guarda en tu carpeta <b>Descargas</b>.",
            "Ve a tu carpeta <b>Descargas</b> y dale <b>doble clic</b> a ese archivo.",
            "Si aparece la pantalla azul <b>«Windows protegió su PC»</b>, haz clic en <b>Más información</b> y luego "
            "en <b>Ejecutar de todas formas</b> (mira el dibujo de abajo).",
            "Deja marcada la casilla <b>Crear un acceso directo en el escritorio</b> y pulsa <b>Siguiente</b> → "
            "<b>Instalar</b> → <b>Finalizar</b>. No pide contraseña de administrador.",
            "¡Listo! Abre <b>VOCES STUDIO</b> desde el ícono morado del escritorio o del menú Inicio.",
        ],
        "navegador": "<b>¿El navegador dice que el archivo «no se descarga con frecuencia»?</b> "
                     "En <b>Edge</b>: clic en los tres puntitos (…) → <b>Conservar</b> → <b>Mostrar más</b> → "
                     "<b>Conservar de todas formas</b>. En <b>Chrome</b>: clic en <b>Conservar</b>. "
                     "Sale porque el archivo es nuevo, no porque tenga algo malo.",
        "ss_titulo": "Windows protegió su PC",
        "ss_texto": ["Microsoft Defender SmartScreen impidió el inicio", "de una aplicación no reconocida.",
                     "Ejecutar esta aplicación puede poner su PC en riesgo."],
        "ss_mas": "Más información",
        "ss_app": "Aplicación: VOCES_STUDIO-Instalador-Windows.exe",
        "ss_editor": "Editor: Editor desconocido",
        "ss_no": "No ejecutar",
        "ss_ejecutar": "Ejecutar de todas formas",
        "ss_antes": "Primero: clic en «Más información»",
        "ss_despues": "Después: clic en «Ejecutar de todas formas»",
        "por_que": "<b>¿Por qué sale ese aviso?</b> Windows lo muestra con todos los programas que no pagan un "
                   "«certificado de firma digital», que cuesta cientos de dólares al año. VOCES STUDIO es gratis y de "
                   "código abierto, por eso no lo tiene. No significa que tenga un virus: significa que Windows todavía "
                   "no lo conoce. Con el tiempo, mientras más personas lo descargan, el aviso deja de salir.",
        "and": "En el teléfono (Android 7 o más nuevo)",
        "and_pasos": [
            "Desde el teléfono, abre la página de descargas y toca <b>VOCES_STUDIO-Android.apk</b>. "
            "Si el navegador pregunta, toca <b>Descargar de todas formas</b>.",
            "Toca la notificación de la descarga (o abre <b>Archivos</b> → <b>Descargas</b> → el archivo).",
            "Si dice que no se permite instalar apps de esta fuente: toca <b>Configuración</b>, activa "
            "<b>Permitir de esta fuente</b> y vuelve atrás. Luego toca <b>Instalar</b>.",
            "Si aparece <b>Google Play Protect</b> diciendo que no reconoce la app: toca <b>Más detalles</b> → "
            "<b>Instalar de todas formas</b>.",
            "¡Listo! Abre <b>VOCES STUDIO</b>, pega tu texto y toca <b>Generar narración</b>. Al terminar, usa "
            "<b>Guardar en el teléfono</b> o <b>Compartir</b>.",
        ],
        "tel1": (["Por tu seguridad, el teléfono no", "permite instalar apps de esta fuente"],
                 ["Puedes cambiarlo en Configuración."], ["Configuración", "Cancelar"], 0),
        "tel2": (["Play Protect no reconoce", "esta app"],
                 ["Las apps de desarrolladores", "desconocidos pueden ser riesgosas."],
                 ["Instalar de todas formas", "Más detalles"], 0),
        "and_nota": "Es normal con cualquier app que no viene de Google Play. VOCES STUDIO solo usa Internet: no pide "
                    "cámara, contactos ni ubicación.",
        "usar": "Cómo se usa",
        "usar_pasos": [
            "Escribe o pega tu texto, o pulsa <b>Abrir documento</b> (TXT, Word, PDF, subtítulos SRT…).",
            "Elige el <b>idioma</b> y la <b>voz</b>. Toca la estrella ☆ para guardarla como favorita.",
            "Si quieres, ajusta velocidad, tono y volumen. Deja marcada la casilla de subtítulos .srt si los necesitas.",
            "Pulsa <b>Generar narración</b>. En la computadora, el MP3 queda en <b>Documentos → VOCES STUDIO</b>.",
        ],
        "cap_win": "La app en Windows", "cap_and": "La app en Android",
        "seguro": "¿Es seguro?",
        "seguro_txt": "• <b>El código es público:</b> cualquiera puede ver exactamente lo que hace la app.<br/>"
                      "• <b>GitHub la construye y la prueba</b> automáticamente a partir de ese código público.<br/>"
                      "• En la página de descargas está <b>SHA256SUMS.txt</b> para comprobar que tu archivo es el original.<br/>"
                      "• Si quieres, revisa el archivo gratis en <b>virustotal.com</b> antes de abrirlo.",
        "problemas": "Si algo falla",
        "prob": [["Problema", "Solución"],
                 ["«No se pudo consultar el catálogo de voces»", "Revisa tu Internet y pulsa el botón ↻ junto a Idioma."],
                 ["El antivirus borró el archivo", "Restáuralo desde la cuarentena o agrégalo como excepción."],
                 ["Un PDF no se lee", "Si es escaneado (una foto) no tiene texto: copia y pega el texto."],
                 ["Otra cosa", "Escribe en github.com/Jordan-Data21/Convertidor-Voz/issues"]],
        "nota_internet": "VOCES STUDIO necesita Internet: las voces vienen del servicio en línea de Microsoft Edge "
                         "(no oficial). El texto que narras se envía a ese servicio para crear el audio.",
        "pie": "VOCES STUDIO · Gratis y de código abierto (licencia MIT) · Jordan Araya Aguilera · Página",
    },
    "en": {
        "archivo": "Download_guide.pdf",
        "titulo": "VOCES STUDIO",
        "sub": "Easy guide to download and install the app",
        "intro": "No computer skills needed. Follow the steps in order. Everything is free. "
                 "(The app itself is in Spanish; the key button names are explained below.)",
        "pagina": "Download page:",
        "cual": [["If you have…", "Download this file"],
                 ["A Windows computer", "VOCES_STUDIO-Instalador-Windows.exe"],
                 ["An Android phone", "VOCES_STUDIO-Android.apk"]],
        "cual_nota": "The files are at the bottom of the page, in the <b>Assets</b> section.",
        "win": "On your computer (Windows 10 or 11)",
        "win_pasos": [
            "Open the download page and, under <b>Assets</b>, click <b>VOCES_STUDIO-Instalador-Windows.exe</b>. "
            "It's saved to your <b>Downloads</b> folder.",
            "Go to your <b>Downloads</b> folder and <b>double-click</b> that file.",
            "If the blue <b>“Windows protected your PC”</b> screen appears, click <b>More info</b> and then "
            "<b>Run anyway</b> (see the drawing below).",
            "Keep the <b>Create a desktop shortcut</b> box checked and click <b>Next</b> → <b>Install</b> → "
            "<b>Finish</b>. It doesn't ask for an administrator password.",
            "Done! Open <b>VOCES STUDIO</b> from the purple icon on your desktop or in the Start menu.",
        ],
        "navegador": "<b>Does your browser say the file “isn't commonly downloaded”?</b> "
                     "In <b>Edge</b>: click the three dots (…) → <b>Keep</b> → <b>Show more</b> → <b>Keep anyway</b>. "
                     "In <b>Chrome</b>: click <b>Keep</b>. It appears because the file is new, not because "
                     "something is wrong with it.",
        "ss_titulo": "Windows protected your PC",
        "ss_texto": ["Microsoft Defender SmartScreen prevented an", "unrecognized app from starting.",
                     "Running this app might put your PC at risk."],
        "ss_mas": "More info",
        "ss_app": "App: VOCES_STUDIO-Instalador-Windows.exe",
        "ss_editor": "Publisher: Unknown publisher",
        "ss_no": "Don't run",
        "ss_ejecutar": "Run anyway",
        "ss_antes": "First: click “More info”",
        "ss_despues": "Then: click “Run anyway”",
        "por_que": "<b>Why does this warning appear?</b> Windows shows it for every program that doesn't pay for a "
                   "“code signing certificate”, which costs hundreds of dollars a year. VOCES STUDIO is free and open "
                   "source, so it doesn't have one. It doesn't mean there's a virus: it means Windows doesn't know the "
                   "program yet. Over time, as more people download it, the warning stops appearing.",
        "and": "On your phone (Android 7 or newer)",
        "and_pasos": [
            "On your phone, open the download page and tap <b>VOCES_STUDIO-Android.apk</b>. "
            "If the browser asks, tap <b>Download anyway</b>.",
            "Tap the download notification (or open <b>Files</b> → <b>Downloads</b> → the file).",
            "If it says installing apps from this source isn't allowed: tap <b>Settings</b>, turn on "
            "<b>Allow from this source</b> and go back. Then tap <b>Install</b>.",
            "If <b>Google Play Protect</b> says it doesn't recognize the app: tap <b>More details</b> → "
            "<b>Install anyway</b>.",
            "Done! Open <b>VOCES STUDIO</b>, paste your text and tap <b>Generar narración</b> (Generate). When it's "
            "done, use <b>Guardar en el teléfono</b> (Save) or <b>Compartir</b> (Share).",
        ],
        "tel1": (["For your security, your phone", "can't install apps from this source"],
                 ["You can change this in Settings."], ["Settings", "Cancel"], 0),
        "tel2": (["Play Protect doesn't", "recognize this app"],
                 ["Apps from unknown developers", "can be risky."],
                 ["Install anyway", "More details"], 0),
        "and_nota": "This is normal for any app that doesn't come from Google Play. VOCES STUDIO only uses the "
                    "Internet: it doesn't ask for your camera, contacts or location.",
        "usar": "How to use it",
        "usar_pasos": [
            "Type or paste your text, or press <b>Abrir documento</b> (Open document: TXT, Word, PDF, SRT subtitles…).",
            "Pick the <b>Idioma</b> (language) and <b>Voz</b> (voice). Tap the star ☆ to save it as a favorite.",
            "If you like, adjust speed, pitch and volume. Keep the .srt subtitles box checked if you need them.",
            "Press <b>Generar narración</b>. On a computer, the MP3 is saved in <b>Documents → VOCES STUDIO</b>.",
        ],
        "cap_win": "The app on Windows", "cap_and": "The app on Android",
        "seguro": "Is it safe?",
        "seguro_txt": "• <b>The code is public:</b> anyone can see exactly what the app does.<br/>"
                      "• <b>GitHub builds and tests it</b> automatically from that public code.<br/>"
                      "• The download page has <b>SHA256SUMS.txt</b> to check that your file is the original.<br/>"
                      "• If you like, scan the file for free at <b>virustotal.com</b> before opening it.",
        "problemas": "If something goes wrong",
        "prob": [["Problem", "Fix"],
                 ["“No se pudo consultar el catálogo de voces”", "Check your Internet and press the ↻ button next to Idioma."],
                 ["Your antivirus deleted the file", "Restore it from quarantine or add an exception."],
                 ["A PDF can't be read", "If it's scanned (a photo) it has no text: copy and paste the text."],
                 ["Anything else", "Write at github.com/Jordan-Data21/Convertidor-Voz/issues"]],
        "nota_internet": "VOCES STUDIO needs the Internet: the voices come from Microsoft Edge's online service "
                         "(unofficial). The text you narrate is sent to that service to create the audio.",
        "pie": "VOCES STUDIO · Free and open source (MIT license) · Jordan Araya Aguilera · Page",
    },
}


def tabla(filas, anchos):
    t = Table([[Paragraph(c, E["nota"]) for c in f] for f in filas], colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), MORADO),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, MORADO_CLARO]),
        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D0C8FF")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    # encabezado en blanco y negrita
    for i, c in enumerate(filas[0]):
        t._cellvalues[0][i] = Paragraph(f'<font color="white"><b>{c}</b></font>', E["nota"])
    return t


def generar(idioma):
    t = TEXTOS[idioma]
    salida = DOCS / t["archivo"]
    doc = SimpleDocTemplate(str(salida), pagesize=letter, leftMargin=20 * mm, rightMargin=20 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm, title=f"{t['titulo']} - {t['sub']}",
                            author="Jordan Araya Aguilera")

    def pie(c, d):
        c.saveState()
        c.setFont("Sans", 8)
        c.setFillColor(GRIS)
        c.drawCentredString(letter[0] / 2, 9 * mm, f"{t['pie']} {d.page}")
        c.restoreState()

    h = []
    encabezado = Table([[imagen(RAIZ / "src/assets/icon.png", 18 * mm),
                         [Paragraph(t["titulo"], E["titulo"]), Paragraph(t["sub"], E["sub"])]]],
                       colWidths=[22 * mm, 148 * mm])
    encabezado.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    h += [encabezado, Spacer(1, 4 * mm), Paragraph(t["intro"], E["cuerpo"]), Spacer(1, 2 * mm),
          Paragraph(t["pagina"], E["h2"]), Paragraph(URL, E["url"]), Spacer(1, 3 * mm),
          tabla(t["cual"], [70 * mm, 100 * mm]), Spacer(1, 1.5 * mm), Paragraph(t["cual_nota"], E["nota"])]

    w = t["win_pasos"]
    h += [Paragraph(t["win"], E["h1"]), Paso(1, w[0]), Recuadro(t["navegador"]), Spacer(1, 2 * mm),
          Paso(2, w[1]),
          KeepTogether([Paso(3, w[2]), Spacer(1, 1 * mm), SmartScreen(t)]), Spacer(1, 2 * mm),
          Recuadro(t["por_que"], fondo=colors.HexColor("#FFF8E1"), borde=colors.HexColor("#F9A825")),
          Spacer(1, 2 * mm), Paso(4, w[3]), Paso(5, w[4])]

    h += [Spacer(1, 3 * mm), KeepTogether([Paragraph(t["and"], E["h1"]), Paso(1, t["and_pasos"][0])])]
    for i, p in enumerate(t["and_pasos"][1:], 2):
        h.append(Paso(i, p))
    telefonos = Table([[Telefono(*t["tel1"]), Telefono(*t["tel2"])]], colWidths=[85 * mm, 85 * mm])
    telefonos.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    h += [KeepTogether([telefonos, Spacer(1, 3 * mm), Recuadro(t["and_nota"])])]

    h += [PageBreak(), Paragraph(t["usar"], E["h1"])]
    for i, p in enumerate(t["usar_pasos"], 1):
        h.append(Paso(i, p))
    capturas = Table([[imagen(DOCS / "img/app_windows.jpg", 68 * mm), imagen(DOCS / "img/app_android.jpg", 24 * mm)],
                      [Paragraph(t["cap_win"], E["pie"]), Paragraph(t["cap_and"], E["pie"])]],
                     colWidths=[112 * mm, 58 * mm])
    capturas.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    h += [Spacer(1, 3 * mm), capturas, Spacer(1, 2 * mm), Recuadro(t["nota_internet"])]
    h += [Paragraph(t["seguro"], E["h1"]), Paragraph(t["seguro_txt"], E["cuerpo"]),
          Paragraph(t["problemas"], E["h1"]), tabla(t["prob"], [68 * mm, 102 * mm])]
    doc.build(h, onFirstPage=pie, onLaterPages=pie)
    return salida


if __name__ == "__main__":
    for idioma in ("es", "en"):
        print("Creado:", generar(idioma))
