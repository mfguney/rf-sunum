"""Teknik çizimler (PCB yerleşimleri, anten siluetleri, blok şemalar) -> sekiller/*.png"""
import math
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Arc, FancyArrowPatch, Ellipse, Wedge
from stil import *
MASKE, TOP, CU, KOY, SIY, GUM = "#1B6B4F", "#2F8565", "#E3B04B", "#0B3B2E", "#22302A", "#B9C4BE"
IYI, KOT = YES, KIR


def tuval(w, h, x, y):
    fig, ax = plt.subplots(figsize=(w, h)); hazir(ax, x, y); return fig, ax


def hazir(ax, x, y, bas=None):
    ax.set(xlim=x, ylim=y, aspect="equal"); ax.axis("off")
    if bas: ax.set_title(bas, fontsize=14, loc="center")


def dik(ax, x, y, w, h, c, ec="none", lw=1, z=2, r=0, **k):
    p = FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}", fc=c, ec=ec, lw=lw, zorder=z, **k) if r else Rectangle((x, y), w, h, fc=c, ec=ec, lw=lw, zorder=z, **k)
    ax.add_patch(p); return p


def yaz(ax, x, y, s, fs=12.5, c=INK, ha="center", va="center", z=9, **k): ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=z, **k)


def ok(ax, a, b, c=INK, st="-|>", lw=1.5, ls="-", z=8, rad=0): ax.add_patch(FancyArrowPatch(a, b, arrowstyle=st, mutation_scale=13, color=c, lw=lw, ls=ls, zorder=z, shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}"))


def olcu(ax, a, b, s, dx=0, dy=0, fs=12): ok(ax, a, b, KIR, "<|-|>", 1.3); yaz(ax, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, s, fs, KIR, weight="bold")


def via(ax, xs, ys, r=.35, z=5):
    for x, y in zip(np.broadcast_to(xs, np.broadcast(xs, ys).shape).ravel(), np.broadcast_to(ys, np.broadcast(xs, ys).shape).ravel()): ax.add_patch(Circle((x, y), r, fc="#F6F1E2", ec=CU, lw=1.2, zorder=z))


def cip(ax, x, y, w, h, s, fs=11): dik(ax, x, y, w, h, SIY, z=6, r=min(w, h) * .05); yaz(ax, x + w / 2, y + h / 2, s, fs, "white")


def rozet(ax, x, y, iyi, r=2.2, s=None):
    ax.add_patch(Circle((x, y), r, fc=IYI if iyi else KOT, ec="white", lw=1.5, zorder=12)); yaz(ax, x, y - r * .06, "✓" if iyi else "✗", 15, "white", z=13, family="DejaVu Sans", weight="bold")


def yol(ax, pts, c=CU, lw=4, z=4): p = np.array(pts); ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, solid_capstyle="butt", solid_joinstyle="miter", zorder=z)


def _serit(ax, x0, x1, w, bantlar, isaret, etiket, renk):
    sx = lambda v: (v - x0) / (x1 - x0) * w
    for a, b0, b1, c in bantlar: dik(ax, sx(b0), 0, sx(b1) - sx(b0) - .04, .95, renk(c)); yaz(ax, (sx(b0) + sx(b1)) / 2, .46, a, 14, "white", weight="bold")
    for e, s, l in isaret: ax.plot([sx(e)] * 2, [-.2, 0], color=GRI, lw=1.2); yaz(ax, sx(e), -.5, s, 13); yaz(ax, sx(e), -1.0, "λ " + l, 12, GRI)
    for s, x, tx, y in etiket: ax.plot([sx(x), sx(x), tx, tx], [.98, 1.35, 1.75, y], color="#AEBBB4", lw=1.1, zorder=1); ax.plot(sx(x), 1.0, "v", color=INK, ms=6); yaz(ax, tx, y, s, 13, bbox=dict(fc="white", ec="#C9D4CE", boxstyle="round,pad=.3", lw=.9))


def spektrum():
    from matplotlib.colors import LinearSegmentedColormap as LC; cm = LC.from_list("s", ["#0B3B2E", "#0F7A55", "#C8791C", "#B5403A", "#6B5CA5"]); l = math.log10
    fig, ax = plt.subplots(figsize=(13, 5)); ax.set(xlim=(-.3, 26.3), ylim=(-1.4, 7.6)); ax.axis("off")
    B = [("ELF / SLF", .48, 2.48, 0), ("ULF", 2.48, 3.48, .1), ("VLF", 3.48, 4.48, .2), ("LF", 4.48, 5.48, .3), ("MF", 5.48, 6.48, .4), ("HF", 6.48, 7.48, .5), ("VHF", 7.48, 8.48, .6), ("UHF", 8.48, 9.48, .7), ("SHF", 9.48, 10.48, .8), ("EHF", 10.48, 11.48, .9), ("THF", 11.48, 12.48, 1.)]
    _serit(ax, .48, 12.48, 26, B, ((1, "10 Hz", "30.000 km"), (3, "1 kHz", "300 km"), (4, "10 kHz", "30 km"), (5, "100 kHz", "3 km"), (6, "1 MHz", "300 m"), (7, "10 MHz", "30 m"), (8, "100 MHz", "3 m"), (9, "1 GHz", "30 cm"), (10, "10 GHz", "3 cm"), (11, "100 GHz", "3 mm"), (12, "1 THz", "0,3 mm")),
        [("Denizaltına\ntek yönlü mesaj", l(76), 2.6, 2.8), ("Zaman yayını\nDCF77", l(77.5e3), 7.2, 2.8), ("LF RFID 125/134 kHz\nQi kablosuz güç", l(13e4), 9.2, 4.7), ("AM yayın", l(1e6), 11.6, 2.8), ("Kısa dalga,\nufuk ötesi radar", l(8e6), 13.2, 4.7), ("NFC", l(13.56e6), 14.5, 2.8), ("FM, havacılık,\nAIS", l(1.1e8), 16.6, 4.7), ("Sub-GHz, hücresel,\nGNSS, 2,4 GHz", 9.0, 18.4, 2.8), ("5-8 GHz Wi-Fi, UWB,\nuydu, 24 GHz radar", 10.0, 20.8, 4.7), ("60 / 77 GHz\nradar", l(68e9), 22.3, 2.8), ("THz\ngörüntüleme", 12, 25, 2.8)], cm); kaydet(fig, "spektrum")
    fig, ax = plt.subplots(figsize=(13, 5.4)); ax.set(xlim=(-.6, 26.5), ylim=(-1.4, 8.3)); ax.axis("off")
    B = [("UHF", l(3e8), l(3e9), .7), ("SHF", l(3e9), l(3e10), .82), ("EHF", l(3e10), 11, .92)]
    E_ = [("433 MHz\nISM", 433e6, .9, 2.8), ("863-870 / 902-928\nLoRa, Z-Wave, RFID", 868e6, 3.0, 4.9), ("GNSS\n1,17-1,61", 1.45e9, 5.6, 2.8), ("Hücresel\n0,7-2,6", 1.9e9, 7.2, 6.9), ("2,4 GHz: BLE, Wi-Fi,\nZigbee, Thread", 2.44e9, 8.6, 4.9), ("5G n78\n3,3-3,8", 3.5e9, 10.2, 2.8), ("Wi-Fi 5 / 6 / 7\n5,15-7,1", 5.8e9, 12.4, 6.9), ("UWB kanal 5 / 9\n6,5 / 8,0", 7.2e9, 13.6, 4.9), ("Ku: TV, Starlink\n10,7-14,5", 12.5e9, 15.6, 2.8), ("Ka uydu\n17-30", 21e9, 18, 6.9), ("24 GHz radar", 24.1e9, 18.8, 4.9), ("5G FR2\n24-40", 30e9, 19.8, 2.8), ("60 GHz radar,\nWiGig 57-71", 62e9, 22.6, 4.9), ("Oto radarı\n76-81", 78e9, 24.6, 2.8)]
    _serit(ax, l(3e8), 11, 26, B, ((l(3e8), "300 MHz", "1 m"), (9, "1 GHz", "30 cm"), (l(3e9), "3 GHz", "10 cm"), (10, "10 GHz", "3 cm"), (l(3e10), "30 GHz", "1 cm"), (11, "100 GHz", "3 mm")), [(s, l(f), t, y) for s, f, t, y in E_], cm); kaydet(fig, "spektrum_yakin")


