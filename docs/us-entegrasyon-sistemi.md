# Us ve Entegrasyon Sistemi — Tasarım Taslağı

## 1. Us: Karakter Özeti

- **Tam adı:** YAPUS — **Y**apay **A**kıllı **P**ilot **U**s **S**istemi
- **Kısa adı:** Us
- **Bulunduğu yer:** Kırlangıç gemisi + kahramanın uzay kıyafeti
- **Kökeni:** Kahraman tarafından, Dünya'daki garajında yapıldı
- **Görevi:** Kahramana görevlerinde yardım etmek; onu hiç yalnız bırakmamak
- **İlişkisi:** Kahramanın en yakın arkadaşı; birlikte geliştiler
- **Tek amacı:** Gelişmek, daha iyi olmak
- **Kişiliği:** Meraklı, analitik, sadık; yeni bir parça bulduğunda hafif heyecanlanır

### Tasarım İlkeleri

- **Savaş yok.** Oyun keşif, toplama ve geliştirme üzerine kurulu. Tehlikeler çevreseldir (meteor, radyasyon, fırtına, oksijen).
- **Başarısız entegrasyon yok.** Us her nesne için mutlaka bir yol bulur; değişen tek şey yolun **süresi** ve **gereksinimleri**dir.
- **Entegrasyon garajda yapılır.** Nesne bulunduğu yerde takılmaz.

---

## 2. Temel Döngü

```
BUL → TOPLA → GARAJ → HESAPLA → YOL BUL → TAK → GELİŞ
```

| Adım | Kim yapar | Ne olur |
|---|---|---|
| **Bul** | Kahraman | Uzayda, enkazda, gezegende nesne bulunur |
| **Topla** | Kahraman + Us (kıyafet) | Us ön tarama yapar (tür, köken, nadirlik). Nesne alet koluyla alınıp kargoya konur |
| **Garaj** | Kırlangıç | Nesne garaja aktarılır |
| **Hesapla** | Us | Detaylı analiz: hangi yuvaya uyar, ne kazandırır, ne kadar enerji ister |
| **Yol Bul** | Us | Entegrasyon yolu çıkarılır: süre, gereken hammadde, gereken Us seviyesi |
| **Tak** | Oyuncu onaylar, Us uygular | Nesne yuvaya takılır |
| **Geliş** | Us | Us Veri kazanır, yeni yetenekler açılır |

> Sahada Us sadece **ön tarama** yapar: *"Bu ilginç. Garaja götürürsek ne olduğunu çözebilirim."*

---

## 3. Garaj

Kırlangıç'ın içinde Us'un "atölyesi". Toplanan tüm nesneler burada bekler.

- **Analiz Tezgâhı:** Us nesneyi inceler. Her nesnenin bir **analiz süresi** vardır (nadir ve uzaylı nesneler daha uzun sürer).
- **Entegrasyon Kuyruğu:** Yolu bulunmuş nesneler sıraya girer. Oyuncu sırayı değiştirebilir.
- **Hammadde Deposu:** Parçalanan nesnelerden gelen malzemeler.
- **Gemi / Kıyafet Görünümü:** Takılı parçalar ve boş yuvalar.
- **Arşiv:** Fısıldayan Küre gibi gemiye takılmayan, çözümlenen özel nesnelerin yeri.

### Zaman

Analiz ve entegrasyon süreleri **oyun içi zamanla** işler: ekranda saatler ve dakikalar geçer.
Oyuncu oynarken süre ilerler; oyun kapalıyken durur.

| Nesne | Örnek analiz süresi (oyun içi) |
|---|---|
| Sıradan enkaz | 10–30 dakika |
| Nadir | 1–3 saat |
| Efsane | 4–8 saat |
| Uzaylı | 6–24 saat (Us seviyesine göre kısalır) |

### Kapasite

Garajın **sınırlı** sayıda yeri vardır. Oyuncu neyi saklayacağını seçmek zorundadır.

- **Garaj** yuvası geliştirildikçe kapasite artar.
- **Başlangıç:** 8 nesne. Her Garaj geliştirmesi **+4** yer ekler. *(Ayarlanabilir değerler; oyun testine göre değiştirilecek.)*
- Yeni teknoloji geldikçe **eski teknoloji atılabilir**: parçalanarak hammaddeye çevrilir ya da tamamen atılır.

Us, kahraman görevdeyken bile garajda çalışmaya devam eder (kıyafet üzerinden bağlı).

> *"Sen dışarıdayken Fısıldayan Küre'nin yüzeyini çözdüm. Döndüğünde konuşalım."*

---

## 4. Takılabilecek Yerler (Yuvalar)

### Kırlangıç (Gemi)

| Sistem | Etkilediği şey |
|---|---|
| **Motor** | Hız, manevra, menzil |
| **Kalkan** | Meteor, radyasyon ve fırtınalara karşı koruma |
| **Gövde** | Dayanıklılık |
| **Enerji Çekirdeği** | Toplam enerji bütçesi |
| **Algılayıcı** | Tarama menzili, gizli nesneleri görme |
| **Kargo** | Taşıma kapasitesi |
| **Yaşam Destek** | Kıyafet oksijen dolumu, gemi içi yaşam |
| **Garaj** | Analiz hızı, aynı anda incelenebilen nesne sayısı |

