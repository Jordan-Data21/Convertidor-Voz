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
  <a href="../../releases/latest"><b>⬇️ Download the latest version</b></a>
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

### 🪟 Windows
1. Go to [**Releases**](../../releases/latest) and download `VOCES_STUDIO-Windows.zip`.
2. Right-click the ZIP → **Extract All…**
3. Open the folder and double-click **`voces-studio.exe`**.

> **"Windows protected your PC"**: you see this because the app is new and doesn't have a paid digital signature. Click **More info → Run anyway**. The full source code is in this repository for anyone to review.

### 🤖 Android
1. On your phone, go to [**Releases**](../../releases/latest) and download `VOCES_STUDIO-Android.apk`.
2. Open it. If Android asks, allow **installing apps from this source** (your browser or file manager).
3. Tap **Install**.

> The app isn't on Google Play, which is why Android asks for that permission. It only uses the Internet: no access to your camera, contacts or location.

### 🐧 Linux
1. Download `VOCES_STUDIO-Linux.tar.gz` from [**Releases**](../../releases/latest).
2. Extract it: `tar -xzf VOCES_STUDIO-Linux.tar.gz -C voces-studio`
3. Run the program inside the folder.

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
- **Privacy:** the text you narrate is sent to Microsoft to create the audio. Don't use confidential documents.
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
pip install -r requirements.txt
python src/main.py
```

Tests: `pip install pytest python-docx reportlab && pytest`

To build it yourself: `flet build windows`, `flet build apk` or `flet build linux` (Flet downloads Flutter the first time).
GitHub Actions builds all three versions on every change. To publish a new version, create a tag such as `v2.0.1` and the downloads show up automatically under *Releases*.

---

## License

[MIT](LICENSE) © 2026 Jordan Araya Aguilera.
Uses [edge-tts](https://github.com/rany2/edge-tts) (LGPLv3), [Flet](https://flet.dev) (Apache 2.0) and [pypdf](https://github.com/py-pdf/pypdf) (BSD).
This project is not affiliated with Microsoft.
