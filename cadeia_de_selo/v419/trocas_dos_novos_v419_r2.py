# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r2.py -- (gerencia c1, 20/12/2026, night; by hand) adds to trocas_v419.json seven changes of COMMENT in five of the
modules that entered with the second freeze: doc comments that still credited a statement or a name to a model by name. That is history
(who said what), not mathematics; the gate of montar_prs_v419.py did not catch it only because that name is not in its list of process
words. What stays: the statement, the wall, the names of the declarations. The code does not change (the assembler checks it).
Each old text must occur exactly the stated number of times in the frozen source OUTSIDE the first /-! block (the header is replaced
whole by the entry of «cabecalhos», where the table's trocas do not apply). Entries already in the table stay byte-identical; a module
that already has trocas gets the new ones appended. The table is backed up by bytes, written by a temporary file, read back and compared.
usage: python -B -I -X utf8 trocas_dos_novos_v419_r2.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
CONG = sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1]
assert CONG == "congelado_prs_20261220_212630", ("the table below was written by reading this snapshot", CONG)
Q = "TGLExt/Fronteira418/QWEN/"
NOVAS = {   # module -> (frozen file under pr11, [[old, new, times]])
    "Fronteira418.QWEN.ADagonalDosNegativos": (Q + "ADagonalDosNegativos.lean", [
        ["O enunciado do Qwen, provado: a diagonal dos negativos", "A diagonal dos negativos", 1]]),
    "Fronteira418.QWEN.ALagrangianaDaTGL": (Q + "ALagrangianaDaTGL.lean", [
        ["O enunciado do Qwen, provado: com Nome, para todo", "Com Nome, para todo", 1],
        ["o enunciado original do Qwen para `ponteComDecideSAT` é falso", "o enunciado original de `ponteComDecideSAT` é falso", 1]]),
    "Fronteira418.QWEN.ConexaoKMSGKLS": (Q + "ConexaoKMSGKLS.lean", [
        ["O enunciado do Qwen: o gap é pelo menos", "O enunciado: o gap é pelo menos", 1]]),
    "Fronteira418.QWEN.ConstantesTGL": (Q + "ConstantesTGL.lean", [
        ["O nome do Qwen para o mesmo número:", "Outro nome para o mesmo número:", 1]]),
    "Fronteira418.QWEN.MapaDeBloqueios": (Q + "MapaDeBloqueios.lean", [
        ["Os bloqueios do Qwen depois da integração.", "Os sete bloqueios e o estado de cada um.", 1]]),
    "Fronteira418.QWEN.PombosFechamento": (Q + "PombosFechamento.lean", [
        ["O nome do Qwen: `n + 1` pombos, `n` buracos.", "`n + 1` pombos, `n` buracos.", 1]]),
}


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def primeiro_bloco(src):
    i = src.index("/-!")
    prof, j = 1, i + 3
    while prof:
        a, b = src.find("/-", j), src.find("-/", j)
        assert b >= 0, "unclosed header"
        if 0 <= a < b:
            prof, j = prof + 1, a + 2
        else:
            prof, j = prof - 1, b + 2
    return src[i:j]


tab_bytes = open(TAB, "rb").read()
T = json.loads(tab_bytes)
antes = json.loads(tab_bytes)
acresc = 0
for mod, (rel, lst) in NOVAS.items():
    src = open(os.path.join(V, CONG, "pr11", *rel.split("/")), "rb").read().decode("utf-8")
    corpo = src.replace(primeiro_bloco(src), "", 1)
    for de, para, vezes in lst:
        c = len(flex(de).findall(corpo))
        assert c == vezes, ("old text must occur the stated number of times outside the header", mod, de, c, vezes)
        assert "Qwen" not in para and "Kimi" not in para
        atual = T["trocas"].setdefault(mod, [])
        if [de, para, vezes] in atual:
            print("ja na tabela:", mod, de[:50])
            continue
        assert all(x[0] != de for x in atual), ("the same old text with another replacement", mod, de)
        atual.append([de, para, vezes])
        acresc += 1
        print("%-42s + troca: «%s» -> «%s» (%d)" % (mod, de, para, vezes))
T["nota_ao_lado_3"] = ("20/12/2026, noite, gerencia c1: sete trocas de comentario em seis modulos do segundo congelamento (trocas_dos_novos_v419_r2.py): "
                       "docstrings que ainda atribuiam um enunciado ou um nome a um modelo pelo nome. E historia, nao matematica; o portao do montador "
                       "nao a pegou porque esse nome nao esta na sua lista de palavras de processo. Fica o enunciado, a parede e os nomes das "
                       "declaracoes; o codigo nao muda.")
for velho, valor in antes.items():
    if velho == "trocas":
        for m, v in valor.items():
            assert T["trocas"][m][:len(v)] == v, ("an old troca changed", m)
    else:
        assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), ("an old entry changed", velho)
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("tabela: %d -> %d bytes | trocas acrescentadas %d" % (len(tab_bytes), len(out), acresc))
if "--seco" in sys.argv or not acresc:
    sys.exit(0)
bak = TAB + ".bak_%s_antes_das_trocas_de_autoria" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(tab_bytes)
assert open(bak, "rb").read() == tab_bytes
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB, "| backup", os.path.basename(bak))