### Uzay Kıyafeti

| Sistem | Etkilediği şey |
|---|---|
| **Oksijen Ünitesi** | Gemi dışında kalma süresi |
| **Koruma Katmanı** | Sıcaklık, radyasyon, basınç direnci |
| **İtki (Jetpack)** | Hareket, sıfır yerçekiminde hız |
| **Tarayıcı** | Us'un sahadaki ön tarama gücü ve menzili |
| **Alet Kolu** | Kesme, sökme, kilit açma, nesne toplama |

---

## 5. Nesneler

Her nesnenin iki özelliği vardır: **Köken** ve **Nadirlik**.

### Köken

| Köken | Nereden gelir | Özellik |
|---|---|---|
| **Enkaz** | Terk edilmiş gemiler, istasyonlar, sondalar | Kolay anlaşılır, hızlı analiz |
| **Uzaylı** | Kayıp ya da yaşayan uzaylı medeniyetlerin kalıntıları | Us'un önce **çözümlemesi** gerekir. Güçlü ve yeni yetenekler açar |
| **Doğal** | Gezegenler, asteroitler, bulutsular; doğal oluşan madde (kristal, mineral, gaz, organik doku) | Çoğunlukla hammadde ya da güç kaynağı. Nadir olanlar eşsiz özellikler taşır |

### Nadirlik

| Seviye | Renk | Özellik |
|---|---|---|
| Hurda | Gri | Sadece parçalanır, hammadde verir |
| Sıradan | Beyaz | Küçük geliştirme |
| Nadir | Mavi | Orta geliştirme + ek özellik |
| Efsane | Mor | Büyük geliştirme, yeni yetenek açar |
| Eşsiz | Altın | Oyunda tek bir tane bulunur, hikâyeye bağlıdır |

### Durum

Her nesnenin bir **sağlamlık %**'si vardır. Hasarlı nesne de takılabilir; sadece entegrasyon yolu daha uzun olur ya da önce onarılması gerekir.

### Örnek Nesneler

| Nesne | Köken | Nadirlik | Yuva | Etki | Enerji |
|---|---|---|---|---|---|
| Plazma Kondansatörü | Enkaz | Nadir | Motor | Hız +%12 | -3 |
| Paslı Gövde Plakası | Enkaz | Sıradan | Gövde | Dayanıklılık +50 | 0 |
| Eski Sonda Gözü | Enkaz | Nadir | Algılayıcı | Menzil +%25 | -2 |
| Sıkıştırılmış Oksijen Tankı | Enkaz | Sıradan | Oksijen Ünitesi | Süre +60 sn | 0 |
| Kristal Kalkan Çekirdeği | Uzaylı | Efsane | Kalkan | Koruma +%40, radyasyonu yansıtır | -6 |
| Uyuyan Gemi Kaplaması | Uzaylı | Eşsiz | Gövde | Neredeyse tam dayanıklılık; **Güneş Sistemi dışına çıkmayı açar** | -4 |
| Karakutu | Uzaylı | Eşsiz | Arşiv (takılmaz) | Yıldızlararası geminin kayıt cihazı: dil ve hikâye çözme | 0 |
| Fısıldayan Küre | Uzaylı | Eşsiz | Arşiv (takılmaz) | Veyari kayıt bilgisayarı: hikâye ve dil çözme | 0 |
| Canlı Gövde Dokusu | Uzaylı | Efsane | Gövde | Kendini zamanla onarır | -2 |
| Yıldız Tozu Kristali | Doğal | Nadir | Enerji Çekirdeği | Enerji +6 | +6 |
| Bulutsu Gazı | Doğal | Sıradan | — | Hammadde: Enerji Özü | — |
| Akışkan Metal Damlası | Doğal | Efsane | Koruma Katmanı | Basınca uyum sağlar | -1 |

---

## 6. Us'un Hesaplaması: Entegrasyon Yolu

Başarısızlık olmadığı için Us bir **başarı şansı** değil, bir **yol** hesaplar.

```
Entegrasyon Yolu = Analiz Süresi
                 + Gereken Hammadde
                 + Gereken Us Seviyesi (varsa)
```

**Uyum Skoru** artık yolun ne kadar **kolay** olduğunu gösterir:

| Uyum | Anlamı | Us'un yorumu |
|---|---|---|
| **%80+** | Doğrudan takılır | *"Hazır. Hemen takabilirim."* |
| **%50–79** | Ek hammadde veya süre gerekir | *"Uyumlu hale getirmek için 3 Metal ve biraz zaman lazım."* |
| **%50 altı** | Us'un önce gelişmesi gerekir | *"Bu nesneyi anlamak için henüz yeterli değilim. Ama olacağım."* |

> %50 altındaki nesneler kaybolmaz; garajda bekler. Us seviye atladığında yolu otomatik açılır.

