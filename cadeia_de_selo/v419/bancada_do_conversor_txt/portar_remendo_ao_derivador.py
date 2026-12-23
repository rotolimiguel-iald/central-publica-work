# -*- coding: utf-8 -*-
"""portar_remendo_ao_derivador.py <derivar_cadeia_v419.py> [--gravar] -- carries the measured pieces of remendo_txt.py into the derivador of the
chain, without retyping them: (1) the pieces go in as data (TXT_PECAS) before tools_gerador(); (2) the first draft of the block (the exponent
alone, inside the substitution of the v386 verdict) leaves; (3) the block becomes a substitution of its own, anchored at the same line of the
generator. Without --gravar it only says what it would do. With --gravar: byte backup first, temp file, size check, replace."""
import io
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
D = sys.argv[1]
src = io.open(D, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in src else "\n"
ls = src.split(nl)
rem = io.open(os.path.join(HERE, "remendo_txt.py"), encoding="utf-8").read()
corpo = rem[rem.index("EDITS = []"):].replace("EDITS", "TXT_PECAS").rstrip("\n").split("\n")
assert "TXT_PECAS" not in src, "the derivador already has the pieces"

# what the handoff shows of the change (the composer clips each text at these lengths), in the plain ASCII of the other entries
O_QUE = "_tex_to_txt: a formula, a marca do estatuto e o nome do termo no TXT do artigo, onde o conversor dissolvia num espaco o que lhes da' o sentido"
DE = "sumiam o expoente, a raiz, a barra da fracao, o sinal da ordem de e a marca [KNOWN]; alfa vezes raiz de e saia alfa vezes e; o nome, partido"
PARA = "cada sinal fica como no PDF (expoente, raiz, fracao e radicando agrupados, acento, marca entre colchetes); o nome e a palavra, inteiros"
PORQUE = ("o TXT e' a superficie de leitura do artigo; sem esses sinais a formula escrita no TXT nao e' a que o PDF mostra nem a que o kernel prova "
          "(a razao entre beta_tgl e a raiz de e saia escrita como produto), a frase perdia o estatuto, e o nome partido nao se acha no kernel por busca")
print("comprimentos: o_que %d (200) | de %d (140) | para %d (140) | porque %d (300)" % (len(O_QUE), len(DE), len(PARA), len(PORQUE)))
assert len(O_QUE) <= 200 and len(DE) <= 140 and len(PARA) <= 140 and len(PORQUE) <= 300
for s in (O_QUE, DE, PARA, PORQUE):
    assert all(ord(c) < 128 for c in s), "plain ASCII, as the other entries"
k = PORQUE.rindex(" ", 0, 150) + 1

# a typing slip of the inherited article that the accent of a letter now shows (a tilde over the e, which makes no word): fixed at the source,
# one letter, and declared apart from the converter
ERRO_ONDE = "_reorder_ABC"
ERRO_DE = r"Com ela v\~em o sinal e a diferen"
ERRO_PARA = r"Com ela v\^em o sinal e a diferen"
ERRO_O_QUE = "erro de digitacao numa frase do artigo herdado, em _reorder_ABC"
ERRO_PORQUE = ("o til sobre o e nao forma palavra (o PDF mostrava a letra e com til); o verbo e' vem, no plural, com acento circunflexo; "
               "o conversor passou a mostrar no TXT a letra como esta' escrita, e o erro ficou visivel")
assert len(ERRO_O_QUE) <= 200 and len(ERRO_DE) <= 140 and len(ERRO_PARA) <= 140 and len(ERRO_PORQUE) <= 300
for s in (ERRO_O_QUE, ERRO_DE, ERRO_PARA, ERRO_PORQUE):
    assert all(ord(c) < 128 for c in s), "plain ASCII, as the other entries"
# the name the generator may now change, and the check that it is a name of the sealed program
_A1 = '"def _v412_travessia(", "def _v417_oraculo_negado(", "def _tex_to_txt("])'
_A2 = '"quantum_pillar_reuse_v386", "_tex_to_txt"} | ART_NOMES\'),'
assert src.count(_A1) == 1 and src.count(_A2) == 1, (src.count(_A1), src.count(_A2))
ls = src.replace(_A1, _A1[:-2] + ', "def %s("])' % ERRO_ONDE).replace(_A2, _A2.replace('"_tex_to_txt"}', '"_tex_to_txt", "%s"}' % ERRO_ONDE)).split(nl)

# (2) the first draft leaves
a = next(i for i, l in enumerate(ls) if '"# ---------------- (11) the exponent written outside math mode' in l)
b = next(i for i, l in enumerate(ls) if l.strip() == '"# ---------------- (9) the inherited selftest")),')
assert b - a == 11 and ls[b - 1].strip() == '"",' and ls[a - 1].strip() == '"",', (a, b, ls[a - 1], ls[b - 1])
assert sum(1 for l in ls[a:b] if "txt_expoente" in l) == 1
velho = ls[a:b]
ls[a:b] = []
b = a
assert ls[b].strip() == '"# ---------------- (9) the inherited selftest")),'

# (3) the substitution of its own, right after the one of the v386 verdict
novo_sub = [
    '        ("the converter of the article to TXT keeps what carries the sense of the formula and of the sentence (anchored pieces inside _tex_to_txt)",',
    '         "# ---------------- (9) the inherited selftest",',
    '         L(*TXT_LINHAS, "", "# ---------------- (9) the inherited selftest")),',
]
ls[b + 1:b + 1] = novo_sub

# (1) the pieces as data, before tools_gerador()
g = next(i for i, l in enumerate(ls) if l.startswith("def tools_gerador():"))
assert ls[g - 1] == "" and ls[g - 2] == "", "two blank lines are expected before tools_gerador()"
cab = [
    "# the patch of the converter of the article to TXT (_tex_to_txt of the program), as anchored pieces (id, old text, new text): each old text",
    "# occurs exactly once inside the function in the sealed v418 um.py and the pieces do not overlap; the generator applies them with inside()",
    "# and declares the change among the changes of purpose in what is inherited",
]
fim = [
    "",
    "TXT_O_QUE = %r" % O_QUE,
    "TXT_DE = %r" % DE,
    "TXT_PARA = %r" % PARA,
    "TXT_PORQUE = (%r" % PORQUE[:k],
    "              %r)" % PORQUE[k:],
    "assert len(TXT_O_QUE) <= 200 and len(TXT_DE) <= 140 and len(TXT_PARA) <= 140 and len(TXT_PORQUE) <= 300   # what the handoff shows of each, whole",
    "TXT_LINHAS = (",
    '    ["# ---------------- (11) the converter of the article to TXT (_tex_to_txt): what it dissolved into a blank and carries the sense of the",',
    '     "# formula or of the sentence stays in the TXT as the PDF shows it (the exponent written outside math mode, the signs without an entry",',
    '     "# in its table, the sign of the order of magnitude, min, max, lim and arg, the accent of a letter, the bar of a fraction with braces inside",',
    '     "# or without braces, the sum inside a fraction, the radicand of more than one character, the marks of the statute, of the literature and",',
    '     "# of the kernel with their brackets, the control symbols: the accent of a letter, the caret, the number sign, the ampersand, the bars of",',
    '     "# the norm), the name of a term and the index of a letter, which a blank cut, stay whole, and a line break followed by a blank is a line",',
    '     "# break; the pieces are anchored, each old text exactly once inside the function"]',
    "    + [\"inside(\\\"_tex_to_txt\\\", %r, %r, %r)\" % (_old, _new, _pid) for _pid, _old, _new in TXT_PECAS]",
    "    + ['DELIBERATE.append({\"o_que\": %r,' % TXT_O_QUE,",
    "       '                   \"de\": %r,' % TXT_DE,",
    "       '                   \"para\": %r,' % TXT_PARA,",
    "       '                   \"porque\": %r})' % TXT_PORQUE]",
    '    + ["# a typing slip of the inherited article that the accent of a letter now shows: one letter, at the source",',
    "       \"inside(%r, %r, %r, 'artigo_erro_de_digitacao')\" % (TXT_ERRO_ONDE, TXT_ERRO_DE, TXT_ERRO_PARA),",
    "       'DELIBERATE.append({\"o_que\": %r, \"de\": %r, \"para\": %r,' % (TXT_ERRO_O_QUE, TXT_ERRO_DE, TXT_ERRO_PARA),",
    "       '                   \"porque\": %r})' % TXT_ERRO_PORQUE])",
    "",
    "",
]
fim[1:1] = [
    "TXT_ERRO_ONDE = %r" % ERRO_ONDE,
    "TXT_ERRO_DE = %r" % ERRO_DE,
    "TXT_ERRO_PARA = %r" % ERRO_PARA,
    "TXT_ERRO_O_QUE = %r" % ERRO_O_QUE,
    "TXT_ERRO_PORQUE = %r" % ERRO_PORQUE,
]
ls[g:g] = cab + corpo + fim
novo = nl.join(ls)
print("linhas do rascunho antigo retiradas:", len(velho), "| linhas das pecas:", len(corpo), "| derivador: %d -> %d caracteres" % (len(src), len(novo)))
compile(novo, D, "exec")
if "--gravar" in sys.argv:
    bak = D + ".bak_" + time.strftime("%Y%m%d_%H%M%S")
    shutil.copyfile(D, bak)
    assert open(bak, "rb").read() == open(D, "rb").read()
    tmp = D + ".tmp_portar"
    io.open(tmp, "w", encoding="utf-8", newline="").write(novo)
    assert os.path.getsize(tmp) > os.path.getsize(D), "the new file should be larger"
    os.replace(tmp, D)
    print("gravado; copia de bytes:", os.path.basename(bak))
else:
    print("a seco: nada gravado")
