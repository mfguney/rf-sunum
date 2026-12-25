"""Hesap ve simülasyon grafikleri -> sekiller/*.png"""
import json, math
import numpy as np
from stil import *
from rfkit import temel as T, hat, esleme as E, anten as A, radar as R, lora as L
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
nec = json.load(open(KOK / "veri/nec_sonuclar.json", encoding="utf-8")); rng = np.random.default_rng(7)
fmt = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))


def yayilim():
    fig, ax = eks(); d = np.logspace(0, 5, 200)
    for f, ad, c in ((13.56e6, "13,56 MHz", GRI), (433e6, "433 MHz", MOR), (868e6, "868 MHz", YES), (2.44e9, "2,44 GHz", BAK), (5.8e9, "5,8 GHz", MAV), (60e9, "60 GHz", KIR)):
        y = [T.fspl_db(x, f) for x in d]; 
        if f < 1e8: continue
        ax.semilogx(d, y, color=c); ax.text(1.15e5, y[-1], ad, va="center", fontsize=13)
    ax.set(xlabel="Mesafe (m)", ylabel="Serbest uzay yol kaybı (dB)", ylim=(20, 175), xlim=(1, 1e5)); ax.invert_yaxis(); kaydet(fig, "fspl")
    fig, ax = eks(); d = np.logspace(0.5, 4.3, 900); f = 868e6; ht, hr = 1.5, 1.5; lam = T.dalga_boyu(f)
    d1 = np.hypot(d, ht - hr); d2 = np.hypot(d, ht + hr); s = (ht + hr) / d2; er = 15; k = np.sqrt(er - (d / d2) ** 2)
    G = (er * s - k) / (er * s + k)  # dikey pol.
    P = 20 * np.log10(lam / (4 * np.pi) * abs(np.exp(-2j * np.pi * d1 / lam) / d1 + G * np.exp(-2j * np.pi * d2 / lam) / d2))
    ax.semilogx(d, P, color=YES, label="İki ışınlı model (h = 1,5 m)"); ax.semilogx(d, [-T.fspl_db(x, f) for x in d], color=GRI, ls="--", lw=1.6, label="Serbest uzay")
    dk = T.kirilma_mesafesi(ht, hr, f); ax.axvline(dk, color=BAK, lw=1.4); not_(ax, dk * 1.15, -52, f"kırılma ≈ {dk:.0f} m\nsonrası 40 dB/dekad")
    ax.set(xlabel="Mesafe (m)", ylabel="Yol kazancı (dB)", xlim=(3, 2e4), ylim=(-160, -35)); ax.legend(loc="lower left"); kaydet(fig, "iki_isin")
    # link bütçesi şelalesi
    fig, ax = eks(9.6, 4.6)
    adim = [("TX gücü", 14), ("TX eşleme\n+ hat", -1), ("TX anten", -1), ("Yol kaybı\n2 km", -T.fspl_db(2000, 868e6)), ("Engel +\nsönümleme", -28), ("RX anten", 2), ("RX hat", -1)]
    v = 0
    for i, (ad, x) in enumerate(adim):
        y0, y1 = v, v + x; ax.bar(i, abs(x), bottom=min(y0, y1), width=.62, color=YES if x > 0 else BAK); ax.text(i, max(y0, y1) + 2.2, f"{x:+.0f}".replace("-", "−"), ha="center", fontsize=13, weight="bold"); v = y1
    ax.bar(len(adim), abs(v), bottom=min(0, v), width=.62, color=MAV); ax.text(len(adim), 2.2, f"{v:.0f} dBm".replace("-", "−"), ha="center", weight="bold")
    S = L.duyarlilik(10); ax.axhline(S, color=KIR, lw=1.6, ls="--"); ax.text(-.45, S - 7.5, f"SF10 duyarlılık {S:.0f} dBm   →   kalan pay {v - S:.0f} dB".replace("-", "−"), color=INK, fontsize=13)
    ax.set_xticks(range(len(adim) + 1), [a for a, _ in adim] + ["RX gücü"], fontsize=12); ax.set(ylabel="dBm", ylim=(-150, 30)); ax.grid(axis="x", visible=False); kaydet(fig, "link_selale")
    print("link", v, S, v - S)
    # gürültü tabanı
    fig, ax = eks(); b = np.logspace(1.5, 9, 100); ax.semilogx(b, [T.gurultu_tabani_dbm(x) for x in b], color=GRI, ls="--", label="kTB (290 K)"); ax.semilogx(b, [T.gurultu_tabani_dbm(x, 6) for x in b], color=YES, label="kTB + 6 dB gürültü sayısı")
    for ad, bw, s, dx, dy in (("Sigfox", 100, -142, .55, 5), ("LoRa SF12", 125e3, -137, 1.5, -1.5), ("802.15.4", 2e6, -101, .025, -1), ("BLE 1M", 1e6, -96, .12, 1.5), ("Wi-Fi 20 MHz MCS0", 20e6, -94, .06, 5), ("UWB 850 kb/s", 500e6, -98, .05, -8), ("LTE-M", 1.08e6, -108, 1.5, -5)):
        ax.plot(bw, s, "o", ms=8, color=BAK); ax.text(bw * dx, s + dy, ad, fontsize=12)
    ax.set(xlabel="Bant genişliği (Hz)", ylabel="dBm", ylim=(-165, -70), xlim=(30, 1e9)); ax.legend(loc="upper left"); kaydet(fig, "gurultu")
    # yağmur (ITU-R P.838-3 yatay pol. katsayıları)
    f = np.array([1, 2, 4, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100]); kH = np.array([2.59e-5, 8.47e-5, 1.071e-4, 7.056e-4, 4.115e-3, .01217, .02386, .04481, .09164, .1571, .2403, .4431, .66, .8606, 1.1704, 1.3671]); aH = np.array([.9691, 1.0664, 1.6009, 1.59, 1.3905, 1.2571, 1.1825, 1.1233, 1.0568, .9991, .9485, .8673, .8084, .7656, .7115, .6815])
    fig, ax = eks()
    for r, ad, c in ((5, "5 mm/sa hafif", MAV), (25, "25 mm/sa kuvvetli", YES), (50, "50 mm/sa sağanak", BAK)):
        y = kH * r**aH; ax.loglog(f, y, color=c); ax.text(104, y[-1], ad, va="center", fontsize=12.5)
    ax.set(xlabel="Frekans (GHz)", ylabel="Yağmur zayıflaması (dB/km)", xlim=(4, 100), ylim=(.003, 40)); ax.xaxis.set_major_formatter(fmt); ax.yaxis.set_major_formatter(fmt); ax.set_xticks([5, 10, 20, 50, 100]); ax.xaxis.set_minor_formatter(NullFormatter()); kaydet(fig, "yagmur")
    # sönümleme payı
    fig, ax = eks(); M = np.linspace(0, 40, 200); p = 1 - np.exp(-10 ** (-M / 10))
    ax.semilogy(M, p * 100, color=KIR); ax.semilogy(M, p**2 * 100, color=YES); not_(ax, 21, 1.3, "tek anten"); not_(ax, 1, .05, "iki anten\n(seçmeli çeşitleme)")
    ax.plot([20], [100 * (1 - math.exp(-.01))], "o", color=KIR, ms=8); ax.set(xlabel="Sönümleme payı (dB)", ylabel="Bağlantının kopma olasılığı (%)", ylim=(.01, 100), xlim=(0, 40)); ax.yaxis.set_major_formatter(fmt); kaydet(fig, "sonumleme")


