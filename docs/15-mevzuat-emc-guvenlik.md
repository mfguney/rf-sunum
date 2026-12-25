# 15. Mevzuat, EMC ve güvenlik

Ürünü satabilmek: güç sınırları, sertifika, SAR ve siber güvenlik.

[← Ölçüm ve ayar](14-olcum-ve-ayar.md) · [İçindekiler](../README.md#icindekiler) · [Çip kataloğu →](16-cip-katalogu.md)

**Bu bölümde**

* Türkiye ve Avrupa'da lisanssız sınırlar
* ABD ve dünya: aynı ürün, farklı kural
* Sertifikasyon yol haritası
* Kablosuz güvenlik: radyo katmanında başlar
* Derinlemesine: formüller, kod ve ayrıntılar

---

## Türkiye ve Avrupa'da lisanssız sınırlar

| Bant | En yüksek güç | Ek koşul | Standart |
|---|---|---|---|
| 433,05-434,79 MHz | 10 mW e.r.p. | ≤ %10 görev çevrimi | EN 300 220 |
| 865-868 / 868-868,6 MHz | 25 mW e.r.p. | ≤ %1 ya da LBT + AFA | EN 300 220 |
| 868,7-869,2 MHz | 25 mW e.r.p. | ≤ %0,1 ya da LBT + AFA | EN 300 220 |
| 869,4-869,65 MHz | 500 mW e.r.p. | ≤ %10 ya da LBT + AFA | EN 300 220 |
| 865-868 MHz (UHF RFID) | 2 W e.r.p. | belirli kanallar, ≤ 200 kHz | EN 302 208 |
| 2400-2483,5 MHz | 100 mW e.i.r.p. | geniş bant, uyarlamalı erişim | EN 300 328 |
| 5945-6425 MHz | 23 dBm iç mekân; 14 dBm iç/dış | yoğunluk sınırı | EN 303 687 |
| 6-8,5 GHz UWB | −41,3 dBm/MHz ort., 0 dBm/50 MHz tepe | uygulamaya göre | EN 302 065 |
| 76-77 GHz oto radarı | 55 dBm tepe e.i.r.p. | kara aracı | EN 301 091 |

> Kaynak: BTK Frekans Tahsisinden Muaf Telsiz Cihaz ve Sistemlerine İlişkin Teknik Ölçütler (2022/İK-SYD/245 ve 2026 güncellemesi), ERC/REC 70-03 (Şubat 2025). Sınıra yakın tasarımda güncel metni esas al.

## ABD ve dünya: aynı ürün, farklı kural

| Konu | AB / Türkiye | ABD (FCC) | Tasarıma etkisi |
|---|---|---|---|
| Sub-GHz | 863-870 MHz, görev çevrimi | 902-928 MHz, 1 W + FHSS ya da ≥ 500 kHz | İki eşleme ve SAW, iki sürüm |
| 2,4 GHz | 20 dBm e.i.r.p. | 30 dBm + 6 dBi anten | Yazılımda bölge tablosu |
| 5 GHz DFS | 5250-5350, 5470-5725 | aynı, farklı desen | Radar algılama testi |
| 433 MHz | 10 mW | Part 15.231: aralıklı, düşük alan | ABD'de 315/915 tercih et |
| UWB | 6-8,5 GHz | 3,1-10,6 GHz | Kanal 9 ortak payda |
| Anten değişimi | Üretici sorumluluğu | Aynı tür ve ≤ kazanç değilse yeniden test | Modül anten listesine uy |
| Modül sertifikası | RED sorumluluğu üründe kalır | Modüler onay FCC ID ile taşınır | Yine de ışıma testi gerekir |

## Sertifikasyon yol haritası

**CE / RED**

* Madde 3.1a: sağlık ve güvenlik (EN 62368-1, EN 62479/62311)
* 3.1b: EMC (EN 301 489)
* 3.2: spektrum (EN 300 xxx)
* 3.3 d-e-f: siber güvenlik

**Siber güvenlik**

* EN 18031-1/-2/-3, 1 Ağustos 2025'ten beri geçerli
* Varsayılan ortak parola yok
* Güvenli güncelleme, şifreli iletişim
* AB pazarı ve gümrük birliği için planla

**Teknoloji lisansları**

* Bluetooth SIG kaydı (DN)
* Wi-Fi Alliance, Thread, CSA (Matter/Zigbee)
* LoRa Alliance, FiRa
* GCF/PTCRB + operatör (hücresel)

| Ön test (kendi masanda) | Araç | Tipik kusur | Çözüm |
|---|---|---|---|
| Harmonik (2f-5f) | tinySA Ultra+ + zayıflatıcı | 868 MHz'in 2.-3. harmoniği | π ağını alçak geçirene çevir, SAW ekle |
| Bant kenarı | Spektrum analizörü | Kanal 1 ve 11/13'te taşma | Kenar kanalda gücü 2-3 dB düşür |
| Işıma (30 MHz - 6 GHz) | Yakın alan probu | DC-DC ve kablo | Yerleşim, RC söndürücü, ortak kip bobini |
| SAR / maruziyet | EN 62479: ≤ 20 mW muaf | Hücresel, güçlü Wi-Fi | Yakınlık sensörüyle güç azaltma |

## Kablosuz güvenlik: radyo katmanında başlar

| Saldırı | Hedef | Nasıl | Savunma |
|---|---|---|---|
| Tekrar oynatma | 433/868 MHz kumanda | Sabit kodu kaydedip yeniden yayma | Kayan kod ya da AES-CMAC + sayaç |
| Röle | Araç ve kapı anahtarı | Sinyali uzağa taşıma | UWB (STS) ya da Channel Sounding mesafe sınırı |
| Dinleme | Şifresiz telemetri | SDR ile demodülasyon | Uygulama katmanında AEAD (AES-CCM/GCM) |
| Karıştırma | Alarm, GNSS | Dar ya da geniş bant gürültü | Algıla ve bildir, yedek bant, kablolu yol |
| Aldatma | GNSS, ADS-B, AIS | Sahte mesaj | OSNMA, çoklu kaynak tutarlılığı |
| Kopyalama | 125 kHz, MIFARE Classic kart | Kimlik okuma | DESFire EV3, NTAG424 DNA gibi karşılıklı doğrulama |
| Eşleşme araya girme | BLE Just Works | Kurulum anında | LE Secure Connections + sayı karşılaştırma ya da NFC |

## Derinlemesine

### e.r.p. hesabı örneği

868,3 MHz'de sınır 25 mW e.r.p. = 14 dBm e.r.p. = 16,15 dBm e.i.r.p.

| Anten | Kablo kaybı | İzin verilen TX gücü |
|---|---|---|
| 2,15 dBi kamçı | 0 dB | 14,0 dBm |
| −1 dBi çip anten | 0 dB | 17,1 dBm |
| 6 dBi kolinear | 1 dB | 11,1 dBm |
| 12 dBi Yagi | 1 dB | 5,1 dBm |

```python
def izin_tx_dbm(erp_sinir_dbm, kazanc_dbi, kablo_db=0):
    return erp_sinir_dbm + 2.15 - kazanc_dbi + kablo_db
print([round(izin_tx_dbm(14, g, k), 1) for g, k in ((2.15, 0), (-1, 0), (6, 1), (12, 1))])
```

### Görev çevrimi

%1, herhangi bir 1 saatlik pencerede toplam 36 s verici süresidir. LoRaWAN'da onay ve katılım mesajları da sayılır. LBT + AFA kullanan cihaz için sınır farklı uygulanır; ayrıntı EN 300 220-2'dedir.

### Türkiye

* Lisanssız cihazların teknik sınırları BTK'nın **Frekans Tahsisinden Muaf Telsiz Cihaz ve Sistemlerine İlişkin Teknik Ölçütler** belgesindedir (2022/İK-SYD/245 sayılı karar, 2026 güncellemesiyle).
* Telsiz Ekipmanları Yönetmeliği, AB'nin 2014/53/EU (RED) yönergesiyle uyumludur; CE işareti ve teknik dosya istenir.
* Bu bölüm hukuki danışmanlık değildir. Piyasaya sürmeden önce güncel metni ve akredite laboratuvarın görüşünü al.

### Yaygın ışıma sorunları

| Frekans | Kaynak | Çözüm |
|---|---|---|
| 1736 / 2604 MHz | 868 MHz PA harmonikleri | alçak geçiren π, SAW, PA beslemesi |
| 4,8 / 7,2 GHz | 2,4 GHz harmonikleri | balun yerleşimi, 0,5-1 pF şönt, ekran kutusu |
| 30-300 MHz geniş tepe | DC-DC + kablo | giriş filtresi, ortak kip bobini, spread spectrum saat |
| 32/40 MHz katları | kristal ve GPIO | saat hattı kısa, seri 22-33 Ω |

---

[← Ölçüm ve ayar](14-olcum-ve-ayar.md) · [İçindekiler](../README.md#icindekiler) · [Çip kataloğu →](16-cip-katalogu.md)
