# 2. Frekans haritası

En düşükten en yükseğe 21 bant: nerede kullanılır, neden seçilir, hangi anten ve çip gider.

[← Temeller](01-temeller.md) · [İçindekiler](../README.md#icindekiler) · [Modülasyon ve erişim →](03-modulasyon-ve-erisim.md)

**Bu bölümde**

* Kalabalık bölge: 300 MHz - 100 GHz arasında kim nerede
* Bant seçimi bir ödünleşmedir
* 3 Hz - 3 kHz: suyu ve kayayı geçen tek radyo bandı
* 3 - 30 kHz: yüzeye yakın denizaltı, yıldırım ve metal algılama
* 30 - 300 kHz: hayvan kulak küpesi, araç anahtarı ve kablosuz şarj
* 300 kHz - 3 MHz: AM yayını ve çığ vericisi
* 3 - 30 MHz: iyonosferden seken kıtalar arası telsiz ve NFC
* 30 - 300 MHz: FM, havacılık, denizcilik ve derin sayaç okuma
* 300 - 700 MHz: kumanda, telsiz, televizyon ve implant
* 863 - 928 MHz: menzil ve pil ömrünün en iyi dengesi
* 600 MHz - 2,7 GHz: altyapısı hazır geniş alan bağlantısı
* 1 - 2,5 GHz: konumun geldiği bant
* 2,4 GHz: dünyanın her yerinde serbest olan ortak bant
* 3,3 - 5 GHz: 5G'nin kapasite bandı
* 5 - 7 GHz: yüksek hızlı kablosuz ağın ana bandı
* 6 - 8,5 GHz UWB: 10 santimetrede konum ve güvenli mesafe
* 8 - 12 GHz: denizci, hava ve yer gözlem radarı
* 12 - 40 GHz: uydu interneti ve 5G milimetre dalga
* 24 GHz: ucuz hız ve varlık radarı
* 60 GHz: oda içi radar ve kablo hızında bağlantı
* 76 - 81 GHz: otomotiv radarının standart bandı
* 71 - 170 GHz: fiber hızında köprü ve 6G araştırması
* 0,3 - 10 THz: radyo ile ışık arasındaki laboratuvar bandı
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Kalabalık bölge: 300 MHz - 100 GHz arasında kim nerede

<img src="../sekiller/spektrum_yakin.png" alt="300 MHz ile 100 GHz arası ayrıntılı kullanım haritası" width="820">

Etiketlerdeki frekanslar GHz, 433 ve 863-928 satırları MHz cinsindendir.

## Bant seçimi bir ödünleşmedir

| Bant | Menzil | Duvar | Hız | Anten boyu (λ/4) | Pil | Dünya çapında tek sürüm |
|---|---|---|---|---|---|---|
| 125 kHz - 13,56 MHz | cm | çok iyi | çok düşük | bobin | pilsiz etiket | evet |
| 169 / 433 MHz | km | çok iyi | düşük | 44 / 17 cm | çok iyi | hayır |
| 863-928 MHz | km | iyi | düşük-orta | 8,6 cm | çok iyi | hayır (bölgesel) |
| 700-2700 MHz hücresel | ülke | iyi-orta | orta-yüksek | 3-10 cm | orta | çok bantla |
| 2,4 GHz | 10-100 m | orta | orta-yüksek | 31 mm | iyi | evet |
| 5-7 GHz | 10-50 m | zayıf | çok yüksek | 11-14 mm | zayıf | çoğunlukla |
| 6,5-8 GHz UWB | 10-100 m | zayıf | orta | 9-12 mm | orta | kanal 9 çoğunlukla |
| 24-81 GHz | 1-250 m | geçmez | çok yüksek | 1-3 mm | zayıf | bölgesel sınır |

## 3 Hz - 3 kHz: suyu ve kayayı geçen tek radyo bandı

ELF / SLF / ULF

* Aralık: **3 Hz - 3 kHz**
* Dalga boyu: **100.000 - 100 km**

**Anten**

Toprak dipolü (onlarca km), çok sarımlı ferrit çubuk alıcı

**Örnek çip**

Hazır RF çipi yok: ADS1262 gibi 32 bit ADC + düşük gürültülü yükselteç

**Nerede kullanılır**

* Derindeki denizaltıya kısa kod gönderme (ABD 76 Hz, Rusya 82 Hz)
* Maden göçüğünde yer içinden haberleşme
* Jeofizik: manyetotellürik ölçüm, Schumann rezonansı 7,8 Hz
* Boru içi robot (pig) izleme, 20-30 Hz

**Avantaj**

* Deniz suyunda yüzlerce metre derine iner
* Dünya çapında kapsama
* Metal ve toprağı aşar

**Dezavantaj**

* Veri hızı dakikada birkaç bit
* Verici anteni onlarca km
* 50 Hz şebeke gürültüsü çok yüksek

**Neden bu bant seçilir**

Başka hiçbir dalganın ulaşamadığı ortam varsa seçilir. Verici devlet ölçeğinde bir tesistir; ürün tasarımında yalnız manyetik indüksiyon biçimi pratiktir.

## 3 - 30 kHz: yüzeye yakın denizaltı, yıldırım ve metal algılama

* Aralık: **3 - 30 kHz**
* Dalga boyu: **100 - 10 km**

**Anten**

Üstten yüklü dev monopol, çok sarımlı halka

**Örnek çip**

STM32G4 içi ADC + op-amp, AD8421 enstrümantasyon yükselteci

**Nerede kullanılır**

* Denizaltı yayını (Türkiye'de Bafa/Denizköy vericisi, 26,7 kHz)
* Yıldırım konumlama ağları
* Metal dedektörleri (5-25 kHz)
* Rus Alfa seyrüsefer sistemi

**Avantaj**

* Deniz suyunda 10-20 m derinlik
* Binlerce km kararlı yer-iyonosfer kılavuzu
* Toprak içinde iyi algılama

**Dezavantaj**

* 50-200 bit/s hız
* Yüzlerce metrelik direk gerekir
* Atmosferik gürültü baskın

**Neden bu bant seçilir**

Uzak mesafeye kesintisiz tek yönlü yayın ya da gömülü metali indüksiyonla bulma gerektiğinde.

## 30 - 300 kHz: hayvan kulak küpesi, araç anahtarı ve kablosuz şarj

* Aralık: **30 - 300 kHz**
* Dalga boyu: **10 - 1 km**

**Anten**

Ferrit çubuk bobin, hava sarımlı bobin, 3B (3 eksen) LF bobin

**Örnek çip**

EM4095, TMS3705 (okuyucu); ATA5577 (etiket); AS3933 (uyandırma); bq51013B, STWLC38 (Qi alıcı)

**Nerede kullanılır**

* LF RFID: 125 kHz geçiş kartı, 134,2 kHz hayvan kimliği
* Araç immobilizer ve anahtarsız giriş uyandırması
* Qi kablosuz şarj (87-205 kHz, Qi2 MPP 360 kHz)
* DCF77 zaman yayını 77,5 kHz (Almanya, ≈ 2000 km)
* eLoran 100 kHz: GNSS yedeği

**Avantaj**

* Su ve dokudan etkilenmez, metale yakın bile okunur
* Uyandırma alıcısı birkaç µA çeker
* Menzil keskin sınırlı (güvenlik için iyi)

**Dezavantaj**

* Menzil çoğunlukla 10 cm - 2 m
* Veri hızı 1-8 kbit/s
* Çok sarımlı bobin pahalı ve hacimli

**Neden bu bant seçilir**

Hayvan, sıvı ve metal içeren ortamda yakın okuma ya da çok düşük tüketimli uyandırma istendiğinde.

## 300 kHz - 3 MHz: AM yayını ve çığ vericisi

* Aralık: **300 kHz - 3 MHz**
* Dalga boyu: **1.000 - 100 m**

**Anten**

Çeyrek dalga direk, ferrit çubuk (alıcı)

**Örnek çip**

Si4735, TEF6686 (AM/FM alıcı)

**Nerede kullanılır**

* AM yayını 526,5-1606,5 kHz
* Çığ arama vericisi 457 kHz
* NAVTEX deniz güvenlik mesajı 518 kHz
* NDB havacılık işaretleri
* Amatör 160 m bandı

**Avantaj**

* Yer dalgasıyla yüzlerce km, gece iyonosferle binlerce km
* Alıcı devresi çok basit
* Kar içinden geçer

**Dezavantaj**

* Gece girişimi ve anahtarlamalı güç kaynağı gürültüsü
* Verici anteni 50-150 m direk
* Ses bandı dar

**Neden bu bant seçilir**

Geniş alana ucuz alıcıyla ses yayını ya da çığ gibi yönlü yakın alan araması için.

## 3 - 30 MHz: iyonosferden seken kıtalar arası telsiz ve NFC

* Aralık: **3 - 30 MHz**
* Dalga boyu: **100 - 10 m**

**Anten**

Yarım dalga dipol, uçtan beslemeli tel, log-periyodik; NFC'de düzlemsel bobin

**Örnek çip**

ST25R3916B, PN7160, MFRC522 (NFC); NTAG213, ST25DV (etiket); Si5351 + Si4735 (HF)

**Nerede kullanılır**

* Kısa dalga yayın, amatör telsiz, askerî ve denizci haberleşmesi
* NFC ve HF RFID 13,56 MHz
* Ufuk ötesi radar (OTHR)
* 27 MHz CB ve model uzaktan kumanda
* 6,78 MHz rezonant kablosuz güç

**Avantaj**

* Altyapısız binlerce km menzil
* 13,56 MHz dünya çapında serbest
* Yakın alan bağlaşımı güvenli ve pilsiz etiket sağlar

**Dezavantaj**

* İyonosfer gün, mevsim ve güneş çevrimiyle değişir
* Bant dar, veri hızı düşük
* Antenler 5-40 m

**Neden bu bant seçilir**

Uydu ya da baz istasyonu olmadan çok uzağa ulaşmak veya dokundur-geç işlem yapmak için.

## 30 - 300 MHz: FM, havacılık, denizcilik ve derin sayaç okuma

* Aralık: **30 - 300 MHz**
* Dalga boyu: **10 - 1 m**

**Anten**

Çeyrek dalga kamçı, J-pole, folded dipol, sarmal kısaltılmış kamçı

**Örnek çip**

Si4463, CC1120, AX5043, ADF7021 (telsiz); Si4703 (FM); Si4684 (DAB)

**Nerede kullanılır**

* FM radyo 87,5-108 MHz, DAB+ 174-230 MHz
* Hava bandı 118-137 MHz AM, VOR/ILS 108-118 MHz
* Deniz telsizi ve AIS 156-162 MHz
* 169 MHz kablosuz sayaç okuma (wM-Bus N kipi)
* İtfaiye, orman ve amatör 2 m telsizleri

**Avantaj**

* Engebeyi ve bitki örtüsünü iyi dolanır
* Bina içine derin girer
* Gürültü HF'den düşük

**Dezavantaj**

* Anten 25 cm - 1,5 m; küçük ürüne sığmaz
* Lisanssız bant çok az
* Veri hızı sınırlı

**Neden bu bant seçilir**

Kırsal alanda tek vericiyle geniş ses kapsaması ya da bodrumdaki sayaca ulaşmak için.

## 300 - 700 MHz: kumanda, telsiz, televizyon ve implant

Alt UHF

* Aralık: **300 - 700 MHz**
* Dalga boyu: **1 m - 43 cm**

**Anten**

17,3 cm tel, normal kip yay sarmal, 433 MHz çip anten (geniş toprak ister)

**Örnek çip**

CC1101, SX1278, CMT2300A, Si4463; SYN480R (OOK alıcı); ZL70103 (implant)

**Nerede kullanılır**

* 433,05-434,79 MHz ISM: kumanda, hava istasyonu, TPMS
* 315 MHz (ABD/Asya) araç kumandası
* TETRA 380-400 MHz, PMR446, DMR
* Karasal TV 470-694 MHz
* Tıbbi implant MICS 402-405 MHz, acil işaret 406 MHz

**Avantaj**

* Duvardan geçişi 868 MHz ve 2,4 GHz'den iyi
* Ucuz OOK/FSK çipleri
* Dokuda kaybı makul (implant)

**Dezavantaj**

* 433 MHz'de güç 10 mW e.r.p. ile sınırlı
* Bant çok kalabalık, eşgüdüm yok
* λ/4 = 17 cm; küçük antenin verimi düşük

**Neden bu bant seçilir**

Düşük veri hızında ucuz ve engel aşan kumanda için; ABD'de 433 MHz kısıtlı olduğundan küresel ürün için uygun değildir.

## 863 - 928 MHz: menzil ve pil ömrünün en iyi dengesi

Sub-GHz ISM

* Aralık: **862 - 928 MHz**
* Dalga boyu: **≈ 34 cm**

**Anten**

λ/4 kamçı 82 mm, sarmal, PCB meander, çip anten; ağ geçidinde fiberglas kolinear

**Örnek çip**

SX1262, LR1121, LR2021, STM32WLE5, CC1312R, S2-LP, EFR32FG23/ZG23

**Nerede kullanılır**

* LoRaWAN, Sigfox, mioty, Wi-SUN, wM-Bus
* Z-Wave akıllı ev, Wi-Fi HaLow, alarm sistemleri
* UHF RFID: HGS geçiş etiketi, depo, mağaza
* ELRS/Crossfire drone kumandası
* Kablosuz mikrofon 863-865 MHz

**Avantaj**

* 2,4 GHz'e göre serbest uzayda ≈ 9 dB avantaj
* Pille yıllarca çalışır, km ölçeğinde menzil
* 2,4 GHz Wi-Fi kalabalığından uzak

**Dezavantaj**

* Avrupa/Türkiye 863-870, ABD 902-928, farklı ürün sürümü ister
* AB'de %0,1-%10 görev çevrimi
* Veri hızı çoğunlukla 50 kbit/s altında

**Neden bu bant seçilir**

Az veri, uzun menzil, pil ve özel ağ istendiğinde ilk aday. Görüntü ve ses akışı için uygun değildir.

## 600 MHz - 2,7 GHz: altyapısı hazır geniş alan bağlantısı

Hücresel bantlar

* Aralık: **600 MHz - 2,7 GHz**
* Dalga boyu: **50 - 11 cm**

**Anten**

Geniş bantlı monopol/PIFA, FPC anten, anten güçlendirici (boost) + eşleme

**Örnek çip**

nRF9151, BG95, SARA-R5, EG915U, SIM7080G; Snapdragon X35/X75 (5G)

**Nerede kullanılır**

* 2G/3G/LTE ve 5G FR1; Türkiye'de 700 MHz 5G
* NB-IoT ve LTE-M: sayaç, takip, şehir sensörü
* Araç telematiği ve POS terminali (LTE Cat-1 bis)
* DECT telefon 1880-1900 MHz

**Avantaj**

* Kendi ağını kurmadan ulusal kapsama
* Lisanslı bant: girişim düşük, hizmet garantisi
* Hareketlilik ve dolaşım

**Dezavantaj**

* SIM, abonelik ve operatör sertifikası maliyeti
* 700 MHz'de küçük anten verimi düşer
* Verici tepe akımı 0,5-2 A

**Neden bu bant seçilir**

Cihaz şehir ya da ülke genelinde dağınıksa ve ağ geçidi kurulamıyorsa.

## 1 - 2,5 GHz: konumun geldiği bant

L / S bandı: GNSS ve uydu

* Aralık: **1 - 2,5 GHz**
* Dalga boyu: **30 - 12 cm**

**Anten**

Seramik kare yama (25×25 mm), helikal (QFH), çip anten; aktif anten LNA'lı

**Örnek çip**

MAX-M10S, ZED-F9P, LC29H, UM980; Iridium 9603N; MAX2659, BGA524N6 (LNA)

**Nerede kullanılır**

* GPS L1 1575,42 / L5 1176,45 MHz, Galileo, BeiDou, GLONASS
* Iridium 1616-1626,5 MHz, Inmarsat, Globalstar
* ADS-B 1090 MHz, DME 960-1215 MHz
* NTN: uydudan doğrudan telefona (n255/n256)

**Avantaj**

* Küresel kapsama, bulut ve yağmur etkisiz
* Alıcı küçük ve ucuz
* L1 + L5 çift bantla çokyollu yansıma azalır

**Dezavantaj**

* Yere gelen güç ≈ −128 dBm: kolay bastırılır ve aldatılır
* Bina içinde çalışmaz
* Açık gökyüzü ve dairesel polarizasyon ister

**Neden bu bant seçilir**

Açık havada mutlak konum ve zaman gerektiğinde. İçeride UWB, BLE ya da Wi-Fi ile tamamlanır.

## 2,4 GHz: dünyanın her yerinde serbest olan ortak bant

2,4 GHz ISM

* Aralık: **2,400 - 2,4835 GHz**
* Dalga boyu: **12,2 cm**

**Anten**

PCB ters-F (IFA/MIFA), çip anten, yama, u.FL'li FPC

**Örnek çip**

nRF54L15, nRF52840, CC2340R5, EFR32BG24, ESP32-C6, STM32WBA55, DA14531

**Nerede kullanılır**

* BLE, klasik Bluetooth, Wi-Fi 4/6/7
* Zigbee, Thread, Matter over Thread
* ANT+, kablosuz fare/klavye, drone kumandası
* Mikrodalga fırın, 2,4 GHz video ve LoRa

**Avantaj**

* Tek donanım sürümüyle dünya çapında satış
* Küçük anten: λ/4 = 31 mm, PCB'ye çizilir
* Çok ucuz ve zengin çip ekosistemi

**Dezavantaj**

* Çok kalabalık; bir arada çalışma şart
* Suda ve insan bedeninde güçlü soğurma
* Bina içi menzil 868 MHz'in yarısı kadar

**Neden bu bant seçilir**

Telefonla konuşacak, küresel satılacak ve küçük olacak her üründe başlangıç noktası.

## 3,3 - 5 GHz: 5G'nin kapasite bandı

3,3 - 5 GHz

* Aralık: **3,3 - 5,0 GHz**
* Dalga boyu: **9 - 6 cm**

**Anten**

Çift polarize yama/dipol dizi, telefonda metal çerçeve yarığı

**Örnek çip**

Snapdragon X80, MediaTek M90; ADRV9029 (baz istasyonu alıcı-vericisi)

**Nerede kullanılır**

* 5G n77/n78/n79; Türkiye'de 3,5 GHz
* Uydu C-bant iniş 3,4-4,2 GHz
* Radar altimetre 4,2-4,4 GHz
* UWB kanal 1-4 (birçok ülkede kısıtlı)

**Avantaj**

* Operatör başına 80-140 MHz bant
* Massive MIMO panel makul boyda (64 eleman)
* Kapsama mmWave'e göre çok daha iyi

**Dezavantaj**

* Bina içine giriş 700 MHz'den zayıf
* Lisans pahalı
* Güneş panelli küçük IoT için gereksiz karmaşık

**Neden bu bant seçilir**

Şehirde yüzlerce Mbit/s gerektiğinde; hücre yarıçapı birkaç yüz metre kabul ediliyorsa.

## 5 - 7 GHz: yüksek hızlı kablosuz ağın ana bandı

5 - 7 GHz

* Aralık: **5,15 - 7,125 GHz**
* Dalga boyu: **5,8 - 4,2 cm**

**Anten**

Çift/üç bantlı PCB anten, dipol dizi, yama dizi, FPC

**Örnek çip**

ESP32-C5 (2,4+5 GHz), nRF7002, CYW55513, QCN9274, FastConnect 7900

**Nerede kullanılır**

* Wi-Fi 5/6/6E/7; Türkiye ve AB'de 6 GHz için 5945-6425 MHz
* Drone analog/sayısal görüntü 5,8 GHz
* V2X araç haberleşmesi 5,9 GHz
* Noktadan noktaya köprü bağlantıları

**Avantaj**

* 160-320 MHz kanal, Gbit/s hız
* 2,4 GHz'e göre temiz
* Küçük antenle 4×4 MIMO

**Dezavantaj**

* Duvar kaybı 2,4 GHz'den belirgin yüksek
* 5 GHz'in bir kısmında radar algılama (DFS) zorunlu
* Güç tüketimi pilli sensör için fazla

**Neden bu bant seçilir**

Kısa mesafede video, büyük dosya ve düşük gecikme gerektiğinde.

## 6 - 8,5 GHz UWB: 10 santimetrede konum ve güvenli mesafe

* Aralık: **6,0 - 8,5 GHz (3,1 - 10,6)**
* Dalga boyu: **5 - 3,5 cm**

**Anten**

Eliptik monopol, geniş bant yama, Vivaldi; açı için λ/2 aralıklı 2-3 yama

**Örnek çip**

DW3110, QM33120W, QM35825, SR150/SR250, NCJ29D6, ST64UWB

**Nerede kullanılır**

* Araç ve kapı için dijital anahtar (CCC, Aliro)
* Fabrika ve depo gerçek zamanlı konumlama (RTLS)
* Etiket bulma (AirTag, Galaxy SmartTag+)
* Çocuk unutma ve varlık algılama radarı

**Avantaj**

* ±5-10 cm mesafe doğruluğu
* Yansımaları zamanda ayırır
* Röle saldırısına dayanıklı (STS)
* Gürültü altı güç: başka sistemi bozmaz

**Dezavantaj**

* Ortalama −41,3 dBm/MHz sınırı menzili 20-100 m'de tutar
* Çip ve akım BLE'den pahalı (RX ≈ 50 mA)
* Metal ve beden arkasında hata büyür

**Neden bu bant seçilir**

Mesafenin doğruluğu ya da güvenliği işin kendisiyse; yalnız yakınlık yetiyorsa BLE daha ucuzdur.

## 8 - 12 GHz: denizci, hava ve yer gözlem radarı

X bandı

* Aralık: **8 - 12 GHz**
* Dalga boyu: **3,7 - 2,5 cm**

**Anten**

Yarıklı dalga kılavuzu dizi, yama dizi, parabol

**Örnek çip**

ADAR1000 (hüzme çipi), ADTR1107 (ön uç), HB100 modül

**Nerede kullanılır**

* Deniz seyir radarı 9,3-9,5 GHz
* Hava savunma ve atış kontrol radarı
* SAR uyduları (TerraSAR-X, ICEYE)
* 10,525 GHz hareket sensörü (HB100)
* Derin uzay haberleşmesi 8,4 GHz

**Avantaj**

* Küçük antenle dar hüzme (1 m ≈ 2°)
* Yağmur kaybı Ku/Ka'dan düşük
* GaN ve faz dizili çip olgun

**Dezavantaj**

* Sivil lisanssız kullanım çok sınırlı
* FR-4 kart uygun değil
* Güç yükselteci pahalı

**Neden bu bant seçilir**

Kilometrelerce menzilde ince açı ayrımı gerektiğinde.

## 12 - 40 GHz: uydu interneti ve 5G milimetre dalga

Ku / Ka bandı ve 5G FR2

* Aralık: **12 - 40 GHz**
* Dalga boyu: **2,5 cm - 7,5 mm**

**Anten**

Parabol + LNB, faz dizili yama panel, telefonda paket içi anten (AiP)

**Örnek çip**

ADAR1000 (Ku), ADMV4828 (24-29,5 GHz), Snapdragon X75 + QTM565

**Nerede kullanılır**

* Uydu TV 10,7-12,75 GHz (Türksat)
* Starlink kullanıcı bağlantısı Ku, ağ geçidi Ka
* 5G FR2: 24,25-29,5 ve 37-43,5 GHz
* Noktadan noktaya baz istasyonu bağlantısı

**Avantaj**

* Yüzlerce MHz bant: Gbit/s
* Elektronik hüzme yönlendirme düz panelle
* Frekans tekrar kullanımı yüksek

**Dezavantaj**

* Yağmur kaybı: 30 GHz'de 25 mm/sa için ≈ 5 dB/km
* El, yaprak ve duvar kapatır
* PCB ve montaj toleransı pahalı

**Neden bu bant seçilir**

Görüş hattı olan yüksek kapasiteli bağlantılarda.

## 24 GHz: ucuz hız ve varlık radarı

24 GHz ISM

* Aralık: **24,00 - 24,25 GHz**
* Dalga boyu: **12,4 mm**

**Anten**

4-32 elemanlı seri beslemeli yama dizi

**Örnek çip**

BGT24LTR11, BGT24MTR11, ADF5901 + ADF5904 + ADF4159, HLK-LD2410

**Nerede kullanılır**

* Kapı ve aydınlatma hareket sensörü
* Trafik hız ölçümü, spor hız radarı
* Sıvı seviye ölçümü (endüstriyel TLPR)
* Yakıt tankı ve su seviyesi

**Avantaj**

* Ürünü ucuz, küresel ISM bandı
* RO4350B ve hatta kısa hatlarda FR-4 ile çalışılır
* Toz, sis ve karanlıktan etkilenmez

**Dezavantaj**

* 250 MHz bant: menzil ayrımı 60 cm
* 60 GHz'e göre büyük anten
* Eski geniş bant 24 GHz otomotiv kullanımı bitti

**Neden bu bant seçilir**

Yalnız hareket ve hız gerekiyorsa; insan sayma ya da solunum için 60 GHz daha uygundur.

## 60 GHz: oda içi radar ve kablo hızında bağlantı

60 GHz

* Aralık: **57 - 71 GHz**
* Dalga boyu: **5,3 - 4,2 mm**

**Anten**

Paket içi anten (AiP/AoP), RO3003 üstünde yama dizi, lens

**Örnek çip**

BGT60TR13C, BGT60UTR11AIP, IWRL6432, IWR6843AOP, Acconeer A121

**Nerede kullanılır**

* Varlık, solunum ve düşme algılama
* Araç içi çocuk algılama
* El hareketi ve robot güvenliği
* WiGig 802.11ad/ay, kablosuz omurga

**Avantaj**

* 7 GHz'e varan bant: menzil ayrımı 2-4 cm
* Oksijen emilimi (≈ 15 dB/km) komşu girişimini keser
* Anten çipin paketine sığar

**Dezavantaj**

* Duvar geçmez, menzil metre ölçeği
* Plastik kapak kalınlığı ve εr'si dalgayı bozar
* Ölçüm cihazı pahalı

**Neden bu bant seçilir**

Kamera istemeyen mahremiyetli algılamada ve ince mesafe ölçümünde.

## 76 - 81 GHz: otomotiv radarının standart bandı

76 - 81 GHz

* Aralık: **76 - 81 GHz**
* Dalga boyu: **3,9 - 3,7 mm**

**Anten**

Seri beslemeli yama tarak dizisi, dalga kılavuzu anten, lens

**Örnek çip**

AWR2944, AWRL1432, IWRL1432, AWR1843, TEF82xx, SAF85xx, CTRX8181

**Nerede kullanılır**

* 76-77 GHz uzun menzil: uyarlamalı hız sabitleyici
* 77-81 GHz kısa menzil: kör nokta, park
* Drone ve tarım aracı engel algılama
* Seviye ve akış ölçümü

**Avantaj**

* 4 GHz bant: 3,75 cm menzil ayrımı
* Küçük antenle ince açı
* Lisanssız, olgun FMCW çipleri

**Dezavantaj**

* RO3003 sınıfı kart ve ±25 µm işleme
* Radom ve boya kaybı
* Sertifikasyon ve kalibrasyon maliyeti

**Neden bu bant seçilir**

250 m'ye kadar araç, birkaç cm'ye kadar engel ölçümü gerektiğinde.

## 71 - 170 GHz: fiber hızında köprü ve 6G araştırması

E / W / D bandı

* Aralık: **71 - 170 GHz**
* Dalga boyu: **4,2 - 1,8 mm**

**Anten**

Cassegrain parabol, boynuz, çip üstü/paket içi anten, lens

**Örnek çip**

Infineon BGT80, Silicon Radar TRA_120 (122 GHz), Gotmic / VDI modülleri

**Nerede kullanılır**

* E-bant noktadan noktaya 71-76 / 81-86 GHz
* 94 GHz bulut ve helikopter radarı
* 122 GHz ISM kısa mesafe sensörü
* D-bant 6G ve omurga denemeleri

**Avantaj**

* 10 Gbit/s üstü bağlantı
* Çok küçük anten, çok dar hüzme
* 94 GHz atmosfer penceresi

**Dezavantaj**

* Yağmurda 10+ dB/km
* Ucuz paket ve konnektör yok
* Çip verimi düşük

**Neden bu bant seçilir**

Fiber çekilemeyen 1-3 km'lik görüş hatlı kapasite ihtiyacında.

## 0,3 - 10 THz: radyo ile ışık arasındaki laboratuvar bandı

Alt-THz / THz

* Aralık: **0,3 - 10 THz**
* Dalga boyu: **1 mm - 30 µm**

**Anten**

Köşegen boynuz, fotoiletken anten, silikon lens

**Örnek çip**

VDI çarpan zincirleri, Terasense kameralar, SiGe BiCMOS araştırma çipleri

**Nerede kullanılır**

* Güvenlik tarama ve paket içi görüntüleme
* İlaç kaplama kalınlığı ve malzeme spektroskopisi
* Radyo astronomi (ALMA)
* Kısa mesafe Tbit/s denemeleri

**Avantaj**

* Milimetre altı görüntü ayrımı
* İyonlaştırıcı değil
* Boş spektrum çok geniş

**Dezavantaj**

* Kaynak gücü mikrowatt-miliwatt
* Su buharı soğurması çok yüksek
* Donanım on binlerce dolar

**Neden bu bant seçilir**

Araştırma ve özel ölçüm cihazında; ticari haberleşme ürünü için erken.

## Derinlemesine

### Bant seçimini yöneten dört fizik kuralı

1. **Anten boyu:** verimli bir anten en az λ/4 ve onu taşıyan bir toprak ister. 433 MHz'de bu 17 cm, 2,45 GHz'de 3 cm'dir.
2. **Yayılma:** aynı kazançta $FSPL \propto f^2$. 868 MHz'den 2,44 GHz'e geçmek 9 dB'ye mal olur.
3. **Bant genişliği:** taşıyıcının yüzde birkaçı kadar bant pratiktir. Gbit/s için GHz'ler gerekir.
4. **Ortam:** iletken ortamda (deniz suyu, doku) nüfuz derinliği $\delta = 1/\sqrt{\pi f \mu \sigma}$ ile azalır.

```python
from rfkit.temel import deri_kalinligi_m
for f in (76, 20e3, 125e3, 13.56e6):       # deniz suyu, sigma = 4 S/m
    print(f"{f:>10.0f} Hz  {deri_kalinligi_m(f, sigma=4):8.2f} m")
```

Denizaltının 76 Hz ile yüzlerce metrede (birkaç nüfuz derinliği) haberleşebilmesinin, Bluetooth'un ise suda birkaç santimetrede ölmesinin nedeni budur.

### Karar akışı

```mermaid
flowchart TD
  A[Ne taşıyacağım?] -->|yalnız kimlik, pilsiz| B{Mesafe}
  B -->|< 10 cm| B1[NFC 13,56 MHz / LF 125 kHz]
  B -->|1-10 m| B2[UHF RFID 865-868 MHz]
  A -->|az veri, pil| C{Mesafe ve altyapı}
  C -->|oda, telefon| C1[2,4 GHz BLE / Thread]
  C -->|km, kendi ağım| C2[868 MHz LoRa / mioty / wM-Bus]
  C -->|ülke geneli| C3[Hücresel LPWAN]
  C -->|okyanus, çöl| C4[Uydu L/S bandı]
  A -->|video, çok veri| D[5-6 GHz Wi-Fi / 5G]
  A -->|mesafe ve konum| E{Doğruluk}
  E -->|10 cm| E1[UWB 6-8,5 GHz]
  E -->|0,5 m| E2[BLE Channel Sounding]
  E -->|açık hava| E3[GNSS]
  A -->|algılama| F[24 / 60 / 77 GHz radar]
```

### Lisanssız bandın görünmeyen maliyeti

ISM bandı ücretsizdir ama korumasızdır: girişime itiraz edemezsin. 868 MHz'de görev çevrimi, 5 GHz'de DFS, 2,4 GHz'de uyarlamalı erişim kuralları kapasiteyi belirler. Ürün mimarisini kurarken "günde kaç mesaj, en kötü durumda kaç yineleme" sorusunu bu kurallarla birlikte yanıtla.

---

[← Temeller](01-temeller.md) · [İçindekiler](../README.md#icindekiler) · [Modülasyon ve erişim →](03-modulasyon-ve-erisim.md)
