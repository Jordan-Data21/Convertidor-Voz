# How to download and install VOCES STUDIO

*Español: [COMO_DESCARGAR.md](COMO_DESCARGAR.md) · Also as a PDF: [Download_guide.pdf](Download_guide.pdf)*

No computer skills needed. Just follow the steps in order.

**Download page:** https://github.com/Jordan-Data21/Convertidor-Voz/releases/latest

> The app's interface is in Spanish. Key buttons: *Abrir documento* = Open document · *Generar narración* = Generate narration · *Guardar en el teléfono* = Save to phone · *Compartir* = Share · *Abrir carpeta* = Open folder.

---

## 🪟 On your computer (Windows 10 or 11)

### 1. Download the installer
1. Open the download page.
2. Scroll down to the section called **Assets**.
3. Click **`VOCES_STUDIO-Instalador-Windows.exe`**. It downloads to your **Downloads** folder.

> **If your browser says the file "isn't commonly downloaded" or "could be dangerous":**
> - **Edge:** hover over the warning → click the **three dots (…)** → **Keep** → **Show more** → **Keep anyway**.
> - **Chrome:** click **Keep** (or the small arrow on the warning → **Download unsafe file**).
>
> This happens because the file is new and few people have downloaded it yet, not because something is wrong with it.

### 2. Open the installer
**Double-click** `VOCES_STUDIO-Instalador-Windows.exe` in your Downloads folder.

### 3. If you see the blue "Windows protected your PC" screen
This is **normal**. Do this:
1. Click the **More info** text (under the message).
2. A new button appears: **Run anyway**. Click it.

> **Why does it appear?** Windows shows this warning for every program that doesn't pay for a "code signing certificate", which costs hundreds of dollars a year. VOCES STUDIO is free and open source, so it doesn't have one. Over time, as more people download it, Windows stops showing it.

### 4. Install
1. Keep the **Create a desktop shortcut** box checked and click **Next**.
2. Click **Install**.
3. Click **Finish**. The app opens by itself.

It doesn't ask for an administrator password: it installs only for your user.

### 5. Use it
- Open **VOCES STUDIO** from the purple desktop icon or the Start menu.
- Paste your text (or click **Abrir documento**), pick a voice and click **Generar narración**.
- The audio is saved in **Documents → VOCES STUDIO**. The **Abrir carpeta** button takes you there.

**To uninstall:** Settings → Apps → find *VOCES STUDIO* → Uninstall.

> **Rather not install anything?** Download `VOCES_STUDIO-Windows.zip`, right-click → **Extract All**, open the folder and double-click **`voces-studio.exe`**. The blue warning may still appear; dismiss it the same way as in step 3.

---

## 🤖 On your phone (Android 7 or newer)

### 1. Download the app
1. On your phone, open the download page.
2. Under **Assets**, tap **`VOCES_STUDIO-Android.apk`**.
3. If the browser asks whether to keep the file, tap **Download anyway** or **Keep**.

### 2. Open it
Tap the download notification, or open the **Files** app → **Downloads** → `VOCES_STUDIO-Android.apk`.

### 3. Allow the installation
- If it says **"For your security, your phone is not allowed to install unknown apps from this source"**: tap **Settings** → turn on **Allow from this source** → go back.
- Tap **Install**.

### 4. If Google Play Protect appears
It may say *"Unrecognized app"* or *"Play Protect doesn't recognize this app's developer"*. This is **normal** for apps that don't come from Google Play.
- Tap **More details** → **Install anyway**.
- If it offers to **Send app for a security scan**, you can accept or not; it changes nothing.

### 5. Use it
- Open **VOCES STUDIO**, paste your text, pick a voice and tap **Generar narración**.
- When it's done, tap **Guardar en el teléfono** (save) or **Compartir** (share to WhatsApp, Drive, CapCut…).

The app only uses the Internet: it doesn't ask for your camera, contacts or location.

---

## ❓ Is it safe?

- **The code is public.** Anyone can read exactly what the app does in this repository.
- **GitHub builds it**, not someone's personal computer. Each version is built and tested automatically from the public code; you can see it in the *Actions* tab.
- **Fingerprints:** the download page has `SHA256SUMS.txt`, which lets you check that your file is identical to the original.
- **Free scan:** if you like, upload the file to [virustotal.com](https://www.virustotal.com) before opening it.

## 🛟 Common problems

| Problem | Fix |
|---|---|
| "No se pudo consultar el catálogo de voces" (couldn't load voices) | Check your Internet connection and press the refresh button (↻) next to *Idioma*. |
| Your antivirus deleted the file | Some antivirus programs distrust new programs. Restore it from quarantine or add an exception. |
| A PDF can't be read | If it's a scanned PDF (a photo), it has no text. Copy the text and paste it into the app. |
| Anything else | Open a report at https://github.com/Jordan-Data21/Convertidor-Voz/issues |
