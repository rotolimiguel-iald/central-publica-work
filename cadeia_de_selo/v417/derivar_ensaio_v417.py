# -*- coding: utf-8 -*-
"""derivar_ensaio_v417.py -- derives ensaio_a_seco_v417.py (the dry rehearsal of the v417 candidate) from v416\\ensaio_a_seco_v416.py.
Anchored replacements, each count asserted. What changes: the candidate, the sandbox and the test folder (k417); the audit log is the
v417 sandbox audit, and the sources of the declarations are read from it too (the register of the third-party library reads them); the
flags of v417 are set from it; the pillar is put in the mode of the run that seals (reused by its key); the v417 registers are reported
and must seal; the single-file register is expected to change its verdict name; the article must carry the v417 section before the v416
one, the item of the v417 in the section on P = nP and the new sentence of the abstract; and the seal path is exercised with the
inherited selftest (it seals with the inheritance stated, and does not seal without it).
usage: python -I -B -X utf8 derivar_ensaio_v417.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v416", "ensaio_a_seco_v416.py")
OUT = os.path.join(HERE, "ensaio_a_seco_v417.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""ensaio_a_seco_v416.py -- dry rehearsal of the v416 candidate (derived from the v415 one by gerar_ensaio_v416.py)',
    '"""ensaio_a_seco_v417.py -- dry rehearsal of the v417 candidate (derived from the v416 one by derivar_ensaio_v417.py)')
rep('2. every register of v393..v416 as main() runs them', '2. every register of v393..v417 as main() runs them')
rep('CAND = r"C:\\t\\k416\\candidato\\um.py"', 'CAND = r"C:\\t\\k417\\candidato\\um.py"')
rep('D = rf"C:\\t\\k416\\ensaio_{STAMP}"', 'D = rf"C:\\t\\k417\\ensaio_{STAMP}"')
rep('log = open(max(glob.glob(os.path.join(HERE, "kernel", "audit_v416_*.log"))), "rb").read().decode("utf-8", "replace")',
    'log = open(max(glob.glob(os.path.join(HERE, "kernel", "audit_v417_*.log"))), "rb").read().decode("utf-8", "replace")')
# the sources of the declarations, as the audit of this kernel prints them (the sealed core carries those of the v416 kernel)
rep('kf["axiom_report"] = ax\n',
    '# the audit of this kernel read by the PROGRAM\'s own readers (the ones the rite uses): the axioms, the sources of the declarations and\n'
    '# the coverage; a name the readers cannot read, or a declaration outside the trio, would fail the kernel in the run\n'
    '_pa, _pp = M.parse_lean_axioms_v394(log), M.parse_lean_provenance_v394(log)\n'
    '_cv = M._v392_axiom_coverage(log, _pa["axioms"])\n'
    'R["leitores_do_programa_no_audit"] = {"axiomas_ok": _pa["ok"], "fontes_ok": _pp["ok"], "erros": (list(_pa["errors"]) + list(_pp["errors"]))[:6],\n'
    '                                      "mesmos_nomes": set(_pp["sources"]) == set(_pa["axioms"]), "n_axiomas": len(_pa["axioms"]), "n_fontes": len(_pp["sources"]),\n'
    '                                      "so_no_regex_do_ensaio": len(set(ax) - set(_pa["axioms"])), "so_no_leitor_do_programa": len(set(_pa["axioms"]) - set(ax)),\n'
    '                                      "cobertura": {k_: v_ for k_, v_ in _cv.items() if not isinstance(v_, (list, dict)) or len(v_) < 12}}\n'
    'print("leitores do programa no audit", R["leitores_do_programa_no_audit"], flush=True)\n'
    'ax = dict(_pa["axioms"])\n'
    'kf["axiom_report"] = ax\n'
    'kf["declaration_sources_v394"] = dict(_pp["sources"])\n'
    'kf["declaration_sources_status_v394"] = {"ok": _pp["ok"] and _pa["ok"] and set(_pp["sources"]) == set(_pa["axioms"]), "errors": list(_pp["errors"]) + list(_pa["errors"]),\n'
    '                                         "compiler_names": len(_pp["sources"]), "audited_names": len(_pa["axioms"])}\n'
    'kf["axiom_coverage_v392"] = _cv\n')
rep('    if k.startswith("ext_") and "_416_" in k:', '    if k.startswith("ext_") and "_417_" in k:')
rep('# the probes compile against the kernel the candidate EMBEDS, built in its own sandbox (caixa_v416.py: C:\\t\\k416\\final), never against\n'
    '# the workshop or a v415 folder;',
    '# the probes compile against the kernel the candidate EMBEDS, built in its own sandbox (caixa_v417.py: C:\\t\\k417\\final), never against\n'
    '# the workshop or a v416 folder;')
