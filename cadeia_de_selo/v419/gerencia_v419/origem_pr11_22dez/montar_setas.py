# -*- coding: utf-8 -*-
"""montar_setas.py -- composes the form of AsSetasComOsNomes.lean that enters the kernel of the v419: the arrows and the names
(six definitions and two theorems) come from TGLExt.APedraDaMaquina, which the original repeats with the same text; every other line of
the body is the original's; the trailing #print lines leave (the channel compiler prints every theorem). Checks, declaration by
declaration, that what leaves has the same text as the stone's. Writes the composed module and a short account of what is original.
usage: python -I -B -X utf8 montar_setas.py <original AsSetasComOsNomes.lean> <APedraDaMaquina.lean> <saida.lean> <saida CONTA.json>"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
orig_p, pedra_p, out_p, conta_p = sys.argv[1:5]
ob = open(orig_p, "rb").read()
pb = open(pedra_p, "rb").read()
assert b"\r" not in ob and b"\r" not in pb
txt = ob.decode("utf-8")
pedra = pb.decode("utf-8")
NL = chr(10)


def troca(t, velho, novo):
    assert t.count(velho) == 1, ("not exactly once", velho[:60], t.count(velho))
    return t.replace(velho, novo, 1)


def corta(t, desde, ate):
    """removes from the line `desde` up to (not including) the line `ate`"""
    i = t.index(desde)
    assert t.count(desde) == 1 and t[i - 1] == NL
    j = t.index(ate, i)
    assert t[j - 1] == NL
    return t[:i] + t[j:], t[i:j]


def declaracao(t, palavra, nome):
    """the text of a declaration: from its first line to the next empty line"""
    m = re.search(r"(?m)^" + palavra + r" " + re.escape(nome) + r"\b", t)
    assert m, (palavra, nome)
    fim = t.index(NL + NL, m.start())
    return t[m.start():fim]


DEFS = ["nomeDoPar", "nomeia", "paresDe", "curtaDe", "paresDaFormula", "setasDaFormula"]
THMS = ["a_curta_tem_dois_lados", "as_setas_tem_ate_dois_lados"]
for n in DEFS:
    assert declaracao(txt, "def", n) == declaracao(pedra, "def", n), ("the definition is not the stone's text", n)
for n in THMS:
    assert declaracao(txt, "theorem", n) == declaracao(pedra, "theorem", n), ("the theorem is not the stone's text", n)

out = txt
out = troca(out, "import TGLExt.AMaquinaDasSetas" + NL, "import TGLExt.AMaquinaDasSetas" + NL + "import TGLExt.APedraDaMaquina" + NL)
out = troca(out,
            "As setas e os nomes são os da pedra `APedraDaMaquina` (`nomeDoPar`, `nomeia`, `paresDe`," + NL
            + "`curtaDe`, `paresDaFormula`, `setasDaFormula`), repetidos aqui com o mesmo texto porque a pedra" + NL
            + "ainda não está no kernel. A forma com os nomes de uma fórmula é `formaComNomes m f`: as setas da" + NL
            + "fórmula (cláusulas de até dois lados) com as três cláusulas de cada nome." + NL,
            "As setas e os nomes são os da pedra `APedraDaMaquina` (`nomeDoPar`, `nomeia`, `paresDe`," + NL
            + "`curtaDe`, `paresDaFormula`, `setasDaFormula`). A forma com os nomes de uma fórmula é" + NL
            + "`formaComNomes m f`: as setas da fórmula (cláusulas de até dois lados) com as três cláusulas de" + NL
            + "cada nome." + NL)
out = troca(out,
            "open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin" + NL,
            "open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.PonteCookLevin" + NL
            + "open TGLExt.APedraDaMaquina (nomeDoPar nomeia paresDe curtaDe paresDaFormula setasDaFormula" + NL
            + "  a_curta_tem_dois_lados as_setas_tem_ate_dois_lados)" + NL)
out, saiu_a = corta(out, "/-- O nome do par: a letra nova `m` e as três cláusulas que a fazem valer exatamente quando os dois" + NL,
                    "/-- A forma com os nomes: as setas da fórmula com as cláusulas de todos os nomes. -/" + NL)
out, saiu_b = corta(out, "/-- A cláusula curta tem dois lados. -/" + NL,
                    "/-- As três cláusulas de um nome têm até três lados. -/" + NL)
fim = "end Fronteira418.SetasComNomes" + NL
assert out.count(fim) == 1
cauda = out[out.index(fim) + len(fim):]
assert all((ln == "" or ln.startswith("#print axioms ")) for ln in cauda.split(NL)), "the tail is not only #print lines"
out = out[:out.index(fim) + len(fim)]
assert "#print" not in out and "«" not in out and "»" not in out

rx_t = r"(?m)^(?:theorem|lemma)\s+(\S+)"
rx_d = r"(?m)^(?:noncomputable\s+)?def\s+(\S+)"
thm_o, def_o = re.findall(rx_t, txt), re.findall(rx_d, txt)
thm_n, def_n = re.findall(rx_t, out), re.findall(rx_d, out)
assert sorted(set(def_o) - set(def_n)) == sorted(DEFS) and sorted(set(thm_o) - set(thm_n)) == sorted(THMS)
assert re.findall(rx_d, saiu_a) == DEFS and re.findall(rx_t, saiu_a) == []
assert re.findall(rx_t, saiu_b) == THMS and re.findall(rx_d, saiu_b) == []
assert set(thm_n) <= set(thm_o) and set(def_n) <= set(def_o)
# the lines of the body (from the namespace line on) that are the original's
corpo = out[out.index("namespace Fronteira418.SetasComNomes"):].split(NL)
linhas_o = set(txt.split(NL))
iguais = sum(1 for ln in corpo if ln in linhas_o)

assert not os.path.exists(out_p), out_p
assert not os.path.exists(conta_p), conta_p
tmp = out_p + ".tmp"
open(tmp, "wb").write(out.encode("utf-8"))
assert open(tmp, "rb").read().decode("utf-8") == out
os.replace(tmp, out_p)
conta = {"original": {"sha256": hashlib.sha256(ob).hexdigest(), "bytes": len(ob), "teoremas": thm_o, "definicoes": def_o},
         "composto": {"sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(), "bytes": len(out.encode("utf-8")), "teoremas": thm_n,
                      "definicoes": def_n},
         "teoremas_que_ficam_com_o_nome_do_original": sorted(set(thm_o) & set(thm_n)),
         "teoremas_do_original_que_saem_porque_estao_na_pedra": sorted(set(thm_o) - set(thm_n)),
         "definicoes_do_original_que_saem_porque_estao_na_pedra": sorted(set(def_o) - set(def_n)),
         "teoremas_novos": sorted(set(thm_n) - set(thm_o)),
         "corpo_do_modulo": {"linhas": len(corpo), "linhas_iguais_as_do_original": iguais,
                             "o_que_sai_tem_o_texto_da_pedra": True}}
open(conta_p, "wb").write((json.dumps(conta, ensure_ascii=False, indent=1) + NL).encode("utf-8"))
print("composto %d B sha16 %s | teoremas %d (original %d) | definicoes %d (original %d)" % (
    conta["composto"]["bytes"], conta["composto"]["sha256"][:16], len(thm_n), len(thm_o), len(def_n), len(def_o)))
print("saem (estao na pedra, com o mesmo texto): teoremas", conta["teoremas_do_original_que_saem_porque_estao_na_pedra"],
      "| definicoes", conta["definicoes_do_original_que_saem_porque_estao_na_pedra"])
print("novos:", conta["teoremas_novos"])
print("corpo: %d linhas, %d iguais as do original" % (len(corpo), iguais))
