# 17. Örnek projeler

Gereksinimden antene, uçtan uca beş tasarım.

[← Çip kataloğu](16-cip-katalogu.md) · [İçindekiler](../README.md#icindekiler) · [Sorun giderme ve başvuru →](18-sorun-giderme.md)

**Bu bölümde**

* Proje 1: tarla toprak nemi sensörü (LoRaWAN)
* Proje 2: BLE ve NFC'li giyilebilir
* Proje 3: konteyner takip cihazı
* Proje 4: temassız kapı kilidi (UWB + BLE + NFC)
* Proje 5: yatak odası solunum sensörü (60 GHz)
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Proje 1: tarla toprak nemi sensörü (LoRaWAN)

**İhtiyaç**

* 3 km'ye saatte bir 12 bayt
* 2×AA pil, 5+ yıl
* Yerden 50 cm, nemli ortam

**Hesap**

* Kırılma: 4π·6·0,5/0,345 = 109 m
* PL(3 km) = 40·log 3000 − 20·log(3) = 129,5 dB
* RX = 14 + 0 + 3 − 129,5 = −112,5 dBm
* **SF10'da pay: 19,5 dB**

| Karar | Seçim | Neden |
|---|---|---|
| Radyo | STM32WLE5 ya da SX1262 | Tek çip, +14 dBm kipi verimli |
| Bant | 868,1-868,5 MHz, ADR | %1 görev çevrimi rahat |
| Anten | λ/4 kamçı 82 mm, direk üstünde | Yağmurda en az kayan seçenek |
| Kart | 2 katman, 100 mm toprak | Kart λ/4'ten uzun |
| Ağ geçidi | SX1303, 6 m direk, 3 dBi | Kırılma mesafesini uzatır |

**En büyük risk**

Ürün büyüyünce yaprak kaybı 10-15 dB ekler. Anteni bitkinin en yüksek boyunun üstüne çıkar.

## Proje 2: BLE ve NFC'li giyilebilir

**İhtiyaç**

* Telefonla eşzamanlama, tap-to-pair
* 100 mAh, 7+ gün
* 26×40 mm, bilekte

**Hesap**

* Telefon 0 dBm, −96 dBm duyarlılık
* Doku + çapraz gövde: 35 dB, antenler −4 dB
* 10 m FSPL: 60 dB
* **Pay ≈ −3 dB: +4 dBm ve Coded PHY düşün**

| Karar | Seçim | Neden |
|---|---|---|
| Radyo | nRF54L15 (NFC-A etiketli) | Tek çiple BLE + NFC |
| BLE anteni | Üst kenarda IFA/FPC, deriden ≥ 5 mm | 2 mm'de verim %18 |
| NFC | Ekran çevresinde 4 tur FPC + ferrit | Pil metalini yalıtır |
| Eşleme | Bilekte takılıyken ayar | Doku rezonansı ≈ 175 MHz aşağı çeker |
| Güç | Bağlantı aralığı 100-400 ms | Ortalama ≤ 50 µA |

**En büyük risk**

Beden üstünde ayarlanmamış anten. Masada −25 dB S11 görünen kart bilekte verimini beşte bire indirebilir.

## Proje 3: konteyner takip cihazı

**İhtiyaç**

* Dünya geneli, günde 4 konum
* 3 yıl pil, metal yüzeyde
* Hücresel + GNSS + BLE

**Hesap**

* B13 2. harmoniği GPS L1'e yakın: ≥ 30 dB yalıtım
* LTE-M TX 23 dBm, tepe 400 mA
* Konum + gönderim ≈ 5-10 J
* **10 J × 4/gün: 2 A·h ≈ 1,5 yıl; 3 yıl için ≥ 5 A·h seç**

| Karar | Seçim | Neden |
|---|---|---|
| Modem | nRF9151 (LTE-M/NB-IoT, NTN) | Tek SiP'te GNSS de var |
| Hücresel anten | 120 mm kart + anten güçlendirici | 698-960 MHz için uzun toprak |
| GNSS | 18×18 mm yama + SAW + LNA | Göğe bakan yüz |
| BLE | nRF54L15 + çip anten | Kapı ve sıcaklık etiketleri |
| Montaj | Metalden 10 mm plastik ayak | Işıma verimini korur |

**En büyük risk**

Metal yüzey ve üst üste yığılmış konteyner. Gökyüzü yoksa hücre konumuna düş, veriyi sakla.

## Proje 4: temassız kapı kilidi (UWB + BLE + NFC)

**İhtiyaç**

* Telefon cepteyken açılır
* Röle saldırısına dayanıklı
* 4×AA, 1 yıl, metal kapı

**Hesap**

* UWB 10 m, 6,49 GHz: FSPL 69 dB
* TX −14,3 dBm → RX −83 dBm
* Duyarlılık −98 dBm: pay 15 dB
* **Beden arkası +20 dB kayıp: pencereyi 3 m'ye ayarla**

| Karar | Seçim | Neden |
|---|---|---|
| Keşif | BLE (nRF54L15) | Sürekli düşük güç dinleme |
| Mesafe | UWB QM35825 ya da SR150 | ±10 cm ve STS |
| Yedek | NFC ST25R3916B | Telefon pili bitince |
| UWB anteni | Plastik ön yüzde 2 yama, kanal 9 | İç / dış ayrımı için açı |
| NFC bobini | 30×30 mm + ferrit | Metal kapı yüzeyi |

**En büyük risk**

İçerideki kişiye kapının açılması. Açı ve ivme bilgisini birleştir, yalnız mesafeye güvenme.

## Proje 5: yatak odası solunum sensörü (60 GHz)

**İhtiyaç**

* 3 m'den solunum, kamera yok
* Tavan ya da başucu
* USB beslemeli, Wi-Fi'li

**Hesap**

* B = 4 GHz: ΔR = 3,7 cm
* 4 mm hareket: ≈ 600° faz
* e.i.r.p. ≤ 20 dBm (57-64 GHz)
* **10 Hz çerçeve, 30 s pencere: ±1 soluk/dk**

| Karar | Seçim | Neden |
|---|---|---|
| Radar | BGT60TR13C ya da IWRL6432 | Paket içi anten, geniş bant |
| İşlemci / ağ | ESP32-C6 ya da C5 | Wi-Fi 6 + BLE kurulum |
| Radom | 1,5 mm ABS, 2,5 mm boşluk | λ/2 kalınlık, yansıma en az |
| Kart | FR-4 4 katman, radar ayrı köşede | Anten pakette, laminat gerekmez |
| Yazılım | Menzil FFT → faz → 0,1-0,6 Hz | Hareketliyken ölçümü askıya al |

**En büyük risk**

Vantilatör ve perde. Sağlık iddiası ürünü tıbbi cihaz yapar, pazarlama dilini baştan belirle.

## Derinlemesine

Her projenin hesabını kendin yinelemek için:

```python
import math
from rfkit import temel as t, lora, radar
# Proje 1: tarla sensörü, iki ışınlı model
lam = t.dalga_boyu(868e6)
print("kırılma", round(t.kirilma_mesafesi(6, .5, 868e6)), "m")
pl = t.iki_isin_kaybi_db(3000, 6, .5)
rx = 14 + 0 + 3 - pl
print("RX", round(rx, 1), "dBm, SF10 payı", round(rx - lora.duyarlilik(10), 1), "dB")
# Proje 4: UWB kilit
ptx = -41.3 + 10 * math.log10(499.2)
print("UWB RX @10 m", round(ptx - t.fspl_db(10, 6.4896e9), 1), "dBm")
# Proje 5: solunum
print("4 mm hareketin fazı", round(4 * math.pi * .004 / t.dalga_boyu(62e9) * 180 / math.pi), "derece")
```

### Proje dosyası şablonu

1. Gereksinim: mesafe, veri, pil, boyut, ortam, pazar, adet, maliyet.
2. Bant ve teknoloji kararı + reddedilen seçenekler.
3. Link bütçesi (en kötü durum) ve pil hesabı.
4. Kart boyu, anten yeri, kasa malzemesi: mekanik ekiple **birinci haftada** anlaş.
5. Şema: referans tasarım + π ağı + u.FL + test noktaları.
6. Ön benzetim → prototip → VNA → OTA → EMC ön test → sertifika.
7. Üretim testi ve altın örnek.

---

[← Çip kataloğu](16-cip-katalogu.md) · [İçindekiler](../README.md#icindekiler) · [Sorun giderme ve başvuru →](18-sorun-giderme.md)