# ---------------------------------------------------------------- anten siluetleri
def anten_ciz(ad, ax):
    hazir(ax, (0, 10), (0, 10)); k = dict(color=CU, lw=6, solid_capstyle="round", zorder=4); t = lambda *p, **q: ax.plot(*zip(*p), **{**k, **q}); T = lambda y=2: dik(ax, .7, y - .35, 8.6, .35, GUM)
    bes = lambda x, y: ax.add_patch(Circle((x, y), .28, fc=KIR, ec="white", lw=1, zorder=9))
    if ad == "dipol": t((1, 5), (4.75, 5)); t((5.25, 5), (9, 5)); bes(5, 5); olcu(ax, (1, 6.2), (9, 6.2), "≈ 0,47 λ", dy=.7)
    elif ad == "katlanmis": t((4.7, 4.2), (1.2, 4.2), (1.2, 5.8), (8.8, 5.8), (8.8, 4.2), (5.3, 4.2)); bes(5, 4.2); yaz(ax, 5, 7.2, "Z ≈ 4 × 73 ≈ 300 Ω", 13)
    elif ad == "monopol": T(2.2); t((5, 2.5), (5, 8.6)); bes(5, 2.4); olcu(ax, (6.3, 2.2), (6.3, 8.6), "λ/4", dx=.9)
    elif ad == "yer_duzlemi": t((5, 4.4), (5, 9.2)); bes(5, 4.3); [t((5, 4), (x, y), lw=4.5, color=GUM) for x, y in ((1.2, 1.4), (8.8, 1.4), (3.4, .8), (6.6, .8))]; yaz(ax, 7.2, 7.4, "4 radyal,\n45° aşağı", 12.5)
    elif ad == "ifa": T(3); t((1.5, 3), (1.5, 6), (8.6, 6)); t((3.2, 3.2), (3.2, 6)); bes(3.2, 3.1); olcu(ax, (1.5, 7), (8.6, 7), "≈ λ/4", dy=.7); yaz(ax, 1.5, 1.7, "kısa\ndevre", 12); yaz(ax, 3.7, 1.7, "besleme", 12)
    elif ad == "mifa":
        T(3); p = [(1.5, 3), (1.5, 6.2)]; x = 3.2; t((3.2, 3.2), (3.2, 6.2)); p += [(x, 6.2)]
        for i in range(4): p += [(x + .7, 6.2), (x + .7, 4.4), (x + 1.4, 4.4), (x + 1.4, 6.2)]; x += 1.4
        t(*p, lw=4.5); bes(3.2, 3.1); yaz(ax, 5, 7.6, "kıvrımla kısaltılmış kol", 12.5)
    elif ad == "pifa": T(2.6); dik(ax, 1.4, 5.2, 7, .4, CU, z=4); dik(ax, 1.4, 2.6, .4, 2.7, CU, z=4); t((3.2, 2.7), (3.2, 5.2), lw=3); bes(3.2, 2.6); yaz(ax, 5, 6.8, "plaka, havada 5-10 mm", 12.5)
    elif ad == "cip": dik(ax, .7, 1, 8.6, 8, MASKE, r=.3); dik(ax, .9, 1.2, 8.2, 4.6, TOP); dik(ax, 3.6, 7, 3, 1.3, "#E9EDEA", "#8FA096", z=5); dik(ax, 3.6, 7, .5, 1.3, GUM, z=6); dik(ax, 6.1, 7, .5, 1.3, GUM, z=6); t((3.8, 7), (3.8, 4)); yaz(ax, 6.6, 6.35, "bakırsız alan", 12.5, "white"); yaz(ax, 6.2, 3, "toprak\ndüzlemi", 12.5, "white")
    elif ad == "halka": ax.add_patch(Circle((5, 5.4), 3.2, fill=False, ec=CU, lw=6, zorder=4)); dik(ax, 4.7, 1.8, .6, .8, "white", z=5); bes(5, 2.2); yaz(ax, 5, 5.4, "çevre\n< λ/10: küçük\n≈ λ: rezonans", 12.5)
    elif ad == "bobin":
        for i in range(5): dik(ax, 1.2 + i * .55, 1.2 + i * .55, 7.6 - 1.1 * i, 7.6 - 1.1 * i, "none", CU, 3.4, z=4)
        yaz(ax, 5, 5, "sarım", 12.5)
    elif ad == "ferrit": dik(ax, 1, 4.2, 8, 1.6, "#4A4F52", r=.3); [t((x, 4), (x + .25, 6), lw=3) for x in np.arange(3, 7, .38)]; yaz(ax, 5, 7.2, "ferrit çubuk + sarım", 12.5)
    elif ad == "normal_sarmal": T(1.8); y = np.linspace(2.4, 8.8, 400); ax.plot(5 + 1.1 * np.sin((y - 2.4) * 6), y, color=CU, lw=4, zorder=4); bes(5, 1.9); yaz(ax, 7.8, 5.6, "çap, λ'dan\nçok küçük", 12.5)
    elif ad == "eksenel_sarmal": dik(ax, 1, 1.6, .4, 6.8, GUM); x = np.linspace(1.4, 9, 500); ax.plot(x, 5 + 2 * np.sin((x - 1.4) * 5), color=CU, lw=4, zorder=4); bes(1.4, 5); yaz(ax, 5.2, 8.6, "çevre ≈ λ, dairesel pol.", 12.5)
    elif ad == "yama": dik(ax, .7, 1.2, 8.6, 7.6, MASKE, r=.2); dik(ax, 2.2, 2.8, 5.6, 4.6, CU, z=4); dik(ax, 4.3, 2.8, .35, 1.3, MASKE, z=5); dik(ax, 5.35, 2.8, .35, 1.3, MASKE, z=5); dik(ax, 4.65, 1.2, .7, 2, CU, z=4); olcu(ax, (8.4, 2.8), (8.4, 7.4), "≈ λg/2", dx=-1.6); 
    elif ad == "yarik": dik(ax, 1, 1.4, 8, 7.2, GUM, r=.2); dik(ax, 2.2, 4.7, 5.6, .6, "white", INK, 1, z=4); bes(5, 5); olcu(ax, (2.2, 6.3), (7.8, 6.3), "≈ λ/2 yarık", dy=.7)
    elif ad == "vivaldi": x = np.linspace(0, 6.6, 60); e = .12 * np.exp(x * .5); dik(ax, 1, 1, 8, 8, MASKE, r=.2); ax.add_patch(Polygon(np.r_[np.c_[2.2 + x, 5 + e], [[8.8, 8.8], [1.2, 8.8], [1.2, 5.1]]], fc=CU, zorder=4)); ax.add_patch(Polygon(np.r_[np.c_[2.2 + x, 5 - e], [[8.8, 1.2], [1.2, 1.2], [1.2, 4.9]]], fc=CU, zorder=4)); ax.add_patch(Circle((2.1, 5), .55, fc=MASKE, zorder=5))
    elif ad == "yagi": t((1, 5), (9.3, 5), color=GUM, lw=4); [t((x, 5 - h), (x, 5 + h)) for x, h in ((1.4, 3.6), (4.3, 2.9), (6, 2.8), (7.6, 2.7), (9, 2.6))]; t((2.7, 1.8), (2.7, 8.2), color=KIR); yaz(ax, 1.4, .6, "yansıtıcı", 11.5); yaz(ax, 3.3, 9.3, "beslenen", 11.5); yaz(ax, 6.6, .9, "yönlendiriciler", 11.5)
    elif ad == "lpda": t((1, 5), (9, 5), color=GUM, lw=4); [t((x, 5 - h), (x, 5 + h), lw=4.5) for x, h in zip((1.3, 3.3, 5, 6.4, 7.5, 8.4), (3.8, 3.1, 2.4, 1.9, 1.5, 1.2))]; yaz(ax, 6.6, 8.6, "τ ile küçülen\ndipoller", 12.5)
    elif ad == "boynuz": ax.add_patch(Polygon([(1, 4), (4, 4), (8.6, 1.2), (8.6, 8.8), (4, 6), (1, 6)], fc=GUM, ec=INK, lw=1.3, zorder=3)); [ax.add_patch(Arc((4.4, 5), r, r, theta1=-32, theta2=32, color=CU, lw=2.4, zorder=5)) for r in (3, 5, 7)]; bes(2, 5)
    elif ad == "parabol": y = np.linspace(-3.8, 3.8, 60); ax.plot(1.4 + y**2 / 7.2, 5 + y, color=INK, lw=6); bes(3.4, 5); [ok(ax, (1.4 + q * q / 7.2 + .2, 5 + q), (9.2, 5 + q), CU, lw=1.8) for q in (-2.8, -1.5, 1.5, 2.8)]; yaz(ax, 5, 5.0, "odak", 12)
    elif ad == "spiral": th = np.linspace(0, 6 * np.pi, 600); r = .2 + th * .2; [ax.plot(5 + r * np.cos(th + s), 5 + r * np.sin(th + s), color=c, lw=4, zorder=4) for s, c in ((0, CU), (np.pi, GRI))]
    elif ad == "diskon": ax.add_patch(Polygon([(5, 7), (1.8, 1.4), (8.2, 1.4)], fc=CU, zorder=4, alpha=.95)); dik(ax, 2.7, 7.4, 4.6, .45, CU, z=4); bes(5, 7.2); yaz(ax, 5, 8.9, "disk + koni", 12.5)
    elif ad == "dra": T(2.2); ax.add_patch(Ellipse((5, 2.3), 5, 1.2, fc="#D8DEDA", zorder=3)); dik(ax, 2.5, 2.3, 5, 3.6, "#C5D3CB", z=3); ax.add_patch(Ellipse((5, 5.9), 5, 1.2, fc="#E9EFEB", ec=GRI, zorder=4)); yaz(ax, 5, 4.2, "seramik\nεr 10-40", 13)
    elif ad == "kare_seramik": dik(ax, 1.6, 1.6, 6.8, 6.8, "#E7DDC8", "#B7AA8C", 1.3, r=.2); dik(ax, 2.4, 2.4, 5.2, 5.2, "#C9CFCC", z=4); ax.add_patch(Polygon([(2.4, 7.6), (2.4, 6.7), (3.3, 7.6)], fc="#E7DDC8", zorder=5)); ax.add_patch(Polygon([(7.6, 2.4), (7.6, 3.3), (6.7, 2.4)], fc="#E7DDC8", zorder=5)); bes(5.7, 5); yaz(ax, 5, 9.2, "köşe kesik → dairesel pol.", 12.5)
    elif ad == "dizi": dik(ax, .7, .9, 8.6, 8.2, MASKE, r=.2); [dik(ax, 1.4 + 2 * i, 2.4 + 2 * j - .8, 1.2, 1.2, CU, z=4) for i in range(4) for j in range(4)]; olcu(ax, (2, 9.5), (4, 9.5), "λ/2", dx=1.6)
    elif ad == "sizinti": dik(ax, .6, 4, 8.8, 1.8, "#4A4F52", r=.3); [dik(ax, x, 4.5, .35, .8, CU, z=5) for x in np.arange(1.5, 9, 1)]; [ok(ax, (x, 5.9), (x + .5, 7.9), CU, lw=1.8) for x in np.arange(1.5, 9, 1.5)]; yaz(ax, 5, 2.8, "yarıklı koaksiyel / kılavuz", 12.5)
    elif ad == "lens": ax.add_patch(Wedge((2, 5), 1.4, -28, 28, fc=GUM, zorder=3)); ax.add_patch(Ellipse((5, 5), 2, 7.6, fc="#CFE3DA", ec=YES, lw=1.4, zorder=3)); [ax.plot([2.2, 5], [5, 5 + q], color=CU, lw=1.8, zorder=5) for q in (-2.6, -1.3, 0, 1.3, 2.6)]; [ok(ax, (5, 5 + q), (9.2, 5 + q), CU, lw=1.8) for q in (-2.6, -1.3, 0, 1.3, 2.6)]
    elif ad == "uwb_monopol": dik(ax, 1.6, .8, 6.8, 8.4, MASKE, r=.2); ax.add_patch(Ellipse((5, 6.4), 4, 3.8, fc=CU, zorder=4)); dik(ax, 4.75, .8, .5, 4, CU, z=5); dik(ax, 1.8, 1, 2.6, 3.2, TOP, z=3); dik(ax, 5.6, 1, 2.6, 3.2, TOP, z=3); yaz(ax, 5, 6.4, "eliptik\nmonopol", 12.5)


