# Guía para publicar VOCES STUDIO

*English version: [PUBLISH.md](PUBLISH.md)*

Esta guía es para el dueño del repositorio. Todo se hace desde la página de GitHub, sin programar.

## 1. Hacer público el repositorio
1. Entra al repositorio → **Settings** (Configuración).
2. Baja hasta **Danger Zone** → **Change repository visibility** → **Make public**.
3. Confirma escribiendo el nombre del repositorio.

## 2. Publicar una versión (la página de descargas)
La página de descargas (**Releases**) se crea **sola**. GitHub compila y prueba la app, y si el número de versión es nuevo, publica los archivos:
- `VOCES_STUDIO-Instalador-Windows.exe` (instalador de Windows)
- `VOCES_STUDIO-Android.apk`
- `VOCES_STUDIO-Windows.zip` (Windows sin instalar) y `VOCES_STUDIO-Linux.tar.gz`
- `Guia_de_descarga.pdf`, `Download_guide.pdf` y `SHA256SUMS.txt`

**Para sacar una versión nueva** (por ejemplo, después de un arreglo):
1. En GitHub abre `pyproject.toml` → ícono del lápiz ✏️ → cambia `version = "2.0.0"` por el número nuevo, por ejemplo `"2.0.1"` → **Commit changes**.
2. Haz lo mismo en `src/main.py` con la línea `VERSION = "2.0.0"`.
3. En unos 25 minutos aparece la versión nueva en **Releases**. El avance se ve en la pestaña **Actions**.

> También puedes hacerlo a mano: **Releases → Draft a new release**, escribe una etiqueta como `v2.0.1` y pulsa **Publish release**. GitHub le agrega los archivos solo.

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
