# Mağazaya çıkış

Uygulama kimliği: `com.sercanyemeni.kovegidem`. **İlk yüklemeden sonra değiştirilemez**; başka bir ad istiyorsan önce `mobil/` içinde değiştir.

## Telefonda dene (Android)
GitHub > Actions > "Android uygulaması" > son çalışma > `android-deneme-apk`. Zip içindeki APK'yı telefona kur.

## Google Play
1. Play Console geliştirici hesabı aç (tek seferlik kayıt ücreti, kimlik doğrulaması).
2. İmza anahtarı üret ve **kendin sakla**:
   `keytool -genkeypair -v -keystore imza.jks -alias kove -keyalg RSA -keysize 2048 -validity 10000`
3. Depo > Settings > Secrets and variables > Actions: `IMZA_BASE64` (`base64 -w0 imza.jks` çıktısı), `IMZA_SIFRESI`, `IMZA_ADI` (`kove`). Anahtarı depoya koyma.
4. İş akışını yeniden çalıştır; `android-play-aab` artık imzalıdır.
5. Play Console'da uygulama oluştur, AAB'yi önce test kanalına yükle. Yeni kişisel hesaplarda yayından önce kapalı test şartı olabilir; güncel şartı konsol gösterir.

## App Store
1. Apple Developer Program üyeliği (yıllık ücretli) ve Xcode kurulu bir Mac gerekir.
2. `cd kaynak && npm i && npm run build`, `cd ../mobil && npm i && npx cap sync ios && npx cap open ios`
3. Xcode > Signing & Capabilities > ekibini seç > Product > Archive > Distribute App.

## Formlara yazılacaklar
| Alan | Değer |
|---|---|
| Gizlilik politikası | https://sercanyemeni.github.io/kovHayati/gizlilik.html |
| Veri toplama | Yok (Play "Data safety" ve App Store "App Privacy") |
| Reklam / uygulama içi satın alma | Yok / Yok |
| Kategori | Oyun: Simülasyon |
| Şiddet, kumar, kullanıcı içeriği | Yok |
| Görseller | `android/` 1080x1920, `ios/` 1290x2796, `one-cikan-1024x500.png`, `../ikon/ikon-512.png`, 1024 ikon: `../mobil/assets/icon-only.png` |

## Yeni sürüm
`kaynak/index.src.html` içinde `GAME_VERSION`, `mobil/android/app/build.gradle` içinde `versionName`, Xcode'da sürüm ve yapı numarası artırılır. Play'in yapı numarası CI'da kendiliğinden artar.