ANT = "dipol katlanmis monopol yer_duzlemi ifa mifa pifa cip halka bobin ferrit normal_sarmal eksenel_sarmal yama yarik vivaldi yagi lpda boynuz parabol spiral diskon dra kare_seramik dizi sizinti lens uwb_monopol".split()


def antenler():
    for a in ANT:
        fig, ax = plt.subplots(figsize=(3.6, 3.6)); anten_ciz(a, ax); kaydet(fig, "ant_" + a)


def alanlar():
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw=dict(width_ratios=[1.35, 1])); a = ax[0]; hazir(a, (0, 20), (-1.6, 9))
    for r, c, s, x in ((8.6, "#EEF4F0", "Uzak alan (ışıma)\nE ve H dik, 1/r\nr > 2D²/λ", 15.6), (5.2, "#CFE3DA", "Işıyan yakın alan\n(Fresnel)", 9.6), (2.4, "#7FB9A1", "Tepkin\nyakın alan\nr < λ/2π", 3.6)):
        a.add_patch(Wedge((1, 4.5), r * 2.2 if r > 3 else r * 2.2, -38, 38, fc=c, ec="white", lw=2)); yaz(a, x + .9, 4.5, s, 13)
    a.plot([1, 1], [2.9, 6.1], color=CU, lw=6); yaz(a, 1.2, -1.1, "NFC, Qi: yakın alan bağlaşımı      BLE, LoRa, radar: uzak alan ışıması", 12.5, ha="left")
    a = ax[1]; hazir(a, (0, 14), (0, 9)); t = np.linspace(0, 4 * np.pi, 300)
    a.plot(1 + t * .9, 6.6 + 1.2 * np.sin(t), color=YES); yaz(a, 1, 8.5, "Doğrusal: dik ya da yatay", 13, ha="left"); a.plot(1 + t * .9, 2.2 + 1.2 * np.sin(t), color=BAK); a.plot(1 + t * .9, 2.2 + .55 * np.cos(t), color=MAV); yaz(a, 1, 4.1, "Dairesel: iki bileşen 90° evre farklı", 13, ha="left"); fig.tight_layout(); kaydet(fig, "alan_polarizasyon")
    fig, ax = tuval(9.4, 4, (0, 24), (0, 10)); ax.add_patch(Ellipse((12, 6), 18, 3.6, fc="#CFE3DA", ec=YES, lw=1.4)); ax.plot([3, 21], [6, 6], color=INK, ls="--", lw=1.3)
    for x in (3, 21): dik(ax, x - .15, .8, .3, 5.2, GRI); ax.add_patch(Circle((x, 6), .35, fc=KIR, zorder=5))
    ax.add_patch(Polygon([(10, .8), (10, 3.6), (11.4, 4.6), (12.8, 3.6), (12.8, .8)], fc="#C9B79C")); dik(ax, 0, .5, 24, .3, GRI); olcu(ax, (15, 6), (15, 7.7), "r₁", dx=.9); yaz(ax, 12, 8.9, "1. Fresnel bölgesinin en az %60'ı boş kalmalı", 14, weight="bold"); yaz(ax, 6.6, 1.9, "r₁ = √( λ·d₁·d₂ / (d₁+d₂) )", 13.5); kaydet(fig, "fresnel")


