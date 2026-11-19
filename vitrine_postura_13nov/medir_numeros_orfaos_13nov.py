# -*- coding: utf-8 -*-
"""Medida (só leitura) para o achado M9 do verificador: se a G1 exigisse que TODO decimal de um marcador arredondasse de um número do registro
selado do H0DN (todas as folhas numéricas de `values`), do acervo ou de uma lista dita, quais decimais dos 28 marcadores do handoff da v411
e dos 48 textos ratificados ficariam órfãos? Serve para desenhar a lista dita antes de ligar a regra."""
import json, re, sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn  # noqa: E402

core = json.loads((NOS / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
nome, reg = h0dn.registro_aberto(core)
A = h0dn.acervo(core)


def folhas(o, acc):
    if isinstance(o, bool):
        return
    if isinstance(o, (int, float)):
        acc.append(float(o))
    elif isinstance(o, dict):
        for v in o.values():
            folhas(v, acc)
    elif isinstance(o, list):
        for v in o:
            folhas(v, acc)


F = []
folhas(reg["values"], F)
F += [float(A[k]) for k in ("z_disc", "z_delta", "lnB")]
print("folhas numéricas do registro:", len(F))
RX = re.compile(r"(?<![0-9.,}/:])([−\-–]?)(\d+)(?:[.,]|\{,\})(\d+)(?![0-9])")


def orfaos(t):
    out = []
    for m in RX.finditer(t):
        ip, fp = m.group(2), m.group(3)
        if len(fp) == 3 and ip != "0" and len(ip) <= 3:
            continue   # milhar agrupado (34.300, 12,308): inteiro, fora da regra dos decimais
        x, nd = float(ip + "." + fp), len(fp)
        if any(abs(round(abs(r), nd) - x) < 1e-9 for r in F):
            continue
        out.append((ip + "." + fp, t[max(0, m.start() - 40):m.end() + 25].replace("\n", " ")))
    return out


ho = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
M = {n: c for n, c in re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho, flags=re.S)}
T = {k: v["texto"] for k, v in json.loads((CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_text(encoding="utf-8"))["textos"].items()}
vistos = {}
for origem, d in (("handoff", M), ("ratificado", T)):
    for k, t in d.items():
        for num, tre in orfaos(t):
            vistos.setdefault(num, []).append("%s:%s | …%s…" % (origem, k, tre))
for num in sorted(vistos, key=float):
    print("%-10s %2d× | %s" % (num, len(vistos[num]), vistos[num][0][:200]))
print("órfãos distintos:", len(vistos))
