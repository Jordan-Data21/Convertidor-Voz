"""Genera src/assets/LICENCIAS_TERCEROS.txt con las licencias de todo lo que
se incluye dentro de la app (las librerías de Python y sus dependencias).

Uso (en un entorno con solo las dependencias de la app instaladas):
    python -m venv /tmp/lic && /tmp/lic/bin/pip install .
    /tmp/lic/bin/python tools/licencias_terceros.py
"""

import importlib.metadata as md
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "src" / "assets" / "LICENCIAS_TERCEROS.txt"
RAICES = ["flet", "edge-tts", "pypdf"]
APACHE = Path("/usr/share/common-licenses/Apache-2.0")  # Flet no incluye el texto en su paquete


def normalizar(nombre: str) -> str:
    return re.sub(r"[-_.]+", "-", nombre).lower()


def dependencias(nombre, vistos):
    n = normalizar(nombre)
    if n in vistos:
        return
    try:
        d = md.distribution(nombre)
    except md.PackageNotFoundError:
        return
    vistos[n] = d
    for req in d.requires or []:
        if "extra ==" in req:
            continue
        if ";" in req and "platform_system != \"Emscripten\"" not in req and "python_version" not in req:
            continue
        dependencias(re.split(r"[ ;<>=!~\[(]", req, maxsplit=1)[0], vistos)


def main():
    vistos = {}
    for r in RAICES:
        dependencias(r, vistos)

    partes = [
        "VOCES STUDIO - Licencias de terceros / Third-party licenses",
        "=" * 64,
        "",
        "VOCES STUDIO (c) 2026 Jordan Araya Aguilera se distribuye bajo la licencia MIT.",
        "Incluye los siguientes componentes de terceros, cada uno con su propia licencia.",
        "VOCES STUDIO is MIT-licensed and bundles the third-party components below.",
        "",
        "edge-tts se incluye SIN MODIFICACIONES. Su código fuente está disponible en",
        "https://github.com/rany2/edge-tts y en https://pypi.org/project/edge-tts/ .",
        "Puedes reemplazarlo por otra versión compilando la app desde el código fuente",
        "de VOCES STUDIO (https://github.com/Jordan-Data21/Convertidor-Voz).",
        "edge-tts is bundled UNMODIFIED; its source is available at the links above and",
        "you can relink it by building VOCES STUDIO from source.",
        "",
        "La app también incluye el intérprete de Python (licencia PSF,",
        "https://docs.python.org/3/license.html) y el motor de Flutter (licencia BSD;",
        "sus avisos completos van en el archivo NOTICES que Flutter agrega a la app).",
        "",
        "Resumen / Summary (versiones de referencia; la app compilada puede incluir versiones más nuevas de las mismas librerías):",
    ]
    for d in sorted(vistos.values(), key=lambda d: d.metadata["Name"].lower()):
        m = d.metadata
        lic = m.get("License-Expression") or ""
        if not lic:
            cls = [c.split("::")[-1].strip() for c in (m.get_all("Classifier") or []) if c.startswith("License")]
            lic = cls[0] if cls else (m.get("License") or "ver texto / see text")[:60]
        urls = {}
        for u in m.get_all("Project-URL") or []:
            etiqueta, _, enlace = u.partition(",")
            urls[etiqueta.strip().lower()] = enlace.strip()
        url = next((urls[k] for k in ("source", "source code", "repository", "github", "homepage", "home")
                    if k in urls), m.get("Home-page") or f"https://pypi.org/project/{m['Name']}/")
        partes.append(f"  - {m['Name']} {m['Version']}  [{lic}]  {url}")

    for d in sorted(vistos.values(), key=lambda d: d.metadata["Name"].lower()):
        m = d.metadata
        textos = []
        for f in d.files or []:
            nombre = str(f).upper()
            if ".DIST-INFO" in nombre and any(k in nombre for k in ("LICEN", "COPYING", "NOTICE")):
                try:
                    textos.append((str(f).split("/")[-1], f.locate().read_text(encoding="utf-8", errors="replace")))
                except OSError:
                    pass
        if not textos and normalizar(m["Name"]) == "flet" and APACHE.exists():
            textos.append(("LICENSE (Apache-2.0)", APACHE.read_text()))
        partes += ["", "", "#" * 64, f"# {m['Name']} {m['Version']}", "#" * 64]
        for titulo, texto in textos:
            partes += ["", f"--- {titulo} ---", "", texto.strip()]

    SALIDA.write_text("\n".join(partes) + "\n", encoding="utf-8")
    print(f"Escrito {SALIDA} ({len(vistos)} paquetes, {SALIDA.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
