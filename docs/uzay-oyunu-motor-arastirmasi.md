# Uzay Oyunu İçin Oyun Motoru Araştırması

> **Durum:** Araştırma notu · **Tarih:** Aralık 2026
> **Varsayım:** Depoda henüz oyun kodu yok. Hangi motorun kullanıldığı ve "gerçekçi"nin ne anlama geldiği (fizik mi, görsellik mi, ölçek mi) netleşince bu not güncellenmeli. Ekip Rust'a geçmeyi planladığı için ([Rust Benimseme Planı](rust-benimseme-plani.md)) Rust seçenekleri ayrıca değerlendirildi.

## 1. Özet

**Öneri:** **Bevy** (Rust) + **big_space** (kayan orijin) + **Avian** (f64 fizik) + **kendi yörünge mekaniği modülümüz**.

**Alternatifler:**
- Görsel editör ve olgun bir araç zinciri isteniyorsa **Godot 4**'ün çift hassasiyetli (double) derlemesi.
- Görsel kalite her şeyden önemliyse ve ekipte C++ bilgisi varsa **Unreal Engine 5**.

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

### 2.1 Bevy (önerilen)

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

### 2.3 Unreal Engine 5

- Görsel gerçekçilikte en güçlü seçenek (Sky Atmosphere, Lumen, Nanite).
- LWC artık yeni projelerde varsayılan olarak kullanılabiliyor. Ancak Epic'in kendi ifadesiyle LWC "çok uzaktaki nesneler" içindir, "çok büyük nesneler" için değil. Forumlarda 1:1 güneş sisteminin tek bir dünya uzayında 64 bit ile bile zorlandığı belirtiliyor.
- Yörünge mekaniği yine kendimiz yazmamız gereken bir modül. Topluluktan örnek olarak UE 5.7 için açık kaynaklı çok ölçekli fizik çerçevesi UETPFCore var.
- Telif, motorun ağırlığı ve Rust planıyla uyumsuzluğu dezavantaj.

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

1. **Kapsamı netleştir:** 1:1 ölçekli güneş sistemi mi, ölçeği küçültülmüş mü (KSP yaklaşık 1:10)? Gerçekçiliğin önceliği fizik mi, görsellik mi?
2. **Prototip (1–2 hafta):** Bevy + `big_space` + Avian f64 ile bir gezegen, bir ay ve bir gemi. Ölçütler: 1 AU uzaklıkta titreme olmaması, kararlı yörünge, 1000x zaman hızlandırmada sapmanın kabul edilebilir kalması.
3. **Karşılaştırma prototipi:** Aynı sahne Godot double derlemesiyle. Bir gün ayrılması yeterli.
4. **Karar:** Prototip sonuçlarına göre motor seçimi ve `orbit-core` crate'inin iskeleti.

## Kaynaklar

- [Bevy 0.18 sürüm notları](https://bevy.org/news/bevy-0-18/) · [Bevy 0.19](https://bevy.org/news/bevy-0-19/) · [Bevy 0.20](https://bevy.org/news/bevy-0-20/)
- [big_space (GitHub)](https://github.com/aevyrie/big_space) · [docs.rs](https://docs.rs/crate/big_space/latest)
- [Avian fizik motoru](https://raw.githubusercontent.com/avianphysics/avian/main/README.md) · [avian3d docs](https://docs.rs/avian3d)
- [Godot: Large world coordinates](https://docs.godotengine.org/en/stable/tutorials/physics/large_world_coordinates.html) · [Godot: GPU'da çift hassasiyet taklidi](https://godotengine.org/article/emulating-double-precision-gpu-render-large-worlds) · [Godot: Jolt Physics](https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html)
- [Unreal: Large World Coordinates](https://dev.epicgames.com/documentation/en-us/unreal-engine/large-world-coordinates-in-unreal-engine-5) · [UE forum: 1:1 ölçekli uzay](https://forums.unrealengine.com/t/is-1-1-real-scale-seamless-space-possible-in-ue-5-4-and-if-possible-how/2106439) · [UE forum: 64 bit koordinatlar](https://forums.unrealengine.com/t/64-bit-coordinate-system/231743) · [UETPFCore](https://forums.unrealengine.com/t/im-open-sourcing-a-multi-scale-physics-framework-for-unreal-engine-uetpfcore-and-im-looking-for-feedback/2694246)
- [Flax: Large Worlds](https://docs.flaxengine.com/manual/editor/large-worlds/index.html)
- [Game Developer: BRUTAL çerçevesi](https://www.gamedeveloper.com/programming/rocketwerkz-c-framework-brutal-is-now-available-for-all-developers) · [Space.com: Kitten Space Agency röportajı](https://www.space.com/entertainment/space-games/kitten-space-agency-is-the-spiritual-successor-to-kerbal-space-program-and-they-have-an-ex-spacex-engineer-on-the-team-interview)
