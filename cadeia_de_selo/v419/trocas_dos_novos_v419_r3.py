# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r3.py -- (gerencia c1, 20/12/2026, night; by hand) the last authorship marks that the gate of montar_prs_v419.py
did not catch, found by a broader sweep of the clean forms (limpas):
  (1) two COMMENT changes (key «trocas»): the header of AConstanteDaLuzEOCorte pointed to a work folder and said «O que ele já escreveu»
      (the sources stay, the folder and the pronoun go); a docstring of Espelho418.ALeituraAntecipadaDoTraco closed with «É a frase do
      operador em teorema» (who said it is history; the statement stays);
  (2) the header that the table writes for Fronteira418.QWEN.PombosFechamento (key «cabecalhos») lists the two theorems renamed in (3);
  (3) three CODE changes (key «codigo», a line-start text, exactly once): two theorem names that said whose the formula is
      (`..._na_do_kimi`) now say what it is (the typed family `phpCNF`), and a string of the map of the blocks that said the same.
Measured before writing: in the frozen sources of the union, the old theorem names occur only on their declaration lines, in
`#print axioms` lines (the integrated base drops every line that prints) and in the header that (2) replaces; no other module cites them.
Old entries stay byte-identical; the table is backed up by bytes and written by a temporary file, read back and compared.
usage: python -B -I -X utf8 trocas_dos_novos_v419_r3.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
CONG = sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1]
assert CONG == "congelado_prs_20261220_212630", ("the changes below were written by reading this snapshot", CONG)
LEV = json.load(open(os.path.join(V, CONG, "LEVANTAMENTO_UNIAO.json"), encoding="utf-8"))
FONTE = {   # module -> frozen file
    "AConstanteDaLuzEOCorte": ("pr12", "TGLExt/AConstanteDaLuzEOCorte.lean"),
    "Espelho418.ALeituraAntecipadaDoTraco": ("pr1", "TGLExt/Espelho418/ALeituraAntecipadaDoTraco.lean"),
    "Fronteira418.QWEN.PombosFechamento": ("pr11", "TGLExt/Fronteira418/QWEN/PombosFechamento.lean"),
    "Fronteira418.QWEN.MapaDeBloqueios": ("pr11", "TGLExt/Fronteira418/QWEN/MapaDeBloqueios.lean"),
}
TROCAS = {
    "AConstanteDaLuzEOCorte": [["O que ele já escreveu (cópias em `v418_luz_h4/fontes`):", "As fontes desta leitura, nas obras do autor:", 1]],
    "Espelho418.ALeituraAntecipadaDoTraco": [["a leitura é a mesma para toda fórmula. É a frase do operador em teorema.",
                                              "a leitura é a mesma para toda fórmula.", 1]],
}
CAB = ("Fronteira418.QWEN.PombosFechamento",
       "* `toda_clausula_da_verdadeira_esta_na_do_kimi`, `a_diagonal_esta_na_do_kimi`, ★ `a_diagonal_muda_o_sentido`:",
       "* `toda_clausula_da_verdadeira_esta_na_tipada`, `a_diagonal_esta_na_tipada`, ★ `a_diagonal_muda_o_sentido`:")
POR_QUE_NOME = ("o nome do teorema dizia de quem e' a familia (historia, nao matematica); passa a dizer o que ela e': a familia tipada "
                "`phpCNF`. Medido no congelado: o nome antigo so' aparece na linha da declaracao, em `#print axioms` (que a base integrada "
                "retira) e no cabecalho que a tabela reescreve; nenhum modulo o cita")
CODIGO = {
    "Fronteira418.QWEN.PombosFechamento": [
        ["theorem toda_clausula_da_verdadeira_esta_na_do_kimi ", "theorem toda_clausula_da_verdadeira_esta_na_tipada ", POR_QUE_NOME],
        ["theorem a_diagonal_esta_na_do_kimi ", "theorem a_diagonal_esta_na_tipada ", POR_QUE_NOME]],
    "Fronteira418.QWEN.MapaDeBloqueios": [
        ['    equivalencia := "a fórmula verdadeira está tipada; a do Kimi tem a diagonal",',
         '    equivalencia := "a fórmula verdadeira está tipada; a família phpCNF tem a diagonal",',
         "a cadeia de texto da entrada PHP do mapa dizia de quem e' a familia; passa a dizer qual e'. Nenhum teorema do modulo cita a cadeia "
         "(medido no congelado: uma ocorrencia)"]],
}


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def src_de(mod):
    pr, rel = FONTE[mod]
    return open(os.path.join(V, CONG, pr, *rel.split("/")), "rb").read().decode("utf-8")