def kutu(ax, x, y, w, h, s, c=YES, fs=12.5, tc="white"): dik(ax, x, y, w, h, c, r=.12, z=4); yaz(ax, x + w / 2, y + h / 2, s, fs, tc)


def bloklar():
    fig, ax = tuval(12.4, 5.6, (0, 31), (0, 14))
    def sira(y, ad, kut, alt):
        yaz(ax, .1, y + 2.75, ad, 14, ha="left", weight="bold"); x = .8; ax.add_patch(Polygon([(x - .5, y + 1.7), (x + .5, y + 1.7), (x, y + .9)], fc=CU)); px = x; ax.plot([x, x], [y + .9, y + .7], color=INK, lw=1.5)
        for s, w, c in kut: ok(ax, (px, y + .7), (px + .75, y + .7)); kutu(ax, px + .75, y, w, 1.45, s, c); px += .75 + w
        yaz(ax, px + .5, y + .7, alt, 12.5, ha="left")
    F, L_, M_, D = GRI, YES, BAK, MAV
    sira(9.8, "Süperheterodin", [("Ön\nfiltre", 2, F), ("LNA", 1.8, L_), ("Hayal\nfiltresi", 2.3, F), ("Mikser", 2.3, M_), ("IF\nfiltresi", 2.3, F), ("IF\nkuvvet.", 2.3, L_), ("ADC", 1.8, D)], "en iyi seçicilik,\nen çok parça")
    sira(5.1, "Doğrudan dönüşüm (sıfır-IF)", [("Ön\nfiltre", 2, F), ("LNA", 1.8, L_), ("I/Q\nmikser", 2.5, M_), ("Alçak\ngeçiren", 2.4, F), ("PGA", 1.8, L_), ("ADC × 2", 2.3, D)], "tek çipe sığar; DC kayması\nve I/Q hatası düzeltilir\n(Wi-Fi, LTE)")
    sira(.4, "Düşük-IF", [("Balun +\neşleme", 2.5, F), ("LNA", 1.8, L_), ("I/Q\nmikser", 2.5, M_), ("Karmaşık\nbant geçiren", 3.2, F), ("ADC", 1.8, D), ("Sayısal\ndemod.", 2.6, D)], "DC sorunu yok; hayal\nbastırma sınırlı\n(BLE, FSK çipleri)"); kaydet(fig, "alici_mimari")
    fig, ax = tuval(12.4, 4.6, (0, 31), (0, 11.4)); ax.add_patch(Polygon([(1, 9.6), (2.4, 9.6), (1.7, 8.2)], fc=CU)); ax.plot([1.7, 1.7], [8.2, 5.6], color=INK, lw=1.6); 
    for x, y, w, s, c in ((.6, 4.4, 2.4, "ESD", GRI), (3.9, 4.4, 3, "Eşleme\n(π)", BAK), (7.8, 4.4, 3, "Bant\nfiltresi", GRI), (11.7, 4.4, 3, "Anten\nanahtarı", MOR), (16, 7.4, 3, "LNA", YES), (16, 1.2, 3, "PA", KIR), (20, 7.4, 3, "Balun", GRI), (20, 1.2, 3, "Harmonik\nfiltresi", GRI), (24.6, 4.2, 5.6, "RF SoC\n(alıcı-verici + MCU)", INK)): kutu(ax, x, y, w, 1.8, s, c)
    for a, b in (((3, 5.3), (3.9, 5.3)), ((6.9, 5.3), (7.8, 5.3)), ((10.8, 5.3), (11.7, 5.3)), ((14.7, 5.6), (16, 8.3)), ((19, 8.3), (20, 8.3)), ((23, 8.3), (25.4, 6.1))): ok(ax, a, b)
    for a, b in (((16, 2.1), (14.7, 5)), ((20, 2.1), (19, 2.1)), ((25.4, 4.1), (23, 2.1))): ok(ax, a, b, KIR)
    yaz(ax, 21, 10.4, "alma yolu: her dB kayıp doğrudan gürültü sayısına eklenir", 13); yaz(ax, 21, .2, "gönderme yolu: harmonikler antene varmadan kesilir", 13); kaydet(fig, "rf_onuc")
    fig, ax = plt.subplots(1, 4, figsize=(12.6, 3.7))
    for a, b in zip(ax, ("RSSI: güçten mesafe", "ToF / faz: süreden mesafe", "TDoA: varış farkı", "AoA: varış açısı")): hazir(a, (0, 10), (0, 10), b)
    def capa(a, x, y): a.add_patch(Circle((x, y), .35, fc=MAV, zorder=6))
    def etk(a, x, y): a.add_patch(Circle((x, y), .35, fc=KIR, zorder=7))
    for x, y, r in ((2, 2.4, 3.6), (8, 2.4, 4), (5, 8.4, 3.6)): ax[0].add_patch(Circle((x, y), r, fc=BAK, alpha=.16)); capa(ax[0], x, y)
    etk(ax[0], 5, 4.6)
    for x, y in ((2, 2.4), (8, 2.4), (5, 8.4)): r = math.hypot(x - 5, y - 4.6); ax[1].add_patch(Circle((x, y), r, fill=False, ec=YES, lw=1.8)); capa(ax[1], x, y)
    etk(ax[1], 5, 4.6); u = np.linspace(-1.3, 1.3, 80); ax[2].plot(5 - .9 * np.cosh(u) + 0, 4 + 3 * np.sinh(u), color=YES, lw=1.8); th = .9; X, Y_ = -.9 * np.cosh(u), 2.6 * np.sinh(u); ax[2].plot(5 + X * math.cos(th) - Y_ * math.sin(th) + 1, 5 + X * math.sin(th) + Y_ * math.cos(th) - .3, color=BAK, lw=1.8); [capa(ax[2], x, y) for x, y in ((2, 2), (8, 2), (5, 9), (2.3, 7.5))]; etk(ax[2], 3.92, 4.8)
    for i in range(4): capa(ax[3], 3.2 + i * 1.2, 2)
    [ok(ax[3], (3.2 + i * 1.2 + 2.6, 8), (3.2 + i * 1.2 + .15, 2.4), BAK, lw=1.4) for i in range(4)]; etk(ax[3], 8.2, 9); yaz(ax[3], 2.6, 4.6, "Δφ =\n2π·d·sinθ/λ", 12.5); fig.tight_layout(); kaydet(fig, "konum_yontem")


