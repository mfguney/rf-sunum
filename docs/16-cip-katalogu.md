# 16. Çip kataloğu

SoC, modem, alıcı-verici ve ön uç: seçim ölçütleriyle.

[← Mevzuat, EMC ve güvenlik](15-mevzuat-emc-guvenlik.md) · [İçindekiler](../README.md#icindekiler) · [Örnek projeler →](17-ornek-projeler.md)

**Bu bölümde**

* 2,4 GHz çok protokollü SoC'ler
* Sub-GHz alıcı-verici ve LoRa çipleri
* Hücresel, GNSS, UWB ve NFC çipleri
* RF ön uç parçaları: kuvvetlendir, süz, anahtarla
* Anten, sentez ve koruma parçaları
* Hazır modül mü, çip mi
* Derinlemesine: formüller, kod ve ayrıntılar

---

## 2,4 GHz çok protokollü SoC'ler

| Çip | Çekirdek | Radyo | TX en çok / RX 1M | Öne çıkan |
|---|---|---|---|---|
| Nordic nRF54L15 | M33 128 MHz | BLE, 802.15.4, CS | +8 (CSP) / −96 dBm | RX 3,4 mA, TX 0 dBm 4,8 mA |
| Nordic nRF54LM20A | M33 128 MHz | BLE, 802.15.4, CS | +8 (CSP) / −96 dBm | Büyük bellek, USB, Matter |
| Nordic nRF52840 | M4F 64 MHz | BLE, 802.15.4, ANT | +8 / −95 dBm | Olgun, USB, bol örnek |
| TI CC2340R5 | M0+ 48 MHz | BLE, 802.15.4 | +8 / −96 dBm | Düşük maliyet |
| Silicon Labs EFR32MG24/BG24 | M33 78 MHz | BLE, 802.15.4, CS | +20 / −97 dBm | Tümleşik 20 dBm PA, yapay zekâ hızlandırıcı |
| ST STM32WBA55/65 | M33 100 MHz | BLE, 802.15.4 | +10 / −96 dBm | STM32 ekosistemi |
| Espressif ESP32-C6 | RISC-V 160 MHz | Wi-Fi 6 + BLE + 802.15.4 | +20 (Wi-Fi) | Tek çiple Matter |
| Espressif ESP32-C5 | RISC-V 240 MHz | Wi-Fi 6 2,4 + 5 GHz, BLE, 802.15.4 | +20 (Wi-Fi) | 5 GHz'li ilk ESP32 |
| Renesas DA14531 | M0+ | BLE | +2,5 / −94 dBm | En küçük, düğme pil |

## Sub-GHz alıcı-verici ve LoRa çipleri

| Çip | Bant | Modülasyon | TX en çok | Öne çıkan |
|---|---|---|---|---|
| Semtech SX1262 | 150-960 MHz | LoRa, (G)FSK | +22 dBm | RX 4,6 mA; LoRaWAN düğümünün standardı |
| Semtech LR1121 | 150-960 MHz, 2,4 GHz, S-bant | LoRa, FSK, LR-FHSS | +22 dBm | Çok bantlı, uydu |
| Semtech LR2021 | 150-960 MHz, 1,5-2,5 GHz | LoRa, FLRC 2,6 Mbit/s, FSK, OOK, O-QPSK | +22 / +12 dBm (2,4) | 4. nesil, çok protokol |
| ST STM32WLE5 / WL55 | 150-960 MHz | LoRa, FSK, BPSK | +22 dBm | Cortex-M4 + LoRa tek çip |
| TI CC1312R7 / CC1354P10 | sub-GHz (+2,4) | FSK, OOK, Wi-SUN, wM-Bus | +14 / +20 dBm | Sayaç ve Wi-SUN |
| TI CC1101 | 300-928 MHz | OOK, 2/4-FSK, MSK | +12 dBm | Eski ama yaygın |
| ST S2-LP | 413-479, 826-958 MHz | FSK, OOK, Sigfox | +16 dBm | RX 7 mA |
| Silicon Labs EFR32FG23 / ZG23 | 110-970 MHz | FSK, OOK, O-QPSK | +20 dBm | wM-Bus, Z-Wave, güvenli SoC |
| HopeRF CMT2300A | 127-1020 MHz | OOK, FSK | +20 dBm | Çok ucuz |
| Semtech SX1303 + SX1250 | 863-928 MHz | 8 kanal LoRa | ağ geçidi | Zaman damgası, düşük güç |

## Hücresel, GNSS, UWB ve NFC çipleri

| Sınıf | Çip / modül | Öne çıkan | Ne zaman |
|---|---|---|---|
| LTE-M / NB-IoT | Nordic nRF9151 (SiP) | Modem + M33 + GNSS, DECT NR+, NTN | Pilli takip, tek paket |
| LTE-M / NB-IoT | Quectel BG95, u-blox SARA-R5, Sequans GM02S | Geniş sertifika, AT komutu | Dış MCU ile |
| LTE Cat-1 bis | Quectel EG915U / EG916Q, SIMCom SIM7672 | Tek anten, her LTE ağı | 2G/3G yerine |
| 5G RedCap | Snapdragon X35, Quectel RG255C | Uzun ömürlü ağ | Kamera, endüstri |
| GNSS | u-blox MAX-M10S / ZED-F9P, Quectel LC29H, Unicore UM980 | Tek bant → RTK | Doğruluğa göre |
| UWB | Qorvo DW3110, QM33120W, QM35825 | SPI alıcı-verici → işlemcili SoC | RTLS, akıllı kilit |
| UWB | NXP SR150/SR250, NCJ29D6; ST64UWB | Güvenlik, radar, 802.15.4ab | Telefon, araç, yeni nesil |
| NFC okuyucu | ST25R3916B, NXP PN7160 / PN5190 | Yüksek güç, EMVCo | Ödeme, geçiş |
| NFC etiket | NTAG213/424, ST25DV | Pilsiz, I²C'li seçenek | Eşleştirme, parametre yazma |
| UHF RFID | Impinj E710, M830 | Uzun menzilli okuma | Lojistik |

## RF ön uç parçaları: kuvvetlendir, süz, anahtarla

| Parça | Örnekler | Seçim notu |
|---|---|---|
| Ön uç modülü (PA+LNA+anahtar) | 2,4 GHz: nRF21540, SKY66112-11, RFX2401C · 868/915: SKY66423-11 | Menzili 6-20 dB artırır; e.i.r.p. sınırını ve harmonikleri yeniden kontrol et |
| Düşük gürültülü yükselteç (LNA) | GNSS: MAX2659, BGA524N6 · geniş: SPF5189Z, PGA-103+, QPL9547 | Antene en yakın noktaya; önüne kablo koyma |
| Güç yükselteci (PA) | SE2435L, SKY65313, GVA-84+; GaN: CGH40010F | Harmonik filtresi, ısı yolu ve geri çekilme (OFDM'de 6-10 dB) |
| SAW / BAW filtre | 868 MHz SAW (B3xxx serisi), 2,4 GHz BAW: QPQ1907, 885071 | Hücresel ve Wi-Fi yan yana ise zorunlu; kayıp 1-2,5 dB |
| Balun ve tümleşik eşleme | Johanson 2450BM / 0868BM ailesi, ST BALF-, MLPF- serisi | Çipe özel parça seç; 6-10 parçayı tek parçaya indirir |
| RF anahtarı | SKY13351, PE4259, BGS12P2L6 | Çeşitleme anteni, TX/RX ayırma; yalıtım 20-30 dB |

## Anten, sentez ve koruma parçaları

| Parça | Örnekler | Seçim notu |
|---|---|---|
| Ayarlanabilir kondansatör / açıklık anahtarı | PE64906, BGSA14M2N10 | Telefon ve LTE cihazında bant ve el etkisine göre ayar |
| Çip anten | 2450AT18A100 (2,4 GHz), 0868AT43A0020 (868 MHz), Ignion NN02-224 (çok bant) | Üretici kartının boyutunu ve keep-out'unu birebir uygula |
| FPC ve hazır anten | Taoglas FXP73 (2,4), FXUB63 (hücresel), CGGBP serisi (GNSS) | Sertifika ve zaman kazandırır; metalden ≥ 10 mm uzak tut |
| Sentezleyici ve SDR | ADF4351, ADF5356, LMX2594, Si5351; AD9361, ADRV9002, LMS7002M | Faz gürültüsü ve sapkın (spur) kontrolü |
| ESD koruma | PESD5V0-, ESD131-B1-W0201, ESD0P2RF | Kapasite ≤ 0,2-0,3 pF seç |
| Kristal / TCXO | NX2016SA, ECS-TXO; LoRa BW &lt; 62,5 kHz ve GNSS'te TCXO | ±10 ppm @ 868 MHz = ±8,7 kHz kayma |

## Hazır modül mü, çip mi

| Ölçüt | Sertifikalı modül | Çip üstü tasarım (chip-down) |
|---|---|---|
| İlk ürün süresi | haftalar | aylar |
| RF bilgisi | az | yüksek |
| Sertifika | çoğu hazır, yalnız ürün testi | tam radyo testleri |
| Birim maliyet | yüksek | düşük (≈ 10-50 bin adet üstünde kazandırır) |
| Boyut | modül + boş alan | esnek |
| Anten özgürlüğü | listedeki antenler | tam |
| Tedarik riski | tek kaynak | tek kaynak çip, esnek pasif |

**Öneri**

10.000 adedin altında modülle başla: ESP32-C6-WROOM, nRF54L15 modülleri, RAK/Seeed LoRa modülleri. Şemayı, ileride çipe geçecek biçimde düzenle.

## Derinlemesine

### Çip seçim puanlaması

Ağırlıkları projene göre değiştir, 1-5 arası puanla:

| Ölçüt | Ağırlık (pilli sensör) | Ağırlık (ağ geçidi) |
|---|---|---|
| Uyku + RX akımı | 5 | 1 |
| Duyarlılık ve TX gücü | 3 | 4 |
| Yazılım yığını ve belgeler | 5 | 4 |
| Bellek (OTA için 2 imaj) | 4 | 3 |
| Tedarik ömrü (≥ 10 yıl) | 4 | 4 |
| Birim fiyat | 4 | 2 |
| Referans kart ve anten notu | 4 | 3 |

### Veri sayfasında nereye bakmalı

* **Duyarlılık:** hangi veri hızı, PER ve sıcaklıkta? DC-DC açıkken mi?
* **RX akımı:** 3 V'ta mı 1,8 V'ta mı, işlemci dahil mi?
* **Seçicilik/körleşme:** ±2 MHz ve ±10 MHz değerleri; kalabalık ortamda duyarlılıktan önemlidir.
* **Kristal:** iç yük kondansatörü var mı, ilk açılış süresi ne kadar?
* **Eşleme:** tümleşik balun var mı, kaç dış parça gerekiyor?

> Tablodaki değerler üretici ürün sayfaları ve veri sayfalarından derlenmiştir ve yuvarlanmıştır. Tasarım kararından önce son sürüm veri sayfasını kontrol et; özellikle yeni ailelerde (nRF54L, LR20xx, ST64UWB) değerler revizyonla değişir.

---

[← Mevzuat, EMC ve güvenlik](15-mevzuat-emc-guvenlik.md) · [İçindekiler](../README.md#icindekiler) · [Örnek projeler →](17-ornek-projeler.md)
