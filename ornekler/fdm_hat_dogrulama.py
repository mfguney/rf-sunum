"""2B Laplace (sonlu fark) çözücüyle mikroşerit / GCPW formüllerinin bağımsız kontrolü.
Kullanım: python ornekler/fdm_hat_dogrulama.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from rfkit.temel import EPS0, C0
from rfkit import hat


def kapasite(w, s, h, er, t=0.035, d=None):
    """Yarım kesit (simetri x=0). s=None -> mikroşerit. mm cinsinden. C [F/m]"""
    d = d or min(w, h, s or 1e9) / 12
    X = max(w / 2 + (s or 0) + 8 * h, 4 * w)
    # geometrik büyüyen ağ
    def eks(kritik, son):
        p = [0.0]
        kritik = sorted(set(k for k in kritik if 0 < k < son)) + [son]
        for i, k in enumerate(kritik):
            uz = k - p[-1]
            if i == len(kritik) - 1:       # son bölge: büyüyen
                adim, x = d, p[-1]
                while x < k - 1e-9:
                    x = min(x + adim, k); p.append(x); adim *= 1.12
            else:
                n = max(int(np.ceil(uz / d)), 2)
                p += list(p[-1] + uz * np.arange(1, n + 1) / n)
        return np.array(p)
    kx = [w / 2] + ([w / 2 + s] if s else [])
    x = eks(kx, X); y = eks([h, h + t], h + t + 10 * h + 2 * w)
    nx, ny = len(x), len(y); idx = lambda i, j: i * ny + j
    dx, dy = np.diff(x), np.diff(y)
    ym = (y[:-1] + y[1:]) / 2
    eps = np.where(ym < h, er, 1.0)
    V = np.full((nx, ny), np.nan); e = 1e-9
    V[:, 0] = 0; V[:, -1] = 0; V[-1, :] = 0
    ustte = (y >= h - e) & (y <= h + t + e)
    V[np.ix_(x <= w / 2 + e, ustte)] = 1
    if s: V[np.ix_(x >= w / 2 + s - e, ustte)] = 0

    def coz(ep):
        R, Cc, D, b = [], [], [], np.zeros(nx * ny)
        W = 0
        # hücre katsayıları (kutu entegrasyonu)
        gx = np.zeros((nx - 1, ny)); gy = np.zeros((nx, ny - 1))
        for j in range(ny):
            hh = (dy[j - 1] * ep[j - 1] / 2 if j > 0 else 0) + (dy[j] * ep[j] / 2 if j < ny - 1 else 0)
            gx[:, j] = hh / dx
        for i in range(nx):
            ww = (dx[i - 1] / 2 if i > 0 else 0) + (dx[i] / 2 if i < nx - 1 else 0)
            gy[i, :] = ww * ep / dy
        kenar = [(idx(i, j), idx(i + 1, j), gx[i, j]) for i in range(nx - 1) for j in range(ny)] + \
                [(idx(i, j), idx(i, j + 1), gy[i, j]) for i in range(nx) for j in range(ny - 1)]
        a, c, g = map(np.array, zip(*kenar))
        N = nx * ny
        L = coo_matrix((np.r_[g, g, -g, -g], (np.r_[a, c, a, c], np.r_[a, c, c, a])), shape=(N, N)).tocsr()
        v = V.ravel(); sab = ~np.isnan(v); srb = ~sab
        u = np.where(sab, v, 0.0)
        u[srb] = spsolve(L[srb][:, srb], -L[srb][:, sab] @ v[sab])
        return u @ (L @ u) * EPS0 * 2     # simetri -> x2; W = C V^2
    return coz(eps), coz(np.ones_like(eps))


def z0(w, s, h, er, t=0.035):
    c, c0 = kapasite(w, s, h, er, t)
    return 1 / (C0 * (c * c0) ** 0.5), c / c0


if __name__ == "__main__":
    print(f"{'yapı':34s} {'formül':>8s} {'FDM':>8s}")
    for w, h, er in ((3.0, 1.6, 4.4), (0.38, 0.21, 4.2), (0.35, 0.18, 4.2), (1.1, 0.508, 3.66)):
        print(f"mikroşerit w={w} h={h} er={er:<12} {hat.mikroserit(w,h,er,0.035)[0]:8.2f} {z0(w,None,h,er)[0]:8.2f}")
    for w, s, h, er in ((1.0, 0.15, 1.6, 4.4), (0.9, 0.12, 0.8, 4.4), (0.34, 0.2, 0.21, 4.2), (0.33, 0.25, 0.18, 4.2)):
        print(f"GCPW w={w} s={s} h={h} er={er:<9} {hat.gcpw(w,s,h,er)[0]:8.2f} {z0(w,s,h,er)[0]:8.2f}   t≈0: {z0(w,s,h,er,0.002)[0]:.2f}")
