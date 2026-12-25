# RF ve Anten Külliyatı

3 Hz'ten 10 THz'e: frekans bantları, kablosuz teknolojiler, link bütçesi, iletim hattı ve eşleme, anten türleri, PCB yerleşimi, radar, ölçüm, mevzuat, çipler ve tasarım programları. Türkçe, sıfırdan ileri düzeye. Çalıştırılabilir hesap kodu ve gerçek simülasyon sonuçlarıyla.

*Sürüm: Aralık 2026 · 184 konu · 40 teknoloji · 21 bant · 28 anten türü*

**Sunum:** [RF-Kulliyati.pptx](RF-Kulliyati.pptx) (203 slayt, indirip PowerPoint ile aç)

<img src="sekiller/spektrum_yakin.png" alt="300 MHz - 100 GHz kullanım haritası" width="900">

## Tek sayfada seçim

| İhtiyaç | İlk aday | Bant | Neden | Olmuyorsa |
|---|---|---|---|---|
| Telefona bağlanan pilli cihaz | Bluetooth LE | 2,4 GHz | Her telefonda var, ort. 5-50 µA | NFC, Wi-Fi |
| Kilometrelerce, az veri, kendi ağın | LoRaWAN | 868 MHz | −137 dBm duyarlılık, abonelik yok | mioty, Wi-SUN |
| Ülke geneli, ağ kurmadan | LTE-M / NB-IoT / Cat-1 bis | 700-2100 MHz | Operatör kapsaması | NTN uydu |
| Video, büyük dosya, bulut | Wi-Fi 6/7 | 5-6 GHz | Yüksek hız, hazır altyapı | 5G, HaLow |
| Santimetre konum, güvenli anahtar | UWB | 6,5 / 8 GHz | ±5-10 cm, röleye dayanıklı | BLE Channel Sounding |
| Pilsiz etiket, toplu sayım | UHF RFID | 865-868 MHz | Saniyede yüzlerce etiket | NFC, LF RFID |
| Kamerasız varlık ve hareket | 60 GHz FMCW radar | 57-64 GHz | Solunumu bile algılar | 24 GHz radar, PIR |
| Akıllı ev, pilli sensör | Thread + Matter | 2,4 GHz | IP tabanlı örgü, ortak dil | Zigbee, Z-Wave |
| Açık havada mutlak konum | Çift bant GNSS | L1 + L5 | Küresel, ücretsiz | UWB + ağ geçidi |

<a id="icindekiler"></a>

## İçindekiler

| # | Bölüm | Konu |
|---|---|---|
| 1 | [Temeller](docs/01-temeller.md) | Dalga, desibel, yol kaybı, gürültü ve link bütçesi. Geri kalan her şey bu sayfalara dayanır. |
| 2 | [Frekans haritası](docs/02-frekans-haritasi.md) | En düşükten en yükseğe 21 bant: nerede kullanılır, neden seçilir, hangi anten ve çip gider. |
| 3 | [Modülasyon ve erişim](docs/03-modulasyon-ve-erisim.md) | Biti havaya yazmanın yolları ve kalabalıkta birlikte yaşamak. |
| 4 | [Kablosuz teknolojiler](docs/04-kablosuz-teknolojiler.md) | 40 teknoloji: nasıl çalışır, artısı eksisi, ne zaman seçilir, hangi çiple yapılır. |
| 5 | [Radar ve algılama](docs/05-radar.md) | Mesafe, hız ve açı ölçen radyo: darbe, CW, FMCW, UWB ve görüntüleme. |
| 6 | [Konumlama](docs/06-konumlama.md) | Güçten, süreden, fazdan ve açıdan yer bulmak. |
| 7 | [RF donanımı](docs/07-rf-donanimi.md) | Alıcı mimarisi, ön uç zinciri, gürültü ve doğrusallık. |
| 8 | [İletim hattı ve eşleme](docs/08-iletim-hatti-ve-esleme.md) | 50 ohm'u kartta korumak, anteni 50 ohm'a getirmek. |
| 9 | [Anten temelleri](docs/09-anten-temelleri.md) | Bir anteni anlatan sayılar ve fiziğin koyduğu sınır. |
| 10 | [Anten türleri](docs/10-anten-turleri.md) | 28 anten: boyutu, kazancı, bandı, nerede ve neden. |
| 11 | [Çok bant, MIMO ve diziler](docs/11-cok-bant-mimo-dizi.md) | Tek antenle çok bant, çok antenle tek hüzme. |
| 12 | [PCB ve yerleşim](docs/12-pcb-ve-yerlesim.md) | Anten nereye, hat nasıl, toprak nerede. Sahadaki sorunların çoğu bu bölümde doğar. |
| 13 | [Tasarım programları](docs/13-tasarim-programlari.md) | Kapalı formülden tam dalga çözücüye: hangi iş hangi araçla. |
| 14 | [Ölçüm ve ayar](docs/14-olcum-ve-ayar.md) | VNA, spektrum analizörü ve OTA: sayıya dönmeyen tasarım bitmemiştir. |
| 15 | [Mevzuat, EMC ve güvenlik](docs/15-mevzuat-emc-guvenlik.md) | Ürünü satabilmek: güç sınırları, sertifika, SAR ve siber güvenlik. |
| 16 | [Çip kataloğu](docs/16-cip-katalogu.md) | SoC, modem, alıcı-verici ve ön uç: seçim ölçütleriyle. |
| 17 | [Örnek projeler](docs/17-ornek-projeler.md) | Gereksinimden antene, uçtan uca beş tasarım. |
| 18 | [Sorun giderme ve başvuru](docs/18-sorun-giderme.md) | Menzil düşükse nereden başlanır, tasarımdan önce ne denetlenir. |
| 19 | [Kaynaklar](docs/19-kaynaklar.md) | Kontrol edilen sayfalar, uygulama notları, kitaplar |

