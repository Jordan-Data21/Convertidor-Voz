"""Lógica de VOCES STUDIO, sin interfaz gráfica.

Todo lo que hay aquí funciona igual en Windows, Linux, macOS y Android:
solo usa Python puro (sin ffmpeg ni librerías compiladas).
"""

from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path
from typing import Awaitable, Callable, Optional
from xml.etree import ElementTree

import edge_tts

FORMATOS = (".txt", ".md", ".srt", ".vtt", ".docx", ".pdf")

IDIOMAS = {
    "Español": "es",
    "English": "en",
    "Português": "pt",
    "Français": "fr",
    "Deutsch": "de",
    "Italiano": "it",
}

# Bytes por segundo del formato que entrega el servicio
# (audio-24khz-48kbitrate-mono-mp3 = 48 kbit/s = 6000 bytes/s).
BYTES_POR_SEGUNDO = 6000


class Cancelado(Exception):
    """El usuario detuvo la generación."""


class ErrorDeRed(Exception):
    """No se pudo hablar con el servicio de voces. El mensaje es apto para mostrar al usuario."""


MENSAJE_RED = (
    "No se pudo conectar con el servicio de voces. Revisa tu conexión a Internet "
    "e intenta de nuevo en unos minutos."
)


def _es_error_de_red(exc: BaseException) -> bool:
    import asyncio

    import aiohttp

    return isinstance(exc, (aiohttp.ClientError, asyncio.TimeoutError, TimeoutError, ConnectionError,
                            OSError, edge_tts.exceptions.EdgeTTSException))


# ---------------------------------------------------------------- texto
def limpiar_texto(texto: str) -> str:
    """Quita numeración y tiempos de SRT/VTT y une el texto en una sola línea."""
    lineas = []
    for cruda in texto.replace("﻿", "").splitlines():
        linea = cruda.strip()
        if not linea or linea.upper() == "WEBVTT":
            continue
        if re.fullmatch(r"\d+", linea):
            continue
        if re.match(r"^(\d{1,2}:)?\d{1,2}:\d{2}([,.]\d{1,3})?\s*-->", linea):
            continue
        if re.match(r"^(NOTE|STYLE|REGION)(\s|$)", linea):
            continue
        lineas.append(re.sub(r"<[^>]+>", "", linea))  # etiquetas <i>, <b> de subtítulos
    return re.sub(r"\s+", " ", " ".join(lineas)).strip()


def _leer_docx(datos: bytes) -> str:
    """Extrae los párrafos de un .docx sin dependencias externas."""
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    with zipfile.ZipFile(io.BytesIO(datos)) as z:
        raiz = ElementTree.fromstring(z.read("word/document.xml"))
    parrafos = []
    for p in raiz.iter(ns + "p"):
        partes = []
        for nodo in p.iter():
            if nodo.tag == ns + "t" and nodo.text:
                partes.append(nodo.text)
            elif nodo.tag in (ns + "tab",):
                partes.append(" ")
        parrafos.append("".join(partes))
    return "\n".join(parrafos)


def _leer_pdf(datos: bytes) -> str:
    from pypdf import PdfReader

    lector = PdfReader(io.BytesIO(datos))
    return "\n".join(pagina.extract_text() or "" for pagina in lector.pages)


def _decodificar(datos: bytes) -> str:
    if datos[:2] in (b"\xff\xfe", b"\xfe\xff"):  # UTF-16 (Bloc de notas "Unicode")
        return datos.decode("utf-16")
    for codificacion in ("utf-8-sig", "cp1252"):
        try:
            return datos.decode(codificacion)
        except UnicodeDecodeError:
            continue
    return datos.decode("latin-1")


def leer_documento(nombre: str, datos: bytes) -> str:
    """Convierte el contenido de un archivo en texto listo para narrar."""
    ext = Path(nombre).suffix.lower()
    if ext in (".txt", ".md", ".srt", ".vtt"):
        texto = _decodificar(datos)
        if ext == ".md":
            texto = re.sub(r"^#{1,6}\s*", "", texto, flags=re.M)  # títulos
            texto = re.sub(r"[*_`]{1,3}", "", texto)               # negritas, cursivas
        return limpiar_texto(texto)
    if ext == ".docx":
        return limpiar_texto(_leer_docx(datos))
    if ext == ".pdf":
        texto = limpiar_texto(_leer_pdf(datos))
        if not texto:
            raise ValueError(
                "El PDF no tiene texto digital (parece escaneado). "
                "Copia el texto y pégalo en la app."
            )
        return texto
    raise ValueError("Formato no compatible. Usa TXT, MD, SRT, VTT, DOCX o PDF.")