def mod():
    fig, ax = plt.subplots(1, 5, figsize=(12.6, 2.9)); 
    def qam(m):
        a = np.arange(-(m - 1), m, 2.); g = np.array([x + 1j * y for x in a for y in a]); return g / np.sqrt(np.mean(abs(g) ** 2))
    for a, (ad, c, snr) in zip(ax, (("BPSK\n1 bit, SNR 10 dB", np.array([-1, 1.]) + 0j, 10), ("QPSK\n2 bit, SNR 13 dB", qam(2), 13), ("16-QAM\n4 bit, SNR 19 dB", qam(4), 19), ("64-QAM\n6 bit, SNR 26 dB", qam(8), 26), ("256-QAM\n8 bit, SNR 32 dB", qam(16), 32))):
        s = c[rng.integers(0, len(c), 2500)]; n = 10 ** (-snr / 20) / np.sqrt(2) * (rng.normal(size=2500) + 1j * rng.normal(size=2500)); r = s + n
        a.plot(r.real, r.imag, ".", ms=1.6, color=YES, alpha=.6); a.plot(c.real, c.imag, ".", ms=3.5, color=INK); a.set(xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), aspect="equal", xticks=[], yticks=[]); a.set_title(ad, fontsize=13, loc="center"); [sp.set_visible(True) for sp in a.spines.values()]
    kaydet(fig, "takimyildiz")
    fig, ax = plt.subplots(2, 2, figsize=(9.4, 5.6)); a = ax[0, 0]; t = np.linspace(0, 8, 2000); b = np.array([1, 0, 1, 1, 0, 0, 1, 0]); x = b[np.minimum(t.astype(int), 7)] * 2 - 1; ph = 2 * np.pi * np.cumsum(3 + 1.2 * x) * (t[1] - t[0]); a.plot(t, np.sin(ph), color=YES, lw=1.4); a.set_title("FSK / GFSK: bit frekansı kaydırır"); a.set(xticks=[], yticks=[], xlabel="zaman")
    a = ax[0, 1]; sf = 7; N = 2**sf
    for i, s in enumerate((0, 40, 90, 20, 110)):
        n = np.linspace(0, N, 200); f = (s + n) % N; f[np.r_[False, abs(np.diff(f)) > N / 2]] = np.nan; a.plot(i + n / N, f / N - .5, color=BAK, lw=2)
    a.set_title("LoRa (CSS): sembol = cıvıltının başlangıcı"); a.set(xticks=[], yticks=[-.5, 0, .5], yticklabels=["−BW/2", "0", "+BW/2"], xlabel="zaman")
    a = ax[1, 0]; f = np.linspace(-4, 8, 1200)
    for k in range(5): a.plot(f, np.sinc(f - k), color=SIRA[k % 5], lw=1.7)
    a.set_title("OFDM: dik alt taşıyıcılar"); a.set(xticks=range(5), xticklabels=[f"f{k}" for k in range(5)], yticks=[], xlabel="frekans")
    a = ax[1, 1]; t = np.linspace(-6, 6, 3000); g = np.exp(-(t / .75) ** 2) * np.cos(2 * np.pi * 6.5 * t / 2.0); g2 = .45 * np.exp(-((t - 3) / .75) ** 2) * np.cos(2 * np.pi * 6.5 * (t - 3) / 2.0); a.plot(t, g + g2, color=MAV, lw=1.2); a.text(0, 1.1, "ilk yol", ha="center", fontsize=12.5); a.text(3, .6, "yansıma", ha="center", fontsize=12.5); a.set_title("UWB: ~2 ns darbe, yollar ayrışır"); a.set(xticks=[], yticks=[], ylim=(-1.1, 1.35), xlabel="zaman")
    [q.grid(False) for q in ax.ravel()]; fig.tight_layout(h_pad=1.2); kaydet(fig, "dalga_bicimleri")
    fig, ax = eks(); eb = np.linspace(-2, 24, 400); g = 10 ** (eb / 10); from math import erfc
    Q = np.vectorize(lambda x: .5 * erfc(x / math.sqrt(2)))
    kr = {"BPSK / QPSK": Q(np.sqrt(2 * g)), "BFSK (evre uyumsuz)": .5 * np.exp(-g / 2), "16-QAM": 3 / 4 * Q(np.sqrt(4 / 5 * g)), "64-QAM": 7 / 12 * Q(np.sqrt(2 / 7 * g)), "256-QAM": 15 / 32 * Q(np.sqrt(8 / 85 * g))}
    for (ad, y), c in zip(kr.items(), SIRA):
        ax.semilogy(eb, y, color=c); i = np.argmin(abs(np.log10(y) + (1.0 if "BFSK" in ad else 5.2))); (ax.annotate(ad, (8.5, .5 * math.exp(-10 ** .85 / 2)), (5.8, 1.5e-1), fontsize=12, arrowprops=dict(arrowstyle="-", color=INK, lw=.8)) if "BFSK" in ad else ax.text(eb[i] + .25, 3.2e-6, ad, rotation=-74, fontsize=12, va="bottom"))
    ax.axvline(-1.59, color=GRI, ls="--", lw=1.4); ax.text(-1.35, 2e-6, "Shannon sınırı −1,6 dB", rotation=90, fontsize=12, color=INK); ax.set(xlabel="Eb/N0 (dB)", ylabel="Bit hata oranı", ylim=(1e-6, .5), xlim=(-2, 24)); kaydet(fig, "ber")
    # menzil-hız haritası
    fig, ax = eks(9.4, 5.4)
    V = [("NFC", .05, 424e3, KIR), ("UHF RFID", 8, 100e3, KIR), ("BLE 1M/2M", 50, 1e6, YES), ("BLE Coded", 400, 125e3, YES), ("Zigbee / Thread", 40, 250e3, YES), ("Z-Wave LR", 1200, 100e3, BAK), ("Wi-Fi 6/7 (5 GHz)", 35, 1.2e9, MAV), ("Wi-Fi HaLow", 900, 2e6, MAV), ("60 GHz WiGig", 10, 4.6e9, MAV), ("UWB", 40, 6.8e6, YES), ("LoRaWAN", 8000, 2e3, BAK), ("Sigfox", 20000, 100, BAK), ("NB-IoT", 10000, 60e3, MOR), ("LTE-M", 7000, 6e5, MOR), ("LTE Cat-1 bis", 5000, 8e6, MOR), ("5G 3,5 GHz", 700, 1e9, MOR), ("5G mmWave", 150, 3e9, MOR), ("wM-Bus", 500, 60e3, BAK), ("DECT NR+", 300, 1.5e6, BAK)]
    for ad, d, r, c in V:
        ax.plot(d, r, "o", ms=11, color=c, mec="white", mew=1.5); ha, off = {"BLE Coded": ("left", (9, 5)), "wM-Bus": ("center", (0, -19)), "DECT NR+": ("right", (-9, 4)), "BLE 1M/2M": ("right", (-9, -4)), "Zigbee / Thread": ("right", (-9, -5)), "UHF RFID": ("right", (-9, -4)), "Wi-Fi 6/7 (5 GHz)": ("right", (-9, -4)), "Z-Wave LR": ("left", (9, -5))}.get(ad, ("left", (8, 5))); ax.annotate(ad, (d, r), off, textcoords="offset points", fontsize=12, ha=ha)
    ax.set(xscale="log", yscale="log", xlabel="Tipik pratik menzil (m), ortam ve güce göre değişir", ylabel="Kullanıcı veri hızı (bit/s)", xlim=(.03, 1.5e5), ylim=(40, 2e10)); ax.set_yticks([1e2, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9, 1e10], ["100 b", "1 kb", "10 kb", "100 kb", "1 Mb", "10 Mb", "100 Mb", "1 Gb", "10 Gb"]); ax.set_xticks([.1, 1, 10, 100, 1e3, 1e4, 1e5], ["10 cm", "1 m", "10 m", "100 m", "1 km", "10 km", "100 km"]); kaydet(fig, "menzil_hiz")
    # 2.4 GHz kanal planı
    fig, ax = eks(11.4, 4.3)
    for ch, fc in ((1, 2412), (6, 2437), (11, 2462)):
        ax.add_patch(plt.Rectangle((fc - 10, 2.15), 20, .8, color=MAV, alpha=.85)); ax.text(fc, 2.55, f"Wi-Fi {ch}", ha="center", va="center", color="white", weight="bold")
    for k in range(40):
        f = 2402 + 2 * k; adv = f in (2402, 2426, 2480); ax.add_patch(plt.Rectangle((f - .8, 1.15), 1.6, .8, color=BAK if adv else YES)); 
        if adv: ax.text(f, 1.0, {2402: "37", 2426: "38", 2480: "39"}[f], ha="center", va="top", fontsize=12.5, weight="bold")
    for ch in range(11, 27):
        f = 2405 + 5 * (ch - 11); ax.add_patch(plt.Rectangle((f - 1, 0), 2, .7, color=MOR)); ax.text(f, -.08, str(ch), ha="center", va="top", fontsize=11.5)
    for y, s in ((2.55, "Wi-Fi 20 MHz"), (1.55, "BLE 40 kanal\n(turuncu: ilan)"), (.35, "802.15.4\n(Zigbee/Thread)")): ax.text(2397, y, s, ha="right", va="center", fontsize=13)
    ax.set(xlim=(2398, 2484), ylim=(-.45, 3.1), yticks=[], xlabel="MHz"); ax.grid(False); ax.spines["left"].set_visible(False); kaydet(fig, "kanal24")


