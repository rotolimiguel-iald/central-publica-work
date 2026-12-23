# -*- coding: utf-8 -*-
"""Writes the two lists of exact replacements (for trocar.py) that teach the two tools of the manager's channel the six modules
of 22/12 (five read by bytes from the working folder of the Kimi; one written by the manager).
usage: python -I -B -X utf8 fazer_trocas_canal_r13.py <output folder>"""
import json
import os
import sys

COMPILAR = [
    [r'''           "TGLExt/Fronteira418/OOtimoEOPerfeito.lean"]   # dependency order
''',
     r'''           "TGLExt/Fronteira418/OOtimoEOPerfeito.lean",
           # (22/12, 12h2x) five modules read by bytes from the working folder of the Kimi (origem_kimi_22dez/PROCEDENCIA.json, read
           # by registrar_gerencia_v419.py): the bound of the chain in the shadow of the deaths (three modules, each importing the
           # one before), the deaths that do not keep three sides, and the wall of the Names on the tape (it imports the arrows with
           # the Names). Then the cost and the order of the deaths, WRITTEN BY THE MANAGER: it imports the third module of the chain
           # and the steps module
           "TGLExt/Fronteira418/ChainMortesS.lean", "TGLExt/Fronteira418/ChainMortesSCanonico.lean",
           "TGLExt/Fronteira418/ChainMortesSNaMaquina.lean", "TGLExt/Fronteira418/MortesEmTresLados.lean",
           "TGLExt/Fronteira418/AsSetasComOsNomesNaFita.lean",
           "TGLExt/Fronteira418/OCustoEAOrdemDasMortes.lean"]   # dependency order
# (22/12) the modules inlined also when a later module reaches them only through a module it imports: without this the composed
# file would ask the sandbox for a module the sandbox may not hold. For the other modules the composition is the one it was: only
# the channel modules a module imports directly are inlined, and what those import is read from the sandbox
TRANSITIVOS = {"TGLExt/Fronteira418/ChainMortesS.lean", "TGLExt/Fronteira418/ChainMortesSCanonico.lean"}
'''],
    [r'''        antes = [r for r in MODULOS[:i] if "TGLExt." + r[7:-5].replace("/", ".") in imps]
''',
     r'''        antes = [r for r in MODULOS[:i] if "TGLExt." + r[7:-5].replace("/", ".") in imps]
        mudou = True
        while mudou:   # a module of TRANSITIVOS that an inlined module imports is inlined too
            mudou = False
            for r in list(antes):
                for x in re.findall(r"(?m)^import\s+(\S+)", srcs[r]):
                    for t in MODULOS[:i]:
                        if t in TRANSITIVOS and "TGLExt." + t[7:-5].replace("/", ".") == x and t not in antes:
                            antes.append(t)
                            mudou = True
        antes = [r for r in MODULOS[:i] if r in antes]   # in the order of MODULOS
        inlinados = {"import TGLExt." + r[7:-5].replace("/", ".") for r in antes}   # never asked of the sandbox
'''],
    [r'''            if x not in vistos:
''',
     r'''            if x not in vistos and x not in inlinados:
'''],
    [r'''        thms = re.findall(r"(?m)^(?:theorem|lemma)\s+(\S+)", src)
''',
     r'''        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", src)   # also «@[simp] theorem …»
'''],
]

