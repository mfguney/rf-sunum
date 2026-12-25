"""NEC2 (moment yöntemi) ile gerçek anten simülasyonları.
Kurulum: pip install PyNEC numpy      Kullanım: python ornekler/nec_simulasyonlar.py
Çıktı: veri/nec_sonuclar.json (sekiller.py bunu okur)"""
import json, math, pathlib, sys
import numpy as np
from PyNEC import nec_context
KOK = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK))
C = 299.792458  # m·MHz


class Model:
    def __init__(self):
        self.c = nec_context(); self.g = self.c.get_geometry(); self.tag = 0

    def tel(self, p, q, n, r):
        self.tag += 1
        self.g.wire(self.tag, int(n), *map(float, p), *map(float, q), float(r), 1.0, 1.0)
        return self.tag

    def bitir(self, toprak=0):
        self.c.geometry_complete(toprak)
        if toprak:
            self.c.gn_card(1, 0, 0, 0, 0, 0, 0, 0)
        return self

    def bakir(self):
        self.c.ld_card(5, 0, 0, 0, 5.8e7, 0, 0)

    def besle(self, tag, seg):
        self.c.ex_card(0, tag, seg, 0, 1.0, 0, 0, 0, 0, 0)

    def tara(self, f0, f1, n):
        df = (f1 - f0) / max(n - 1, 1)
        self.c.fr_card(0, n, f0, df)
        self.c.rp_card(0, 1, 1, 0, 0, 0, 0, 90, 0, 0, 0, 0, 0)
        return [(f0 + i * df, complex(np.ravel(self.c.get_input_parameters(i).get_impedance())[0])) for i in range(n)]

    def desen(self, f, toprak=False, adim=3):
        self.c.fr_card(0, 1, f, 0)
        nt = (90 if toprak else 180) // adim + 1; nph = 360 // adim + 1
        self.c.rp_card(0, nt, nph, 0, 0, 0, 0, 0, 0, adim, adim, 0, 0)
        g = self.c.get_radiation_pattern(0).get_gain().reshape(nt, nph)
        return g


def s11(z, z0=50):
    return 20 * math.log10(max(abs((z - z0) / (z + z0)), 1e-6))


def bant(tarama, z0=50, esik=-10):
    """-10 dB bandını [MHz] bul (en geniş sürekli aralık)"""
    eniyi, bas = (0, 0, 0), None
    for f, z in tarama + [(tarama[-1][0], complex(1e9, 0))]:
        if s11(z, z0) <= esik:
            bas = bas or f; son = f
        elif bas:
            if son - bas >= eniyi[0]: eniyi = (son - bas, bas, son)
            bas = None
    return eniyi