def radar_():
    c = T.C0; fc = 77e9; B = 1e9; Tc = 30e-6; S = B / Tc; Ns, Nc, Na = 256, 128, 8; fs = Ns / Tc
    hed = [(12, 4, -20, 1), (12.6, -3, 15, .8), (28, 0, 0, 1.2), (31, 12, 30, .7)]
    t = np.arange(Ns) / fs; n = np.arange(Nc); k = np.arange(Na); lam = c / fc; x = np.zeros((Ns, Nc, Na), complex)
    for r, v, a, g in hed:
        x += g * np.exp(2j * np.pi * (2 * S * r / c * t))[:, None, None] * np.exp(2j * np.pi * 2 * v * Tc / lam * n)[None, :, None] * np.exp(1j * np.pi * np.sin(np.radians(a)) * k)[None, None, :]
    x += .7 * (rng.normal(size=x.shape) + 1j * rng.normal(size=x.shape)); w = np.hanning(Ns)[:, None, None] * np.hanning(Nc)[None, :, None]
    X = np.fft.fftshift(np.fft.fft2(x * w, axes=(0, 1)), axes=1); P = 10 * np.log10((abs(X) ** 2).mean(2)); P -= np.median(P); dr = c / 2 / B; vm = lam / 4 / Tc
    from matplotlib.colors import LinearSegmentedColormap as LC; cm = LC.from_list("y", ["#F4F8F6", "#9FCDB9", "#0F7A55", "#08382A"])
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.6), gridspec_kw=dict(width_ratios=[1, 1.15])); a = ax[0]
    for i in range(3): a.plot([i, i + .85], [0, 1], color=YES); a.plot([i + .13, i + .98], [0, 1], color=BAK, ls="--")
    a.annotate("", (1.42, .5), (1.42, .345), arrowprops=dict(arrowstyle="<->", color=KIR, lw=1.8)); a.text(1.5, .33, "vuruş frekansı\nfb = 2·R·S / c", fontsize=13); a.text(.03, 1.05, "gönderilen", color=INK); a.text(2.1, 1.05, "kesikli: dönen yankı"); a.set(xticks=[], yticks=[0, 1], yticklabels=["f₀", "f₀+B"], xlabel="zaman (3 cıvıltı)", ylim=(-.05, 1.2)); a.grid(False); a.set_title("FMCW cıvıltısı")
    a = ax[1]; im = a.imshow(P[:Ns, :], aspect="auto", origin="lower", extent=[-vm, vm, 0, Ns * dr], cmap=cm, vmin=0, vmax=np.percentile(P, 99.99)); a.set(ylim=(5, 36), xlabel="Hız (m/s)", ylabel="Menzil (m)"); a.grid(False); a.set_title("Menzil-Doppler haritası (benzetim)"); cb = fig.colorbar(im, ax=a); cb.set_label("dB"); cb.outline.set_visible(False)
    for (r, v, _, _), (ha, dy) in zip(hed, (("left", -4), ("right", 0), ("right", -4), ("left", 0))): a.annotate(f"{r:g} m, {v:+g} m/s".replace(".", ",").replace("-", "−").replace("+0", "0"), (v, r), (11 if ha == "left" else -11, dy), textcoords="offset points", fontsize=12, ha=ha)
    fig.tight_layout(); kaydet(fig, "fmcw"); print("fmcw dr", dr, "vmax", vm, "dv", R.hiz_cozunurlugu_ms(fc, Nc, Tc))
    # açı FFT
    fig, ax = eks(); th = np.linspace(-60, 60, 721)
    for Nv, cc in ((4, GRI), (8, BAK), (32, YES)):
        kk = np.arange(Nv); y = sum(np.exp(1j * np.pi * kk * np.sin(np.radians(a))) for a in (-5, 5)); F = np.abs(np.exp(-1j * np.pi * np.outer(np.sin(np.radians(th)), kk)) @ y) / Nv; ax.plot(th, 20 * np.log10(F + 1e-3), color=cc, label=f"{Nv} sanal anten  (λ/Nd ≈ {R.aci_cozunurlugu_deg(Nv):.0f}°)")
    ax.set(xlabel="Açı (°)", ylabel="dB", ylim=(-30, 22), xlim=(-60, 60)); ax.legend(loc="upper left", fontsize=12.5); [ax.axvline(v, color=KIR, lw=1, ls=":") for v in (-5, 5)]; kaydet(fig, "aci_fft")
    # menzil-RCS
    fig, ax = eks(); s = np.logspace(-3, 2, 100)
    for ad, p, g, f, tc, nf, cc in (("60 GHz oda sensörü", 10, 5, 60e9, 128 * 60e-6, 12, BAK), ("77 GHz orta menzil", 12, 12, 77e9, 256 * 25e-6, 13, YES), ("77 GHz uzun menzil", 12, 23, 77e9, 512 * 20e-6, 13, MAV)):
        y = [R.radar_menzil_m(p, g, g, f, q, 13, tc, nf, 5) for q in s]; ax.loglog(s, y, color=cc); ax.text(120, y[-1], ad, va="center", fontsize=12.5); print(ad, R.radar_menzil_m(p, g, g, f, 1, 13, tc, nf, 5))
    for q, ad in ((.01, "kuş"), (.03, "küçük\ndrone"), (1, "insan"), (30, "araba")): ax.axvline(q, color="#C9D4CE", lw=1); ax.text(q, 2.5, ad, ha="center", fontsize=12, backgroundcolor="white", va="bottom")
    ax.set(xlabel="Radar kesit alanı σ (m²)", ylabel="Algılama menzili (m)", xlim=(1e-3, 100), ylim=(2, 1500)); ax.xaxis.set_major_formatter(fmt); ax.yaxis.set_major_formatter(fmt); kaydet(fig, "radar_menzil")
    # Channel sounding: faz-frekans eğimi
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2)); f = np.arange(2404, 2479, 1.) ; a = ax[0]
    for d, cc in ((1, YES), (5, BAK)):
        ph = np.angle(np.exp(-1j * 4 * np.pi * d * f * 1e6 / c) * np.exp(1j * .12 * rng.normal(size=len(f)))); a.plot(f, np.degrees(ph), ".", ms=6, color=cc, label=f"{d} m")
    a.set(xlabel="Ton frekansı (MHz)", ylabel="Gidiş-dönüş fazı (°)", yticks=[-180, -90, 0, 90, 180]); a.legend(loc="upper left", ncols=2, bbox_to_anchor=(0, 1.16)); 
    a = ax[1]; d0 = 5; h = np.exp(-1j * 4 * np.pi * d0 * f * 1e6 / c) + .5 * np.exp(-1j * 4 * np.pi * (d0 + 4.5) * f * 1e6 / c); dd = np.linspace(0, 20, 800); p = np.abs(np.exp(1j * 4 * np.pi * np.outer(dd, f) * 1e6 / c) @ (h * np.hanning(len(f)))); a.plot(dd, p / p.max(), color=YES); a.axvline(d0, color=KIR, ls=":", lw=1.6); a.text(5.3, .97, "doğrudan yol 5 m", fontsize=12.5); a.text(10.2, .52, "yansıma", fontsize=12.5); a.set(xlabel="Mesafe (m)", ylabel="Genlik (normalize)", ylim=(0, 1.08), xlim=(0, 20)); fig.tight_layout(); kaydet(fig, "kanal_olcum")


