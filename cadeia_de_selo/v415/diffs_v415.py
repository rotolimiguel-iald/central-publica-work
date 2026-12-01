# -*- coding: utf-8 -*-
"""diffs_v415.py -- (post-run of v415; mold: v413\\pos_rito\\diffs_v413.py) AFTER the run and the checker that MATCHED (TUDO_BATE): the two diffs
that the custody publishes in diferencas_v415\\ (the G1 requires them: espelho_pares.montar_pares, item 7), written in ...\\cadeia_de_selo\\v415\\:
  (1) DIFF_KERNEL_v415.txt: new, removed and changed files of the kernel EMBEDDED in the um.py v415 of the run (= the candidate) against the one in
      the sealed um.py v413 (the one in Nos before the installation; after it, its byte backup, read from the newest APLICADO_AO_CANONICO_*.json);
  (2) DIFF_v413_v415.diff: `diff -u` of um.py v413 against v415 (the record of the climb; text, it proves nothing).
The diff is against v413 because v414 was never installed nor published: it is inside v415 whole. Refuses if the base is not the sealed v413
(CANDIDATO_v415.json, base_sha256), if the candidate is not the pinned one, if the sealed v414 run is not the v414 candidate, if a module was removed,
if the new modules of v415 over v414 are not EXACTLY the stones of CANDIDATO_v415.json (pedras), or if the changed files are not EXACTLY the root
TGLExt.lean plus what v414 changed over v413 (read from the two embedded kernels, never typed). Temp writes; byte backup of what exists.
Receipt DIFFS_v415_RECIBO.json. usage: python -I -B -X utf8 diffs_v415.py"""
import ast
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
V414 = os.path.join(os.path.dirname(V), "v414")
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
RUN = r"C:\t\k415\rodada"
RUN414 = r"C:\t\k414c\rodada"
sha = lambda b: hashlib.sha256(b).hexdigest()
rb_ = lambda p: open(p, "rb").read()
jl = lambda p: json.loads(rb_(p))


def embutido(raw):
    lines = raw.decode("utf-8").splitlines(keepends=True)
    i0 = [i for i, l in enumerate(lines) if l.startswith("_EMBEDDED_KERNEL_FILES = {")]
    assert len(i0) == 1, i0
    j = i0[0] + 1
    while lines[j].rstrip("\r\n") != "}":
        j += 1
    return ast.literal_eval("".join(lines[i0[0]:j + 1]).split("=", 1)[1].strip())


def changed(a, b):
    return sorted(k for k in set(a) & set(b) if a[k] != b[k])


def grava(p, b):
    if os.path.exists(p):
        bk = p + ".bak_" + time.strftime("%Y%m%d_%H%M%S")
        open(bk, "wb").write(rb_(p))
    open(p + ".tmp", "wb").write(b)
    assert os.path.getsize(p + ".tmp") == len(b)
    os.replace(p + ".tmp", p)


CAN = jl(os.path.join(V, "CANDIDATO_v415.json"))
CAN14 = jl(os.path.join(V414, "CANDIDATO_v414.json"))
# REHEARSAL (--ensaio <folder>): the candidate path of CANDIDATO_v415.json instead of the run's um.py, no checker, outputs in <folder>
ENSAIO = sys.argv[sys.argv.index("--ensaio") + 1] if "--ensaio" in sys.argv else None
if ENSAIO:
    assert os.path.normcase(os.path.abspath(ENSAIO)) != os.path.normcase(V), "the rehearsal folder cannot be the chain folder"
    os.makedirs(ENSAIO, exist_ok=True)
    _cf = ["(ensaio: sem conferidor)"]
else:
    # the checker that matched (the newest one; the name carries the stamp)
    _cf = sorted(p for p in glob.glob(os.path.join(V, "CONFERENCIA_POS_RODADA_v415_*.json"))
                 if re.fullmatch(r"CONFERENCIA_POS_RODADA_v415_\d{8}_\d{6}\.json", os.path.basename(p)))
    assert _cf, "no CONFERENCIA_POS_RODADA_v415_*.json: run the post-run checker first"
    CF = jl(_cf[-1])
    assert CF.get("veredito") == "TUDO_BATE" and CF.get("n") and CF.get("n_ok") == CF["n"], ("the newest checker did not match", os.path.basename(_cf[-1]))
OUTD = ENSAIO or V
# the candidate (the run's um.py) and the base (the sealed v413)
CAND = CAN["candidato"] if ENSAIO else os.path.join(RUN, "um.py")
rc = rb_(CAND)
assert sha(rc) == CAN["sha256"] and len(rc) == int(CAN["bytes"]), ("the run's um.py is not the pinned candidate", sha(rc)[:16])
selo_nos = jl(os.path.join(NOS, "um_absoluto_selo.json"))
if selo_nos.get("um_version") == "v413":
    BASE = os.path.join(NOS, "um.py")
else:
    AP = sorted(p for p in glob.glob(os.path.join(V, "APLICADO_AO_CANONICO_*.json")) if ".bak_" not in p)
    assert AP, "Nos is no longer at v413 and there is no APLICADO_AO_CANONICO_*.json with the byte backup of the v413 um.py"
    ap = jl(AP[-1])
    assert ap.get("estado") == "APLICADO" and ap.get("versao") == "v415", ("the newest installation record is not a finished v415 one", AP[-1])
    BASE = ap["backups"]["um.py"]["backup"]
