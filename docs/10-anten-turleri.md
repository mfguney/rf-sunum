# 10. Anten türleri

28 anten: boyutu, kazancı, bandı, nerede ve neden.

[← Anten temelleri](09-anten-temelleri.md) · [İçindekiler](../README.md#icindekiler) · [Çok bant, MIMO ve diziler →](11-cok-bant-mimo-dizi.md)

**Bu bölümde**

* Hangi işe hangi anten: hızlı seçim
* Dipol ailesi: dengeli ve öngörülebilir
* Monopol ailesi: toprağa yaslanan antenler
* Ters-F ailesi: PCB'nin bedava anteni
* Örnek tasarım: 2,45 GHz IFA, kol boyuyla ayar
* IFA deseni: bilezik biçiminde, kart düzleminde iki zayıf yön
* Yer dar ise: PIFA ve seramik çip
* Halka ve bobin: manyetik alanla çalışanlar
* Uzun dalgayı küçültmek: ferrit ve yay
* Dairesel polarizasyon ve yama
* Örnek tasarım: 2,45 GHz FR-4 yama, formülden tam dalgaya
* Gökyüzüne bakan yama ve metal gövdede yarık
* Çok geniş bantlı PCB antenleri
* Yönlü klasikler: Yagi ve log-periyodik
* NEC2 sonucu: Yagi 6 elemanla 12 dBi, sarmal formülün altında kalıyor
* Açıklık antenleri: boynuz ve parabol
* Frekanstan bağımsız şekiller: spiral ve diskon
* Milimetre dalgaya doğru: DRA ve faz dizi
* Özel işler: lens ve sızıntılı hat
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Hangi işe hangi anten: hızlı seçim

| Durum | İlk aday | Neden | Kaçın |
|---|---|---|---|
| Küçük BLE kartı, bol kenar | PCB IFA | Bedava, verimli | Ortaya koymak |
| Çok küçük kart (&lt; 25 mm) | Çip anten + geniş keep-out | Yer ve tekrarlanabilirlik | Metal kasa |
| Metal kutu | Dış kamçı ya da yarık | Kafes dışına çıkar | İçeride çip anten |
| LoRa düğümü | λ/4 kamçı ya da sarmal | Verim 868 MHz'de boy ister | 433 MHz çip anten |
| LoRa ağ geçidi | 3-6 dBi kolinear | Yatayda kazanç | 8 dBi üstü (yakını görmez) |
| Noktadan noktaya km | Yagi, panel, parabol | Yön = menzil ve az girişim | Tümyönlü |
| GNSS | Seramik kare yama / helikal | Sağ dairesel polarizasyon | Doğrusal çip (son çare) |
| UWB | Eliptik monopol, geniş yama | Sabit grup gecikmesi | Dar bant çip anten |
| LTE / 5G çok bant | FPC ya da PIFA + ayar | 700 MHz - 3,8 GHz | Tek bantlı kopya tasarım |
| 60-77 GHz | Paket içi anten ya da seri yama | Hat kaybı yok | FR-4 üstünde dizi |

## Dipol ailesi: dengeli ve öngörülebilir

### Yarım dalga dipol

<img src="../sekiller/ant_dipol.png" alt="Yarım dalga dipol çizimi" width="200">

* **Kazanç:** 2,15 dBi
* **Bant:** %8-15
* **Polarizasyon:** doğrusal

* **Boyut:** 0,47 λ (868 MHz: 163 mm)
* **Nerede:** Referans anten, yönlendirici çubuğu, TV
* **Artı:** Toprak istemez, öngörülebilir
* **Eksi:** Dengeli besleme (balun) ister

### Katlanmış dipol

<img src="../sekiller/ant_katlanmis.png" alt="Katlanmış dipol çizimi" width="200">

* **Kazanç:** 2,15 dBi
* **Bant:** %15-25
* **Polarizasyon:** doğrusal

* **Boyut:** 0,47 λ
* **Nerede:** Yagi besleme elemanı, FM, UHF RFID etiketi
* **Artı:** Geniş bant, ≈ 300 Ω yüksek empedans
* **Eksi:** 4:1 balun gerekir

## Monopol ailesi: toprağa yaslanan antenler

### Çeyrek dalga monopol (kamçı)

<img src="../sekiller/ant_monopol.png" alt="Çeyrek dalga monopol (kamçı) çizimi" width="200">

* **Kazanç:** 5,15 dBi sonsuz toprakta; küçük kartta 0-2
* **Bant:** %10-20
* **Polarizasyon:** doğrusal, dik

* **Boyut:** λ/4 (868 MHz: 82 mm; 2,45 GHz: 29 mm)
* **Nerede:** Araç, modem, el telsizi, LoRa düğümü
* **Artı:** Basit, verimli, ucuz
* **Eksi:** Toprak düzlemi antenin öteki yarısıdır

### Yer düzlemli (radyalli) anten

<img src="../sekiller/ant_yer_duzlemi.png" alt="Yer düzlemli (radyalli) anten çizimi" width="200">

* **Kazanç:** 2-3 dBi
* **Bant:** %10
* **Polarizasyon:** doğrusal, dik

* **Boyut:** λ/4 + 4 radyal
* **Nerede:** Ağ geçidi, telsiz baz istasyonu
* **Artı:** 45° radyal ile 50 Ω, çatı montajı kolay
* **Eksi:** Mekanik hacim

## Ters-F ailesi: PCB'nin bedava anteni

### Ters-F anten (IFA)

<img src="../sekiller/ant_ifa.png" alt="Ters-F anten (IFA) çizimi" width="200">

* **Kazanç:** 1-3 dBi
* **Bant:** %8-12
* **Polarizasyon:** karışık

* **Boyut:** kol ≈ λ/4 (2,45 GHz FR-4: ≈ 21 mm)
* **Nerede:** BLE, Wi-Fi, Zigbee kartları
* **Artı:** PCB'ye çizilir, maliyeti sıfır, 50 Ω
* **Eksi:** Kart boyuna ve kasaya duyarlı

### Kıvrımlı ters-F (MIFA)

<img src="../sekiller/ant_mifa.png" alt="Kıvrımlı ters-F (MIFA) çizimi" width="200">

* **Kazanç:** −1 - 2 dBi
* **Bant:** %4-7
* **Polarizasyon:** karışık

* **Boyut:** ≈ 15 × 6 mm (2,4 GHz)
* **Nerede:** USB alıcı, küçük sensör
* **Artı:** IFA'nın yarısı kadar yer
* **Eksi:** Bant ve verim düşer

## Örnek tasarım: 2,45 GHz IFA, kol boyuyla ayar

<img src="../sekiller/ifa_fdtd.png" alt="FDTD ile IFA S11 taraması ve yüzey akımı" width="820">

**Kart ve boyutlar**

* FR-4 1,6 mm, 26×40 mm
* Kol 21,5 mm, yükseklik 5 mm, iz 1 mm
* Kısa devre-besleme arası 5,5 mm
* Boş alan 7,5 mm, bütün katmanlarda
* −10 dB: 2,37-2,65 GHz
* Işıma verimi ≈ %90

**Kural:** kolu 1 mm kısaltmak rezonansı ≈ 130-190 MHz yukarı taşır. İlk prototipte kolu 1-2 mm uzun bırak, bıçakla keserek ayarla, sonucu Gerber'e işle.

## IFA deseni: bilezik biçiminde, kart düzleminde iki zayıf yön

<img src="../sekiller/ifa_desen.png" alt="IFA'nın üç kesitte ışıma deseni" width="820">

**Tepe kazanç ≈ 2,5 dBi.** Zayıf yönler kartın iki yanında −9 ile −14 dBi'ye iner.

**Ürüne etkisi:** duvara asılan cihazda kartı, bilezik deseni odaya bakacak biçimde yerleştir.

## Yer dar ise: PIFA ve seramik çip

### Düzlemsel ters-F (PIFA)

<img src="../sekiller/ant_pifa.png" alt="Düzlemsel ters-F (PIFA) çizimi" width="200">

* **Kazanç:** 1-4 dBi
* **Bant:** %5-15
* **Polarizasyon:** karışık

* **Boyut:** L + W ≈ λ/4, 5-10 mm yükseklik
* **Nerede:** Telefon, el terminali, LTE modem
* **Artı:** Bedene karşı kısmen yönlü, çok bantlı yapılır
* **Eksi:** Yükseklik ister, 3B parça

### Seramik çip anten

<img src="../sekiller/ant_cip.png" alt="Seramik çip anten çizimi" width="200">

* **Kazanç:** −2 - 2 dBi
* **Bant:** %3-8
* **Polarizasyon:** karışık

* **Boyut:** 1,6×0,8 - 10×3 mm
* **Nerede:** Kulaklık, etiket, modül
* **Artı:** En küçük yer, tekrarlanabilir
* **Eksi:** Asıl ışıyan kart; keep-out ve ayar şart

## Halka ve bobin: manyetik alanla çalışanlar

### Halka (loop) anten

<img src="../sekiller/ant_halka.png" alt="Halka (loop) anten çizimi" width="200">

* **Kazanç:** küçük: −20 dBi; 1 λ: 3 dBi
* **Bant:** küçük: &lt; %1
* **Polarizasyon:** doğrusal

* **Boyut:** çevre &lt; λ/10 ya da ≈ λ
* **Nerede:** Kumanda (434 MHz), HF alıcı, etiket
* **Artı:** El yakınında az kayar, manyetik alan
* **Eksi:** Küçük halka çok verimsiz

### Düzlemsel bobin (NFC/Qi)

<img src="../sekiller/ant_bobin.png" alt="Düzlemsel bobin (NFC/Qi) çizimi" width="200">

* **Kazanç:** ışımaz; k = 0,05-0,5
* **Bant:** Q ile ayarlanır
* **Polarizasyon:** manyetik

* **Boyut:** 20×20 - 80×50 mm
* **Nerede:** NFC okuyucu, etiket, kablosuz şarj
* **Artı:** PCB/FPC'ye çizilir
* **Eksi:** Metal yakınında ferrit gerekir

## Uzun dalgayı küçültmek: ferrit ve yay

### Ferrit çubuk anten

<img src="../sekiller/ant_ferrit.png" alt="Ferrit çubuk anten çizimi" width="200">

* **Kazanç:** çok düşük
* **Bant:** &lt; %1
* **Polarizasyon:** manyetik

* **Boyut:** 10-200 mm
* **Nerede:** AM radyo, DCF77, LF uyandırma
* **Artı:** km'lik dalga için cm'lik boy
* **Eksi:** Verici olarak verimsiz

### Normal kip sarmal (yay)

<img src="../sekiller/ant_normal_sarmal.png" alt="Normal kip sarmal (yay) çizimi" width="200">

* **Kazanç:** −5 - 2 dBi
* **Bant:** %1-5
* **Polarizasyon:** doğrusal ağırlıklı

* **Boyut:** 433 MHz: ≈ 17-35 mm
* **Nerede:** Kumanda, el telsizi, LoRa düğümü
* **Artı:** λ/4'ün onda birine iner
* **Eksi:** Dar bant, elle ayar

## Dairesel polarizasyon ve yama

### Eksenel kip sarmal

<img src="../sekiller/ant_eksenel_sarmal.png" alt="Eksenel kip sarmal çizimi" width="200">

* **Kazanç:** 9-14 dBi
* **Bant:** %50
* **Polarizasyon:** dairesel

* **Boyut:** çevre ≈ λ, 3-12 tur
* **Nerede:** Uydu, telemetri, 2,4 GHz uzun menzil
* **Artı:** Geniş bant, dairesel polarizasyon
* **Eksi:** Uzun gövde; klasik formül 2-3 dB iyimser

### Mikroşerit yama

<img src="../sekiller/ant_yama.png" alt="Mikroşerit yama çizimi" width="200">

* **Kazanç:** 5-8 dBi (FR-4: 2-4)
* **Bant:** %1-4
* **Polarizasyon:** doğrusal ya da dairesel

* **Boyut:** L ≈ λg/2 (2,45 GHz FR-4: 28 mm)
* **Nerede:** GNSS, RFID, erişim noktası, radar dizisi
* **Artı:** Düz, yönlü, arkası metal olabilir
* **Eksi:** Dar bant, FR-4'te kayıplı

## Örnek tasarım: 2,45 GHz FR-4 yama, formülden tam dalgaya

<img src="../sekiller/yama_fdtd.png" alt="FDTD ile yama anten S11, alan ve deseni" width="820">

|   | Formül | FDTD |
|---|---|---|
| Boy L | 29,1 mm | 28,0 mm (2,46 GHz) |
| En W | 37,6 mm | 37,5 mm |
| Besleme girintisi | 10,8 mm (kayıpsız) | 5,5 mm (kayıplı) |

**Ders:** FR-4 kaybı kenar direncini düşürür, besleme kenara kayar. Kazanç 4 dBi; aynı yama düşük kayıplı laminatta 6-7 dBi verir.

## Gökyüzüne bakan yama ve metal gövdede yarık

### Seramik kare yama

<img src="../sekiller/ant_kare_seramik.png" alt="Seramik kare yama çizimi" width="200">

* **Kazanç:** 2-5 dBic
* **Bant:** %1-2
* **Polarizasyon:** sağ dairesel

* **Boyut:** 25×25×4 mm (L1)
* **Nerede:** GNSS alıcısı, RFID okuyucu
* **Artı:** Küçük, dairesel polarizasyon
* **Eksi:** 50+ mm toprak ister, kart boyuyla kayar

### Yarık (slot) anten

<img src="../sekiller/ant_yarik.png" alt="Yarık (slot) anten çizimi" width="200">

* **Kazanç:** 2-5 dBi
* **Bant:** %5-15
* **Polarizasyon:** doğrusal

* **Boyut:** ≈ λ/2 yarık
* **Nerede:** Metal kasalı telefon, uçak, laptop
* **Artı:** Metal gövdeyi antene çevirir
* **Eksi:** Yarığın arkasında boşluk gerekir

## Çok geniş bantlı PCB antenleri

### Vivaldi

<img src="../sekiller/ant_vivaldi.png" alt="Vivaldi çizimi" width="200">

* **Kazanç:** 6-12 dBi
* **Bant:** 3:1 - 10:1
* **Polarizasyon:** doğrusal

* **Boyut:** açıklık ≥ λ/2 (en alt frekans)
* **Nerede:** UWB, yer radarı, geniş bant dizi
* **Artı:** Çok geniş bant, PCB'ye basılır
* **Eksi:** Uzun gövde, uçtan ışıma

### Eliptik / dairesel UWB monopol

<img src="../sekiller/ant_uwb_monopol.png" alt="Eliptik / dairesel UWB monopol çizimi" width="200">

* **Kazanç:** 2-5 dBi
* **Bant:** 3-11 GHz
* **Polarizasyon:** doğrusal

* **Boyut:** ≈ 25×30 mm
* **Nerede:** UWB çapa ve etiket
* **Artı:** Bütün UWB bandı, ucuz
* **Eksi:** Grup gecikmesi açıya göre değişebilir

## Yönlü klasikler: Yagi ve log-periyodik

### Yagi-Uda

<img src="../sekiller/ant_yagi.png" alt="Yagi-Uda çizimi" width="200">

* **Kazanç:** 7-15 dBi
* **Bant:** %3-10
* **Polarizasyon:** doğrusal

* **Boyut:** 0,3-2 λ gövde
* **Nerede:** TV, 868 MHz noktadan noktaya, amatör
* **Artı:** Hafif, ucuz, yönlü
* **Eksi:** Dar bant, dizilim hassas

### Log-periyodik (LPDA)

<img src="../sekiller/ant_lpda.png" alt="Log-periyodik (LPDA) çizimi" width="200">

* **Kazanç:** 6-9 dBi
* **Bant:** 2:1 - 10:1
* **Polarizasyon:** doğrusal

* **Boyut:** en uzun eleman λ/2
* **Nerede:** EMC ölçümü, geniş bant TV
* **Artı:** Sabit kazanç ve empedans
* **Eksi:** Aynı kazançta Yagi'den uzun

## NEC2 sonucu: Yagi 6 elemanla 12 dBi, sarmal formülün altında kalıyor

<img src="../sekiller/desen_yonlu.png" alt="Yagi ve sarmal antenlerin NEC2 ile hesaplanan desenleri" width="820">

**Yagi**

* 3 → 6 eleman: +2,9 dB
* Gövdeyi iki katına çıkarmak ≈ 2-2,5 dB
* Empedans 16-25 Ω: gama ya da hairpin eşleme gerekir

**Sarmal**

* Kraus formülü 10 turda 15,4 dBi der, NEC2 12,2 verir
* Bütçede 2-3 dB düş
* Giriş ≈ 120-140 Ω

## Açıklık antenleri: boynuz ve parabol

### Boynuz (horn)

<img src="../sekiller/ant_boynuz.png" alt="Boynuz (horn) çizimi" width="200">

* **Kazanç:** 10-25 dBi
* **Bant:** %40-100+
* **Polarizasyon:** doğrusal

* **Boyut:** açıklık λ - 10 λ
* **Nerede:** Ölçüm referansı, parabol beslemesi, radar
* **Artı:** Hesaplanabilir kazanç, yüksek güç
* **Eksi:** Hacimli ve ağır

### Parabolik yansıtıcı

<img src="../sekiller/ant_parabol.png" alt="Parabolik yansıtıcı çizimi" width="200">

* **Kazanç:** 25-50+ dBi
* **Bant:** beslemeye bağlı
* **Polarizasyon:** beslemeye bağlı

* **Boyut:** çap 5-100+ λ
* **Nerede:** Uydu, mikrodalga hat, radyo astronomi
* **Artı:** En ucuz yüksek kazanç
* **Eksi:** Hassas yönlendirme, rüzgâr yükü

## Frekanstan bağımsız şekiller: spiral ve diskon

### Arşimet spiral

<img src="../sekiller/ant_spiral.png" alt="Arşimet spiral çizimi" width="200">

* **Kazanç:** 3-6 dBic
* **Bant:** 10:1 ve üstü
* **Polarizasyon:** dairesel

* **Boyut:** çap ≈ λ/π (en alt frekans)
* **Nerede:** Yön bulma, elektronik harp, UWB
* **Artı:** Frekanstan bağımsız desen
* **Eksi:** Çift yönlü ışır, emici boşluk ister

### Diskon

<img src="../sekiller/ant_diskon.png" alt="Diskon çizimi" width="200">

* **Kazanç:** 2 dBi
* **Bant:** 10:1
* **Polarizasyon:** doğrusal, dik

* **Boyut:** koni kenarı ≈ λ/4 (en alt)
* **Nerede:** Tarayıcı, SDR, spektrum izleme
* **Artı:** Tek antenle 100 MHz - 1 GHz
* **Eksi:** Kazançsız

## Milimetre dalgaya doğru: DRA ve faz dizi

### Dielektrik rezonatör (DRA)

<img src="../sekiller/ant_dra.png" alt="Dielektrik rezonatör (DRA) çizimi" width="200">

* **Kazanç:** 4-7 dBi
* **Bant:** %5-20
* **Polarizasyon:** doğrusal/dairesel

* **Boyut:** ≈ λ / √εr
* **Nerede:** mmWave, 5G küçük hücre
* **Artı:** İletken kaybı yok, yüksek verim
* **Eksi:** İşleme ve yapıştırma toleransı

### Faz dizili panel

<img src="../sekiller/ant_dizi.png" alt="Faz dizili panel çizimi" width="200">

* **Kazanç:** 6 + 10·log N dBi
* **Bant:** %5-20
* **Polarizasyon:** çift polarize olabilir

* **Boyut:** N × λ/2 aralık
* **Nerede:** 5G, Starlink, radar
* **Artı:** Elektronik hüzme, hareketli parça yok
* **Eksi:** Kanal başı RF zinciri, kalibrasyon, ısı

## Özel işler: lens ve sızıntılı hat

### Lens (dielektrik / metamalzeme)

<img src="../sekiller/ant_lens.png" alt="Lens (dielektrik / metamalzeme) çizimi" width="200">

* **Kazanç:** 15-35 dBi
* **Bant:** geniş
* **Polarizasyon:** beslemeye bağlı

* **Boyut:** çap 5-30 λ
* **Nerede:** 77/60 GHz radar, seviye sensörü
* **Artı:** Radom ile birleşir, montaj toleranslı
* **Eksi:** Kalınlık ve kayıp

### Sızıntılı dalga / yarıklı koaksiyel

<img src="../sekiller/ant_sizinti.png" alt="Sızıntılı dalga / yarıklı koaksiyel çizimi" width="200">

* **Kazanç:** dağıtılmış
* **Bant:** geniş
* **Polarizasyon:** doğrusal

* **Boyut:** yüzlerce metre kablo
* **Nerede:** Tünel, metro, maden, asansör
* **Artı:** Tünelde kesintisiz kapsama
* **Eksi:** Montaj ve kablo maliyeti

## Derinlemesine

### İlk ölçüler

```python
from rfkit import anten as a
print("868 dipol", round(a.yarim_dalga_dipol_mm(868e6)), "mm")
print("2,45 monopol", round(a.ceyrek_dalga_monopol_mm(2.45e9), 1), "mm")
for ad, f, er, h in (("2,45 GHz FR-4", 2.45e9, 4.3, 1.6e-3), ("5,8 GHz RO4350B", 5.8e9, 3.66, .762e-3), ("24,1 GHz RO4350B", 24.125e9, 3.66, .254e-3), ("77 GHz RO3003", 77e9, 3.0, .127e-3)):
    p = a.yama(f, er, h); print(f"{ad}: W={p['W']*1e3:.2f} L={p['L']*1e3:.2f} mm  girinti={p['inset50']*1e3:.2f} mm")
print("60 cm parabol, 12 GHz:", round(a.parabol_kazanc_dbi(.6, 12e9), 1), "dBi,", round(a.parabol_hpbw_derece(.6, 12e9), 1), "derece")
```

### Yama anteni formülleri

$$W = \frac{c}{2f}\sqrt{\frac{2}{\varepsilon_r+1}}, \quad L = \frac{c}{2f\sqrt{\varepsilon_{eff}}} - 2\Delta L, \quad y_0 = \frac{L}{\pi}\arccos\sqrt{\frac{50}{R_{in}}}$$

`testler/test_rfkit.py`, Balanis Örnek 14.1 ile (10 GHz, εr 2,2: W 11,86 mm, L 9,06 mm) formülü doğrular.

### Tam dalga ile ne değişti

2,45 GHz, FR-4 1,6 mm yama:

| | Formül | FDTD (0,5 mm ağ) |
|---|---|---|
| L | 29,1 mm | 28,0 mm |
| Besleme girintisi | 10,8 mm | 5,5 mm |
| Kazanç | (≈ 6-7 dBi, kayıpsız varsayım) | 4,0 dBi |

### Basılı IFA: başlangıç reçetesi

26×40 mm, 1,6 mm FR-4 kart için FDTD ile elde edilen ölçüler: kol 21,5 mm, toprağa uzaklık 5 mm, kısa devre ile besleme arası 5,5 mm, iz 1 mm, boş alan 7,5 mm. −10 dB bandı 2,37-2,65 GHz. Kendi kartında kolu 23 mm'den başlat ve keserek ayarla. Ölçülmüş referans olarak TI SWRU120'yi kullan.

### Yagi (868 MHz) reçetesi

Boom metal değil ya da elemanlar yalıtılmış, eleman çapı 4 mm:

| Eleman | Boy (λ) | Boy (mm) | Konum (mm) |
|---|---|---|---|
| Yansıtıcı | 0,495 | 171 | 0 |
| Beslenen | 0,468 | 162 | 62 |
| D1 | 0,430 | 149 | 104 |
| D2 | 0,425 | 147 | 180 |
| D3 | 0,422 | 146 | 276 |
| D4 | 0,420 | 145 | 380 |

NEC2: 12,2 dBi, ön/arka 14 dB, Z = 24,6 + j30,3 Ω (eşleme gerekir). AB'de 25 mW e.r.p. sınırı **anten kazancı dahil** olduğundan TX gücünü kazanç kadar düşür; Yagi'nin asıl yararı alma yönünde ve girişimi azaltmadadır.

---

[← Anten temelleri](09-anten-temelleri.md) · [İçindekiler](../README.md#icindekiler) · [Çok bant, MIMO ve diziler →](11-cok-bant-mimo-dizi.md)
