"""Pruebas de la lógica de VOCES STUDIO (no necesitan Internet)."""

import asyncio
import io
import sys
import zipfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import voces_core as core  # noqa: E402


def test_srt_quita_numeros_y_tiempos():
    srt = "1\n00:00:01,000 --> 00:00:03,000\nHola <i>mundo</i>.\n\n2\n00:00:03,500 --> 00:00:05,000\nAdiós.\n"
    assert core.leer_documento("x.srt", srt.encode()) == "Hola mundo. Adiós."


def test_vtt():
    vtt = "WEBVTT\n\nNOTE comentario\n\n00:01.000 --> 00:02.000\nPrimera línea\n"
    assert core.leer_documento("x.vtt", vtt.encode()) == "Primera línea"


def test_markdown_sin_simbolos():
    assert core.leer_documento("x.md", "# Título\n**Negrita** y _cursiva_".encode()) == "Título Negrita y cursiva"


def test_txt_codificaciones():
    assert core.leer_documento("a.txt", "canción ñandú".encode("utf-8-sig")) == "canción ñandú"
    assert core.leer_documento("a.txt", "canción ñandú".encode("cp1252")) == "canción ñandú"
    assert core.leer_documento("a.txt", "canción ñandú".encode("utf-16")) == "canción ñandú"


def test_docx_sin_dependencias():
    xml = (
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        "<w:body><w:p><w:r><w:t>Primer</w:t></w:r><w:r><w:t xml:space=\"preserve\"> párrafo</w:t></w:r></w:p>"
        "<w:p><w:r><w:t>Segundo</w:t></w:r></w:p></w:body></w:document>"
    )
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", xml)
    assert core.leer_documento("a.docx", buf.getvalue()) == "Primer párrafo Segundo"


def test_docx_real():
    docx = pytest.importorskip("docx")
    d = docx.Document()
    d.add_paragraph("Hola desde Word.")
    d.add_paragraph("Segunda línea con tildes: acción.")
    buf = io.BytesIO()
    d.save(buf)
    assert core.leer_documento("a.docx", buf.getvalue()) == "Hola desde Word. Segunda línea con tildes: acción."


def test_pdf_real():
    pytest.importorskip("reportlab")
    from reportlab.pdfgen import canvas

    buf = io.BytesIO()
    c = canvas.Canvas(buf)
    c.drawString(72, 720, "Texto de prueba en PDF.")
    c.save()
    assert "Texto de prueba en PDF." in core.leer_documento("a.pdf", buf.getvalue())


def test_formato_no_compatible():
    with pytest.raises(ValueError):
        core.leer_documento("a.exe", b"x")


def test_nombres_y_rutas(tmp_path):
    assert core.nombre_seguro("Mi guion: final?.docx") == "Mi_guion_final"
    assert core.nombre_seguro("???.txt") == "narracion"
    (tmp_path / "a.mp3").write_bytes(b"")
    assert core.ruta_libre(tmp_path, "a", ".mp3").name == "a_2.mp3"


def test_formatos_ajustes():
    assert core.formato_porcentaje(0) == "+0%"
    assert core.formato_porcentaje(-12.4) == "-12%"
    assert core.formato_hz(5) == "+5Hz"


def test_filtrar_y_etiquetas():
    voces = [
        {"ShortName": "es-CR-MariaNeural", "Gender": "Female", "Locale": "es-CR"},
        {"ShortName": "en-US-GuyNeural", "Gender": "Male", "Locale": "en-US"},
    ]
    es = core.filtrar_voces(voces, "Español")
    assert [v["ShortName"] for v in es] == ["es-CR-MariaNeural"]
    assert core.etiqueta_voz(es[0]) == "Maria · Mujer · es-CR"


class _FalsoCommunicate:
    """Imita edge_tts.Communicate sin conectarse a Internet."""

    def __init__(self, text, voice, **kw):
        self.text, self.voice, self.kw = text, voice, kw

    async def stream(self):
        offset = 0
        for frase in self.text.split(". "):
            yield {"type": "audio", "data": b"\xff\xfb" + b"\x00" * 5998}
            yield {"type": "SentenceBoundary", "offset": offset, "duration": 10_000_000, "text": frase}
            offset += 10_000_000


def test_generar_audio_une_todo(monkeypatch):
    monkeypatch.setattr(core.edge_tts, "Communicate", _FalsoCommunicate)
    pasos = []
    audio, srt = asyncio.run(core.generar_audio(
        "Uno. Dos. Tres", "es-CR-MariaNeural",
        progreso=lambda f, m: pasos.append(f),
    ))
    assert len(audio) == 3 * 6000
    assert core.duracion_texto(audio) == "0:03"
    assert srt.count("-->") == 3 and "00:00:02,000" in srt
    assert pasos[-1] == 1.0


def test_generar_audio_cancelar(monkeypatch):
    monkeypatch.setattr(core.edge_tts, "Communicate", _FalsoCommunicate)
    with pytest.raises(core.Cancelado):
        asyncio.run(core.generar_audio("Uno. Dos", "v", cancelar=lambda: True))


def test_texto_vacio():
    with pytest.raises(ValueError):
        asyncio.run(core.generar_audio("   ", "v"))
