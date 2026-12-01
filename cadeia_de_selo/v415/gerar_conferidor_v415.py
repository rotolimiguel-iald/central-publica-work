# -*- coding: utf-8 -*-
"""gerar_conferidor_v415.py -- derives the v415 post-run checker (conferir_pos_rodada_v415.py) from the v414 checker R15.
Every change is an anchored replacement whose count is asserted. What changes:
  1. names and folders: v414 -> v415 (run folder C:\\t\\k415\\rodada, candidate manifest, data manifest, record, stdout);
  2. the keys v415 may add to the core: the v414 ones (v414 was never installed, so the base is still the sealed v413) plus
     the v415 registers and their phrase-guard key;
  3. the numbers that grow with the kernel are read from the v415 candidate manifest instead of being written in the code:
     the coverage (decl, thm), the ladder, the count of scanned files and the declaration count in the proof statute;
  4. the version check: v415;
  5. the single gate: the four-degree verdict must be the sealed v413 one, and the gate of the run must be the one the candidate
     manifest expects (gate_esperado, computed by the gate's own code), with the final-proof register verified; the register
     final_proof_v415 is one of the keys v415 may add to the core;
  6. the single gate in the core: the register qg_closure may move only to the state frozen in the candidate manifest
     (gate_esperado), with its prefix kept and the sealed v413 verdict beside it (verdict_before_final_proof); any other move
     of any verdict still fails.
The base check (the sealed v413 in Nós), the frozen differences (FREE, PREFIX_ONLY, OUTPUT_OVER_INPUT) and the local re-read
with the v414 mechanism names do not change."""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\conferir_pos_rodada_v414.py"
SRC_SHA = "84044eb64bbce66a4c015a2a4fa634c321e963e97f7f675f6ac6fa3453fcc0c5"
OUT = os.path.join(HERE, "conferir_pos_rodada_v415.py")
raw = open(SRC, "rb").read()
assert hashlib.sha256(raw).hexdigest() == SRC_SHA, "the v414 checker is not the R15 bytes"
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""conferir_pos_rodada_v414.py -- the post-run checker', '"""conferir_pos_rodada_v415.py -- the post-run checker (derived from the v414 checker R15 by gerar_conferidor_v415.py)')
rep('RUN = r"C:\\t\\k414c\\rodada"', 'RUN = r"C:\\t\\k415\\rodada"')
rep('NEW_KEYS = {"pedras_v414", "custo_leitura_v414", "arquivo_unico_v414", "kh_n1_cobertura_v414", "guarda_frases_v414",\n'
    '            "external_inputs_before_v414"}     # the only keys v414 may add to the core',
    'NEW_KEYS = {"pedras_v414", "custo_leitura_v414", "arquivo_unico_v414", "kh_n1_cobertura_v414", "guarda_frases_v414",\n'
    '            "external_inputs_before_v414",       # v414 was never installed: its keys are new against the sealed v413\n'
    '            "pedras_v415", "kh_n1_cobertura_v415", "guarda_frases_v415", "final_proof_v415"}     # the only keys v415 may add to the core')
rep('    check("gate igual", S.get("qg_closure_verdict") == S0.get("qg_closure_verdict"))\n',
    '    check("gate dos quatro degraus igual ao da v413", S.get("qg_closure_verdict_four_degrees") == S0.get("qg_closure_verdict"),\n'
    '          S.get("qg_closure_verdict_four_degrees"))\n'
    '    _pf = S.get("final_proof_v415") or {}\n'
    '    check("gate da rodada igual ao esperado no candidato (o degrau da prova final)", S.get("qg_closure_verdict") == man["gate_esperado"]\n'
    '          and _pf.get("all_verified") is True and _pf.get("path") == man["gate_caminho_esperado"], [S.get("qg_closure_verdict"), _pf])\n')
rep('man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v414.json")))', 'man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v415.json")))')
rep('out_b = rd(os.path.join(RUN, "rodada_v414_stdout.txt"))', 'out_b = rd(os.path.join(RUN, "rodada_v415_stdout.txt"))')
rep('rp_ = os.path.join(HERE, "RODADA_v414_%s.json" % run_id) if run_id else None', 'rp_ = os.path.join(HERE, "RODADA_v415_%s.json" % run_id) if run_id else None')
rep('check("versao v414", S.get("um_version") == "v414")', 'check("versao v415", S.get("um_version") == "v415")')
rep('os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json")', 'os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v415.json")', 2)
rep('check("cobertura", [cov.get("decl"), cov.get("thm"), cov.get("fora_do_trio")] == [45015, 33617, 0],',
    'check("cobertura", [cov.get("decl"), cov.get("thm"), cov.get("fora_do_trio")] == [man["cobertura"]["decl"], man["cobertura"]["thm"], 0],')
rep('v = re.sub(r"(?<!\\d)18742(?!\\d)", "18498", v)', 'v = re.sub(r"(?<!\\d)%d(?!\\d)" % man["escada"][1], "18498", v)')
rep('v = v.replace("TOKEN_SCAN_1926_FILES", "TOKEN_SCAN_1917_FILES")',
    'v = v.replace("TOKEN_SCAN_%d_FILES" % (1926 + len(man["pedras"])), "TOKEN_SCAN_1917_FILES")')
rep('v = v.replace("45015_OF_45015_DECLARATIONS", "44676_OF_44676_DECLARATIONS")',
    'v = v.replace("%d_OF_%d_DECLARATIONS" % (man["cobertura"]["decl"], man["cobertura"]["decl"]), "44676_OF_44676_DECLARATIONS")')
rep('p = os.path.join(HERE, "CONFERENCIA_POS_RODADA_v414_%s.json"', 'p = os.path.join(HERE, "CONFERENCIA_POS_RODADA_v415_%s.json"')
# 6. (26/11, before the R13 run) the single gate in the core: the register qg_closure is the only one whose verdict may move, and only to
# the state the candidate manifest froze (gate_esperado), with the same prefix and the sealed v413 verdict kept beside it
rep('    moved_v = sorted(k for k, v in core0.items() if isinstance(v, dict) and "verdict" in v and k not in FREE | PREFIX_ONLY\n',
    '    _qg, _qg0 = core.get("qg_closure") or {}, core0.get("qg_closure") or {}\n'
    '    _qpre = "QG_CLOSURE_GATE_INSTALLED_FAIL_CLOSED__NEGATIVE_PROBES_PASS__CURRENT_STATE_"\n'
    '    gate_move_ok = (str(_qg0.get("verdict")) == _qpre + str(S0.get("qg_closure_verdict")) and _qg.get("verdict") == _qpre + man["gate_esperado"]\n'
    '                    and _qg.get("verdict_before_final_proof") == _qg0.get("verdict"))\n'
    '    check("qg_closure: o veredito move so\' para o estado congelado no candidato (o gate unico), com o da v413 ao lado", gate_move_ok,\n'
    '          [_qg.get("verdict"), _qg.get("verdict_before_final_proof")])\n'
    '    MOVED_OK = {"qg_closure"} if gate_move_ok else set()\n'
    '    moved_v = sorted(k for k, v in core0.items() if isinstance(v, dict) and "verdict" in v and k not in FREE | PREFIX_ONLY | MOVED_OK\n')

left = [ln for ln in t.splitlines() if "v414" in ln]
allowed = ("derived from the v414 checker R15", "pedras_v414", "external_inputs_before_v414", "v414 was never installed",
           "external_inputs_v414", "_v414_verify_local", "_V414_SEAL_OBJECTS")
assert all(any(a in ln for a in allowed) for ln in left), [ln for ln in left if not any(a in ln for a in allowed)]
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
assert os.path.getsize(OUT + ".tmp") == len(out)
os.replace(OUT + ".tmp", OUT)
print("conferir_pos_rodada_v415.py", len(out), hashlib.sha256(out).hexdigest())