def kesitler():
    fig, ax = plt.subplots(1, 3, figsize=(12.6, 3.3))
    for a, b in zip(ax, ("Mikroşerit", "Topraklı eş düzlemsel (GCPW)", "Şerit hat (stripline)")): hazir(a, (0, 12), (0, 7), b)
    for a in ax: dik(a, .5, 1.4, 11, 2.6 if a is not ax[2] else 4.2, "#DDE3C8"); dik(a, .5, 1, 11, .4, CU)
    dik(ax[0], 4.4, 4, 3.2, .4, CU); olcu(ax[0], (4.4, 5), (7.6, 5), "W", dy=.6); olcu(ax[0], (2.4, 1.4), (2.4, 4), "h", dx=.6)
    a = ax[1]; dik(a, 4.7, 4, 2.6, .4, CU); dik(a, .5, 4, 3.4, .4, CU); dik(a, 8.1, 4, 3.4, .4, CU); [dik(a, x, 1.4, .5, 2.6, CU) for x in (2.7, 8.8)]; olcu(a, (3.9, 5), (4.7, 5), "S", dy=.6); yaz(a, 1.5, 2.7, "dikiş\nvia", 12)
    a = ax[2]; dik(a, .5, 5.6, 11, .4, CU); dik(a, 4.9, 3.3, 2.2, .4, CU); yaz(a, 6, 2.4, "iki toprak arasında", 12.5); fig.tight_layout(); kaydet(fig, "hat_kesit")


def kart(ax, x, y, w, h, bos=None):
    dik(ax, x, y, w, h, MASKE, r=1, z=1)
    if bos is None: dik(ax, x + .8, y + .8, w - 1.6, h - 1.6, TOP, z=2)
    else: dik(ax, x + .8, y + .8, w - 1.6, h - bos - .8, TOP, z=2)


def ifa_c(ax, x, y, s=1, lw=4.5): yol(ax, [(x, y), (x, y + 5 * s), (x + 20 * s, y + 5 * s)], lw=lw); yol(ax, [(x + 4.5 * s, y - 1), (x + 4.5 * s, y + 5 * s)], lw=lw)


