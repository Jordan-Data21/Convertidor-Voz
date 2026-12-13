#!/bin/bash
# Prueba de VOCES STUDIO en un emulador de Android:
# instala el APK, lo abre, escribe un texto, genera la narración y toma capturas.
adb install -r VOCES_STUDIO-Android.apk
PKG=$(adb shell pm list packages | grep -i voces | head -1 | cut -d: -f2 | tr -d '\r'); echo "Paquete: $PKG"
adb shell monkey -p "$PKG" -c android.intent.category.LAUNCHER 1
sleep 45

captura () {  # $1 = nombre
  adb exec-out screencap -p > "$1.png"
  python3 -c "from PIL import Image; im=Image.open('$1.png').convert('RGB'); im.thumbnail((360,800)); im.save('$1.jpg', quality=55)"
  echo "CAPTURA_INICIO $1"; base64 -w0 "$1.jpg"; echo; echo "CAPTURA_FIN"
}

# Busca un texto en la pantalla (accesibilidad) y lo toca
tocar () {
  adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1
  adb shell cat /sdcard/ui.xml > ui.xml
  python3 - "$1" <<'PY'
import re, sys, subprocess
xml = open("ui.xml", encoding="utf-8", errors="ignore").read()
for m in re.finditer(r'<node [^>]*?(?:text|content-desc)="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml):
    if sys.argv[1].lower() in m.group(1).lower():
        x = (int(m.group(2)) + int(m.group(4))) // 2; y = (int(m.group(3)) + int(m.group(5))) // 2
        print("Tocando", repr(m.group(1)[:40]), x, y)
        subprocess.run(["adb", "shell", "input", "tap", str(x), str(y)]); break
else:
    print("No encontré:", sys.argv[1])
PY
}

textos () {
  adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1
  adb shell cat /sdcard/ui.xml | grep -o -E '(text|content-desc)="[^"]+"' | sort -u | head -60
}

pip install -q pillow 2>/dev/null
captura inicio
echo "--- Textos en pantalla al abrir ---"; textos

# Escribir el texto
tocar "Hola, esta es una prueba"
sleep 2
adb shell input text "Hola%sdesde%sAndroid.%sEsta%ses%suna%sprueba%sde%sVOCES%sSTUDIO."
sleep 2
adb shell input keyevent 111   # cerrar teclado (ESC)
adb shell input swipe 540 1800 540 400 300; sleep 1
adb shell input swipe 540 1800 540 400 300; sleep 1
adb shell input swipe 540 1800 540 400 300; sleep 2
tocar "Generar narración"
sleep 25
captura resultado
echo "--- Textos en pantalla después de generar ---"; textos
adb shell pidof "$PKG" && echo "LA APP SIGUE ABIERTA (OK)" || echo "LA APP SE CERRÓ"
adb logcat -d | grep -i -E "python|Traceback|flet" | tail -40 || true
