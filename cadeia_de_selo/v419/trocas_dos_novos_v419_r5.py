# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r5.py -- (gerencia c1, 20/12/2026, 22h3x; by hand) the gate exemptions (key «isentos») for the three modules of the
third freeze. The gate of montar_prs_v419.py reads «rodada» and «pacote do» as words of process; in these three modules they are terms of
the mathematics: the round of the self-reduction (`passoParcial`, `maquinaDaRodadaConcreta`, `DecisorCompleto`, the module
`RodadaDoSentido`) and the package of the loop (`empacota`: the formula with one fuel mark per clause symbol). The other modules of the
round already carry the same exemption. Each word is counted in the source before it is exempted. Old entries stay byte-identical; the
table is backed up by bytes and written by a temporary file, read back and compared.
usage: python -B -I -X utf8 trocas_dos_novos_v419_r5.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
CONG = sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1]
assert CONG == "congelado_prs_20261220_222517", ("the exemptions below were written by reading this snapshot", CONG)
FONTE = {
    "Fronteira418.EscritaDoLeitorNaFita": os.path.join(V, CONG, "pr11", "TGLExt", "Fronteira418", "EscritaDoLeitorNaFita.lean"),
    "Fronteira418.NCompleto": os.path.join(V, "gerencia_v419", "TGLExt", "Fronteira418", "NCompleto.lean"),
    "Fronteira418.EquivalenciaDaRodada": os.path.join(V, "gerencia_v419", "TGLExt", "Fronteira418", "EquivalenciaDaRodada.lean"),
}
ISENTOS = {
    "Fronteira418.EscritaDoLeitorNaFita": (["rodada", "pacote do"],
                                           "a rodada da autorreducao (`passoParcial`, `maquinaDaRodadaConcreta`) e o pacote do laco (`empacota`: a "
                                           "formula com uma marca de combustivel por simbolo de clausula)"),
    "Fronteira418.NCompleto": (["rodada"], "a rodada da autorreducao (`DecisorCompleto`, a maquina da rodada, e a ultima rodada do laco)"),
    "Fronteira418.EquivalenciaDaRodada": (["rodada"], "a rodada da autorreducao (o nome do modulo e `a_fronteira_equivale_a_rodada`)"),
}

tab_bytes = open(TAB, "rb").read()
T = json.loads(tab_bytes)
antes = json.loads(tab_bytes)
acresc = 0
for mod, (pals, porque) in ISENTOS.items():
    s = open(FONTE[mod], "rb").read().decode("utf-8")
    for w in pals:
        n = len(re.findall(r"\b%s\b" % re.escape(w), s, re.I))
        assert n > 0, ("the word does not occur in the module", mod, w)
        print("%-40s «%s»: %d ocorrencias" % (mod, w, n))
    novo = {"palavras": pals, "porque": porque}
    if T["isentos"].get(mod) == novo:
        print("ja na tabela:", mod); continue
    assert mod not in T["isentos"], ("another exemption for the module already in the table", mod)
    T["isentos"][mod] = novo; acresc += 1
for velho, valor in antes.items():
    if velho == "isentos":
        for m, v in valor.items():
            assert T[velho][m] == v, ("an old exemption changed", m)
    else:
        assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), ("an old entry changed", velho)
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("tabela: %d -> %d bytes | isencoes novas %d" % (len(tab_bytes), len(out), acresc))
if "--seco" in sys.argv or not acresc:
    sys.exit(0)
bak = TAB + ".bak_%s_antes_das_trocas_r5" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(tab_bytes)
assert open(bak, "rb").read() == tab_bytes
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB, "| backup", os.path.basename(bak))
