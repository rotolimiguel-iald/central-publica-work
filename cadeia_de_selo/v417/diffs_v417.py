# -*- coding: utf-8 -*-
"""diffs_v417.py -- (post-run of v417; mold: v416\\diffs_v416.py, without the version that lived inside it) AFTER the run and the checker that
MATCHED (TUDO_BATE): the two diffs that the custody publishes in diferencas_v417\\ (the G1 requires them), written in ...\\cadeia_de_selo\\v417\\:
  (1) DIFF_KERNEL_v417.txt: new, removed and changed files of the kernel EMBEDDED in the um.py v417 of the run (= the candidate) against the one in
      the sealed um.py v416 (the one in Nos before the installation; after it, its byte backup, read from the newest APLICADO_AO_CANONICO_*.json);
  (2) DIFF_v416_v417.diff: `diff -u` of um.py v416 against v417 (the record of the climb; text, it proves nothing).
Refuses if the base is not the sealed v416 (CANDIDATO_v417.json, base_sha256), if the candidate is not the pinned one, if a module was removed, if
the new modules are not EXACTLY the stones of CANDIDATO_v417.json (pedras), or if anything but the root TGLExt.lean changed (read from the two
embedded kernels, never typed). Temp writes; byte backup of what exists. Receipt DIFFS_v417_RECIBO.json.
usage: python -I -B -X utf8 diffs_v417.py [--ensaio <folder>]"""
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
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
RUN = r"C:\t\k417\rodada"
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


CAN = jl(os.path.join(V, "CANDIDATO_v417.json"))
# REHEARSAL (--ensaio <folder>): the candidate path of CANDIDATO_v417.json instead of the run's um.py, no checker, outputs in <folder>
ENSAIO = sys.argv[sys.argv.index("--ensaio") + 1] if "--ensaio" in sys.argv else None
if ENSAIO:
    assert os.path.normcase(os.path.abspath(ENSAIO)) != os.path.normcase(V), "the rehearsal folder cannot be the chain folder"
    os.makedirs(ENSAIO, exist_ok=True)
    _cf = ["(ensaio: sem conferidor)"]
else:
    # the checker that matched (the newest one; the name carries the stamp)
    _cf = sorted(p for p in glob.glob(os.path.join(V, "CONFERENCIA_POS_RODADA_v417_*.json"))
                 if re.fullmatch(r"CONFERENCIA_POS_RODADA_v417_\d{8}_\d{6}\.json", os.path.basename(p)))
    assert _cf, "no CONFERENCIA_POS_RODADA_v417_*.json: run the post-run checker first"
    CF = jl(_cf[-1])
    assert CF.get("veredito") == "TUDO_BATE" and CF.get("n") and CF.get("n_ok") == CF["n"], ("the newest checker did not match", os.path.basename(_cf[-1]))
OUTD = ENSAIO or V
# the candidate (the run's um.py) and the base (the sealed v416)
CAND = CAN["candidato"] if ENSAIO else os.path.join(RUN, "um.py")
rc = rb_(CAND)
assert sha(rc) == CAN["sha256"] and len(rc) == int(CAN["bytes"]), ("the run's um.py is not the pinned candidate", sha(rc)[:16])
selo_nos = jl(os.path.join(NOS, "um_absoluto_selo.json"))
if selo_nos.get("um_version") == "v416":
    BASE = os.path.join(NOS, "um.py")
else:
    AP = sorted(p for p in glob.glob(os.path.join(V, "APLICADO_AO_CANONICO_*.json")) if ".bak_" not in p)
    assert AP, "Nos is no longer at v416 and there is no APLICADO_AO_CANONICO_*.json with the byte backup of the v416 um.py"
    ap = jl(AP[-1])
    assert ap.get("estado") == "APLICADO" and ap.get("versao") == "v417", ("the newest installation record is not a finished v417 one", AP[-1])
    BASE = ap["backups"]["um.py"]["backup"]
