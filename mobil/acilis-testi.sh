#!/usr/bin/env bash
# Emülatörde: kur, aç, "KOVE HAZIR" satırını bekle, çökme olmadığını doğrula, ekran görüntüsü al
P=com.sercanyemeni.kovegidem
adb install -r apk/*.apk || exit 1
adb logcat -c; adb shell am start -W -n $P/.MainActivity
for i in $(seq 40); do adb logcat -d | grep -q "KOVE HAZIR" && ok=1 && break; sleep 3; done
sleep 4; adb exec-out screencap -p > acilis.png
adb logcat -d | grep -E "KOVE HAZIR|Capacitor/Console|FATAL EXCEPTION|chromium.*(Error|error)" | tail -20
adb logcat -d | grep -q "FATAL EXCEPTION" && { echo "::error::uygulama çöktü"; exit 1; }
[ -n "$ok" ] && [ -n "$(adb shell pidof $P)" ] || { echo "::error::oyun açılmadı"; exit 1; }
echo "::notice::$(adb logcat -d | grep -o "KOVE HAZIR.*" | tail -1)"
