#!/bin/bash
adb install -r VOCES_STUDIO-Android.apk
PKG=$(adb shell pm list packages | grep -i voces | head -1 | cut -d: -f2 | tr -d '\r'); echo "Paquete: $PKG"
adb shell monkey -p "$PKG" -c android.intent.category.LAUNCHER 1
sleep 60
adb exec-out screencap -p > android.png
adb shell pidof "$PKG" && echo "LA APP SIGUE ABIERTA (OK)" || echo "LA APP SE CERRÓ"
adb logcat -d | grep -i -E "python|flet|serious|Traceback|Error" | tail -60 || true
python3 -c "from PIL import Image; im=Image.open('android.png').convert('RGB'); im.thumbnail((400,900)); im.save('android.jpg', quality=60)" 2>/dev/null || (pip install -q pillow && python3 -c "from PIL import Image; im=Image.open('android.png').convert('RGB'); im.thumbnail((400,900)); im.save('android.jpg', quality=60)")
echo "CAPTURA_INICIO"; base64 -w0 android.jpg; echo; echo "CAPTURA_FIN"
