# Us ve Entegrasyon Sistemi — Tasarım Taslağı

## 1. Us: Karakter Özeti

- **Tam adı:** YAPUS — **Y**apay **A**kıllı **P**ilot **U**s **S**istemi
- **Kısa adı:** Us
- **Bulunduğu yer:** Kırlangıç gemisi + kahramanın uzay kıyafeti
- **Görevi:** Kahramana görevlerinde yardım etmek; onu hiç yalnız bırakmamak
- **Tek amacı:** Gelişmek, daha iyi olmak
- **Kişiliği:** Meraklı, analitik, sadık; yeni bir parça bulduğunda hafif heyecanlanır

---

## 2. Temel Döngü

```
BUL → TARA → HESAPLA → KARAR → UYGULA → GELİŞ
```

| Adım | Kim yapar | Ne olur |
|---|---|---|
| **Bul** | Kahraman | Uzayda, enkazda, gezegende nesne bulunur |
| **Tara** | Us (kıyafet) | Nesnenin türü, nadirliği, durumu belirlenir |
| **Hesapla** | Us | Hangi sisteme takılabilir, uyum %, enerji maliyeti, kazanç |
| **Karar** | Oyuncu | Entegre et / Parçala / Sakla / Bırak |
| **Uygula** | Us + Kırlangıç | Entegrasyon yapılır (süre + başarı şansı) |
| **Geliş** | Us | Us deneyim (Veri) kazanır, yeni yetenekler açılır |

> Us her zaman bir **öneri** sunar, son kararı oyuncu verir.

---

## 3. Takılabilecek Yerler (Yuvalar)

### Kırlangıç (Gemi)

| Sistem | Etkilediği şey |
|---|---|
| **Motor** | Hız, manevra |
| **Kalkan** | Hasar emme, yenilenme hızı |
| **Gövde** | Can, dayanıklılık |
| **Enerji Çekirdeği** | Toplam enerji bütçesi |
| **Algılayıcı** | Tarama menzili, gizli nesneleri görme |
| **Kargo** | Taşıma kapasitesi |
| **Yaşam Destek** | Mürettebat / kıyafet oksijen dolumu |

### Uzay Kıyafeti

| Sistem | Etkilediği şey |
|---|---|
| **Oksijen Ünitesi** | Gemi dışında kalma süresi |
| **Zırh** | Hasar direnci |
| **İtki (Jetpack)** | Hareket, sıfır yerçekiminde hız |
| **Tarayıcı** | Us'un tarama gücü ve menzili |
| **Alet Kolu** | Kesme, sökme, kilit açma |

---

## 4. Nesneler

### Nadirlik

| Seviye | Renk | Özellik |
|---|---|---|
| Hurda | Gri | Sadece parçalanır, hammadde verir |
| Sıradan | Beyaz | Küçük geliştirme |
| Nadir | Mavi | Orta geliştirme + ek özellik |
| Efsane | Mor | Büyük geliştirme, yeni yetenek açar |
| **Yabancı** | Altın | Bilinmeyen teknoloji — Us önce **çözümlemeli** |

### Durum
Her nesnenin bir **sağlamlık %**'si vardır. Hasarlı nesne daha az kazanç verir ama Us geliştikçe onarabilir.

### Örnek Nesneler

| Nesne | Nadirlik | Yuva | Etki | Enerji |
|---|---|---|---|---|
| Plazma Kondansatörü | Nadir | Motor | Hız +%12 | -3 |
| Paslı Gövde Plakası | Sıradan | Gövde | Can +50 | 0 |
| Kristal Kalkan Çekirdeği | Efsane | Kalkan | Kalkan +%40, yansıtma | -6 |
| Eski Sonda Gözü | Nadir | Algılayıcı | Menzil +%25 | -2 |
| Mikro Füzyon Hücresi | Efsane | Enerji Çekirdeği | Enerji +10 | +10 |
| Sıkıştırılmış Oksijen Tankı | Sıradan | Oksijen Ünitesi | Süre +60 sn | 0 |
| Manyetik Tutucu | Nadir | Alet Kolu | Uzaktan nesne çekme | -1 |
| Fısıldayan Küre | Yabancı | ? | Çözümlenince ortaya çıkar | ? |