def dipol(L, r=0.0005, seg=41):
    m = Model(); t = m.tel((0, 0, -L / 2), (0, 0, L / 2), seg, r); m.bitir(); m.besle(t, seg // 2 + 1); return m


def monopol(L, r=0.0005, seg=21):
    m = Model(); t = m.tel((0, 0, 0), (0, 0, L), seg, r); m.bitir(1); m.besle(t, 1); return m


def yagi(f, eleman_lam, konum_lam, r=0.002, seg=21):
    lam = C / f; m = Model()
    for i, (l, x) in enumerate(zip(eleman_lam, konum_lam)):
        t = m.tel((x * lam, -l * lam / 2, 0), (x * lam, l * lam / 2, 0), seg, r)
        if i == 1: bes = t
    m.bitir(); m.besle(bes, seg // 2 + 1); return m


def sarmal(f, n_tur, c_lam=1.0, s_lam=0.23, seg_tur=24):
    lam = C / f; R = c_lam * lam / (2 * math.pi); S = s_lam * lam
    m = Model(); p = (R, 0, 0); q = (R, 0, 0.02 * lam); bes = m.tel(p, q, 1, 0.0008)
    N = n_tur * seg_tur; prev = q
    for i in range(1, N + 1):
        a = 2 * math.pi * i / seg_tur
        q = (R * math.cos(a), R * math.sin(a), 0.02 * lam + S * i / seg_tur)
        m.tel(prev, q, 1, 0.0008); prev = q
    m.bitir(1); m.besle(bes, 1); return m


def pcb_izgara(m, L, W, a, r):
    """Toprak düzlemini tel ızgarayla modelle. y: 0..-L, x: ±W/2, düğümler a aralıklı"""
    nx, ny = round(W / a), round(L / a)
    for i in range(nx + 1):
        for j in range(ny):
            m.tel((-W / 2 + i * a, -j * a, 0), (-W / 2 + i * a, -(j + 1) * a, 0), 1, r)
    for j in range(ny + 1):
        for i in range(nx):
            m.tel((-W / 2 + i * a, -j * a, 0), (-W / 2 + (i + 1) * a, -j * a, 0), 1, r)


def pcb_monopol(L_gnd, W=0.04, a=0.01, L_ant=0.08, x0=0.0, r=0.0016):
    """Kartın kısa kenarından düzlem doğrultusunda çıkan çeyrek dalga tel monopol"""
    m = Model(); pcb_izgara(m, L_gnd, W, a, r)
    t = m.tel((x0, 0, 0), (x0, L_ant, 0), max(int(L_ant / 0.005), 5), 0.0005)
    m.bitir(); m.besle(t, 1); return m


def ifa(f_h, f_len, f_feed, L_gnd=0.05, W=0.03, a=0.005, r=0.0008, rt=0.0004):
    """Hava ortamında ters-F anten: kısa devre x=-W/2'de, kol +x yönünde"""
    m = Model(); pcb_izgara(m, L_gnd, W, a, r)
    x0 = -W / 2
    m.tel((x0, 0, 0), (x0, f_h, 0), 3, rt)
    n = round(f_feed / a); xf = x0 + n * a
    b = m.tel((xf, 0, 0), (xf, f_h, 0), 3, rt)
    m.tel((x0, f_h, 0), (xf, f_h, 0), max(2 * n, 2), rt)
    m.tel((xf, f_h, 0), (x0 + f_len, f_h, 0), max(int((f_len - f_feed) / 0.002), 5), rt)
    m.bitir(); m.besle(b, 1); return m


def z_list(t): return [[round(f, 3), round(z.real, 2), round(z.imag, 2)] for f, z in t]


def main():
    R = {}
    # 1) 868 MHz dipol: rezonans boyunu bul
    f = 868.0; lam = C / f
    lo, hi = 0.44 * lam, 0.5 * lam
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dipol(mid).tara(f, f, 1)[0][1].imag < 0 else (lo, mid)
    L = lo; z = dipol(L).tara(f, f, 1)[0][1]; g = dipol(L).desen(f)
    tr = dipol(L).tara(700, 1050, 141)
    R["dipol"] = dict(f=f, L_mm=L * 1e3, L_lam=L / lam, Z=[z.real, z.imag], kazanc=float(g.max()), e_kesit=g[:, 0].tolist(), tarama=z_list(tr), bant73=bant(tr, 73))
    # 2) monopol sonsuz toprak
    lo, hi = 0.22 * lam, 0.25 * lam
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if monopol(mid).tara(f, f, 1)[0][1].imag < 0 else (lo, mid)
    z = monopol(lo).tara(f, f, 1)[0][1]; g = monopol(lo).desen(f, True)
    R["monopol"] = dict(L_mm=lo * 1e3, Z=[z.real, z.imag], kazanc=float(g.max()), e_kesit=g[:, 0].tolist())
    # 3) dipol boyuna göre desen
    R["dipol_boy"] = {}
    for k in (0.5, 1.0, 1.25, 1.5):
        g = dipol(k * lam, seg=81).desen(f); R["dipol_boy"][str(k)] = dict(kazanc=float(g.max()), kesit=g[:, 0].tolist())
    # 4) Yagi 3/6 eleman
    for ad, el, kon in (("yagi3", [.495, .473, .440], [0, .2, .4]), ("yagi6", [.495, .468, .430, .425, .422, .420], [0, .18, .30, .52, .80, 1.10])):
        m = yagi(f, el, kon); g = m.desen(f); z = yagi(f, el, kon).tara(f, f, 1)[0][1]
        n = g.shape[1]; on, arka = g[g.shape[0] // 2, 0], g[g.shape[0] // 2, n // 2]
        R[ad] = dict(eleman_lam=el, konum_lam=kon, kazanc=float(g.max()), on_arka=float(on - arka), Z=[z.real, z.imag], h_kesit=g[:, 0].tolist(), h_kesit_arka=g[:, n // 2].tolist(), e_kesit=g[g.shape[0] // 2, :].tolist())
    # 5) sarmal 2.45 GHz
    for n in (3, 5, 10):
        m = sarmal(2450, n); g = m.desen(2450, True); z = sarmal(2450, n).tara(2450, 2450, 1)[0][1]
        R[f"sarmal{n}"] = dict(kazanc=float(g.max()), eksen=float(g[0, 0]), Z=[z.real, z.imag], kesit=g[:, 0].tolist(), kesit2=g[:, g.shape[1] // 2].tolist())
    # 6) kart boyu etkisi 868 MHz
    R["kart"] = []
    for mm in (20, 30, 40, 50, 60, 80, 100, 120, 150, 200):
        t = pcb_monopol(mm / 1000).tara(700, 1100, 161)
        zz = min(t, key=lambda q: abs(q[0] - 868))[1]
        # uyarlanmış bant: 868'de ideal eşlenmiş sayılıp Q'dan
        i = min(range(len(t)), key=lambda k: abs(t[k][0] - 868)); w = 868
        dR = (t[i + 2][1].real - t[i - 2][1].real) / (t[i + 2][0] - t[i - 2][0]); dX = (t[i + 2][1].imag - t[i - 2][1].imag) / (t[i + 2][0] - t[i - 2][0])
        Q = w / (2 * zz.real) * math.hypot(dR, dX + abs(zz.imag) / w)
        g = pcb_monopol(mm / 1000).desen(868, adim=5)
        R["kart"].append(dict(L_mm=mm, Z=[zz.real, zz.imag], Q=Q, bw_vswr2_mhz=868 / Q / math.sqrt(2), kazanc=float(g.max()), s11=s11(zz)))
    # 7) besleme noktasının kart üzerindeki yeri (100 mm kart): kısa kenar ortası / köşe
    R["yer"] = {}
    for ad, x0 in (("orta", 0.0), ("kose", 0.02)):
        t = pcb_monopol(0.1, x0=x0).tara(700, 1100, 81); R["yer"][ad] = z_list(t)
    # 8) IFA 2.45 GHz taraması
    R["ifa"] = {}
    for Lk in (0.020, 0.022, 0.024, 0.026):
        R["ifa"][f"{Lk*1e3:.0f}"] = z_list(ifa(0.006, Lk, 0.005).tara(2000, 3200, 121))
    (KOK / "veri" / "nec_sonuclar.json").write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    return R


if __name__ == "__main__":
    R = main()
    d = R["dipol"]; print("dipol", d["L_mm"], d["L_lam"], d["Z"], d["kazanc"], d["bant73"])
    print("monopol", R["monopol"]["L_mm"], R["monopol"]["Z"], R["monopol"]["kazanc"])
    print("dipol boy", {k: v["kazanc"] for k, v in R["dipol_boy"].items()})
    for k in ("yagi3", "yagi6"): print(k, R[k]["kazanc"], R[k]["on_arka"], R[k]["Z"])
    for k in ("sarmal3", "sarmal5", "sarmal10"): print(k, R[k]["kazanc"], R[k]["eksen"], R[k]["Z"])
    for k in R["kart"]: print({a: (round(b, 1) if not isinstance(b, list) else [round(x, 1) for x in b]) for a, b in k.items()})
    for k, t in R["ifa"].items():
        t = [(f, complex(a, b)) for f, a, b in t]; e = min(t, key=lambda q: s11(q[1])); print("ifa", k, e[0], s11(e[1]), e[1], bant(t))
