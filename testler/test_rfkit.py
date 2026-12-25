"""Bilinen referans değerlerle doğrulama:  python -m pytest testler"""
import math
import pytest
from rfkit import temel as t, hat as h, esleme as e, anten as a, radar as r, lora as l


def yak(x, y, tol): assert abs(x - y) <= tol, (x, y)


def test_db():
    yak(t.w_dbm(1), 30, 1e-9); yak(t.dbm_w(20), 0.1, 1e-12); yak(t.dbuv_dbm(106.99), 0, 0.01)


def test_fspl():
    # klasik form: 32.44 + 20log d(km) + 20log f(MHz)
    yak(t.fspl_db(1000, 868e6), 32.45 + 20 * math.log10(868), 0.02)
    yak(t.fspl_db(1, 2.4e9), 40.05, 0.05)


def test_gurultu():
    yak(t.gurultu_tabani_dbm(1), -173.98, 0.01)
    yak(t.gurultu_tabani_dbm(125e3, 6), -117.0, 0.1)


def test_nf_kaskad():
    # el hesabı: 1.585 + 0.259/0.631 + 5.31/(0.631*31.6) = 2.261 -> 3.54 dB
    yak(t.nf_kaskad_db([(-2, 2), (15, 1), (-8, 8)]), 3.54, 0.02)


def test_deri():
    yak(t.deri_kalinligi_m(1e9) * 1e6, 2.09, 0.02)


def test_mikroserit():
    # er=4.4, h=1.6 mm, w=3.0 mm civarı 50 ohm (bilinen)
    yak(h.mikroserit(3.06, 1.6, 4.4)[0], 50, 1.0)
    # alümina w/h=1, er=9.8 -> ~49.3 ohm (Hammerstad)
    yak(h.mikroserit(1, 1, 9.8)[0], 49.3, 1.0)


def test_serit_hat():
    # er=1, w/b=1.44 civarı 50 ohm (hava)
    yak(h.serit_hat(1.44, 1, 1), 50, 1.0)


def test_gcpw():
    # bağımsız 2B sonlu fark çözümü (ornekler/fdm_hat_dogrulama.py), bakır ~0: 49.6 ve 51.9 ohm
    yak(h.gcpw(1.0, 0.15, 1.6, 4.4)[0], 49.6, 2.0)
    yak(h.gcpw(0.34, 0.2, 0.21, 4.2)[0], 51.9, 2.6)


def test_l_agi():
    for zl in (complex(15, -40), complex(120, 60), complex(25, 10)):
        coz = e.l_agi(zl, 2.45e9)
        assert coz
        for c in coz:
            z = e.l_agi_giris(zl, c, 2.45e9)
            yak(z.real, 50, 1e-6); yak(z.imag, 0, 1e-6)


def test_vswr():
    g = e.vswr_gamma(2)
    yak(e.geri_donus_kaybi_db(g), 9.54, 0.01); yak(e.uyumsuzluk_kaybi_db(g), 0.51, 0.01)


def test_yama():
    # Balanis Örnek 14.1: 10 GHz, er=2.2, h=1.588 mm -> W=11.86, L=9.06 mm
    p = a.yama(10e9, 2.2, 1.588e-3)
    yak(p["W"] * 1000, 11.86, 0.03); yak(p["L"] * 1000, 9.06, 0.06)
    # Balanis Örnek 14.2: Rin(karşılıklı etkileşimle) ~ 228 ohm
    yak(p["Rin"], 228.35, 6)


def test_parabol():
    yak(a.parabol_kazanc_dbi(0.6, 12e9), 35.3, 0.2)


def test_radar():
    yak(r.menzil_cozunurlugu_m(4e9) * 100, 3.75, 0.01)
    yak(r.doppler_hz(1, 24.125e9), 160.9, 0.2)


def test_lora():
    # Semtech hesaplayıcı: SF7/125k/4-5, 8 önsöz, 20 bayt, CRC, açık başlık = 56.58 ms
    yak(l.havada_kalma_s(20, 7) * 1000, 56.58, 0.1)
    yak(l.havada_kalma_s(20, 12) * 1000, 1318.9, 1)
    yak(l.duyarlilik(12), -137, 0.3)


def test_fresnel():
    yak(t.fresnel_yaricap_m(500, 500, 2.4e9), 5.59, 0.02)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