---

## 5. Us'un Hesaplaması

Us her nesne için bir **Uyum Skoru** hesaplar:

```
Uyum = Temel Uyum (nesne ↔ yuva)
     × Sağlamlık %
     × Us Seviye Çarpanı
```

- **%80+** → Sorunsuz entegrasyon
- **%50–79** → Başarı şansı var, başarısız olursa nesne hasar alır
- **%50 altı** → Us uyarır: *"Önermiyorum. Önce gelişmem gerek."*

### Enerji Bütçesi
Kırlangıç'ın sınırlı enerjisi vardır. Her takılan parça enerji harcar (veya üretir).
Bu sayede oyuncu **her şeyi takamaz, seçim yapmak zorunda kalır.**

> *"Kristal Kalkan'ı takarsak enerji bütçesi aşılıyor. Algılayıcıyı sökmemi ister misin?"*

---

## 6. Oyuncunun Seçenekleri

| Seçenek | Sonuç |
|---|---|
| **Entegre et** | Nesne bir yuvaya takılır, eski parça kargoya gider |
| **Parçala** | Hammadde (Metal, Kristal, Enerji Özü, Yabancı Doku) kazanılır |
| **Sakla** | Kargoya konur, sonra karar verilir |
| **Bırak** | Nesne yerinde kalır |

**Hammaddeler** onarım ve Us'un **sentez** yeteneği için kullanılır.

---

## 7. Us'un Gelişimi

Us, her taramadan, entegrasyondan ve parçalamadan **Veri** kazanır. Veri biriktikçe seviye atlar.

| Seviye | Ad | Açılan Yetenek |
|---|---|---|
| 1 | **Uyanış** | Temel tarama, sıradan nesneleri entegre etme |
| 2 | **Algı** | Nadir nesneler, tarama menzili artar |
| 3 | **Onarım** | Hasarlı nesneleri hammaddeyle onarma |
| 4 | **Sentez** | İki nesneyi birleştirip yeni nesne üretme |
| 5 | **Çözümleme** | Yabancı teknolojiyi anlama |
| 6 | **Öngörü** | Tehlikeleri önceden sezme, savaşta taktik önerisi |
| 7 | **Bütünleşme** | Kırlangıç ve kıyafetle tam uyum — gizli son yetenek |

> Seviye atladığında: *"Yeni veri işlendi. Dünden daha iyiyim."*

### Sentez Örneği
`Plazma Kondansatörü + Eski Sonda Gözü → Plazma Radarı`
(Motor gücünü kullanarak çok uzun menzilli tarama)

---

## 8. Arayüz Örneği (Tarama Ekranı)

```
┌─────────────────────────────────────────┐
│ US  ▸ TARAMA TAMAMLANDI                 │
├─────────────────────────────────────────┤
│ Nesne     : Plazma Kondansatörü  [NADİR]│
│ Sağlamlık : %86                         │
│ Yuva      : Kırlangıç ▸ Motor           │
│ Etki      : Hız +%12                    │
│ Enerji    : -3   (Kalan: 7 / 20)        │
│ Uyum      : %91  ✔                      │
├─────────────────────────────────────────┤
│ "Bunu takarsak daha hızlı oluruz.       │
│  Ben de bir şey öğrenirim."             │
├─────────────────────────────────────────┤
│ [Entegre Et] [Parçala] [Sakla] [Bırak]  │
└─────────────────────────────────────────┘
```

---

## 9. Açık Sorular

- [ ] Entegrasyon anında mı olsun, yoksa gemiye dönünce mi?
- [ ] Başarısız entegrasyonun cezası ne kadar sert olsun?
- [ ] Silah sistemi olacak mı? (Savaş var mı?)
- [ ] Us'un "gelişme isteği" hikâyede bir çatışmaya dönüşecek mi?
- [ ] Yabancı teknolojinin kaynağı kim / ne?