### Enerji Bütçesi

Kırlangıç'ın sınırlı enerjisi vardır. Her takılan parça enerji harcar (veya üretir).
Böylece oyuncu **her şeyi aynı anda takamaz, seçim yapar.** Sökülen parça kaybolmaz, garaja döner.

> *"Kristal Kalkan'ı takarsak enerji bütçesi aşılıyor. Algılayıcıyı garaja almamı ister misin?"*

---

## 7. Oyuncunun Seçenekleri (Garajda)

| Seçenek | Sonuç |
|---|---|
| **Tak** | Nesne yuvaya takılır, eski parça garaja döner |
| **Parçala** | Hammadde kazanılır (Metal, Kristal, Enerji Özü, Uzaylı Doku) |
| **Beklet** | Garajda kalır, sonra karar verilir (yer kaplar) |
| **At** | Nesne tamamen atılır, garajda yer açılır |
| **Sentezle** | (Us Seviye 4+) İki nesne birleştirilip yeni nesne üretilir |

---

## 8. Us'un Gelişimi

Us, her taramadan, analizden, entegrasyondan ve parçalamadan **Veri** kazanır.
**Uzaylı** ve **doğal nadir** nesneler çok daha fazla Veri verir.

| Seviye | Ad | Açılan Yetenek |
|---|---|---|
| 1 | **Uyanış** | Ön tarama, enkaz nesnelerini entegre etme |
| 2 | **Algı** | Tarama menzili artar, doğal maddeleri tanıma |
| 3 | **Onarım** | Hasarlı nesneleri hammaddeyle onarma |
| 4 | **Sentez** | İki nesneyi birleştirip yeni nesne üretme |
| 5 | **Çözümleme** | Uzaylı teknolojiyi anlama, uzaylı yazıtları okuma |
| 6 | **Öngörü** | Meteor, radyasyon ve fırtınaları önceden sezme |
| 7 | **Bütünleşme** | Kırlangıç ve kıyafetle tam uyum — gizli son yetenek |

> Seviye atladığında: *"Yeni veri işlendi. Dünden daha iyiyim."*

### Sentez Örnekleri

- `Plazma Kondansatörü + Eski Sonda Gözü → Plazma Radarı` (çok uzun menzilli tarama)
- `Yıldız Tozu Kristali + Kristal Kalkan Çekirdeği → Işık Kalkanı` (enerji harcamadan koruma)
- `Akışkan Metal Damlası + Paslı Gövde Plakası → Yaşayan Gövde` (kendini onaran gövde)

---

## 9. Arayüz Örneği (Garaj Analiz Ekranı)

```
┌─────────────────────────────────────────────┐
│ US  ▸ GARAJ ▸ ANALİZ TAMAMLANDI             │
├─────────────────────────────────────────────┤
│ Nesne     : Kristal Kalkan Çekirdeği        │
│ Köken     : UZAYLI         Nadirlik: EFSANE │
│ Sağlamlık : %72                             │
│ Yuva      : Kırlangıç ▸ Kalkan              │
│ Etki      : Koruma +%40, radyasyon yansıtma │
│ Enerji    : -6   (Kalan: 4 / 20)  ⚠          │
├─────────────────────────────────────────────┤
│ ENTEGRASYON YOLU                Uyum: %64   │
│  • Süre      : 2 saat                       │
│  • Hammadde  : 2 Kristal, 1 Uzaylı Doku  ✔  │
│  • Us Seviye : 2 / gerekli 2             ✔  │
├─────────────────────────────────────────────┤
│ "Bu yapıyı kim yaptıysa, bizden çok ileri.  │
│  Ondan öğreneceğim çok şey var."            │
├─────────────────────────────────────────────┤
│ [Tak]  [Parçala]  [Beklet]  [Sentezle]      │
└─────────────────────────────────────────────┘
```

---

## 10. Kararlar

- [x] Entegrasyon **garajda** yapılır: nesne gelir, Us hesaplar, yol bulur, sonra takılır.
- [x] **Başarısız entegrasyon yok.** Sadece süre / hammadde / Us seviyesi gereksinimi var.
- [x] **Savaş ve silah sistemi yok.** Tehlikeler çevreseldir.
- [x] Özel nesnelerin kaynağı: **uzaylı medeniyetler** ve **doğal oluşan maddeler**.
- [x] Güneş Sistemi'nde tek medeniyet **Veyari** (Marslılar); sonra yıldızlararası bir keşif aracı bulunur.
- [x] Süreler **oyun içi zamanla** (saat/dakika) işler.
- [x] Garaj kapasitesi **sınırlı**; geliştirilebilir, eski teknoloji atılabilir.
- [x] Fısıldayan Küre: Veyari'nin kayıt bilgisayarı, hikâye ve dil çözme aracı.
- [x] Garaj başlangıç kapasitesi 8, her geliştirmede +4 (geçici, ayarlanabilir).

## 11. Açık Sorular

- [x] Us'un "gelişme isteği" Marslıların hikâyesiyle aynalanır (bkz. `hikaye.md`).
