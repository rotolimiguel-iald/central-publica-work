# -*- coding: utf-8 -*-
"""fazer_trocas_r12.py -- writes the three files of exact replacements of the R12 of the manager's channel of the v419 (22/12):
(1) the steps module cites the lemma of the house outside the bucket instead of repeating it (it imports that module, which imports
the wall module); (2) compilar_gerencia_v419.py and (3) registrar_gerencia_v419.py take four modules of the pull request 11 read at a
later commit, kept in origem_pr11_22dez. Every old text is read from the file itself and must occur exactly once. Read only: it writes
only the three json files in the output folder.
usage: python -I -B -X utf8 fazer_trocas_r12.py <pasta v419> <pasta de saida>"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V, OUT = sys.argv[1], sys.argv[2]
NL = chr(10)
rd = lambda p: open(p, "rb").read().decode("utf-8")  # noqa: E731


def grava(nome, pares, texto):
    for velho, novo in pares:
        assert texto.count(velho) == 1, ("not exactly once in the target", nome, velho[:70], texto.count(velho))
        assert velho != novo
    p = os.path.join(OUT, nome)
    assert not os.path.exists(p), p
    open(p, "wb").write((json.dumps([[a, b] for a, b in pares], ensure_ascii=False, indent=1) + NL).encode("utf-8"))
    print("%s | %d trocas" % (nome, len(pares)))


# (1) the steps module
passos = rd(os.path.join(V, "gerencia_v419", "TGLExt", "PombosNaFita418", "OsPassosDaMaquinaDasMortes.lean"))
L = passos.split(NL)
i = L.index("theorem o_buraco_cabe_no_comprimento (b : ℕ) :")
j = i
while L[j] != "":
    j += 1
assert j - i == 9 and L[j + 1].startswith("/-- ★★ **OS PASSOS DOS POMBOS.**"), (i, j, L[j + 1][:40])
bloco = NL.join(L[i:j + 1]) + NL
p1 = [("import TGLExt.PombosNaFita418.AParedeDaMaquinaDasMortes" + NL, "import TGLExt.PombosNaFita418.ACasaForaDoBalde" + NL),
      (bloco, ""),
      ("    (a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h)",
       "    (a_rodada_cota_os_passos (aEntradaDosPombos b) b (os_buracos_cabem b) o n h)"),
      ("  have hk := a_rodada_cota_os_passos (aEntradaDosPombos b) b (o_buraco_cabe_no_comprimento b) o n h",
       "  have hk := a_rodada_cota_os_passos (aEntradaDosPombos b) b (os_buracos_cabem b) o n h")]
grava("troca_passos_R12.json", p1, passos)

# (2) the compiler of the channel
comp = rd(os.path.join(V, "compilar_gerencia_v419.py"))
m = re.search(r'(?m)^( +)"TGLExt/Fronteira418/OEspelhoNaFita\.lean",\n', comp)
ind = m.group(1)
p2 = [(m.group(0),
       m.group(0)
       + ind + "# (22/12, 09h4x) four modules of the pull request 11 read at a later commit, pinned beside the channel" + NL
       + ind + "# (origem_pr11_22dez/PROCEDENCIA.json, read by registrar_gerencia_v419.py). First the house outside the logarithmic" + NL
       + ind + "# bucket (the bytes of the commit): the steps module below cites its lemma os_buracos_cabem" + NL
       + ind + '"TGLExt/PombosNaFita418/ACasaForaDoBalde.lean",' + NL),
      ("; it imports the wall module" + NL, "; it imports the house outside the bucket, which imports the wall module" + NL),
      ('"TGLExt/PombosNaFita418/OsPassosDaMaquinaDasMortes.lean"]   # dependency order',
       '"TGLExt/PombosNaFita418/OsPassosDaMaquinaDasMortes.lean",' + NL
       + ind + "# (22/12, 09h4x) the other three of the same reading: the arrows with the Names (composed by the manager: it imports the" + NL
       + ind + "# stone of the machine instead of repeating its definitions), the three folds (the bytes of the commit) and the optimum" + NL
       + ind + "# and the perfect (composed: one option line before the last theorem)" + NL
       + ind + '"TGLExt/Fronteira418/AsSetasComOsNomes.lean", "TGLExt/Fronteira418/AsTresDobras.lean",' + NL
       + ind + '"TGLExt/Fronteira418/OOtimoEOPerfeito.lean"]   # dependency order')]
grava("troca_compilar_gerencia_R12.json", p2, comp)

# (3) the register of the channel
reg = rd(os.path.join(V, "registrar_gerencia_v419.py"))
assert reg.count("ORIGEM_PR") == 4, reg.count("ORIGEM_PR")
m7 = re.search(r'procedencia\["conta"\] = \{k: conta\[k\] for k in \("teoremas_que_ficam_com_o_nome_do_original",.*?"secoes_da_fita_e_da_parede"\)\}',
               reg, re.S)
assert m7
p3 = [('    ("TGLExt/Fronteira418/OEspelhoNaFita.lean", "OEspelhoNaFita.lean", "PR_COMPOSTO"),' + NL,
       '    ("TGLExt/Fronteira418/OEspelhoNaFita.lean", "OEspelhoNaFita.lean", "PR_COMPOSTO"),' + NL
       + "    # (22/12, 09h4x) four modules of the pull request 11 read at a later commit (origem_pr11_22dez/PROCEDENCIA.json; ORIGEM_PR_DE" + NL
       + "    # names the folder of each original). First the house outside the logarithmic bucket, the bytes of the commit: the steps" + NL
       + "    # module below cites its lemma os_buracos_cabem instead of repeating it" + NL
       + '    ("TGLExt/PombosNaFita418/ACasaForaDoBalde.lean", "ACasaForaDoBalde.lean", "PR"),' + NL),
      ('    ("TGLExt/PombosNaFita418/OsPassosDaMaquinaDasMortes.lean", None, "PASSOS"),' + NL,
       '    ("TGLExt/PombosNaFita418/OsPassosDaMaquinaDasMortes.lean", None, "PASSOS"),' + NL
       + "    # (22/12, 09h4x) the other three of the same reading: the arrows with the Names, composed by the manager (it imports the stone" + NL
       + "    # of the machine; what leaves has the stone's text, declaration by declaration: CONTA_AsSetasComOsNomes.json); the three" + NL
       + "    # folds, the bytes of the commit; the optimum and the perfect, composed (one option line: CONTA_OOtimoEOPerfeito.json)" + NL
       + '    ("TGLExt/Fronteira418/AsSetasComOsNomes.lean", "AsSetasComOsNomes.lean", "PR_COMPOSTO"),' + NL
       + '    ("TGLExt/Fronteira418/AsTresDobras.lean", "AsTresDobras.lean", "PR"),' + NL
       + '    ("TGLExt/Fronteira418/OOtimoEOPerfeito.lean", "OOtimoEOPerfeito.lean", "PR_COMPOSTO"),' + NL),
      ('ORIGEM_PR = os.path.join(G, "origem_pr11")   # the bytes read from the commit, with PROCEDENCIA.json' + NL,
       'ORIGEM_PR = os.path.join(G, "origem_pr11")   # the bytes read from the commit, with PROCEDENCIA.json' + NL
       + "# (22/12) the same pull request read again at a later commit: the originals of that reading and their PROCEDENCIA.json" + NL
       + 'ORIGEM_PR_DE = {n: "origem_pr11_22dez" for n in ("ACasaForaDoBalde.lean", "AsSetasComOsNomes.lean", "AsTresDobras.lean",' + NL
       + '                                                 "OOtimoEOPerfeito.lean")}' + NL),
      ('            pj = json.loads(rd(os.path.join(ORIGEM_PR, "PROCEDENCIA.json")))' + NL,
       '            opr = os.path.join(G, ORIGEM_PR_DE.get(orig_nome, os.path.basename(ORIGEM_PR)))' + NL
       + '            pj = json.loads(rd(os.path.join(opr, "PROCEDENCIA.json")))' + NL),
      ("            bo = rd(os.path.join(ORIGEM_PR, orig_nome))" + NL, "            bo = rd(os.path.join(opr, orig_nome))" + NL),
      ('                conta = json.loads(rd(os.path.join(ORIGEM_PR, "CONTA_" + orig_nome[:-5] + ".json")))' + NL,
       '                conta = json.loads(rd(os.path.join(opr, "CONTA_" + orig_nome[:-5] + ".json")))' + NL),
      (m7.group(0), 'procedencia["conta"] = {k: conta[k] for k in conta if k not in ("original", "composto")}')]
grava("troca_registrar_gerencia_R12.json", p3, reg)