def hat_():
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.4)); a = ax[0]; w = np.linspace(.1, 4, 200)
    for h, er, ad, c in ((1.6, 4.4, "FR-4, h = 1,6 mm", BAK), (.8, 4.4, "FR-4, h = 0,8 mm", MAV), (.21, 4.2, "4 katman, h = 0,21 mm", YES)):
        a.plot(w, [hat.mikroserit(x, h, er, .035)[0] for x in w], color=c, label=ad); w0 = hat.mikroserit_genislik(50, h, er, .035); a.plot(w0, 50, "o", color=c, ms=8); a.text(w0 + .06, 54, f"{w0:.2f} mm".replace(".", ","), fontsize=12.5)
    a.axhline(50, color=GRI, lw=1, ls="--"); a.set(xlabel="Hat genişliği (mm)", ylabel="Z₀ (Ω)", ylim=(10, 150)); a.legend(fontsize=12.5); a.set_title("Mikroşerit empedansı")
    a = ax[1]; f = np.logspace(8.5, 10.95, 100)
    for ad, h, er, td, c, puruz in (("FR-4 (tanδ 0,020)", .21, 4.2, .02, BAK, 1.35), ("Orta kayıplı (tanδ 0,009)", .21, 3.9, .009, MAV, 1.3), ("RO4350B (tanδ 0,0037)", .254, 3.66, .0037, YES, 1.25), ("RO3003 (tanδ 0,001)", .127, 3.0, .001, MOR, 1.15)):
        w0 = hat.mikroserit_genislik(50, h, er, .035); ee = hat.mikroserit(w0, h, er, .035)[1]; y = [(hat.dielektrik_kayip_db_m(q, er, ee, td) + puruz * hat.iletken_kayip_db_m(q, w0 * 1e-3, 50)) / 100 for q in f]; a.loglog(f / 1e9, y, color=c, label=ad)
        print(ad, [round((hat.dielektrik_kayip_db_m(q, er, ee, td) + puruz * hat.iletken_kayip_db_m(q, w0 * 1e-3, 50)) / 100, 3) for q in (2.45e9, 6.5e9, 28e9, 60e9, 77e9)])
    a.set(xlabel="Frekans (GHz)", ylabel="Hat kaybı (dB/cm)", xticks=[.5, 1, 2.4, 6.5, 24, 77]); a.xaxis.set_major_formatter(fmt); a.xaxis.set_minor_formatter(NullFormatter()); a.yaxis.set_major_formatter(fmt); a.legend(fontsize=12); a.set_title("50 Ω mikroşerit kaybı (hesap)"); fig.tight_layout(); kaydet(fig, "hat_z0_kayip")


