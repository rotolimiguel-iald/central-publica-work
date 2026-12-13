# -*- coding: utf-8 -*-
"""derivar_bandeiras_v417.py -- writes kernel\\bandeiras_v417.py from v415\\kernel\\bandeiras_v415.py by exact replacements (each one
found exactly once). What changes: declarations whose source module is under a third-party prefix (--terceiros-prefixo) are counted
apart, get no flag and are not asked to be compiler auxiliaries; one more check says they are all within the three axioms.
usage: python -I -B -X utf8 derivar_bandeiras_v417.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "v415", "kernel", "bandeiras_v415.py")
DST = os.path.join(HERE, "kernel", "bandeiras_v417.py")
t = open(SRC, "rb").read().decode("utf-8")
TROCAS = [
    ('"""bandeiras_v415.py -- the flag rule of FLAGS_v4NN.json, re-derived as a script.',
     '"""bandeiras_v417.py -- the flag rule of FLAGS_v4NN.json (derived from bandeiras_v415.py by derivar_bandeiras_v417.py).\n\n'
     'With --terceiros-prefixo P, the new declarations whose source module is P or starts with "P." are third-party: counted apart,\n'
     'without a flag, outside the check of the names that belong to no listed module, and checked to be within the three axioms.'),
    ('    ap.add_argument("--sobrescrever", action="store_true")\n',
     '    ap.add_argument("--sobrescrever", action="store_true")\n'
     '    ap.add_argument("--terceiros-prefixo", default=None, help="source-module prefix of third-party code: counted apart, no flag")\n'),
    ('    por_mod = {m: [] for m in mods}\n    fora = []\n    for n in publicas:\n        m = modulo_de(n)\n',
     '    por_mod = {m: [] for m in mods}\n    fora = []\n    tp = a.terceiros_prefixo\n'
     '    eh_terceiro = (lambda n: fonte[n] == tp or fonte[n].startswith(tp + ".")) if tp else (lambda n: False)\n'
     '    terceiros = [n for n in novas if eh_terceiro(n)]\n'
     '    for n in publicas:\n        if eh_terceiro(n):\n            continue\n        m = modulo_de(n)\n'),
    ('        "toda_pedra_tem_bandeira": all(por_modulo[curto[m]] > 0 for m in mods),\n    }\n',
     '        "toda_pedra_tem_bandeira": all(por_modulo[curto[m]] > 0 for m in mods),\n'
     '        "terceiros_no_trio": all(n in axiomas and set(axiomas[n]) <= TRIO for n in terceiros),\n    }\n'),
    ('        "privadas": len(privadas),\n        k_fora: fora,\n',
     '        "privadas": len([n for n in privadas if not eh_terceiro(n)]),\n        "de_terceiros": len(terceiros),\n        k_fora: fora,\n'),
    ('"auxiliares": len(aux), "privadas": len(privadas), "fora": len(fora),',
     '"auxiliares": len(aux), "privadas": len(privadas), "de_terceiros": len(terceiros), "fora": len(fora),'),
]
for velho, novo in TROCAS:
    assert t.count(velho) == 1, (velho[:70], t.count(velho))
    t = t.replace(velho, novo)
compile(t, DST, "exec")
os.makedirs(os.path.dirname(DST), exist_ok=True)
with open(DST + ".tmp", "wb") as f:
    f.write(t.encode("utf-8"))
os.replace(DST + ".tmp", DST)
print("bandeiras_v417.py sha16", hashlib.sha256(t.encode("utf-8")).hexdigest()[:16], "| de", hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16], "|", len(TROCAS), "trocas")
