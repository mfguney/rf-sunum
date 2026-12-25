# 14. Ölçüm ve ayar

VNA, spektrum analizörü ve OTA: sayıya dönmeyen tasarım bitmemiştir.

[← Tasarım programları](13-tasarim-programlari.md) · [İçindekiler](../README.md#icindekiler) · [Mevzuat, EMC ve güvenlik →](15-mevzuat-emc-guvenlik.md)

**Bu bölümde**

* Anteni VNA ile ölçmek: referans düzlemi her şeydir
* Eşleme atölyesi: üç ölçümde doğru parça
* Ölçü aletleri: 60 dolardan odaya
* Oda yoksa: açık alanda dürüst menzil testi
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Anteni VNA ile ölçmek: referans düzlemi her şeydir

<img src="../sekiller/vna_olcum.png" alt="VNA, ferritli kablo ve anten kartı ölçüm düzeni" width="820">

**Hazırlık**

* RF çipi sök ya da 0 Ω ile ayır
* Yarı sert kabloyu ağ girişine lehimle, dış örgüyü toprağa

**Kalibrasyon**

* Kablo ucunda SOL
* Kart hattı için port uzatma: açık uçta S11 tek noktaya toplansın

**Ölç**

* Kasa kapalı, pil ve ekran takılı
* Elle tutunca kayıyorsa kablo ışıyordur: ferrit ekle

## Eşleme atölyesi: üç ölçümde doğru parça

| Adım | Ne yap | Neye bak |
|---|---|---|
| 1 | Seri yere 0 Ω, şöntler boş: çıplak anteni ölç | Smith'te 2,40-2,48 GHz yayı nerede |
| 2 | rfkit.esleme.l_agi ya da SimSmith ile iki çözüm çıkar | Küçük değişimli, standart değerli olanı seç |
| 3 | Tak, ölç. Hedef yay merkez çevresinde küçük halka | Bant kenarlarında S11 ≤ −10 dB |
| 4 | Komşu değerleri dene (±1 standart adım) | Duyarlılık: tolerans ne kadar yer bırakıyor |
| 5 | Son değeri 5-10 kartta doğrula | Ortalama ve saçılma |
| 6 | OTA ya da kıyaslı RSSI ile verimi doğrula | S11 düzelip RSSI düzelmediyse kayıp eklenmiştir |

**Hangi anteni düzeltemezsin**

Direnci 5 Ω altında ya da bandı ihtiyacın yarısından dar olan anten ağla kurtarılmaz. Kol boyunu, boş alanı ya da kart boyunu değiştir.

## Ölçü aletleri: 60 dolardan odaya

| Alet | Ne ölçer | Giriş düzeyi | Orta / profesyonel |
|---|---|---|---|
| VNA | S11, S21, empedans | NanoVNA-H4 (1,5 GHz), LiteVNA 64 (6 GHz) | Pocket VNA, LibreVNA, Keysight FieldFox |
| Spektrum analizörü | TX gücü, harmonik, girişim | tinySA Ultra+ | Siglent SSA3000X, R&S FPC |
| SDR | Demodülasyon, izleme | RTL-SDR V4, HackRF | USRP B210, ADALM-Pluto (öğrenme) |
| Güç profili | Ortalama akım, pil | Nordic PPK2 | Joulescope, Otii Arc |
| Protokol dinleyici | BLE, Zigbee, Thread paketi | nRF52840 Dongle + Wireshark | Ellisys, Frontline |
| OTA odası | Verim, TRP, TIS, desen | RF kutusu + kıyas anteni | SATIMO/MVG, yankı odası; dışarıdan hizmet |
| Yakın alan probu | EMC kaynağı bulma | H-alan prob seti | Langer, tarayıcı masa |

## Oda yoksa: açık alanda dürüst menzil testi

**Düzen**

* Görüş hatlı, 1,5 m yükseklik, iki uç da sabit tripodda
* Bilinen kıyas anteni (yarım dalga dipol) ile önce ölç
* Cihazı 0-315° arası 45° adımla çevir, iki polarizasyon

**Kaydet**

* RSSI ve paket hata oranı (PER) birlikte
* TX gücü, kanal, veri hızı, hava, pil düzeyi
* En kötü yön, ortalamadan önemlidir

| Uzaklık | 868 MHz serbest uzay kaybı | 2,44 GHz | 6,49 GHz (UWB) |
|---|---|---|---|
| 1 m | 31,2 dB | 40,2 dB | 48,7 dB |
| 10 m | 51,2 dB | 60,2 dB | 68,7 dB |
| 100 m | 71,2 dB | 80,2 dB | 88,7 dB |
| 1 km | 91,2 dB | 100,2 dB | 108,7 dB |

Ölçülen kayıp tablodan 6 dB'den çok saparsa neden ara: yer yansıması, polarizasyon ya da anten verimi.

## Derinlemesine

### NanoVNA ile 2,4 GHz notu

NanoVNA-H/H4 temel kipte 300 MHz'e, harmoniklerle 1,5 GHz'e kadar ölçer. **2,4 GHz için LiteVNA 64, NanoVNA-F V2/V3 ya da LibreVNA** gerekir. 5-8 GHz (Wi-Fi 6E, UWB) için en az 9 GHz'lik masaüstü VNA kirala ya da laboratuvar kullan.

### Ölçüm düzeneği

1. 5-8 cm yarı sert koaksiyel (UT-047) kes, bir uca SMA.
2. Dış örgüyü iki noktadan toprağa lehimle; iç iletkeni π ağının **çip tarafındaki** pedine bağla.
3. Kablo ucunda SOL kalibrasyonu yap (küçük kartlarla: açık, kısa, 50 Ω 0402).
4. Port uzatmayı kartta açık devreyken S11 tek noktaya toplanana dek ayarla.
5. Kabloyu antenden **uzağa** ve kart düzlemine dik çıkar, 2-3 ferrit boncuk tak.

### Kıyaslı verim ölçümü (Wheeler benzeri, evde)

Metal bisküvi kutusu + VNA: anteni önce boşta, sonra yarıçapı ≈ λ/2π olan iletken kutunun içinde ölç. Rezonansta dirençler $R_{boş}$ ve $R_{kutu}$ ise:

$$\eta \approx \frac{R_{boş}-R_{kutu}}{R_{boş}}$$

±%15 hata bekle; iki tasarımı **kıyaslamak** için yeterlidir.

### Paket hata oranıyla duyarlılık

İki kartı koaksiyel ve ayarlı zayıflatıcıyla (ekranlı kutuda) bağla. PER %30,8 (BLE, 37 bayt) ya da %1 (802.15.4) noktasını bul. Veri sayfasından 2 dB'den çok sapıyorsan alma yolunda kayıp ya da kart içi gürültü vardır. Aynı testi DC-DC kapalıyken yinele: fark, kartın kendi gürültüsüdür.

---

[← Tasarım programları](13-tasarim-programlari.md) · [İçindekiler](../README.md#icindekiler) · [Mevzuat, EMC ve güvenlik →](15-mevzuat-emc-guvenlik.md)
