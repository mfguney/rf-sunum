"""PCB antenleri için FDTD arayüzü: yama ve ters-F (IFA) örnekleri, S11, verim, uzak alan.
Gerekenler: gcc, numpy.   Kullanım: python ornekler/fdtd_pcb.py   ->  veri/fdtd_sonuclar.json"""
import ctypes, json, math, pathlib, subprocess, sys
import numpy as np
D = pathlib.Path(__file__).resolve().parent; KOK = D.parent
sys.path.insert(0, str(KOK))
C0 = 299792458.0; EPS0 = 8.8541878128e-12


def kutuphane():
    so = D / "fdtd.so"
    if not so.exists() or so.stat().st_mtime < (D / "fdtd.c").stat().st_mtime:
        subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", "-o", str(so), str(D / "fdtd.c"), "-lm"], check=True)
    return ctypes.CDLL(str(so))


def eksen(a, b, d, pay, oran=1.2, dmax=3.0):
    """[a,b] arası düzgün d (mm), iki yanda büyüyen adımlarla 'pay' mm hava"""
    n = round((b - a) / d); ic = [a + i * (b - a) / n for i in range(n + 1)]
    dis, x, s = [], 0, d
    while x < pay: s = min(s * oran, dmax); x += s; dis.append(x)
    return np.array([a - x for x in dis[::-1]] + ic + [b + x for x in dis])


