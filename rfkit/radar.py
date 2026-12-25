"""Radar hesapları: menzil denklemi, FMCW, darbe-Doppler."""
import math
from .temel import C0, KB, dalga_boyu, dbm_w


def menzil_cozunurlugu_m(bw_hz):
    return C0 / (2 * bw_hz)


def fmcw_max_menzil_m(fs_hz, egim_hz_s, karmasik=True):
    """Karmaşık (I/Q) örnekleyicide fs*c/(2S), gerçel örneklemede yarısı"""
    return (1 if karmasik else 0.5) * fs_hz * C0 / (2 * egim_hz_s)


def fmcw_vurus_hz(r_m, egim_hz_s):
    return 2 * r_m * egim_hz_s / C0


def max_hiz_ms(f_hz, tc_s):
    """Belirsizliksiz en büyük hız ± λ/(4 Tc)"""
    return dalga_boyu(f_hz) / (4 * tc_s)


def hiz_cozunurlugu_ms(f_hz, n_chirp, tc_s):
    return dalga_boyu(f_hz) / (2 * n_chirp * tc_s)


def aci_cozunurlugu_deg(n_sanal, d_lam=0.5):
    """Boresight'ta λ/(N d)"""
    return math.degrees(1 / (n_sanal * d_lam))


def doppler_hz(v_ms, f_hz):
    return 2 * v_ms / dalga_boyu(f_hz)


def radar_menzil_m(pt_dbm, g_tx_dbi, g_rx_dbi, f_hz, rcs_m2, snr_min_db, t_coh_s, nf_db, kayip_db=0.0):
    """Tutarlı işlem süresi T_coh ile (FMCW): R = [Pt Gt Gr λ² σ T / ((4π)³ kT0 F L SNR)]^(1/4)"""
    pay = dbm_w(pt_dbm) * 10 ** ((g_tx_dbi + g_rx_dbi) / 10) * dalga_boyu(f_hz) ** 2 * rcs_m2 * t_coh_s
    payda = (4 * math.pi) ** 3 * KB * 290 * 10 ** ((nf_db + kayip_db + snr_min_db) / 10)
    return (pay / payda) ** 0.25


def darbe_max_menzil_m(prf_hz):
    return C0 / (2 * prf_hz)


def kor_menzil_m(tau_s):
    return C0 * tau_s / 2