REGISTRAR = [
    [r'''    ("TGLExt/Fronteira418/OOtimoEOPerfeito.lean", "OOtimoEOPerfeito.lean", "PR"),
]
''',
     r'''    ("TGLExt/Fronteira418/OOtimoEOPerfeito.lean", "OOtimoEOPerfeito.lean", "PR"),
    # (22/12, 12h2x) five modules read by bytes from the working folder of the Kimi, the folder the operator pointed at on 22/12
    # (origem_kimi_22dez/PROCEDENCIA.json: the folder, the bytes, the sha256 and the time of each file): the bound of the chain in
    # the shadow of the deaths (three modules), the deaths that do not keep three sides, the wall of the Names on the tape
    ("TGLExt/Fronteira418/ChainMortesS.lean", "ChainMortesS.lean", "KIMI"),
    ("TGLExt/Fronteira418/ChainMortesSCanonico.lean", "ChainMortesSCanonico.lean", "KIMI"),
    ("TGLExt/Fronteira418/ChainMortesSNaMaquina.lean", "ChainMortesSNaMaquina.lean", "KIMI"),
    ("TGLExt/Fronteira418/MortesEmTresLados.lean", "MortesEmTresLados.lean", "KIMI"),
    ("TGLExt/Fronteira418/AsSetasComOsNomesNaFita.lean", "AsSetasComOsNomesNaFita.lean", "KIMI"),
    # (22/12, 12h2x) the cost and the order of the deaths, WRITTEN BY THE MANAGER after the operator asked whether the manager could
    # advance and close what the Kimi was doing: it takes the bound of the third module of the chain to the steps of the machine,
    # and measures the same formula in the two orders of the letters
    ("TGLExt/Fronteira418/OCustoEAOrdemDasMortes.lean", None, "CUSTO"),
]
'''],
    [r'''ORIGEM_PR_DE["OOtimoEOPerfeito.lean"] = "origem_pr11_22dez_2"
''',
     r'''ORIGEM_PR_DE["OOtimoEOPerfeito.lean"] = "origem_pr11_22dez_2"
# (22/12, 12h2x) the bytes read from the working folder of the Kimi, with PROCEDENCIA.json (name -> folder, bytes, sha256, times)
ORIGEM_KIMI = os.path.join(G, "origem_kimi_22dez")
FALA_PASTA_KIMI = (os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                                "OPERADOR_22dez_esse_e_um_dos_arquivos_da_pasta_precisa_olhar_em_todas_as_dependencias_tudo_que_ele_fez_verbatim.txt"),
                   "f3b1de10c43cfbf12ea43a908838d132218e9824dca7f1c06dd644f3dd32b4e0")
FALA_FECHAR_KIMI = (os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                                 "OPERADOR_22dez_voce_consegue_avancar_e_fechar_o_que_o_kimi_esta_fazendo_verbatim.txt"),
                    "391c9cf4ea272121b3ccdb697f5684fd70abb5dab606e619c6da1691e454daf3")
'''],
    [r'''    assert sha(rd(ORDEM_LORENTZ)) == ORDEM_LORENTZ_SHA256, "the order of the operator of 21/12 is not the one pinned here"
''',
     r'''    assert sha(rd(ORDEM_LORENTZ)) == ORDEM_LORENTZ_SHA256, "the order of the operator of 21/12 is not the one pinned here"
    assert sha(rd(FALA_PASTA_KIMI[0])) == FALA_PASTA_KIMI[1], "the speech of the operator of 22/12 (the folder of the Kimi) is not the one pinned here"
    assert sha(rd(FALA_FECHAR_KIMI[0])) == FALA_FECHAR_KIMI[1], "the speech of the operator of 22/12 (to advance and close) is not the one pinned here"
'''],
    [r'''        elif orig_nome is None and trocas == "PEDRA":   # written by the manager from the readings of 21/12, placed by his answer
''',
     r'''        elif trocas == "KIMI":   # the bytes read from the working folder of the Kimi, kept beside the channel
            pj = json.loads(rd(os.path.join(ORIGEM_KIMI, "PROCEDENCIA.json")))
            assert orig_nome in pj, ("the original is not in PROCEDENCIA.json", orig_nome)
            bo = rd(os.path.join(ORIGEM_KIMI, orig_nome))
            assert sha(bo) == pj[orig_nome]["sha256"] and len(bo) == pj[orig_nome]["bytes"], (
                "the original kept beside the channel changed", orig_nome)
            assert not pj[orig_nome]["palavras_que_rodam_codigo"], ("the original has a word that runs code when compiled", orig_nome)
            assert bo == b, ("the copy is not the bytes read from the folder", rel)
            procedencia = {"autor": "Kimi, na pasta de trabalho que o operador apontou em 22/12", "pasta": pj[orig_nome]["origem"],
                           "sha256_original": sha(bo), "bytes_original": len(bo), "mtime_original": pj[orig_nome]["mtime_da_origem"],
                           "lido_em": pj[orig_nome]["trazido_em"], "copia": "os bytes lidos da pasta",
                           "fala_do_operador": {"arquivo": FALA_PASTA_KIMI[0], "sha256": FALA_PASTA_KIMI[1]},
                           "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256}}
        elif orig_nome is None and trocas == "CUSTO":   # written by the manager on 22/12, after the question of the operator
            procedencia = {"autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
                           "fala_do_operador": {"arquivo": FALA_FECHAR_KIMI[0], "sha256": FALA_FECHAR_KIMI[1]},
                           "nota": "escrito pela gerencia em 22/12, depois de o autor perguntar se ela conseguia avancar e fechar o que o Kimi estava fazendo; leva aos passos da maquina a cota que o modulo ChainMortesSNaMaquina (do Kimi) mede na sombra e nas rodadas, e mede a mesma formula nas duas ordens das letras; o autor ainda nao disse se entra"}
        elif orig_nome is None and trocas == "PEDRA":   # written by the manager from the readings of 21/12, placed by his answer
'''],
    [r'''        thms = re.findall(r"(?m)^(?:theorem|lemma)\s+(\S+)", src)
''',
     r'''        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", src)   # also «@[simp] theorem …»
'''],
]


def main():
    out = sys.argv[1]
    for nome, lista in (("trocas_compilar_r13.json", COMPILAR), ("trocas_registrar_r13.json", REGISTRAR)):
        b = (json.dumps(lista, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        p = os.path.join(out, nome)
        with open(p + ".tmp", "wb") as fh:
            fh.write(b)
        os.replace(p + ".tmp", p)
        print(nome, len(lista), "trocas", len(b), "B")


if __name__ == "__main__":
    main()
