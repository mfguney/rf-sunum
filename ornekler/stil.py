"""Şekillerin ortak görünümü"""
import pathlib, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
KOK = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK)); SEK = KOK / "sekiller"; SEK.mkdir(exist_ok=True)
INK, YES, BAK, MAV, KIR, MOR, GRI, ACK = "#14201B", "#0F7A55", "#C8791C", "#1F6FA8", "#B5403A", "#6B5CA5", "#6B7A73", "#EEF4F0"
SIRA = [YES, BAK, MAV, KIR, MOR]
_f = {f.name for f in fm.fontManager.ttflist}
plt.rcParams.update({"font.family": next((x for x in ("Carlito", "Calibri", "DejaVu Sans") if x in _f), "DejaVu Sans"), "font.size": 14, "axes.edgecolor": "#9AA8A1",
    "axes.labelcolor": INK, "text.color": INK, "xtick.color": GRI, "ytick.color": GRI, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": "#DDE5E0", "grid.linewidth": .8, "axes.axisbelow": True, "lines.linewidth": 2.2, "legend.frameon": False,
    "axes.prop_cycle": plt.cycler(color=SIRA), "axes.titlesize": 15, "axes.titleweight": "bold", "axes.titlelocation": "left", "mathtext.fontset": "dejavusans", "savefig.dpi": 170})


from matplotlib.ticker import ScalarFormatter as _SF
_eski = _SF.__call__
_SF.__call__ = lambda self, x, pos=None: _eski(self, x, pos).replace(".", ",")   # ondalık virgül


def kaydet(fig, ad, sik=True):
    fig.savefig(SEK / f"{ad}.png", bbox_inches="tight" if sik else None, pad_inches=.06, facecolor="white"); plt.close(fig)


def eks(w=7.4, h=4.7, **k):
    return plt.subplots(figsize=(w, h), **k)


def not_(ax, x, y, s, **k):
    k = {"fontsize": 12.5, "color": INK, **k}; return ax.text(x, y, s, **k)
