"""Test hlášky v tools/kontrola.py o příbuzných (SIDE) bez pole vztah – ti ve stromu na webu chybí.

Z kořene repozitáře:
  python3 -I tests/kontrola/test_vztah.py skills/rodokmen/tools/kontrola.py
"""
import os, shutil, subprocess, sys, tempfile

KONTROLA = os.path.abspath(sys.argv[1])
SABLONA = os.path.join(os.path.dirname(os.path.dirname(KONTROLA)), "template", "data")
V = []


def check(nazev, ok, detail=""):
    V.append(bool(ok))
    print(("OK   " if ok else "CHYBA ") + nazev + ("" if ok or not detail else f"\n    {detail}"))


def hlasky(side):
    with tempfile.TemporaryDirectory() as d:
        shutil.copytree(SABLONA, os.path.join(d, "data"))
        os.mkdir(os.path.join(d, "tools"))
        for f in os.listdir(os.path.dirname(KONTROLA)):
            if f.endswith(".py"):
                shutil.copy(os.path.join(os.path.dirname(KONTROLA), f), os.path.join(d, "tools"))
        with open(os.path.join(d, "data", "osoby.py"), "w", encoding="utf-8") as f:
            f.write(f"P = {{1: dict(n='Jan Novák', st='fam'), 2: dict(n='Petr Novák', st='fam')}}\nSIDE = {side!r}\nLINES = {{}}\nISSUES = []\n")
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", "tools/kontrola.py"], cwd=d, capture_output=True, text=True, encoding="utf-8")
        assert "Traceback" not in r.stderr, r.stderr
        return [x for x in (r.stdout + r.stderr).splitlines() if "bez pole vztah" in x]


def osoba(i, **kw):
    return dict(k=2, n=f"Josef {i}", t="Bratr Petra.", r=[], **kw)


check("se vztahem se nic nehlásí", hlasky([osoba(1, vztah="sourozenec", st="fam", sex="M")]) == [])
check("bez příbuzných se nic nehlásí", hlasky([]) == [])
h = hlasky([osoba(1, vztah="pribuzny")] + [osoba(i) for i in range(2, 9)])
check("bez vztahu: jedna hláška s počtem", len(h) == 1 and "7 z 8" in h[0], h)
check("vypíše prvních pět jmen", h and "Josef 2 (k=2)" in h[0] and "Josef 6" in h[0] and "Josef 7" not in h[0] and h[0].endswith("…"), h)
sys.exit(0 if all(V) else 1)