def nombre_seguro(nombre: str) -> str:
    base = re.sub(r"[^\w\- ]+", "", Path(nombre).stem, flags=re.UNICODE).strip()
    return re.sub(r"\s+", "_", base)[:60] or "narracion"


def ruta_libre(carpeta: Path, base: str, ext: str) -> Path:
    """Devuelve carpeta/base.ext sin sobrescribir archivos existentes."""
    ruta = carpeta / f"{base}{ext}"
    n = 2
    while ruta.exists():
        ruta = carpeta / f"{base}_{n}{ext}"
        n += 1
    return ruta


# ---------------------------------------------------------------- voces
async def obtener_voces() -> list[dict]:
    try:
        return await edge_tts.list_voices()
    except Exception as exc:
        if _es_error_de_red(exc):
            raise ErrorDeRed(MENSAJE_RED) from exc
        raise


def filtrar_voces(voces: list[dict], idioma: str) -> list[dict]:
    codigo = IDIOMAS.get(idioma, idioma)
    elegidas = [v for v in voces if v.get("Locale", "").lower().startswith(codigo)]
    elegidas.sort(key=lambda v: (v.get("Locale", ""), v.get("Gender", ""), v.get("ShortName", "")))
    return elegidas


def etiqueta_voz(v: dict) -> str:
    genero = {"Female": "Mujer", "Male": "Hombre"}.get(v.get("Gender", ""), "Voz")
    nombre = v.get("ShortName", "").split("-")[-1].replace("Neural", "")
    return f"{nombre} · {genero} · {v.get('Locale', '')}"


def formato_porcentaje(valor: float) -> str:
    return f"{int(round(valor)):+d}%"


def formato_hz(valor: float) -> str:
    return f"{int(round(valor)):+d}Hz"


# ---------------------------------------------------------------- audio
ProgresoCallback = Callable[[float, str], Optional[Awaitable[None]]]


async def generar_audio(
    texto: str,
    voz: str,
    *,
    velocidad: str = "+0%",
    tono: str = "+0Hz",
    volumen: str = "+0%",
    progreso: Optional[ProgresoCallback] = None,
    cancelar: Optional[Callable[[], bool]] = None,
) -> tuple[bytes, str]:
    """Narra el texto y devuelve (audio MP3, subtítulos SRT).

    edge-tts divide internamente los textos largos (en trozos de unos 4 KB,
    siempre en un espacio o salto de línea, nunca a mitad de palabra), corrige
    los tiempos de cada trozo para los subtítulos y entrega el audio como una
    sola secuencia de cuadros MP3, sin cabeceras ID3 intermedias. Por eso no
    hace falta ffmpeg ni unir archivos.

    Los errores de conexión se convierten en ErrorDeRed con un mensaje claro.
    """
    texto = texto.strip()
    if not texto:
        raise ValueError("No hay texto para narrar.")

    comunicar = edge_tts.Communicate(
        texto, voz, rate=velocidad, pitch=tono, volume=volumen,
        boundary="SentenceBoundary",
    )
    subtitulos = edge_tts.SubMaker()
    audio = bytearray()
    leido = 0
    total = max(len(texto), 1)

    async def avisar(fraccion: float, mensaje: str):
        if progreso:
            r = progreso(fraccion, mensaje)
            if r is not None:
                await r

    await avisar(0.0, "Conectando con el servicio de voces…")
    try:
        async for trozo in comunicar.stream():
            if cancelar and cancelar():
                raise Cancelado()
            if trozo["type"] == "audio":
                audio.extend(trozo["data"])
            elif trozo["type"] in ("WordBoundary", "SentenceBoundary"):
                subtitulos.feed(trozo)
                leido += len(trozo.get("text", "")) + 1
                segundos = len(audio) // BYTES_POR_SEGUNDO
                await avisar(min(leido / total, 0.99), f"Narrando… {segundos // 60}:{segundos % 60:02d} de audio")
    except Cancelado:
        raise
    except Exception as exc:
        if _es_error_de_red(exc):
            raise ErrorDeRed(MENSAJE_RED) from exc
        raise

    if not audio:
        raise ErrorDeRed("El servicio no devolvió audio. Revisa tu conexión e intenta de nuevo.")
    await avisar(1.0, "Listo")
    return bytes(audio), subtitulos.get_srt()


def duracion_texto(audio: bytes) -> str:
    s = len(audio) // BYTES_POR_SEGUNDO
    return f"{s // 60}:{s % 60:02d}"
