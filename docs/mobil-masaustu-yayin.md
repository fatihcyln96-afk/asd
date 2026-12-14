# Tarayıcı Oyununu Mobil ve Masaüstünde Yayınlama

> **Oyun:** Garajdan Yıldızlara (Three.js r187, claude.ai artifact'i olarak geliştiriliyor)
> **Tarih:** 14 Aralık 2026 · Ücretler ve mağaza kuralları sık değişir, ödeme yapmadan önce resmî sayfadan bir kez daha kontrol edin.
> **[belirsiz]** etiketli maddeler bu araştırmada doğrulanamadı.

## 0. Kısa özet

| Hedef | Önerilen yol | Neden |
|---|---|---|
| Web / itch.io | Vite build + PWA | Neredeyse sıfır maliyet, sonraki her adımın temeli |
| Steam (Windows, Linux, Steam Deck, Mac) | **Electron** + steamworks.js | Her işletim sisteminde aynı Chromium çalışır, WebGL davranışı öngörülebilir. Tauri'de Linux (WebKitGTK) ve macOS (WKWebView) riskleri var |
| Android / Google Play | **Capacitor 8** (alternatif: Bubblewrap/TWA) | Linux'ta derlenebilir, kayıtlar kalıcı depolamada tutulur, oyun internetsiz çalışır |
| iOS / App Store | **Capacitor 8 + bulut macOS derlemesi** (Codemagic veya GitHub Actions) | Mac olmadan derleme ve TestFlight'a yükleme mümkün. En büyük risk: App Store 4.2 incelemesi ve gerçek cihazda test ihtiyacı |

**İlk yıl toplam maliyet:** yaklaşık **224 $** (Steam 100 $ + Apple 99 $/yıl + Google 25 $; itch.io ücretsiz).

## 1. Masaüstü (Steam)

| | **Electron** | **Tauri 2** | **NW.js** | **Electrobun** |
|---|---|---|---|---|
| Çizim motoru | Kendi Chromium'u (Electron 39 → Chromium 142) | İşletim sisteminin webview'i: WebView2 (Windows), WKWebView (macOS), WebKitGTK (Linux) | Kendi Chromium'u (0.117 → Chromium 154) | Sistem webview'i veya isteğe bağlı Chromium (CEF) |
| Paket boyutu | 80–200+ MB | 2–15 MB | Electron'a yakın | Seçime göre |
| Steamworks | steamworks.js (bakımlı fork'u `@pipelab/steamworks.js`) | Hazır Tauri 2 eklentisi yok; steamworks-rs ile eklentiyi kendimiz yazmamız gerekir | Greenworks (bakımı zayıf) | [belirsiz] |

**Neden Electron:**
- **Tek çizim motoru:** Her platformda aynı Chromium çalışır, test yükü üç motordan bire iner.
- **Steam Deck güvenli:** Steam Deck SteamOS (Linux) çalıştırır. Tauri'nin Linux'ta kullandığı WebKitGTK'de NVIDIA'da boş ekran ve render hataları ile Gamepad API sorunları raporlanmış.
- **macOS performansı:** Tauri'nin macOS'ta kullandığı WKWebView'de WebGL'in takıldığına dair forum raporları var.
- **Linux'tan derleme:** Windows ve Linux derlemeleri Linux'ta üretilebilir.
- **Bedeli:** İndirme boyutu yaklaşık 100 MB büyür. Bir oyun için sorun değil.

**Steamworks zorunlu değil.** Başarımlar ve Steam Cloud sonradan eklenebilir. steamworks.js'te Electron overlay'i ile ilgili açık hata kayıtları var.

**Steam Deck "Verified" şartları:**
- Tüm içerik kontrolcüyle oynanabilmeli.
- Metin girişi gerekiyorsa ekran klavyesi açılmalı.
- Çözünürlük 1280x800 (veya 1280x720) olmalı.
- En küçük yazı en az 9 piksel yüksekliğinde olmalı.

Valve önce Linux derlemesini test eder. Sorun çıkarsa Windows derlemesini Proton altında dener.

**macOS:** Apple Developer hesabı ve imzalama/notarization için macOS CI gerektirir. En sona bırakılabilir.

## 2. Mobil

- **Capacitor 8 (önerilen):**
  - Sürüm 8.5 (Temmuz 2026). Node 22+ gerektirir.
  - Oyun dosyaları uygulamanın içine gömülür ve internetsiz çalışır.
  - Android derlemesi Linux'ta yapılabilir.
- **Cordova:** Önerilmez. Ekosistem Capacitor'a kaydı.
- **Tauri 2 mobil:** Kararlı, ama eklenti ekosistemi Capacitor'dan zayıf.
- **PWA + TWA (Bubblewrap), yalnız Google Play için:**
  - En basit yol. Oyun cihazdaki Chrome'da çalışır.
  - Ama oyunun bir HTTPS alan adında barındırılması gerekir ve kayıtlar tarayıcı depolamasında kalır.
- **Ionic Appflow:** Yeni satışlar durduruldu. Önerilmez.

**App Store 4.2 (Minimum İşlevsellik) kuralı:**
- Uygulama "yeniden paketlenmiş bir web sitesinden fazlası" olmalı.
- Bizim lehimize olanlar: her şeyin paket içinde olması, internetsiz çalışması, tam ekran ve dokunmatik kontrollü olması.
- Ek önlemler: titreşim (haptics), cihazın kendi kayıt depolaması, istenirse Game Center.
- Onay garantisi yok [belirsiz].

**Mac olmadan iOS:**
- **Bulut derleme:**
  - Codemagic, kişisel hesapta ayda 500 dakika ücretsiz macOS veriyor (sonrası 0,095 $/dk).
  - GitHub Actions macOS makineleri de kullanılabilir.
- **Gerçek cihazda test şart:** WKWebView'de WebGL performansı ve çökmeler ancak gerçek cihazda görülür. Testi TestFlight ile kendi iPhone'unda yapabilirsin.
- **SDK şartı:** Nisan 2026'dan beri yüklemeler Xcode 26 ve iOS 26 SDK ile derlenmiş olmalı.

**Google Play:** Kişisel geliştirici hesaplarında yayından önce **12 test kullanıcısıyla 14 gün kesintisiz kapalı test** zorunlu.

## 3. Maliyetler

| Platform | Ücret | Not |
|---|---|---|
| Steam Direct | 100 $ / oyun, tek sefer | 1.000 $ brüt gelire ulaşınca geri ödenir. Steam payı %30 |
| Apple Developer | 99 $ / yıl | iOS ve macOS notarization için |
| Google Play | 25 $, tek sefer | 12 test kullanıcısı / 14 gün kuralı |
| itch.io | Ücretsiz | Gelir payını geliştirici belirler (varsayılan %10) |
| Codemagic | Ayda 500 dk ücretsiz | Sonrası 0,095 $/dk |

## 4. Kodda yapılacak hazırlıklar

1. **CDN yerine yerel bağımlılık:**
   - importmap ve jsDelivr kaldırılır. Three.js npm'den kurulur, Vite ile tek pakete derlenir.
   - Mağaza uygulamalarında koda uzaktan erişmek hem internetsiz çalışmayı bozar hem de inceleme riski yaratır.
2. **Varlıklar:**
   - base64 olarak gömülü `.glb.js` dosyaları gerçek `.glb` dosyalarına çevrilir (yaklaşık %33 küçülme).
   - İsteğe bağlı: gltf-transform ile meshopt/Draco sıkıştırma ve KTX2 dokular. Mobil GPU belleği için önemli.
3. **PWA:** `vite-plugin-pwa` ile manifest ve service worker eklenir.
4. **Kayıt katmanı:**
   - Mobil işletim sistemleri webview'in localStorage'ını silebilir.
   - `kayit.js` bir soyutlamanın arkasına alınır: web'de localStorage, Capacitor'da Preferences, Electron'da `userData` altında bir JSON dosyası.
   - Kayıt formatına sürüm alanı ve taşıma (migration) fonksiyonu eklenir.
   - iOS'ta privacy manifest'e UserDefaults gerekçesi eklenir.
5. **Arka plana geçince:**
   - `visibilitychange` ve Capacitor `appStateChange` olayları dinlenir.
   - Oyun döngüsü durdurulur, `AudioContext.suspend()` çağrılır, kayıt alınır.
6. **Kontrolcü (Gamepad API):**
   - Steam ve Steam Deck için pratikte zorunlu.
   - `girdi.js` klavye, dokunmatik ve kontrolcüyü aynı eylemlere eşlemeli.
   - Menüler de kontrolcüyle gezilebilmeli.
7. **Mobil performans:**
   - Oyunda piksel oranı sınırı ve otomatik kalite ayarı zaten var.
   - Bloom düşük kalitede zaten kapanıyor.
   - Eklenecekler: `webglcontextlost` olayını yakalamak, doku boyutlarını küçültmek.
8. **Ekran:** `viewport-fit=cover` ve `env(safe-area-inset-*)` ile çentik ve alt çubuk alanları hesaba katılır. Steam Deck için 16:10 oran.
9. **Yaş derecelendirmesi:**
   - Apple, Google (IARC) ve Steam anketleri doldurulur.
   - Şiddet içermeyen bir keşif oyunu muhtemelen en düşük kategoride çıkar.
10. **Gizlilik politikası:** Herkese açık bir URL gerekir. Veri toplanmıyorsa kısa bir sayfa yeterli (ör. GitHub Pages).

## 5. Önerilen yol (kaba süreler: kodu Claude yazar, test ve hesap işlerini Fatih yürütür)

1. **Vite build + PWA + itch.io (2–4 gün):** npm'e geçiş, GLB dosyaları, kayıt katmanı, arka planda duraklatma. Hepsi bulut konteynerinde yapılabilir.
2. **Steam, Electron ile (1–2 hafta + Valve incelemesi):**
   - Dosyaya kayıt, kontrolcü desteği, Windows ve Linux derlemeleri.
   - Mağaza sayfası ve görselleri senin işin.
   - Steam Deck testi.
   - Başarımlar ve bulut kayıt sonra eklenebilir.
3. **Android, Capacitor 8 ile (1 hafta + 14 gün zorunlu kapalı test):** İmzalı AAB Linux'ta üretilir.
4. **iOS, Capacitor 8 + Codemagic ile (1–2 hafta + inceleme turları):** TestFlight ile kendi iPhone'unda test. En riskli adım.
5. **İsteğe bağlı:** Steam macOS derlemesi, başarımlar, Steam Deck Verified cilası.

## 6. Belirsizlikler

- Bu oyunun WKWebView (iOS/macOS) ve WebKitGTK (Linux) üzerindeki gerçek FPS'i. Cihazda ölçülmeli.
- steamworks.js overlay'inin güncel Electron'da güvenilir çalışıp çalışmadığı.
- App Store 4.2 incelemesinin sonucu.
- 2026 Google Play hedef API seviyesi ve Steam "Coming Soon" bekleme süresi.

## Kaynaklar

- Electron 39: https://electronjs.org/blog/electron-39-0 · NW.js 0.117: https://groups.google.com/g/nwjs-general/c/MHNQvSIbxpc · Electrobun: https://blackboard.sh/blog/electrobun-v1/
- Tauri Linux grafik sorunları: https://v2.tauri.app/develop/debug/linux-graphics/ · WebKitGTK Gamepad: https://bugs.webkit.org/show_bug.cgi?id=258264 · WKWebView performansı: https://forum.babylonjs.com/t/performance-between-safari-and-wkwebview-tauri/60811
- steamworks.js: https://www.npmjs.com/package/steamworks.js · Overlay hata kaydı: https://www.github.com/ceifa/steamworks.js/issues/102 · Three.js oyununu Steam'e çıkarmak: https://www.summerengine.com/make-great-games/threejs-game-on-steam
- Steam Deck uyumluluğu: https://partner.steamgames.com/doc/steamdeck/compat · Proton: https://partner.steamgames.com/doc/steamdeck/proton · Steam Direct ücreti: https://partner.steamgames.com/doc/gettingstarted/appfee
- Capacitor 8: https://ionic.io/blog/announcing-capacitor-8 · 8.5: https://ionic.io/blog/capacitor-8-5-released · Preferences: https://capacitorjs.com/docs/apis/preferences · Tauri 2: https://v2.tauri.app/blog/tauri-20/
- PWA'yı Play'e taşımak: https://developers.google.com/codelabs/pwa-in-play · Play test kuralı: https://support.google.com/googleplay/android-developer/answer/14151465
- App Store kuralları: https://developer.apple.com/app-store/review/guidelines/#minimum-functionality · 4.2 tartışması: https://developer.apple.com/forums/thread/704430 · Yaş derecelendirmesi: https://developer.apple.com/news/upcoming-requirements?id=07242025a · Apple Developer: https://developer.apple.com/programs/whats-included/
- Codemagic fiyatları: https://docs.codemagic.io/billing/pricing/ · itch.io gelir payı: https://itch.io/updates/open-revenue-sharing · Ionic Appflow duyurusu: https://ionic.io/blog/?p=6282