## Öğrenme yolu

```mermaid
flowchart LR
  T[1 Temeller] --> F[2 Frekans haritası] --> K[4 Teknolojiler] --> P[12 PCB kuralları]
  P --> H[8 Hat ve eşleme] --> A[9-10 Antenler] --> O[14 Ölçüm] --> J[17 Projeler]
  A --> D[11 Çok bant ve dizi] --> R[5 Radar]
  A --> S[13 Simülasyon] --> O
```

* **Yeni başlayan:** 1 → 2 → 4 → 12'nin ilk dört konusu
* **Kart tasarımcısı:** 1 → 8 → 10 → 12 → 14
* **İleri:** 11 → 5 → 13 → 15

## Hızlı başlangıç

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest testler                                # formül ve belge kodu testleri
```

```python
from rfkit import temel, hat, esleme, anten, lora, radar

temel.fspl_db(1000, 868e6)              # 91.2 dB
hat.mikroserit_genislik(50, 0.21, 4.2)  # mm, 4 katmanlı kart
esleme.l_agi(18 - 35j, 2.45e9)          # iki elemanlı bütün çözümler
anten.yama(2.45e9, 4.3, 1.6e-3)         # W, L, besleme girintisi [m]
lora.havada_kalma_s(20, 10)             # s
radar.menzil_cozunurlugu_m(4e9)         # 0.037 m
```

`rfkit` yalnız standart Python kitaplığını kullanır; numpy, scipy ve PyNEC simülasyon ve şekiller içindir.

## Depo yapısı

| Klasör | İçerik |
|---|---|
| `docs/` | 18 bölüm + kaynaklar |
| `rfkit/` | Hesap kütüphanesi: `temel`, `hat`, `esleme`, `anten`, `radar`, `lora` |
| `ornekler/` | NEC2 tel anten, FDTD PCB anten, 2B sonlu fark hat çözücü, şekil üreticileri |
| `veri/` | Bant, teknoloji, anten, program tabloları (CSV, Excel'de açılır) ve simülasyon sonuçları |
| `sekiller/` | Bütün grafik ve çizimler |
| `testler/` | Referans değer testleri; `docs/` içindeki Python örnekleri de çalıştırılır |

## Sayıların kaynağı ve sınırları

* Eğriler hesaplanmıştır: formüller `rfkit`, tel antenler NEC2, PCB antenler `ornekler/fdtd.c`.
* Doğrulama: yama formülü Balanis Örnek 14.1/14.2, LoRa süresi Semtech formülü, hat empedansı bağımsız sonlu fark çözümü.
* FDTD modeli kayıpsız bakır ve 1. derece Mur sınırı kullanır; verimde ±5 puan, kazançta ±0,5 dB belirsizlik bekle.
* Duvar kaybı, menzil, akım gibi "tipik" değerler ortama ve çipe göre değişir. Çip değerleri veri sayfasından, mevzuat BTK/ETSI metninden teyit edilmelidir.

## Katkı

Hata ya da eski bilgi görürsen kaynak bağlantısıyla *issue* aç. Yeni formül eklerken `testler/` içine referans değerli bir test koy.
