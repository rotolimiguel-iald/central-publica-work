# -*- coding: utf-8 -*-
"""juntar_entradas_r8_pagina_v419.py -- (gerencia c1, 21/12/2026, 02h5x; by hand) joins the two page drafts of the r8 drafting (lines 1-101,
then lines 102-284) into V/entradas_r8_pagina.json, in that order, after applying the manager's review corrections, each as an exact
substring change that must occur exactly once in the named field of the named entry (fail-closed). The drafts are read only; the output is
written temp -> verify -> replace, and an existing output is never overwritten.
usage: python -I -B -X utf8 juntar_entradas_r8_pagina_v419.py <draft_a.json> <draft_b.json>"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(V, "entradas_r8_pagina.json")

# (draft, entry index, field, old, new, why) -- the manager's review of 21/12 (types read in limpas/ and in the Nos kernel)
CORRECOES = [
    ("A", 26, "pt_para", "a cota composta, o tamanho elevado a 2^k, não é polinomial",
     "a cota composta de n mortes, o tamanho elevado a 2^n, não é polinomial",
     "o k já é o do leque (2k cláusulas); a composição é sobre as n mortes"),
    ("A", 26, "en_para", "the composed bound, the size raised to 2^k, is not polynomial",
     "the composed bound over n deaths, the size raised to 2^n, is not polynomial",
     "the k is the fan's (2k clauses); the composition runs over the n deaths"),
    ("A", 33, "pt_para", "uma rodada da máquina é a morte da letra do topo, lida na sombra (`rodada_dec`); depois de k rodadas a máquina guarda, sem repetição, a sombra",
     "a rodada k da máquina é a morte da letra k, lida na sombra (`rodada_dec`); depois de k rodadas a máquina guarda, a menos da ordem e da repetição, a sombra",
     "rodada_dec fala da letra k; invariante iguala conjuntos (toFinset), não diz que a lista não repete"),
    ("A", 33, "en_para", "one round of the machine is the death of the top letter, read on the shadow (`rodada_dec`); after k rounds the machine keeps, without repetition, the shadow",
     "round k of the machine is the death of letter k, read on the shadow (`rodada_dec`); after k rounds the machine keeps, up to order and repetition, the shadow",
     "rodada_dec is about letter k; invariante equates sets (toFinset), it does not say the list has no repetition"),
    ("A", 24, "pt_para", "o relógio, ⌈(n ln 2 + ln(2/β))/β⌉, cresce linearmente em n.",
     "o relógio, o teto de (n ln 2 + ln(2/β))/β, cresce linearmente em n.",
     "o verificador de texto da página recusa os sinais de teto (⌈ ⌉); a mesma conta, por extenso"),
    ("A", 24, "en_para", "the clock, ⌈(n ln 2 + ln(2/β))/β⌉, grows linearly in n.",
     "the clock, the ceiling of (n ln 2 + ln(2/β))/β, grows linearly in n.",
     "the page text checker refuses the ceiling signs; the same expression, in words"),
    ("A", 44, "pt_para", "a fórmula com um leitor certo; isso dá `AFronteira` e, para o leitor do sentido, é a própria `AFronteira` (`decidir_sse_escrever_o_leitor`) [REAL], que segue [OPEN].",
     "a fórmula com um leitor certo: isso dá `AFronteira` (`a_escrita_do_leitor_fecha`), e, para o leitor do sentido, é o mesmo que ela (`decidir_sse_escrever_o_leitor`) [REAL]; `AFronteira` segue [OPEN].",
     "a ida cita o seu termo; o [REAL] das equivalências e o [OPEN] da fronteira ficam separados"),
    ("A", 44, "en_para", "the formula with a right reader; that gives `AFronteira` and, for the reader of the sense, it is `AFronteira` itself (`decidir_sse_escrever_o_leitor`) [REAL], which stays [OPEN].",
     "the formula with a right reader: that gives `AFronteira` (`a_escrita_do_leitor_fecha`), and, for the reader of the sense, it is the same as it (`decidir_sse_escrever_o_leitor`) [REAL]; `AFronteira` stays [OPEN].",
     "the forward direction cites its term; the [REAL] of the equivalences and the [OPEN] of the frontier stay apart"),
]


def ler(p):
    b = open(p, "rb").read()
    return json.loads(b.decode("utf-8")), hashlib.sha256(b).hexdigest()[:16]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    if os.path.exists(SAIDA):
        sys.exit("RECUSA: %s já existe; não sobrescrevo" % SAIDA)
    A, ha = ler(sys.argv[1])
    B, hb = ler(sys.argv[2])
    D = {"A": A["trocas"], "B": B["trocas"]}
    for (q, i, campo, de, para, por) in CORRECOES:
        e = D[q][i]
        n = e[campo].count(de)
        if n != 1:
            sys.exit("FALHA: %s#%d %s: o trecho velho aparece %d vezes" % (q, i, campo, n))
        e[campo] = e[campo].replace(de, para)
        nota = " | revisão da gerência (21/12): " + por
        if nota not in e.get("achado", ""):
            e["achado"] = e.get("achado", "") + nota
        print("corrigido %s#%d %s" % (q, i, campo))
    saida = {"origem": {"rascunho_A": {"arquivo": os.path.basename(sys.argv[1]), "sha16": ha, "trocas": len(D["A"])},
                        "rascunho_B": {"arquivo": os.path.basename(sys.argv[2]), "sha16": hb, "trocas": len(D["B"])},
                        "correcoes_da_gerencia": len(CORRECOES)},
             "trocas": D["A"] + D["B"]}
    txt = json.dumps(saida, ensure_ascii=False, indent=1) + "\n"
    tmp = SAIDA + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(txt.encode("utf-8"))
    if json.loads(open(tmp, "rb").read().decode("utf-8"))["trocas"] != D["A"] + D["B"]:
        os.remove(tmp)
        sys.exit("FALHA: o temporário não relê igual")
    os.replace(tmp, SAIDA)
    print("escrito %s: %d trocas (%d + %d), %d B, sha16 %s" % (os.path.basename(SAIDA), len(saida["trocas"]), len(D["A"]), len(D["B"]),
          os.path.getsize(SAIDA), hashlib.sha256(open(SAIDA, "rb").read()).hexdigest()[:16]))


if __name__ == "__main__":
    main()