def smith_izgara(a, yaz=True):
    t = np.linspace(0, 2 * np.pi, 400); a.plot(np.cos(t), np.sin(t), color=INK, lw=1.4); a.plot([-1, 1], [0, 0], color="#B9C6BF", lw=.9)
    for r in (.2, .5, 1, 2, 5):
        a.plot(r / (1 + r) + np.cos(t) / (1 + r), np.sin(t) / (1 + r), color="#B9C6BF" if r != 1 else GRI, lw=.9 if r != 1 else 1.3)
        if yaz: a.text((r - 1) / (r + 1) + .015, .02, f"{50 * r:g}", fontsize=10.5, color=GRI)
    for x in (.2, .5, 1, 2, 5):
        rr = np.r_[0, np.logspace(-3, 3, 400)]
        for s in (1, -1): z = rr + 1j * s * x; g = (z - 1) / (z + 1); a.plot(g.real, g.imag, color="#B9C6BF", lw=.9)
        if yaz:
            g = (1j * x - 1) / (1j * x + 1); a.text(g.real * 1.09, g.imag * 1.07, f"+j{50 * x:g}", fontsize=10.5, color=GRI, ha="center", va="center"); a.text(g.real * 1.09, -g.imag * 1.07, f"−j{50 * x:g}", fontsize=10.5, color=GRI, ha="center", va="center")
    a.set(aspect="equal", xlim=(-1.2, 1.2), ylim=(-1.17, 1.17)); a.axis("off")


def esleme_():
    fig, ax = plt.subplots(1, 2, figsize=(11.6, 5.4)); a = ax[0]; smith_izgara(a)
    for x, y, s in ((0, .05, "merkez\n50 Ω"), (-.93, .1, "kısa\ndevre"), (.88, .1, "açık\ndevre"), (0, .72, "endüktif"), (0, -.74, "kapasitif")): a.text(x, y, s, ha="center", fontsize=13, weight="bold", bbox=dict(fc="white", ec="none", pad=1, alpha=.8))
    a.plot(0, 0, "o", color=KIR, ms=8); a.set_title("Smith abağının haritası", loc="center")
    a = ax[1]; smith_izgara(a, False); ZL = complex(18, -35); f = 2.45e9; c = [q for q in E.l_agi(ZL, f) if q["yapi"] == "seri-yuk" and q["seri"][0] == "L" and q["sont"][0] == "C"][0]
    tL = np.linspace(0, 1, 80); xs = E.eleman_z(c["seri"], f).imag; Z1 = ZL + 1j * xs * tL; B = (1 / E.eleman_z(c["sont"], f)).imag; Y2 = 1 / Z1[-1] + 1j * B * tL
    for Z, cc in ((Z1, BAK), (1 / Y2, MAV)): g = E.gamma(Z); a.plot(g.real, g.imag, color=cc, lw=3)
    g = E.gamma(ZL); a.plot(g.real, g.imag, "o", color=KIR, ms=9); a.text(g.real - .02, g.imag - .13, "yük 18 − j35 Ω", ha="center", fontsize=13, weight="bold", bbox=dict(fc="white", ec="none", pad=1)); a.plot(0, 0, "o", color=YES, ms=9); a.text(.04, .06, "50 Ω", fontsize=13, weight="bold")
    vL, vC = c["seri"][1] * 1e9, c["sont"][1] * 1e12; a.text(-1.12, -1.13, f"turuncu: seri L = {vL:.1f} nH     mavi: şönt C = {vC:.1f} pF".replace(".", ","), fontsize=13); a.set_title("L-ağı ile eşleme, 2,45 GHz", loc="center"); fig.tight_layout(); kaydet(fig, "smith"); print("L", vL, "C", vC)
    # eşleme bandı + bileşen Q
    fig, ax = eks(); ff = np.linspace(2.0e9, 2.9e9, 300); C_s = -1 / (2 * np.pi * f * ZL.imag); zl = lambda q: complex(18, -1 / (2 * np.pi * q * C_s))
    for ad, ql, qc, cc in (("ideal", None, None, GRI), ("gerçek (QL = 35, QC = 120)", 35, 120, YES)):
        g = [E.gamma(E.l_agi_giris(zl(q), c, q, ql, qc)) for q in ff]; ax.plot(ff / 1e9, [20 * math.log10(abs(x) + 1e-6) for x in g], color=cc, label=ad)
    ax.plot(ff / 1e9, [20 * math.log10(abs(E.gamma(zl(q)))) for q in ff], color=KIR, ls="--", label="eşlemesiz"); ax.axvspan(2.4, 2.4835, color=ACK); ax.axhline(-10, color=GRI, lw=1, ls=":"); ax.set(xlabel="Frekans (GHz)", ylabel="S11 (dB)", ylim=(-35, 0), xlim=(2, 2.9)); ax.legend(loc="lower left"); kaydet(fig, "esleme_bant")
    # ağ kaybı
    z = E.l_agi_giris(ZL, c, f, 35, 120); print("Zin gerçek", z)
    fig, ax = eks(); s = np.linspace(1.01, 6, 200); g = [E.vswr_gamma(x) for x in s]; ax.plot(s, [E.uyumsuzluk_kaybi_db(x) for x in g], color=YES); 
    for v in (1.5, 2, 3, 5): u = E.uyumsuzluk_kaybi_db(E.vswr_gamma(v)); ax.plot(v, u, "o", color=BAK, ms=8); ax.text(v + (.12 if v < 4 else -.12), u - (.08 if v < 4 else -.02), f"VSWR {v:g}: S11 {-E.geri_donus_kaybi_db(E.vswr_gamma(v)):.1f} dB, kayıp {u:.2f} dB".replace(".", ",").replace("-", "−"), fontsize=12, ha="left" if v < 4 else "right", va="top" if v < 4 else "bottom")
    ax.set(xlabel="VSWR", ylabel="Uyumsuzluk kaybı (dB)", xlim=(1, 6), ylim=(0, 3.2)); kaydet(fig, "uyumsuzluk")


