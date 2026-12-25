"""Anten ön boyutlandırma formülleri. Sonuçlar başlangıç değeridir; simülasyon + VNA ile ayarlanır."""
import math
from .temel import C0, MU0, EPS0, dalga_boyu


def yarim_dalga_dipol_mm(f_hz, k=0.95):
    """Uç etkisi düzeltmeli toplam dipol boyu [mm]"""
    return k * dalga_boyu(f_hz) / 2 * 1000


def ceyrek_dalga_monopol_mm(f_hz, k=0.95):
    return k * dalga_boyu(f_hz) / 4 * 1000


def yama(f_hz, er, h_m):
    """Dikdörtgen mikroşerit yama (iletim hattı modeli). Döner: dict (W, L [m], eps_eff, Rin_kenar, inset50 [m])"""
    lam = dalga_boyu(f_hz)
    W = lam / 2 * math.sqrt(2 / (er + 1))
    ee = (er + 1) / 2 + (er - 1) / 2 / math.sqrt(1 + 12 * h_m / W)
    dL = 0.412 * h_m * (ee + 0.3) * (W / h_m + 0.264) / ((ee - 0.258) * (W / h_m + 0.8))
    L = lam / (2 * math.sqrt(ee)) - 2 * dL
    k0 = 2 * math.pi / lam
    G1 = _entegre(lambda th: (math.sin(k0 * W / 2 * math.cos(th)) / math.cos(th)) ** 2 * math.sin(th) ** 3) / (120 * math.pi**2)
    G12 = _entegre(lambda th: (math.sin(k0 * W / 2 * math.cos(th)) / math.cos(th)) ** 2
                   * _j0(k0 * L * math.sin(th)) * math.sin(th) ** 3) / (120 * math.pi**2)
    Rin = 1 / (2 * (G1 + G12))
    y0 = L / math.pi * math.acos(math.sqrt(50 / Rin)) if Rin > 50 else 0.0
    return dict(W=W, L=L, eps_eff=ee, Rin=Rin, inset50=y0)


def _entegre(f, n=2000):
    h = math.pi / n
    return sum(f((i + 0.5) * h) for i in range(n)) * h


def _j0(x):
    n = 200
    return sum(math.cos(x * math.sin((i + 0.5) * math.pi / n)) for i in range(n)) / n


def sarmal_eksenel(f_hz, n, c_lam=1.0, s_lam=0.25):
    """Eksenel mod sarmal (Kraus). Döner: (kazanç dBi - iyimser üst sınır, HPBW derece, R ohm, çap m)"""
    g = 15 * c_lam**2 * n * s_lam
    return 10 * math.log10(g), 52 / (c_lam * math.sqrt(n * s_lam)), 140 * c_lam, c_lam * dalga_boyu(f_hz) / math.pi


def parabol_kazanc_dbi(d_m, f_hz, verim=0.6):
    return 10 * math.log10(verim * (math.pi * d_m / dalga_boyu(f_hz)) ** 2)


def parabol_hpbw_derece(d_m, f_hz):
    return 70 * dalga_boyu(f_hz) / d_m


def aciklik_kazanc_dbi(alan_m2, f_hz, verim=0.6):
    return 10 * math.log10(4 * math.pi * verim * alan_m2 / dalga_boyu(f_hz) ** 2)


def etkin_alan_m2(g_dbi, f_hz):
    return 10 ** (g_dbi / 10) * dalga_boyu(f_hz) ** 2 / (4 * math.pi)


def kucuk_halka_rrad(alan_m2, f_hz, n=1):
    """Küçük halka ışıma direnci [ohm]"""
    return 31171 * (n * alan_m2 / dalga_boyu(f_hz) ** 2) ** 2


def chu_q(a_m, f_hz, verim=1.0):
    """a yarıçaplı küre içindeki lineer polarize antenin en düşük Q'su (McLean)"""
    ka = 2 * math.pi * a_m / dalga_boyu(f_hz)
    return verim * (1 / ka**3 + 1 / ka)


def chu_bw(a_m, f_hz, verim=1.0, s=2.0):
    """VSWR<=s için ulaşılabilecek en büyük kesirli bant genişliği (tek rezonans)"""
    return (s - 1) / (chu_q(a_m, f_hz, verim) * math.sqrt(s))


def nfc_bobin_uh(dis_mm, ic_mm, n, k1=2.34, k2=2.75):
    """Kare düzlemsel bobin endüktansı [µH] (Mohan, değiştirilmiş Wheeler)"""
    da = (dis_mm + ic_mm) / 2 * 1e-3
    fi = (dis_mm - ic_mm) / (dis_mm + ic_mm)
    return k1 * MU0 * n * n * da / (1 + k2 * fi) * 1e6


def rezonans_c_pf(l_uh, f_hz):
    return 1 / ((2 * math.pi * f_hz) ** 2 * l_uh * 1e-6) * 1e12


def dizi_faktoru(n, d_lam, theta_deg, tarama_deg=0.0):
    """Düzgün lineer dizi, normalize |AF|"""
    psi = 2 * math.pi * d_lam * (math.sin(math.radians(theta_deg)) - math.sin(math.radians(tarama_deg)))
    s = math.sin(psi / 2)
    return 1.0 if abs(s) < 1e-9 else abs(math.sin(n * psi / 2) / (n * s))


def izgara_lobu_siniri(tarama_deg):
    """Izgara lobu çıkmaması için en büyük eleman aralığı d/λ"""
    return 1 / (1 + abs(math.sin(math.radians(tarama_deg))))


def dalga_kilavuzu_fc(a_m):
    """Dikdörtgen kılavuz TE10 kesim frekansı [Hz]"""
    return C0 / (2 * a_m)


def yama_kapasite(w, l, h, er):
    return EPS0 * er * w * l / h
