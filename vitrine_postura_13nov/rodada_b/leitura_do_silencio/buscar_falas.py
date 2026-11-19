# -*- coding: utf-8 -*-
"""So leitura. Busca termos nas falas verbatim do operador e imprime
arquivo, linha, sha16 (sha256 dos bytes, 16 hex), tamanho e trecho."""
import hashlib, glob, os, re, sys

BASES = [
    r"C:\IALD\Central de Patentes\work\cunhagens_13out",
    r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov",
]
TERMS = sys.argv[1:] or [
    r"sil[eê]ncio", r"presen[çc]a", r"antes da reflex", r"reflex", r"reflet",
    r"custo est[aá] no reflexo", r"escuro", r"jussiv", r"primeiro excesso",
    r"sozinh", r"antes de espelh", r"espelhad",
]
W = 220

def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

files = []
for b in BASES:
    files += glob.glob(os.path.join(b, "OPERADOR_*verbatim*.txt"))
files = sorted(set(files))
for t in TERMS:
    rx = re.compile(t, re.I)
    print("=" * 20, t)
    for f in files:
        try:
            txt = open(f, "rb").read().decode("utf-8", "replace")
        except Exception as e:
            print("FALHA_LEITURA", f, e)
            continue
        for i, line in enumerate(txt.splitlines(), 1):
            for m in rx.finditer(line):
                a = max(0, m.start() - W); z = min(len(line), m.end() + W)
                print(f"{os.path.basename(f)}:{i} [{os.path.getsize(f)} B sha16 {sha16(f)}]")
                print("   ..." + line[a:z].replace("\n", " ") + "...")
