"""Temel RF hesapları: dB, dalga boyu, yol kaybı, link bütçesi, gürültü."""
import math

C0 = 299_792_458.0       # ışık hızı [m/s]
KB = 1.380649e-23        # Boltzmann [J/K]
MU0 = 4e-7 * math.pi     # [H/m]
EPS0 = 1 / (MU0 * C0**2)  # [F/m]


def dbm_w(dbm):
    """dBm -> watt"""
    return 10 ** (dbm / 10) / 1000


def w_dbm(w):
    """watt -> dBm"""
    return 10 * math.log10(w * 1000)


def dbuv_dbm(dbuv, z0=50.0):
    """dBµV -> dBm (50 ohm'da 0 dBm = 106.99 dBµV)"""
    return dbuv - 90 - 10 * math.log10(z0)


def dalga_boyu(f_hz, er_eff=1.0):
    """Dalga boyu [m]"""
    return C0 / (f_hz * math.sqrt(er_eff))


def fspl_db(d_m, f_hz):
    """Serbest uzay yol kaybı [dB]"""
    return 20 * math.log10(4 * math.pi * d_m * f_hz / C0)


def log_mesafe_kaybi_db(d_m, f_hz, n=2.7, d0=1.0, ek_db=0.0):
    """Log-mesafe modeli: PL(d0) + 10 n log10(d/d0) + ek kayıplar"""
    return fspl_db(d0, f_hz) + 10 * n * math.log10(d_m / d0) + ek_db


def iki_isin_kaybi_db(d_m, ht_m, hr_m):
    """İki ışınlı yer yansıması modeli, uzak bölge yaklaşıklığı (d >> kırılma mesafesi)"""
    return 40 * math.log10(d_m) - 20 * math.log10(ht_m * hr_m)


def kirilma_mesafesi(ht_m, hr_m, f_hz):
    """İki ışınlı modelde eğimin 20'den 40 dB/dekada geçtiği mesafe [m]"""
    return 4 * math.pi * ht_m * hr_m / dalga_boyu(f_hz)


def alinan_guc_dbm(ptx_dbm, gtx_dbi, grx_dbi, yol_kaybi_db, diger_kayip_db=0.0):
    return ptx_dbm + gtx_dbi + grx_dbi - yol_kaybi_db - diger_kayip_db


def gurultu_tabani_dbm(bw_hz, nf_db=0.0, t_k=290.0):
    """kTB + NF [dBm]"""
    return w_dbm(KB * t_k * bw_hz) + nf_db


def duyarlilik_dbm(bw_hz, nf_db, snr_db):
    return gurultu_tabani_dbm(bw_hz, nf_db) + snr_db


def menzil_m(izin_verilen_kayip_db, f_hz, n=2.0, d0=1.0):
    """İzin verilen toplam yol kaybından menzil [m]"""
    return d0 * 10 ** ((izin_verilen_kayip_db - fspl_db(d0, f_hz)) / (10 * n))


def fresnel_yaricap_m(d1_m, d2_m, f_hz, bolge=1):
    return math.sqrt(bolge * dalga_boyu(f_hz) * d1_m * d2_m / (d1_m + d2_m))


def radyo_ufku_km(h1_m, h2_m=0.0):
    """4/3 dünya yarıçapıyla radyo ufku [km]"""
    return 4.12 * (math.sqrt(h1_m) + math.sqrt(h2_m))


def nf_kaskad_db(katlar):
    """Friis: katlar = [(kazanc_db, nf_db), ...] sırayla girişten çıkışa"""
    f_top, g_top = 0.0, 1.0
    for i, (g_db, nf_db) in enumerate(katlar):
        f = 10 ** (nf_db / 10)
        f_top += f if i == 0 else (f - 1) / g_top
        g_top *= 10 ** (g_db / 10)
    return 10 * math.log10(f_top)


def iip3_kaskad_dbm(katlar):
    """katlar = [(kazanc_db, iip3_dbm), ...]"""
    ters, g = 0.0, 1.0
    for g_db, ip3 in katlar:
        ters += g / dbm_w(ip3)
        g *= 10 ** (g_db / 10)
    return w_dbm(1 / ters)


def shannon_bps(bw_hz, snr_db):
    return bw_hz * math.log2(1 + 10 ** (snr_db / 10))


def deri_kalinligi_m(f_hz, sigma=5.8e7, mur=1.0):
    return 1 / math.sqrt(math.pi * f_hz * MU0 * mur * sigma)


def uzak_alan_m(boyut_m, f_hz):
    """Fraunhofer mesafesi 2D²/λ [m]"""
    return 2 * boyut_m**2 / dalga_boyu(f_hz)


def eirp_erp(eirp_dbm):
    """EIRP -> ERP (yarım dalga dipole göre, -2.15 dB)"""
    return eirp_dbm - 2.15