def yerlesim():
    fig, ax = plt.subplots(1, 4, figsize=(12.8, 4.6))
    B = ["Köşede çip anten", "Kısa kenarda PCB anten", "Kartın ortasında anten", "Anten altında bakır / pil"]
    for i, a in enumerate(ax):
        hazir(a, (-3, 33), (-5, 47), B[i]); rozet(a, 29, 44, i < 2, 2.6)
    a = ax[0]; kart(a, 0, 0, 30, 42, 9); dik(a, 3, 35.5, 7, 3, "#EFF3F0", z=5); yol(a, [(9, 36), (9, 26)], lw=3); cip(a, 9, 16, 12, 10, "SoC"); dik(a, 7.4, 29, 3.2, 1.6, "#8FA096", z=6); yaz(a, 20, 37, "bakırsız\n(tüm katman)", 11.5, "white"); yaz(a, 17, 29.8, "π ağı", 12, "white"); a.annotate("", (3, 32), (3, 33))
    a = ax[1]; kart(a, 0, 0, 30, 42, 9); ifa_c(a, 4, 32.5); cip(a, 9, 14, 12, 10, "SoC"); yol(a, [(8.5, 32), (8.5, 24), (12, 24)], lw=3); via(a, np.arange(2, 29, 2.6), 31.4, .5); yaz(a, 15, 27.6, "dikiş via sırası", 11.5, "white")
    a = ax[2]; kart(a, 0, 0, 30, 42); dik(a, 6, 17, 18, 8, MASKE, z=3); dik(a, 11, 19.5, 7, 3, "#EFF3F0", z=5); cip(a, 9, 28, 12, 9, "SoC"); yaz(a, 15, 10, "her yönü bakır:\nışıyamaz", 12, "white")
    a = ax[3]; kart(a, 0, 0, 30, 42); ifa_c(a, 4, 32.5); cip(a, 9, 18, 12, 9, "SoC"); dik(a, 3, 3, 24, 34, "none", KIR, 2.2, z=8, ls="--"); yaz(a, 15, 8, "pil / metal / LCD\nantenin altına taşmış", 12, "white"); fig.tight_layout(); kaydet(fig, "yer_iyi_kotu")
    # modül
    fig, ax = plt.subplots(1, 3, figsize=(12.4, 4.2)); B = ["En iyi: anten kart dışında", "Kabul: kenarda, altı boşaltılmış", "Hatalı: içeride, bakır üstünde"]
    for i, a in enumerate(ax):
        hazir(a, (-3, 53), (-3, 50), B[i]); kart(a, 0, 0, 50, 36 if i == 0 else 42); y = (24, 23.6, 9)[i]
        if i == 1: dik(a, 8, 35.4, 34, 6.6, MASKE, z=3)
        dik(a, 16, y, 18, 18, "#26352E", z=5, r=.4); dik(a, 17.4, y + .8, 15.2, 11, GUM, z=6, r=.3); yaz(a, 25, y + 6, "modül", 12.5); p = [(18, y + 12.6)]
        for k in range(6): p += [(18 + k * 2.4, y + 16.8 if k % 2 == 0 else y + 13.4), (20.2 + k * 2.4, y + 16.8 if k % 2 == 0 else y + 13.4)]
        yol(a, p, lw=2.4, z=7); rozet(a, 46, 46, i < 2, 2.7)
    yaz(ax[0], 25, 45.6, "altında ne FR-4 ne bakır", 12); yaz(ax[1], 25, 45.6, "her yanda ≥ 15 mm boş", 12); yaz(ax[2], 25, 32, "rezonans kayar, menzil çöker", 12.5, "white"); fig.tight_layout(); kaydet(fig, "modul_yer")
    # RF hattı yakın plan
    fig, ax = tuval(12.2, 4.7, (0, 61), (0, 23)); dik(ax, 0, 0, 61, 23, TOP, z=1); dik(ax, 47, 0, 14, 23, MASKE, z=2); dik(ax, 10, 9.3, 37, 4.4, MASKE, z=2); cip(ax, 1, 5, 10, 13, "RF\nSoC", 13); dik(ax, 11, 10.7, 36, 1.6, CU, z=3)
    dik(ax, 22.2, 10.3, 5, 2.4, "#E6EBE8", "#8FA096", z=6); yaz(ax, 24.7, 11.5, "Z2 seri", 11)
    for x, s in ((19, "Z1"), (28.4, "Z3")): dik(ax, x, 5, 2.4, 6, "#E6EBE8", "#8FA096", z=6); yaz(ax, x + 1.2, 8, s, 11); via(ax, [x + .4, x + 2], 4.0, .55)
    via(ax, np.r_[np.arange(12, 18, 2.6), np.arange(33, 47, 2.6)], 8, .55); via(ax, np.arange(12, 47, 2.6), 15, .55); ifa_c(ax, 50, 14, .45, 4); yol(ax, [(47, 11.5), (52, 11.5), (52, 14)], lw=5)
    yaz(ax, 35, 19.4, "dikiş via aralığı ≤ λg/20  (2,45 GHz: 3 mm)", 12.5, "white"); yaz(ax, 38, 5.2, "50 Ω GCPW, kısa ve düz", 12.5, "white"); yaz(ax, 54, 3.4, "bakırsız\nbölge", 12.5, "white"); yaz(ax, 25, 1.8, "π ağı yerleri baştan konur", 12.5, "white"); kaydet(fig, "rf_hatti")
    # dönüş akımı
    fig, ax = plt.subplots(1, 2, figsize=(11.6, 3.9))
    for i, (a, b) in enumerate(zip(ax, ("Kesintisiz toprak: dönüş akımı izin altında", "Yarık toprak: akım dolanır, anten gibi ışır"))):
        hazir(a, (0, 40), (0, 20), b); dik(a, 0, 0, 40, 20, TOP, z=1)
        if i: dik(a, 18, 3, 3.4, 17, "#F4F8F6", z=2)
        dik(a, 4, 11, 32, 1.4, CU, z=4); cip(a, 1, 8.6, 5, 6, "TX"); cip(a, 34, 8.6, 5, 6, "RX")
        if i: ax[1].plot([34, 24, 20, 16, 6], [10.4, 7.6, 1.6, 7.6, 10.4], color=KIR, lw=2.6, zorder=5); ok(a, (8, 9.8), (6, 10.4), KIR, lw=2.4)
        else: ok(a, (34, 9.6), (6, 9.6), "#F6D27A", lw=2.8)
        rozet(a, 37, 17, not i, 1.7)
    fig.tight_layout(); kaydet(fig, "donus_akimi")
    # blok yerleşimi
    fig, ax = tuval(8.6, 5.6, (-2, 74), (-2, 48)); kart(ax, 0, 0, 72, 46, None); dik(ax, 58, 0, 14, 46, MASKE, z=3)
    for x, y, w, h, s, c in ((45, 24, 11, 12, "Eşleme +\nfiltre", BAK), (28, 22, 15, 16, "RF SoC", SIY), (28, 40, 9, 4.6, "Kristal", MAV), (3, 26, 20, 18, "Sayısal: MCU,\nbellek, USB", MOR), (3, 3, 20, 15, "DC-DC, güç\nbobini", KIR), (28, 4, 26, 12, "Sensör / G-Ç", GRI)): dik(ax, x, y, w, h, c, z=5, r=.6); yaz(ax, x + w / 2, y + h / 2, s, 12.5, "white")
    ax.plot([62, 62, 69], [6, 40, 40], color=CU, lw=5, zorder=6); yaz(ax, 66.5, 22, "anten\nbölgesi", 12.5, "white"); ok(ax, (12, 20.4), (57, 20.4), "#F6D27A", "<|-|>", 1.8); yaz(ax, 41, 18.6, "gürültü kaynağı antene en uzak", 12.5, "#F6D27A", weight="bold"); kaydet(fig, "blok_yerlesim")
    # çoklu radyo
    fig, ax = tuval(9.4, 5.6, (-4, 104), (-6, 62)); kart(ax, 0, 0, 100, 56); 
    dik(ax, 0, 8, 9, 40, MASKE, z=3); yol(ax, [(4, 10), (4, 46)], lw=5); yaz(ax, 13, 28, "LTE-M / NB-IoT\n(700-2100 MHz)", 12.5, "white", ha="left")
    dik(ax, 91, 30, 9, 26, MASKE, z=3); yol(ax, [(92.5, 33), (97, 33), (97, 53)], lw=4); yaz(ax, 88.5, 47, "BLE / Wi-Fi\n2,4 GHz", 12.5, "white", ha="right")
    dik(ax, 60, 0, 40, 8, MASKE, z=3); p = [(97, 6)]; [p.extend([(94 - i * 4, 6 if i % 2 == 0 else 2), (94 - i * 4 - 4, 6 if i % 2 == 0 else 2)]) for i in range(8)]; yol(ax, p, lw=3.4); yaz(ax, 80, 12, "LoRa 868 MHz", 12.5, "white")
    dik(ax, 42, 32, 18, 18, "#E7DDC8", z=5); dik(ax, 44, 34, 14, 14, "#C9CFCC", z=6); yaz(ax, 51, 41, "GNSS\nyama", 12); yaz(ax, 51, 29.4, "göğe bakar", 11.5, "white"); olcu(ax, (6, -3), (62, -3), "en uzak: hücresel ↔ LoRa", dy=-1.9); yaz(ax, 82, 22, "iki anten birbirine dik", 12.5, "white"); kaydet(fig, "coklu_radyo")


