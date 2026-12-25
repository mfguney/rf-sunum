# 6. Konumlama

Güçten, süreden, fazdan ve açıdan yer bulmak.

[← Radar ve algılama](05-radar.md) · [İçindekiler](../README.md#icindekiler) · [RF donanımı →](07-rf-donanimi.md)

**Bu bölümde**

* Dört ilke: güç, süre, fark ve açı
* GNSS'te metreden santimetreye
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Dört ilke: güç, süre, fark ve açı

<img src="../sekiller/konum_yontem.png" alt="RSSI, ToF, TDoA ve AoA geometrileri" width="820">

| Yöntem | Doğruluk | Altyapı | Teknoloji |
|---|---|---|---|
| RSSI | 2-10 m, ortama bağlı | yok ya da beacon | BLE, Wi-Fi, LoRa (yalnız kaba) |
| ToF / faz | UWB 5-10 cm; BLE CS 0,3-0,5 m; Wi-Fi RTT 1-2 m | tek çapa mesafe, üç çapa konum | UWB, Channel Sounding, 802.11mc/az |
| TDoA | 10-30 cm (UWB), 20-200 m (LoRa) | eşzamanlı çapalar | RTLS, LoRaWAN, hücresel OTDOA |
| AoA / AoD | 2-5° → 5 m'de 20-45 cm | anten dizili çapa | BLE 5.1, UWB PDoA, 5G |

## GNSS'te metreden santimetreye

| Kip | Doğruluk | Gereken | Örnek modül | Kullanım |
|---|---|---|---|---|
| Tek bant kod | 1,5-3 m | Yama anten | MAX-M10S, L76K | Takip, saat |
| Çift bant L1+L5 | 0,5-1,5 m | Çift bant anten | LC29H, NEO-F10N | Şehir içi araç |
| SBAS (EGNOS) | ≈ 1 m | Uydu düzeltmesi, ücretsiz | çoğu modül | Tarım, denizcilik |
| PPP / Galileo HAS | 10-20 cm (dakikalar) | Hassas yörünge verisi | ZED-X20P, mosaic-X5 | Kırsal, deniz |
| RTK | 1-2 cm | Baz ≤ 20-30 km ya da TUSAGA-Aktif | ZED-F9P, UM980 | Haritacılık, İHA, çim biçme |
| PPK | 1-2 cm, sonradan | Ham veri kaydı | ZED-F9P | İHA haritalama |

**Anten belirler**

* 25×25 mm seramik yama ≥ 50×50 mm toprak ister
* RTK için faz merkezi kararlı helikal ya da çift bant yama

**Aldatma ve karıştırma**

* −128 dBm'lik sinyal 10 mW'lık karıştırıcıyla kilometrelerce kapanır
* Çoklu bant, OSNMA ve atalet sensörüyle doğrula

## Derinlemesine

### Uçuş süresi ve saat hatası

Tek yanlı gidiş-dönüşte (SS-TWR) kristal farkı $e$ (ppm) ve yanıt gecikmesi $T_r$ ile hata $\approx c\thinspace e\thinspace T_r/2$ olur:

```python
c = 299792458
print(c * 20e-6 * 300e-6 / 2, "m (20 ppm, 300 µs yanıt)")   # ~0.9 m
```

Çift yanlı ölçüm (DS-TWR) ya da taşıyıcı frekans kayması (CFO) düzeltmesi bu hatayı santimetrenin altına indirir.

### Faz farkından açı

$$\Delta\varphi = \frac{2\pi d \sin\theta}{\lambda}$$

$d > \lambda/2$ ise birden çok açı aynı fazı verir. Kanal 9'da (7987,2 MHz) $\lambda/2 = 18{,}8$ mm'dir. Açı hatası $\theta = \pm60°$ dışında hızla büyür; 360° kapsama için üç anten ya da iki yönlü dizi gerekir.

### Channel Sounding

Tonlar 1 MHz aralıklı olduğundan mesafe belirsizliği $c/(2\cdot1\thinspace MHz) = 150$ m, ham ayrım $c/(2\cdot 75\thinspace MHz) = 2$ m'dir. Alt metre doğruluğu ilk yol kestirimi (IFFT + süper çözünürlük) ve anten yolu çeşitlemesi sağlar.

### GNSS alıcı kartı

* Yama anteni kartın **ortasına**, en az 50×50 mm kesintisiz toprak üstüne koy. Küçük toprakta rezonans yukarı kayar; üreticiden kart boyuna göre ayarlı sürüm iste.
* Sıra: anten → (ESD) → SAW → LNA → SAW → alıcı. Hücresel modem varsa ilk SAW zorunludur.
* TTFF'i ölç: açık alanda soğuk açılış > 45 s ise C/N₀ değerlerine bak. En iyi 4 uydu < 38 dB-Hz ise anten ya da girişim sorunu vardır.

---

[← Radar ve algılama](05-radar.md) · [İçindekiler](../README.md#icindekiler) · [RF donanımı →](07-rf-donanimi.md)
