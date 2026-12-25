# 9. Anten temelleri

Bir anteni anlatan sayılar ve fiziğin koyduğu sınır.

[← İletim hattı ve eşleme](08-iletim-hatti-ve-esleme.md) · [İçindekiler](../README.md#icindekiler) · [Anten türleri →](10-anten-turleri.md)

**Bu bölümde**

* Bir antenin kimlik kartı: sekiz sayı
* Dipol ve monopol: her antenin atası
* Fizik sınırı: küçük anten dar bantlı ya da verimsizdir
* Kart antenin öteki yarısıdır: 868 MHz'de en iyi boy 100-130 mm
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Bir antenin kimlik kartı: sekiz sayı

| Parametre | Anlamı | Küçük IoT cihazında iyi değer | Nasıl ölçülür |
|---|---|---|---|
| Verim (η) | Giren gücün ışıyan oranı | 2,4 GHz: ≥ %50, 868 MHz: ≥ %30 | OTA odası, Wheeler kapağı |
| Kazanç (dBi) | Yönlülük × verim | 0 - 3 dBi | Kıyas anteniyle |
| S11 / bant | Eşleme kalitesi ve genişliği | ≤ −10 dB bant boyunca (küçükte −6 dB) | VNA |
| Işıma deseni | Gücün yönü | Tümyönlüye yakın, derin sıfır yok | Döner tabla |
| Polarizasyon | E alanının yönü | Cihaz konumuna uygun | İki eksende ölçüm |
| TRP | Toplam ışıyan güç | İletkende gücün −3 dB'ine yakın | OTA odası |
| TIS | Toplam alıcı duyarlılığı | İletkendeki duyarlılık + 3-5 dB | OTA odası |
| Yalıtım / ECC | Antenler arası ilişki | ≥ 15-20 dB / &lt; 0,3 | VNA S21, desen |

## Dipol ve monopol: her antenin atası

<img src="../sekiller/desen_dipol.png" alt="NEC2 ile hesaplanan dipol ve monopol ışıma desenleri" width="820">

**Rezonant dipol:** 0,471 λ, 72 Ω, 2,13 dBi (NEC2, 868 MHz, 163 mm)

**Monopol:** yarısı kadar boy, yarısı kadar direnç (36 Ω), 3 dB fazla kazanç

**1,25 λ:** en yüksek yan kazanç. Üstünde desen loblara bölünür

## Fizik sınırı: küçük anten dar bantlı ya da verimsizdir

<img src="../sekiller/chu.png" alt="Chu sınırına göre en geniş bant" width="820">

**Chu sınırı**

* Q ≥ 1/(ka)³ + 1/ka, k = 2π/λ, a = saran küre
* 868 MHz, 30 mm yarıçap: Q ≈ 8, bant ≈ %13
* Gerçek anten sınırın 2-5 katı Q'dadır

**Sonuç**

* 433 MHz'de 2 cm'lik ürün verimli olamaz
* "Küçük, geniş bantlı, verimli": ikisini seç
* Kart da küreye dahildir

## Kart antenin öteki yarısıdır: 868 MHz'de en iyi boy 100-130 mm

<img src="../sekiller/kart_boyu_868.png" alt="NEC2: toprak düzlemi boyunun bant ve empedansa etkisi" width="820">

**20 mm kart:** 49 MHz bant. **100 mm:** 288 MHz. Anten aynı, yalnız kart değişti.

**Kural:** kartın uzun kenarı ≥ λ/4 (868 MHz: 86 mm, 2,45 GHz: 31 mm). Kısaysa verim bütçesine 3-6 dB yaz.

## Derinlemesine

### Verim, yönlülük, kazanç

$$G = \eta_{ışıma}\thinspace D, \qquad G_{gerçekleşen} = (1-|\Gamma|^2)\thinspace G$$

Küçük cihazda D zaten 1,5-3 dBi arasındadır; iyi ile kötü tasarımı ayıran **verimdir**.

### Chu sınırı

$$Q_{min} = \eta\left(\frac{1}{(ka)^3}+\frac{1}{ka}\right), \qquad FBW_{VSWR\le 2} = \frac{1}{Q\sqrt2}$$

```python
from rfkit import anten as a
for ad, r_, f in (("868 MHz, 60 mm cihaz", .03, 868e6), ("433 MHz, 40 mm cihaz", .02, 433e6), ("2,45 GHz, 25 mm cihaz", .0125, 2.45e9)):
    print(ad, "Q >=", round(a.chu_q(r_, f), 1), " bant <= %", round(100 * a.chu_bw(r_, f, .7), 1))
```

İlk tasarım toplantısında bu üç satırı çalıştır. Sonuç bandın altındaysa ürün boyutu ya da frekans değişmelidir; hiçbir anten tedarikçisi bu sınırı aşamaz.

### Kart boyu deneyi

`ornekler/nec_simulasyonlar.py`, 40 mm genişliğinde bir kartın kısa kenarından çıkan 80 mm'lik teli 868 MHz'de çözer. Sonuçlar (`veri/nec_sonuclar.json`):

| Kart boyu (mm) | 20 | 40 | 60 | 80 | 100 | 120 | 150 | 200 |
|---|---|---|---|---|---|---|---|---|
| R (Ω) | 26 | 40 | 60 | 93 | 152 | 223 | 145 | 58 |
| X (Ω) | −122 | −71 | −36 | −7 | 4 | −51 | −173 | −89 |
| Eşlenebilir bant (MHz) | 49 | 78 | 118 | 181 | 288 | 536 | 197 | 78 |

Çıkarılacak ders: üreticinin değerlendirme kartındaki eşleme değerleri **senin kart boyunda geçersizdir**.

---

[← İletim hattı ve eşleme](08-iletim-hatti-ve-esleme.md) · [İçindekiler](../README.md#icindekiler) · [Anten türleri →](10-anten-turleri.md)
