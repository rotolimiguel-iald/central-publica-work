# -*- coding: utf-8 -*-
"""gerar_ensaio_v416.py -- derives ensaio_a_seco_v416.py (the dry rehearsal of the v416 candidate) from ensaio_a_seco_v415.py.
Anchored replacements, each count asserted. What changes: the candidate, the sandbox and the test folder (k416); the audit log is
the v416 sandbox audit; the flags of v416 are set from it (the sealed core is v415, which already carries the flags up to v415);
the gate of the sealed core is put back at the four degrees before the window of main() runs (in the run, the registers are read
before the degree of the final proof, and the window runs that degree again); the inclusion of the base by path is the v416 one;
the v416 registers are reported and must seal; the ladder of v416 is normalised back to the sealed one; the article must carry
the v416 section, before the v415 one, and the new sentence of the abstract.
usage: python -X utf8 gerar_ensaio_v416.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "ensaio_a_seco_v415.py")
OUT = os.path.join(HERE, "ensaio_a_seco_v416.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""ensaio_a_seco_v415.py -- dry rehearsal of the v415 candidate (derived from the v414 one by gerar_ensaio_v415.py)',
    '"""ensaio_a_seco_v416.py -- dry rehearsal of the v416 candidate (derived from the v415 one by gerar_ensaio_v416.py)')
rep('2. every register of v393..v415 as main() runs them', '2. every register of v393..v416 as main() runs them')
rep('CAND = r"C:\\t\\k415\\candidato\\um.py"', 'CAND = r"C:\\t\\k416\\candidato\\um.py"')
rep('D = rf"C:\\t\\k415\\ensaio_{STAMP}"', 'D = rf"C:\\t\\k416\\ensaio_{STAMP}"')
# the sealed core is the v415 one, with the gate already at the degree of the final proof; in the run the registers are read before
# that degree, so the rehearsal puts the gate back at the four degrees and lets the window run the degree again
rep('core = copy.deepcopy(sealed["core"])\n',
    'core = copy.deepcopy(sealed["core"])\n'
    '_qg0 = core["qg_closure"]\n'
    '_g0 = _qg0["gate"]\n'
    'assert sealed["core"]["final_proof_v415"]["all_verified"] is True and _g0["verdict"] == sealed["core"]["final_proof_v415"]["gate_verdict"]\n'
    '_g0["verdict"] = _g0.pop("verdict_four_degrees")\n'
    '_g0.pop("final_proof")\n'
    '_qg0.pop("final_proof_flags")\n'
    'if "verdict_before_final_proof" in _qg0:\n'
    '    _qg0["verdict"] = _qg0.pop("verdict_before_final_proof")\n'
    'core.pop("final_proof_v415")\n'
    'R["gate_recolocado_nos_quatro_degraus"] = _g0["verdict"]\n')
rep('log = open(max(glob.glob(os.path.join(HERE, "kernel", "audit_v415_*.log"))), "rb").read().decode("utf-8", "replace")',
    'log = open(max(glob.glob(os.path.join(HERE, "kernel", "audit_v416_*.log"))), "rb").read().decode("utf-8", "replace")')
rep('    if k.startswith("ext_") and ("_414_" in k or "_415_" in k):', '    if k.startswith("ext_") and "_416_" in k:')
rep('kf["formal_base_paths_included"] = M._v415_base_included(fm)', 'kf["formal_base_paths_included"] = M._v416_base_included(fm)')
rep('# the probes compile against the kernel the candidate EMBEDS, built in its own sandbox (caixa_v415.py: C:\\t\\k415\\final), never against\n'
    '# the workshop or a v414 folder;',
    '# the probes compile against the kernel the candidate EMBEDS, built in its own sandbox (caixa_v416.py: C:\\t\\k416\\final), never against\n'
    '# the workshop or a v415 folder;')
rep('_SB415 = r"C:\\t\\k415\\final"', '_SB415 = r"C:\\t\\k416\\final"')
rep('M.BASE, M.CACHE = r"C:\\t\\k415\\rodada", r"C:\\t\\k415\\rodada\\cache"', 'M.BASE, M.CACHE = r"C:\\t\\k416\\rodada", r"C:\\t\\k416\\rodada\\cache"')
rep('                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V415_NOMES_REGISTROS}\n',
    '                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V415_NOMES_REGISTROS}\n'
    'R["registros_v416"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),\n'
    '                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V416_NOMES_REGISTROS}\n')
