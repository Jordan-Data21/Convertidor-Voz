# Guía para publicar VOCES STUDIO

*English version: [PUBLISH.md](PUBLISH.md)*

Esta guía es para el dueño del repositorio. Todo se hace desde la página de GitHub, sin programar.

## 1. Hacer público el repositorio
1. Entra al repositorio → **Settings** (Configuración).
2. Baja hasta **Danger Zone** → **Change repository visibility** → **Make public**.
3. Confirma escribiendo el nombre del repositorio.

## 2. Publicar una versión (las descargas)
Cada versión con descargas para Windows, Android y Linux es una **Release**. GitHub las compila solo.

1. En la página principal del repositorio, a la derecha, pulsa **Create a new release** (o ve a *Releases → Draft a new release*).
2. En **Choose a tag** escribe `v2.0.0` y pulsa **Create new tag: v2.0.0 on publish**.
3. Título: `VOCES STUDIO v2.0.0`.
4. Pulsa **Publish release**.
5. Ve a la pestaña **Actions**. En unos 15 a 25 minutos termina la compilación y los archivos aparecen solos en la Release:
   - `VOCES_STUDIO-Windows.zip`
   - `VOCES_STUDIO-Android.apk`
   - `VOCES_STUDIO-Linux.tar.gz`

> Para una versión nueva repite los pasos con otro número (`v2.0.1`, `v2.1.0`…). Antes cambia también el número en `pyproject.toml` (`version = "..."`) y en `src/main.py` (`VERSION = "..."`).

## 3. Que la gente lo encuentre
En la página principal, pulsa el engranaje ⚙️ junto a **About**:
- **Description:** `Convierte textos y documentos en narraciones MP3 con voces naturales. Windows, Android y Linux. / Text-to-speech MP3 app.`
- **Topics:** `text-to-speech`, `tts`, `edge-tts`, `voz`, `narracion`, `espanol`, `flet`, `android`, `windows`, `python`
- Marca **Releases** para que se vean las descargas.

Ideas para darlo a conocer:
- Comparte el enlace de *Releases* en grupos de creadores de contenido, de TikTok/YouTube faceless y de estudiantes.
- Un video corto mostrando cómo un texto se convierte en audio con subtítulos.
- Publica en Reddit (r/costarica, r/programacion, r/Python) explicando qué problema resuelve.

## 4. Si algo falla
- **La compilación falla (cruz roja en Actions):** abre el paso con error y copia el mensaje. Con eso se puede corregir.
- **La app dice que no puede consultar el catálogo:** revisa Internet. Si le pasa a todos, puede que Microsoft haya cambiado su servicio: actualiza `edge-tts` en `pyproject.toml` y publica una versión nueva.
