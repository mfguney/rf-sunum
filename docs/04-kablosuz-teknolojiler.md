# 4. Kablosuz teknolojiler

40 teknoloji: nasıl çalışır, artısı eksisi, ne zaman seçilir, hangi çiple yapılır.

[← Modülasyon ve erişim](03-modulasyon-ve-erisim.md) · [İçindekiler](../README.md#icindekiler) · [Radar ve algılama →](05-radar.md)

**Bu bölümde**

* Menzil ve hız haritası: her nokta ayrı bir ödünleşme
* LF RFID: ıslak ve metalli ortamda pilsiz kimlik
* NFC: dokundurarak güvenli işlem
* UHF RFID: pilsiz etiketi metrelerce uzaktan toplu okuma
* Qi / Qi2: konnektörsüz güç, hizalama şartıyla
* Bluetooth LE: telefona açılan en ucuz kapı
* BLE'yi derinleştir: PHY ve parametre seçimi
* Channel Sounding: BLE çipiyle yarım metre doğruluk
* Channel Sounding: mesafe, fazın frekansa göre eğimidir
* Bluetooth ses: klasikten LE Audio ve Auracast'e
* Zigbee: olgun ev otomasyonu örgüsü
* Thread + Matter: yeni akıllı evin IP tabanlı ağı
* ANT+: sporda miras, yeni tasarımda yerini BLE aldı
* Özel 2,4 GHz: gecikme her şeyse kendi protokolün
* EnOcean: düğmeye basma enerjisiyle çalışan anahtar
* UWB: santimetreyle ölçen güvenli radyo
* UWB'yi derinleştir: ölçüm yöntemi ve hata kaynakları
* Wi-Fi 4'ten 7'ye: hız ve hazır altyapı
* Wi-Fi 8: hızdan çok güvenilirlik, standart henüz taslak
* Wi-Fi HaLow: IP'yi 1 kilometreye taşımak
* WiGig: oda içinde kablo hızı
* LoRaWAN: kendi ağınla kilometrelerce pilli sensör
* 868 MHz'de her alt bandın güç ve süre kuralı farklıdır
* Sigfox: günde birkaç baytlık operatör ağı
* NB-IoT: bodrumdaki sayaca lisanslı bağlantı
* LTE-M: hareket eden pilli cihazın hücreseli
* LTE Cat-1 bis: 2G'nin yerini alan sade seçenek
* Wireless M-Bus: Avrupa sayaçlarının dili
* Wi-SUN: şehir ölçeğinde dış mekân örgüsü
* Z-Wave: 2,4 GHz kalabalığından kaçan ev ağı
* mioty: kalabalık sanayide parçalanarak ulaşan mesaj
* DECT NR+: operatörsüz 5G ailesi
* Özel sub-GHz: basit, ucuz, tamamen senin
* LTE: bugün en güvenli geniş bant seçeneği
* 5G FR1: kapsama ve kapasitenin ortası
* 5G FR2: dar alanda çok yüksek kapasite
* RedCap: 5G'yi sensör ve kameraya indirmek
* NTN: baz istasyonunun bittiği yerde uydu
* V2X: araçların birbirine konuşması
* GNSS: metreden santimetreye mutlak konum
* WirelessHART: proses endüstrisinde planlı güvenilirlik
* Profesyonel telsiz: ağ çökse de konuşmak
* Yayıncılık: bir vericiden milyonlara
* ADS-B ve AIS: konumunu bağıran uçak ve gemi
* Tıbbi implant telsizi: 400 MHz ve mikrowatt
* LPWAN karşılaştırması: karar abonelik, hareket ve veriyle verilir
* Ev ve bina karşılaştırması: telefon, örgü ve pil
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Menzil ve hız haritası: her nokta ayrı bir ödünleşme

<img src="../sekiller/menzil_hiz.png" alt="Kablosuz teknolojilerin menzil ve veri hızına göre konumu" width="820">

**Okuma**

* Sağ üst köşe boştur: uzun menzil, yüksek hız ve düşük güç birlikte olmaz
* Sağ alt: LPWAN, pil ömrü
* Sol üst: kısa ve hızlı
* Aynı satırda seçim, abonelik ve telefon desteğiyle yapılır

## LF RFID: ıslak ve metalli ortamda pilsiz kimlik

LF RFID

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 125 / 134,2 kHz | 2-8 kbit/s | 2 cm - 1 m | ASK / FSK, yük modülasyonu | etiket pilsiz |

**Nasıl çalışır**

Okuyucu bobini alternatif manyetik alan üretir. Etiket enerjisini bu alandan alır ve kendi bobininin yükünü değiştirerek kimliğini geri bildirir.

**Avantaj**

* Su, doku ve kirden etkilenmez
* Metale yakın çalışır
* Etiket ömrü on yıllar

**Dezavantaj**

* Kısa menzil, yavaş
* Eski kartlar (EM4100) kolay kopyalanır
* Aynı anda çok etiket okumada zayıf

**Ne zaman seçilir**

Hayvan kimliği (ISO 11784/85), araç immobilizer, ıslak endüstri.

**Örnek çip / modül**

EM4095, TMS3705, ATA5577, AS3933

## NFC: dokundurarak güvenli işlem

NFC / HF RFID

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 13,56 MHz | 106-848 kbit/s | 0 - 10 cm (ISO 15693: 1 m) | ASK, 847,5 kHz yük alt taşıyıcısı | etiket pilsiz; okuyucu 100-300 mA |

**Nasıl çalışır**

13,56 MHz'e ayarlı iki bobin trafo gibi bağlaşır. ISO 14443 A/B ödeme ve kart, ISO 15693 uzun menzilli etiket, NFC Forum telefon uyumluluğu tanımlar.

**Avantaj**

* Dokundurma niyeti açıkça gösterir
* Telefonların tamamına yakını destekler
* Güvenli eleman ile ödeme güvenliği

**Dezavantaj**

* Santimetre menzil
* Metal üstünde ferrit ister
* Bobin ve eşleme ayarı ürüne özel

**Ne zaman seçilir**

Ödeme, geçiş kartı, eşleştirme (tap-to-pair), pilsiz sensör etiketi.

**Örnek çip / modül**

ST25R3916B, PN7160, PN5190, MFRC522, NTAG213/424, ST25DV

## UHF RFID: pilsiz etiketi metrelerce uzaktan toplu okuma

UHF RFID (RAIN)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 865-868 / 902-928 MHz | 40-640 kbit/s | 1 - 12 m | DSB/PR-ASK, geri saçılım | etiket pilsiz (−24 dBm uyanma) |

**Nasıl çalışır**

Okuyucu taşıyıcı yayar, etiket anten empedansını anahtarlayarak dalgayı geri saçar. EPC Gen2 protokolü saniyede yüzlerce etiketi ayırır.

**Avantaj**

* Saniyede yüzlerce etiket
* Etiket birkaç sent
* Metreler ölçeğinde pilsiz okuma

**Dezavantaj**

* Sıvı ve metal okumayı bozar
* Okuyucu ve anten pahalı
* Okuma bölgesi yansımayla dalgalanır

**Ne zaman seçilir**

Depo, mağaza, geçiş ücreti (HGS), çamaşırhane, varlık sayımı.

**Örnek çip / modül**

Impinj E710, M7e modül; etikette Impinj M830, UCODE 9

## Qi / Qi2: konnektörsüz güç, hizalama şartıyla

Kablosuz güç: Qi / Qi2

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 87-205 kHz; Qi2 MPP 360 kHz | 5-25 W | 0 - 8 mm | ASK (alıcıdan), FSK (vericiden) | verim %65-80 |

**Nasıl çalışır**

Sıkı bağlaşımlı bobinler rezonansa yakın sürülür. Alıcı yük modülasyonu ile güç ister. Qi2 mıknatısla hizalar.

**Avantaj**

* Konnektör yok, sızdırmaz kasa
* Telefonlarda standart

**Dezavantaj**

* Hizalama ve ısı kaybı
* Yabancı metal algılama zorunlu
* NFC ve anten ile yer çakışması

**Ne zaman seçilir**

Kapalı kasa giyilebilir, telefon, tıbbi cihaz. 1 W altı için NFC şarj (WLC) düşün.

**Örnek çip / modül**

bq51013B, STWLC38, P9415-R, STWBC2

## Bluetooth LE: telefona açılan en ucuz kapı

Bluetooth LE

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,402-2,480 GHz, 40 kanal × 2 MHz | 125 k / 500 k / 1 M / 2 Mbit/s | 10-50 m iç; Coded ile 1 km açık | GFSK, uyarlamalı frekans atlama | TX/RX 3-6 mA; ort. 5-50 µA |

**Nasıl çalışır**

Cihaz 3 ilan kanalında (37, 38, 39) kısaca görünür, bağlanınca 37 veri kanalında atlar. Coded PHY aynı biti 2 ya da 8 kez kodlayarak duyarlılığı 5-9 dB artırır.

**Avantaj**

* Her telefonda var
* Düğme pille yıllarca
* Olgun yığın, düşük maliyet

**Dezavantaj**

* Uygulama hızı 1,4 Mbit/s altında
* 2,4 GHz kalabalığı
* Çok noktalı büyük ağda ölçekleme zor

**Ne zaman seçilir**

Telefonla konuşan sensör, giyilebilir, kilit, beacon ve yapılandırma arayüzü.

**Örnek çip / modül**

nRF54L15, nRF52840, CC2340R5, EFR32BG22/24, STM32WBA55, DA14531, ESP32-C6

## BLE'yi derinleştir: PHY ve parametre seçimi

| PHY | Ham hız | Tipik duyarlılık | 1M'ye göre menzil | Kullan |
|---|---|---|---|---|
| LE 2M | 2 Mbit/s | −93 dBm | × 0,7-0,8 | OTA, ses, kısa paketle enerji tasarrufu |
| LE 1M | 1 Mbit/s | −96 dBm | × 1 | varsayılan, her telefonla uyumlu |
| LE Coded S=2 | 500 kbit/s | −99 dBm | × 1,4 | orta menzil |
| LE Coded S=8 | 125 kbit/s | −104 dBm | × 2-2,5 | bahçe, depo; telefon desteği karışık |

**Tüketimi belirleyenler**

* Bağlantı aralığı 7,5 ms - 4 s
* Core 6.2 ile en kısa aralık 375 µs
* Çevre birimi gecikmesi (latency)
* 0 dBm yerine +8 dBm: akım 2-3 kat

**Link örneği**

* 0 dBm TX, −96 dBm RX, iki tarafta −2 dBi anten, 15 dB pay
* İzin verilen kayıp 77 dB
* Serbest uzay: 69 m
* Ofis (n = 3): 17 m

**Ağ biçimleri**

* Bağlantısız ilan (beacon)
* GATT bağlantısı
* Bluetooth Mesh: aydınlatma
* PAwR: tek noktadan binlerce etiket
* ISO kanalları: LE Audio

## Channel Sounding: BLE çipiyle yarım metre doğruluk

BLE Channel Sounding

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,404-2,478 GHz, 72 kanal | konum verisi | 0,3-0,5 m doğruluk, ≈ 100 m | faz tabanlı ölçüm + RTT | ölçüm başına 1-10 mJ altı |

**Nasıl çalışır**

İki cihaz 1 MHz aralıklı tonlarda birbirinin fazını ölçer. Fazın frekansa göre eğimi mesafeyi verir. Paket uçuş süresi (RTT) röle saldırısına karşı denetler. Core 6.0 ile geldi, 6.2 ve 6.3 güvenlik ve doğruluğu geliştirdi.

**Avantaj**

* Ayrı UWB çipi gerekmez
* RSSI'ya göre 5-10 kat doğru

**Dezavantaj**

* UWB'den daha az doğru
* Çokyollu ortamda algoritma ve anten çeşitlemesi ister
* Telefon desteği yeni yayılıyor

**Ne zaman seçilir**

Dijital anahtar, kilit ve etiket bulmada maliyet önemliyse.

**Örnek çip / modül**

nRF54L15, nRF54LM20A, EFR32BG24, CC2745R10-Q1, MCXW72

## Channel Sounding: mesafe, fazın frekansa göre eğimidir

<img src="../sekiller/kanal_olcum.png" alt="Ton fazı ve kanal darbe yanıtı benzetimi" width="820">

**d = −c/(4π) · Δφ/Δf.** 75 MHz bant ≈ 2 m ham ayrım verir; ilk yol kestirimiyle 0,3-0,5 m'ye inilir.

**Anten önerisi:** 2-4 anten yolu ile çokyol hatası düşer. Anten faz merkezi ve grup gecikmesi kalibre edilir.

## Bluetooth ses: klasikten LE Audio ve Auracast'e

Bluetooth Classic ve LE Audio

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,402-2,480 GHz, 79 kanal × 1 MHz | 1-3 Mbit/s; LE Audio 1-2 Mbit/s | 10-30 m | GFSK, π/4-DQPSK, 8DPSK | ses akışı 5-15 mA |

**Nasıl çalışır**

Klasik Bluetooth A2DP/HFP ses taşır. LE Audio, LC3 kodeği ve eşzamanlı kanallarla iki kulaklığa ayrı akış ve Auracast ile sınırsız dinleyiciye yayın sağlar.

**Avantaj**

* Ses için evrensel
* LE Audio daha düşük bit hızında aynı kalite
* Auracast ile salon yayını

**Dezavantaj**

* Klasik yığın daha çok enerji harcar
* Gecikme 30-200 ms
* LE Audio desteği cihazda karışık

**Ne zaman seçilir**

Kulaklık, hoparlör, işitme cihazı, araç ses sistemi.

**Örnek çip / modül**

ESP32 (klasik), nRF5340/nRF54H20 (LE Audio), QCC51xx, BES2700, BM83

## Zigbee: olgun ev otomasyonu örgüsü

Zigbee

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,4 GHz (16 kanal); 868/915 MHz | 250 kbit/s | 10-100 m, örgü ile bina | O-QPSK + DSSS (802.15.4) | uç düğüm ort. 5-20 µA |

**Nasıl çalışır**

802.15.4 radyo üstünde örgü ağ. Yönlendiriciler (priz, lamba) trafiği taşır, pilli uç düğümler uyur.

**Avantaj**

* Olgun ürün ekosistemi
* Yüzlerce düğüm
* Kendini onaran örgü

**Dezavantaj**

* IP taşımaz, köprü (hub) ister
* Wi-Fi ile kanal çakışması
* Üretici profilleri uyumsuz olabilir

**Ne zaman seçilir**

Aydınlatma, akıllı priz, sensör ağı; mevcut Zigbee altyapısına ekleme.

**Örnek çip / modül**

EFR32MG21/24, CC2652R7, nRF52840, STM32WB55, ESP32-H2

## Thread + Matter: yeni akıllı evin IP tabanlı ağı

Thread ve Matter

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,4 GHz, 802.15.4 | 250 kbit/s | 10-100 m, örgü | O-QPSK + DSSS | uyuyan uç ort. 5-30 µA |

**Nasıl çalışır**

Thread, 802.15.4 üstünde IPv6 örgüsüdür. Matter ise radyo değil, Thread, Wi-Fi ve Ethernet üstünde çalışan ortak uygulama dilidir. BLE yalnız kurulumda kullanılır.

**Avantaj**

* IPv6 ve uçtan uca şifreleme
* Apple, Google, Amazon, Samsung ortak desteği
* Tek arıza noktası yok

**Dezavantaj**

* Thread sınır yönlendiricisi gerekir
* Bellek ihtiyacı yüksek (≈ 1 MB flash)
* Sertifikasyon maliyeti

**Ne zaman seçilir**

Yeni akıllı ev ürününde pilli cihaz için Matter over Thread, prizliler için Wi-Fi.

**Örnek çip / modül**

nRF54L15/LM20A, EFR32MG24/MG26, ESP32-C6/H2/C5, CC2674P10, STM32WBA65

## ANT+: sporda miras, yeni tasarımda yerini BLE aldı

ANT / ANT+

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,457 GHz | 60 kbit/s | 10-30 m | GFSK | ort. 10-60 µA |

**Nasıl çalışır**

Çok basit zaman bölmeli yayın. Bir sensörü aynı anda birçok ekran dinler.

**Avantaj**

* Tek verici, çok alıcı
* Spor ekipmanında yaygın

**Dezavantaj**

* ANT+ üyelik ve sertifika programı 30 Haziran 2025'te sona erdi
* Yeni telefonlarda yok

**Ne zaman seçilir**

Yalnız mevcut spor ekipmanı uyumluluğu için; yeni tasarımda BLE.

**Örnek çip / modül**

nRF52832/52840 (ANT SoftDevice)

## Özel 2,4 GHz: gecikme her şeyse kendi protokolün

Özel 2,4 GHz protokolleri

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,400-2,4835 GHz | 250 k - 4 Mbit/s | 10 m - 5 km (güce göre) | GFSK, FLRC, LoRa 2,4 | TX/RX 5-30 mA |

**Nasıl çalışır**

Standart yığın yerine kendi çerçeven: nRF24/ESB, ESP-NOW, CC2500, SX1280 FLRC. Gecikme 1 ms altına iner.

**Avantaj**

* Çok düşük gecikme
* Basit yazılım
* Lisans ve üyelik yok

**Dezavantaj**

* Telefon doğrudan konuşamaz
* Güvenlik ve bir arada çalışma senin işin
* Uyumluluk yok

**Ne zaman seçilir**

Oyun faresi, drone kumandası, iki cihaz arası sabit bağlantı.

**Örnek çip / modül**

nRF24L01+, nRF52 (ESB), ESP32 (ESP-NOW), SX1280/81, A7105, CC2500

## EnOcean: düğmeye basma enerjisiyle çalışan anahtar

EnOcean

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 868,3 MHz (AB), 902, 928 MHz; BLE sürümü | 125 kbit/s | 30 m iç, 300 m dış | ASK / FSK | pilsiz (basma, ısı, ışık) |

**Nasıl çalışır**

Düğmeye basma enerjisi 1 ms altında üç kısa telgraf göndermeye yeter.

**Avantaj**

* Pil ve kablo yok
* Bina yenilemede hızlı montaj

**Dezavantaj**

* Yalnız küçük veri
* Modül pahalı
* Sınırlı tedarikçi

**Ne zaman seçilir**

Kablosuz duvar anahtarı ve kapı kolu; tarihî bina yenileme.

**Örnek çip / modül**

TCM 310, TCM 515, PTM 215B, STM 550

## UWB: santimetreyle ölçen güvenli radyo

UWB (802.15.4z / 4ab)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| Kanal 5: 6489,6 MHz; kanal 9: 7987,2 MHz; 499,2 MHz bant | 0,85 - 62,4 Mbit/s | 10-100 m, ±5-10 cm | darbe (BPM-BPSK), STS şifreli | TX/RX 30-80 mA, çok kısa |

**Nasıl çalışır**

≈ 2 ns'lik darbelerin uçuş süresi ölçülür. 4z ile gelen STS dizisi mesafeyi sahtelemeyi önler. 4ab, Aralık 2026 itibarıyla son onay aşamasında; dar bant yardımı ve çok parçalı ölçümle menzili artırıyor.

**Avantaj**

* Santimetre doğruluk
* Röle saldırısına dayanıklı mesafe
* Aynı çiple radar

**Dezavantaj**

* Akım ve maliyet BLE üstünde
* Anten ve grup gecikmesi kalibrasyonu ister
* Ülkeye göre kanal kısıtı

**Ne zaman seçilir**

Araç anahtarı, RTLS, güvenli geçiş, robot takip.

**Örnek çip / modül**

DW3110, QM33120W, QM35825, SR150/SR250, NCJ29D6 (oto), ST64UWB (4ab)

## UWB'yi derinleştir: ölçüm yöntemi ve hata kaynakları

| Yöntem | Nasıl | Eşzamanlama | Etiket tüketimi | Kullanım |
|---|---|---|---|---|
| TWR (SS / DS) | Gidiş-dönüş süresi | gerekmez | orta | Araç anahtarı, 1-1 mesafe |
| UL-TDoA | Etiket bir kez yayar, çapalar farkı ölçer | çapalar &lt; 1 ns | en düşük | Binlerce etiketli RTLS |
| DL-TDoA | Çapalar yayar, telefon dinler | çapalar arası | alıcı açık | Sınırsız kullanıcı, iç navigasyon |
| PDoA / AoA | Antenler arası faz | tek cihaz | orta | Tek çapayla yön + mesafe |

**Sayılar**

* 1 ns = 30 cm
* 499,2 MHz kanal ≈ 2 ns darbe
* −41,3 dBm/MHz × 500 MHz = −14,3 dBm toplam ortalama güç
* FSPL 10 m, kanal 5: 69 dB

**Hata kaynakları**

* Kristal kayması (SS-TWR'de cm'ler, DS-TWR giderir)
* Anten gecikmesi: kart başına kalibre et
* Beden arkası: +20-50 cm
* Grup gecikmesi açıya göre oynayan anten

**Kanal seçimi**

* Kanal 9 (8 GHz) dünya çapında en uygun
* Kanal 5 (6,5 GHz) menzil biraz iyi, Wi-Fi 6E/7 ile çakışır
* BLE ile keşif, UWB ile ölçüm: pil için standart yol

## Wi-Fi 4'ten 7'ye: hız ve hazır altyapı

Wi-Fi 4 / 5 / 6 / 6E / 7

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,4 / 5 / 6 GHz | 150 Mbit/s (IoT) - 46 Gbit/s (kuramsal) | 30-50 m iç | OFDM / OFDMA, 4096-QAM'e kadar | TX 200-400 mA; TWT ile ort. &lt; 100 µA |

**Nasıl çalışır**

OFDM kanalı yüzlerce dik alt taşıyıcıya böler. Wi-Fi 6 OFDMA ve TWT ile çok cihaza, Wi-Fi 7 320 MHz kanal ve çoklu bağlantı (MLO) ile hız ve gecikmeye odaklanır.

**Avantaj**

* Doğrudan internet, altyapı her yerde
* Çok yüksek hız
* Wi-Fi 6 IoT çipleri ucuz

**Dezavantaj**

* Pilde BLE'den kat kat pahalı
* Parola kurulumu ve yazılım yükü
* 5/6 GHz duvarda zayıf

**Ne zaman seçilir**

Prizden beslenen cihaz, kamera, OTA güncelleme, bulut bağlantısı.

**Örnek çip / modül**

ESP32-C6/C5/S3, nRF7002, CYW55513, CC3351, QCN9274, MT7996

## Wi-Fi 8: hızdan çok güvenilirlik, standart henüz taslak

Wi-Fi 8 (802.11bn)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,4 / 5 / 6 GHz | Wi-Fi 7 ile benzer tepe hız | kenar bölgede daha kararlı | OFDMA, eşgüdümlü çoklu AP | AP tarafı |

**Nasıl çalışır**

Hedef tepe hız değil güvenilirlik: erişim noktaları birlikte zamanlama ve hüzme yapar, gecikme kuyruğu kısalır.

**Avantaj**

* Kalabalıkta daha düşük gecikme
* Kenarda daha iyi hız

**Dezavantaj**

* Taslak aşamasında; son onay Mayıs 2028'de bekleniyor
* İlk ürünler sertifikasız

**Ne zaman seçilir**

Bugün yeni üründe Wi-Fi 6/7 seç, 8'i yol haritasında izle.

**Örnek çip / modül**

Broadcom BCM6772/6774/6776, BCM67142

## Wi-Fi HaLow: IP'yi 1 kilometreye taşımak

Wi-Fi HaLow (802.11ah)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 863-868 / 902-928 MHz | 150 kbit/s - 43 Mbit/s | 300 m - 1 km | OFDM, 1-8 MHz kanal | TX 100-300 mA |

**Nasıl çalışır**

Wi-Fi'nin saat hızı 10'da bire düşürülmüş sub-GHz sürümü. IP doğrudan çalışır.

**Avantaj**

* IP tabanlı uzun menzil
* Duvar geçişi iyi
* Görüntü taşıyabilir

**Dezavantaj**

* Türkiye/AB'de 1 MHz ve görev çevrimi kapasiteyi düşürür
* Telefon desteklemez
* Ekosistem küçük

**Ne zaman seçilir**

Çiftlik kamerası, güneş santrali, kampüs sensörleri.

**Örnek çip / modül**

MM6108, MM8108, NRC7292, NRC7394

## WiGig: oda içinde kablo hızı

WiGig (802.11ad / ay)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 57-71 GHz | 4,6 - 40+ Gbit/s | 1-10 m; dizi ile 300 m | tek taşıyıcı / OFDM, hüzmeleme | 1-5 W |

**Nasıl çalışır**

2,16 GHz genişliğinde kanal ve onlarca elemanlı dizi ile dar hüzme.

**Avantaj**

* Kablo hızında bağlantı
* Oda dışına sızmaz

**Dezavantaj**

* Görüş hattı ister
* Yüksek tüketim, sınırlı çip

**Ne zaman seçilir**

VR, kablosuz yerleştirme istasyonu, binalar arası köprü.

**Örnek çip / modül**

QCA6421/6431, PRS4601 (Peraso), HMC6300/6301

## LoRaWAN: kendi ağınla kilometrelerce pilli sensör

LoRa / LoRaWAN

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 863-870 MHz (AB/TR), 902-928, 2,4 GHz | 0,25-11 kbit/s (FSK 50) | 2-5 km şehir, 15+ km kırsal | CSS (cıvıltı yayılı) | TX 25-120 mA; uyku &lt; 2 µA |

**Nasıl çalışır**

Bilgi, bant boyunca kayan cıvıltının başlangıç noktasında taşınır. SF her arttığında duyarlılık 2,5 dB iyileşir, havada kalma süresi yaklaşık iki katına çıkar. SF12'de ≈ −137 dBm.

**Avantaj**

* Gürültünün 20 dB altında çözülür
* Özel ağ kurulabilir
* Pille 5-10 yıl

**Dezavantaj**

* %1 görev çevrimi mesaj sayısını kısar
* Aşağı yön zayıf, gerçek zamanlı değil
* Büyük veri ve OTA zahmetli

**Ne zaman seçilir**

Tarım, sayaç, şehir sensörü, kendi ağını kurmak istediğin kampüs.

**Örnek çip / modül**

SX1262, LR1110/1121, LR2021, STM32WLE5; ağ geçidinde SX1303

## 868 MHz'de her alt bandın güç ve süre kuralı farklıdır

<img src="../sekiller/bant868.png" alt="863-870 MHz alt bantlarının güç ve görev çevrimi sınırları" width="820">

**Pratik**

* Düğüm: 868,0-868,6 bandında 25 mW, %1
* Ağ geçidi aşağı yönü: 869,525 MHz'de 500 mW, %10
* 865-868 bandı LoRaWAN kapasitesini üçe katlar
* Dinle-önce-konuş (LBT + AFA) görev çevrimi yerine geçer

* Kaynak: ERC/REC 70-03 ve BTK Frekans Tahsisinden Muaf Cihazlar Teknik Ölçütleri. Ürün sertifikasyonundan önce güncel tabloyu doğrula.
* Türkiye'de ETSI sınırlarıyla uyumlu kullanılır; ABD (902-928 MHz) için ayrı ürün sürümü ve kanal planı gerekir.

## Sigfox: günde birkaç baytlık operatör ağı

Sigfox (0G)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 868,13 / 902-923 MHz | 100-600 bit/s | 10 km şehir, 40 km kırsal | ultra dar bant DBPSK | TX 10-50 mA |

**Nasıl çalışır**

100 Hz genişliğinde sinyal, günde en çok 140 mesaj × 12 bayt.

**Avantaj**

* Çok ucuz radyo
* SIM yok, operatör ağı

**Dezavantaj**

* Mesaj sayısı ve boyutu çok küçük
* Kapsama ülkeye bağlı (işleten UnaBiz)
* Özel ağ kurulamaz

**Ne zaman seçilir**

Kapsaması doğrulanmış ülkede basit alarm ve takip.

**Örnek çip / modül**

S2-LP, SX1262, AX-SFEU

## NB-IoT: bodrumdaki sayaca lisanslı bağlantı

NB-IoT

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| LTE bantları (B3, B8, B20 ...), 180 kHz | 20-127 kbit/s | 1-10 km, derin iç mekân | OFDMA / SC-FDMA, tekrar | PSM ≈ 3 µA; TX tepe 220-500 mA |

**Nasıl çalışır**

LTE taşıyıcısının tek kaynak bloğunda çalışır. Mesajı 2048 kata kadar yineleyerek MCL 164 dB'ye ulaşır.

**Avantaj**

* Bodrum kapsaması
* Operatör güvencesi
* Çok sayıda cihaz

**Dezavantaj**

* Hareketli kullanımda zayıf
* OTA yavaş
* Ülke ve operatöre bağlı

**Ne zaman seçilir**

Sabit sayaç, otopark, su kaçağı sensörü.

**Örnek çip / modül**

nRF9151, BC660K, BG95, SIM7020, SARA-N3

## LTE-M: hareket eden pilli cihazın hücreseli

LTE-M (Cat-M1)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| LTE bantları, 1,4 MHz | 0,3-1 Mbit/s | 1-10 km | OFDMA / SC-FDMA | PSM ≈ 3 µA; TX tepe 200-500 mA |

**Nasıl çalışır**

1,4 MHz LTE kanalı, hücre değiştirme ve ses (VoLTE) desteği.

**Avantaj**

* Hareketli takip
* OTA için yeterli hız
* NB-IoT'den düşük gecikme

**Dezavantaj**

* Türkiye'de operatör desteğini baştan doğrula
* NB-IoT'den biraz zayıf kapsama

**Ne zaman seçilir**

Konteyner, filo, evcil hayvan takibi, giyilebilir acil çağrı.

**Örnek çip / modül**

nRF9151/9161, BG95/BG770A, SARA-R5, GM02S

## LTE Cat-1 bis: 2G'nin yerini alan sade seçenek

LTE Cat-1 bis

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| LTE bantları, 20 MHz | 10 / 5 Mbit/s | 1-10 km | OFDMA / SC-FDMA, tek anten | boşta 1-10 mA; TX 500 mA |

**Nasıl çalışır**

Normal LTE ağında çalışan tek antenli kategori. Ağda özel IoT desteği gerekmez.

**Avantaj**

* Her LTE ağında çalışır
* 2G/3G kapanışına ucuz çözüm
* Ses ve OTA rahat

**Dezavantaj**

* PSM/eDRX desteği sınırlı, tüketim yüksek
* Modem boyutu büyük

**Ne zaman seçilir**

Araç takip, POS, asansör, şarj istasyonu.

**Örnek çip / modül**

EG915U/EG916Q, A7670, SIM7672, Sequans Calliope 2

## Wireless M-Bus: Avrupa sayaçlarının dili

Wireless M-Bus

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 868,3 / 868,95 MHz; 169 MHz; 433 MHz | 2,4-100 kbit/s | 50-500 m; 169 MHz ile km | FSK / GFSK / 4-GFSK | ort. 10-20 µA |

**Nasıl çalışır**

EN 13757-4 sayaç standardı. Sayaç kısa paket yayar; okuyucu geçerken ya da sabit toplayıcıyla dinler.

**Avantaj**

* Sayaçta Avrupa standardı
* Pil ömrü 10-15 yıl

**Dezavantaj**

* Tek yönlü kiplerde geri kanal yok
* Bina içinde toplayıcı planı ister

**Ne zaman seçilir**

Su, ısı, gaz ve elektrik sayacı; ısı pay ölçer.

**Örnek çip / modül**

CC1312R, S2-LP, EFR32FG23, ADF7030-1, STM32WL

## Wi-SUN: şehir ölçeğinde dış mekân örgüsü

Wi-SUN

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 863-876 / 902-928 / 920 MHz | 50 kbit/s - 2,4 Mbit/s | adım başına 0,5-1 km, örgü | FSK ve OFDM (802.15.4g) | sokak lambası prizli; uç ort. 10-20 µA |

**Nasıl çalışır**

IPv6 tabanlı frekans atlamalı dış mekân örgüsü. Her sokak lambası yönlendirici olur.

**Avantaj**

* Şehir ölçeğinde kendini onarır
* Yüksek hızlı OFDM kipi

**Dezavantaj**

* Kurulum planı ve kök yönlendirici gerekir
* Yoğunluk az ise örgü kopar

**Ne zaman seçilir**

Elektrik dağıtım şebekesi ve akıllı aydınlatma.

**Örnek çip / modül**

CC1312R7, CC1354P10, EFR32FG25, EFR32FG28

## Z-Wave: 2,4 GHz kalabalığından kaçan ev ağı

Z-Wave / Z-Wave LR

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 868,4 / 869,85 MHz (AB); 908,4 MHz (ABD) | 9,6-100 kbit/s | 30-100 m; LR 1,5 km | FSK / GFSK; LR: DSSS-OQPSK | ort. 2-10 µA |

**Nasıl çalışır**

Sub-GHz ev örgüsü. Long Range yıldız topolojisi ve 4000 düğüm ekler.

**Avantaj**

* Wi-Fi ile çakışmaz
* Zorunlu sertifika ile uyumluluk

**Dezavantaj**

* Bölgeye göre frekans sürümü
* Sınırlı çip tedariki

**Ne zaman seçilir**

Güvenlik ve kilit ağırlıklı akıllı ev.

**Örnek çip / modül**

EFR32ZG23, ZGM230S, EFR32ZG28

## mioty: kalabalık sanayide parçalanarak ulaşan mesaj

mioty

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 868 / 915 MHz | 512 bit/s | 5 km şehir, 15 km kırsal | telgraf bölme, GMSK | ort. 10-20 µA |

**Nasıl çalışır**

Mesaj 24 küçük parçaya bölünüp zaman ve frekansa dağıtılır. Parçaların yarısı kaybolsa da çözülür (ETSI TS 103 357).

**Avantaj**

* Girişime çok dayanıklı
* Hareketliyken çalışır
* Standart FSK çipiyle

**Dezavantaj**

* Ağ geçidi ekosistemi küçük
* Lisans ücreti

**Ne zaman seçilir**

Çok yoğun sanayi ortamı ve milyon mesajlık ağlar.

**Örnek çip / modül**

CC1310/CC1312R, STM32WL, S2-LP

## DECT NR+: operatörsüz 5G ailesi

DECT NR+

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 1880-1900 MHz (lisanssız, AB/TR), 1,9 GHz | 0,5-3+ Mbit/s | 0,3-3 km, örgü | OFDM | TX 100-300 mA |

**Nasıl çalışır**

ITU'nun kabul ettiği, operatörsüz çalışan 5G ailesi üyesi. Her düğüm yönlendirici olabilir.

**Avantaj**

* Temiz ve ayrılmış bant
* Özel ağda düşük gecikme
* Görev çevrimi sınırı yok

**Dezavantaj**

* Yeni ekosistem
* Telefon desteği yok

**Ne zaman seçilir**

Fabrika, depo ve sayaç için operatörsüz özel ağ.

**Örnek çip / modül**

nRF9151, nRF9161

## Özel sub-GHz: basit, ucuz, tamamen senin

Özel sub-GHz FSK / OOK

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 315 / 433 / 868 / 915 MHz | 1-500 kbit/s | 50 m - 2 km | OOK, 2-FSK, GFSK, 4-FSK | RX 5-15 mA; uyku &lt; 1 µA |

**Nasıl çalışır**

Kendi çerçeven: önsöz + eşzaman sözcüğü + yük + CRC. OOK en ucuz, GFSK dar spektrum sağlar.

**Avantaj**

* En düşük BOM
* Tam denetim

**Dezavantaj**

* Güvenlik (kayan kod, AES-CMAC) senin sorumluluğun
* Uyumluluk ve ağ yönetimi yok

**Ne zaman seçilir**

Garaj kumandası, hava istasyonu, alarm, tek noktalı telemetri.

**Örnek çip / modül**

CC1101, CMT2300A, Si4463, S2-LP, RFM69 (SX1231), CC1312R

## LTE: bugün en güvenli geniş bant seçeneği

LTE ve 4,5G

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 450 MHz - 3,8 GHz | 150 Mbit/s - 2 Gbit/s | 0,3-30 km hücre | OFDMA / SC-FDMA, 256-QAM | modem 0,3-2 W |

**Nasıl çalışır**

20 MHz'lik taşıyıcılar birleştirilir (CA), 2×2 ve 4×4 MIMO ile çoğaltılır.

**Avantaj**

* Ulusal kapsama
* Olgun modül ve sertifika

**Dezavantaj**

* Çok bantlı 2-4 anten gerekir
* SAR ve operatör testleri

**Ne zaman seçilir**

Yönlendirici, araç, dijital ekran, kamera.

**Örnek çip / modül**

Snapdragon X12+, EC25, EG25-G, SIM7600

## 5G FR1: kapsama ve kapasitenin ortası

5G FR1

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 410 MHz - 7,125 GHz; Türkiye'de 700 MHz + 3,5 GHz | 100 Mbit/s - 5 Gbit/s | 0,2-10 km hücre | CP-OFDM, 256/1024-QAM | modem 1-5 W |

**Nasıl çalışır**

Alt taşıyıcı aralığı 15-60 kHz seçilebilir, massive MIMO hüzme oluşturur. Türkiye'de ticari hizmet 1 Nisan 2026'da başladı.

**Avantaj**

* Yüksek kapasite, 10 ms altı gecikme
* Ağ dilimleme ve özel ağ

**Dezavantaj**

* Dört anten, yüksek ısı
* Modül pahalı

**Ne zaman seçilir**

Sabit kablosuz erişim, canlı yayın, sanayi özel ağı.

**Örnek çip / modül**

Snapdragon X75/X80, T800; RM520N-GL modül

## 5G FR2: dar alanda çok yüksek kapasite

5G FR2 (mmWave)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 24,25-71 GHz | 1-10 Gbit/s | 100-300 m | OFDM 120 kHz, hüzme tarama | modem + dizi 3-8 W |

**Nasıl çalışır**

400 MHz'e varan taşıyıcı, telefonda 3-4 küçük faz dizili modül.

**Avantaj**

* Stadyum ve fabrika kapasitesi
* Çok düşük gecikme

**Dezavantaj**

* El ve duvar keser
* Türkiye'de henüz ticari tahsis yok

**Ne zaman seçilir**

Stadyum, sabit kablosuz erişim, özel fabrika ağı.

**Örnek çip / modül**

Snapdragon X75 + QTM565, ADMV4828

## RedCap: 5G'yi sensör ve kameraya indirmek

RedCap / eRedCap

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 5G FR1, 20 MHz (eRedCap 5 MHz) | 220 / 10 Mbit/s | 5G hücresi | CP-OFDM, 1-2 alıcı | Cat-4 benzeri; eDRX ile düşük |

**Nasıl çalışır**

5G'nin sadeleştirilmiş cihaz sınıfı. LTE Cat-4 ve Cat-1'in uzun ömürlü ardılıdır.

**Avantaj**

* 5G SA ağında uzun ömür
* Tek ya da iki anten

**Dezavantaj**

* 5G SA kapsaması gerekir
* Modül fiyatı henüz Cat-4 üstünde

**Ne zaman seçilir**

Giyilebilir, endüstriyel kamera, araç, 10+ yıl ömürlü ürün.

**Örnek çip / modül**

Snapdragon X35, RG255C, MediaTek T300

## NTN: baz istasyonunun bittiği yerde uydu

NTN ve doğrudan uydu

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| L/S (n255, n256), Iridium 1,6 GHz, Ku/Ka | 0,1 kbit/s - 200+ Mbit/s | küresel | OFDM, QPSK, LR-FHSS | mesaj başına 1-10 J |

**Nasıl çalışır**

3GPP Rel-17 ile NB-IoT ve NR uydudan çalışır. Iridium kendi ağıyla kısa mesaj, Starlink faz dizili terminalle geniş bant sunar.

**Avantaj**

* Deniz, çöl ve dağda tek seçenek
* Afet yedeği

**Dezavantaj**

* Açık gökyüzü ister
* Abonelik ve bayt ücreti
* Ülke izni gerekir

**Ne zaman seçilir**

Konteyner, balıkçı teknesi, boru hattı, acil çağrı.

**Örnek çip / modül**

nRF9151 (NTN), Iridium 9603N, LR1120 (LR-FHSS), CC660D-LS

## V2X: araçların birbirine konuşması

V2X (C-V2X / DSRC)

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 5,875-5,925 GHz | 3-27 Mbit/s | 300-1000 m | SC-FDMA / OFDM | araç beslemesi |

**Nasıl çalışır**

Araçlar saniyede 10 kez konum ve hız yayınlar; altyapı ve yayalarla doğrudan (PC5) konuşur.

**Avantaj**

* Görüş ötesi uyarı
* Baz istasyonu gerekmez

**Dezavantaj**

* İki rakip teknoloji
* Yaygınlık şart

**Ne zaman seçilir**

Kavşak güvenliği, konvoy, acil araç önceliği.

**Örnek çip / modül**

Autotalks SECTON3/CRATON2, Qualcomm 9150, SAF5400

## GNSS: metreden santimetreye mutlak konum

GNSS

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| L1/E1/B1 1575,42; L2 1227,6; L5/E5a 1176,45 MHz | 50-250 bit/s | küresel | CDMA (BPSK, BOC) | 5-30 mA; çift bant RTK 80-150 mA |

**Nasıl çalışır**

En az 4 uydudan uçuş süresi ölçülür. Taşıyıcı fazı ve düzeltme verisiyle (RTK, PPP-RTK, Galileo HAS) hata santimetreye iner.

**Avantaj**

* Ücretsiz küresel konum ve zaman
* RTK ile 1-2 cm

**Dezavantaj**

* Bina içinde yok
* Karıştırma ve aldatmaya açık
* Soğuk açılış 25-30 s

**Ne zaman seçilir**

Takip, tarım, haritalama, zaman eşzamanlama.

**Örnek çip / modül**

MAX-M10S, NEO-M9N, ZED-F9P, ZED-X20P, LC29H, UM980, mosaic-X5

## WirelessHART: proses endüstrisinde planlı güvenilirlik

WirelessHART / ISA100.11a

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 2,4 GHz, 802.15.4 | 250 kbit/s | 50-200 m, örgü | O-QPSK + TSCH | ort. 10-50 µA |

**Nasıl çalışır**

Her iletim zaman dilimi ve kanala göre planlanır (TSCH). Girişimli kanal otomatik atlanır.

**Avantaj**

* %99,9+ iletim güvenilirliği
* Patlayıcı ortam (Ex) ürünleri

**Dezavantaj**

* Kapalı ve pahalı ekosistem
* Gecikme 100 ms - saniye

**Ne zaman seçilir**

Rafineri ve kimya tesisinde izleme ölçümü.

**Örnek çip / modül**

LTC5800 / LTP5901 (SmartMesh), CC2652

## Profesyonel telsiz: ağ çökse de konuşmak

Profesyonel telsiz: TETRA, DMR, P25, PMR446

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 136-174, 380-470, 446 MHz | 2,4-28,8 kbit/s; TEDS 150 k | 2-50 km | π/4-DQPSK, 4-FSK, FM | 1-25 W verici |

**Nasıl çalışır**

Bas-konuş, grup çağrısı ve baz istasyonsuz doğrudan kip (DMO).

**Avantaj**

* Afette bağımsız çalışır
* Çağrı kurma 300 ms

**Dezavantaj**

* Veri hızı düşük
* Lisans (PMR446 hariç)

**Ne zaman seçilir**

Emniyet, itfaiye, havaalanı, şantiye.

**Örnek çip / modül**

CMX7341/CMX7241, HR_C6000, AD9361/ADRV9002

## Yayıncılık: bir vericiden milyonlara

Yayıncılık: FM, DAB+, DVB-T2 / S2

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 87,5-108; 174-230; 470-694 MHz; 10,7-12,75 GHz | FM ses; DAB+ 1,2 M; T2 50 M; S2X 100+ Mbit/s | 50-100 km / ülke | FM, COFDM, 8PSK-256APSK | alıcı 20-100 mA |

**Nasıl çalışır**

Tek verici sınırsız alıcı. COFDM koruma aralığı yankıyı yararlı sinyale çevirir, tek frekans ağı kurulabilir.

**Avantaj**

* Alıcı sayısından bağımsız maliyet
* Afet bilgilendirme

**Dezavantaj**

* Geri kanal yok
* Yüksek güçlü verici ve izin

**Ne zaman seçilir**

Radyo, TV, trafik ve zaman bilgisi.

**Örnek çip / modül**

Si4684, TEF6686, Si2168 + Si2157, R820T2 + RTL2832U (SDR)

## ADS-B ve AIS: konumunu bağıran uçak ve gemi

Havacılık ve denizcilik: ADS-B, AIS, ILS / VOR, DME

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 1090 / 978; 161,975 / 162,025; 108-118; 329-335; 960-1215 MHz | ADS-B 1 M; AIS 9,6 kbit/s | ADS-B 400 km; AIS 40 km | PPM, GMSK, AM | güvenlik kritik |

**Nasıl çalışır**

Uçak ve gemi konumunu kendisi yayınlar; ILS/VOR iniş ve yön bilgisi verir.

**Avantaj**

* Dünya standardı, alıcı ucuz
* Radar olmayan yerde görünürlük

**Dezavantaj**

* Şifresiz: sahte mesaja açık
* Verici tarafı sertifikalı olmak zorunda

**Ne zaman seçilir**

Alıcı ve izleme uygulaması serbest; verici yalnız onaylı cihazla.

**Örnek çip / modül**

AD9361, RTL-SDR (alıcı); CMX7032 (AIS)

## Tıbbi implant telsizi: 400 MHz ve mikrowatt

Tıbbi: MICS / MedRadio, MBAN

| Bant | Veri hızı | Menzil | Modülasyon | Tüketim |
|---|---|---|---|---|
| 401-406 MHz; 2,36-2,5 GHz | 20-800 kbit/s | 2 m implant - 10 m | 2/4-FSK, GFSK | ort. birkaç µA |

**Nasıl çalışır**

İmplant 2,45 GHz işaretiyle uyanır, 402-405 MHz'de konuşur. Güç 25 µW e.r.p. ile sınırlıdır.

**Avantaj**

* Dokuda makul kayıp
* Ayrılmış temiz bant

**Dezavantaj**

* Çok küçük anten, verim −30 dB düzeyi
* Tıbbi cihaz mevzuatı ve siber güvenlik

**Ne zaman seçilir**

Kalp pili, sinir uyarıcı, yutulan kapsül. Vücut dışında BLE yeterlidir.

**Örnek çip / modül**

ZL70103, ZL70323 modül; nRF54L15 (vücut dışı)

## LPWAN karşılaştırması: karar abonelik, hareket ve veriyle verilir

|   | LoRaWAN | Sigfox | mioty | NB-IoT | LTE-M | Cat-1 bis |
|---|---|---|---|---|---|---|
| Bant | ISM 868 | ISM 868 | ISM 868 | lisanslı | lisanslı | lisanslı |
| Kendi ağını kurma | evet | hayır | evet | hayır | hayır | hayır |
| Bağlantı kaybı bütçesi | ≈ 154 dB | ≈ 158 dB | ≈ 154 dB | 164 dB | 156 dB | ≈ 144 dB |
| Günlük veri | &lt; 10 kB | &lt; 2 kB | &lt; 10 kB | &lt; 100 kB | MB'lar | GB'a kadar |
| Hareketli | yavaş | zayıf | iyi | zayıf | çok iyi | çok iyi |
| OTA güncelleme | zor | yok | zor | yavaş | evet | rahat |
| Pil (2×AA, saatlik mesaj) | 5-10 yıl | 5-10 yıl | 5-10 yıl | 3-8 yıl | 2-5 yıl | aylar |
| Abonelik | yok / düşük | yıllık | yok / düşük | aylık | aylık | aylık |

## Ev ve bina karşılaştırması: telefon, örgü ve pil

|   | BLE | BLE Mesh | Zigbee | Thread + Matter | Z-Wave | Wi-Fi 6 |
|---|---|---|---|---|---|---|
| Bant | 2,4 GHz | 2,4 GHz | 2,4 GHz | 2,4 GHz | 868 MHz | 2,4 / 5 GHz |
| Telefonla doğrudan | evet | vekil ile | hayır | sınır yönl. ile | hayır | ağ üzerinden |
| IP | hayır | hayır | hayır | IPv6 | hayır | evet |
| Düğüm sayısı | 10-20 | yüzlerce | yüzlerce | 250+ | 232 / 4000 LR | yönlendiriciye bağlı |
| Pilli uç ömrü | yıllar | sınırlı | yıllar | yıllar | yıllar | aylar |
| Tek cihaz maliyeti | en düşük | düşük | düşük | orta | orta | düşük-orta |
| 2026'da yeni ürün için | aksesuar | aydınlatma | mevcut ağ | ilk tercih | güvenlik | prizli, kamera |

## Derinlemesine

### Pil ömrü hesabı

Ortalama akım, olay enerjilerinin toplamıdır:

$$I_{ort} = I_{uyku} + \sum_k \frac{I_k\thinspace t_k}{T_k}$$

```python
def omur_yil(kapasite_mah, uyku_ua, olaylar, verim=0.8):
    """olaylar: [(akım_mA, süre_s, periyot_s), ...]"""
    ort_ma = uyku_ua / 1000 + sum(i * t / T for i, t, T in olaylar)
    return kapasite_mah * verim / ort_ma / 8760

# LoRa düğümü: 2600 mAh, 2 µA uyku, saatte bir SF10 mesaj (45 mA, 0,37 s) + 2 RX penceresi (5 mA, 0,1 s)
print(round(omur_yil(2600, 2, [(45, 0.37, 3600), (5, 0.1, 3600)]), 1), "yıl (raf ömrü ayrıca sınırlar)")
# BLE sensörü: CR2032 220 mAh, 1,5 µA uyku, saniyede bir bağlantı olayı (5 mA, 2,5 ms)
print(round(omur_yil(220, 1.5, [(5, 0.0025, 1)]), 1), "yıl")
```

Düğme pilde kapasite kadar **iç direnç** de belirleyicidir: 15-20 mA üstündeki tepe akım gerilimi düşürür. 47-100 µF kondansatör koy ya da TX gücünü düşük tut.

### Aynı üründe birden çok radyo

| Birliktelik | Paylaşım yöntemi | Dikkat |
|---|---|---|
| BLE + Wi-Fi (tek çip) | zaman bölme, çip içi hakem | Wi-Fi yoğunken BLE bağlantı aralığını uzat |
| BLE + Thread (tek çip) | dinamik çok protokol | Thread yönlendiricisi sürekli dinler, pilli olamaz |
| BLE + LoRa | ayrı bant, ayrı anten | 868 MHz'in 3. harmoniği 2,6 GHz'dir, BLE dışında kalır |
| Hücresel + GNSS | zaman bölme ya da SAW + 30 dB yalıtım | B13/B14 harmonikleri |
| UWB kanal 5 + Wi-Fi 6E/7 | kanal 9'a geç ya da zaman paylaş | alıcı körleşmesi |

### Güncel durum notları (Aralık 2026)

* Bluetooth Core **6.3**, 6 Mayıs 2026'da yayımlandı; Channel Sounding iyileştirmeleri içerir. Yüksek veri hızı (HDT) henüz benimsenmiş belirtimde yok.
* **IEEE 802.15.4ab** taslak D05 düzeyinde (Eylül 2026); IEEE Standartlar Kuruluna Aralık 2026 hedefiyle gidiyor. ST64UWB gibi çipler taslağı şimdiden destekliyor.
* **Wi-Fi 8 (802.11bn)** taslak 2.x; son onay Mayıs 2028'de bekleniyor.
* **ANT+** üyelik ve sertifika programı 30 Haziran 2025'te kapandı.
* **Türkiye'de 5G** ticari hizmeti 1 Nisan 2026'da 700 MHz ve 3,5 GHz bantlarında başladı.

Kaynak bağlantıları: [kaynaklar](19-kaynaklar.md).

---

[← Modülasyon ve erişim](03-modulasyon-ve-erisim.md) · [İçindekiler](../README.md#icindekiler) · [Radar ve algılama →](05-radar.md)