rep('"gate_esperado": json.load(open(os.path.join(HERE, "CANDIDATO_v415.json"), encoding="utf-8"))["gate_esperado"]}',
    '"gate_esperado": json.load(open(os.path.join(HERE, "CANDIDATO_v416.json"), encoding="utf-8"))["gate_esperado"]}')
rep('_norm = lambda s: str(s).replace(str(R["escada"][1]), "18498").replace("18742", "18498")',
    '_norm = lambda s: str(s).replace(str(R["escada"][1]), str(sealed["core"]["external_ladder"]["n_theorems_expected"]))')
rep('# a verdict that changes against the sealed v413 fails the rehearsal', '# a verdict that changes against the sealed v415 fails the rehearsal')
rep('MUDANCA_ESPERADA = {"varredura_e_sorry_v392": "a varredura conta os arquivos do kernel, que crescem com os módulos novos",\n'
    '                    "qg_closure": "a frase do registro nomeia o estado corrente do gate, que passa ao degrau da prova final (a anterior fica ao lado)"}',
    'MUDANCA_ESPERADA = {"varredura_e_sorry_v392": "a varredura conta os arquivos do kernel, que crescem com os módulos novos"}')
rep('            title15 = "O que fica claro na v415" if lang == "pt" else "What becomes clear in v415"\n'
    '            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt, "secao_v415": title15 in body_txt,',
    '            title15 = "O que fica claro na v415" if lang == "pt" else "What becomes clear in v415"\n'
    '            title16 = "O que fica claro na v416" if lang == "pt" else "What becomes clear in v416"\n'
    '            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt, "secao_v415": title15 in body_txt, "secao_v416": title16 in body_txt,')
rep('                "secao_pnp_antes_da_v415": 0 <= body_txt.find(_pnp) < body_txt.find(title15),',
    '                "secao_pnp_antes_da_v415": 0 <= body_txt.find(_pnp) < body_txt.find(title16) < body_txt.find(title15),\n'
    '                "pnp_com_a_v416": ("v416, a escalonadora, a poda definitiva e o leitor" if lang == "pt" else "v416, the echelon machine, the definitive pruning and the reader") in body_txt,\n'
    '                "resumo_com_a_escalonadora": ("a escalonadora, que é a eliminação sobre GF(2)" if lang == "pt" else\n'
    '                                              "the echelon machine, which is elimination over GF(2)") in body_txt.split("\\\\end{abstract}", 1)[0],')
rep('                                  < body_txt.find(title15)),', '                                  < body_txt.find(title16)),')
rep('_base = sorted(set(fm) - set(M._V415_BASE["added"]))\n'
    'case("inclusao_por_caminho_recusa_troca_com_a_mesma_contagem",\n'
    '     M._v415_base_included(fm) and not M._v415_base_included([p for p in fm if p != _base[0]] + ["TGLExt/Trocado.lean"]))',
    '_base = sorted(set(fm) - set(M._V416_BASE["added"]))\n'
    'case("inclusao_por_caminho_recusa_troca_com_a_mesma_contagem",\n'
    '     M._v416_base_included(fm) and not M._v416_base_included([p for p in fm if p != _base[0]] + ["TGLExt/Trocado.lean"]))')
rep('               and all(v["all_verified"] is True for v in R["registros_v415"].values())\n',
    '               and all(v["all_verified"] is True for v in R["registros_v415"].values())\n'
    '               and all(v["all_verified"] is True for v in R["registros_v416"].values())\n'
    '               and R["prova_final"]["gate_quatro"] == R["gate_recolocado_nos_quatro_degraus"]\n')
rep('               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and v.get("secao_v415") and not v.get("frases_retiradas_do_v413")',
    '               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and v.get("secao_v415") and v.get("secao_v416")\n'
    '                       and v.get("pnp_com_a_v416") and v.get("resumo_com_a_escalonadora") and not v.get("frases_retiradas_do_v413")')
rep('p = os.path.join(HERE, f"ENSAIO_A_SECO_v415_{STAMP}.json")', 'p = os.path.join(HERE, f"ENSAIO_A_SECO_v416_{STAMP}.json")')
rep('                                        "registros_v414", "registros_v415", "prova_final", "artigo", "passou")}',
    '                                        "registros_v414", "registros_v415", "registros_v416", "prova_final", "vereditos_que_mudaram", "artigo", "passou")}')
import ast  # noqa: E402
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("ensaio_a_seco_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16])
