# -*- coding: utf-8 -*-
"""c1: test the v414 re-reading with the live published v413 and with tampered inputs (reads only; publishes nothing)."""
import ast
import builtins
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
sys.path.insert(0, os.path.join(V, "insumos", "runtime"))
import releitura_v414 as R  # noqa: E402
R.UM_VERSION = "v413"   # the program under test

REPO = r"C:\IALD\Artigo\the_boundary"
FOLDER = "Um (absoluto) — Grande Atrator"
LIVE = ("https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/"
        "Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/")
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
sha = lambda b: hashlib.sha256(b).hexdigest()


NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"


def live(name):   # offline: the sealed v413 on disk
    with open(os.path.join(NOS, name), "rb") as f:
        return f.read()


NAMES = R._V414_CUSTODY_FILES
pub = {n: live(n) for n in NAMES}
me = live("um.py")
print("lido do disco", sha(me)[:16], {n: sha(b)[:16] for n, b in pub.items()}, flush=True)

src = me.decode("utf-8")
tree = ast.parse(src)
top, emb = {}, None
for n in tree.body:
    if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
        top[n.name] = n
    elif isinstance(n, (ast.Import, ast.ImportFrom)):
        for a in n.names:
            top[(a.asname or a.name).split(".")[0]] = n
    elif isinstance(n, (ast.Assign, ast.AnnAssign)):
        for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
            for x in ast.walk(t):
                if isinstance(x, ast.Name):
                    top[x.id] = n
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "_EMBEDDED_KERNEL_FILES":
            emb = ast.literal_eval(n.value)
# imports that the engine makes inside a top-level try/if (numpy among them)
for n in tree.body:
    if isinstance(n, (ast.Try, ast.If)):
        for s in n.body:
            if isinstance(s, (ast.Import, ast.ImportFrom)):
                for a in s.names:
                    top.setdefault((a.asname or a.name).split(".")[0], s)
need, todo = set(), ["verificar", "sidecar"]
while todo:
    k = todo.pop()
    if k in need or k not in top or k == "_EMBEDDED_KERNEL_FILES":
        continue
    need.add(k)
    for s in ast.walk(top[k]):
        if isinstance(s, ast.Name) and s.id in top and (s.id not in dir(builtins) or s.id in ("verificar", "sidecar")):
            todo.append(s.id)
import numpy  # noqa: E402  (the engine imports it before this block; a later re-import hid it from the extractor)
ns = {"__name__": "witness_only", "__file__": "um.py", "np": numpy}
# every plain top-level import of the standard library (or numpy) goes first, whatever its line
for n in tree.body:
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        mods = [n.module or ""] if isinstance(n, ast.ImportFrom) else [a.name for a in n.names]
        if all(m.split(".")[0] in sys.stdlib_module_names or m.split(".")[0] == "numpy" for m in mods):
            exec(compile(ast.Module(body=[n], type_ignores=[]), "imports", "exec"), ns)
nodes = sorted({id(top[k]): top[k] for k in need}.values(), key=lambda n: n.lineno)
exec(compile(ast.Module(body=nodes, type_ignores=[]), "witness_only", "exec"), ns)


def serve(files):
    def fetch(key, name):
        if name not in files:
            raise OSError("absent")
        return files[name]
    return fetch


def flip(b):
    i = len(b) // 2
    return b[:i] + bytes([b[i] ^ 1]) + b[i + 1:]


SEAL, CORE, WIT = NAMES
# synthetic positive: the v413 seal with the embedded-only formal hash, re-witnessed (a test object, never a seal)
s = json.loads(pub[SEAL])
s["formal_source_hash"] = R._v414_embedded_formal_hash(emb)
doc = json.loads(pub[CORE])
doc["core"]["kernel_formalization"]["formal_source_hash"] = s["formal_source_hash"]
core2 = json.dumps(doc).encode("utf-8")
s["sha256"][CORE] = sha(core2)


def package(change=None):
    x = json.loads(json.dumps(s))
    if change:
        change(x)
    b = json.dumps(x, indent=2).encode("utf-8")
    w = json.dumps(ns["sidecar"]([("um.py", me), (CORE, core2), (SEAL, b)], quem="test")).encode("utf-8")
    return {SEAL: b, CORE: core2, WIT: w}


good = package()
seal2, wit2 = good[SEAL], good[WIT]

