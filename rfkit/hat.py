"""PCB iletim hatları: mikroşerit, şerit hat, topraklı eş düzlemsel (GCPW), via."""
import math
from .temel import C0, deri_kalinligi_m


def mikroserit(w, h, er, t=0.0):
    """Hammerstad-Jensen. w, h, t aynı birimde. Döner: (Z0 [ohm], eps_eff)"""
    u = w / h
    if t > 0:
        tt = t / h
        du1 = tt / math.pi * math.log(1 + 4 * math.e / (tt / math.tanh(math.sqrt(6.517 * u)) ** 2))
        dur = 0.5 * (1 + 1 / math.cosh(math.sqrt(er - 1))) * du1
        u1, ur = u + du1, u + dur
    else:
        u1 = ur = u

    def z01(x):
        fu = 6 + (2 * math.pi - 6) * math.exp(-(30.666 / x) ** 0.7528)
        return 60 * math.log(fu / x + math.sqrt(1 + (2 / x) ** 2))

    a = 1 + math.log((ur**4 + (ur / 52) ** 2) / (ur**4 + 0.432)) / 49 + math.log(1 + (ur / 18.1) ** 3) / 18.7
    b = 0.564 * ((er - 0.9) / (er + 3)) ** 0.053
    ee = (er + 1) / 2 + (er - 1) / 2 * (1 + 10 / ur) ** (-a * b)
    z0 = z01(ur) / math.sqrt(ee)
    ee_t = ee * (z01(u1) / z01(ur)) ** 2
    return z0, ee_t


def mikroserit_genislik(z0, h, er, t=0.0):
    """İstenen Z0 için genişlik (ikiye bölme)"""
    lo, hi = 0.02 * h, 30 * h
    for _ in range(80):
        m = (lo + hi) / 2
        if mikroserit(m, h, er, t)[0] > z0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def _K_oran(k):
    """K(k)/K'(k) - AGM ile tam eliptik integral oranı"""
    def K(m):
        a, b = 1.0, math.sqrt(1 - m * m)
        while abs(a - b) > 1e-13:
            a, b = (a + b) / 2, math.sqrt(a * b)
        return math.pi / (2 * a)
    return K(k) / K(math.sqrt(1 - k * k))


def gcpw(w, s, h, er):
    """Topraklı eş düzlemsel hat (bakır kalınlığı ihmal). w: iz, s: boşluk, h: dielektrik"""
    a, b = w / 2, w / 2 + s
    k = a / b
    k1 = math.tanh(math.pi * a / (2 * h)) / math.tanh(math.pi * b / (2 * h))
    r, r1 = _K_oran(k), _K_oran(k1)
    ee = (r + er * r1) / (r + r1)
    return 60 * math.pi / math.sqrt(ee) / (r + r1), ee


def gcpw_genislik(z0, s, h, er):
    lo, hi = 0.01 * h, 30 * h
    for _ in range(80):
        m = (lo + hi) / 2
        if gcpw(m, s, h, er)[0] > z0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def serit_hat(w, b, er):
    """Simetrik şerit hat (t=0). b: iki toprak düzlemi arası. Döner: Z0 [ohm]"""
    k = 1 / math.cosh(math.pi * w / (2 * b))
    return 30 * math.pi / math.sqrt(er) * _K_oran(k)


def dielektrik_kayip_db_m(f_hz, er, ee, tand):
    """Mikroşerit dielektrik kaybı [dB/m]"""
    k0 = 2 * math.pi * f_hz / C0
    return 8.686 * k0 * er * (ee - 1) * tand / (2 * math.sqrt(ee) * (er - 1))


def iletken_kayip_db_m(f_hz, w_m, z0, sigma=5.8e7):
    """Mikroşerit iletken kaybı, düzgün akım kabulü [dB/m] (pürüzsüz bakır)"""
    rs = 1 / (sigma * deri_kalinligi_m(f_hz, sigma))
    return 8.686 * rs / (z0 * w_m)


def via_enduktans_nh(h_mm, d_mm):
    """Tek via endüktansı [nH]: 0.2 h (ln(4h/d) + 1)"""
    return 0.2 * h_mm * (math.log(4 * h_mm / d_mm) + 1)


def dikis_via_araligi_mm(f_max_hz, er_eff, bolen=20):
    """Dikiş via aralığı üst sınırı: λg/bolen [mm]"""
    return C0 / (f_max_hz * math.sqrt(er_eff)) / bolen * 1000
