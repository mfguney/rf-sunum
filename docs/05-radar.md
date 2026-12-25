# 5. Radar ve algılama

Mesafe, hız ve açı ölçen radyo: darbe, CW, FMCW, UWB ve görüntüleme.

[← Kablosuz teknolojiler](04-kablosuz-teknolojiler.md) · [İçindekiler](../README.md#icindekiler) · [Konumlama →](06-konumlama.md)

**Bu bölümde**

* Radar türleri: her biri farklı bir soruya yanıt verir
* FMCW: mesafe vuruş frekansında, hız faz kaymasında
* Örnek hesap: 60 GHz oda sensörü
* Menzil dördüncü kökle artar: anten kazancı güçten değerli
* Açı ayrımı sanal anten sayısıyla gelir
* Radar çipleri: menzil, entegrasyon ve güç kullanımına göre
* Radom ve kasa: radarın en ucuz arıza kaynağı
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Radar türleri: her biri farklı bir soruya yanıt verir

| Tür | Ölçtüğü | Artı | Eksi | Kullanım | Örnek çip |
|---|---|---|---|---|---|
| CW Doppler | yalnız hız | En ucuz, tek çip | Mesafe yok, duranı görmez | Kapı sensörü, hız tabancası | BGT24LTR11, HB100 |
| FSK CW | hız + tek hedef mesafesi | Dar bant yeter | Çok hedefte karışır | Trafik, spor | K-LD7, BGT24LTR22 |
| FMCW | mesafe, hız, açı | Düşük tepe güç, ucuz ADC | TX-RX sızıntısı, girişim | Otomotiv, oda, seviye | AWR2944, BGT60TR13C |
| Darbe / darbe-Doppler | uzun mesafe, hız | Yüzlerce km, tek anten | Yüksek tepe güç, kör bölge | Hava, deniz, meteoroloji | GaN PA + AD9081 |
| UWB darbe | cm mesafe, mikro hareket | Çok düşük güç | 5-10 m menzil | Solunum, varlık, gömülü nesne | Novelda X7, SR250 |
| Darbeli tutarlı (PCR) | mm hassasiyet | Pilli çalışma | Dar görüş, kısa menzil | Seviye, park, el hareketi | Acconeer A121 |
| SAR / ISAR | görüntü | Bulut ve gece etkisiz | Hareket ve ağır işlem | Uydu, İHA, güvenlik | AD9361 / RFSoC |
| Yer radarı (GPR) | toprak altı kesit | Metal olmayanı da görür | Killi, ıslak toprakta sığ | Altyapı, arkeoloji | Vivaldi/papyon + SFCW |

## FMCW: mesafe vuruş frekansında, hız faz kaymasında

<img src="../sekiller/fmcw.png" alt="FMCW cıvıltısı ve menzil-Doppler haritası" width="820">

* **Menzil ayrımı** ΔR = c/2B
* 250 MHz: 60 cm · 1 GHz: 15 cm · 4 GHz: 3,7 cm

* **En büyük hız** v = λ/4Tc
* 77 GHz, 30 µs: ±32 m/s
* **Hız ayrımı** λ/(2·N·Tc)

* **En uzak menzil** R = fs·c/2S
* fs: ADC hızı, S: eğim (Hz/s). Uzun menzil için eğim küçülür

## Örnek hesap: 60 GHz oda sensörü

| Parametre | Seçim | Sonuç |
|---|---|---|
| Bant B | 4 GHz | ΔR = 3,7 cm |
| Cıvıltı süresi | 50 µs | Eğim S = 80 MHz/µs |
| ADC hızı | 5 MS/s (I/Q) | R en çok = 9,4 m |
| Hedef 5 m |  | fb = 2,67 MHz |
| Tekrar süresi Tc | 100 µs | v en çok = ±12 m/s |
| Çerçeve | 64 cıvıltı | Δv = 0,38 m/s |
| 2 TX × 4 RX | 8 sanal anten | açı ayrımı ≈ 14° |
| Solunum | 4 mm göğüs hareketi | faz değişimi ≈ 600° |

**Solunum neden görünür**

* Faz = 4π·R/λ
* 62 GHz'de 1 mm hareket ≈ 149° faz
* Menzil hücresi seçilir, fazı 0,1-0,6 Hz'de süzülür

**Pilli ürüne indirmek**

* Çerçeveyi 1-10 Hz'e düşür, araya derin uyku koy
* IWRL6432 ve A121 bu kullanım için tasarlandı
* Önce kaba varlık, sonra ayrıntılı kip

> Hesaplar rfkit.radar ile: menzil_cozunurlugu_m, fmcw_vurus_hz, fmcw_max_menzil_m, max_hiz_ms.

## Menzil dördüncü kökle artar: anten kazancı güçten değerli

<img src="../sekiller/radar_menzil.png" alt="Radar kesit alanına göre algılama menzili" width="820">

**Radar denklemi**

* R⁴ = Pt·Gt·Gr·λ²·σ·T / ((4π)³·kT·F·L·SNR)
* Gücü 16 kat artır: menzil 2 kat
* Anten kazancına (TX+RX) 12 dB ekle: menzil 2 kat

**Varsayımlar**

* SNR 13 dB, kayıp 5 dB, NF 12-13 dB
* Tek çerçeve tutarlı toplama
* Yağmur, radom ve zemin yansıması ayrıca düşülür

## Açı ayrımı sanal anten sayısıyla gelir

<img src="../sekiller/aci_fft.png" alt="4, 8 ve 32 sanal antenle iki hedefin açı spektrumu" width="820">

**MIMO radar**

* N_TX × N_RX sanal anten
* 3 TX × 4 RX = 12 sanal, ≈ 10°
* Ardışık (TDM) sürüş hız aralığını N_TX kat daraltır
* Görüntüleme radarı: 12 × 16 = 192 sanal, ≈ 1°

**Şekilde**

* ±5°'deki iki hedefi 4 ve 8 anten tek görür
* 32 anten ayırır
* Capon / MUSIC, SNR yüksekse FFT'den ince ayırır

## Radar çipleri: menzil, entegrasyon ve güç kullanımına göre

| Çip | Bant | Kanal | Öne çıkan | Uygun iş |
|---|---|---|---|---|
| Infineon BGT24LTR11 | 24 GHz | 1 TX / 1 RX | Küçük, ucuz CW/FMCW ön uç | Hareket, hız |
| Infineon BGT60TR13C | 58-63,5 GHz | 1 / 3, paket içi anten | SPI ile ham veri, küçük paket | El hareketi, varlık |
| TI IWRL6432 | 57-64 GHz | 2 / 3 | Cortex-M4F + donanım hızlandırıcı, düşük güç | Pilli varlık, araç içi |
| TI IWR6843AOP | 60-64 GHz | 3 / 4, paket içi anten | DSP'li tek çip | İnsan sayma, robot |
| TI AWR2944 | 76-81 GHz | 4 / 4 | Otomotiv, yüksek işlem | Köşe ve ön radar |
| NXP TEF82xx + S32R, SAF85xx | 76-81 GHz | 3-4 / 4 | Tek çip ya da işlemciyle | ADAS |
| Acconeer A121 | 57-64 GHz | 1 / 1, paket içi | mm hassasiyet, µA ortalama | Seviye, park |
| Novelda X7, NXP SR250 | 6-8,5 GHz UWB | 1-2 / 1-3 | Darbe radarı, çok düşük güç | Solunum, laptop varlığı |

## Radom ve kasa: radarın en ucuz arıza kaynağı

**Kalınlık kuralı**

* t = m · λ / (2·√εr)
* ABS (εr 2,8), 60 GHz: 1,5 mm ve katları
* ABS, 77 GHz: 1,16 mm ve katları
* λ/4 kalınlık en kötü yansımadır

**Boşluk**

* Anten-radom arası ≥ λ, tercihen λ/2 katları
* 60 GHz'de 2,5 mm adımlar
* Eğik radom (5-10°) doğrudan yansımayı kırar

**Malzeme**

* İyi: ABS, PC, PTFE, PP
* Kötü: karbon dolgulu siyah plastik, metalik boya
* Su filmi 77 GHz'de 3-10 dB

| Malzeme | εr (≈ 60-77 GHz) | tanδ | 60 GHz'de λ/2 kalınlık | 77 GHz'de λ/2 kalınlık |
|---|---|---|---|---|
| PTFE | 2,1 | 0,0003 | 1,72 mm | 1,34 mm |
| PP | 2,2 | 0,001 | 1,68 mm | 1,31 mm |
| ABS | 2,8 | 0,010 | 1,49 mm | 1,16 mm |
| PC | 2,8 | 0,008 | 1,49 mm | 1,16 mm |
| Cam | 6-7 | 0,01-0,02 | ≈ 0,98 mm | ≈ 0,76 mm |

## Derinlemesine

### Radar denklemi

$$R_{max} = \left[\frac{P_t G_t G_r \lambda^2 \sigma\thinspace  T_{coh}}{(4\pi)^3\thinspace  kT_0\thinspace  F\thinspace  L\thinspace  SNR_{min}}\right]^{1/4}$$

FMCW'de tutarlı toplama süresi $T_{coh}$ bir çerçevedeki etkin cıvıltı süresidir; tepe gücün yerini **enerji** alır.

```python
from rfkit import radar as r
# 77 GHz orta menzil: 12 dBm, 12 dBi antenler, 256 cıvıltı x 25 µs
R = r.radar_menzil_m(12, 12, 12, 77e9, rcs_m2=1, snr_min_db=13, t_coh_s=256*25e-6, nf_db=13, kayip_db=5)
print(round(R), "m (insan, 1 m²)")
```

### FMCW tasarım sırası

1. Menzil ayrımı → bant: $\Delta R = c/2B$
2. En büyük hız → cıvıltı tekrar süresi: $v_{max} = \lambda/4T_c$
3. En uzak menzil ve ADC hızı → eğim: $S \le f_s c / 2R_{max}$
4. Hız ayrımı → çerçeve süresi: $\Delta v = \lambda / 2T_f$
5. Açı ayrımı → sanal anten sayısı: $\Delta\theta \approx \lambda/(N d)$

```python
from rfkit import radar as r
S = 4e9 / 50e-6                               # 80 MHz/µs
print(r.menzil_cozunurlugu_m(4e9) * 100, "cm")
print(r.fmcw_vurus_hz(5, S) / 1e6, "MHz")
print(r.fmcw_max_menzil_m(5e6, S), "m")
print(r.max_hiz_ms(62e9, 100e-6), "m/s")
```

### İşlem zinciri

ham ADC → pencere → menzil FFT → (MIMO faz düzeltme) → Doppler FFT → CFAR eşikleme → açı FFT/Capon → kümeleme (DBSCAN) → izleme (Kalman).

Solunum ölçümünde Doppler FFT yerine seçilen menzil hücresinin **fazı** açılır (unwrap) ve 0,1-0,6 Hz'de süzülür. Kalp atışı 0,2-0,5 mm'lik hareketle 0,8-2 Hz'dedir ve solunum harmoniklerinden ayrılması gerekir.

### Radom hesabı

$$t = \frac{m\lambda_0}{2\sqrt{\varepsilon_r}}$$

```python
from rfkit.temel import dalga_boyu
for f in (60e9, 77e9):
    print(f / 1e9, "GHz ABS:", round(dalga_boyu(f, 2.8) / 2 * 1000, 2), "mm")
```

---

[← Kablosuz teknolojiler](04-kablosuz-teknolojiler.md) · [İçindekiler](../README.md#icindekiler) · [Konumlama →](06-konumlama.md)
