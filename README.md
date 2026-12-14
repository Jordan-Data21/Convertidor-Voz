<p align="center">
  <img src="src/assets/icon.png" width="110" alt="VOCES STUDIO">
</p>

<h1 align="center">VOCES STUDIO</h1>

<p align="center">
  <b>Convierte tus textos y documentos en narraciones MP3 con voces naturales.</b><br>
  Gratis · En español · Para Windows, Android y Linux
</p>

<p align="center">
  <b>Español</b> · <a href="README.en.md">English</a><br><br>
  <a href="https://github.com/Jordan-Data21/Convertidor-Voz/releases/latest"><b>⬇️ Descargar la última versión</b></a>
</p>

<p align="center">
  <img src="docs/img/captura_claro.jpg" width="36%" alt="Captura 1">
  <img src="docs/img/captura_oscuro.jpg" width="36%" alt="Captura 2">
  <img src="docs/img/app_android_listo.jpg" width="21%" alt="Captura Android"><br>
  <sub>Modo claro · Modo oscuro · Android</sub>
</p>

---

## ¿Qué hace?

Escribes o pegas un texto (o abres un documento), eliges una voz y la app crea un archivo **MP3** con la narración. También puede crear los **subtítulos `.srt`** sincronizados, listos para usar en CapCut, YouTube o TikTok.

- 🎙️ Más de 300 voces neuronales en 6 idiomas (español de Costa Rica, México, España, Argentina y más; inglés, portugués, francés, alemán e italiano)
- 📄 Abre archivos **TXT, MD, SRT, VTT, DOCX (Word) y PDF**, o escribe y pega el texto directamente
- ⭐ Guarda tus voces **favoritas**
- 🎚️ Ajusta **velocidad, tono y volumen**
- 🎬 Crea **subtítulos .srt** junto con el audio
- 📏 Acepta guiones largos: la app los divide y une todo en un solo MP3
- 📱 En Android puedes **guardar o compartir** el audio (WhatsApp, Drive, CapCut…)
- 🌙 Modo claro y oscuro según tu sistema

No hace falta saber programar ni instalar Python.

---

## Instalación

📖 **Guía paso a paso con dibujos:** [PDF](docs/Guia_de_descarga.pdf) · [en la web](docs/COMO_DESCARGAR.md)

