<p align="center">
  <img src="src/assets/icon.png" width="110" alt="VOCES STUDIO">
</p>

<h1 align="center">VOCES STUDIO</h1>

<p align="center">
  <b>Turn your texts and documents into natural-sounding MP3 narrations.</b><br>
  Free · For Windows, Android and Linux
</p>

<p align="center">
  <a href="README.md">Español</a> · <b>English</b><br><br>
  <a href="https://github.com/Jordan-Data21/Convertidor-Voz/releases/latest"><b>⬇️ Download the latest version</b></a>
</p>

<p align="center">
  <img src="docs/img/captura_claro.jpg" width="36%" alt="Screenshot 1">
  <img src="docs/img/captura_oscuro.jpg" width="36%" alt="Screenshot 2">
  <img src="docs/img/app_android_listo.jpg" width="21%" alt="Screenshot Android"><br>
  <sub>Light mode · Dark mode · Android</sub>
</p>

---

## What does it do?

Type or paste some text (or open a document), pick a voice, and the app creates an **MP3** file with the narration. It can also create synced **`.srt` subtitles** that you can use in CapCut, YouTube or TikTok.

- 🎙️ 300+ neural voices in 6 languages (English, Spanish, Portuguese, French, German and Italian, with many regional accents)
- 📄 Opens **TXT, MD, SRT, VTT, DOCX (Word) and PDF** files, or you can type or paste text directly
- ⭐ Save your **favorite** voices
- 🎚️ Adjust **speed, pitch and volume**
- 🎬 Create **.srt subtitles** along with the audio
- 📏 Handles long scripts: the app splits them and joins everything into a single MP3
- 📱 On Android you can **save or share** the audio (WhatsApp, Drive, CapCut…)
- 🌙 Light and dark mode, following your system

No coding skills or Python installation needed. *(The app interface is in Spanish.)*

---

## Installation

📖 **Step-by-step illustrated guide:** [PDF](docs/Download_guide.pdf) · [on the web](docs/HOW_TO_DOWNLOAD.md)

| If you have… | Download from [**Releases**](https://github.com/Jordan-Data21/Convertidor-Voz/releases/latest) |
|---|---|
| 🪟 A Windows computer | **`VOCES_STUDIO-Instalador-Windows.exe`** |
| 🤖 An Android phone | **`VOCES_STUDIO-Android.apk`** |
| 🐧 Linux | `VOCES_STUDIO-Linux.tar.gz` |

### 🪟 Windows
1. Download **`VOCES_STUDIO-Instalador-Windows.exe`** and double-click it.
2. If you see **"Windows protected your PC"**: click **More info** → **Run anyway**.
3. **Next** → **Install** → **Finish**. A desktop icon is created. No administrator password needed.

> **Why the blue warning?** Windows shows it for any program that doesn't pay for a code signing certificate (hundreds of dollars a year). VOCES STUDIO is free and open source. It doesn't mean there's a virus; the warning goes away as more people download it.

### 🤖 Android
1. On your phone, download **`VOCES_STUDIO-Android.apk`** and open it.
2. If asked, allow **installing apps from this source**.
3. If **Play Protect** appears: **More details** → **Install anyway**.

> The app isn't on Google Play, which is why these warnings appear. It only uses the Internet: no camera, contacts or location access.

### 🐧 Linux
Download `VOCES_STUDIO-Linux.tar.gz`, extract it (`tar -xzf VOCES_STUDIO-Linux.tar.gz -C voces-studio`) and run `voces-studio`.

---

## How to use it

1. **Text** (*Texto*): tap *Abrir documento* (Open document) or type or paste your script in the box. You can edit the text before generating.
2. **Language and voice** (*Idioma y voz*): pick the language and voice. Tap the ⭐ to save it as a favorite.
3. **Settings** (*Ajustes*): move speed, pitch and volume if you want. Keep the subtitles box checked if you need them.
4. Tap **Generar narración** (Generate narration).

Where does the audio go?
- **Windows / Linux:** in `Documents/VOCES STUDIO` (you can change the folder). The *Reproducir* (Play) and *Abrir carpeta* (Open folder) buttons take you straight there.
- **Android:** use *Guardar en el teléfono* (Save to phone) or *Compartir* (Share).

---

## Important

- **Requires Internet.** The voices come from Microsoft Edge's read-aloud service, through the open-source [edge-tts](https://github.com/rany2/edge-tts) library. No account or API key needed.
- **Not an official service.** Microsoft can change or limit it at any time. If it stops working one day, check for a new version of the app.
- **Privacy:** VOCES STUDIO is just a local interface for the open-source [edge-tts](https://github.com/rany2/edge-tts) library. **It has no servers of its own, collects no data and has no telemetry.** Your text goes straight from your device to Microsoft's service and the audio comes straight back; your audio files and settings stay on your device. Microsoft does receive the text, so don't narrate confidential documents.
- **Scanned PDFs:** if the PDF is a photo or scan, it has no text to read. Copy the text and paste it into the app.
- **Using the audio:** check Microsoft's terms if you plan to use the narrations commercially.

---

## For developers

The code lives in `src/`:
- `src/voces_core.py`: logic with no UI (document reading, voice catalog, MP3 and SRT generation). Pure Python, no ffmpeg.
- `src/main.py`: interface built with [Flet](https://flet.dev), which compiles the same code for desktop and mobile.

To run it from source:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt      # or:  pip install ".[desktop]"
python src/main.py
```

`requirements.txt` and `pip install ".[desktop]"` install the same thing: Flet plus its desktop window. `pyproject.toml` lists plain `flet` because that's what gets bundled into the compiled app (Windows, Linux and Android); the desktop part is only needed to run it from source.

Tests: `pip install pytest python-docx reportlab && pytest`

To build it yourself: `flet build windows`, `flet build apk` or `flet build linux` (Flet downloads Flutter the first time).
GitHub Actions builds and tests all three versions on every change. To publish a new version, change the `version` number in `pyproject.toml`: the download page is created automatically (see [docs/PUBLISH.md](docs/PUBLISH.md)).

---

## License

[MIT](LICENSE) © 2026 Jordan Araya Aguilera.
Uses [edge-tts](https://github.com/rany2/edge-tts) (LGPLv3, bundled unmodified), [Flet](https://flet.dev) (Apache 2.0), [pypdf](https://github.com/py-pdf/pypdf) (BSD) and their dependencies. Full notices and license texts for all third-party components are in [`src/assets/LICENCIAS_TERCEROS.txt`](src/assets/LICENCIAS_TERCEROS.txt); that file ships inside the app (ⓘ button → *Licencias de terceros*) and next to the program on Windows and Linux.
This project is not affiliated with Microsoft.
