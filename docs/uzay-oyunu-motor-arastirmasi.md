# Uzay Oyunu İçin Oyun Motoru Araştırması

> **Durum:** Araştırma notu · **Tarih:** Aralık 2026
> **Öncelik:** Gerçekçilikte birinci öncelik **görsellik** (Aralık 2026'da netleşti).
> **Varsayım:** Depoda henüz oyun kodu yok. Ekip Rust'a geçmeyi planladığı için ([Rust Benimseme Planı](rust-benimseme-plani.md)) Rust'ın nerede kullanılabileceği ayrıca değerlendirildi.

## 1. Özet

**Öneri:** **Unreal Engine 5** (görseller, sahne, oynanış) + **Rust ile yazılmış yörünge mekaniği kütüphanesi** (`orbit-core`, C FFI ile Unreal eklentisine bağlanır).

**Neden Unreal:**
- Uzaydan yere kesintisiz geçiş yapan fiziksel atmosfer (Sky Atmosphere), hacimsel bulutlar (Volumetric Cloud), dinamik global aydınlatma (Lumen) ve çok yüksek detaylı geometri (Nanite) hazır geliyor.
- 64 bitlik koordinatlar (LWC) yerleşik.
- Fab mağazasında yerden uzaya geçiş yapan hazır gezegen eklentileri var.
- Diğer motorlarda bu kaliteye ulaşmak aylarca render geliştirmesi demek.

**Rust planı ne olacak:** Rust tamamen bırakılmıyor. Motordan bağımsız simülasyon çekirdeği (yörüngeler, zaman hızlandırma, koordinat dönüşümleri) Rust'ta yazılıp test edilir ve Unreal'e bir C++ eklentisi üzerinden bağlanır. Bu, Rust planındaki "FFI ile yavaş/kritik modül" senaryosuna (Bölüm 4) uyuyor.

**Alternatifler:**
- **Bevy** (tamamen Rust): Görsel kalite Unreal'in gerisinde, ama Rust planına tam uyuyor. Görsellik yerine fizik öncelikli olsaydı önerimiz bu olurdu.
- **Godot 4**: Daha hafif ve ücretsiz, ama görsel tavanı Unreal'den belirgin şekilde düşük.

Asıl önemli nokta şu: bir uzay oyununu gerçekçi yapan şey, motordan çok üç teknik sorunun nasıl çözüldüğüdür:

1. **Koordinat hassasiyeti.** 32 bitlik `float`, orijinden birkaç on km uzakta titremeye (jitter) başlar. Gezegen ve güneş sistemi ölçeğinde 64 bit, kayan orijin (floating origin) veya ikisinin birden kullanılması gerekir.
2. **Yörünge mekaniği.** Hiçbir genel amaçlı motor gerçek yörüngeleri hazır olarak vermez. Kütleçekimini, yörünge integrasyonunu (patched conics veya n-cisim) ve zaman hızlandırmayı (time warp) kendimiz yazmamız gerekir. Bu kısım motordan bağımsız bir modül olmalı.
3. **Işık ve atmosfer.** Fiziksel tabanlı atmosfer saçılımı (atmospheric scattering), HDR ve pozlama, tek ve çok güçlü bir ışık kaynağı (güneş), gerçekçi yıldız alanı.

## 2. Motor Karşılaştırması

| | **Bevy (Rust)** | **Godot 4** | **Unreal Engine 5** | **Flax Engine** |
|---|---|---|---|---|
| Dil | Rust | GDScript, C#, C++ (GDExtension) | C++, Blueprint | C#, C++ |
| Büyük dünya desteği | Eklentiyle: `big_space` (tam sayı ızgara + kayan orijin, i8–i128) | Yerleşik "Large World Coordinates" (motoru double ile yeniden derlemek gerekir) | Yerleşik LWC (64 bit, dünya sınırı yaklaşık 88 milyon km) | `UseLargeWorlds` (özel derleme). Render 32 bit, fizik orijin kaydırmalı |
| Fizik hassasiyeti | Avian `f64` + `parry-f64` | Jolt yerleşik, double derlemede 64 bit | Chaos, 64 bit konumlar | PhysX 32 bit + orijin kaydırma |
| Atmosfer / render | 0.18: `ScatteringMedium` ile başka gezegen atmosferleri, atmosfer gölgelemesi, Solari ray tracing. 0.19: contact shadows | İyi, Unreal seviyesinde değil | En güçlüsü: Sky Atmosphere, Nanite, Lumen | İyi |
| Editör | Yok (BSN sahne sistemi kodla çalışıyor, editör henüz geliştiriliyor) | Olgun, hafif | Olgun, ağır | Var |
| Lisans | MIT/Apache, ücretsiz | MIT, ücretsiz | Belli bir gelirin üzerinde %5 telif | Gelire bağlı telif |
| Kararlılık | Her sürümde API kırılıyor (yaklaşık 3–4 ayda bir) | Kararlı | Kararlı | Kararlı, topluluğu küçük |
| Rust planına uyum | ✅ Tam | ⚠️ Rust, GDExtension (godot-rust) ile kullanılabilir | ❌ | ❌ |

### 2.1 Bevy (alternatif: fizik öncelikli olsaydı önerilecekti)

**Neden:**
- Ekibin Rust hedefiyle tam örtüşüyor. CI ([rust-ci.yml](../.github/workflows/rust-ci.yml)) ve kod inceleme ajanı zaten hazır.
- ECS mimarisi, binlerce gök cismini ve gemiyi simüle etmeye uygun.
- `big_space`, Bevy'nin normal `Transform` yapısının üzerine tam sayı ızgaralarla hassasiyet ekliyor. Bu yüzden ekosistemin çoğuyla uyumlu çalışıyor. i128 ızgara ile gözlemlenebilir evren ölçeğine kadar çıkılabiliyor.
- Avian fizik motoru `f64` özelliğiyle çift hassasiyette çalışabiliyor.
- 0.18 sürümündeki `ScatteringMedium` doğrudan başka gezegenlerin atmosferlerini modellemek için tasarlanmış.

**Riskler:**
- **Sürüm takibi.** Bevy 0.20 Ekim 2026'da çıktı. Bulabildiğim en güncel `big_space` (0.12) Bevy 0.18'i, Avian 0.7 ise Bevy 0.19'u destekliyor. Eklentiler motorun arkasından geliyor. Bu yüzden projede tüm bağımlılıkların desteklediği **ortak sürüme sabitlenmeli** (şu an muhtemelen 0.18 veya 0.19). Başlamadan önce crates.io'dan tekrar kontrol edilmeli.
- **Görsel editör yok.** Seviye ve sahne tasarımı kodla veya harici araçlarla yapılır.
- **Render tarafı Unreal kadar olgun değil.**

**Örnek bağımlılıklar (sürümler başlamadan önce doğrulanmalı):**

```toml
[dependencies]
bevy = "0.18"
big_space = "0.12"
avian3d = { version = "0.6", default-features = false, features = ["3d", "f64", "parry-f64"] }
```

### 2.2 Godot 4

- Gerçek bir editör, hızlı prototipleme imkânı ve büyük bir topluluk sunuyor.
- Çift hassasiyet için editörün ve tüm export şablonlarının `precision=double` ile **yeniden derlenmesi** gerekiyor. Çok oyunculu modda sunucu ve istemciler aynı derleme tipini kullanmalı. GDExtension eklentileri de double için yeniden derlenmeli.
- Shader'lar double kullanamıyor. Godot render tarafında çift hassasiyeti tek hassasiyetli float'larla taklit ediyor.
- Jolt fizik artık motora yerleşik.
- Rust kodu `godot-rust` (GDExtension) ile yazılabilir. Yörünge mekaniği modülü Rust'ta tutulup Godot'ya bağlanabilir.

### 2.3 Unreal Engine 5 (önerilen)

**Görsel olarak uzay oyunu için hazır gelenler:**
- **Sky Atmosphere:** Yerden, havadan ve uzaydan bakışı destekliyor. Gezegen eğriliğiyle yerden gökyüzüne ve uzaya geçişi simüle ediyor. Gezegen boyutu `Ground Radius`, atmosfer kalınlığı `Atmosphere Height` ile ayarlanıyor.
- **Volumetric Cloud:** Malzeme tabanlı hacimsel bulutlar. Yerden uzaya geçişler için ışın izlemeli (ray-marched) gölgeler destekleniyor; daha pahalı ama daha doğru.
- **Sky Light Real Time Capture:** Atmosfer, bulut ve sis etkileşimini dinamik gün döngüsünde hesaplıyor.
- **Lumen ve Nanite:** Dinamik global aydınlatma ve çok yüksek poligonlu gemi/istasyon modelleri.
- **Bilinen sorun:** UE-232060 hata kaydına göre küresel atmosferde bulutların ortam ışığı, bulut kuzey kutbundaymış gibi hesaplanıyor. Bu yüzden gece tarafındaki bulutlar parlayabiliyor. 5.7'de düzeltilip düzeltilmediğini doğrulayamadım; prototipte test edilmeli.

**Hazır gezegen eklentileri (Fab; özellikler satıcı beyanı, doğrulanmadı):**
- *Procedural Planet Generation:* Yerden uzaya geçiş, Nanite arazi, çoklu biyom.
- *PlanetGen (AssetPro):* Üzerine inilebilen akışlı (streaming) küresel arazi, kütleçekimi.
- *Metaplanets Creator:* UE 5.7–5.8, çoklu gezegen atmosferleri, çok katmanlı bulutlar, okyanus.
- *SpaceKit:* Gezegenden gezegene uçuş, 6 serbestlik dereceli gemi, uzay yürüyüşü şablonu (UE 5.4–5.8).

Bu eklentilerden birini satın alıp prototipte denemek, gezegen render'ını sıfırdan yazmaktan çok daha hızlı olur.

**Diğer noktalar:**
- LWC artık yeni projelerde varsayılan olarak kullanılabiliyor. Ancak Epic'in kendi ifadesiyle LWC "çok uzaktaki nesneler" içindir, "çok büyük nesneler" için değil. Forumlarda 1:1 güneş sisteminin tek bir dünya uzayında 64 bit ile bile zorlandığı belirtiliyor.
- Yörünge mekaniği yine kendimiz yazmamız gereken bir modül. Topluluktan örnek olarak UE 5.7 için açık kaynaklı çok ölçekli fizik çerçevesi UETPFCore var.
- **Lisans:** Ürün başına ömür boyu brüt gelirin ilk 1 milyon doları muaf, üzeri %5 telif. Epic Games Store satışları telifsiz. Bağlayıcı koşullar için güncel EULA'nın Royalty Addendum bölümü okunmalı.
- **Rust entegrasyonu:** Olgun, resmi bir yol yok. Topluluk projeleri (unreal-rust kavram kanıtı aşamasında; UE 5.7+ için Uika, UERust) var ama hepsi erken aşamada. En güvenli yol: Rust kütüphanesini `cbindgen` ile C başlığı üreten statik/dinamik kütüphane olarak derleyip ince bir Unreal C++ eklentisinden çağırmak. Sınırdan sadece basit tipler (`f64`, diziler, struct) geçmeli; Unreal'in kendi tipleri Rust tarafına taşınmamalı.
- **Dezavantajlar:** Motor ağır (disk, derleme süresi, güçlü donanım ihtiyacı). Oynanış kodu C++ veya Blueprint ile yazılacak, yani ekip C++ öğrenmek zorunda.

### 2.4 Referans: Kitten Space Agency

KSP'nin yaratıcısının da çalıştığı Kitten Space Agency, Unity yerine kendi C# çerçevesi **BRUTAL** üzerinde geliştiriliyor. Sebep, sahne tabanlı render modelinin "nesnelerin birbirine göre çizildiği" bir uzay oyununa yetmemesi. Bu, gerçekçi uzay simülasyonunda motorun sahne modelinden çok **kendi koordinat ve yörünge katmanımızın** belirleyici olduğunu gösteriyor. Bevy'nin ECS'i ile `big_space`'in göreli ızgara modeli bu yaklaşıma yakın.

## 3. Motordan Bağımsız "Gerçekçilik" Bileşenleri

Hangi motor seçilirse seçilsin, bunlar ayrı bir Rust crate'i (`orbit-core` gibi) olarak yazılabilir ve test edilebilir:

| Bileşen | Yaklaşım | Not |
|---|---|---|
| Yörünge yayılımı | Patched conics (KSP tarzı, kararlı, ucuz) veya n-cisim (RK4 ya da simplektik Verlet/Leapfrog) | Uzun süreli kararlılık için simplektik integratör |
| Zaman hızlandırma | Yörüngede analitik Kepler çözümü, itki sırasında sayısal integrasyon | Raylar üzerinde (on-rails) / fizikli mod geçişi |
| Koordinat sistemleri | f64 veya tam sayı ızgara; güneş merkezli → gezegen merkezli → yerel kare | Render ve fizik için kameraya göre konum |
| Efemeris | Gerçek gezegen verisi istenirse NASA JPL efemerisleri | İsteğe bağlı |
| Atmosfer | Rayleigh ve Mie saçılımı, gezegene özel parametreler | Bevy'de `ScatteringMedium` |
| Işık | HDR, otomatik pozlama, tek güçlü yönlü ışık, ışıma (bloom) | Uzayda dolgu ışığı yok, gölgeler sert |
| Atmosfere giriş | Sürtünme, ısınma, plazma efekti | Basitleştirilmiş model yeterli |

Bu katmanın motordan ayrı olması, motor değiştirmeyi de ucuzlatır.

## 4. Önerilen Sonraki Adımlar

1. **Ölçeği netleştir:** 1:1 ölçekli güneş sistemi mi, küçültülmüş mü (KSP yaklaşık 1:10)? Küçültülmüş ölçek hem Unreal'in LWC sınırları hem de görsel okunabilirlik için daha rahat.
2. **Görsel prototip (2 hafta, Unreal 5.7):**
   - Bir gezegen (Sky Atmosphere + Volumetric Cloud), bir ay, bir gemi.
   - Bir hazır gezegen eklentisi (ör. Procedural Planet Generation veya PlanetGen) ile yerden yörüngeye kesintisiz geçiş.
   - Ölçütler: yörüngeden iniş sırasında titreme veya "pop-in" olmaması, gece tarafı bulut hatasının (UE-232060) durumu, hedef donanımda 60 FPS.
3. **Rust köprüsü denemesi (paralel, 1 hafta):** `orbit-core` crate'inin iskeleti (Kepler yörüngesi + zaman hızlandırma), `cbindgen` ile C başlığı, Unreal eklentisinden çağrı. Ölçüt: gemi yörüngesinin Rust'ta hesaplanıp Unreal'de çizilmesi.
4. **Karar:** Prototip sonuçlarına göre Unreal'de devam mı, yoksa Bevy'ye mi dönülecek.

## Kaynaklar

- [Bevy 0.18 sürüm notları](https://bevy.org/news/bevy-0-18/) · [Bevy 0.19](https://bevy.org/news/bevy-0-19/) · [Bevy 0.20](https://bevy.org/news/bevy-0-20/)
- [big_space (GitHub)](https://github.com/aevyrie/big_space) · [docs.rs](https://docs.rs/crate/big_space/latest)
- [Avian fizik motoru](https://raw.githubusercontent.com/avianphysics/avian/main/README.md) · [avian3d docs](https://docs.rs/avian3d)
- [Godot: Large world coordinates](https://docs.godotengine.org/en/stable/tutorials/physics/large_world_coordinates.html) · [Godot: GPU'da çift hassasiyet taklidi](https://godotengine.org/article/emulating-double-precision-gpu-render-large-worlds) · [Godot: Jolt Physics](https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html)
- [Unreal: Sky Atmosphere](https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-atmosphere-component-in-unreal-engine) · [Unreal: Volumetric Cloud](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-cloud-component-in-unreal-engine) · [UE-232060 hata kaydı](https://issues.unrealengine.com/issue/UE-232060) · [Unreal lisansı](https://www.unrealengine.com/en-US/license) · [Unreal SSS](https://www.unrealengine.com/en-US/faq)
- Gezegen eklentileri: [PlanetGen](https://forums.unrealengine.com/t/assetpro-planetgen-procedural-spherical-planet-gravity-streaming-foliage-ue5/2721934) · [Procedural Planet Generation](https://forums.unrealengine.com/t/pirate8888-procedural-planet-generation/2737274) · [Metaplanets Creator](https://forums.unrealengine.com/t/star-matrix-technologies-metaplanets-creator-atmospheres/2835871) · [SpaceKit](https://forums.unrealengine.com/t/assetpro-spacekit-space-game-template-planet-to-planet-spacewalk-board-fly-ue5/2741854)
- Rust–Unreal: [unreal-rust](https://github.com/MaikKlein/unreal-rust) · [UERust](https://github.com/kyunghoon/uer) · [Uika](https://gh.r-mj.com/UnrealCSharp/uika) · [Statik eklenti örneği](https://github.com/shadowmint/ue4-static-plugin)
- [Unreal: Large World Coordinates](https://dev.epicgames.com/documentation/en-us/unreal-engine/large-world-coordinates-in-unreal-engine-5) · [UE forum: 1:1 ölçekli uzay](https://forums.unrealengine.com/t/is-1-1-real-scale-seamless-space-possible-in-ue-5-4-and-if-possible-how/2106439) · [UE forum: 64 bit koordinatlar](https://forums.unrealengine.com/t/64-bit-coordinate-system/231743) · [UETPFCore](https://forums.unrealengine.com/t/im-open-sourcing-a-multi-scale-physics-framework-for-unreal-engine-uetpfcore-and-im-looking-for-feedback/2694246)
- [Flax: Large Worlds](https://docs.flaxengine.com/manual/editor/large-worlds/index.html)
- [Game Developer: BRUTAL çerçevesi](https://www.gamedeveloper.com/programming/rocketwerkz-c-framework-brutal-is-now-available-for-all-developers) · [Space.com: Kitten Space Agency röportajı](https://www.space.com/entertainment/space-games/kitten-space-agency-is-the-spiritual-successor-to-kerbal-space-program-and-they-have-an-ex-spacex-engineer-on-the-team-interview)
