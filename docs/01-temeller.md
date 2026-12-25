# 1. Temeller

Dalga, desibel, yol kaybı, gürültü ve link bütçesi. Geri kalan her şey bu sayfalara dayanır.

[← Ana sayfa](../README.md) · [İçindekiler](../README.md#icindekiler) · [Frekans haritası →](02-frekans-haritasi.md)

**Bu bölümde**

* Frekans yükseldikçe anten küçülür, menzil kısalır, bant genişler
* Desibel: çarpmayı toplamaya çeviren dil
* Yakın alan bağlaşır, uzak alan ışır; polarizasyon ikisini eşler
* Yol kaybı: frekans iki katına çıkınca 6 dB daha gider
* Yer yansıması: alçak antende 80 metreden sonra menzil çöker
* Fresnel bölgesi ve radyo ufku: görüyor olmak yetmez
* Duvarlar frekansla sertleşir: aynı bina, farklı kayıp
* Yağmur ve hava: 10 GHz altında unut, üstünde hesapla
* Gürültü tabanı: bant daraldıkça daha zayıf sinyal duyulur
* Link bütçesi: 2 km LoRa hattında 20 dB pay kalıyor
* Sönümleme payı: 20 dB pay bağlantıyı %99 tutar, ikinci anten bedeli yarılar
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Frekans yükseldikçe anten küçülür, menzil kısalır, bant genişler

<img src="../sekiller/spektrum.png" alt="3 Hz'ten 1 THz'e spektrum haritası ve başlıca kullanımlar" width="820">

* **λ = c / f:** 300 / f(MHz) metre verir. 868 MHz'de λ = 34,5 cm, çeyreği 8,6 cm.
* Üç kural bütün seçimleri açıklar: anten boyu λ ile, serbest uzay kaybı f² ile, kullanılabilir bant kabaca f ile ölçeklenir.

## Desibel: çarpmayı toplamaya çeviren dil

| dBm | Güç | Nerede görürsün |
|---|---|---|
| +43 | 20 W | Baz istasyonu taşıyıcısı |
| +30 | 1 W | FCC sınırı, 2,4 GHz |
| +20 | 100 mW | Wi-Fi, e.i.r.p. sınırı 2,4 GHz |
| +14 | 25 mW | LoRa AB sınırı (e.r.p.) |
| 0 | 1 mW | Düğme pilli BLE |
| −30 | 1 µW | Ağ geçidinin dibinde RSSI |
| −96 | 0,25 pW | BLE 1M duyarlılığı |
| −137 | 0,02 fW | LoRa SF12 duyarlılığı |
| −174 | kT, 1 Hz | Oda sıcaklığında gürültü |

**Ezberlenecek beş kural**

* +3 dB = 2 kat güç, −3 dB = yarı güç
* +10 dB = 10 kat güç
* +6 dB = serbest uzayda 2 kat menzil
* dBm + dB = dBm; dBm + dBm toplanmaz
* P(mW) = 10^(dBm/10)

**Birimleri karıştırma**

* **dBi:** izotropiğe göre. **dBd:** dipole göre. 0 dBd = 2,15 dBi
* **e.i.r.p.** = TX gücü − kayıp + kazanç (dBi)
* **e.r.p.** = e.i.r.p. − 2,15 dB. 25 mW e.r.p. = 14 dBm e.r.p. = 16,15 dBm e.i.r.p.
* **dBµV → dBm:** 50 Ω'da 107 çıkar

> dBm mutlak güç, dB oran, dBi izotropik antene göre kazanç, dBd dipole göre kazançtır (0 dBd = 2,15 dBi).

## Yakın alan bağlaşır, uzak alan ışır; polarizasyon ikisini eşler

<img src="../sekiller/alan_polarizasyon.png" alt="Yakın ve uzak alan bölgeleri ile doğrusal ve dairesel polarizasyon" width="820">

**Sınır nerede**

* Tepkin bölge: r &lt; λ/2π (13,56 MHz'de 3,5 m, 2,45 GHz'de 2 cm)
* Uzak alan: r > 2D²/λ (10 cm anten, 2,45 GHz: 16 cm)

**Polarizasyon uyumsuzluğu**

* Dik ↔ yatay: kuramda sonsuz, pratikte 15-25 dB kayıp
* Dairesel ↔ doğrusal: 3 dB. Yönü belirsiz cihazda güvenli seçim

## Yol kaybı: frekans iki katına çıkınca 6 dB daha gider

<img src="../sekiller/fspl.png" alt="Serbest uzay yol kaybının mesafeye göre değişimi" width="820">

**Formül**

* FSPL(dB) = 32,44 + 20·log d(km) + 20·log f(MHz)
* Kapalı ortam: PL = PL(1 m) + 10·n·log d

**Tipik n üsleri**

* Serbest uzay: 2,0
* Koridor (kılavuz etkisi): 1,6-1,8
* Ofis, aynı kat: 2,7-3,5
* Fabrika: 2,5-3,3
* Katlar arası, yoğun şehir: 4-5

Kaybın nedeni havanın emmesi değil, yüksek frekansta aynı kazançlı antenin etkin alanının küçülmesidir: Ae = G·λ²/4π.

## Yer yansıması: alçak antende 80 metreden sonra menzil çöker

<img src="../sekiller/iki_isin.png" alt="İki ışınlı yayılım modeli, 868 MHz, 1,5 metre anten yüksekliği" width="820">

**Neden önemli**

* Kırılma mesafesi: 4π·h₁·h₂/λ
* Sonrasında kayıp 40·log d ile büyür
* Anteni iki katı yükseğe koymak 6 dB kazandırır

**Tasarım sonucu**

* Ağ geçidini yükselt; gücü artırmaktan ucuzdur
* Yerdeki sayaç ya da park sensöründe 40 dB/dekad ile hesapla

## Fresnel bölgesi ve radyo ufku: görüyor olmak yetmez

<img src="../sekiller/fresnel.png" alt="Birinci Fresnel bölgesi ve engel" width="820">

| Hat | r₁ (ortada) | %60'ı |
|---|---|---|
| 1 km, 868 MHz | 9,3 m | 5,6 m |
| 1 km, 2,44 GHz | 5,5 m | 3,3 m |
| 5 km, 868 MHz | 20,8 m | 12,5 m |

**Radyo ufku**

* d(km) = 4,12·(√h₁ + √h₂)
* Direk 15 m, cihaz 1,5 m: 21 km

**Uygulama**

* Arazi profili için Radio Mobile, SPLAT! ya da CloudRF ile ağ geçidi yerini sahaya çıkmadan ele
* Ağaç yazın yapraklanınca 868 MHz'de 5-10 dB, 2,4 GHz'de 10-20 dB ek kayıp getirebilir; payı buna göre bırak

## Duvarlar frekansla sertleşir: aynı bina, farklı kayıp

| Tipik geçiş kaybı (dB) | 868 MHz | 2,4 GHz | 5-6 GHz |
|---|---|---|---|
| Alçıpan | 1 | 3 | 4 |
| Cam (düz) | 1 | 2 | 4 |
| Tuğla, 10 cm | 4 | 6 | 11 |
| Beton, 20 cm | 12 | 18 | 30 |
| Low-E kaplamalı cam | 20 | 26 | 30 |

**Okuma**

* Değerler tipiktir, ±5 dB oynar; demir donatı ve nem artırır
* Metal kaplı ısı camı en kötüsüdür
* Asansör, soğuk oda, metal pano: 40+ dB, dışarı anten çıkar

**İnsan bedeni**

* 2,4 GHz: 10-20 dB gölge
* 868 MHz: 5-10 dB
* 60 GHz: tam kapatma
* Giyilebilirde iki antenli çeşitleme ya da örgü düşün

## Yağmur ve hava: 10 GHz altında unut, üstünde hesapla

<img src="../sekiller/yagmur.png" alt="ITU-R P.838-3 katsayılarıyla yağmur zayıflaması" width="820">

**Yağmur**

* γ = k·R^α (ITU-R P.838-3)
* 30 GHz, 25 mm/sa: 5,1 dB/km
* 77 GHz radar 200 m'de gidiş-dönüş ≈ 4 dB kaybeder

**Oksijen ve su buharı**

* 22 GHz su buharı: ≈ 0,2 dB/km
* 60 GHz oksijen: ≈ 15 dB/km
* Pencereler: 35, 94, 140 GHz
* Oda içinde etkisi yoktur

Eğriler yatay polarizasyon içindir; dikeyde kayıp biraz daha azdır.

## Gürültü tabanı: bant daraldıkça daha zayıf sinyal duyulur

<img src="../sekiller/gurultu.png" alt="Gürültü tabanı ve çeşitli teknolojilerin duyarlılığı" width="820">

**Formül**

* Duyarlılık = −174 + 10·log BW + NF + SNR
* BLE 1M: −174 + 60 + 7 + 11 = −96 dBm

**Çizginin altındakiler**

* LoRa ve UWB gürültünün altında çözer: işlem kazancı
* SF12'de 20 dB altına iner
* Bedeli: hız düşer, havada kalma uzar

## Link bütçesi: 2 km LoRa hattında 20 dB pay kalıyor

<img src="../sekiller/link_selale.png" alt="868 MHz LoRa hattının link bütçesi şelalesi" width="820">

**Pay = RX gücü − duyarlılık.** Sabit hat için 10-15 dB, hareketli ya da iç mekân için 20-30 dB hedefle.

**En sık unutulanlar:** küçük antenin negatif kazancı, eşleme kaybı, beden gölgesi, kasanın kaydırdığı rezonans.

> Hesap: 14 − 1 − 1 − 97,2 − 28 + 2 − 1 = −112 dBm. SF10 duyarlılığı 125 kHz, NF 6 dB, SNR −15 dB ile −132 dBm.

## Sönümleme payı: 20 dB pay bağlantıyı %99 tutar, ikinci anten bedeli yarılar

<img src="../sekiller/sonumleme.png" alt="Rayleigh sönümlemede kopma olasılığı" width="820">

**Rayleigh kanalı**

* Görüş hattı yoksa yansımalar toplanır ve yer yer söner
* Derin çukurlar λ/2 aralıklıdır: 2,45 GHz'de 6 cm
* Kopma = 1 − exp(−10^(−pay/10))

**Çözümler**

* Uzay: λ/4 ve üstü aralıklı iki anten
* Frekans atlama (BLE, FHSS)
* Zaman: yineleme, farklı SF
* Geniş bant (UWB, OFDM)

## Derinlemesine

### Desibelle düşünmek

Güç oranı $10\log_{10}$, gerilim oranı $20\log_{10}$ ile dB'ye çevrilir. Zincirdeki her parça bir toplama işlemine dönüşür:

$$P_{RX} = P_{TX} - L_{TX} + G_{TX} - L_{yol} + G_{RX} - L_{RX}$$

```python
from rfkit import temel as t
print(t.dbm_w(14) * 1000)          # 25.1 mW
print(t.w_dbm(0.5))                # 27.0 dBm
print(t.eirp_erp(16.15))           # 14.0 dBm e.r.p.
```

### Serbest uzay kaybı nereden gelir

İzotropik verici gücü $4\pi d^2$ yüzeyine yayar. Alıcı antenin topladığı alan $A_e = G\lambda^2/4\pi$ kadardır. İkisi birleşince Friis denklemi çıkar:

$$\frac{P_r}{P_t} = G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2 \quad\Rightarrow\quad FSPL_{dB} = 32{,}44 + 20\log d_{km} + 20\log f_{MHz}$$

Yani yüksek frekansta kaybolan şey enerji değil, **aynı kazançlı antenin fiziksel açıklığıdır**. İki uçta sabit *alanlı* anten (parabol, dizi) kullanılırsa sonuç tersine döner: yüksek frekans kazandırır. Uydu ve mmWave bu yüzden çalışır.

### Uçtan uca link bütçesi

```python
from rfkit import temel as t, lora
f = 868e6
yol = t.fspl_db(2000, f)                       # 97.2 dB
rx = t.alinan_guc_dbm(14 - 1, -1, 2, yol, diger_kayip_db=28 + 1)
duy = lora.duyarlilik(10)                      # -132 dBm
print(round(rx, 1), round(duy, 1), "pay:", round(rx - duy, 1), "dB")
```

Aynı bütçeyi tersine çevirip menzil bulmak da mümkündür. Ofis içinde yol kaybı üssü $n \approx 3$ alınır:

```python
from rfkit import temel as t
izin = 0 + 96 - 2 - 2 - 15          # 0 dBm TX, -96 dBm RX, iki -2 dBi anten, 15 dB pay
print(t.menzil_m(izin, 2.44e9, n=2.0))   # serbest uzay ~69 m
print(t.menzil_m(izin, 2.44e9, n=3.0))   # ofis ~17 m
```

### Gürültü, SNR ve duyarlılık

$$S_{min} = -174 + 10\log_{10}(BW) + NF + SNR_{min}\thickspace \thickspace  [dBm]$$

| Radyo | BW | NF | Gerekli SNR | Hesaplanan duyarlılık |
|---|---|---|---|---|
| BLE 1M | 1 MHz | 7 dB | 11 dB | −96 dBm |
| 802.15.4 | 2 MHz | 7 dB | ≈ 3 dB (DSSS kazancı) | −101 dBm |
| LoRa SF7 / 125 kHz | 125 kHz | 6 dB | −7,5 dB | −124,5 dBm |
| LoRa SF12 / 125 kHz | 125 kHz | 6 dB | −20 dB | −137 dBm |

### Yağmur zayıflaması

ITU-R P.838-3: $\gamma = k R^{\alpha}$ (dB/km). Yatay polarizasyonda bazı katsayılar:

| f (GHz) | 10 | 20 | 30 | 40 | 60 | 80 |
|---|---|---|---|---|---|---|
| k | 0,01217 | 0,09164 | 0,2403 | 0,4431 | 0,8606 | 1,1704 |
| α | 1,2571 | 1,0568 | 0,9485 | 0,8673 | 0,7656 | 0,7115 |

Türkiye'de planlama için %0,01 aşılma yağış şiddeti bölgeye göre kabaca 25-50 mm/sa alınır; kesin değer için ITU-R P.837 haritasına bak.

### Alıştırma

1. 2,44 GHz'de 0 dBm veren bir BLE cihazı, −8 dBi verimli bir anten ve −96 dBm duyarlılıkla, 15 dB payla serbest uzayda kaç metre gider? (İpucu: `menzil_m`)
2. 868 MHz düğümünün antenini 0,5 m'den 2 m'ye çıkarmak uzak bölgede kaç dB kazandırır? (Yanıt: $20\log(4) = 12$ dB)

---

[← Ana sayfa](../README.md) · [İçindekiler](../README.md#icindekiler) · [Frekans haritası →](02-frekans-haritasi.md)