def polar_ax(n, fs=(11, 4.4)):
    return plt.subplots(1, n, figsize=fs, subplot_kw=dict(projection="polar"))


def ciz_polar(a, th, g, c, rmin=-20, **k):
    a.plot(np.radians(th), np.maximum(g, rmin), color=c, **k)


def polar_ayar(a, rmin, rmax, bas=""):
    a.set_theta_zero_location("N"); a.set_theta_direction(-1); a.set_ylim(rmin, rmax); a.set_yticks(np.arange(rmin, rmax + .1, 10)); a.tick_params(labelsize=11.5); a.set_title(bas, fontsize=14, loc="center", pad=12); a.spines["polar"].set_color("#9AA8A1"); a.set_xticks(np.radians(np.arange(0, 360, 45)))


def anten_():
    th = np.arange(0, 181, 3); tam = lambda g, g2=None: (np.r_[th, 360 - th[::-1]], np.r_[g, (g2 or g)[::-1]])
    fig, ax = polar_ax(3, (12, 4.5)); ciz_polar(ax[0], *tam(nec["dipol"]["e_kesit"]), YES); polar_ayar(ax[0], -20, 5, f"λ/2 dipol, en çok {nec['dipol']['kazanc']:.1f} dBi".replace(".", ","))
    tm = np.arange(0, 91, 3); g = nec["monopol"]["e_kesit"]; ciz_polar(ax[1], np.r_[-tm[::-1], tm], np.r_[g[::-1], g], BAK); polar_ayar(ax[1], -20, 6, f"λ/4 monopol, sonsuz toprak, {nec['monopol']['kazanc']:.1f} dBi".replace(".", ","))
    for (k, v), c in zip(nec["dipol_boy"].items(), (YES, BAK, MAV, KIR)): ciz_polar(ax[2], *tam(v["kesit"]), c, label=f"{k.replace('.', ',')} λ: {v['kazanc']:.1f} dBi".replace(".", ","))
    polar_ayar(ax[2], -20, 6, "Dipol boyu büyüdükçe"); ax[2].legend(loc="upper left", bbox_to_anchor=(1.08, 1), fontsize=12); fig.tight_layout(); kaydet(fig, "desen_dipol")
    fig, ax = polar_ax(2, (9.8, 5.6)); a = ax[0]
    for k, c in (("yagi3", BAK), ("yagi6", YES)):
        v = nec[k]; e = np.array(v["e_kesit"]); p = np.linspace(0, 360, len(e)); ciz_polar(a, p, e, c, label=f"{k[-1]} eleman: {v['kazanc']:.1f} dBi, ön/arka {v['on_arka']:.0f} dB".replace(".", ","))
    polar_ayar(a, -20, 13, "Yagi-Uda, 868 MHz (NEC2)"); a.legend(loc="lower center", bbox_to_anchor=(.5, -.22), fontsize=13)
    a = ax[1]
    for n, c in ((3, GRI), (5, BAK), (10, YES)):
        v = nec[f"sarmal{n}"]; ciz_polar(a, np.r_[-tm[::-1], tm], np.r_[v["kesit2"][::-1], v["kesit"]], c, label=f"{n} tur: {v['kazanc']:.1f} dBi (Kraus formülü {A.sarmal_eksenel(2.45e9, n, 1, .23)[0]:.1f})".replace(".", ","))
    polar_ayar(a, -20, 13, "Eksenel sarmal, 2,45 GHz (NEC2)"); a.legend(loc="lower center", bbox_to_anchor=(.5, -.3), fontsize=13); [q.set_xticks(q.get_xticks(), ["0°", "45°", "90°", "135°", "", "225°", "270°", "315°"]) for q in ax]; fig.tight_layout(); kaydet(fig, "desen_yonlu")
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.4)); K = nec["kart"]; x = [k["L_mm"] for k in K]; ax[0].plot(x, [k["bw_vswr2_mhz"] for k in K], "o-", color=YES, ms=7); ax[0].set(xlabel="Toprak düzleminin boyu (mm)", ylabel="Eşlenebilir bant (MHz, VSWR ≤ 2)", ylim=(0, 600)); ax[0].set_title("868 MHz: kart antenin yarısıdır"); ax[0].axvline(.4 * 345 - 20, color="white", lw=0)
    ax[0].annotate("kart + anten ≈ λ/2\n(en geniş bant)", (120, 536), (150, 420), arrowprops=dict(arrowstyle="->", color=INK)); a = ax[1]; r = [k["Z"][0] for k in K]; xx = [k["Z"][1] for k in K]; a.plot(x, r, "o-", color=BAK, ms=7, label="Direnç R"); a.plot(x, xx, "o-", color=MAV, ms=7, label="Reaktans X"); a.axhline(0, color=GRI, lw=1); a.set(xlabel="Toprak düzleminin boyu (mm)", ylabel="Giriş empedansı (Ω)"); a.legend(); a.set_title("Aynı 80 mm tel, kart değişince"); fig.tight_layout(); kaydet(fig, "kart_boyu_868")
    # Chu
    fig, ax = eks(8, 4.8); a = np.logspace(-3, -.75, 200)
    for f, ad, c in ((433e6, "433 MHz", MOR), (868e6, "868 MHz", YES), (1.575e9, "1,575 GHz", MAV), (2.45e9, "2,45 GHz", BAK)):
        y = [min(100 * A.chu_bw(q, f, .7), 100) for q in a]; ax.loglog(a * 1000, y, color=c); i = np.argmin(abs(np.array(y) - 1.4)); ax.text(a[i] * 1000 * .95, 1.4, ad, rotation=62, ha="right", fontsize=12.5)
    ax.set(xlabel="Anten + kart kısmını saran kürenin yarıçapı (mm)", ylabel="En geniş olası bant (%), verim %70", ylim=(.05, 100), xlim=(3, 150)); ax.xaxis.set_major_formatter(fmt); ax.yaxis.set_major_formatter(fmt); ax.axhline(100 * 83.5 / 2442, color=BAK, lw=1.2, ls=":"); ax.text(145, 3.7, "2,4 GHz ISM bandı %3,4 ister", fontsize=12, ha="right"); kaydet(fig, "chu")
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.4)); th = np.linspace(-90, 90, 1801); a = ax[0]
    for n, c in ((4, GRI), (8, BAK), (16, YES)): a.plot(th, [max(20 * math.log10(A.dizi_faktoru(n, .5, x) + 1e-6), -40) for x in th], color=c, label=f"{n} eleman, +{10 * math.log10(n):.0f} dB")
    a.set(xlabel="Açı (°)", ylabel="Dizi faktörü (dB)", ylim=(-40, 1)); a.legend(loc="lower center", fontsize=12, bbox_to_anchor=(.5, -.42), ncols=3, columnspacing=1); a.set_title("Eleman sayısı hüzmeyi daraltır"); a = ax[1]
    for d, c in ((.5, YES), (.8, KIR)): a.plot(th, [max(20 * math.log10(A.dizi_faktoru(8, d, x, 45) + 1e-6), -40) for x in th], color=c, label=f"d = {d:g} λ".replace(".", ","))
    a.set(xlabel="Açı (°)", ylim=(-40, 1)); a.legend(loc="lower center", bbox_to_anchor=(.5, -.42), ncols=2); a.set_title("45° tarama: d > λ/2'de ızgara lobu"); a.annotate("ızgara lobu", (-33, -1), (-85, -5), fontsize=12.5, arrowprops=dict(arrowstyle="->", color=INK)); fig.tight_layout(); kaydet(fig, "dizi")
    fig, ax = eks(); d = np.linspace(0, 1.5, 300); from numpy import i0; J = np.array([np.mean(np.cos(2 * np.pi * x * np.sin(np.linspace(0, np.pi, 400)))) for x in d]); ax.plot(d, J**2, color=YES); ax.axhspan(0, .3, color=ACK); ax.text(.95, .24, "MIMO için iyi bölge (ρe < 0,3)", fontsize=12.5); ax.set(xlabel="Anten aralığı (λ)", ylabel="Zarf korelasyonu ρe (Clarke modeli)", ylim=(0, 1), xlim=(0, 1.5)); ax.annotate("2,45 GHz'de λ/4 = 31 mm", (.25, .22), (.35, .6), arrowprops=dict(arrowstyle="->", color=INK), fontsize=12.5); kaydet(fig, "mimo_korelasyon")