previous = None
path = f"{FOLDER}/{SEAL}"
for c in subprocess.run(["git", "-C", REPO, "rev-list", "origin/main", "--", path], capture_output=True, check=True).stdout.decode().split():
    r = subprocess.run(["git", "-C", REPO, "show", f"{c}:{path}"], capture_output=True)
    if r.returncode == 0 and json.loads(r.stdout).get("um_version") == "v412":
        previous = r.stdout
        break
assert previous, "v412 seal not found in history"

second_only = json.loads(wit2)


def scramble(x):
    if isinstance(x, dict):
        return {k: scramble(v) for k, v in x.items()}
    if isinstance(x, list):
        return [scramble(v) for v in x]
    if isinstance(x, str) and len(x) == 64 and all(c in "0123456789abcdef" for c in x):
        return "0" * 64
    return x


second_only["objetos"][0]["acom"] = scramble(second_only["objetos"][0]["acom"])

CASES = [
    ("v413_selada_local", me, pub, False, "FORMAL_HASH_IS_NOT_THE_EMBEDDED_ONE"),
    ("positivo_sintetico", me, good, True, None),
    ("um_py_1_bit", flip(me), good, False, "KEY_IS_NOT_THE_SAME"),
    ("nucleo_1_bit", me, dict(good, **{CORE: flip(core2)}), False, "CORE_IS_NOT_THE_SEALED_ONE"),
    ("selo_de_outra_versao_v412", me, dict(good, **{SEAL: previous}), False, "KEY_IS_NOT_THE_SAME"),
    ("selo_reescrito_sem_testemunha", me, dict(good, **{SEAL: seal2 + b"\n"}), False, "FIRST_WITNESS_DIFFERS"),
    ("segunda_testemunha_adulterada", me, dict(good, **{WIT: json.dumps(second_only).encode()}), False, "SECOND_WITNESS_DIFFERS"),
    ("sem_result_hash", me, package(lambda x: x.pop("result_hash")), False, "RESULT_HASH_ABSENT"),
    ("result_hash_alheio", me, package(lambda x: x.update(result_hash="0" * 64)), False, "RESULT_HASH_IS_NOT_THE_CORES"),
    ("versao_alheia", me, package(lambda x: x.update(um_version="v000")), False, "VERSION_IS_NOT_THE_PROGRAMS"),
    ("gate_alheio", me, package(lambda x: x.update(qg_closure_verdict="X")), False, "GATE_IS_NOT_THE_CORES"),
    ("sem_autoteste", me, package(lambda x: x.pop("fail_closed_selftest")), False, "SELFTEST_NOT_PASSED"),
    ("custodia_ausente", me, {}, False, "CUSTODY_UNREADABLE"),
    ("custodia_truncada", me, dict(good, **{SEAL: seal2[:1000]}), False, "CUSTODY_MALFORMED"),
]
rows = []
for name, me_, files, want, why in CASES:
    t0 = time.time()
    r = R._v414_reread(me_, emb, ns["verificar"], serve(files))
    ok = r["accepted"] is want and (why is None or any(x.startswith(why) for x in r["reasons"]))
    if name == "v413_selada_local":
        ok = ok and r["reasons"] == [why]
    rows.append({"caso": name, "esperado_aceitar": want, "motivo_esperado": why, "ok": ok, "segundos": round(time.time() - t0, 1),
                 "aceito": r["accepted"], "motivos": r["reasons"], "veredito": r["verdict"]})
    print("OK  " if ok else "FALHA", name, r["accepted"], r["reasons"], rows[-1]["segundos"], flush=True)
src_mod = os.path.join(V, "insumos", "runtime", "releitura_v414.py")
rec = {"quando": STAMP, "modulo_sha256": sha(open(src_mod, "rb").read()), "um_publicado_sha256": sha(me),
       "publicados": {n: sha(b) for n, b in pub.items()}, "casos": rows, "passaram": sum(x["ok"] for x in rows), "total": len(rows),
       "limite": "a chave prova que e' a mesma; a autoridade vem do endereco da custodia; a segunda testemunha nao acrescenta sigilo nem resistencia independente do SHA-256",
       "estatuto": "candidata de runtime; o positivo e' objeto sintetico de teste, nunca selo; nao revisada; nao instalada"}
p = os.path.join(V, f"RECIBO_RELEITURA_v414_{STAMP}.json")
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
os.replace(p + ".tmp", p)
print(rec["passaram"], "de", rec["total"])
print(p)
