# 7. RF donanımı

Alıcı mimarisi, ön uç zinciri, gürültü ve doğrusallık.

[← Konumlama](06-konumlama.md) · [İçindekiler](../README.md#icindekiler) · [İletim hattı ve eşleme →](08-iletim-hatti-ve-esleme.md)

**Bu bölümde**

* Üç alıcı mimarisi, üç ödünleşme
* Ön uç zinciri: antenden çipe her parçanın görevi
* Kaskad gürültü: LNA'yı antene, kaybı arkaya koy
* Doğrusallık: güçlü komşu, zayıf sinyali nasıl boğar
* Osilatör: frekans hatası menzile, faz gürültüsü komşu kanala mal olur
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Üç alıcı mimarisi, üç ödünleşme

<img src="../sekiller/alici_mimari.png" alt="Süperheterodin, doğrudan dönüşüm ve düşük IF blok şemaları" width="820">

## Ön uç zinciri: antenden çipe her parçanın görevi

<img src="../sekiller/rf_onuc.png" alt="Anten, ESD, eşleme, filtre, anahtar, LNA ve PA zinciri" width="820">

**Ne zaman dış LNA/PA:** çip −96 dBm / +8 dBm yetmiyorsa. nRF21540 gibi ön uç modülü iki yönü de ekler.

**Ne zaman SAW/BAW:** aynı üründe hücresel, Wi-Fi ve BLE varsa ya da baz istasyonu yakınında alıcı körleşiyorsa.

## Kaskad gürültü: LNA'yı antene, kaybı arkaya koy

| Toplam gürültü sayısı (dB) | NF |
|---|---|
| LNA → kablo → alıcı | 1.9 |
| Kablo → LNA → alıcı | 3.5 |

**Friis formülü**

* F = F₁ + (F₂−1)/G₁ + (F₃−1)/(G₁·G₂) + ...
* Örnek: LNA 15 dB / 1 dB, kablo 2 dB, alıcı NF 8 dB
* Aynı parçalar, farklı sıra: 1,6 dB fark

**Alıcıda**

* İlk katın NF'si ve kazancı belirler
* Aşırı kazanç doğrusallığı bozar
* 15-20 dB LNA çoğu zaman yeter

**GNSS örneği**

* Pasif anten + 5 m RG174 ≈ 6 dB kayıp: soğuk açılış uzar
* Aktif anten (28 dB LNA) kaybı görünmez kılar

**Kablo kaybı, 868 MHz / 2,4 GHz (dB/m)**

* RG174: 1,0 / 1,9
* RG58: 0,5 / 1,0
* LMR-200: 0,33 / 0,55
* LMR-400: 0,13 / 0,22
* Ø 1,13 mm (u.FL): 2,0 / 3,5

## Doğrusallık: güçlü komşu, zayıf sinyali nasıl boğar

<img src="../sekiller/ip3.png" alt="Temel işaret, üçüncü derece ara modülasyon ve sıkışma noktası" width="820">

**Kavramlar**

* **P1dB:** kazancın 1 dB düştüğü nokta, ≈ IIP3 − 9,6 dB
* **IM3 ürünü:** 2f₁−f₂ banda düşer, 3 kat hızla büyür
* **ACLR / EVM:** verici doğrusallığının ölçüsü

**Tasarımda**

* OFDM PA'yı P1dB'den 6-10 dB geride çalıştır
* FSK/LoRa PA'sı doyumda çalışabilir, verimi yüksektir
* Bant filtresi güçlü komşuyu LNA'dan önce keser

## Osilatör: frekans hatası menzile, faz gürültüsü komşu kanala mal olur

| Radyo | Tolerans | Anlamı |
|---|---|---|
| BLE | ±50 ppm | ±122 kHz |
| 802.15.4 | ±40 ppm | ±98 kHz |
| Wi-Fi | ±20 ppm | ±49 kHz @ 2,45 |
| LoRa BW 125k | ±20-30 ppm | BW'nin %25'ine dek |
| LoRa BW 41k / LR-FHSS | TCXO ≤ ±2,5 ppm | ±2,2 kHz @ 868 |
| UWB | ±20 ppm | SS-TWR hatası ∝ ppm |
| GNSS | TCXO ±0,5 ppm | hızlı ilk konum |
| LTE / NB-IoT | ±0,1 ppm (ağa kilitli) | modülün içinde |

**Kristal yükü**

* CL = C₁·C₂/(C₁+C₂) + C_kart
* 8 pF kristal, 2 pF kart: C₁ = C₂ = 12 pF
* Çipin iç kondansatörü varsa dışarıya koyma

**Yerleşim**

* Çipe 2-3 mm, altı toprak, yanında hat yok
* Harmoniği banda düşen kristali baştan ele: 24 MHz × 36 = 864
* RF çıkışından ve bobinden uzak

## Derinlemesine

### Kaskad hesabı

$$F = F_1 + \frac{F_2-1}{G_1} + \frac{F_3-1}{G_1G_2}+\dots \qquad \frac{1}{IIP3} = \frac{1}{IIP3_1} + \frac{G_1}{IIP3_2} + \frac{G_1G_2}{IIP3_3}+\dots$$

```python
from rfkit import temel as t
lna_once   = [(15, 1.0), (-2, 2.0), (10, 8.0)]     # (kazanç dB, NF dB)
kablo_once = [(-2, 2.0), (15, 1.0), (10, 8.0)]
print(round(t.nf_kaskad_db(lna_once), 2), round(t.nf_kaskad_db(kablo_once), 2))   # 1.89  3.54
print(round(t.iip3_kaskad_dbm([(15, 5), (-2, 60), (10, -5)]), 1), "dBm toplam IIP3")
```

Gürültü ilk katı, doğrusallık son katı sever. LNA kazancını gereğinden fazla seçmek ikinci satırı kötüleştirir.

### Girişim denetim listesi

| Olay | Ne olur | Önlem |
|---|---|---|
| Hayal frekansı | $f_{LO} \pm f_{IF}$ öteki yanı içeri girer | hayal filtresi, I/Q mikser |
| Karşılıklı karışma | güçlü komşu × LO faz gürültüsü | düşük faz gürültülü PLL |
| Körleşme (blocking) | LNA sıkışır, kazanç düşer | ön filtre, AGC |
| Üçüncü derece ara modülasyon | $2f_1 - f_2$ kanala düşer | yüksek IIP3, zayıflatıcı |
| Kristal harmoniği | sabit frekansta sağır kanal | kristali değiştir (32 yerine 40 MHz gibi) |

### PA verimi ve pil

LoRa SX1262 +22 dBm'de ≈ 118 mA, +14 dBm'de (uygun PA ayarı ve eşlemeyle) ≈ 45 mA çeker. 8 dB'lik düşüş akımı 2,6 kat azaltır, menzili serbest uzayda 2,5 kat, yere yakın bölgede 1,6 kat kısaltır. AB'de sınır zaten 14 dBm e.r.p. olduğundan yüksek güç ayarı ancak kötü anteni telafi etmek için kullanılabilir; bunun yerine anteni düzelt.

---

[← Konumlama](06-konumlama.md) · [İçindekiler](../README.md#icindekiler) · [İletim hattı ve eşleme →](08-iletim-hatti-ve-esleme.md)
