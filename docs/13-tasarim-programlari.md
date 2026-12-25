# 13. Tasarım programları

Kapalı formülden tam dalga çözücüye: hangi iş hangi araçla.

[← PCB ve yerleşim](12-pcb-ve-yerlesim.md) · [İçindekiler](../README.md#icindekiler) · [Ölçüm ve ayar →](14-olcum-ve-ayar.md)

**Bu bölümde**

* Dört basamaklı öğrenme yolu
* Çözücü yöntemi, programın adından önemlidir
* Ücretsiz araçlar: hesap, tel anten ve devre
* Tam dalgaya ücretsiz ya da erişilebilir giriş
* Endüstri araçları: ürün ve sistem düzeyi
* Güvenilir benzetim için kontrol listesi
* Sıfırdan bir PCB anteni: yedi adım
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Dört basamaklı öğrenme yolu

1  Hesap makinesi

* **KiCad, Saturn, TX-LINE, rfkit, SimSmith**
* Hat genişliği, link bütçesi, eşleme. Bir gün.

2  Tel ve devre

* **4nec2, xnec2c, PyNEC, Qucs-S, scikit-rf**
* Dipol, Yagi, sarmal; .s1p dosyası işleme. Bir hafta.

3  Tam dalga, ücretsiz

* **openEMS, CST Learning, Sonnet Lite, Palace**
* PCB anten, yama, kasa etkisi. Bir-üç ay.

4  Endüstri

* **CST, HFSS, Feko, ADS, AWR, Optenni**
* Ürün, SAR, dizi, araç üstü yerleşim. Yıllar.

Araç, ölçüm yerine geçmez: ikinci basamaktan sonra bir NanoVNA edin ve her benzetimi bir ölçümle kapat.

## Çözücü yöntemi, programın adından önemlidir

<img src="../sekiller/sim_yontem.png" alt="MoM, FEM ve FDTD ağ yapıları" width="820">

| Yöntem | Güçlü | Zayıf | Program |
|---|---|---|---|
| MoM | Tel, düzlemsel, büyük metal yapı | Karmaşık dielektrik ve kasa | 4nec2, Feko, Momentum, Sonnet, AXIEM |
| FEM | Yüksek Q, ince ayrıntı, port | Geniş bant ve büyük hacimde bellek | HFSS, COMSOL, Palace, CST-F |
| FDTD / FIT | Geniş bant, doku, kasa; GPU ile hızlı | Eğri ve ince yapı, yüksek Q | CST-T, openEMS, XFdtd, gprMax |

## Ücretsiz araçlar: hesap, tel anten ve devre

| Program | Yöntem | Lisans | Ne için | Sınır |
|---|---|---|---|---|
| KiCad PCB Calculator / Saturn PCB Toolkit | kapalı formül | ücretsiz | 50 Ω hat genişliği, via, akım | anten çözmez |
| rfkit (bu depo) | kapalı formül + NEC/FDTD örnekleri | ücretsiz, Python | link bütçesi, hat, eşleme, LoRa, radar, yama | ön boyutlandırma düzeyi |
| TX-LINE / AppCAD | kapalı formül | ücretsiz | iletim hattı, kaskad, gürültü | Windows, sade |
| SimSmith / Smith V4 | Smith abağı | ücretsiz | eşleme ağı öğrenme ve çözüm | devre düzeyi |
| 4nec2 | MoM (NEC-2) | ücretsiz | tel dipol, Yagi, sarmal; en iyileyici | dielektrik ve PCB yok |
| xnec2c / PyNEC | MoM (NEC-2) | açık kaynak | Linux ve betikle tel anten | dielektrik yok |
| EZNEC Pro+ / MMANA-GAL | MoM | ücretsiz | amatör anten, toprak etkisi | tel yapılar |
| Qucs-S / scikit-rf | devre, S-parametre | açık kaynak | eşleme, filtre, VNA dosyası işleme | 3B alan yok |
| Radio Mobile / SPLAT! / CloudRF | arazi yayılım modeli | ücretsiz / bulut | LoRa ağ geçidi yeri, kapsama haritası | bina içi zayıf |

## Tam dalgaya ücretsiz ya da erişilebilir giriş

| Program | Yöntem | Lisans | Ne için | Sınır |
|---|---|---|---|---|
| Sonnet Lite | 2,5B MoM | ücretsiz sürüm | düzlemsel filtre, bağlaştırıcı | küçük bellek sınırı |
| openEMS | FDTD (EC-FDTD) | açık kaynak | PCB anten, yama, UWB, kasa etkisi | betikle model, dikkatli ağ ister |
| gprMax / Meep | FDTD | açık kaynak | yer radarı; fotonik ve dalga yapıları | anten kılavuzu az |
| Palace | FEM | açık kaynak | paralel 3B FEM, rezonatör | arayüz yok |
| MATLAB Antenna Toolbox | MoM, FEM | ticari | hazır anten kataloğu, dizi, PCB | büyük modelde yavaş |
| CST Studio Suite (Learning/Student Edition) | FIT, FEM, MoM | ücretsiz, ağ sınırlı | profesyonel arayüzü öğrenmek | ağ hücresi sınırı |

## Endüstri araçları: ürün ve sistem düzeyi

| Program | Yöntem | Lisans | Ne için | Sınır |
|---|---|---|---|---|
| CST Studio Suite | FIT zaman, FEM, MLFMM | ticari | geniş bant anten, telefon, SAR, EMC | yüksek fiyat |
| Ansys HFSS | FEM, IE, SBR+ | ticari (öğrenci sürümü var) | yüksek Q, konnektör, faz dizi, AiP | RAM tüketimi, yüksek fiyat |
| Altair Feko | MoM, MLFMM, PO/UTD | ticari | araç, gemi, uçak üstü anten yerleşimi | ince PCB detayı zor |
| Keysight ADS + Momentum / RFPro | devre + 2,5B/3B | ticari | PA, LNA, MMIC, eşleme ve kart birlikte | yüksek fiyat |
| Cadence AWR Microwave Office | devre + AXIEM/Analyst | ticari | ön uç, filtre, yük-çekme | yüksek fiyat |
| COMSOL RF Module | FEM, çoklu fizik | ticari | ısı + RF, tıbbi, plazma | anten kütüphanesi sınırlı |
| Antenna Magus | sentez kataloğu | ticari | 350+ anten türünden ön tasarım | son çözüm CST/Feko'da |
| Optenni Lab | eşleme en iyileme | ticari | çok bantlı eşleme, anahtarlı ayar | anten modeli dışarıdan |
| Remcom XFdtd / Wireless InSite | FDTD / ışın izleme | ticari | SAR, 5G cihaz; kapsama | yüksek fiyat |

## Güvenilir benzetim için kontrol listesi

**Model**

* Önce yalnız anten + toprak; sonra kasa, pil, ekran
* FR-4 kaybını gir: εr 4,3, tanδ 0,02
* Kart boyunu gerçek boyutta tut
* Portu eşleme ağının anten tarafına koy

**Ağ ve sınır**

* Dielektrikte en az 3-4 hücre kalınlık
* Hava boşluğu ≥ λ/4, tercihen λ/2; PML
* Ağı 1,5 kat sıklaştır: f₀ &lt; %1 kaymalı
* Enerji −40 dB'ye inene kadar çalıştır

**Doğrulama**

* Bilinen anteni önce çöz: dipol 72 Ω, 2,1 dBi
* Verim > %100 ise model hatalı
* Benzetim ile VNA farkı %3'ü geçerse εr ve kasayı sorgula

**Bu depodaki örnekler**

* nec_simulasyonlar.py: dipol, Yagi, sarmal, kart boyu
* fdtd_pcb.py: IFA ve yama, çevre etkisi, verim
* fdm_hat_dogrulama.py: hat empedansı
* İnce ağda 2,45 GHz yama 1 dakikada çözülür

## Sıfırdan bir PCB anteni: yedi adım

Bant ve hacim

Kart boyu, kasa, yön. Chu sınırıyla olabilirliği dene

Tür seç

IFA, çip, yama, dış anten

Formül

rfkit ile ilk ölçü: kol ≈ λ/4, L ≈ λg/2

Benzetim

Kart + kasa + pil. Kol boyunu tara

Prototip

Kolu 1-2 mm uzun bas, π ağı ve u.FL koy

Ölç, ayarla

VNA: kasa kapalı, el ve pil yerinde

Doğrula

OTA: verim, TRP/TIS; sahada menzil

**Geri dönüş**

Adım 6'da f₀ > %5 saparsa kolu düzelt; &lt; %5 ise ağla ayarla

## Derinlemesine

### Bu depodaki simülasyonları çalıştırmak

```bash
pip install -r requirements.txt
python ornekler/nec_simulasyonlar.py     # ~15 s: dipol, monopol, Yagi, sarmal, kart boyu
python ornekler/fdtd_pcb.py              # ~10 dk, gcc gerekir: IFA ve yama, çevre etkisi
python ornekler/fdm_hat_dogrulama.py     # mikroşerit / GCPW kontrolü
python ornekler/sekiller_grafik.py       # grafikleri yeniden üret
python ornekler/sekiller_cizim.py        # teknik çizimleri yeniden üret
```

### NEC2 ile kendi antenin (6 satır)

```python
import sys; sys.path.insert(0, "ornekler")
from nec_simulasyonlar import Model
m = Model()
kol = m.tel((0, 0, -0.0815), (0, 0, 0.0815), 41, 0.0005)   # 163 mm dipol, 1 mm çap
m.bitir(); m.besle(kol, 21)
f, z = m.tara(868, 868, 1)[0]
print(f, "MHz", complex(round(z.real, 1), round(z.imag, 1)), "ohm")   # ~72 + j0
```

### FDTD ile kendi IFA'n

```python
# çalıştırmak ~10 s sürer (gcc gerekir)
import sys; sys.path.insert(0, "ornekler")
from fdtd_pcb import ifa_kart, ozet
model, port = ifa_kart(kol=21.5, yuk=5.0, besl=5.5, W=26, L=40)
f, gamma = model.calistir(*port, ns=8)
print({k: round(float(v), 2) for k, v in ozet(f, gamma).items()})
```

### openEMS'e geçiş

Depodaki çözücü öğrenme amaçlıdır: 1. derece Mur sınırı, düzgün ağ, kayıpsız bakır. Ürün için [openEMS](https://www.openems.de) kur; aynı yapıyı `CSXCAD` ile tanımla, `AddLumpedPort`, `CreateNF2FFBox`, PML_8 kullan. Resmî *Simple Patch Antenna* örneğinden başla ve bu depodaki 2,45 GHz sonucuyla karşılaştır.

### Hangi araç, hangi soru

| Soru | Yeterli araç |
|---|---|
| 50 Ω kaç mm? | Üreticinin hesaplayıcısı, `rfkit.hat` |
| Yagi elemanlarını nasıl keserim? | 4nec2 (en iyileyici) |
| PCB IFA bu kasada kayar mı? | openEMS, CST, HFSS |
| Araç tavanında desen nasıl? | Feko |
| 77 GHz seri beslemeli dizi | HFSS ya da CST + üretici toleransı |
| PA yük-çekme ve harmonik | ADS, AWR |
| Ağ geçidini nereye koyayım? | Radio Mobile, CloudRF, SPLAT! |
| 7 elemanlı LTE eşlemesi | Optenni Lab, `scikit-rf` + `scipy.optimize` |

---

[← PCB ve yerleşim](12-pcb-ve-yerlesim.md) · [İçindekiler](../README.md#icindekiler) · [Ölçüm ve ayar →](14-olcum-ve-ayar.md)
