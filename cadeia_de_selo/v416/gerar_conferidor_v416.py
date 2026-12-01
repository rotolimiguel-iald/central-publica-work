# -*- coding: utf-8 -*-
"""gerar_conferidor_v416.py -- derives conferir_pos_rodada_v416.py (the post-run checker, frozen before the run) from the v415 one.
Anchored replacements, each count asserted. What changes: the version names (run folder, candidate manifest, data manifest, stdout,
launcher record, receipt); the sealed base in Nós is the v415; the only keys the v416 may add to the core are those of its two
registers and of their phrase guard; the gate does not move in this version (its four degrees and its final degree are those of the
base, and the register's sentence with the one kept beside it are equal to the base's); the numbers the inherited verdicts carry
(the ladder, the files scanned, the declarations) are normalised back to those of the base, read from the base core, never typed.
usage: python -X utf8 -B gerar_conferidor_v416.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "conferir_pos_rodada_v415.py")
OUT = os.path.join(HERE, "conferir_pos_rodada_v416.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""conferir_pos_rodada_v415.py -- the post-run checker (derived from the v414 checker R15 by gerar_conferidor_v415.py)',
    '"""conferir_pos_rodada_v416.py -- the post-run checker (derived from the v415 checker by gerar_conferidor_v416.py)')
rep('RUN = r"C:\\t\\k415\\rodada"', 'RUN = r"C:\\t\\k416\\rodada"')
rep('NEW_KEYS = {"pedras_v414", "custo_leitura_v414", "arquivo_unico_v414", "kh_n1_cobertura_v414", "guarda_frases_v414",\n'
    '            "external_inputs_before_v414",       # v414 was never installed: its keys are new against the sealed v413\n'
    '            "pedras_v415", "kh_n1_cobertura_v415", "guarda_frases_v415", "final_proof_v415"}     # the only keys v415 may add to the core',
    'NEW_KEYS = {"pedras_v416", "kh_n1_cobertura_v416", "guarda_frases_v416"}     # the only keys v416 may add to the core')
rep('man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v415.json")))', 'man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v416.json")))')
rep('out_b = rd(os.path.join(RUN, "rodada_v415_stdout.txt"))', 'out_b = rd(os.path.join(RUN, "rodada_v416_stdout.txt"))')
rep('rp_ = os.path.join(HERE, "RODADA_v415_%s.json" % run_id) if run_id else None', 'rp_ = os.path.join(HERE, "RODADA_v416_%s.json" % run_id) if run_id else None')
rep('          isinstance(rr.get("selo_v413_sha256"), str) and sha(seal0_b) == rr.get("selo_v413_sha256"), sha(seal0_b)[:16])',
    '          isinstance(rr.get("selo_v415_sha256"), str) and sha(seal0_b) == rr.get("selo_v415_sha256"), sha(seal0_b)[:16])')
rep('    check("a base no Nos ainda e\' a v413 selada", S0.get("um_version") == "v413" and',
    '    check("a base no Nos ainda e\' a v415 selada", S0.get("um_version") == "v415" and')
rep('    same_base = (S0.get("um_version") == "v413" and', '    same_base = (S0.get("um_version") == "v415" and')
rep('    check("versao v415", S.get("um_version") == "v415")', '    check("versao v416", S.get("um_version") == "v416")')
rep('    check("gate dos quatro degraus igual ao da v413", S.get("qg_closure_verdict_four_degrees") == S0.get("qg_closure_verdict"),',
    '    check("gate dos quatro degraus igual ao da v415", S.get("qg_closure_verdict_four_degrees") == S0.get("qg_closure_verdict_four_degrees"),')
rep('    check("gate da rodada igual ao esperado no candidato (o degrau da prova final)", S.get("qg_closure_verdict") == man["gate_esperado"]\n',
    '    check("gate da rodada igual ao esperado no candidato e ao da v415 (o degrau da prova final)", S.get("qg_closure_verdict") == man["gate_esperado"] == S0.get("qg_closure_verdict")\n')