rep('_SB415 = r"C:\\t\\k416\\final"', '_SB415 = r"C:\\t\\k417\\final"')
rep('M.BASE, M.CACHE = r"C:\\t\\k416\\rodada", r"C:\\t\\k416\\rodada\\cache"', 'M.BASE, M.CACHE = r"C:\\t\\k417\\rodada", r"C:\\t\\k417\\rodada\\cache"')
# the run that seals reuses the pillar by its key: the rehearsal puts the register of the pillar in that mode
rep('core.setdefault("quantum_pillar_v384", {})["mode"] = "COMPUTE"', 'core.setdefault("quantum_pillar_v384", {})["mode"] = "REUSE"')
rep('                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V416_NOMES_REGISTROS}\n',
    '                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V416_NOMES_REGISTROS}\n'
    'R["registros_v417"] = {k: {"all_verified": now.get(k), "falhas": (core.get(k) or {}).get("failures") or (core.get(k) or {}).get("falhas"),\n'
    '                           "verdict": (core.get(k) or {}).get("verdict")} for k in M._V417_NOMES_REGISTROS}\n'
    'R["third_party_v417"] = {k: v for k, v in (core.get("third_party_v417") or {}).items()}\n'
    'R["arquivo_unico_v414"] = {"all_verified": now.get("arquivo_unico_v414"), "verdict": (core.get("arquivo_unico_v414") or {}).get("verdict")}\n')
rep('"gate_esperado": json.load(open(os.path.join(HERE, "CANDIDATO_v416.json"), encoding="utf-8"))["gate_esperado"]}',
    '"gate_esperado": json.load(open(os.path.join(HERE, "CANDIDATO_v417.json"), encoding="utf-8"))["gate_esperado"]}')
rep('# a verdict that changes against the sealed v415 fails the rehearsal', '# a verdict that changes against the sealed v416 fails the rehearsal')
rep('MUDANCA_ESPERADA = {"varredura_e_sorry_v392": "a varredura conta os arquivos do kernel, que crescem com os módulos novos"}',
    'MUDANCA_ESPERADA = {"varredura_e_sorry_v392": "a varredura conta os arquivos do kernel, que crescem com os módulos novos",\n'
    '                    "arquivo_unico_v414": "o nome do veredito passa a dizer os dois modos do pilar e o autoteste da rodada ou herdado",\n'
    '                    "quantum_pillar_v384": "o ensaio põe o pilar no modo da rodada que sela (reaproveitado pela chave)"}')
rep('            title16 = "O que fica claro na v416" if lang == "pt" else "What becomes clear in v416"\n'
    '            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt, "secao_v415": title15 in body_txt, "secao_v416": title16 in body_txt,',
    '            title16 = "O que fica claro na v416" if lang == "pt" else "What becomes clear in v416"\n'
    '            title17 = "O que fica claro na v417" if lang == "pt" else "What becomes clear in v417"\n'
    '            R["artigo"][lang] = {"pdf": ok, "secao_v414": title in body_txt, "secao_v415": title15 in body_txt, "secao_v416": title16 in body_txt,\n'
    '                                 "secao_v417": title17 in body_txt,')
rep('                "secao_pnp_antes_da_v415": 0 <= body_txt.find(_pnp) < body_txt.find(title16) < body_txt.find(title15),',
    '                "secao_pnp_antes_da_v415": 0 <= body_txt.find(_pnp) < body_txt.find(title17) < body_txt.find(title16) < body_txt.find(title15),\n'
    '                "pnp_com_a_v417": ("v417, a igualdade clássica e a fronteira" if lang == "pt" else "v417, the classical equality and the frontier") in body_txt,\n'
    '                "resumo_com_a_biblioteca": ("tomado de uma biblioteca pública de terceiros" if lang == "pt" else\n'
    '                                            "taken from a public third-party library") in body_txt.split("\\\\end{abstract}", 1)[0],\n'
    '                "referencia_da_biblioteca": M._V417_THIRD_PARTY["commit"] in body_txt.replace("\\\\allowbreak{}", "").replace("\\\\_", "_"),')
rep('                                  < body_txt.find(title16)),', '                                  < body_txt.find(title17)),')
# the seal path with the inherited selftest: it seals only with the inheritance stated by the program
rep('        ("selo_exposto_no_fim", "FAIL_CLOSED_SELFTEST_PASSED", {}, 0, True)):\n',
    '        ("selo_exposto_no_fim", "FAIL_CLOSED_SELFTEST_PASSED", {}, 0, True),\n'
    '        ("autoteste_herdado_sem_o_estado_nao_sela", M._V417_INHERITED, {}, 5, False),\n'
    '        ("autoteste_herdado_com_outro_selo_base_nao_sela", M._V417_INHERITED, {}, 5, False),\n'
    '        ("autoteste_herdado_sela", M._V417_INHERITED, {}, 0, True)):\n')