def fdtd_():
    p = KOK / "veri/fdtd_sonuclar.json"
    if not p.exists(): print("fdtd yok"); return
    F = json.load(open(p, encoding="utf-8")); f = np.array(F["f"]) / 1e9; from matplotlib.colors import LinearSegmentedColormap as LC; cm = LC.from_list("y", ["#F4F8F6", "#9FCDB9", "#0F7A55", "#08382A"]); K = F["secilen"]; km = LC.from_list("i", ["#1F6FA8", "#F7F9F8", "#C8791C"])
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.6)); a = ax[0]
    for r, c in zip(F["ifa_kol"], (GRI, MAV, BAK, YES)): a.plot(f, r["egri"], color=c, label=f"kol {r['kol']:.1f} mm → {r['f0']:.2f} GHz".replace(".", ","))
    a.axvspan(2.4, 2.4835, color=ACK); a.axhline(-10, color=GRI, ls=":", lw=1.2); a.set(xlabel="Frekans (GHz)", ylabel="S11 (dB)", ylim=(-26, 0), xlim=(1.8, 3.4)); a.legend(fontsize=12, loc="lower left"); a.set_title("Kol boyu rezonansı ayarlar")
    d = np.load(KOK / "veri/ifa_akim.npz"); a = ax[1]; J = d["J"]; J = 20 * np.log10(J / np.percentile(J, 99.8) + 1e-4); im = a.pcolormesh(d["x"], d["y"], J.T, cmap=cm, vmin=-35, vmax=0, shading="nearest"); a.set(xlim=(-3, 29), ylim=(-3, 43), aspect="equal", xlabel="mm", ylabel="mm"); a.grid(False); cb = fig.colorbar(im, ax=a); cb.set_label("Üst yüz akımı (dB)"); cb.outline.set_visible(False); a.set_title("Akım: kart da ışır"); fig.tight_layout(); kaydet(fig, "ifa_fdtd")
    fig, ax = plt.subplots(1, 2, figsize=(11.4, 4.4)); a = ax[0]; k = F["kart"]; a.plot([r["L"] for r in k], [100 * r["toplam"] for r in k], "o-", color=YES, ms=7, label="toplam verim (eşleme dahil)"); a.plot([r["L"] for r in k], [100 * min(r["verim"], 1) for r in k], "o-", color=BAK, ms=7, label="ışıma verimi"); a.set(xlabel="Kart boyu (mm)", ylabel="Verim (%)", ylim=(0, 105)); a.legend(loc="lower right"); a.set_title("Kart boyu verimi belirler"); a = ax[1]; k = F["yukseklik"]; a.plot([r["yuk"] for r in k], [r["bant"] for r in k], "o-", color=YES, ms=7); a.set(xlabel="Anten kolunun topraktan yüksekliği (mm)", ylabel="−10 dB bandı (MHz)", ylim=(0, None)); a.set_title("Yükseklik bant getirir"); fig.tight_layout(); kaydet(fig, "ifa_kart_yukseklik")
    fig, ax = eks(8.4, 5.0); C = [F["temel"]] + F["cevre"]; ad = ["Referans (boşta)"] + [r["ad"].replace(" (εr 3), 1 mm boşluk", "").replace("Anten altında toprak bakırı", "Altında toprak bakırı") for r in F["cevre"]]; v = [100 * r["toplam"] for r in C]; y = np.arange(len(C))[::-1]; ax.barh(y, v, height=.62, color=[YES] + [BAK] * (len(C) - 1))
    for yy, r, q in zip(y, C, v): ax.text(q + 1.5, yy, f"%{q:.0f}   S11 {r['s11_2450']:.1f} dB".replace(".", ",").replace("-", "−"), va="center", fontsize=14)
    ax.set_yticks(y, ad, fontsize=14.5, color=INK); ax.set(xlabel="2,45 GHz'de toplam verim (%)", xlim=(0, 125), xticks=[0, 25, 50, 75, 100]); ax.grid(axis="y", visible=False); kaydet(fig, "ifa_cevre")
    fig, ax = plt.subplots(1, 3, figsize=(12.4, 4.2)); a = ax[0]
    for r, c in zip(F["yama"], (GRI, YES, BAK)): a.plot(f, r["egri"], color=c, label=f"besleme {r['y0']:.1f} mm".replace(".", ","))
    a.axhline(-10, color=GRI, ls=":", lw=1.2); a.set(xlabel="Frekans (GHz)", ylabel="S11 (dB)", xlim=(2.2, 2.7)); a.legend(fontsize=12, loc="lower left"); a.set_title("Yama S11")
    d = np.load(KOK / "veri/yama_alan.npz"); Z = d["Ez"]; q = Z.ravel()[abs(Z).argmax()]; Z = np.real(Z / q * abs(q)); m = np.percentile(abs(Z), 99.7); a = ax[1]; a.pcolormesh(d["x"], d["y"], Z.T / m, cmap=km, vmin=-1, vmax=1, shading="nearest"); a.set(xlim=(0, 60), ylim=(0, 60), aspect="equal", xlabel="mm"); a.grid(False); a.add_patch(plt.Rectangle((11.25, 16), 37.5, 28, fill=False, ec=INK, lw=1.4)); a.set_title("Yama altında Ez (TM₁₀)")
    ax[2].remove(); a = fig.add_subplot(1, 3, 3, projection="polar"); r = F["yama_tam"]; t = np.arange(0, 181, 5); ciz_polar(a, np.r_[t, 360 - t[::-1]], np.r_[r["E"], r["E2"][::-1]], YES, label="E düzlemi"); ciz_polar(a, np.r_[t, 360 - t[::-1]], np.r_[r["H"], r["H2"][::-1]], BAK, label="H düzlemi"); polar_ayar(a, -20, 5, f"Kazanç {r['G']:.1f} dBi".replace(".", ",")); a.legend(loc="lower center", bbox_to_anchor=(.5, -.32), ncols=2, fontsize=12); fig.tight_layout(); kaydet(fig, "yama_fdtd")
    r = F["temel"]; fig, ax = polar_ax(3, (12, 4.4)); T36 = np.arange(0, 361, 5)
    for a, (s, b) in zip(ax, ((r["xy"], "Kart düzlemi"), (r["xz"] + r["xz2"][::-1][1:], "Dik kesit (genişlik)"), (r["yz"] + r["yz2"][::-1][1:], "Dik kesit (boy)"))): ciz_polar(a, T36, np.array(s), YES); polar_ayar(a, -15, 5, b); a.set_yticks([-10, 0])
    fig.tight_layout(); kaydet(fig, "ifa_desen")