tab_bytes = open(TAB, "rb").read()
T = json.loads(tab_bytes)
antes = json.loads(tab_bytes)
# the four modules are in the union, and the old theorem names are cited nowhere else in it
uniao = set(LEV["modulos"])
for mod, (pr, rel) in FONTE.items():
    assert rel in uniao, ("module not in the union", rel)
outros = []
for rel in sorted(uniao):
    if rel == FONTE["Fronteira418.QWEN.PombosFechamento"][1]:
        continue
    for pr in sorted(os.listdir(os.path.join(V, CONG))):
        p = os.path.join(V, CONG, pr, *rel.split("/"))
        if pr.startswith("pr") and os.path.isfile(p) and re.search(r"na_do_kimi", open(p, "rb").read().decode("utf-8")):
            outros.append((pr, rel))
assert not outros, ("another module of the union cites an old theorem name", outros)
pf = src_de("Fronteira418.QWEN.PombosFechamento")
linhas_com = [ln for ln in pf.split("\n") if "na_do_kimi" in ln]
assert len(linhas_com) == 5 and sum(ln.startswith("theorem ") for ln in linhas_com) == 2 and sum(ln.startswith("#print axioms ") for ln in linhas_com) == 2, linhas_com
acresc = 0
# (1) comment changes
for mod, lst in TROCAS.items():
    assert mod not in T["cabecalhos"], ("a module with a written header: change the header instead", mod)
    src = src_de(mod)
    for de, para, vezes in lst:
        c = len(flex(de).findall(src))
        assert c == vezes, ("old text must occur the stated number of times", mod, de, c)
        atual = T["trocas"].setdefault(mod, [])
        if [de, para, vezes] in atual:
            print("ja na tabela:", mod, de[:50]); continue
        assert all(x[0] != de for x in atual), ("the same old text with another replacement", mod)
        atual.append([de, para, vezes]); acresc += 1
        print("%-40s + troca: «%s» -> «%s»" % (mod, de, para))
# (2) the written header
mod, de, para = CAB
cab = T["cabecalhos"][mod]
if para in cab:
    print("ja no cabecalho:", mod)
else:
    assert cab.count(de) == 1, ("the header must carry the old line once", mod)
    T["cabecalhos"][mod] = cab.replace(de, para); acresc += 1
    print("%-40s cabecalho: «%s» -> «%s»" % (mod, de[:60], para[:60]))
assert "kimi" not in T["cabecalhos"][mod].lower()
# (3) code changes
for mod, lst in CODIGO.items():
    src = src_de(mod)
    for de, para, porque in lst:
        c = len(re.findall(r"(?m)^" + re.escape(de), src))
        assert c == 1, ("a code change must apply exactly once at the start of a line", mod, de, c)
        assert "kimi" not in para.lower() and porque
        atual = T["codigo"].setdefault(mod, [])
        if any(x[0] == de and x[1] == para for x in atual):
            print("ja na tabela (codigo):", mod, de[:50]); continue
        assert all(x[0] != de for x in atual), ("the same code line with another replacement", mod)
        atual.append([de, para, porque]); acresc += 1
        print("%-40s + codigo: «%s» -> «%s»" % (mod, de.strip(), para.strip()))
T["nota_ao_lado_4"] = ("20/12/2026, noite, gerencia c1 (trocas_dos_novos_v419_r3.py): uma varredura mais larga das formas limpas achou as ultimas "
                       "marcas de autoria que o portao nao pega: o cabecalho de AConstanteDaLuzEOCorte (um pronome e uma pasta de trabalho; as "
                       "fontes ficam), uma docstring de Espelho418.ALeituraAntecipadaDoTraco («e' a frase do operador em teorema»; o enunciado "
                       "fica) e, em codigo, dois nomes de teorema e uma cadeia do mapa dos bloqueios que diziam de quem e' a familia dos pombos "
                       "(passam a dizer qual e': a tipada, `phpCNF`). Os nomes `Codex.*`, `ChatgptAudit.*` e `Fronteira418.QWEN.*` sao "
                       "espacos de nomes de codigo ja usados no kernel e ficam.")
for velho, valor in antes.items():
    if velho in ("trocas", "codigo"):
        for m, v in valor.items():
            assert T[velho][m][:len(v)] == v, ("an old entry changed", velho, m)
    elif velho == "cabecalhos":
        for m, v in valor.items():
            assert m == CAB[0] or T[velho][m] == v, ("an old header changed", m)
    else:
        assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), ("an old entry changed", velho)
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("tabela: %d -> %d bytes | mudancas %d" % (len(tab_bytes), len(out), acresc))
if "--seco" in sys.argv or not acresc:
    sys.exit(0)
bak = TAB + ".bak_%s_antes_das_trocas_r3" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(tab_bytes)
assert open(bak, "rb").read() == tab_bytes
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB, "| backup", os.path.basename(bak))
