# 3. Modülasyon ve erişim

Biti havaya yazmanın yolları ve kalabalıkta birlikte yaşamak.

[← Frekans haritası](02-frekans-haritasi.md) · [İçindekiler](../README.md#icindekiler) · [Kablosuz teknolojiler →](04-kablosuz-teknolojiler.md)

**Bu bölümde**

* Daha çok bit, daha temiz sinyal ister
* Dört dalga biçimi, dört farklı çözüm
* Hata oranı eğrileri: her QAM basamağı 4-6 dB ister
* LoRa ayarı: her SF adımı 2,5 dB kazandırır, süreyi ikiye katlar
* 2,4 GHz'de birlikte yaşamak: kanal planı
* Çoklu erişim: ortamı kim, ne zaman kullanacak
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Daha çok bit, daha temiz sinyal ister

<img src="../sekiller/takimyildiz.png" alt="BPSK'dan 256-QAM'e gürültülü takımyıldızlar" width="820">

| Modülasyon | Kim kullanır | Artı | Eksi |
|---|---|---|---|
| OOK / ASK | Kumanda, NFC, UHF RFID | En ucuz verici, verimli PA | Girişime zayıf |
| GFSK / FSK | BLE, wM-Bus, Z-Wave | Sabit zarf: PA doyumda çalışır | Bit/Hz düşük |
| PSK / QAM | Wi-Fi, LTE, uydu | Yüksek bit/Hz | Doğrusal PA ve düşük faz gürültüsü ister |
| OFDM | Wi-Fi, LTE, 5G, DVB-T2 | Çokyola dayanıklı, esnek | Tepe/ortalama oranı 8-12 dB |
| CSS / DSSS / darbe | LoRa, 802.15.4, GNSS, UWB | Gürültü altında çalışır, konum verir | Hız düşer ya da bant genişler |

## Dört dalga biçimi, dört farklı çözüm

<img src="../sekiller/dalga_bicimleri.png" alt="FSK, LoRa, OFDM ve UWB dalga biçimleri" width="820">

**Neyi çözüyorlar**

* **FSK:** ucuz çip, uzun pil
* **CSS:** aynı güçle en uzun menzil; frekans kaymasına dayanıklı
* **OFDM:** geniş bantta yankıyı alt taşıyıcı başına tek katsayıya indirir
* **UWB:** kısa darbe ilk yolu yansımadan ayırır, mesafe ölçer

## Hata oranı eğrileri: her QAM basamağı 4-6 dB ister

<img src="../sekiller/ber.png" alt="Modülasyon türlerine göre bit hata oranı eğrileri" width="820">

**Shannon sınırı**

* C = B·log₂(1 + SNR)
* 20 MHz, 25 dB SNR → 166 Mbit/s üst sınır
* Eb/N0 hiçbir kodla −1,6 dB altına inemez

**Kodlama kazancı**

* Evrişimli kod (Wi-Fi, BLE Coded): 4-6 dB
* LDPC / Turbo (5G, DVB-S2): sınıra 1 dB yaklaşır
* Polar: 5G denetim kanalı
* Eğriler kodsuz durumu gösterir

## LoRa ayarı: her SF adımı 2,5 dB kazandırır, süreyi ikiye katlar

| 20 bayt mesajın havada kalma süresi (ms, 125 kHz) | ms |
|---|---|
| SF7 | 57 |
| SF8 | 103 |
| SF9 | 185 |
| SF10 | 371 |
| SF11 | 741 |
| SF12 | 1319 |

| %1 görev çevrimiyle saatte en çok mesaj | mesaj |
|---|---|
| SF7 | 636 |
| SF8 | 349 |
| SF9 | 194 |
| SF10 | 97 |
| SF11 | 48 |
| SF12 | 27 |

| SF (BW 125 kHz, CR 4/5) | SF7 | SF8 | SF9 | SF10 | SF11 | SF12 |
|---|---|---|---|---|---|---|
| Bit hızı (bit/s) | 5469 | 3125 | 1758 | 977 | 537 | 293 |
| Duyarlılık (dBm, NF 6 dB) | −124,5 | −127 | −129,5 | −132 | −134,5 | −137 |
| Gerekli SNR (dB) | −7,5 | −10 | −12,5 | −15 | −17,5 | −20 |

Kural: ağ geçidine yakın cihaz SF7'de kalsın (ADR açık). SF12 pili ve kanalı tüketir.

## 2,4 GHz'de birlikte yaşamak: kanal planı

<img src="../sekiller/kanal24.png" alt="2,4 GHz bandında Wi-Fi, BLE ve 802.15.4 kanalları" width="820">

**Zigbee/Thread:** Wi-Fi 1-6-11 arasındaki 15, 20, 25, 26 en temiz

**BLE:** ilan kanalları Wi-Fi boşluklarına yerleştirilmiştir, uyarlamalı atlama açık olsun

**Aynı kartta iki radyo:** PTA/3-wire ile zaman paylaş, antenler arası ≥ 20 dB yalıtım

## Çoklu erişim: ortamı kim, ne zaman kullanacak

| Yöntem | Fikir | Örnek | Güçlü yanı | Zayıf yanı |
|---|---|---|---|---|
| ALOHA | Hazır olunca gönder | LoRaWAN A sınıfı, Sigfox | En düşük tüketim | Yük %18'i geçince çöker |
| CSMA/CA (LBT) | Önce dinle | Wi-Fi, Zigbee | Planlama gerekmez | Gizli düğüm, belirsiz gecikme |
| TDMA / TSCH | Zaman dilimi | DECT, WirelessHART, TETRA | Kesin gecikme | Eşzamanlama enerjisi |
| FDMA | Ayrı frekans | FM yayın, telsiz | Basit | Filtre ve bant israfı |
| OFDMA | Alt taşıyıcı kümeleri | LTE, 5G, Wi-Fi 6 | Çok kullanıcıyı aynı anda taşır | Sıkı eşzamanlama |
| CDMA | Kod | GNSS, 3G | Aynı frekansı paylaşır | Yakın-uzak sorunu |
| FHSS | Kanal atlama | Bluetooth, ELRS | Girişim ve sönüme dayanır | Eşzamanlama süresi |
| SDMA / MU-MIMO | Hüzme ile ayırma | 5G, Wi-Fi 6/7 | Aynı anda aynı frekans | Çok anten, kanal bilgisi |

## Derinlemesine

### Kapasite sınırı

$$C = B\log_2(1+SNR), \qquad \left.\frac{E_b}{N_0}\right|_{min} = \ln 2 = -1{,}59\thickspace dB$$

```python
from rfkit.temel import shannon_bps
print(shannon_bps(20e6, 25) / 1e6)      # ~166 Mbit/s
print(shannon_bps(125e3, -20) / 1e3)    # ~1.8 kbit/s: LoRa SF12 (0.293) sınırın altında
```

### LoRa havada kalma süresi

Sembol süresi $T_s = 2^{SF}/BW$. Yük sembolü sayısı (Semtech AN1200.13):

$$n = 8 + \max\left(\left\lceil\frac{8PL - 4SF + 28 + 16\thinspace CRC - 20\thinspace IH}{4(SF - 2DE)}\right\rceil (CR+4),\thickspace 0\right)$$

```python
from rfkit import lora
for sf in range(7, 13):
    print(sf, round(lora.havada_kalma_s(20, sf) * 1000, 1), "ms", lora.saatte_en_cok_mesaj(20, sf), "mesaj/saat")
```

### OFDM parametreleri nasıl seçilir

* **Döngüsel önek** en uzun yankıdan uzun olmalı. Ev: 100-200 ns, açık alan: 1-5 µs.
* **Alt taşıyıcı aralığı** Doppler ve faz gürültüsünden çok büyük olmalı. Wi-Fi 6: 78,125 kHz, LTE: 15 kHz, 5G FR2: 120 kHz.
* **Tepe/ortalama oranı** PA'yı 6-10 dB geri çekmeyi gerektirir. Pilli cihazda OFDM'in pahalı olmasının ana nedeni budur.

### GFSK neden düşük güçlü radyoların dili

Sabit zarf, PA'yı doyumda (%40-50 verimle) çalıştırır; faz kayması ya da genlik hatası bilgiyi bozmaz; alıcıda basit bir ayırt edici yeter. BLE'de modülasyon indisi 0,45-0,55, bant-süre çarpımı BT = 0,5'tir.

---

[← Frekans haritası](02-frekans-haritasi.md) · [İçindekiler](../README.md#icindekiler) · [Kablosuz teknolojiler →](04-kablosuz-teknolojiler.md)
