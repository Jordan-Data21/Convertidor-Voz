# How to publish VOCES STUDIO

*Versión en español: [PUBLICAR.md](PUBLICAR.md)*

This guide is for the repository owner. Everything is done on the GitHub website, with no coding.

## 1. Make the repository public
1. Open the repository → **Settings**.
2. Scroll down to **Danger Zone** → **Change repository visibility** → **Make public**.
3. Confirm by typing the repository name.

## 2. Publish a version (the download page)
The download page (**Releases**) is created **automatically**. GitHub builds and tests the app and, if the version number is new, publishes the files:
- `VOCES_STUDIO-Instalador-Windows.exe` (Windows installer)
- `VOCES_STUDIO-Android.apk`
- `VOCES_STUDIO-Windows.zip` (portable Windows) and `VOCES_STUDIO-Linux.tar.gz`
- `Guia_de_descarga.pdf`, `Download_guide.pdf` and `SHA256SUMS.txt`

**To release a new version** (for example, after a fix):
1. On GitHub open `pyproject.toml` → pencil icon ✏️ → change `version = "2.0.0"` to the new number, e.g. `"2.0.1"` → **Commit changes**.
2. Do the same in `src/main.py` on the line `VERSION = "2.0.0"`.
3. In about 25 minutes the new version appears under **Releases**. You can follow progress in the **Actions** tab.

> You can also do it by hand: **Releases → Draft a new release**, type a tag like `v2.0.1` and click **Publish release**. GitHub attaches the files automatically.

## 3. Help people find it
On the main page, click the gear ⚙️ next to **About**:
- **Description:** `Convierte textos y documentos en narraciones MP3 con voces naturales. Windows, Android y Linux. / Text-to-speech MP3 app.`
- **Topics:** `text-to-speech`, `tts`, `edge-tts`, `voz`, `narracion`, `espanol`, `flet`, `android`, `windows`, `python`
- Check **Releases** so the downloads are visible.

Ideas to spread the word:
- Share the *Releases* link in content creator groups (TikTok/YouTube faceless channels) and student groups.
- A short video showing a text turning into audio with subtitles.
- Post on Reddit (r/costarica, r/programacion, r/Python) explaining what problem it solves.

## 4. If something goes wrong
- **The build fails (red cross in Actions):** open the failing step and copy the error message. That's what's needed to fix it.
- **The app says it can't load the voice catalog:** check your Internet. If it happens to everyone, Microsoft may have changed its service: update `edge-tts` in `pyproject.toml` and publish a new version.