rb = rb_(BASE)
assert sha(rb) == CAN["base_sha256"], ("the base is not the sealed v413 of the candidate", sha(rb)[:16])
# the sealed v414 run (inside v415): its um.py is the v414 candidate and its seal pins it
s14 = jl(os.path.join(RUN414, "um_absoluto_selo.json"))
r14 = rb_(os.path.join(RUN414, "um.py"))
assert s14.get("um_version") == "v414" and s14["sha256"]["um.py"] == sha(r14) == CAN14["sha256"] == CAN.get("base_gerador_sha256"), \
    "the sealed v414 run is not the v414 candidate the v415 was generated from"
E0, E14, E1 = embutido(rb), embutido(r14), embutido(rc)
novos = sorted(set(E1) - set(E0))
removidos = sorted(set(E0) - set(E1))
mudados = changed(E0, E1)
n14 = sorted(set(E14) - set(E0))
n15 = sorted(set(E1) - set(E14))
m14 = changed(E0, E14)
m15 = changed(E14, E1)
nome = lambda k: os.path.splitext(os.path.basename(k))[0]
print("embedded: v413 %d | v414 %d | v415 %d | new %d (v414 %d, v415 %d) | removed %d | changed %d" % (
    len(E0), len(E14), len(E1), len(novos), len(n14), len(n15), len(removidos), len(mudados)))
assert not removidos and not (set(E0) - set(E14)) and not (set(E14) - set(E1)), ("a kernel file was removed", removidos[:10])
assert sorted(nome(k) for k in n15) == sorted(CAN["pedras"]), ("the new modules of v415 over v414 are not the candidate's stones",
                                                               sorted(set(map(nome, n15)) ^ set(CAN["pedras"]))[:10])
assert m15 == ["TGLExt.lean"], ("v415 changes something of v414 other than the root", m15)
assert mudados == sorted(set(m14) | {"TGLExt.lean"}), ("the changed files are not the root plus what v414 changed", mudados, m14)
h0, h1 = sha(rb)[:16], sha(rc)[:16]
outros = [nome(k) for k in mudados if k != "TGLExt.lean"]
out = ["DIFF DO KERNEL EMBUTIDO v413 (%s) -> v415 (%s)" % (h0, h1), "", "novos (%d):" % len(novos)]
out += ["  + %s  %s  %d B" % (k, sha(E1[k].encode("utf-8"))[:16], len(E1[k].encode("utf-8"))) for k in novos]
out += ["", "removidos (%d):" % len(removidos)] + ["  - " + k for k in removidos]
out += ["", "mudados (%d):" % len(mudados)] + ["  ~ %s  %s -> %s" % (k, sha(E0[k].encode("utf-8"))[:16], sha(E1[k].encode("utf-8"))[:16]) for k in mudados]
out += ["", ("a v415, com a v414 inteira dentro dela, acrescenta %d modulos novos ao kernel embutido (%d -> %d arquivos): %d da v414 e %d da v415; nenhum "
             "removido; os mudados acima sao a raiz, que importa os novos%s") % (
    len(novos), len(E0), len(E1), len(n14), len(n15), (", e o que a v414 mudou na v413 (%s)" % ", ".join(outros)) if outros else "")]
txt = ("\n".join(out) + "\n").encode("utf-8")
pk = os.path.join(OUTD, "DIFF_KERNEL_v415.txt")
grava(pk, txt)
dif = shutil.which("diff")
assert dif, "diff -u is not on the PATH"
r = subprocess.run([dif, "-u", "--label", "um.py v413 %s" % h0, "--label", "um.py v415 %s" % h1, BASE, CAND], capture_output=True)
assert r.returncode in (0, 1), ("diff -u failed", r.returncode, r.stderr[:300])
pd = os.path.join(OUTD, "DIFF_v413_v415.diff")
grava(pd, r.stdout)
rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "diffs_v415.py", "base": {"path": BASE, "sha256": sha(rb), "bytes": len(rb)},
       "candidato": {"path": CAND, "sha256": sha(rc), "bytes": len(rc)}, "v414_dentro": {"path": os.path.join(RUN414, "um.py"), "sha256": sha(r14)},
       "conferidor": {"arquivo": _cf[-1], "sha256": None if ENSAIO else sha(rb_(_cf[-1]))}, "ensaio": bool(ENSAIO),
       "DIFF_KERNEL_v415.txt": {"sha256": sha(rb_(pk)), "bytes": os.path.getsize(pk), "novos": len(novos), "novos_v414": len(n14), "novos_v415": len(n15),
                                "removidos": 0, "mudados": mudados},
       "DIFF_v413_v415.diff": {"sha256": sha(r.stdout), "bytes": len(r.stdout), "ferramenta": dif, "rc": r.returncode}}
pr = os.path.join(OUTD, "DIFFS_v415_RECIBO.json")
grava(pr, json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
# the module lists, read from the two embedded kernels (the proof tree's v415 line reads them; nothing typed)
km = {"quando": rec["quando"], "por": "diffs_v415.py", "candidato_sha256": sha(rc), "base_sha256": sha(rb), "v414_sha256": sha(r14),
      "novos_v414": n14, "novos_v415": n15, "mudados": mudados, "mudados_pela_v414": m14}
grava(os.path.join(OUTD, "kernel_modulos_novos_v415.json"), json.dumps(km, ensure_ascii=False, indent=1).encode("utf-8"))
print("DIFF_KERNEL_v415.txt %s | DIFF_v413_v415.diff: %d B sha16 %s | recibo %s" % (rec["DIFF_KERNEL_v415.txt"]["sha256"][:16], len(r.stdout), sha(r.stdout)[:16], pr))
