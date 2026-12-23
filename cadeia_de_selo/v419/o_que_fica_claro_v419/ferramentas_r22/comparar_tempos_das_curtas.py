# -*- coding: utf-8 -*-
"""Compare, line by line, the time two short runs took (read-only).

usage: comparar_tempos_das_curtas.py <tempos_a.jsonl> <tempos_b.jsonl> <stdout_b.txt> [n]

Each tempos file has one JSON object per output line of the program, with the
UTC time the line arrived.  The step of line k is the time between line k-1 and
line k.  The tool prints the total of each run and the n lines where run b took
the most time more than run a, with the text of the line in run b.
Nothing is written.
"""
import json
import sys
from datetime import datetime


def ler(caminho):
    inicio = None
    horas = {}
    with open(caminho, "rb") as f:
        for bruto in f:
            bruto = bruto.strip()
            if not bruto:
                continue
            o = json.loads(bruto.decode("utf-8"))
            if o.get("inicio"):
                inicio = datetime.fromisoformat(o["hora_utc"])
            elif "linha" in o:
                horas[int(o["linha"])] = datetime.fromisoformat(o["hora_utc"])
    return inicio, horas


def passos(inicio, horas):
    d = {}
    anterior = inicio
    for k in sorted(horas):
        d[k] = (horas[k] - anterior).total_seconds()
        anterior = horas[k]
    return d


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 2
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 15
    ia, ha = ler(sys.argv[1])
    ib, hb = ler(sys.argv[2])
    pa, pb = passos(ia, ha), passos(ib, hb)
    with open(sys.argv[3], "rb") as f:
        texto = f.read().decode("utf-8", errors="replace").splitlines()
    print("linhas: a=%d b=%d | stdout b=%d" % (len(pa), len(pb), len(texto)))
    ta = (ha[max(ha)] - ia).total_seconds()
    tb = (hb[max(hb)] - ib).total_seconds()
    print("total: a=%.0f s (%.1f min) b=%.0f s (%.1f min) | b-a=%.0f s (%.1f min)"
          % (ta, ta / 60, tb, tb / 60, tb - ta, (tb - ta) / 60))
    comuns = sorted(set(pa) & set(pb))
    difs = sorted(((pb[k] - pa[k], k) for k in comuns), reverse=True)
    soma = 0.0
    print("as %d linhas em que b demorou mais que a:" % n)
    for dif, k in difs[:n]:
        soma += dif
        linha = texto[k - 1] if 0 < k <= len(texto) else ""
        print("  linha %4d | a=%7.1f s | b=%7.1f s | +%7.1f s | %s"
              % (k, pa[k], pb[k], dif, linha.strip()[:120]))
    print("soma dessas %d: +%.0f s (%.1f min)" % (n, soma, soma / 60))
    menos = [x for x in difs if x[0] < -5]
    print("linhas em que b foi mais de 5 s mais rapido que a: %d (soma %.0f s)"
          % (len(menos), sum(x[0] for x in menos)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
