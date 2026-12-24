#!/usr/bin/env python3
"""Genera index.html (inglés) a partir de es/index.html (español).

La página se edita sólo en es/index.html. Si agregas texto nuevo, pon su
traducción en traduccion/ingles.py y corre:  python3 traduccion/traducir.py
Los títulos de notas y columnas se quedan en su idioma original.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ingles import TEXTOS

raiz = pathlib.Path(__file__).resolve().parent.parent
s = (raiz / "es/index.html").read_text(encoding="utf-8")
faltan = [k for k in TEXTOS if k not in s]
if faltan:
    print("Estas frases ya no están en es/index.html:\n - " + "\n - ".join(faltan))
    sys.exit(1)
patron = re.compile("|".join(re.escape(k) for k in sorted(TEXTOS, key=len, reverse=True)))
usadas = set()
def cambia(m):
    usadas.add(m[0]); return TEXTOS[m[0]]
s = patron.sub(cambia, s)
MES = dict(ene="Jan", feb="Feb", mar="Mar", abr="Apr", may="May", jun="Jun", jul="Jul", ago="Aug", sep="Sep", oct="Oct", nov="Nov", dic="Dec")
s = re.sub(r"'((?:\d+ )?)(%s) (\d{4})" % "|".join(MES), lambda m: f"'{m[1]}{MES[m[2]]} {m[3]}", s)
s = s.replace("../img/", "img/").replace("../docs/", "docs/").replace('href="../favicon.ico"', 'href="favicon.ico"')
(raiz / "index.html").write_text(s, encoding="utf-8")
sobran = set(TEXTOS) - usadas
if sobran: print("Sin usar:", sobran)
print("Listo: index.html en inglés")
