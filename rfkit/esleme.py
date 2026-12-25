"""Empedans eşleme: Γ, VSWR, L-ağı, π-ağı, çeyrek dalga."""
import cmath
import math


def gamma(zl, z0=50.0):
    return (zl - z0) / (zl + z0)


def vswr(g):
    m = abs(g)
    return (1 + m) / (1 - m)


def geri_donus_kaybi_db(g):
    return -20 * math.log10(abs(g))


def uyumsuzluk_kaybi_db(g):
    return -10 * math.log10(1 - abs(g) ** 2)


def vswr_gamma(s):
    return (s - 1) / (s + 1)


def _eleman_seri(x, f):
    w = 2 * math.pi * f
    return ("L", x / w) if x > 0 else ("C", -1 / (w * x))


def _eleman_sont(b, f):
    w = 2 * math.pi * f
    return ("C", b / w) if b > 0 else ("L", -1 / (w * b))


def l_agi(zl, f_hz, z0=50.0):
    """
    Karmaşık yükü z0'a getiren tüm iki elemanlı L-ağları.
    Döner: [{'yapi': 'sont-yuk'|'seri-yuk', 'seri': (tip, deger), 'sont': (tip, deger)}]
    'sont-yuk': şönt eleman yük tarafında, seri eleman kaynak tarafında.
    'seri-yuk': seri eleman yük tarafında, şönt eleman kaynak tarafında.
    Değerler SI (H, F).
    """
    r, x = zl.real, zl.imag
    out = []
    # şönt yük tarafında: Re(Y) = g <= 1/z0 olmalı
    y = 1 / zl
    g, b = y.real, y.imag
    if 0 < g < 1 / z0:
        for s in (1, -1):
            bt = s * math.sqrt(g / z0 - g * g)      # toplam süseptans
            zy = 1 / complex(g, bt)
            out.append(dict(yapi="sont-yuk", sont=_eleman_sont(bt - b, f_hz), seri=_eleman_seri(-zy.imag, f_hz)))
    # seri yük tarafında: Re(Z) = r <= z0 olmalı
    if 0 < r < z0:
        for s in (1, -1):
            xt = s * math.sqrt(r * z0 - r * r)
            yy = 1 / complex(r, xt)
            out.append(dict(yapi="seri-yuk", seri=_eleman_seri(xt - x, f_hz), sont=_eleman_sont(-yy.imag, f_hz)))
    return out


def eleman_z(el, f_hz, q=None):
    """Eleman empedansı; q verilirse kayıplı"""
    tip, v = el
    w = 2 * math.pi * f_hz
    xl = w * v if tip == "L" else -1 / (w * v)
    return complex(abs(xl) / q if q else 0.0, xl)


def l_agi_giris(zl, cozum, f_hz, q_l=None, q_c=None):
    """Bir L-ağı çözümünün giriş empedansı (doğrulama ve bant genişliği için)"""
    qs = lambda el: q_l if el[0] == "L" else q_c
    zs = eleman_z(cozum["seri"], f_hz, qs(cozum["seri"]))
    zp = eleman_z(cozum["sont"], f_hz, qs(cozum["sont"]))
    if cozum["yapi"] == "sont-yuk":
        return zs + 1 / (1 / zl + 1 / zp)
    return 1 / (1 / (zl + zs) + 1 / zp)


def pi_agi(rs, rl, f_hz, q):
    """Reel uçlar için alçak geçiren π-ağı. Döner: (C1, L, C2) SI. q > sqrt(Rmax/Rmin - 1)"""
    rmax, rmin = max(rs, rl), min(rs, rl)
    if q <= math.sqrt(rmax / rmin - 1):
        raise ValueError("Q yetersiz")
    rv = rmax / (1 + q * q)
    w = 2 * math.pi * f_hz
    q1, q2 = math.sqrt(rs / rv - 1), math.sqrt(rl / rv - 1)
    return q1 / rs / w, (q1 + q2) * rv / w, q2 / rl / w


def ceyrek_dalga_z(z0, rl):
    return math.sqrt(z0 * rl)


def bode_fano_gamma(q, kesirli_bw):
    """RC/RL tipi yükte, sınırsız elemanla bile ulaşılabilecek en küçük |Γ|: exp(-π/(Q·FBW))"""
    return math.exp(-math.pi / (q * kesirli_bw))


def polar(g):
    return abs(g), math.degrees(cmath.phase(g))
