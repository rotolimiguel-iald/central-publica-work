# -*- coding: utf-8 -*-
"""gerar_preparar_rodada_v416.py -- derives preparar_rodada_v416.py (the empty folder of the v416 run, C:\\t\\k416\\rodada, and its
data manifest) from preparar_rodada_v415.py. Anchored replacements, each count asserted. The data of the v416 run are exactly the
pinned data of the v415 run (the v416 changes only the kernel, a register and the article): the v416 data manifest is the v415 one
with only the folder changed. The pin of the v415 data manifest is computed here from the file, never typed.
usage: python -X utf8 -B gerar_preparar_rodada_v416.py"""
import ast
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V415 = os.path.join(os.path.dirname(HERE), "v415")
SRC = os.path.join(V415, "preparar_rodada_v415.py")
OUT = os.path.join(HERE, "preparar_rodada_v416.py")
M15 = os.path.join(V415, "MANIFESTO_DADO_DA_RODADA_v415.json")
m15 = open(M15, "rb").read()
M15_SHA = hashlib.sha256(m15).hexdigest()
man = json.loads(m15)
assert man["pasta"] == r"C:\t\k415\rodada" and man.get("pronto") and man.get("ao_lado")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:90], c, n)
    t = t.replace(old, new)


rep('"""preparar_rodada_v415.py -- the empty folder of the v415 run (C:\\\\t\\\\k415\\\\rodada) and its data manifest.',
    '"""preparar_rodada_v416.py -- the empty folder of the v416 run (C:\\\\t\\\\k416\\\\rodada) and its data manifest (derived from the v415 one by\n'
    'gerar_preparar_rodada_v416.py).')
rep('The data of the v415 run are exactly the pinned data of the v414 run (the v415 changes only the kernel and a register):\n'
    'MANIFESTO_DADO_DA_RODADA_v415.json is the v414 data manifest with only the folder changed.',
    'The data of the v416 run are exactly the pinned data of the v415 run (the v416 changes only the kernel, a register and the article):\n'
    'MANIFESTO_DADO_DA_RODADA_v416.json is the v415 data manifest with only the folder changed.')
rep('packages are copied from the folder the v414 preparation used.', 'packages are copied from the folder the v415 preparation used.')
rep('M14 = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v414\\MANIFESTO_DADO_DA_RODADA_v414.json"',
    'M14 = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v415\\MANIFESTO_DADO_DA_RODADA_v415.json"')
rep('M14_SHA = "08f36b23cdeb7e6a1c606223c58c159ed574bb55cd28e13fe60106de33257faf"', 'M14_SHA = "%s"' % M15_SHA)
rep('RUN = r"C:\\t\\k415\\rodada"', 'RUN = r"C:\\t\\k416\\rodada"')
rep('MAN_P = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v415.json")', 'MAN_P = os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v416.json")')
rep('assert hashlib.sha256(raw).hexdigest() == M14_SHA, "the v414 data manifest changed"', 'assert hashlib.sha256(raw).hexdigest() == M14_SHA, "the v415 data manifest changed"')
rep('assert man["pasta"] == r"C:\\t\\k414c\\rodada" and man.get("pronto") and man.get("ao_lado")',
    'assert man["pasta"] == r"C:\\t\\k415\\rodada" and man.get("pronto") and man.get("ao_lado")')
rep('man["origem"] = {"manifesto_v414": M14, "sha256": M14_SHA, "mudou_so": ["pasta"]}', 'man["origem"] = {"manifesto_v415": M14, "sha256": M14_SHA, "mudou_so": ["pasta"]}')
rep('assert open(MAN_P, "rb").read() == new, "a different v415 data manifest already exists"', 'assert open(MAN_P, "rb").read() == new, "a different v416 data manifest already exists"')
# the folder may be prepared again in place while it holds no run (no program, no core, no seal, no kernel build)
rep('assert not os.path.exists(RUN), "the v415 run folder already exists"',
    'assert not any(os.path.exists(os.path.join(RUN, x)) for x in ("um.py", "um_absoluto.json", "um_absoluto_selo.json", os.path.join("tgl_kernel", ".lake", "build"))), \\\n'
    '    "the v416 run folder already holds a run"')
rep('    os.makedirs(os.path.dirname(dst), exist_ok=True)\n',
    '    os.makedirs(os.path.dirname(dst), exist_ok=True)\n'
    '    if os.path.isfile(dst) and os.path.getsize(dst) == r["bytes"] and sha(dst) == r["sha256"]:\n'
    '        return {"rel": name, "ok": True}\n')
rep('os.makedirs(os.path.join(RUN, "cache"))', 'os.makedirs(os.path.join(RUN, "cache"), exist_ok=True)')
# the program pins um_absoluto_forma_canonica.md as an input read before it is emitted again (input_then_output): the canonical form
# of the sealed base. The v416 candidate pins the one the sealed v415 emitted (the bytes the v415 seal pins, in Nós), so the side
# entry of the data manifest carries those bytes; nothing else of the manifest changes but the folder
rep('man["pasta"] = RUN\n',
    'man["pasta"] = RUN\n'
    '_seal = json.loads(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb").read())\n'
    'assert _seal["um_version"] == "v415"\n'
    '_fc = [r for r in man["ao_lado"] if r["rel"] == "um_absoluto_forma_canonica.md"]\n'
    'assert len(_fc) == 1 and sha(SIDE["um_absoluto_forma_canonica.md"]) == _seal["sha256"]["um_absoluto_forma_canonica.md"]\n'
    '_fc[0].update(bytes=os.path.getsize(SIDE["um_absoluto_forma_canonica.md"]), sha256=_seal["sha256"]["um_absoluto_forma_canonica.md"])\n')
rep('man["origem"] = {"manifesto_v415": M14, "sha256": M14_SHA, "mudou_so": ["pasta"]}',
    'man["origem"] = {"manifesto_v415": M14, "sha256": M14_SHA, "mudou_so": ["pasta", "ao_lado: um_absoluto_forma_canonica.md, a da base selada (v415)"]}')
rep('p = os.path.join(HERE, "PREPARO_DA_PASTA_v415_%s.json"', 'p = os.path.join(HERE, "PREPARO_DA_PASTA_v416_%s.json"')
assert "v414" not in t.replace("M14", ""), "a v414 reference is left"
ast.parse(t)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("preparar_rodada_v416.py", len(out), hashlib.sha256(out).hexdigest()[:16], "| manifesto v415", M15_SHA[:16], "| pinados", len(man["arquivos"]) + len(man["ao_lado"]),
      "| bytes dos dados", sum(r["bytes"] for r in man["arquivos"]) + sum(r["bytes"] for r in man["ao_lado"]))
