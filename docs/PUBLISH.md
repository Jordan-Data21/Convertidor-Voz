# How to publish VOCES STUDIO

*Versión en español: [PUBLICAR.md](PUBLICAR.md)*

This guide is for the repository owner. Everything is done on the GitHub website, with no coding.

## 1. Make the repository public
1. Open the repository → **Settings**.
2. Scroll down to **Danger Zone** → **Change repository visibility** → **Make public**.
3. Confirm by typing the repository name.

## 2. Publish a version (the downloads)
Each version with downloads for Windows, Android and Linux is a **Release**. GitHub builds them automatically.

1. On the repository's main page, on the right, click **Create a new release** (or go to *Releases → Draft a new release*).
2. In **Choose a tag** type `v2.0.0` and click **Create new tag: v2.0.0 on publish**.
3. Title: `VOCES STUDIO v2.0.0`.
4. Click **Publish release**.
5. Go to the **Actions** tab. In about 15 to 25 minutes the build finishes and the files appear on the Release automatically:
   - `VOCES_STUDIO-Windows.zip`
   - `VOCES_STUDIO-Android.apk`
   - `VOCES_STUDIO-Linux.tar.gz`

> For a new version, repeat these steps with another number (`v2.0.1`, `v2.1.0`…). First, also update the number in `pyproject.toml` (`version = "..."`) and in `src/main.py` (`VERSION = "..."`).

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
