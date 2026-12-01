# -*- coding: utf-8 -*-
"""Mutation test of the v415 checker's new rule (26/11): extract, from the generated conferir_pos_rodada_v415.py, the lines from the
qg_closure move check to the end of the moved_v statement, and run them on synthetic cores. Read-only on the checker.
usage: testar_gate_move_conferidor.py <conferir_pos_rodada_v415.py>"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
src = open(sys.argv[1], encoding="utf-8").read()
a = src.index('    _qg, _qg0 = core.get("qg_closure")')
b = src.index('    check("all_verified igual ao da base', a)
block = "\n".join(ln[4:] for ln in src[a:b].split("\n"))
PRE = "QG_CLOSURE_GATE_INSTALLED_FAIL_CLOSED__NEGATIVE_PROBES_PASS__CURRENT_STATE_"
G13, G15 = "TGL_QG_MODEL_FORMALLY_CLOSED__X", "TGL_QG_FINAL_PROOF__Y"


def run(core, core0):
    C = []
    env = {"core": core, "core0": core0, "S0": {"qg_closure_verdict": G13}, "man": {"gate_esperado": G15}, "FREE": set(), "PREFIX_ONLY": set(),
           "vkind": lambda d: type(d.get("verdict")).__name__ if isinstance(d, dict) else "absent", "norm": lambda k, v: str(v),
           "check": lambda n, ok, d=None: C.append((n, bool(ok)))}
    exec(block, env)
    return env["moved_v"], C


base0 = {"qg_closure": {"verdict": PRE + G13, "all_verified": True}, "outro": {"verdict": "A"}}
ok_core = {"qg_closure": {"verdict": PRE + G15, "verdict_before_final_proof": PRE + G13}, "outro": {"verdict": "A"}}
cases = [
    ("movimento certo", ok_core, [], True),
    ("veredito errado", {"qg_closure": {"verdict": PRE + "OUTRO", "verdict_before_final_proof": PRE + G13}, "outro": {"verdict": "A"}}, ["qg_closure"], False),
    ("sem o veredito anterior", {"qg_closure": {"verdict": PRE + G15}, "outro": {"verdict": "A"}}, ["qg_closure"], False),
    ("veredito anterior errado", {"qg_closure": {"verdict": PRE + G15, "verdict_before_final_proof": "X"}, "outro": {"verdict": "A"}}, ["qg_closure"], False),
    ("prefixo trocado", {"qg_closure": {"verdict": "Z_" + G15, "verdict_before_final_proof": PRE + G13}, "outro": {"verdict": "A"}}, ["qg_closure"], False),
    ("outro registro movido", dict(ok_core, outro={"verdict": "B"}), ["outro"], True),
    ("qg_closure intacto (sem movimento)", {"qg_closure": {"verdict": PRE + G13}, "outro": {"verdict": "A"}}, [], False),
]
n_ok = 0
for nome, core, want_moved, want_check in cases:
    moved, C = run(core, base0)
    chk = [ok for n, ok in C if n.startswith("qg_closure:")]
    good = moved == want_moved and chk == [want_check]
    n_ok += good
    print("%s %-36s moved_v=%s check_qg=%s" % ("PASSA" if good else "FALHA", nome, moved, chk))
print("RESULTADO %d/%d" % (n_ok, len(cases)))
sys.exit(0 if n_ok == len(cases) else 1)