| Si tienes… | Descarga desde [**Releases**](https://github.com/Jordan-Data21/Convertidor-Voz/releases/latest) |
|---|---|
| 🪟 Computadora con Windows | **`VOCES_STUDIO-Instalador-Windows.exe`** |
| 🤖 Teléfono Android | **`VOCES_STUDIO-Android.apk`** |
| 🐧 Linux | `VOCES_STUDIO-Linux.tar.gz` |

### 🪟 Windows
1. Descarga **`VOCES_STUDIO-Instalador-Windows.exe`** y ábrelo con doble clic.
2. Si sale **"Windows protegió su PC"**: clic en **Más información** → **Ejecutar de todas formas**.
3. **Siguiente** → **Instalar** → **Finalizar**. Queda un ícono en el escritorio. No pide contraseña de administrador.

> **¿Por qué sale esa alerta azul?** Windows la muestra con cualquier programa que no paga un certificado de firma digital (cuesta cientos de dólares al año). VOCES STUDIO es gratis y de código abierto. No significa que tenga virus; el aviso desaparece a medida que más gente lo descarga.

### 🤖 Android
1. Desde el teléfono, descarga **`VOCES_STUDIO-Android.apk`** y ábrelo.
2. Si lo pide, permite **instalar apps de esta fuente**.
3. Si aparece **Play Protect**: **Más detalles** → **Instalar de todas formas**.

> La app no está en Google Play, por eso salen esos avisos. Solo usa Internet: no pide cámara, contactos ni ubicación.

### 🐧 Linux
Descarga `VOCES_STUDIO-Linux.tar.gz`, descomprime (`tar -xzf VOCES_STUDIO-Linux.tar.gz -C voces-studio`) y ejecuta `voces-studio`.

---

## Cómo se usa

1. **Texto:** pulsa *Abrir documento* o escribe o pega tu guion en el cuadro. Puedes editar el texto antes de generar.
2. **Idioma y voz:** elige el idioma y la voz. Toca la ⭐ para guardarla como favorita.
3. **Ajustes:** mueve velocidad, tono y volumen si quieres. Deja marcada la casilla de subtítulos si los necesitas.
4. Pulsa **Generar narración**.

¿Dónde queda el audio?
- **Windows / Linux:** en `Documentos/VOCES STUDIO` (puedes cambiar la carpeta). Los botones *Reproducir* y *Abrir carpeta* te llevan directo.
- **Android:** usa *Guardar en el teléfono* o *Compartir*.

---

## Importante

- **Necesita Internet.** Las voces vienen del servicio de lectura en voz alta de Microsoft Edge, a través de la librería libre [edge-tts](https://github.com/rany2/edge-tts). No hace falta cuenta ni clave.
- **No es un servicio oficial.** Microsoft puede cambiarlo o limitarlo en cualquier momento. Si un día deja de funcionar, revisa si hay una versión nueva de la app.
- **Privacidad:** VOCES STUDIO es solo una interfaz local para la librería libre [edge-tts](https://github.com/rany2/edge-tts). **No tiene servidores propios, no recopila datos y no usa telemetría.** El texto va directo de tu dispositivo al servicio de Microsoft y el audio vuelve directo a ti; tus audios y preferencias se quedan en tu dispositivo. Aun así, Microsoft recibe el texto, así que no narres documentos confidenciales.
- **PDF escaneados:** si el PDF es una foto o escaneo, no tiene texto que leer. Copia el texto y pégalo en la app.
- **Uso de los audios:** revisa los términos de Microsoft si quieres usar las narraciones con fines comerciales.

---

## Para desarrolladores

El código está en `src/`:
- `src/voces_core.py`: lógica sin interfaz (lectura de documentos, catálogo de voces, generación de MP3 y SRT). Es Python puro, sin ffmpeg.
- `src/main.py`: interfaz hecha con [Flet](https://flet.dev), que compila el mismo código para escritorio y móvil.

Para ejecutarlo desde el código:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt      # o:  pip install ".[desktop]"
python src/main.py
```

`requirements.txt` y `pip install ".[desktop]"` instalan lo mismo: Flet con la ventana de escritorio. En `pyproject.toml` la dependencia es `flet` a secas porque eso es lo que va dentro de la app compilada (Windows, Linux y Android); la parte de escritorio es solo para ejecutarla desde el código.

Pruebas: `pip install pytest python-docx reportlab && pytest`

Para compilar tú mismo: `flet build windows`, `flet build apk` o `flet build linux` (Flet descarga Flutter la primera vez).
GitHub Actions compila y prueba las tres versiones en cada cambio. Para publicar una versión nueva cambia el número de `version` en `pyproject.toml`: la página de descargas se crea sola (ver [docs/PUBLICAR.md](docs/PUBLICAR.md)).

---

## Licencia

[MIT](LICENSE) © 2026 Jordan Araya Aguilera.
Usa [edge-tts](https://github.com/rany2/edge-tts) (LGPLv3, incluido sin modificaciones), [Flet](https://flet.dev) (Apache 2.0), [pypdf](https://github.com/py-pdf/pypdf) (BSD) y sus dependencias. Los avisos y textos completos de todas las licencias de terceros están en [`src/assets/LICENCIAS_TERCEROS.txt`](src/assets/LICENCIAS_TERCEROS.txt); ese archivo va dentro de la app (botón ⓘ → *Licencias de terceros*) y junto al programa en Windows y Linux.
Este proyecto no está afiliado a Microsoft.
