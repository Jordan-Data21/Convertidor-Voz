# Cómo descargar e instalar VOCES STUDIO

*English: [HOW_TO_DOWNLOAD.md](HOW_TO_DOWNLOAD.md) · También en PDF: [Guia_de_descarga.pdf](Guia_de_descarga.pdf)*

No hace falta saber de computadoras. Solo sigue los pasos en orden.

**Página de descargas:** https://github.com/Jordan-Data21/Convertidor-Voz/releases/latest

---

## 🪟 En la computadora (Windows 10 u 11)

### 1. Descarga el instalador
1. Abre la página de descargas.
2. Baja hasta la parte que dice **Assets**.
3. Haz clic en **`VOCES_STUDIO-Instalador-Windows.exe`**. Se descarga a tu carpeta **Descargas**.

> **Si el navegador dice "no se descarga con frecuencia" o "podría ser peligroso":**
> - **Edge:** pasa el mouse sobre el aviso → clic en los **tres puntitos (…)** → **Conservar** → **Mostrar más** → **Conservar de todas formas**.
> - **Chrome:** clic en **Conservar** (o en la flechita del aviso → **Descargar archivo no seguro**).
>
> Sale porque el archivo es nuevo y todavía poca gente lo ha descargado, no porque tenga algo malo.

### 2. Abre el instalador
Dale **doble clic** a `VOCES_STUDIO-Instalador-Windows.exe` en tu carpeta Descargas.

### 3. Si aparece la pantalla azul "Windows protegió su PC"
Es **normal**. Haz esto:
1. Haz clic en el texto **Más información** (está debajo del mensaje).
2. Aparece un botón nuevo: **Ejecutar de todas formas**. Haz clic ahí.

> **¿Por qué sale?** Windows muestra este aviso con todos los programas que no pagan un "certificado de firma digital", que cuesta cientos de dólares al año. VOCES STUDIO es gratis y de código abierto, por eso no lo tiene. Con el tiempo, a medida que más gente lo descarga, Windows deja de mostrarlo.

### 4. Instala
1. Deja marcada la casilla **Crear un acceso directo en el escritorio** y pulsa **Siguiente**.
2. Pulsa **Instalar**.
3. Pulsa **Finalizar**. La app se abre sola.

No pide contraseña de administrador: se instala solo para tu usuario.

### 5. Úsala
- Abre **VOCES STUDIO** desde el ícono morado del escritorio o desde el menú Inicio.
- Pega tu texto (o pulsa **Abrir documento**), elige la voz y pulsa **Generar narración**.
- El audio queda en **Documentos → VOCES STUDIO**. El botón **Abrir carpeta** te lleva ahí.

**Para desinstalarla:** Configuración → Aplicaciones → busca *VOCES STUDIO* → Desinstalar.

> **¿Prefieres no instalar nada?** Descarga `VOCES_STUDIO-Windows.zip`, haz clic derecho → **Extraer todo**, abre la carpeta y dale doble clic a **`voces-studio.exe`**. La alerta azul puede salir igual; se quita igual que en el paso 3.

---

## 🤖 En el teléfono (Android 7 o más nuevo)

### 1. Descarga la app
1. Desde el teléfono, abre la página de descargas.
2. En **Assets**, toca **`VOCES_STUDIO-Android.apk`**.
3. Si el navegador pregunta si quieres conservar el archivo, toca **Descargar de todas formas** o **Conservar**.

### 2. Ábrela
Toca la notificación de descarga, o abre la app **Archivos** → **Descargas** → `VOCES_STUDIO-Android.apk`.

### 3. Permite la instalación
- Si dice **"Por tu seguridad, el teléfono no permite instalar apps desconocidas de esta fuente"**: toca **Configuración** → activa **Permitir de esta fuente** → vuelve atrás.
- Toca **Instalar**.

### 4. Si aparece Google Play Protect
Puede decir *"App no reconocida"* o *"Play Protect no reconoce al desarrollador de esta app"*. Es **normal** con apps que no vienen de Google Play.
- Toca **Más detalles** → **Instalar de todas formas**.
- Si te ofrece **Enviar app para analizar**, puedes aceptar o no; no cambia nada.

### 5. Úsala
- Abre **VOCES STUDIO**, pega tu texto, elige la voz y toca **Generar narración**.
- Cuando termine, toca **Guardar en el teléfono** o **Compartir** (WhatsApp, Drive, CapCut…).

La app solo usa Internet: no pide cámara, contactos ni ubicación.

---

## ❓ ¿Es seguro?

- **El código es público.** Cualquier persona puede leer en este repositorio exactamente lo que hace la app.
- **GitHub la compila**, no una computadora personal. Cada versión se construye y se prueba automáticamente a partir del código público; puedes verlo en la pestaña *Actions*.
- **Huellas digitales:** en la página de descargas está `SHA256SUMS.txt`, que sirve para comprobar que tu archivo es idéntico al original.
- **Revisión gratuita:** si quieres, sube el archivo a [virustotal.com](https://www.virustotal.com) antes de abrirlo.

## 🛟 Problemas comunes

| Problema | Solución |
|---|---|
| "No se pudo consultar el catálogo de voces" | Revisa tu conexión a Internet y pulsa el botón de actualizar (↻) junto a *Idioma*. |
| El antivirus borró el archivo | Algunos antivirus desconfían de los programas nuevos. Restáuralo desde la cuarentena o agrégalo como excepción. |
| El PDF no se lee | Si es un PDF escaneado (una foto), no tiene texto. Copia el texto y pégalo en la app. |
| Algo más | Abre un reporte en https://github.com/Jordan-Data21/Convertidor-Voz/issues |
