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
  <a href="../../releases/latest"><b>⬇️ Descargar la última versión</b></a>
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

### 🪟 Windows
1. Entra a [**Releases**](../../releases/latest) y descarga `VOCES_STUDIO-Windows.zip`.
2. Haz clic derecho en el ZIP → **Extraer todo…**
3. Abre la carpeta y da doble clic en **`VOCES STUDIO.exe`**.

> **"Windows protegió su PC"**: aparece porque la app es nueva y no tiene una firma digital de pago. Pulsa **Más información → Ejecutar de todas formas**. El código completo está en este repositorio para que cualquiera lo revise.

### 🤖 Android
1. Desde el teléfono, entra a [**Releases**](../../releases/latest) y descarga `VOCES_STUDIO-Android.apk`.
2. Ábrelo. Si Android lo pide, permite **instalar apps de esta fuente** (el navegador o el gestor de archivos).
3. Pulsa **Instalar**.

> La app no está en Google Play, por eso Android pide ese permiso. Solo usa Internet: no pide acceso a la cámara, contactos ni ubicación.

### 🐧 Linux
1. Descarga `VOCES_STUDIO-Linux.tar.gz` desde [**Releases**](../../releases/latest).
2. Descomprime: `tar -xzf VOCES_STUDIO-Linux.tar.gz -C voces-studio`
3. Ejecuta el programa que está dentro de la carpeta.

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
- **Privacidad:** el texto que narras se envía a Microsoft para crear el audio. No uses documentos confidenciales.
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
pip install -r requirements.txt
python src/main.py
```

Pruebas: `pip install pytest python-docx reportlab && pytest`

Para compilar tú mismo: `flet build windows`, `flet build apk` o `flet build linux` (Flet descarga Flutter la primera vez).
GitHub Actions compila las tres versiones en cada cambio. Para publicar una versión nueva crea una etiqueta, por ejemplo `v2.0.1`, y las descargas aparecen solas en *Releases*.

---

## Licencia

[MIT](LICENSE) © 2026 Jordan Araya Aguilera.
Usa [edge-tts](https://github.com/rany2/edge-tts) (LGPLv3), [Flet](https://flet.dev) (Apache 2.0) y [pypdf](https://github.com/py-pdf/pypdf) (BSD).
Este proyecto no está afiliado a Microsoft.