rb = rb_(BASE)
assert sha(rb) == CAN["base_sha256"] and CAN.get("base_versao") == "v416", ("the base is not the sealed v416 of the candidate", sha(rb)[:16])
E0, E1 = embutido(rb), embutido(rc)
novos = sorted(set(E1) - set(E0))
removidos = sorted(set(E0) - set(E1))
mudados = changed(E0, E1)
nome = lambda k: os.path.splitext(os.path.basename(k))[0]
print("embedded: v416 %d | v417 %d | new %d | removed %d | changed %d" % (len(E0), len(E1), len(novos), len(removidos), len(mudados)))
assert not removidos, ("a kernel file was removed", removidos[:10])
T3P = "TGLExt/CLRSLean/"          # the third-party library sits under this folder: counted apart, never a stone of the house
casa = [k for k in novos if not k.startswith(T3P)]
terceiros = [k for k in novos if k.startswith(T3P)]
assert sorted(nome(k) for k in casa) == sorted(CAN["pedras"]) and all(k.startswith("TGLExt/") and k.count("/") == 1 for k in casa) \
    and len(terceiros) == int(CAN["n_terceiros"]), (
    "the new files of v417 are not the candidate's house modules plus its third-party files", sorted(set(map(nome, casa)) ^ set(CAN["pedras"]))[:10], len(terceiros))
assert mudados == ["TGLExt.lean"], ("v417 changes something of v416 other than the root", mudados)
assert len(E1) == int(CAN["entradas_do_hash"]), ("the embedded kernel does not have the entries the candidate pinned", len(E1))
h0, h1 = sha(rb)[:16], sha(rc)[:16]
out = ["DIFF DO KERNEL EMBUTIDO v416 (%s) -> v417 (%s)" % (h0, h1), "", "novos (%d):" % len(novos)]
out += ["  + %s  %s  %d B" % (k, sha(E1[k].encode("utf-8"))[:16], len(E1[k].encode("utf-8"))) for k in novos]
out += ["", "removidos (%d):" % len(removidos)] + ["  - " + k for k in removidos]
out += ["", "mudados (%d):" % len(mudados)] + ["  ~ %s  %s -> %s" % (k, sha(E0[k].encode("utf-8"))[:16], sha(E1[k].encode("utf-8"))[:16]) for k in mudados]
out += ["", "a v417 acrescenta %d arquivos novos ao kernel embutido (%d -> %d arquivos): %d modulos da casa e %d arquivos de uma biblioteca publica de terceiros "
        "(em TGLExt/CLRSLean/, com a referencia a origem no cabecalho de cada um); nenhum removido; o unico mudado e' a raiz, que importa os modulos da casa" % (
    len(novos), len(E0), len(E1), len(casa), len(terceiros))]
txt = ("\n".join(out) + "\n").encode("utf-8")
pk = os.path.join(OUTD, "DIFF_KERNEL_v417.txt")
grava(pk, txt)
dif = shutil.which("diff")
assert dif, "diff -u is not on the PATH"
r = subprocess.run([dif, "-u", "--label", "um.py v416 %s" % h0, "--label", "um.py v417 %s" % h1, BASE, CAND], capture_output=True)
assert r.returncode in (0, 1), ("diff -u failed", r.returncode, r.stderr[:300])
pd = os.path.join(OUTD, "DIFF_v416_v417.diff")
grava(pd, r.stdout)
rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "diffs_v417.py", "base": {"path": BASE, "sha256": sha(rb), "bytes": len(rb)},
       "candidato": {"path": CAND, "sha256": sha(rc), "bytes": len(rc)},
       "conferidor": {"arquivo": _cf[-1], "sha256": None if ENSAIO else sha(rb_(_cf[-1]))}, "ensaio": bool(ENSAIO),
       "DIFF_KERNEL_v417.txt": {"sha256": sha(rb_(pk)), "bytes": os.path.getsize(pk), "novos": len(novos), "removidos": 0, "mudados": mudados},
       "DIFF_v416_v417.diff": {"sha256": sha(r.stdout), "bytes": len(r.stdout), "ferramenta": dif, "rc": r.returncode}}
pr = os.path.join(OUTD, "DIFFS_v417_RECIBO.json")
grava(pr, json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8"))
# the module list, read from the two embedded kernels (the proof tree's v417 line reads it; nothing typed)
km = {"quando": rec["quando"], "por": "diffs_v417.py", "candidato_sha256": sha(rc), "base_sha256": sha(rb), "novos_v417": casa, "terceiros_v417": terceiros, "mudados": mudados}
grava(os.path.join(OUTD, "kernel_modulos_novos_v417.json"), json.dumps(km, ensure_ascii=False, indent=1).encode("utf-8"))
print("DIFF_KERNEL_v417.txt %s | DIFF_v416_v417.diff: %d B sha16 %s | recibo %s" % (rec["DIFF_KERNEL_v417.txt"]["sha256"][:16], len(r.stdout), sha(r.stdout)[:16], pr))
