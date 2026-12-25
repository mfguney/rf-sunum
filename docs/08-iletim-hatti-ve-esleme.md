# 8. İletim hattı ve eşleme

50 ohm'u kartta korumak, anteni 50 ohm'a getirmek.

[← RF donanımı](07-rf-donanimi.md) · [İçindekiler](../README.md#icindekiler) · [Anten temelleri →](09-anten-temelleri.md)

**Bu bölümde**

* Üç PCB hattı: çoğu kartta doğru cevap topraklı eş düzlemsel
* 50 Ω iz genişlikleri: üreticinin katmanına göre hesapla
* Kart malzemesi: 6 GHz'e kadar FR-4, 24 GHz'te özel laminat
* Akım yalnız yüzeyde akar: kaplama ve pürüz önem kazanır
* S11, VSWR ve kayıp aynı şeyin üç adıdır
* Smith abağı: seri parça bir daireyi, şönt parça ötekini izler
* Gerçek bobin ve kondansatör: eşleme kaybı bedava değildir
* Eşleme ağı seçimi: baştan π koy, sahada L'ye indir
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Üç PCB hattı: çoğu kartta doğru cevap topraklı eş düzlemsel

<img src="../sekiller/hat_kesit.png" alt="Mikroşerit, GCPW ve şerit hat kesitleri" width="820">

| Hat | Artı | Eksi | Kullan |
|---|---|---|---|
| Mikroşerit | Basit, ölçülebilir, düşük kayıp | Kalın kartta geniş (1,6 mm FR-4: 3 mm) | 4 katman, ince dielektrik |
| GCPW | Dar iz, iyi yalıtım, şönt parçaya yakın toprak | Boşluk toleransına duyarlı, dikiş via ister | 2 katman ve yoğun kart |
| Şerit hat | Işımaz, en iyi yalıtım | Via geçişi, daha çok dielektrik kaybı | İç katman, 6+ katman |

## 50 Ω iz genişlikleri: üreticinin katmanına göre hesapla

| Dielektrik | h | Mikroşerit W |
|---|---|---|
| FR-4, 2 katman | 1,6 mm | 3,02 mm |
| FR-4, 2 katman | 1,0 mm | 1,87 mm |
| FR-4, 2 katman | 0,8 mm | 1,49 mm |
| Prepreg, 4 katman | 0,21 mm | 0,39 mm |
| Prepreg, ince | 0,11 mm | 0,20 mm |
| RO4350B, 20 mil | 0,508 mm | 1,07 mm |
| RO4350B, 10 mil | 0,254 mm | 0,52 mm |
| RO3003, 5 mil | 0,127 mm | 0,29 mm |

| GCPW | Boşluk S | W (50 Ω) |
|---|---|---|
| FR-4 1,6 mm | 0,15 mm | 0,76 mm |
| FR-4 1,6 mm | 0,20 mm | 1,02 mm |
| FR-4 0,8 mm | 0,15 mm | 0,63 mm |
| Prepreg 0,21 mm | 0,20 mm | 0,32 mm |
| Prepreg 0,11 mm | 0,15 mm | 0,17 mm |

**Dikkat**

* Çevrimiçi GCPW formülleri bakır kalınlığını saymaz, empedansı ≈ %10 yüksek gösterir
* λ/20'den kısa hatta (2,45 GHz: 3 mm) empedans hatası önemsizdir
* Üreticiye "50 Ω ±%10 kontrollü" notu yaz

> GCPW satırları 35 µm bakır için 2B sonlu fark çözümüyle, mikroşerit Hammerstad-Jensen ile hesaplandı. Üreticinin empedans hesaplayıcısıyla teyit et.

## Kart malzemesi: 6 GHz'e kadar FR-4, 24 GHz'te özel laminat

<img src="../sekiller/hat_z0_kayip.png" alt="Mikroşerit empedansı ve malzemeye göre hat kaybı" width="820">

| dB/cm (hesap) | 2,45 GHz | 6,5 GHz | 28 GHz | 60 GHz | 77 GHz |
|---|---|---|---|---|---|
| FR-4 | 0,15 | 0,31 | 1,06 | 2,08 | 2,62 |
| RO4350B | 0,07 | 0,12 | 0,32 | 0,56 | 0,68 |
| RO3003 | 0,09 | 0,15 | 0,33 | 0,51 | 0,59 |

## Akım yalnız yüzeyde akar: kaplama ve pürüz önem kazanır

<img src="../sekiller/deri.png" alt="Bakırda deri kalınlığının frekansla değişimi" width="820">

**Kaplama**

* ENIG'deki nikel manyetik ve kayıplıdır: 10 GHz üstünde anten üstüne koyma
* OSP, daldırma gümüş ya da maskesiz bakır tercih et
* Lehim maskesi 77 GHz'de rezonansı kaydırır

**Bakır**

* 2,45 GHz'de 1,3 µm: kalın bakır kayıp azaltmaz
* Pürüz (Rz) deri kalınlığını geçince kayıp %30-100 artar
* mmWave'de VLP / haddelenmiş bakır

## S11, VSWR ve kayıp aynı şeyin üç adıdır

<img src="../sekiller/uyumsuzluk.png" alt="VSWR'ye karşı uyumsuzluk kaybı" width="820">

**S-parametreleri**

* **S11:** geri yansıyan. **S21:** karşıya geçen
* **S11 = −10 dB:** gücün %90'ı antene girer
* **S21 (iki anten):** yalıtım, −20 dB ve altı hedef
* Dosya biçimi: Touchstone .s1p / .s2p

**Yanlış inanış**

* −10 dB ile −25 dB arasında yalnız 0,4 dB fark vardır
* Dirençli yük de mükemmel S11 verir ama ışımaz
* Önce verim, sonra S11

## Smith abağı: seri parça bir daireyi, şönt parça ötekini izler

<img src="../sekiller/smith.png" alt="Smith abağı bölgeleri ve L-ağı ile eşleme yolu" width="820">

**Dört hareket**

* **Seri L:** direnç dairesinde yukarı
* **Seri C:** direnç dairesinde aşağı
* **Şönt C:** iletkenlik dairesinde aşağı
* **Şönt L:** iletkenlik dairesinde yukarı
* 18 − j35 Ω yük: 3,8 nH seri + 1,7 pF şönt ile 50 Ω

## Gerçek bobin ve kondansatör: eşleme kaybı bedava değildir

<img src="../sekiller/esleme_bant.png" alt="İdeal ve gerçek bileşenlerle eşleme bandı" width="820">

**Parça seçimi**

* Kondansatör: C0G/NP0, 0402 ya da 0201
* Bobin: yüksek Q (Murata LQW, Coilcraft 0402HP)
* 2,4 GHz'de 0,5 pF ve 1 nH fark hissedilir: ±0,1 pF / ±0,2 nH al
* SRF çalışma frekansının en az 1,5 katı

**Bode-Fano sınırı**

* |Γ| ≥ exp(−π / (Q·FBW))
* 2,4 GHz bandı (%3,4), anten Q = 20: sorun yok
* Q = 60: en iyi S11 yalnız −13 dB. Eşleme mucize yaratmaz

## Eşleme ağı seçimi: baştan π koy, sahada L'ye indir

| Ağ | Ne zaman | Artı | Eksi |
|---|---|---|---|
| L (2 parça) | Yükü biliyorsan | En az parça ve kayıp | Bant seçilemez |
| π (3 parça) | PCB'de yer ayırma için standart | Her yükü L olarak çözebilir, harmonik süzer | Fazla parça = fazla kayıp |
| T (3 parça) | Düşük empedanslı PA | Yüksek Q ayarı | İki seri parça kaybı |
| λ/4 dönüştürücü | Yama dizisi, sabit frekans | Parçasız; Z = √(50·RL) | Dar bant, yer kaplar |
| Saplama (stub) | 5 GHz üstü | Parça toleransı yok | Yer kaplar, sonradan ayar zor |
| Tümleşik balun/filtre | Seri üretim SoC | 6-10 parça yerine 1 | Yalnız o çip için |
| Anahtarlı ayar | LTE çok bant, el etkisi | Tek küçük anten, çok bant | Yazılım, kayıp, maliyet |

## Derinlemesine

### Mikroşerit

Etkin dielektrik sabiti ve empedans (Hammerstad-Jensen) `rfkit.hat.mikroserit` içindedir. Kısa el formülü:

$$Z_0 \approx \frac{87}{\sqrt{\varepsilon_r+1{,}41}}\ln\frac{5{,}98h}{0{,}8w+t} \quad (0{,}1 < w/h < 2)$$

```python
from rfkit import hat
print(hat.mikroserit_genislik(50, 0.21, 4.2, 0.035))      # 4 katman, ~0.39 mm
z, ee = hat.mikroserit(0.39, 0.21, 4.2, 0.035); print(round(z, 1), round(ee, 2))
print(hat.via_enduktans_nh(1.6, 0.3), "nH tek via, 1.6 mm")
print(hat.dikis_via_araligi_mm(2.45e9, 3.2), "mm dikiş aralığı")
```

> **Doğrulama:** `ornekler/fdm_hat_dogrulama.py` aynı kesitleri 2B sonlu farkla çözer. Mikroşeritte fark < %2,5'tir. GCPW'de yaygın kapalı formül bakır kalınlığını yok saydığı için 35 µm bakırda empedansı ≈ %10 yüksek gösterir; bu yüzden slayttaki GCPW genişlikleri formülden değil FDM'den alınmıştır.

### L-ağı hesabı

```python
from rfkit import esleme as e
f, zl = 2.45e9, complex(18, -35)
for c in e.l_agi(zl, f):
    yaz = lambda el: f"{el[0]} {el[1]*1e9:.2f} nH" if el[0] == "L" else f"{el[0]} {el[1]*1e12:.2f} pF"
    z = e.l_agi_giris(zl, c, f, q_l=35, q_c=120)          # gerçek bileşen Q'suyla
    print(c["yapi"], "| seri", yaz(c["seri"]), "| şönt", yaz(c["sont"]), "| Zin", complex(round(z.real, 1), round(z.imag, 1)))
```

Çözümler arasında seçerken: standart değere yakın olanı, DC yolu gereksinimini (ESD için şönt L yararlıdır) ve harmonik bastırmayı (seri L + şönt C alçak geçirendir) düşün.

### Bode-Fano

$$\int_0^\infty \ln\frac{1}{|\Gamma|}\thinspace d\omega \le \frac{\pi}{RC} \thickspace \Rightarrow\thickspace  |\Gamma|_{min} \approx e^{-\pi/(Q\cdot FBW)}$$

```python
import math
from rfkit.esleme import bode_fano_gamma
for q in (10, 20, 40, 60, 100):
    print(q, round(20 * math.log10(bode_fano_gamma(q, 0.034)), 1), "dB  (2,4 GHz bandı)")
```

### Touchstone dosyası okumak

```python
import numpy as np, skrf as rf
fr = rf.Frequency(2.3, 2.6, 61, "ghz")
z = 18 - 35j * (2.45e9 / fr.f)                          # örnek yük
ag = rf.Network(frequency=fr, s=((z - 50) / (z + 50)).reshape(-1, 1, 1), z0=50)
print(round(ag["2.45ghz"].s_db.item(), 2), "dB")          # VNA dosyası için: rf.Network("anten.s1p")
```

---

[← RF donanımı](07-rf-donanimi.md) · [İçindekiler](../README.md#icindekiler) · [Anten temelleri →](09-anten-temelleri.md)
