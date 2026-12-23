# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r6.py -- (gerencia c1, 20/12/2026, 22h5x; by hand) the statement `gapEspectralPolinomial` of
Fronteira418.QWEN.ConexaoKMSGKLS, as typed, said nothing: `∃ p : ℕ → ℕ, 1 / (p n : ℝ) ≤ gapEspectral c` holds with p = 0, because 1/0 = 0 in
Lean. The table makes it say what its name says:
  (1) two CODE changes (key «codigo»): the definition asks 0 < p n; the proof gives the positivity of the same constant p = ⌈1/β_TGL⌉
      (`Nat.ceil_pos`, `one_div_pos`, `β_TGL_pos`); the rest of the proof does not change;
  (2) the docstring of the definition says why the positivity is there (key «trocas»);
  (3) the header that the table writes for the module (key «cabecalhos») says the statement with the positivity.
Compiled apart against the box, read only, before this table: rc 0, axioms in the trio (testar_gap_positivo_v419.py). Measured in the clean
forms: no other module cites `gapEspectralPolinomial`. Old entries stay byte-identical; the table is backed up by bytes and written by a
temporary file, read back and compared.
usage: python -B -I -X utf8 trocas_dos_novos_v419_r6.py [--seco]"""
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
MOD = "Fronteira418.QWEN.ConexaoKMSGKLS"
FONTE = os.path.join(V, CONG, "pr11", "TGLExt", "Fronteira418", "QWEN", "ConexaoKMSGKLS.lean")
LIMPAS = os.path.join(V, "limpas")
POR_QUE = ("o enunciado, como tipado, vale com p = 0, porque no Lean 1/0 = 0: nao dizia nada. A troca exige 0 < p n, e a prova da' a "
           "positividade do mesmo p constante ⌈1/β_TGL⌉ (`Nat.ceil_pos`, `one_div_pos`, `β_TGL_pos`); o resto da prova nao muda. Compilado "
           "a' parte contra a caixa: rc 0, axiomas no trio (testar_gap_positivo_v419.py)")
CODIGO = [
    ["  ∃ p : ℕ → ℕ, 1 / (p n : ℝ) ≤ gapEspectral c", "  ∃ p : ℕ → ℕ, 0 < p n ∧ 1 / (p n : ℝ) ≤ gapEspectral c", POR_QUE],
    ["  refine ⟨fun _ => ⌈1 / β_TGL c⌉₊, ?_⟩",
     "  refine ⟨fun _ => ⌈1 / β_TGL c⌉₊, Nat.ceil_pos.mpr (one_div_pos.mpr (β_TGL_pos c)), ?_⟩", POR_QUE],
]
TROCAS = [["O enunciado: o gap é pelo menos `1/p(n)` para algum `p`.",
           "O enunciado: o gap é pelo menos `1/p(n)` para algum `p` com `p(n) > 0`; sem a positividade, `p = 0` daria `1/0 = 0` no Lean, e o "
           "enunciado não diria nada.", 1]]
CAB = ("* `gapEspectralPolinomial_vale`: o enunciado `gap ≥ 1/p(n)` vale, com `p` constante.",
       "* `gapEspectralPolinomial_vale`: o enunciado `gap ≥ 1/p(n)`, com `p(n) > 0`, vale, com `p` constante.")


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


tab_bytes = open(TAB, "rb").read()
T = json.loads(tab_bytes)
antes = json.loads(tab_bytes)
src = open(FONTE, "rb").read().decode("utf-8")
# no other clean form cites the statement
outros = []
for raiz, _, arqs in os.walk(LIMPAS):
    for a in arqs:
        p = os.path.join(raiz, a)
        if a.endswith(".lean") and "gapEspectralPolinomial" in open(p, "rb").read().decode("utf-8"):
            outros.append(os.path.relpath(p, LIMPAS))
assert outros == [os.path.join("TGLExt", "Fronteira418", "QWEN", "ConexaoKMSGKLS.lean")], outros
acresc = 0
# (1) code
for de, para, porque in CODIGO:
    c = len(re.findall(r"(?m)^" + re.escape(de), src))
    assert c == 1, ("a code change must apply exactly once at the start of a line", de, c)
    atual = T["codigo"].setdefault(MOD, [])
    if any(x[0] == de and x[1] == para for x in atual):
        print("ja na tabela (codigo):", de.strip()[:50]); continue
    assert all(x[0] != de for x in atual), ("the same code line with another replacement", de)
    atual.append([de, para, porque]); acresc += 1
    print("%-36s + codigo: «%s» -> «%s»" % (MOD, de.strip(), para.strip()))
# (2) the docstring: the assembler applies the changes of comments AFTER the mechanical rules (a rule takes «do Qwen» out of this
# docstring), so the old text is counted in the clean form, where no change of the table touched this docstring yet
limpa = open(os.path.join(LIMPAS, "TGLExt", "Fronteira418", "QWEN", "ConexaoKMSGKLS.lean"), "rb").read().decode("utf-8")
for de, para, vezes in TROCAS:
    c = len(flex(de).findall(limpa))
    assert c == vezes, ("old text must occur the stated number of times", de, c)
    assert not flex(de).search(T["cabecalhos"][MOD]), "the old text is inside the written header"
    atual = T["trocas"].setdefault(MOD, [])
    if [de, para, vezes] in atual:
        print("ja na tabela:", de[:50]); continue
    assert all(x[0] != de for x in atual), ("the same old text with another replacement", de)
    atual.append([de, para, vezes]); acresc += 1
    print("%-36s + troca: «%s» -> «%s»" % (MOD, de, para))
# (3) the written header
cab = T["cabecalhos"][MOD]
if CAB[1] in cab:
    print("ja no cabecalho")
else:
    assert cab.count(CAB[0]) == 1, "the header must carry the old line once"
    T["cabecalhos"][MOD] = cab.replace(CAB[0], CAB[1]); acresc += 1
    print("%-36s cabecalho: «%s» -> «%s»" % (MOD, CAB[0], CAB[1]))
T["nota_ao_lado_6"] = ("20/12/2026, 22h5x, gerencia c1 (trocas_dos_novos_v419_r6.py): `gapEspectralPolinomial`, como tipado, valia com p = 0 "
                       "(no Lean 1/0 = 0) e nao dizia nada; a tabela exige 0 < p n e da' a positividade do mesmo p constante na prova. "
                       "Compilado a' parte contra a caixa (rc 0, trio) antes da tabela.")
for velho, valor in antes.items():
    if velho in ("trocas", "codigo"):
        for m, v in valor.items():
            assert T[velho][m][:len(v)] == v, ("an old entry changed", velho, m)
    elif velho == "cabecalhos":
        for m, v in valor.items():
            assert m == MOD or T[velho][m] == v, ("an old header changed", m)
    else:
        assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), ("an old entry changed", velho)
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("tabela: %d -> %d bytes | mudancas %d" % (len(tab_bytes), len(out), acresc))
if "--seco" in sys.argv or not acresc:
    sys.exit(0)
bak = TAB + ".bak_%s_antes_das_trocas_r6" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(tab_bytes)
assert open(bak, "rb").read() == tab_bytes
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB, "| backup", os.path.basename(bak))