rep('"MANIFESTO_DADO_DA_RODADA_v415.json"', '"MANIFESTO_DADO_DA_RODADA_v416.json"', 2)
# the numbers the inherited verdicts carry, normalised back to the base's, read from the base core
rep('            v = re.sub(r"(?<!\\d)%d(?!\\d)" % man["escada"][1], "18498", v)',
    '            v = re.sub(r"(?<!\\d)%d(?!\\d)" % man["escada"][1], str(man["escada"][0]), v)')
rep('            v = v.replace("TOKEN_SCAN_%d_FILES" % (1926 + len(man["pedras"])), "TOKEN_SCAN_1917_FILES")',
    '            v = v.replace("TOKEN_SCAN_%d_FILES" % (N_SCAN0 + len(man["pedras"])), "TOKEN_SCAN_%d_FILES" % N_SCAN0)')
rep('            v = v.replace("%d_OF_%d_DECLARATIONS" % (man["cobertura"]["decl"], man["cobertura"]["decl"]), "44676_OF_44676_DECLARATIONS").replace(man["sha256"][:16], S0["sha256"]["um.py"][:16])',
    '            v = v.replace("%d_OF_%d_DECLARATIONS" % (man["cobertura"]["decl"], man["cobertura"]["decl"]), "%d_OF_%d_DECLARATIONS" % (N_DECL0, N_DECL0)).replace(man["sha256"][:16], S0["sha256"]["um.py"][:16])')
rep('    def norm(k, v):\n',
    '    N_SCAN0 = int(re.search(r"TOKEN_SCAN_(\\d+)_FILES", str((core0.get("varredura_e_sorry_v392") or {}).get("verdict"))).group(1))\n'
    '    N_DECL0 = int(core0["kernel_formalization"]["axiom_coverage_v392"]["decl"])\n'
    '    check("a escada da base e\' a do candidato", core0["external_ladder"]["n_theorems_expected"] == man["escada"][0])\n'
    '    def norm(k, v):\n')
# the gate does not move in the v416: the sentence of the register and the one kept beside it are those of the base
rep('    gate_move_ok = (str(_qg0.get("verdict")) == _qpre + str(S0.get("qg_closure_verdict")) and _qg.get("verdict") == _qpre + man["gate_esperado"]\n'
    '                    and _qg.get("verdict_before_final_proof") == _qg0.get("verdict"))\n'
    '    check("qg_closure: o veredito move so\' para o estado congelado no candidato (o gate unico), com o da v413 ao lado", gate_move_ok,\n'
    '          [_qg.get("verdict"), _qg.get("verdict_before_final_proof")])\n'
    '    MOVED_OK = {"qg_closure"} if gate_move_ok else set()\n',
    '    check("qg_closure: o veredito e o que fica ao lado sao os da base (o gate unico, sem mudanca nesta versao)",\n'
    '          _qg.get("verdict") == _qg0.get("verdict") == _qpre + man["gate_esperado"]\n'
    '          and isinstance(_qg0.get("verdict_before_final_proof"), str) and _qg.get("verdict_before_final_proof") == _qg0.get("verdict_before_final_proof"),\n'
    '          [_qg.get("verdict"), _qg.get("verdict_before_final_proof")])\n'
    '    MOVED_OK = set()\n')
rep('p = os.path.join(HERE, "CONFERENCIA_POS_RODADA_v415_%s.json"', 'p = os.path.join(HERE, "CONFERENCIA_POS_RODADA_v416_%s.json"')
left = sorted(set(__import__("re").findall(r"v41[345]\w*|k41[45]\w*", t)))
print("referencias a versoes anteriores que ficam (as chaves e funcoes herdadas):", left)
assert "v413" not in t and "k415" not in t and "v414" not in t.replace("external_inputs_v414", "").replace("_V414_SEAL_OBJECTS", "").replace("_v414_verify_local", ""), left
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("conferir_pos_rodada_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| base", hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16])