class PCB:
    """Koordinatlar mm. Kart: x[0,W] y[0,L], dielektrik z[0,h]; alt bakır z=0, üst bakır z=h."""
    def __init__(s, W, L, h, er, tand, f0=2.45e9, d=0.5, nh=4, pay=28):
        s.h = h; s.x = eksen(0, W, d, pay); s.y = eksen(0, L, d, pay); s.z = eksen(0, h, h / nh, pay)
        s.nx, s.ny, s.nz = len(s.x) - 1, len(s.y) - 1, len(s.z) - 1
        sh = (s.nx, s.ny, s.nz); s.er = np.ones(sh, np.float32); s.sg = np.zeros(sh, np.float32)
        s.k0, s.k1 = s.ix(s.z, 0), s.ix(s.z, h); s.f0 = f0
        s.blok(0, W, 0, L, 0, h, er, 2 * math.pi * f0 * EPS0 * er * tand)
        N = (s.nx + 1, s.ny + 1, s.nz + 1); s.p = [np.zeros(N, np.uint8) for _ in range(3)]

    @staticmethod
    def ix(v, x): return int(np.argmin(abs(v - x)))

    def blok(s, x0, x1, y0, y1, z0, z1, er, sg=0.0):
        i, j, k = s.ix, s.ix, s.ix
        sl = np.s_[i(s.x, x0):i(s.x, x1), j(s.y, y0):j(s.y, y1), k(s.z, z0):k(s.z, z1)]
        s.er[sl] = er; s.sg[sl] = sg

    def bakir(s, x0, x1, y0, y1, z):
        i0, i1, j0, j1, k = s.ix(s.x, x0), s.ix(s.x, x1), s.ix(s.y, y0), s.ix(s.y, y1), s.ix(s.z, z)
        s.p[0][i0:i1, j0:j1 + 1, k] = 1; s.p[1][i0:i1 + 1, j0:j1, k] = 1

    def metal_kutu(s, x0, x1, y0, y1, z0, z1):
        i0, i1, j0, j1, k0, k1 = s.ix(s.x, x0), s.ix(s.x, x1), s.ix(s.y, y0), s.ix(s.y, y1), s.ix(s.z, z0), s.ix(s.z, z1)
        s.p[0][i0:i1, j0:j1 + 1, k0:k1 + 1] = 1; s.p[1][i0:i1 + 1, j0:j1, k0:k1 + 1] = 1; s.p[2][i0:i1 + 1, j0:j1 + 1, k0:k1] = 1

    def via(s, x, y): s.p[2][s.ix(s.x, x), s.ix(s.y, y), s.k0:s.k1] = 1

    def calistir(s, px, py, ns=14, f=None, dft=False, R=50.0, bw=2.2e9):
        dx, dy, dz = (np.diff(v) * 1e-3 for v in (s.x, s.y, s.z))
        dt = 0.97 / (C0 * math.sqrt(dx.min() ** -2 + dy.min() ** -2 + dz.min() ** -2)); nt = int(ns * 1e-9 / dt)
        vs, u = np.zeros(nt), np.zeros(nt); fd = f or s.f0
        N = (s.nx + 1) * (s.ny + 1) * (s.nz + 1); buf = np.zeros(12 * N, np.float32) if dft else None
        P = lambda a, t: a.ctypes.data_as(ctypes.POINTER(t)); dd, ff, uc, i, db = ctypes.c_double, ctypes.c_float, ctypes.c_ubyte, ctypes.c_int, ctypes.c_double
        er, sg = np.ascontiguousarray(s.er), np.ascontiguousarray(s.sg)
        kutuphane().coz(i(s.nx), i(s.ny), i(s.nz), P(dx, dd), P(dy, dd), P(dz, dd), P(er, ff), P(sg, ff), *(P(p, uc) for p in s.p),
                        i(s.ix(s.x, px)), i(s.ix(s.y, py)), i(s.k0), i(s.k1), db(R), db(s.f0), db(bw), db(dt), i(nt), db(fd), P(vs, dd), P(u, dd), P(buf, ff) if dft else None)
        fr = np.arange(1.6e9, 3.4e9, 5e6); n = np.arange(nt)
        E1 = np.exp(-2j * np.pi * fr[:, None] * (n + 1) * dt); E2 = np.exp(-2j * np.pi * fr[:, None] * (n + .5) * dt)
        g = 2 * (E1 @ u) / (E2 @ vs) - 1
        s.kalan = float(np.abs(u[-nt // 20:]).max() / np.abs(u).max())
        if not dft: return fr, g
        A = buf.reshape(6, 2, s.nx + 1, s.ny + 1, s.nz + 1); A = (A[:, 0] + 1j * A[:, 1]) * 8
        n8 = n[::8]; U = np.sum(u[::8] * np.exp(-2j * np.pi * fd * (n8 + 1) * dt)) * 8; V = np.sum(vs[::8] * np.exp(-2j * np.pi * fd * (n8 + .5) * dt)) * 8
        Pin = 0.5 * np.real(U * np.conj((V - U) / R))
        return fr, g, A, Pin, s.uzak(A, fd, Pin)

    def uzak(s, A, f, Pin, m=5):
        """Kapalı kutuda E/H -> uzak alan. Döner: verim, yönlülük, kazanç ızgarası"""
        k = 2 * np.pi * f / C0; eta = 376.73
        xs, ys, zs = s.x * 1e-3, s.y * 1e-3, s.z * 1e-3; i0, i1, j0, j1, k0, k1 = m, s.nx - m, m, s.ny - m, m, s.nz - m
        mid = lambda v: (v[1:] + v[:-1]) / 2
        th = np.radians(np.arange(0, 181, 5)); ph = np.radians(np.arange(0, 361, 5)); T, Ph = np.meshgrid(th, ph, indexing="ij")
        rh = np.stack([np.sin(T) * np.cos(Ph), np.sin(T) * np.sin(Ph), np.cos(T)]); NN = np.zeros((3,) + T.shape, complex); LL = NN.copy(); Pr = 0
        Ex, Ey, Ez, Hx, Hy, Hz = A
        for ek, idx in ((0, i0), (0, i1), (1, j0), (1, j1), (2, k0), (2, k1)):
            sg = 1 if idx in (i1,) and ek == 0 or idx == j1 and ek == 1 or idx == k1 and ek == 2 else -1
            r0, r1, r2 = slice(i0, i1), slice(j0, j1), slice(k0, k1); up = lambda sl: slice(sl.start + 1, sl.stop + 1)
            if ek == 0:   # yüz merkezinde: Ey(i,j+.5,k) Ez(i,j,k+.5) Hy(i+.5,j,k+.5) Hz(i+.5,j+.5,k)
                e1 = (Ey[idx, r1, r2] + Ey[idx, r1, up(r2)]) / 2; e2 = (Ez[idx, r1, r2] + Ez[idx, up(r1), r2]) / 2
                h1 = (Hy[idx, r1, r2] + Hy[idx, up(r1), r2] + Hy[idx - 1, r1, r2] + Hy[idx - 1, up(r1), r2]) / 4
                h2 = (Hz[idx, r1, r2] + Hz[idx, r1, up(r2)] + Hz[idx - 1, r1, r2] + Hz[idx - 1, r1, up(r2)]) / 4
                a, b = mid(ys)[r1], mid(zs)[r2]; dA = np.outer(np.diff(ys)[r1], np.diff(zs)[r2]); E = [0 * e1, e1, e2]; H = [0 * h1, h1, h2]; Y, Z = np.meshgrid(a, b, indexing="ij"); pos = [np.full_like(Y, xs[idx]), Y, Z]
            elif ek == 1:
                e1 = (Ex[r0, idx, r2] + Ex[r0, idx, up(r2)]) / 2; e2 = (Ez[r0, idx, r2] + Ez[up(r0), idx, r2]) / 2
                h1 = (Hx[r0, idx, r2] + Hx[up(r0), idx, r2] + Hx[r0, idx - 1, r2] + Hx[up(r0), idx - 1, r2]) / 4
                h2 = (Hz[r0, idx, r2] + Hz[r0, idx, up(r2)] + Hz[r0, idx - 1, r2] + Hz[r0, idx - 1, up(r2)]) / 4
                a, b = mid(xs)[r0], mid(zs)[r2]; dA = np.outer(np.diff(xs)[r0], np.diff(zs)[r2]); E = [e1, 0 * e1, e2]; H = [h1, 0 * h1, h2]; X, Z = np.meshgrid(a, b, indexing="ij"); pos = [X, np.full_like(X, ys[idx]), Z]
            else:
                e1 = (Ex[r0, r1, idx] + Ex[r0, up(r1), idx]) / 2; e2 = (Ey[r0, r1, idx] + Ey[up(r0), r1, idx]) / 2
                h1 = (Hx[r0, r1, idx] + Hx[up(r0), r1, idx] + Hx[r0, r1, idx - 1] + Hx[up(r0), r1, idx - 1]) / 4
                h2 = (Hy[r0, r1, idx] + Hy[r0, up(r1), idx] + Hy[r0, r1, idx - 1] + Hy[r0, up(r1), idx - 1]) / 4
                a, b = mid(xs)[r0], mid(ys)[r1]; dA = np.outer(np.diff(xs)[r0], np.diff(ys)[r1]); E = [e1, e2, 0 * e1]; H = [h1, h2, 0 * h1]; X, Y = np.meshgrid(a, b, indexing="ij"); pos = [X, Y, np.full_like(X, zs[idx])]
            nn = [0, 0, 0]; nn[ek] = sg; cr = lambda u, v: [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
            J, M = cr(nn, H), [-c for c in cr(nn, E)]; Pr += np.sum(0.5 * np.real(cr(E, np.conj(H))[ek]) * sg * dA)
            pr = np.stack([p.ravel() for p in pos]); R = np.stack([rh[c].ravel() for c in range(3)])
            ex = np.exp(1j * k * (R.T @ pr))
            for c in range(3):
                NN[c] += (ex @ (J[c] * dA).ravel()).reshape(T.shape); LL[c] += (ex @ (M[c] * dA).ravel()).reshape(T.shape)
        tt = [np.cos(T) * np.cos(Ph), np.cos(T) * np.sin(Ph), -np.sin(T)]; pp = [-np.sin(Ph), np.cos(Ph), 0 * T]
        Nt, Np = sum(a * b for a, b in zip(tt, NN)), sum(a * b for a, b in zip(pp, NN)); Lt, Lp = sum(a * b for a, b in zip(tt, LL)), sum(a * b for a, b in zip(pp, LL))
        U = k**2 / (32 * np.pi**2 * eta) * (abs(Lp + eta * Nt) ** 2 + abs(Lt - eta * Np) ** 2)
        Pt = np.sum(U[:, :-1] * np.sin(T[:, :-1])) * np.radians(5) ** 2
        return dict(verim=float(Pr / Pin), D=float(10 * np.log10(4 * np.pi * U.max() / Pt)), G=float(10 * np.log10(4 * np.pi * U.max() / Pin)), kazanc=10 * np.log10(np.maximum(4 * np.pi * U / Pin, 1e-6)))


def yama_kart(L, W=None, y0=None, h=1.6, er=4.3, tand=0.02, kart=60, d=0.5):
    from rfkit.anten import yama
    p = yama(2.45e9, er, h * 1e-3); W = W or round(p["W"] * 1e3 * 2) / 2; y0 = p["inset50"] * 1e3 if y0 is None else y0
    m = PCB(kart, kart, h, er, tand, d=d); m.bakir(0, kart, 0, kart, 0)
    a, b = (kart - W) / 2, (kart - L) / 2; m.bakir(a, a + W, b, b + L, h)
    return m, (kart / 2, b + y0)


def ifa_kart(kol=17.5, yuk=5.0, besl=4.5, W=20, L=40, bos=7.5, h=1.6, er=4.3, tand=0.02, iz=1.0, d=0.5):
    """Üst kenarında ters-F olan iki katlı kart. Toprak y<=L-bos; anten şeridi y>L-bos bölgesinde."""
    m = PCB(W, L, h, er, tand, d=d); g = L - bos
    m.bakir(0, W, 0, g, 0)
    m.bakir(0, W, 0, g - 1.0, h)                      # üst toprak (besleme boşluğu hariç)
    x0 = 1.0
    m.bakir(x0, x0 + iz, g - 1.0, g + yuk, h)          # kısa devre kolu
    m.bakir(x0, x0 + kol, g + yuk - iz, g + yuk, h)    # ışıyan kol
    xf = x0 + iz / 2 + besl; m.bakir(xf - iz / 2, xf + iz / 2, g - 0.5, g + yuk, h)   # besleme kolu
    for x in np.arange(1, W, 2): m.via(x, g - 1.0); m.via(x, 1.0)
    for y in np.arange(1, g - 1, 2): m.via(0.5, y); m.via(W - 0.5, y)
    return m, (xf, g - 0.5)


def db(g): return 20 * np.log10(np.abs(g))


def ozet(fr, g):
    a = db(g); i = int(a.argmin()); l = r = i
    if a[i] <= -10:
        while l > 0 and a[l - 1] <= -10: l -= 1
        while r < len(a) - 1 and a[r + 1] <= -10: r += 1
    return dict(f0=fr[i] / 1e9, s11=float(a[i]), bant=(fr[r] - fr[l]) / 1e6, alt=fr[l] / 1e9, ust=fr[r] / 1e9)


def _kayit(ad, fr, g, uz=None, **ek):
    z = 50 * (1 + g) / (1 - g); i = int(abs(fr - 2.45e9).argmin())
    r = dict(ad=ad, **{k: float(v) for k, v in ozet(fr, g).items()}, s11_2450=float(db(g)[i]), Z=[float(z[i].real), float(z[i].imag)], egri=np.round(db(g), 2).tolist(), **ek)
    if uz: r.update(verim=uz["verim"], D=uz["D"], G=uz["G"], uyum=float(1 - abs(g[i]) ** 2), toplam=float(uz["verim"] * (1 - abs(g[i]) ** 2)))
    print(ad, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k not in ("egri", "ad")}, flush=True)
    return r


def _tam(m, p, ns=8):
    fr, g, A, Pin, uz = m.calistir(*p, ns=ns, dft=True, f=2.45e9); return fr, g, A, uz


def main():
    R = dict(f=np.arange(1.6e9, 3.4e9, 5e6).tolist()); K = dict(kol=20.5, yuk=5.0, besl=5.5, W=26)
    R["ifa_kol"] = []
    for kol in (18.5, 19.5, 20.5, 21.5):
        m, p = ifa_kart(**{**K, "kol": kol}); R["ifa_kol"].append(_kayit(f"kol {kol}", *m.calistir(*p, ns=8), kol=kol))
    en = min(R["ifa_kol"], key=lambda r: r["s11_2450"]); K["kol"] = en["kol"]; R["secilen"] = K
    m, p = ifa_kart(**K); fr, g, A, uz = _tam(m, p); R["temel"] = _kayit("temel", fr, g, uz, xy=uz["kazanc"][18].tolist(), xz=uz["kazanc"][:, 0].tolist(), yz=uz["kazanc"][:, 18].tolist(), yz2=uz["kazanc"][:, 54].tolist(), xz2=uz["kazanc"][:, 36].tolist())
    Jm = np.sqrt(abs(A[3][:, :, m.k1] - A[3][:, :, m.k1 - 1]) ** 2 + abs(A[4][:, :, m.k1] - A[4][:, :, m.k1 - 1]) ** 2)
    np.savez_compressed(KOK / "veri" / "ifa_akim.npz", x=m.x, y=m.y, J=Jm.astype(np.float32))
    R["kart"] = []
    for L in (20, 25, 30, 40, 50, 60, 80):
        m, p = ifa_kart(**K, L=L); fr, g, A, uz = _tam(m, p); R["kart"].append(_kayit(f"kart {L}", fr, g, uz, L=L))
    R["cevre"] = []
    def dene(ad, fn):
        m, p = ifa_kart(**K); ek = fn(m) or {}; fr, g, A, uz = _tam(m, p); R["cevre"].append(_kayit(ad, fr, g, uz, **ek))
    g0 = 40 - 7.5
    dene("Anten altında toprak bakırı", lambda m: m.bakir(0, 26, g0, 40, 0))
    for d in (2, 5, 10):
        def pl(m, d=d):
            k = m.ix(m.z, -d); m.metal_kutu(0, 26, g0 - 10, 40, m.z[k - 1], m.z[k]); return dict(ger=float(-m.z[k]))
        dene(f"Altta metal/pil, {d} mm", pl)
    dene("Plastik kapak 2 mm (εr 3), 1 mm boşluk", lambda m: m.blok(-3, 29, -3, 43, 2.6, 4.6, 3.0, 2 * math.pi * 2.45e9 * EPS0 * 3 * .01))
    for d in (2, 10):
        dene(f"İnsan dokusu, {d} mm", lambda m, d=d: m.blok(-20, 46, -20, 60, -d - 20, -d, 39.2, 1.8))
    R["yukseklik"] = []
    for yuk, kol in ((2.5, 22.5), (3.5, 21.5), (5, K["kol"]), (7, 18.5)):
        m, p = ifa_kart(**{**K, "yuk": yuk, "kol": kol}, bos=yuk + 2.5); fr, g, A, uz = _tam(m, p); R["yukseklik"].append(_kayit(f"yükseklik {yuk}", fr, g, uz, yuk=yuk, kol=kol))
    R["yama"] = []
    for y0 in (5.5, 7.0, 8.5):
        m, p = yama_kart(28.0, y0=y0); R["yama"].append(_kayit(f"yama y0={y0}", *m.calistir(*p, ns=12), y0=y0))
    en = min(R["yama"], key=lambda r: r["s11"]); m, p = yama_kart(28.0, y0=en["y0"]); fr, g, A, uz = _tam(m, p, 12)
    R["yama_tam"] = _kayit("yama", fr, g, uz, y0=en["y0"], E=uz["kazanc"][:, 18].tolist(), E2=uz["kazanc"][:, 54].tolist(), H=uz["kazanc"][:, 0].tolist(), H2=uz["kazanc"][:, 36].tolist())
    np.savez_compressed(KOK / "veri" / "yama_alan.npz", x=m.x, y=m.y, Ez=(A[2][:, :, 2 + m.k0 - 1]).astype(np.complex64))
    (KOK / "veri" / "fdtd_sonuclar.json").write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
