"""LoRa: havada kalma süresi, veri hızı, duyarlılık, görev çevrimi."""
import math
from .temel import duyarlilik_dbm

SNR_MIN = {5: -2.5, 6: -5.0, 7: -7.5, 8: -10.0, 9: -12.5, 10: -15.0, 11: -17.5, 12: -20.0}


def sembol_s(sf, bw_hz):
    return 2**sf / bw_hz


def bit_hizi(sf, bw_hz, cr=1):
    """cr: 1..4 -> 4/5..4/8"""
    return sf * bw_hz / 2**sf * 4 / (4 + cr)


def havada_kalma_s(yuk_bayt, sf, bw_hz=125e3, cr=1, onsoz=8, crc=True, acik_baslik=True):
    """Semtech AN1200.13 (SX127x formülü)"""
    ts = sembol_s(sf, bw_hz)
    de = 1 if ts >= 0.016 else 0
    ih = 0 if acik_baslik else 1
    pay = 8 * yuk_bayt - 4 * sf + 28 + 16 * int(crc) - 20 * ih
    n = 8 + max(math.ceil(pay / (4 * (sf - 2 * de))) * (cr + 4), 0)
    return (onsoz + 4.25 + n) * ts


def duyarlilik(sf, bw_hz=125e3, nf_db=6.0):
    return duyarlilik_dbm(bw_hz, nf_db, SNR_MIN[sf])


def saatte_en_cok_mesaj(yuk_bayt, sf, gorev=0.01, **kw):
    return int(3600 * gorev / havada_kalma_s(yuk_bayt, sf, **kw))
