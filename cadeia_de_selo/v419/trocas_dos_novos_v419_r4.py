# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r4.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) the table entries for the three modules of the third freeze:
  (1) Fronteira418.EscritaDoLeitorNaFita (PR 11, 290bae25): its first block named a workshop three times and a date; the table writes
      the block again (key «cabecalhos») with the same mathematics, the same names and the same wall, without who and when; a docstring
      said whose the loop controller is (key «trocas»): it says what it is;
  (2) Fronteira418.EquivalenciaDaRodada (the Kimi folder, through the manager's channel): one spelling of the header,
      «autoredutibilidade» -> «autorredutibilidade» (key «trocas»).
The old texts are read from the frozen source (the snapshot congelado_prs_20261220_222517) and from the channel (gerencia_v419\\), each
counted. Old entries stay byte-identical; the table is backed up by bytes and written by a temporary file, read back and compared.
usage: python -B -I -X utf8 trocas_dos_novos_v419_r4.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
CONG = sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1]
assert CONG == "congelado_prs_20261220_222517", ("the changes below were written by reading this snapshot", CONG)
FONTE = {
    "Fronteira418.EscritaDoLeitorNaFita": os.path.join(V, CONG, "pr11", "TGLExt", "Fronteira418", "EscritaDoLeitorNaFita.lean"),
    "Fronteira418.EquivalenciaDaRodada": os.path.join(V, "gerencia_v419", "TGLExt", "Fronteira418", "EquivalenciaDaRodada.lean"),
}
CAB_MOD = "Fronteira418.EscritaDoLeitorNaFita"
CAB_VELHO = """/-!
# Decidir ⇔ escrever o leitor (montagem do laço na fita)

Montagem sobre as rodadas do Kimi de 20–21/12 (`ColetaOnTape`, `LoopRun`, `LoopBound`,
`NomePorIteracao`). Dado um decisor polinomial `D` de `decideSAT`, a rodada concreta
`maquinaDaRodadaConcreta D` faz um passo `passoParcial decideSAT`. Aqui ela é posta no laço
com o combustível certo e a saída é lida:

1. `empacotador`: a fórmula vira o pacote do laço, com uma marca de combustível por símbolo
   de cláusula. São `nomesDaFita f − 1` marcas, e o laço faz `nomesDaFita f` rodadas.
2. `laco`: o controlador `machine` do Kimi como máquina polinomial (`preparedOutputs` e
   `loop_run`, relógio `loopClock_le_bound`).
3. `bitsDaEntrada` projeta os bits, e `reverse_computableInPolyTime` os põe na ordem.
4. `comp_scratch` compõe as quatro.

★★ `decidir_sse_escrever_o_leitor`: `AFronteira ↔` existe máquina polinomial que escreve
`leitorDoSentido`. A volta é `a_fronteira_se_o_nome_for_polinomial` (Kimi).

Parede: a equivalência é a autorredução de SAT (decisão ⇔ busca). Ela não constrói o decisor.
`AFronteira` continua [OPEN].
-/"""
CAB_NOVO = """/-!
# Decidir ⇔ escrever o leitor (o laço na fita)

Sobre a rodada concreta (`ColetaOnTape`), o laço (`LoopRun`, `LoopBound`) e a iteração do sentido
(`NomePorIteracao`). Dado um decisor polinomial `D` de `decideSAT`, a rodada concreta
`maquinaDaRodadaConcreta D` faz um passo `passoParcial decideSAT`. Aqui ela é posta no laço
com o combustível certo e a saída é lida:

1. `empacotador`: a fórmula vira o pacote do laço, com uma marca de combustível por símbolo
   de cláusula. São `nomesDaFita f − 1` marcas, e o laço faz `nomesDaFita f` rodadas.
2. `laco`: o controlador `machine` do laço como máquina polinomial (`preparedOutputs` e
   `loop_run`, relógio `loopClock_le_bound`).
3. `bitsDaEntrada` projeta os bits, e `reverse_computableInPolyTime` os põe na ordem.
4. `comp_scratch` compõe as quatro.

★★ `decidir_sse_escrever_o_leitor`: `AFronteira ↔` existe máquina polinomial que escreve
`leitorDoSentido`. A volta é `a_fronteira_se_o_nome_for_polinomial`.

Parede: a equivalência é a autorredução de SAT (decisão ⇔ busca) [KNOWN]. Ela não constrói o decisor.
`AFronteira` continua [OPEN].
-/"""
TROCAS = {
    "Fronteira418.EscritaDoLeitorNaFita": [["O controlador do Kimi sobre a rodada `M`.", "O controlador do laço sobre a rodada `M`.", 1]],
    "Fronteira418.EquivalenciaDaRodada": [["A autoredutibilidade fornece as duas direções.", "A autorredutibilidade fornece as duas direções.", 1]],
}


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def src_de(mod):
    return open(FONTE[mod], "rb").read().decode("utf-8")


