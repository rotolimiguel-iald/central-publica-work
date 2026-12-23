# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r12.py -- (gerencia c1, 22/12/2026, 12h3x; by hand) the gate exemption (key «isentos») for one module of the
channel: Fronteira418.OCustoEAOrdemDasMortes. The gate of montar_prs_v419.py reads «rodada» as a word of process; in this module it is
the round of the machine of the deaths (`AMaquinaDasMortesNaFita.rodada`), whose list the module takes to the steps of the machine. The
two machine modules, the wall module, the steps module and the module of the house outside the bucket already carry the same exemption.
The word is counted in the source before it is exempted. Old entries stay byte-identical; the table is backed up by bytes and written by
a temporary file, read back and compared.
usage: python -B -I -X utf8 trocas_dos_novos_v419_r12.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
FONTE = {
    "Fronteira418.OCustoEAOrdemDasMortes": os.path.join(V, "gerencia_v419", "TGLExt", "Fronteira418", "OCustoEAOrdemDasMortes.lean"),
}
ISENTOS = {
    "Fronteira418.OCustoEAOrdemDasMortes": (["rodada"],
                                            "a rodada da maquina das mortes (`AMaquinaDasMortesNaFita.rodada`), cuja lista o modulo "
                                            "leva aos passos da maquina"),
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
        print("%-44s «%s»: %d ocorrencias" % (mod, w, n))
    novo = {"palavras": pals, "porque": porque}
    if T["isentos"].get(mod) == novo:
        print("ja na tabela:", mod)
        continue
    assert mod not in T["isentos"], ("another exemption for the module already in the table", mod)
    T["isentos"][mod] = novo
    acresc += 1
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
bak = TAB + ".bak_%s_antes_das_trocas_r12" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(tab_bytes)
assert open(bak, "rb").read() == tab_bytes
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB, "| backup", os.path.basename(bak))
