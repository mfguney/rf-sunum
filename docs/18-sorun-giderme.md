# 18. Sorun giderme ve başvuru

Menzil düşükse nereden başlanır, tasarımdan önce ne denetlenir.

[← Örnek projeler](17-ornek-projeler.md) · [İçindekiler](../README.md#icindekiler) · [Kaynaklar →](19-kaynaklar.md)

**Bu bölümde**

* Menzil düşük: belirtiden nedene
* En pahalı on hata
* Gerber göndermeden önce 16 soru
* Yakın gelecek: 2027-2030
* Kaynaklar ve devamı
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Menzil düşük: belirtiden nedene

| Belirti | Olası neden | İlk test | Çözüm |
|---|---|---|---|
| TX gücü normal, menzil yarım | Anten verimi / kasa | Kasayı çıkar, RSSI farkına bak | Yeniden ayar, boş alan |
| RX kötü, TX iyi | Kart içi gürültü | DC-DC ve ekranı kapat, RSSI tabanı | Yerleşim, filtre, ekranlama |
| Yalnız bazı kanallar kötü | Kristal harmoniği, dar bant anten | Kanal başına duyarlılık | Kristal değiştir, anteni genişlet |
| Elde tutunca kopuyor | Yakın alan yüklemesi | Elli ve elsiz S11 | Anteni uzak kenara, çeşitleme |
| Kartlar arası büyük fark | Eşleme toleransı, soğuk lehim | 5 kart VNA | ±0,1 pF, daha düşük Q'lu ağ |
| Soğukta/sıcakta kopuyor | Kristal kayması | Isı odasında frekans | TCXO, AFC, geniş RX bandı |
| Kısa mesafede hata | Alıcı doyumu | 20 dB zayıflatıcı | Güç denetimi (TPC) |
| USB 3 takılınca BLE ölüyor | 5 Gbit/s spektrumu 2,4 GHz'de | USB 2 ile dene | Ekranlı konnektör, uzaklık |

## En pahalı on hata

Anteni en sona bırakmak

Boş alanı yalnız üst katmanda açmak

Üretici kartından farklı boyda karta aynı çip anteni koymak

RF izi altında toprağı bölmek

π ağına yer bırakmamak

Ayarı kasasız ve pilsiz yapmak

S11'e bakıp verimi ölçmemek

Metal kutuya iç anten koymak

Üretici kristal ve bobin değerlerini kopyalayıp doğrulamamak

Sertifikayı prototipten sonra düşünmek

## Gerber göndermeden önce 16 soru

**Anten ve RF hattı**

* Anten kısa kenarda ya da köşede mi?
* Boş alan bütün katmanlarda mı, üretici ölçüsünde mi?
* Kart uzun kenarı ≥ λ/4 mü?
* 50 Ω genişliği üreticinin katmanıyla mı hesaplandı?
* RF izi altında toprak kesintisiz mi?
* Dikiş via aralığı ≤ λg/20 mi?
* π ağı antene yakın, şöntlerde ikişer via var mı?
* u.FL ya da test noktası var mı?

**Sistem**

* Kristal altı temiz, yük kondansatörü hesaplı mı?
* DC-DC antenden en uzak köşede mi?
* PA beslemesinde yeterli kondansatör var mı?
* ESD diyotu ≤ 0,3 pF mi?
* Çoklu radyoda yalıtım ve filtre planı var mı?
* Kasa malzemesi, boya ve metal parçalar onaylı mı?
* Bölge sürümleri (868/915) BOM'da ayrı mı?
* Test ve kalibrasyon için üretim planı var mı?

## Yakın gelecek: 2027-2030

| Gelişme | Durum (Aralık 2026) | Tasarıma etkisi |
|---|---|---|
| Bluetooth yüksek hız (HDT) | Core 6.3'te yok, hedef ≈ 7,5-8 Mbit/s | Ses ve OTA için 2027+ çiplerini izle |
| IEEE 802.15.4ab (UWB) | Taslak son aşamada; ST64UWB ilk örneklerden | Yeni UWB tasarımında 4ab destekli çip iste |
| Wi-Fi 8 | Taslak 2.x, onay Mayıs 2028 beklentisi | Wi-Fi 6/7 ile devam |
| 6G | 3GPP Rel-21 ilk belirtim Mart 2029; WRC-27 bantları 4,4-4,8 / 7,125-8,4 / 14,8-15,35 GHz | 7-15 GHz anten ve ön uç becerisi değer kazanır |
| Doğrudan uydu | NB-IoT NTN modülleri satışta | L/S bandı anten ve gökyüzü görüşü |
| Ortam gücüyle IoT | 3GPP ve 802.11 çalışmaları | Pilsiz etiket, geri saçılım |
| Kablosuz algılama | Wi-Fi (802.11bf), 5G/6G ISAC | Aynı radyo hem haberleşir hem algılar |

## Kaynaklar ve devamı

**Kitap**

* Balanis, Antenna Theory
* Pozar, Microwave Engineering
* Kraus, Antennas
* Razavi, RF Microelectronics
* Richards, Fundamentals of Radar Signal Processing
* Bogatin, Signal and Power Integrity

**Uygulama notu**

* TI AN058 (SWRA161): anten seçim kılavuzu
* TI SWRU120: 2,4 GHz IFA ölçüleri
* Silicon Labs AN1493: Channel Sounding antenleri
* Nordic: nRF serisi anten ayar rehberi
* Semtech AN1200.13: LoRa hesaplayıcı
* Qorvo DW3000 Hardware Design Guide

**Mevzuat ve standart**

* BTK muaf cihaz teknik ölçütleri; ERC/REC 70-03
* ETSI EN 300 220, 300 328, 302 065; FCC Part 15
* ITU-R P.525, P.676, P.838

**Bu depo**

* docs/: ayrıntılı bölümler
* rfkit/: hesap kütüphanesi · ornekler/: benzetimler
* veri/: bant, teknoloji, anten ve program tabloları

## Derinlemesine

### Beş dakikalık teşhis

```mermaid
flowchart TD
  A[Menzil düşük] --> B{İletken TX gücü doğru mu?}
  B -->|hayır| B1[Eşleme, PA beslemesi, yazılım güç tablosu]
  B -->|evet| C{İletken duyarlılık doğru mu?}
  C -->|hayır| C1[Kristal, LNA yolu, kart içi gürültü]
  C -->|evet| D{Kasasız ve pilsiz düzeliyor mu?}
  D -->|evet| D1[Kasa / pil / ekran ayarı kaydırıyor]
  D -->|hayır| E{Bilinen iyi antenle düzeliyor mu?}
  E -->|evet| E1[Anten verimi: boş alan, kart boyu]
  E -->|hayır| E2[Ortam: girişim, yer yansıması, konum]
```

### Sözlük

| Terim | Karşılığı |
|---|---|
| ACLR | Komşu kanala sızan güç oranı |
| AFA / LBT | Uyarlamalı frekans / konuşmadan önce dinle |
| AiP / AoP | Paket içi / paket üstü anten |
| Balun | Dengeli-dengesiz dönüştürücü |
| BOM | Malzeme listesi |
| CFAR | Sabit yanlış alarm oranlı eşikleme |
| CS | Channel Sounding: BLE faz tabanlı mesafe ölçümü |
| DFS | Radar algılayınca kanal değiştirme |
| ECC | Zarf korelasyon katsayısı |
| e.i.r.p. / e.r.p. | İzotropik / dipole göre etkin ışıyan güç |
| EVM | Hata vektör büyüklüğü |
| FEM | Ön uç modülü; benzetimde sonlu eleman yöntemi |
| GCPW | Topraklı eş düzlemsel hat |
| HPBW | Yarı güç hüzme genişliği |
| IIP3 / P1dB | Üçüncü derece kesişim / 1 dB sıkışma |
| Keep-out | Bakırsız ve bileşensiz bölge |
| LNA / PA | Düşük gürültülü / güç yükselteci |
| MCL | En büyük bağlaşım kaybı |
| MoM / FDTD / FEM | Moment / zamanda sonlu fark / sonlu eleman yöntemi |
| NF | Gürültü sayısı |
| OTA | Havadan (ölçüm ya da güncelleme) |
| PDoA / TDoA / ToF | Faz farkı / varış farkı / uçuş süresi |
| RCS | Radar kesit alanı |
| SAR | Özgül soğurma hızı; radarda yapay açıklık |
| SAW / BAW | Yüzey / hacim akustik dalga filtresi |
| SRF | Öz rezonans frekansı |
| STS | Şifreli zaman damgası dizisi (UWB) |
| TRP / TIS | Toplam ışıyan güç / toplam izotropik duyarlılık |
| VSWR | Duran dalga oranı |

---

[← Örnek projeler](17-ornek-projeler.md) · [İçindekiler](../README.md#icindekiler) · [Kaynaklar →](19-kaynaklar.md)