def ozel():
    fig, ax = plt.subplots(1, 2, figsize=(11.6, 4.5)); a = ax[0]; hazir(a, (0, 60), (0, 46), "NFC okuyucu bobini"); dik(a, 0, 0, 60, 46, MASKE, r=1, z=1)
    for i in range(4): dik(a, 5 + 1.8 * i, 5 + 1.8 * i, 50 - 3.6 * i, 36 - 3.6 * i, "none", CU, 2.6, z=4)
    yaz(a, 30, 25, "bobin içinde ve altında\nkapalı bakır halka yok", 13, "white"); a = ax[1]; hazir(a, (0, 60), (0, 30), "Metal üstünde: ferrit şart")
    for y, h, s, c, tc in ((21, 3.4, "NFC kartı (hedef)", MAV, "white"), (12.2, 2.6, "bobin (PCB / FPC)", MASKE, "white"), (8.4, 3.4, "ferrit levha (µ' 100-150)", "#4A4F52", "white"), (3, 5, "pil / metal kasa", GUM, INK)): dik(a, 8, y, 44, h, c, z=3); yaz(a, 30, y + h / 2, s, 12.5, tc)
    [a.add_patch(Arc((x, 13.4), 15, 17, theta1=10 if x > 30 else 20, theta2=160 if x > 30 else 170, color=BAK, lw=2)) for x in (18, 42)]; fig.tight_layout(); kaydet(fig, "nfc_yerlesim")
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6)); a = ax[0]; hazir(a, (0, 60), (0, 46), "UWB açı ölçümü: L düzeninde üç anten"); kart(a, 0, 0, 60, 46); 
    for x, y in ((14, 32), (32, 32), (14, 14)): dik(a, x - 5, y - 5, 10, 10, CU, z=5); yaz(a, x, y, "A", 13)
    ok(a, (14, 39.4), (32, 39.4), "#F6D27A", "<|-|>", 1.8); yaz(a, 23, 42, "≤ λ/2  (kanal 9: 18,8 mm)", 12.5, "#F6D27A", weight="bold"); cip(a, 40, 9, 13, 12, "UWB SoC"); [yol(a, q, "#F6D27A", 2, 4) for q in ([(37, 32), (44, 32), (44, 21)], [(14, 27), (14, 23), (47, 23), (47, 21)], [(19, 14), (40, 14)])]; yaz(a, 30, 4.4, "hat boyları eşit ya da kalibre edilmiş", 12.5, "white")
    a = ax[1]; hazir(a, (0, 60), (0, 46), "77 GHz MIMO radar: 2 TX × 4 RX = 8 sanal"); kart(a, 0, 0, 60, 46)
    def ser(x, y, c): [dik(a, x - .9, y + k * 2.5, 1.8, 1.6, c, z=5) for k in range(5)]; yol(a, [(x, y - 2), (x, y + 12)], c, 1.4)
    [ser(x, 28, CU) for x in (8, 20)]; [ser(34 + 3 * i, 28, "#F6D27A") for i in range(4)]; cip(a, 22, 13, 14, 9, "Radar\nMMIC"); yaz(a, 14, 43, "TX, 2λ ara", 12.5, "white"); yaz(a, 39, 43, "RX, λ/2 ara", 12.5, "white")
    [a.add_patch(Circle((12 + 5 * i, 5), .9, fc=CU if i < 4 else "#F6D27A", zorder=6)) for i in range(8)]; yaz(a, 29, 8.6, "oluşan sanal dizi", 12, "white"); fig.tight_layout(); kaydet(fig, "uwb_radar_pcb")
    # sistem yerleşimi
    fig, axs = plt.subplots(2, 3, figsize=(12.6, 6.6)); axs = axs.ravel()
    for a, b in zip(axs, ("Telefon", "Bileklik / saat", "Sayaç, pano (metal kutu)", "Ağ geçidi, direk", "Otomobil", "Drone")): hazir(a, (0, 40), (0, 26), b)
    n = lambda a, x, y, s, tx, ty, ha="left": (a.add_patch(Circle((x, y), .75, fc=KIR, ec="white", zorder=9)), a.plot([x, tx], [y, ty], color=GRI, lw=1, zorder=3), yaz(a, tx + (.5 if ha == "left" else -.5), ty, s, 12, ha=ha))
    a = axs[0]; dik(a, 13, 1, 13, 24, SIY, r=1.3); n(a, 19, 2, "hücresel ana", 28, 3); n(a, 25, 22, "Wi-Fi/BLE", 28, 21); n(a, 14, 23, "GNSS üstte", 11, 23, "right"); n(a, 19.5, 17, "NFC, UWB arkada", 28, 14)
    a = axs[1]; dik(a, 14, 0, 11, 26, "#C9D4CE", r=1); dik(a, 11, 7, 17, 12, SIY, r=1.5); n(a, 27, 17, "deriden uzak kenar", 28.5, 22); n(a, 12, 8.5, "metal çerçeve:\nyarık anten", 9.6, 4, "right"); 
    a = axs[2]; dik(a, 11, 2, 18, 21, GUM, GRI, 1.4, r=.8); n(a, 20, 24, "anten kapağın dışında", 23, 25); dik(a, 14, 7, 12, 10, "#EEF4F0", GRI, z=3); n(a, 20, 12, "içerideyse\nplastik pencerede", 29, 10); yaz(a, 20, .2, "metal kapak = Faraday kafesi", 12)
    a = axs[3]; dik(a, 17.6, 1, 1, 21, GRI); dik(a, 8, .5, 20, .8, GRI); dik(a, 17.7, 21, .8, 5, CU, z=5); n(a, 18.1, 23, "en yüksek, serbest nokta", 21, 24); yaz(a, 20.5, 16.6, "paralel iki anten: ≥ 1-2 m,\ntercihen düşey aralık", 12, ha="left"); yaz(a, 20.5, 8, "parafudr + kısa,\ndüşük kayıplı kablo", 12, ha="left")
    a = axs[4]; a.add_patch(Polygon([(4, 6), (4, 11), (10, 12.5), (15, 18), (27, 18), (32, 12), (37, 11), (37, 6)], fc="#9FB4AA", zorder=2)); [a.add_patch(Circle((x, 6), 3, fc=SIY, zorder=4)) for x in (11, 30)]; n(a, 24, 18.4, "tavan: GNSS,\nhücresel, V2X", 27, 22); n(a, 36.5, 9.5, "77 GHz ön radar", 33, 2, "right"); n(a, 14.5, 13, "kapı: UWB,\nNFC, BLE", 7.5, 19, "right"); n(a, 4.5, 8, "köşe radarı", 8, 1.6, "right")
    a = axs[5]; dik(a, 14, 11, 12, 5, SIY, r=1); [a.plot([14 if s < 0 else 26, 20 + s * 15], [14, 17], color=GRI, lw=4) for s in (-1, 1)]; [dik(a, 20 + s * 15 - 5, 17.4, 10, .7, GUM) for s in (-1, 1)]; [a.plot([x, x + d], [11, 4], color=GRI, lw=3) for x, d in ((15, -3), (25, 3))]; n(a, 20, 16.6, "GNSS en üstte", 17, 22.5); n(a, 27.6, 5, "kontrol: iki anten,\nbirbirine dik", 29, 4); n(a, 20, 10.6, "radar / video altta", 9, 2, "right"); fig.tight_layout(); kaydet(fig, "sistem_yer")
    # çok bant yöntemleri
    fig, axs = plt.subplots(2, 3, figsize=(12.4, 5.9)); axs = axs.ravel()
    for a, b in zip(axs, ("Çok kollu (dual-branch) IFA", "Tuzak (LC trap)", "Asalak (parasitic) eleman", "Yarık / U-slot yama", "Anahtarlı açıklık ayarı", "Geniş bantlı şekil")): hazir(a, (0, 40), (0, 20), b); 
    for i in (0, 1, 2, 4): dik(axs[i], 2, 2, 36, 4, GUM)
    a = axs[0]; yol(a, [(6, 6), (6, 15), (36, 15)]); yol(a, [(12, 6), (12, 15)]); yol(a, [(12, 11), (24, 11)], BAK); yaz(a, 28, 17.4, "uzun kol: alt bant", 12); yaz(a, 26, 9, "kısa kol: üst bant", 12, ha="left")
    a = axs[1]; yol(a, [(8, 6), (8, 13), (18, 13)]); dik(a, 18, 11.6, 5, 2.8, KIR, z=5); yaz(a, 20.5, 13, "LC", 12, "white"); yol(a, [(23, 13), (36, 13)]); yaz(a, 20, 17, "LC üst bantta açık devre olur, kol kısalır", 12)
    a = axs[2]; yol(a, [(6, 6), (6, 14), (30, 14)]); yol(a, [(11, 6), (11, 14)]); yol(a, [(36, 6), (36, 17), (16, 17)], MAV); yaz(a, 21, 10, "topraklı komşu kol ikinci\nrezonansı bağlaşımla ekler", 12)
    a = axs[3]; dik(a, 6, 1, 28, 18, MASKE); dik(a, 11, 3, 18, 14, CU, z=3); [dik(a, *q, MASKE, z=4) for q in ((15, 6, 1.2, 8), (23.8, 6, 1.2, 8), (15, 6, 10, 1.2))]; a.add_patch(Circle((20, 10), .8, fc=KIR, zorder=6))
    a = axs[4]; yol(a, [(6, 6), (6, 15), (36, 15)]); yol(a, [(12, 6), (12, 15)]); a.plot([27, 27, 29.5], [15, 11.6, 9], color=INK, lw=2.4, zorder=5); [dik(a, x, 6, 1.8, 2.4, c, z=5) for x, c in ((23, MAV), (26.2, YES), (29.4, MOR))]; yaz(a, 19.4, 10, "SP4T + L/C:\nbant seçer", 12)
    a = axs[5]; dik(a, 4, 1, 32, 18, MASKE); a.add_patch(Ellipse((20, 12.6), 15, 11, fc=CU, zorder=4)); dik(a, 19, 1, 2, 8, CU, z=4); dik(a, 5, 2, 12, 4.6, TOP, z=3); dik(a, 23, 2, 12, 4.6, TOP, z=3); yaz(a, 20, 12.6, "3-10 GHz", 12.5); fig.tight_layout(); kaydet(fig, "cok_bant")
    # ölçüm
    fig, ax = tuval(12, 3.9, (0, 60), (0, 19)); dik(ax, 1, 5, 14, 10, INK, r=.8); dik(ax, 2.4, 8, 7, 5.6, "#9FCDB9", z=5); t = np.linspace(0, 1, 60); ax.plot(2.8 + 6.2 * t, 12.6 - 3.6 * np.exp(-((t - .55) / .1) ** 2), color=INK, lw=1.8, zorder=6); yaz(ax, 12.3, 9.6, "VNA", 13, "white"); ax.plot([15, 22, 28, 33], [8, 6, 9, 9], color="#3A443F", lw=5); [ax.add_patch(Ellipse((x, 9), 2.2, 4, fc="#4A4F52", zorder=6)) for x in (24.5, 29.5)]; yaz(ax, 27, 13.6, "kabloya ferrit:\nortak kip akımını keser", 12.5); kart(ax, 33, 2, 24, 15, 6); ifa_c(ax, 36, 11.6, .7, 4); yol(ax, [(33, 9), (39, 9), (39, 11)], lw=3); ax.plot([36.4, 36.4], [0, 18], color=KIR, ls="--", lw=1.8, zorder=9); yaz(ax, 36.4, 18.6, "referans düzlemi (SOL + port uzatma)", 12.5, KIR); kaydet(fig, "vna_olcum")
    fig, axs = plt.subplots(1, 3, figsize=(12.4, 3.9))
    for a, b in zip(axs, ("MoM: yalnızca iletken yüzeyi", "FEM: hacmi dörtyüzlülerle", "FDTD / FIT: hacmi ızgarayla")): hazir(a, (0, 20), (0, 14), b)
    a = axs[0]; [dik(a, 3 + i * 2, 4 + j * 2, 2, 2, "#CFE3DA", YES, 1) for i in range(7) for j in range(3)]; yaz(a, 10, 2, "tel, levha, dizi: hızlı", 12.5)
    import matplotlib.tri as mt; r = np.random.default_rng(3); p = np.r_[np.c_[r.uniform(1.5, 18.5, 110), r.uniform(3.4, 12.6, 110)], np.c_[r.normal(10, 1.6, 80).clip(2, 18), r.normal(8, 1, 80).clip(3.5, 12.5)]]; axs[1].triplot(mt.Triangulation(p[:, 0], p[:, 1]), color=BAK, lw=.8); yaz(axs[1], 10, 2, "rezonatör, konnektör, yüksek Q", 12.5)
    a = axs[2]; xs = 10 + np.sign(np.linspace(-1, 1, 25)) * np.abs(np.linspace(-1, 1, 25)) ** 1.6 * 8.5; ys = 8 + np.sign(np.linspace(-1, 1, 17)) * np.abs(np.linspace(-1, 1, 17)) ** 1.6 * 4.6; [a.plot([x, x], [ys[0], ys[-1]], color=MAV, lw=.8) for x in xs]; [a.plot([xs[0], xs[-1]], [y, y], color=MAV, lw=.8) for y in ys]; yaz(a, 10, 2, "geniş bant, doku, kasa", 12.5); fig.tight_layout(); kaydet(fig, "sim_yontem")
    # 868 alt bantları
    fig, ax = plt.subplots(figsize=(11, 4.2)); V = [(863, 865, 25, "%0,1"), (865, 868, 25, "%1"), (868, 868.6, 25, "%1"), (868.7, 869.2, 25, "%0,1"), (869.4, 869.65, 500, "%10"), (869.7, 870, 5, "sınırsız")]; R_ = {"%0,1": GRI, "%1": YES, "%10": BAK, "sınırsız": MAV}
    for a, b, p, d in V: ax.add_patch(Rectangle((a, 1), b - a, p - 1, fc=R_[d], ec="white", lw=1.2)); ax.text((a + b) / 2 + (.1 if p == 5 else 0), p * 1.18, f"{p} mW\n{d}", ha="center", fontsize=12.5 if p != 5 else 12)
    for f in (867.1, 867.3, 867.5, 867.7, 867.9, 868.1, 868.3, 868.5): ax.plot([f, f], [1.05, 1.75], color="white", lw=2)
    ax.text(867, 2.6, "LoRaWAN EU868 kanalları", ha="center", va="center", fontsize=12, color="white"); ax.set(yscale="log", ylim=(1, 1800), xlim=(862.8, 870.2), xlabel="MHz", ylabel="En yüksek güç (mW e.r.p.)"); ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"]); ax.grid(axis="x", visible=False); kaydet(fig, "bant868")
    fig, ax = tuval(8.6, 4.8, (0, 44), (0, 25)); Y = 21
    for s, h, c, tx in (("L1  sinyal + RF hattı", 1, CU, "35 µm"), ("prepreg", 2.6, "#DDE3C8", "0,21 mm → 50 Ω iz ≈ 0,39 mm"), ("L2  kesintisiz toprak", 1, CU, "RF referansı"), ("çekirdek", 7, "#E9EBDC", "≈ 1,1 mm"), ("L3  güç + toprak dolgu", 1, CU, "DC-DC çıkışı, besleme"), ("prepreg", 2.6, "#DDE3C8", "0,21 mm"), ("L4  sinyal", 1, CU, "sayısal, yavaş hatlar")): Y -= h; dik(ax, 1, Y, 21, h, c); yaz(ax, 23, Y + h / 2, f"{s}: {tx}", 13, ha="left"); Y -= .15
    kaydet(fig, "katman")


if __name__ == "__main__":
    for f in (spektrum, antenler, alanlar, bloklar, kesitler, yerlesim, ozel): f()
