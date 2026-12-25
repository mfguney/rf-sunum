"""docs/ ve README içindeki bütün python kod bloklarını çalıştırır."""
import pathlib
import re
import shutil
import pytest
KOK = pathlib.Path(__file__).resolve().parents[1]
BLOK = [(p.name, i, b) for p in [KOK / "README.md", *sorted((KOK / "docs").glob("*.md"))]
        for i, b in enumerate(re.findall(r"```python\n(.*?)```", p.read_text(encoding="utf-8"), re.S))]


@pytest.mark.parametrize("ad,i,kod", BLOK, ids=[f"{a}-{i}" for a, i, _ in BLOK])
def test_blok(ad, i, kod, monkeypatch):
    if "fdtd_pcb" in kod and not shutil.which("gcc"):
        pytest.skip("gcc yok")
    for modul, isaret in (("PyNEC", "nec_simulasyonlar"), ("skrf", "skrf")):
        if isaret in kod:
            pytest.importorskip(modul)
    monkeypatch.chdir(KOK)
    monkeypatch.syspath_prepend(str(KOK))
    exec(compile(kod, f"{ad}[{i}]", "exec"), {})