def devre_():
    fig, ax = eks(); pin = np.linspace(-50, 5, 300); G, iip3 = 15, -5
    lin = pin + G; p1 = iip3 - 9.6; out = G + pin - 10 * np.log10(1 + (10 ** ((pin - p1) / 10)) * (10 ** .1 - 1)); ax.plot(pin, np.where(pin < 2, out, np.nan), color=YES, label="temel işaret"); ax.plot(pin, lin, color=YES, lw=1.2, ls="--"); im = 3 * pin - 2 * iip3 + G; ax.plot(pin, np.where(im < 8, im, np.nan), color=KIR, label="3. derece ara modülasyon"); ax.plot(iip3, iip3 + G, "o", color=INK, ms=8); ax.text(iip3 - 2, iip3 + G + 2.5, "IP3", ha="right", weight="bold"); ax.plot(p1, p1 + G - 1, "o", color=BAK, ms=8); ax.text(p1 - .5, p1 + G + 3, "P1dB = IIP3 − 9,6 dB", fontsize=12.5, ha="right"); ax.set(xlabel="Giriş gücü (dBm)", ylabel="Çıkış gücü (dBm)", ylim=(-90, 22), xlim=(-50, 5)); ax.legend(loc="lower right"); kaydet(fig, "ip3")
    fig, ax = eks(); f = np.logspace(5, 11, 100); ax.loglog(f, [T.deri_kalinligi_m(q) * 1e6 for q in f], color=YES); ax.axhline(35, color=BAK, ls="--", lw=1.4); ax.text(1.6e9, 39, "1 oz bakır = 35 µm", fontsize=12.5)
    for q, ad in ((13.56e6, "13,56 MHz"), (868e6, "868 MHz"), (2.45e9, "2,45 GHz"), (77e9, "77 GHz")): v = T.deri_kalinligi_m(q) * 1e6; ax.plot(q, v, "o", color=YES, ms=8); ax.text(q * (1.25 if q < 5e10 else .75), v * 1.05, f"{ad}: {v:.2g} µm".replace(".", ","), fontsize=12.5, ha="left" if q < 5e10 else "right", va="bottom" if q < 5e10 else "top")
    ax.set(xlabel="Frekans (Hz)", ylabel="Bakırda deri kalınlığı (µm)", xlim=(1e5, 2e11), ylim=(.15, 300)); ax.yaxis.set_major_formatter(fmt); kaydet(fig, "deri")


if __name__ == "__main__":
    for fn in (yayilim, mod, radar_, hat_, esleme_, anten_, devre_, fdtd_): fn()
