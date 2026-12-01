# -*- coding: utf-8 -*-
"""gerar_ensaio_v415.py -- derives ensaio_a_seco_v415.py (the dry rehearsal of the v415 candidate) from ensaio_a_seco_v414.py.
Anchored replacements, each count asserted. What changes: the candidate and the test folder (k415); the audit log is the v415
sandbox audit; the flags of v414 AND v415 are set from it (the sealed core is v413); the inclusion of the base by path is the
v415 one; the window of main() runs up to the v415 registers; the v415 registers are reported and must seal; the ladder of
v415 is normalised back to the v413 one; the article must carry the v415 section."""
import hashlib
import os
import sys

# 25/11/2026: superseded. ensaio_a_seco_v415.py is edited directly since the review of that day (the probes compile against the
# candidate's own sandbox; the article's form is checked; a changed verdict fails unless listed). Regenerating it from the v414
# rehearsal would undo those fixes, so this generator refuses to run.
raise SystemExit("gerar_ensaio_v415.py esta' superado: o ensaio_a_seco_v415.py e' editado diretamente desde 25/11 (nao regenerar)")

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\ensaio_a_seco_v414.py"
OUT = os.path.join(HERE, "ensaio_a_seco_v415.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""ensaio_a_seco_v414.py -- dry rehearsal of the v414 candidate', '"""ensaio_a_seco_v415.py -- dry rehearsal of the v415 candidate (derived from the v414 one by gerar_ensaio_v415.py)')
rep('2. every register of v393..v414 as main() runs them', '2. every register of v393..v415 as main() runs them')
rep('CAND = r"C:\\t\\k414c\\candidato_r10\\um.py"', 'CAND = r"C:\\t\\k415\\candidato\\um.py"')
rep('D = rf"C:\\t\\k414c\\ensaio_{STAMP}"', 'D = rf"C:\\t\\k415\\ensaio_{STAMP}"')
rep('log = open(max(glob.glob(r"C:\\t\\k414c\\audit_v414_*.log")), "rb").read().decode("utf-8", "replace")',
    'log = open(max(glob.glob(os.path.join(HERE, "kernel", "audit_v415_*.log"))), "rb").read().decode("utf-8", "replace")')
rep('    if k.startswith("ext_") and "_414_" in k:', '    if k.startswith("ext_") and ("_414_" in k or "_415_" in k):')
rep('kf["formal_base_paths_included"] = M._v414_base_included(fm)', 'kf["formal_base_paths_included"] = M._v415_base_included(fm)')
# v415: the probes of the computational path compile against the workshop build (the dry run has no built kernel in its folder)
rep('kf["formal_base_paths_included"] = M._v415_base_included(fm)\n',
    'kf["formal_base_paths_included"] = M._v415_base_included(fm)\n'
    '_SB415 = r"C:\\t\\k415\\oficina_v415"\n'
    '_KER415 = r"C:\\t\\k414c\\rodada_1_3091fd68\\tgl_kernel"\n'
    '_libs415 = [os.path.join(_SB415, "build"), os.path.join(_KER415, ".lake", "build", "lib", "lean")]\n'
    '_pk415 = os.path.join(_KER415, ".lake", "packages")\n'
    '_libs415 += [os.path.join(_pk415, n_, ".lake", "build", "lib", "lean") for n_ in sorted(os.listdir(_pk415))]\n'
    '_ENV415 = dict(os.environ, LEAN_PATH=os.pathsep.join(p_ for p_ in _libs415 if os.path.isdir(p_)))\n'
    '_LEAN415 = os.path.expanduser(r"~\\.elan\\toolchains\\leanprover--lean4---v4.31.0\\bin\\lean.exe")\n'
    '\n'
    '\n'
    'def _runner415(path_):\n'
    '    r_ = subprocess.run([_LEAN415, path_], cwd=os.path.join(_SB415, "src"), env=_ENV415, capture_output=True, timeout=1800)\n'
    '    return {"returncode": r_.returncode, "stdout": r_.stdout.decode("utf-8", "replace"), "stderr": r_.stderr.decode("utf-8", "replace"), "timeout": False}\n'
    '\n'
    '\n'
    '_cf415 = M._v415_computational_flag\n'
    'M._v415_computational_flag = lambda kf_, runner=None: _cf415(kf_, runner or _runner415)\n')
rep('M.BASE, M.CACHE = r"C:\\t\\k414c\\rodada", r"C:\\t\\k414c\\rodada\\cache"', 'M.BASE, M.CACHE = r"C:\\t\\k415\\rodada", r"C:\\t\\k415\\rodada\\cache"')
rep('last = next(i for i, n in enumerate(body) if "_v414_rodar_specs(core)" in text(n))', 'last = next(i for i, n in enumerate(body) if "_v415_final_proof(core)" in text(n))')
rep('                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V414_NOMES_REGISTROS}',
    '                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V414_NOMES_REGISTROS}\n'
    'R["registros_v415"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),\n'
    '                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V415_NOMES_REGISTROS}\n'
    '_pf15 = core.get("final_proof_v415") or {}\n'
    'R["prova_final"] = {"verdict": _pf15.get("verdict"), "all_verified": _pf15.get("all_verified"), "gate": ((core.get("qg_closure") or {}).get("gate") or {}).get("verdict"),\n'
    '                    "gate_quatro": ((core.get("qg_closure") or {}).get("gate") or {}).get("verdict_four_degrees"),\n'
    '                    "checagens_falhas": [d_ for d_, v_ in (_pf15.get("checks") or []) if not v_],\n'
    '                    "computacao": (_pf15.get("computation") or {}).get("flag"), "maquina_sem_o_leitor": (_pf15.get("computation") or {}).get("bare_machine"),\n'
    '                    "gate_esperado": json.load(open(os.path.join(HERE, "CANDIDATO_v415.json"), encoding="utf-8"))["gate_esperado"]}\n'
    'print("prova_final", R["prova_final"], flush=True)')
rep('_norm = lambda s: str(s).replace("18742", "18498")',
    '_E1 = str(M.prove_external_ladder.__code__.co_consts and len(M._LEAN_THEOREM_FLAGS))   # unused marker\n'
    '_norm = lambda s: str(s).replace(str(R["escada"][1]), "18498").replace("18742", "18498")')
rep('            title = "O que fica claro na v414" if lang == "pt" else "What becomes clear in v414"\n'
    '            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt,',
    '            title = "O que fica claro na v414" if lang == "pt" else "What becomes clear in v414"\n'
    '            title15 = "O que fica claro na v415" if lang == "pt" else "What becomes clear in v415"\n'
    '            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt, "secao_v415": title15 in body_txt,')
rep('_base = sorted(set(fm) - set(M._V414_BASE["added"]))\n'
    'case("inclusao_por_caminho_recusa_troca_com_a_mesma_contagem",\n'
    '     M._v414_base_included(fm) and not M._v414_base_included([p for p in fm if p != _base[0]] + ["TGLExt/Trocado.lean"]))',
    '_base = sorted(set(fm) - set(M._V415_BASE["added"]))\n'
    'case("inclusao_por_caminho_recusa_troca_com_a_mesma_contagem",\n'
    '     M._v415_base_included(fm) and not M._v415_base_included([p for p in fm if p != _base[0]] + ["TGLExt/Trocado.lean"]))')
rep('               and all(v["all_verified"] is True for v in R["registros_v414"].values()) and R["escada"][2] is True',
    '               and all(v["all_verified"] is True for v in R["registros_v414"].values()) and R["escada"][2] is True\n'
    '               and all(v["all_verified"] is True for v in R["registros_v415"].values())\n'
    '               and R["prova_final"]["all_verified"] is True and R["prova_final"]["gate"] == R["prova_final"]["gate_esperado"]')
rep('               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and not v.get("frases_retiradas_do_v413")',
    '               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and v.get("secao_v415") and not v.get("frases_retiradas_do_v413")')
rep('p = os.path.join(HERE, f"ENSAIO_A_SECO_v414_{STAMP}.json")', 'p = os.path.join(HERE, f"ENSAIO_A_SECO_v415_{STAMP}.json")')
rep('                                        "registros_v414", "artigo", "passou")}', '                                        "registros_v414", "registros_v415", "prova_final", "artigo", "passou")}')
t = t.replace('_E1 = str(M.prove_external_ladder.__code__.co_consts and len(M._LEAN_THEOREM_FLAGS))   # unused marker\n', '')
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("ensaio_a_seco_v415.py", len(out), hashlib.sha256(out).hexdigest())