tab_bytes = open(TAB, "rb").read()
T = json.loads(tab_bytes)
antes = json.loads(tab_bytes)
acresc = 0
# (1) the header: the frozen first block is exactly the old one, and the new one keeps every code name of it
src = src_de(CAB_MOD)
assert src.count(CAB_VELHO) == 1 and src.index("/-!") == src.index(CAB_VELHO), ("the first block is not the one read", CAB_MOD)
nomes_v = sorted(re.findall(r"`[^`]+`", CAB_VELHO))
nomes_n = sorted(re.findall(r"`[^`]+`", CAB_NOVO))
assert nomes_v == nomes_n, ("the new header must keep the same code names", sorted(set(nomes_v) ^ set(nomes_n)))
assert "kimi" not in CAB_NOVO.lower() and not re.search(r"\d+\s*[–-]\s*\d+/12", CAB_NOVO)
if T["cabecalhos"].get(CAB_MOD) == CAB_NOVO:
    print("ja no cabecalho:", CAB_MOD)
else:
    assert CAB_MOD not in T["cabecalhos"], ("another header for the module already in the table", CAB_MOD)
    T["cabecalhos"][CAB_MOD] = CAB_NOVO; acresc += 1
    print("%-40s cabecalho reescrito (%d -> %d caracteres)" % (CAB_MOD, len(CAB_VELHO), len(CAB_NOVO)))
# (2) comment changes, never inside the block the table rewrites
for mod, lst in TROCAS.items():
    s = src_de(mod)
    bloco = CAB_VELHO if mod == CAB_MOD else ""
    for de, para, vezes in lst:
        c = len(flex(de).findall(s))
        assert c == vezes, ("old text must occur the stated number of times", mod, de, c)
        assert not flex(de).search(bloco), ("the old text is inside the rewritten header", mod)
        assert "kimi" not in para.lower()
        atual = T["trocas"].setdefault(mod, [])
        if [de, para, vezes] in atual:
            print("ja na tabela:", mod, de[:50]); continue
        assert all(x[0] != de for x in atual), ("the same old text with another replacement", mod)
        atual.append([de, para, vezes]); acresc += 1
        print("%-40s + troca: «%s» -> «%s»" % (mod, de, para))
T["nota_ao_lado_5"] = ("20/12/2026, 22h5x, gerencia c1 (trocas_dos_novos_v419_r4.py): o terceiro congelamento (congelado_prs_20261220_222517: "
                       "o PR 11 em 290bae25) traz Fronteira418.EscritaDoLeitorNaFita, cujo primeiro bloco dizia de quem eram as rodadas e "
                       "quando; a tabela o reescreve com a mesma matematica, os mesmos nomes e a mesma parede (a autorreducao de SAT e' "
                       "[KNOWN]; `AFronteira` segue [OPEN]); uma docstring dizia de quem e' o controlador do laco. Pelo canal da gerencia "
                       "entram NCompleto e EquivalenciaDaRodada (a pasta do Kimi, so' a linha de import trocada; MANIFESTO_GERENCIA_v419.json); "
                       "deste ultimo, uma grafia do cabecalho.")
for velho, valor in antes.items():
    if velho in ("trocas", "codigo"):
        for m, v in valor.items():
            assert T[velho][m][:len(v)] == v, ("an old entry changed", velho, m)
    elif velho == "cabecalhos":
        for m, v in valor.items():
            assert T[velho][m] == v, ("an old header changed", m)
    else:
        assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), ("an old entry changed", velho)
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("tabela: %d -> %d bytes | mudancas %d" % (len(tab_bytes), len(out), acresc))
if "--seco" in sys.argv or not acresc:
    sys.exit(0)
bak = TAB + ".bak_%s_antes_das_trocas_r4" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(tab_bytes)
assert open(bak, "rb").read() == tab_bytes
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB, "| backup", os.path.basename(bak))
