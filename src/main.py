"""VOCES STUDIO: convierte textos y documentos en narraciones MP3.

Interfaz hecha con Flet, así el mismo código funciona en Windows, Linux,
macOS y Android.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import flet as ft

import voces_core as core

APP = "VOCES STUDIO"
VERSION = "2.0.2"
REPO = "https://github.com/Jordan-Data21/Convertidor-Voz"
LICENCIAS = Path(__file__).resolve().parent / "assets" / "LICENCIAS_TERCEROS.txt"
PRIVACIDAD = (
    "VOCES STUDIO es una interfaz local para la librería libre edge-tts. "
    "No tiene servidores propios, no recopila datos ni usa telemetría: "
    "el texto va directo de tu dispositivo al servicio de voces de Microsoft Edge "
    "y el audio vuelve directo a ti. Tus preferencias y audios se guardan solo en tu dispositivo."
)
COLOR = "#6C4DF6"
EJEMPLO = (
    "Hola, esta es una prueba de VOCES STUDIO. "
    "Escribe o pega aquí tu guion, o abre un documento, y pulsa Generar narración."
)


def carpeta_documentos() -> Path:
    """Documentos del usuario en Windows, Linux y macOS (con respaldo a la carpeta personal)."""
    if sys.platform == "win32":
        try:  # Respeta Documentos movido a OneDrive u otra unidad
            import ctypes
            from ctypes import wintypes

            buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
            ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, buf)
            if buf.value:
                return Path(buf.value)
        except Exception:
            pass
    for nombre in ("Documents", "Documentos"):
        p = Path.home() / nombre
        if p.is_dir():
            return p
    return Path.home()


def abrir_en_sistema(ruta: Path):
    if sys.platform == "win32":
        os.startfile(str(ruta))  # noqa: S606
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(ruta)])
    else:
        subprocess.Popen(["xdg-open", str(ruta)])


def seccion(titulo: str, icono, *contenido) -> ft.Container:
    return ft.Container(
        padding=16,
        border_radius=14,
        bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.ON_SURFACE),
        content=ft.Column(
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row([ft.Icon(icono, color=COLOR, size=20),
                        ft.Text(titulo, size=16, weight=ft.FontWeight.BOLD)]),
                *contenido,
            ],
        ),
    )


async def main(page: ft.Page):
    page.title = APP
    page.theme = ft.Theme(color_scheme_seed=COLOR)
    page.dark_theme = ft.Theme(color_scheme_seed=COLOR)
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    movil = page.platform is not None and page.platform.is_mobile()
    if not movil:
        page.window.width = 820
        page.window.height = 900
        page.window.min_width = 420
        page.window.min_height = 600

    # Servicios de la plataforma (se registran solos al crearlos)
    selector = ft.FilePicker()
    prefs = ft.SharedPreferences()
    compartir = ft.Share()
    rutas = ft.StoragePaths()
    navegador = ft.UrlLauncher()

    estado = {
        "voces": [],          # catálogo completo
        "mapa": {},           # etiqueta -> ShortName
        "favoritas": [],
        "cancelar": False,
        "ultimo_mp3": None,   # Path
        "ultimo_srt": None,
        "nombre": "narracion",
    }

    # ------------------------------------------------ preferencias
    async def cargar_pref(clave, defecto):
        try:
            valor = await prefs.get(clave)
            return defecto if valor is None else json.loads(valor)
        except Exception:
            return defecto

    async def guardar_pref(clave, valor):
        try:
            await prefs.set(clave, json.dumps(valor, ensure_ascii=False))
        except Exception:
            pass

    if movil:
        try:
            salida_defecto = str(Path(await rutas.get_application_documents_directory()) / "VOCES STUDIO")
        except Exception:
            salida_defecto = str(Path.home() / "VOCES STUDIO")
    else:
        salida_defecto = str(carpeta_documentos() / "VOCES STUDIO")

    estado["favoritas"] = await cargar_pref("favoritas", [])
    carpeta_salida = await cargar_pref("carpeta_salida", salida_defecto) if not movil else salida_defecto
    idioma_guardado = await cargar_pref("idioma", "Español")
    voz_guardada = await cargar_pref("voz", "")
    ajustes = await cargar_pref("ajustes", {"velocidad": 0, "tono": 0, "volumen": 0})

    # ------------------------------------------------ controles
    def contar(e=None):
        n = len(texto.value or "")
        contador.value = f"{n:,} caracteres".replace(",", ".")
        page.update()

    texto = ft.TextField(
        multiline=True, min_lines=6, max_lines=14,
        hint_text=EJEMPLO, on_change=contar,
    )
    contador = ft.Text("0 caracteres", size=12, color=ft.Colors.ON_SURFACE_VARIANT)
    archivo_txt = ft.Text("", size=12, italic=True, color=ft.Colors.ON_SURFACE_VARIANT)

    idioma = ft.Dropdown(
        label="Idioma", value=idioma_guardado if idioma_guardado in core.IDIOMAS else "Español",
        options=[ft.DropdownOption(key=k, text=k) for k in core.IDIOMAS],
        expand=True,
    )
    voz = ft.Dropdown(label="Voz", expand=True, enable_filter=True, editable=True)
    estrella = ft.IconButton(icon=ft.Icons.STAR_BORDER, tooltip="Guardar como favorita", icon_color=COLOR)
    recargar = ft.IconButton(icon=ft.Icons.REFRESH, tooltip="Actualizar catálogo de voces")

    def deslizador(etiqueta, minimo, maximo, valor, unidad):
        lbl = ft.Text("", size=13)
        s = ft.Slider(min=minimo, max=maximo, value=valor, divisions=(maximo - minimo) // 5,
                      label="{value}", expand=True)

        def refrescar(e=None):
            lbl.value = f"{etiqueta}: {int(s.value):+d}{unidad}"
            page.update()

        s.on_change = refrescar
        lbl.value = f"{etiqueta}: {int(valor):+d}{unidad}"
        return s, ft.Column([lbl, s], spacing=0)

    velocidad, velocidad_ui = deslizador("Velocidad", -50, 50, ajustes.get("velocidad", 0), "%")
    tono, tono_ui = deslizador("Tono", -20, 20, ajustes.get("tono", 0), " Hz")
    volumen, volumen_ui = deslizador("Volumen", -50, 50, ajustes.get("volumen", 0), "%")
    con_srt = ft.Checkbox(label="Crear también subtítulos .srt", value=True)

    carpeta_txt = ft.Text(carpeta_salida, size=12, selectable=True, expand=True)

    barra = ft.ProgressBar(value=0, visible=False, color=COLOR, border_radius=4)
    estado_txt = ft.Text("Cargando catálogo de voces…", size=13)
    generar = ft.FilledButton(
        "Generar narración", icon=ft.Icons.RECORD_VOICE_OVER,
        style=ft.ButtonStyle(bgcolor=COLOR, color=ft.Colors.WHITE, padding=18),
        expand=True,
    )
    detener = ft.OutlinedButton("Detener", icon=ft.Icons.STOP, visible=False)
    resultado = ft.Container(visible=False)

    # ------------------------------------------------ voces
    def pintar_voces():
        lista = core.filtrar_voces(estado["voces"], idioma.value)
        favs = [v for v in lista if v["ShortName"] in estado["favoritas"]]
        resto = [v for v in lista if v["ShortName"] not in estado["favoritas"]]
        estado["mapa"] = {}
        opciones = []
        for v in favs + resto:
            etiqueta = core.etiqueta_voz(v) + (" · favorita" if v in favs else "")
            estado["mapa"][etiqueta] = v["ShortName"]
            opciones.append(ft.DropdownOption(key=etiqueta, text=etiqueta))
        voz.options = opciones
        elegida = next((k for k, s in estado["mapa"].items() if s == voz_guardada), None)
        voz.value = elegida or (opciones[0].key if opciones else None)
        actualizar_estrella()
        page.update()

    def voz_actual():
        return estado["mapa"].get(voz.value or "")

    def actualizar_estrella():
        es_fav = voz_actual() in estado["favoritas"]
        estrella.icon = ft.Icons.STAR if es_fav else ft.Icons.STAR_BORDER
        estrella.tooltip = "Quitar de favoritas" if es_fav else "Guardar como favorita"

    async def cargar_voces(e=None):
        estado_txt.value = "Consultando catálogo de voces…"
        recargar.disabled = True
        page.update()
        try:
            estado["voces"] = await core.obtener_voces()
            await guardar_pref("catalogo", estado["voces"])
            estado_txt.value = f"Catálogo listo: {len(estado['voces'])} voces disponibles."
        except Exception as exc:
            estado["voces"] = await cargar_pref("catalogo", [])
            if estado["voces"]:
                estado_txt.value = "Sin conexión: muestro el último catálogo guardado."
            elif isinstance(exc, core.ErrorDeRed):
                estado_txt.value = f"{exc} Luego pulsa el botón de actualizar (↻)."
            else:
                estado_txt.value = f"No se pudo consultar el catálogo de voces ({exc})."
        recargar.disabled = False
        pintar_voces()

    async def cambiar_idioma(e):
        await guardar_pref("idioma", idioma.value)
        pintar_voces()

    async def cambiar_voz(e):
        nonlocal voz_guardada
        voz_guardada = voz_actual() or ""
        await guardar_pref("voz", voz_guardada)
        actualizar_estrella()
        page.update()

    async def alternar_favorita(e):
        nonlocal voz_guardada
        corta = voz_actual()
        if not corta:
            return
        if corta in estado["favoritas"]:
            estado["favoritas"].remove(corta)
            aviso(f"Quitada de favoritas: {corta}")
        else:
            estado["favoritas"].append(corta)
            aviso(f"Guardada en favoritas: {corta}")
        voz_guardada = corta
        await guardar_pref("favoritas", estado["favoritas"])
        pintar_voces()

    idioma.on_select = cambiar_idioma
    voz.on_select = cambiar_voz
    estrella.on_click = alternar_favorita
    recargar.on_click = cargar_voces

    # ------------------------------------------------ archivos
    def aviso(msg):
        page.show_dialog(ft.SnackBar(ft.Text(msg)))

    async def abrir_archivo(e):
        archivos = await selector.pick_files(
            dialog_title="Elige el documento que quieres narrar",
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=[x.lstrip(".") for x in core.FORMATOS],
            with_data=movil,
        )
        if not archivos:
            return
        f = archivos[0]
        try:
            datos = f.bytes if f.bytes else Path(f.path).read_bytes()
            texto.value = core.leer_documento(f.name, datos)
            estado["nombre"] = core.nombre_seguro(f.name)
            archivo_txt.value = f"Archivo: {f.name}"
            contar()
            aviso("Documento cargado. Puedes revisarlo o editarlo antes de generar.")
        except Exception as exc:
            aviso(f"No se pudo leer el archivo: {exc}")
        page.update()

    async def cambiar_carpeta(e):
        nueva = await selector.get_directory_path(dialog_title="Carpeta donde guardar los audios")
        if nueva:
            carpeta_txt.value = nueva
            await guardar_pref("carpeta_salida", nueva)
            page.update()

    def limpiar(e):
        texto.value = ""
        archivo_txt.value = ""
        estado["nombre"] = "narracion"
        contar()

    # ------------------------------------------------ generar
    async def guardar_ajustes():
        await guardar_pref("ajustes", {
            "velocidad": int(velocidad.value), "tono": int(tono.value), "volumen": int(volumen.value),
        })

    def ocupado(si: bool):
        generar.disabled = si
        detener.visible = si
        barra.visible = si
        for c in (texto, idioma, voz, estrella, recargar):
            c.disabled = si
        page.update()

    async def progreso(fraccion, mensaje):
        barra.value = fraccion
        estado_txt.value = mensaje
        page.update()

    async def generar_click(e):
        contenido = (texto.value or "").strip()
        corta = voz_actual()
        if not contenido:
            aviso("Escribe, pega o abre un texto primero.")
            return
        if not corta:
            aviso("Elige una voz. Si la lista está vacía, pulsa el botón de actualizar.")
            return
        estado["cancelar"] = False
        resultado.visible = False
        barra.value = None
        ocupado(True)
        await guardar_ajustes()
        try:
            audio, srt = await core.generar_audio(
                contenido, corta,
                velocidad=core.formato_porcentaje(velocidad.value),
                tono=core.formato_hz(tono.value),
                volumen=core.formato_porcentaje(volumen.value),
                progreso=progreso,
                cancelar=lambda: estado["cancelar"],
            )
            carpeta = Path(carpeta_txt.value)
            carpeta.mkdir(parents=True, exist_ok=True)
            base = f"{estado['nombre']}_{corta.split('-')[-1].replace('Neural', '')}"
            mp3 = core.ruta_libre(carpeta, base, ".mp3")
            mp3.write_bytes(audio)
            estado["ultimo_mp3"] = mp3
            estado["ultimo_srt"] = None
            if con_srt.value and srt.strip():
                srt_ruta = mp3.with_suffix(".srt")
                srt_ruta.write_text(srt, encoding="utf-8")
                estado["ultimo_srt"] = srt_ruta
            estado_txt.value = f"¡Listo! {mp3.name} ({core.duracion_texto(audio)} min)"
            mostrar_resultado(mp3, core.duracion_texto(audio))
        except core.Cancelado:
            estado_txt.value = "Generación detenida."
        except Exception as exc:
            estado_txt.value = "No se pudo generar el audio."
            if isinstance(exc, core.ErrorDeRed):
                detalle = str(exc)
            else:
                detalle = (f"Ocurrió un error inesperado: {exc}\n\n"
                           f"Si se repite, avísanos en {REPO}/issues")
            page.show_dialog(ft.AlertDialog(
                title=ft.Text("No se pudo generar el audio"),
                content=ft.Text(detalle),
                actions=[ft.TextButton("Cerrar", on_click=lambda e: page.pop_dialog())],
            ))
        finally:
            ocupado(False)

    def detener_click(e):
        estado["cancelar"] = True
        estado_txt.value = "Deteniendo…"
        page.update()

    generar.on_click = generar_click
    detener.on_click = detener_click

    # ------------------------------------------------ resultado
    async def compartir_click(e):
        archivos = [ft.ShareFile.from_path(str(estado["ultimo_mp3"]))]
        if estado["ultimo_srt"]:
            archivos.append(ft.ShareFile.from_path(str(estado["ultimo_srt"])))
        await compartir.share_files(archivos)

    async def guardar_en_telefono(origen: Path, titulo: str):
        """Abre el selector del sistema (Android 13/14+: no necesita permisos de almacenamiento)."""
        datos = origen.read_bytes()
        ruta = await selector.save_file(
            dialog_title=titulo, file_name=origen.name,
            allowed_extensions=[origen.suffix.lstrip(".")], src_bytes=datos,
        )
        if ruta and not movil:
            Path(ruta).write_bytes(datos)
        if ruta:
            aviso(f"Guardado: {origen.name}")

    async def guardar_audio_click(e):
        await guardar_en_telefono(estado["ultimo_mp3"], "Guardar narración")

    async def guardar_srt_click(e):
        await guardar_en_telefono(estado["ultimo_srt"], "Guardar subtítulos")

    def mostrar_resultado(mp3: Path, duracion: str):
        botones = []
        if movil:
            botones += [
                ft.FilledTonalButton("Guardar en el teléfono", icon=ft.Icons.DOWNLOAD, on_click=guardar_audio_click),
                ft.FilledTonalButton("Compartir", icon=ft.Icons.SHARE, on_click=compartir_click),
            ]
            if estado["ultimo_srt"]:
                botones.append(ft.TextButton("Guardar subtítulos", icon=ft.Icons.SUBTITLES,
                                             on_click=guardar_srt_click))
        else:
            botones += [
                ft.FilledTonalButton("Reproducir", icon=ft.Icons.PLAY_ARROW,
                                     on_click=lambda e: abrir_en_sistema(estado["ultimo_mp3"])),
                ft.FilledTonalButton("Abrir carpeta", icon=ft.Icons.FOLDER_OPEN,
                                     on_click=lambda e: abrir_en_sistema(estado["ultimo_mp3"].parent)),
            ]
        extra = "  +  subtítulos .srt" if estado["ultimo_srt"] else ""
        resultado.content = ft.Container(
            padding=14, border_radius=12,
            bgcolor=ft.Colors.with_opacity(0.12, ft.Colors.GREEN),
            content=ft.Column([
                ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ft.Colors.GREEN),
                        ft.Text(f"{mp3.name}{extra}", weight=ft.FontWeight.BOLD, expand=True)]),
                ft.Text(f"Duración aproximada: {duracion} min", size=12),
                ft.Row(botones, wrap=True),
            ]),
        )
        resultado.visible = True

    # ------------------------------------------------ acerca de
    def resumen_licencias() -> str:
        try:
            texto = LICENCIAS.read_text(encoding="utf-8")
            return texto.split("\n\n\n#", 1)[0].strip()
        except OSError:
            return f"Consulta las licencias en {REPO}"

    async def abrir_url(url):
        try:
            await navegador.launch_url(url)
        except Exception:
            aviso(url)

    def ver_licencias(e):
        page.pop_dialog()
        page.show_dialog(ft.AlertDialog(
            title=ft.Text("Licencias de terceros"),
            content=ft.Container(width=None if movil else 560, height=380 if movil else 420, content=ft.Column(
                [ft.Text(resumen_licencias(), size=11, selectable=True),
                 ft.Text("Los textos completos de cada licencia vienen incluidos en la app "
                         "(LICENCIAS_TERCEROS.txt) y en el repositorio.", size=11, italic=True)],
                scroll=ft.ScrollMode.AUTO)),
            actions=[
                ft.TextButton("Ver textos completos",
                              on_click=lambda e: page.run_task(
                                  abrir_url, f"{REPO}/blob/main/src/assets/LICENCIAS_TERCEROS.txt")),
                ft.TextButton("Cerrar", on_click=lambda e: page.pop_dialog()),
            ],
        ))

    def acerca_de(e):
        page.show_dialog(ft.AlertDialog(
            title=ft.Text(f"{APP} {VERSION}", size=20, weight=ft.FontWeight.BOLD),
            content=ft.Container(width=None if movil else 460, content=ft.Column(
                tight=True, spacing=10, controls=[
                ft.Text("Gratis y de código abierto · Licencia MIT · © 2026 Jordan Araya Aguilera", size=13),
                ft.Text("Privacidad", weight=ft.FontWeight.BOLD),
                ft.Text(PRIVACIDAD, size=13),
                ft.Text("Las voces son un servicio en línea de Microsoft no oficial: puede cambiar sin aviso. "
                        "Si vas a usar los audios con fines comerciales, revisa los términos de Microsoft. "
                        "Este proyecto no está afiliado a Microsoft.", size=12, color=ft.Colors.ON_SURFACE_VARIANT),
                ])),
            scrollable=True,
            actions=[
                ft.TextButton("Código fuente", icon=ft.Icons.CODE,
                              on_click=lambda e: page.run_task(abrir_url, REPO)),
                ft.TextButton("Licencias de terceros", on_click=ver_licencias),
                ft.TextButton("Cerrar", on_click=lambda e: page.pop_dialog()),
            ],
        ))

    # ------------------------------------------------ armado
    if movil:
        salida_controles = [ft.Text("Al terminar, usa «Guardar en el teléfono» o «Compartir» "
                                    "para enviar el audio a Descargas, WhatsApp, Drive o CapCut.", size=13)]
    else:
        salida_controles = [ft.Row([ft.Icon(ft.Icons.FOLDER, size=18), carpeta_txt])]
    if not movil:
        salida_controles.append(ft.TextButton("Cambiar carpeta", icon=ft.Icons.EDIT, on_click=cambiar_carpeta))

    page.add(
        ft.SafeArea(
            ft.Container(
                padding=ft.Padding.symmetric(horizontal=18, vertical=14),
                content=ft.Column(
                    spacing=14,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=[
                        ft.Row([
                            ft.Icon(ft.Icons.GRAPHIC_EQ, color=COLOR, size=34),
                            ft.Column([
                                ft.Text(APP, size=24, weight=ft.FontWeight.W_900),
                                ft.Text("Convierte tus textos en narraciones MP3", size=13,
                                        color=ft.Colors.ON_SURFACE_VARIANT),
                            ], spacing=0, expand=True),
                            ft.IconButton(icon=ft.Icons.INFO_OUTLINE, tooltip="Acerca de y privacidad",
                                          on_click=acerca_de),
                        ]),
                        seccion(
                            "1. Texto", ft.Icons.DESCRIPTION,
                            ft.Row([
                                ft.FilledTonalButton("Abrir documento", icon=ft.Icons.UPLOAD_FILE,
                                                     on_click=abrir_archivo),
                                ft.TextButton("Limpiar", icon=ft.Icons.CLEAR, on_click=limpiar),
                            ], wrap=True),
                            ft.Text("TXT · MD · SRT · VTT · DOCX · PDF, o escribe/pega el texto abajo",
                                    size=12, color=ft.Colors.ON_SURFACE_VARIANT),
                            texto,
                            ft.Row([archivo_txt, contador], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ),
                        seccion(
                            "2. Idioma y voz", ft.Icons.RECORD_VOICE_OVER,
                            ft.Row([idioma, recargar]),
                            ft.Row([voz, estrella]),
                            ft.Text("Toca la estrella para guardar una voz como favorita: aparecerá primero.",
                                    size=12, color=ft.Colors.ON_SURFACE_VARIANT),
                        ),
                        seccion("3. Ajustes", ft.Icons.TUNE, velocidad_ui, tono_ui, volumen_ui, con_srt),
                        seccion("4. Dónde se guarda", ft.Icons.SAVE, *salida_controles),
                        ft.Row([generar, detener]),
                        barra,
                        estado_txt,
                        resultado,
                        ft.Text(
                            f"{APP} {VERSION} · Necesita Internet: el texto va directo de tu dispositivo al "
                            "servicio de voces de Microsoft Edge. Sin servidores propios ni telemetría.",
                            size=11, color=ft.Colors.ON_SURFACE_VARIANT, text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            )
        )
    )
    contar()
    await cargar_voces()


if __name__ == "__main__":
    ft.run(main)
