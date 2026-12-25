# 12. PCB ve yerleşim

Anten nereye, hat nasıl, toprak nerede. Sahadaki sorunların çoğu bu bölümde doğar.

[← Çok bant, MIMO ve diziler](11-cok-bant-mimo-dizi.md) · [İçindekiler](../README.md#icindekiler) · [Tasarım programları →](13-tasarim-programlari.md)

**Bu bölümde**

* Anten yeri önce seçilir, kart onun etrafına kurulur
* Aynı IFA, farklı çevre: toprak bakırı verimi %1'e indirir
* Kart boyu ve yükseklik: iki milimetre, iki kat bant
* Hazır modülü kartın neresine koymalı
* RF hattı: kısa, düz, çevresi dikişli
* Dört katman RF kartın en ucuz sigortasıdır
* Dönüş akımı: yarık toprak istenmeyen anten yapar
* Blok yerleşimi: gürültüyü uzağa, RF'i kenara
* Tek kartta dört radyo: uzaklık, diklik ve filtre
* NFC bobini: metal altında ferrit, içinde bakır yok
* UWB ve radar kartı: simetri, eşit hat, temiz ön yüz
* Ürünün neresine: telefon, saat, sayaç, direk, araç, drone
* Uygulamaya göre yerleşim ve anten tercihi
* Kasa, ekran ve üretim: prototipten seriye geçerken kayanlar
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Anten yeri önce seçilir, kart onun etrafına kurulur

<img src="../sekiller/yer_iyi_kotu.png" alt="Doğru ve yanlış anten yerleşimleri" width="820">

* **Yer:** kartın kısa kenarı ya da köşesi. Kol, kartın dışına bakar.
* **Boş alan:** bütün katmanlarda bakırsız, bileşensiz.

* **Sıra:** anten → eşleme → filtre → RF çip → sayısal → güç.
* **Yön:** montaj sırasında metale ve ele en uzak kenar.

## Aynı IFA, farklı çevre: toprak bakırı verimi %1'e indirir

<img src="../sekiller/ifa_cevre.png" alt="Çevre koşullarına göre IFA'nın toplam verimi" width="820">

**Ne söylüyor**

* Anten altındaki bakır anteni yok eder
* Pil 2 mm'de %64, 10 mm'de %83
* Plastik kapak rezonansı 95 MHz aşağı çeker: ayarı kasayla yap
* Bedende 2 mm'de S11 −15 dB ile "iyi" görünür, verim %18'dir

**S11 tek başına yanıltır:** kayıplı ortam da yansımayı azaltır. Karar ölçütü toplam verim ya da TRP'dir.

> FDTD: 26x40 mm FR-4 kart, 2,45 GHz IFA. Metal kutu 0,4-1 mm kalınlıkta, anten şeridini ve kartın 10 mm'sini kaplar. Doku: εr 39,2, σ 1,8 S/m. Belirsizlik ±0,5 dB düzeyinde.

## Kart boyu ve yükseklik: iki milimetre, iki kat bant

<img src="../sekiller/ifa_kart_yukseklik.png" alt="Kart boyu ve anten yüksekliğinin verim ve banda etkisi" width="820">

**2,45 GHz:** 20 mm kartta toplam verim %35, 40-50 mm'de ≈ %90. Daha uzun kartta kayıp eşlemeden gelir, π ağıyla geri alınır.

**Yükseklik:** 2,5 mm'de −10 dB bandı yok, 5 mm'de 280 MHz, 7 mm'de 565 MHz. Kenarda verilecek en değerli milimetreler bunlardır.

## Hazır modülü kartın neresine koymalı

<img src="../sekiller/modul_yer.png" alt="Kablosuz modülün kart üzerindeki yerleşimi" width="820">

**Taşırma:** modül anteni ana kartın dışına çıkarsa sertifikalı performans korunur.

**Taşıramıyorsan:** altını bütün katmanlarda boşalt ve üç yanında ≥ 15 mm bakırsız bırak. Kablo ve pil bu bölgeden geçmesin.

## RF hattı: kısa, düz, çevresi dikişli

<img src="../sekiller/rf_hatti.png" alt="GCPW besleme hattı, π ağı ve dikiş via yerleşimi" width="820">

| Dikiş via aralığı (≤ λg/20) | 868 MHz | 2,45 GHz | 6,5 GHz | 24 GHz | 77 GHz |
|---|---|---|---|---|---|
| En çok | 9,6 mm | 3,4 mm | 1,3 mm | 0,35 mm | 0,11 mm: via çiti yerine SIW / kısa hat |

## Dört katman RF kartın en ucuz sigortasıdır

<img src="../sekiller/katman.png" alt="Dört katmanlı kart dizilimi" width="820">

**Neden 4 katman**

* L2 kesintisiz toprak: dar iz, düşük endüktanslı dönüş
* 2 katmanda 1,6 mm altı toprak: 50 Ω iz 3 mm
* Fark çoğu zaman kart başına birkaç senttir

**Kural**

* RF izi altında L2'yi asla bölme
* Toprak adası bırakma: her dolguyu via ile bağla
* Şönt parça toprağına en az 2 via: tek via 1,6 mm kartta 1,3 nH = 2,45 GHz'de 20 Ω
* Kart kenarına via çiti

**2 katman zorunluysa:** alt yüzü RF bölgesinde tam toprak yap, 0,8 mm kart ve GCPW kullan.

## Dönüş akımı: yarık toprak istenmeyen anten yapar

<img src="../sekiller/donus_akimi.png" alt="Kesintisiz ve yarık toprakta dönüş akımı" width="820">

**Bölme**

* Analog/sayısal toprak ayırma: RF kartında yapma
* Bölgeyi yerleşimle ayır, bakırla değil

**Katman geçişi**

* Sinyal via'sının ≤ 1 mm yanına toprak via'sı
* Referans değişiyorsa dekuplaj ekle

**Kablo ve konnektör**

* Kart kenarından çıkan her kablo antendir
* Ortak kip bobini ya da ferrit

## Blok yerleşimi: gürültüyü uzağa, RF'i kenara

<img src="../sekiller/blok_yerlesim.png" alt="RF kartta blok yerleşimi" width="820">

**Gürültü kaynakları**

* DC-DC düğümü (SW) ve bobini
* DDR, USB 3 (2,4 GHz'e taşar), ekran FPC'si
* Kristal harmonikleri
* Motor sürücü ve LED PWM

**Besleme**

* RF çipi pinine 100 nF + 10-100 pF
* PA beslemesi: 10-47 µF düşük ESR
* Ferrit boncuk yalnız hesapla (rezonans)
* Isı pedi: 9-16 via ile L2'ye

**Teşhis:** radyo açıkken DC-DC'yi kapat, RSSI tabanı düşüyorsa kaynak oradadır.

## Tek kartta dört radyo: uzaklık, diklik ve filtre

<img src="../sekiller/coklu_radyo.png" alt="Hücresel, GNSS, BLE ve LoRa antenlerinin tek kartta yerleşimi" width="820">

**Öncelik sırası**

* 1. En düşük frekans en uzun kenara
* 2. GNSS göğe bakan yüze, vericiden uzağa
* 3. Aynı bandı kullananlar karşıt uçlara
* 4. Komşular birbirine dik

**Çakışmalar**

* LTE B13 2. harmoniği (1554-1574 MHz) → GPS L1
* LoRa 868'in 3. harmoniği 2,6 GHz → LTE B38/B41
* LTE B40/B7 ↔ 2,4 GHz Wi-Fi: BAW filtre

**Hedef yalıtım:** ≥ 15 dB farklı bant, ≥ 25 dB aynı bant, ≥ 30 dB hücresel-GNSS.

## NFC bobini: metal altında ferrit, içinde bakır yok

<img src="../sekiller/nfc_yerlesim.png" alt="NFC bobin yerleşimi ve ferrit kullanımı" width="820">

| 50×50 mm bobin, adım 1 mm | L | 13,56 MHz için C |
|---|---|---|
| 4 tur | 1,75 µH | 79 pF |
| 6 tur | 3,39 µH | 41 pF |
| 8 tur | 5,19 µH | 27 pF |

* Q hedefi okuyucuda 8-20, etikette 30-50
* ST eDesignSuite ya da NXP aracıyla başla, VNA ile ayarla
* Ferrit L'yi ≈ %50-100 artırır: ferritle ölç

## UWB ve radar kartı: simetri, eşit hat, temiz ön yüz

<img src="../sekiller/uwb_radar_pcb.png" alt="UWB açı ölçüm antenleri ve 77 GHz MIMO radar kartı" width="820">

**UWB:** kapasitif yük ekleme, hatları kısa tut, anten çevresinde metal simetrik olsun. Grup gecikmesi açıya göre &lt; 100 ps oynasın.

**77 GHz:** anten yüzünde uzun parça yok, maske açık, çip-anten arası &lt; 5 mm. 1 mm hat ≈ 0,06-0,26 dB.

## Ürünün neresine: telefon, saat, sayaç, direk, araç, drone

<img src="../sekiller/sistem_yer.png" alt="Altı ürün türünde anten konumları" width="820">

## Uygulamaya göre yerleşim ve anten tercihi

| Ürün | Anten | Yer | Dikkat |
|---|---|---|---|
| Sayaç, elektrik panosu | Dış kamçı ya da yarık anten | Kapak dışı, plastik pencere | Metal kapakta 30-60 dB kayıp |
| Bileklik, saat | Çerçeve yarığı, FPC | Deriden en uzak kenar | Doku 2 mm'de verimi %20'ye indirir |
| Kulak içi | Küçük FPC / çip | Dış yüzey | Baş gölgesi: iki kulaklık arası NFMI ya da BLE çeşitleme |
| Gömülü park/toprak sensörü | Yukarı bakan yama | Üst kapak altı | Su birikince 10-20 dB |
| LoRa ağ geçidi | 3-6 dBi fiberglas kolinear | Çatı, metalden ≥ 1 m | Kablo ≤ 3 m LMR-400, parafudr |
| Drone | Dik iki dipol, helikal GNSS | Kol uçları, gövde üstü | Karbon gövde iletkendir |
| Araç | Köpekbalığı yüzgeci | Tavan ortası | Isı camı ve metalize film |
| Beyaz eşya | PCB anten + uzatma | Plastik ön panel arkası | Motor ve inverter gürültüsü |
| Endüstriyel robot | Sızıntılı kablo, çeşitleme | Hareket hattı boyunca | Çokyol ve metal |

## Kasa, ekran ve üretim: prototipten seriye geçerken kayanlar

**Kasa**

* Karbon katkılı siyah plastik RF'i emer
* Metalik boya, krom kaplama: yasak
* Cam elyaflı PA: εr 3,5-4, ayarı yeniden yap
* Anten-plastik arası ≥ 1-2 mm

**Ekranlama kutusu**

* Sayısal ve RF bölümünü ayırır
* Yükseklik λ/20'yi geçerse kutu rezonansını hesapla
* Yaylı temas ya da ≤ λ/20 lehim adımı

**Üretim toleransı**

* FR-4 εr ±%10: yama rezonansı ±%5
* Aşındırma ±25-50 µm
* Aynı üretici, aynı katman: Gerber notuna yaz
* Alternatif bobin/kondansatörü önceden dene

| Kontrol | Prototip | Seri üretim |
|---|---|---|
| Eşleme | VNA ile her kartta | Parça toleransıyla Monte Carlo, örneklem VNA |
| TX gücü | Spektrum analizörü, iletken | Üretim testinde bağlaştırıcı ya da u.FL anahtarı |
| Kristal | Kaymayı ölç, kondansatörü ayarla | Çip içi trim değerini yaz |
| Anten | OTA odası ya da kıyaslı açık alan | RSSI altın örnek testi, ± 3 dB pencere |

## Derinlemesine

### Neden boş alan (keep-out) şart

Işıyan kolun altındaki bakır, ters yönde bir görüntü akımı oluşturur. Uzaklık λ/20'nin altındaysa iki akım birbirini söndürür, ışıma direnci birkaç ohma iner ve güç bakır ile FR-4'te ısıya döner. FDTD sonucu bunu gösterir: alt katmanda toprak bırakılınca R = 1,6 Ω, toplam verim %1.

### Aynı IFA, sekiz ortam (FDTD, 2,45 GHz)

| Ortam | Rezonans | 2,45 GHz S11 | Işıma verimi | Toplam verim |
|---|---|---|---|---|
| Referans (boşta) | 2,49 GHz | -13,4 dB | %92 | %88 |
| Anten altında toprak bakırı | 1,85 GHz | -0,4 dB | %14 | %1 |
| Altta metal/pil, 2 mm | 2,52 GHz | -5,8 dB | %86 | %64 |
| Altta metal/pil, 5 mm | 2,52 GHz | -9,1 dB | %90 | %79 |
| Altta metal/pil, 10 mm | 2,50 GHz | -10,8 dB | %91 | %83 |
| Plastik kapak 2 mm (εr 3), 1 mm boşluk | 2,40 GHz | -12,3 dB | %93 | %87 |
| İnsan dokusu, 2 mm | 2,31 GHz | -15,1 dB | %18 | %18 |
| İnsan dokusu, 10 mm | 2,44 GHz | -10,1 dB | %64 | %57 |

> Kartın alt/üst yüzü kayıpsız iletken, FR-4 tanδ 0,02 modellenmiştir. Verimde ±5 puan, kazançta ±0,5 dB belirsizlik bekle. Sonuçların **sıralaması ve büyüklüğü** öğreticidir, ürünün için kendi modelini kur.

### Yerleşim sırası

```mermaid
flowchart LR
  A[Anten kenarı ve boş alan] --> B[π ağı] --> C[Filtre / FEM] --> D[RF SoC + kristal] --> E[Sayısal] --> F[DC-DC en uzak köşe]
```

### KiCad'de uygulama

1. **Kural alanı (rule area):** anten bölgesine bütün katmanlarda bakır dolgu, iz, via ve bileşen yasağı koy.
2. **Net sınıfı `RF50`:** genişliği `rfkit.hat` ya da üretici hesaplayıcısından gir, boşluğu GCPW değerine eşitle.
3. **Dikiş via:** *Place → Via stitching* eklentisi ya da elle; 2,45 GHz'de 1,5-3 mm.
4. **Pin 1 mm kuralı:** SoC RF pininden ilk eşleme parçasına en çok 1-2 mm.
5. **DRC sonrası** RF izinin altındaki L2'yi tek başına aç ve gözle bak. DRC toprak yarığını hata saymaz.

### Şönt parça toprağı

```python
from rfkit.hat import via_enduktans_nh
import math
for h, d, n in ((1.6, .3, 1), (1.6, .3, 3), (.21, .2, 2)):
    L = via_enduktans_nh(h, d) / n
    print(f"h={h} mm, {n} via: {L:.2f} nH -> {2*math.pi*2.45*L:.1f} Ω @ 2,45 GHz")
```

İki katlı 1,6 mm kartta tek via'nın 20 Ω'u, 1,7 pF'lık şönt kondansatörün (−38 Ω) yarısını siler. Eşleme "tutmuyorsa" ilk bakılacak yer burasıdır.

### NFC bobini

```python
from rfkit import anten as a
for n in (4, 6, 8):
    L = a.nfc_bobin_uh(50, 50 - 2 * n * 1.0, n)
    print(n, "tur", round(L, 2), "µH ->", round(a.rezonans_c_pf(L, 13.56e6), 1), "pF")
```

Okuyucuda toplam C'yi seri ve paralel iki kondansatöre böl, sönüm direnciyle Q'yu 8-20'ye indir (106 kbit/s bant için). Ferrit ve pil takılıyken yeniden ölç.

---

[← Çok bant, MIMO ve diziler](11-cok-bant-mimo-dizi.md) · [İçindekiler](../README.md#icindekiler) · [Tasarım programları →](13-tasarim-programlari.md)
