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
nodos = []
for node in re.findall(r'<node [^>]*>', xml):
    etiqueta = " ".join(re.findall(r'(?:text|content-desc)="([^"]*)"', node)).strip()
    b = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', node)
    if b and etiqueta:
        nodos.append((etiqueta, b))
buscado = sys.argv[1].lower()
# Primero la coincidencia exacta (el botón), luego la que empieza igual, y al final cualquiera
for elegido in ([n for n in nodos if n[0].lower() == buscado] or
                [n for n in nodos if n[0].lower().startswith(buscado)] or
                [n for n in nodos if buscado in n[0].lower()])[:1]:
    etiqueta, b = elegido
    x = (int(b.group(1)) + int(b.group(3))) // 2; y = (int(b.group(2)) + int(b.group(4))) // 2
    print("Tocando", repr(etiqueta[:40]), x, y)
    subprocess.run(["adb", "shell", "input", "tap", str(x), str(y)])
    break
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
SIZE=$(adb shell wm size | grep -o '[0-9]*x[0-9]*' | tail -1); W=${SIZE%x*}; H=${SIZE#*x}; echo "Pantalla: $W x $H"
# El cuadro de texto está a ~62% del ancho y ~73% del alto en la primera pantalla
adb shell input tap $((W*62/100)) $((H*73/100))
sleep 2
adb shell input text "Hola%sdesde%sAndroid.%sEsta%ses%suna%sprueba%sde%sVOCES%sSTUDIO."
sleep 2
captura escrito
adb shell input keyevent 4   # ocultar teclado (atrás)
sleep 1
for i in 1 2 3 4; do adb shell input swipe $((W/2)) $((H*85/100)) $((W/2)) $((H*20/100)) 400; sleep 1; done
sleep 2
captura abajo
echo "--- Textos abajo ---"; textos
tocar "Generar narración"
sleep 4
captura generando
sleep 25
captura resultado
echo "--- Textos en pantalla después de generar ---"; textos
# --- Android 14: guardar con el selector del sistema (sin permisos de almacenamiento) ---
adb shell input swipe $((W/2)) $((H*85/100)) $((W/2)) $((H*30/100)) 400; sleep 2
tocar "Guardar en el teléfono"
sleep 5
captura guardar
tocar "Save"
sleep 4
echo "--- Archivos en Descargas del teléfono ---"
adb shell ls -la /sdcard/Download/ | grep -i -E "mp3|srt" && echo "MP3 GUARDADO EN DESCARGAS (OK)" || echo "NO APARECE EN DESCARGAS"
sleep 2

# --- Guardar subtítulos ---
tocar "Guardar subtítulos"
sleep 5
tocar "Save"
sleep 4
adb shell ls -la /sdcard/Download/ | grep -i "srt" && echo "SRT GUARDADO EN DESCARGAS (OK)" || echo "SRT NO APARECE"

# --- Compartir ---
tocar "Compartir"
sleep 5
captura compartir
adb shell input keyevent 4; sleep 2

# --- Acerca de ---
for i in 1 2 3 4 5 6; do adb shell input swipe $((W/2)) $((H*40/100)) $((W/2)) $((H*90/100)) 300; done; sleep 2
tocar "Acerca de y privacidad"
sleep 3
captura acerca
tocar "Licencias de terceros"
sleep 3
captura licencias
echo "--- Textos de Acerca de ---"; textos | head -20

adb shell pidof "$PKG" && echo "LA APP SIGUE ABIERTA (OK)" || echo "LA APP SE CERRÓ"
adb logcat -d | grep -i -E "python|Traceback|flet" | tail -40 || true
