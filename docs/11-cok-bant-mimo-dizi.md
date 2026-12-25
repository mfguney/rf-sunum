# 11. Çok bant, MIMO ve diziler

Tek antenle çok bant, çok antenle tek hüzme.

[← Anten türleri](10-anten-turleri.md) · [İçindekiler](../README.md#icindekiler) · [PCB ve yerleşim →](12-pcb-ve-yerlesim.md)

**Bu bölümde**

* Çok bantlı anten yapmanın altı yolu
* Çok bant yöntemini ihtiyaca göre seç
* MIMO ve çeşitleme: antenler birbirine benzememeli
* Faz dizisi: eleman sayısı kazancı, aralık loblar belirler
* Hüzmeleme mimarileri ve milimetre dalgada paket
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Çok bantlı anten yapmanın altı yolu

<img src="../sekiller/cok_bant.png" alt="Çok bantlı anten yöntemleri" width="820">

## Çok bant yöntemini ihtiyaca göre seç

| Yöntem | Bant örneği | Artı | Eksi | Ürün |
|---|---|---|---|---|
| Çok kollu IFA/monopol | 2,4 + 5 GHz | Bedava, tek besleme | Kollar birbirini etkiler | Wi-Fi modülü |
| Tuzak (LC) | 868 MHz + 2,4 GHz | Ayrık bantlar bağımsız | LC kaybı ve toleransı | Amatör HF, IoT |
| Asalak kol | GSM850 + 900 genişletme | Besleme değişmez | Yer ister | Telefon, LTE |
| Harmonik kip | f ve 3f (433 / 1300) | Ek parça yok | Frekans oranı sabit | Telsiz |
| Yarık / U-slot | GPS L1 + L5, 3,5 + 5 GHz | Yamada çift bant | Ayar zor | GNSS, erişim noktası |
| Anten güçlendirici + eşleme | 698-960 + 1710-2690 | Küçük parça, kart ışır | Uzun kart ve 5-7 parça ağ | LTE/NB-IoT cihazı |
| Açıklık/empedans ayarı | 600 MHz - 5 GHz | En küçük hacim | Anahtar kaybı, yazılım | Telefon |
| Geniş bantlı şekil | 3-10 GHz | Tek rezonansa bağlı değil | Boy en alt frekansa göre | UWB, SDR |
| Diplexer + iki anten | GNSS + hücresel | En iyi yalıtım | İki yer, ek parça | Takip cihazı |

## MIMO ve çeşitleme: antenler birbirine benzememeli

<img src="../sekiller/mimo_korelasyon.png" alt="Anten aralığına göre zarf korelasyonu" width="820">

**Üç çeşitleme**

* **Uzay:** ≥ λ/4, tercihen λ/2 aralık
* **Polarizasyon:** iki anten dik; en küçük hacim
* **Desen:** farklı yöne bakan antenler
* Hedef: ECC &lt; 0,3, yalıtım > 15 dB

**Küçük kartta yalıtım artırma**

* Antenleri karşıt köşelere, birbirine dik koy
* Toprakta λ/4 yarık ya da nötrleme hattı
* Ortak toprak akımını kesen dekuplaj ağı
* BLE tek zincirde anten anahtarıyla çeşitleme

## Faz dizisi: eleman sayısı kazancı, aralık loblar belirler

<img src="../sekiller/dizi.png" alt="Eleman sayısı ve aralığın dizi faktörüne etkisi" width="820">

**Kazanç** = eleman kazancı + 10·log N. 64 yama ≈ 6 + 18 = 24 dBi

**Faz adımı** Δφ = 2π·d·sinθ/λ. λ/2 aralıkta 30° için 90°

**Aralık** d ≤ λ/(1+|sinθ|). ±45° tarama: d ≤ 0,59 λ

## Hüzmeleme mimarileri ve milimetre dalgada paket

| Mimari | Nasıl | Artı | Eksi | Örnek |
|---|---|---|---|---|
| Analog | Tek zincir, eleman başına faz kaydırıcı | Ucuz, düşük güç | Aynı anda tek hüzme | ADAR1000, telefon FR2 modülü |
| Sayısal | Eleman başına ADC/DAC | Çok hüzme, uyarlamalı sıfır | Güç ve veri hacmi | 5G 3,5 GHz massive MIMO |
| Karma | Alt diziler analog, aralarında sayısal | Denge | Karmaşık kalibrasyon | 5G FR2 baz istasyonu |
| Anahtarlı hüzme | Butler matrisi / yönlü antenler | Basit | Sabit açılar | Wi-Fi, RFID okuyucu |
| RIS / metayüzey | Pasif, ayarlanabilir yansıtıcı | Çok düşük güç | Araştırma aşamasında | 6G denemeleri |

**AiP / AoP**

* Anten çip paketinin içinde
* Kart FR-4 olabilir
* Önünde metal ve bileşen yok

**PCB dizi**

* RO3003 5 mil, seri besleme
* Kısa hat, 25 µm işleme
* Kazanç esnek

**Dalga kılavuzu / 3B**

* Metalize plastik kılavuz
* En düşük kayıp
* Oto radarında yaygınlaşıyor

## Derinlemesine

### Dizi faktörü

$$AF(\theta) = \frac{\sin(N\psi/2)}{N\sin(\psi/2)}, \quad \psi = \frac{2\pi d}{\lambda}(\sin\theta - \sin\theta_0)$$

```python
from rfkit import anten as a
print("±45° tarama için d <=", round(a.izgara_lobu_siniri(45), 2), "λ")
print("64 elemanlı yama dizi ≈", round(6 + 10 * __import__("math").log10(64), 1), "dBi")
```

* Yan lob düzeyi düzgün beslemede −13,3 dB'dir; Taylor/Chebyshev genlik ağırlığı −25…−30 dB verir, hüzmeyi %15-30 genişletir.
* 4 bit faz kaydırıcı 22,5° adım verir; ortalama kazanç kaybı ≈ 0,06 dB'dir ama nicemleme lobları oluşur.
* Tarama kaybı yaklaşık $\cos^{1,3-1,5}\theta$ ile büyür: 60°'de ≈ 4-4,5 dB.

### Çok bantlı LTE anteni nasıl seçilir

1. Hedef ülke ve operatör bantlarını yaz. Türkiye LTE: B1, B3, B7, B8, B20, B38 yaygındır; 5G: n28, n78.
2. En düşük bandı belirle. 700-800 MHz için kart uzunluğu ≥ 100 mm olmalı.
3. Kart kısaysa ayarlı anten (açıklık anahtarı) ya da dış anten seç.
4. Eşleme için 5-7 elemanlık yer bırak; Optenni Lab ya da `skrf` ile çöz.

### MIMO'da korelasyon

Zarf korelasyonu desenlerden hesaplanır, S-parametresinden değil. S-parametresi formülü yalnız verimi yüksek (> %50) antenlerde yaklaşık doğrudur. Küçük IoT cihazında ikinci anteni MIMO için değil **çeşitleme** için ekle: BLE'de tek anahtar ve yazılımla 5-10 dB pay kazandırır.

---

[← Anten türleri](10-anten-turleri.md) · [İçindekiler](../README.md#icindekiler) · [PCB ve yerleşim →](12-pcb-ve-yerlesim.md)