rep('    M.OUT, M.main, M.selftest_fail_closed = d_, fake_main(**kw), (lambda st=st: st)\n',
    '    M.OUT, M.main, M.selftest_fail_closed = d_, fake_main(**kw), (lambda st=st: st)\n'
    '    M._V417_SELFTEST_INHERITANCE = {"autoteste_herdado_sela": {"state": "INHERITED", "base_seal_sha256": M._V417_BASE["seal_sha256"]},\n'
    '                                    "autoteste_herdado_com_outro_selo_base_nao_sela": {"state": "INHERITED", "base_seal_sha256": "0" * 64},\n'
    '                                    }.get(label, {"state": "NOT_ASKED"})\n')
rep('for k, v in _keep.items():\n    setattr(M, k, v)\n',
    'for k, v in _keep.items():\n    setattr(M, k, v)\nM._V417_SELFTEST_INHERITANCE = {"state": "NOT_ASKED"}\n'
    '# the inherited selftest, with the real files: it inherits with the base seal of Nós and the kernel materialised in this folder, and it\n'
    '# refuses (the selftest would run) without the request and with another seal\n'
    '_env0 = {k_: os.environ.get(k_) for k_ in ("TGL_SELFTEST_INHERIT", "TGL_BASE_SEAL")}\n'
    'os.environ.pop("TGL_SELFTEST_INHERIT", None)\n'
    'os.environ["TGL_BASE_SEAL"] = os.path.join(NOS, "um_absoluto_selo.json")\n'
    '_r0 = M.selftest_inherited_v417()\n'
    'os.environ["TGL_SELFTEST_INHERIT"] = "1"\n'
    '_r1, _s1 = M.selftest_inherited_v417(), dict(M._V417_SELFTEST_INHERITANCE)\n'
    'os.environ["TGL_BASE_SEAL"] = os.path.join(NOS, "um_absoluto.json")\n'
    '_r2, _s2 = M.selftest_inherited_v417(), dict(M._V417_SELFTEST_INHERITANCE)\n'
    'for k_, v_ in _env0.items():\n'
    '    os.environ.pop(k_, None) if v_ is None else os.environ.__setitem__(k_, v_)\n'
    'M._V417_SELFTEST_INHERITANCE = {"state": "NOT_ASKED"}\n'
    'case("heranca_com_os_arquivos_reais", _r0 is None and _r1 == M._V417_INHERITED and _s1.get("state") == "INHERITED" and _r2 is None\n'
    '     and _s2.get("reasons") == ["BASE_SEAL_IS_NOT_THE_PINNED_ONE"], herdou=_s1, recusou=_s2)\n')
rep('               and all(v["all_verified"] is True for v in R["registros_v416"].values())\n',
    '               and all(v["all_verified"] is True for v in R["registros_v416"].values())\n'
    '               and all(v["all_verified"] is True for v in R["registros_v417"].values())\n'
    '               and R["arquivo_unico_v414"]["all_verified"] is True\n'
    '               and R["leitores_do_programa_no_audit"]["axiomas_ok"] and R["leitores_do_programa_no_audit"]["fontes_ok"]\n'
    '               and R["leitores_do_programa_no_audit"]["mesmos_nomes"] and R["leitores_do_programa_no_audit"]["cobertura"].get("ok") is True\n')
rep('               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and v.get("secao_v415") and v.get("secao_v416")\n',
    '               and all(isinstance(v, dict) and v.get("pdf") is True and v.get("secao_v414") and v.get("secao_v415") and v.get("secao_v416")\n'
    '                       and v.get("secao_v417") and v.get("pnp_com_a_v417") and v.get("resumo_com_a_biblioteca") and v.get("referencia_da_biblioteca")\n')
rep('p = os.path.join(HERE, f"ENSAIO_A_SECO_v416_{STAMP}.json")', 'p = os.path.join(HERE, f"ENSAIO_A_SECO_v417_{STAMP}.json")')
rep('                                        "registros_v414", "registros_v415", "registros_v416", "prova_final", "vereditos_que_mudaram", "artigo", "passou")}',
    '                                        "leitores_do_programa_no_audit", "registros_v414", "registros_v415", "registros_v416", "registros_v417", "arquivo_unico_v414", "third_party_v417",\n'
    '                                        "prova_final", "vereditos_que_mudaram", "vereditos_que_mudaram_fora_do_esperado", "etapas", "artigo", "passou")}')
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("ensaio_a_seco_v417.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16])
