# -*- coding: utf-8 -*-
"""c1: reproduce REV1 findings R04, R05, R07, R09, R10 on the frozen candidate and scripts.
Doubles only: no server, no network, no Nos, no real process is stopped. Every write goes to a fresh scratch folder."""
import ast
import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
T = tempfile.mkdtemp(prefix="rev1_", dir=HERE)
CAND = r"C:\t\k414c\candidato\um.py"
REV = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV1"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def put(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(b if isinstance(b, bytes) else b.encode("utf-8"))


def dump(p, o):
    put(p, json.dumps(o, ensure_ascii=False))


def rd(p):
    with open(p, "rb") as f:
        return f.read()


R = {}
raw = rd(CAND)
R["candidato_sha256"] = sha(raw)
pick = []
for n in ast.parse(raw.decode("utf-8")).body:
    nm = getattr(n, "name", None) or getattr((getattr(n, "targets", None) or [None])[0], "id", "")
    if nm.lower().startswith("_v414") and nm not in ("_V414_SPECS", "_V414_SECAO"):
        pick.append(n)
G = {"__name__": "cand414", "__file__": os.path.join(T, "um.py")}
exec("import os, sys, json, time, hashlib, subprocess, urllib.request, copy", G)
exec(compile(ast.Module(body=pick, type_ignores=[]), "candidato", "exec"), G)

# R04 and R05: isolated pillar, stale output
G.update(OUT=T, CACHE=os.path.join(T, "cache"), UM_VERSION="v414", _EMBEDDED_KERNEL_FILES={"A.lean": "x"},
         verificar=lambda *a: {"ok": True})
near = os.path.join(T, "um_absoluto_pilar_quantico.json")
put(near, b"SEALED")
put(G["__file__"], b"prog")
G["quantum_pillar_start_v384"] = lambda: {"mode": "X", "beta": 0}


def finish(*a, **k):
    put(os.path.join(G["OUT"], "um_absoluto_pilar_quantico.json"), b"NEW")
    return {"verdict": "V", "mode": "REUSE", "all_verified": False}


G["quantum_pillar_finish_v384"] = finish
R["R04_pilar_aceito_so_pela_string"] = G["_v414_execute"]("pilar", {"quantum_pillar_v384": {"verdict": "V"}})[0] is True
R["R05_pilar_sobrescreve_vizinho"] = rd(near) == b"NEW"
stale = os.path.join(T, "releitura", "um_absoluto_selo.json")
put(stale, b"{}")
real = G["_v414_reread"]
G["_v414_reread"] = lambda *a: {"key": "k", "accepted": False, "reasons": ["X"], "verdict": "NO_SEAL"}
with contextlib.redirect_stdout(io.StringIO()):
    G["_v414_stage_run"]({"run": []})
R["R05_saida_antiga_fica_apos_recusa"] = os.path.exists(stale)
G["_v414_reread"] = real

# R07: valid witnesses over inconsistent content
emb = G["_EMBEDDED_KERNEL_FILES"]
core = json.dumps({"core": {"qg_closure_verdict": "OTHER"}, "result_hash": "OTHER"}).encode()
seal = json.dumps({"um_version": "v000", "formal_source_hash": G["_v414_embedded_formal_hash"](emb),
                   "sha256": {"um.py": sha(b"prog"), "um_absoluto.json": sha(core)}}).encode()
objs = {"um.py": b"prog", "um_absoluto.json": core, "um_absoluto_selo.json": seal}
wit = json.dumps({"objetos": [{"nome": n, "sha256": sha(b)} for n, b in objs.items()]}).encode()
served = {"um_absoluto.json": core, "um_absoluto_selo.json": seal, "um_absoluto_selo_acom.json": wit}
R["R07_aceita_sem_result_hash_e_versao_alheia"] = real(b"prog", emb, lambda *a: {"ok": True}, lambda k, n: served[n])["accepted"]

# R09: the frozen checker on a fake run
w = os.path.join(T, "conferidor")
run, nos = os.path.join(w, "run"), os.path.join(w, "nos")
sentinel = os.path.join(w, "imported.txt")
fake = "\n".join(["open(%r, 'w').write('1')" % sentinel, "_V414_CUSTODY_FILES = ('um_absoluto.json',)", "_EMBEDDED_KERNEL_FILES = {}",
                  "verificar = None", "def _v414_reread(*a): return {'accepted': False, 'reasons': []}", ""])
put(os.path.join(run, "um.py"), fake)
put(os.path.join(nos, "um.py"), "base")
put(os.path.join(run, "rodada_v414_stdout.txt"), "RITO_RC=0")
dump(os.path.join(w, "CANDIDATO_v414.json"), {"sha256": "reviewed", "hash_formal_previsto": "f", "escada": [18498, 18742],
                                              "entradas_do_hash": 0, "registros": []})
dump(os.path.join(w, "MANIFESTO_DADO_DA_RODADA_v414.json"), {"arquivos": []})
pf = "TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__"
dump(os.path.join(nos, "um_absoluto_selo.json"), {"um_version": "v413", "sha256": {"um.py": sha(b"base")}})
dump(os.path.join(run, "um_absoluto_selo.json"), {"sha256": {"um.py": sha(rd(os.path.join(run, "um.py")))}})
dump(os.path.join(nos, "um_absoluto.json"), {"core": {
    "quantum_pillar_v384": {"verdict": pf + "A", "all_verified": True},
    "other": {"verdict": "X_18498", "all_verified": False}}})
dump(os.path.join(run, "um_absoluto.json"), {"core": {
    "quantum_pillar_v384": {"verdict": pf + "B", "all_verified": True, "mode": "COMPUTE"},
    "other": {"verdict": "X_18742", "all_verified": True},
    "external_ladder": {}, "kernel_formalization": {}}})
lines = rd(os.path.join(REV, "conferir_pos_rodada_v414.py")).decode("utf-8").split("\n")
n_sub = 0
for i, ln in enumerate(lines):
    if ln.startswith("RUN = "):
        lines[i], n_sub = "RUN = %r" % run, n_sub + 1
    elif ln.startswith("NOS = "):
        lines[i], n_sub = "NOS = %r" % nos, n_sub + 1
assert n_sub == 2, "checker roots not replaced"
put(os.path.join(w, "chk.py"), "\n".join(lines))
subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(w, "chk.py")], capture_output=True, timeout=60)
rep = [f for f in os.listdir(w) if f.startswith("CONFERENCIA")][0]
got = {c["checagem"]: c for c in json.loads(rd(os.path.join(w, rep)))["checagens"]}
moved = got["nenhum veredito fora das diferencas congeladas"]["detalhe"]
R["R09_reprova_pilar_com_prefixo_certo"] = "quantum_pillar_v384" in moved
R["R09_normaliza_18742_em_qualquer_chave"] = "other" not in moved
R["R09_false_para_true_passa"] = got["nada deixou de selar"]["ok"]
R["R09_manifesto_so_com_um_py_passa"] = all(c["ok"] for k, c in got.items() if k.startswith("selo pina"))
R["R09_importa_com_hash_divergente"] = os.path.exists(sentinel)

# R10: the launcher, every process call replaced by a double
lh = os.path.join(T, "lancador")
os.makedirs(os.path.join(lh, "run"))
L = types.ModuleType("lanc414")
L.__file__ = os.path.join(lh, "rodada_v414.py")
lsrc = rd(os.path.join(REV, "rodada_v414.py")).decode("utf-8")
exec(compile(lsrc, "lancador", "exec"), L.__dict__)
put(os.path.join(lh, "cand.py"), b"x")
dump(os.path.join(lh, "CANDIDATO_v414.json"), {"sha256": sha(b"x")})
dump(os.path.join(lh, "MANIFESTO_DADO_DA_RODADA_v414.json"), {"pronto": True, "arquivos": []})
dump(os.path.join(lh, "rev.json"), {"aprovado": True, "candidato_sha256": sha(b"x")})


class FakeProc:
    pid = -1
    stdin = types.SimpleNamespace(write=lambda b: None, close=lambda: None)

    def __init__(self):
        self.stdout = io.BytesIO(b"ok\n")

    def wait(self):
        return 0

    def poll(self):
        return 0


L.subprocess = types.SimpleNamespace(PIPE=None, STDOUT=None, Popen=lambda *a, **k: FakeProc(),
                                     run=lambda *a, **k: types.SimpleNamespace(returncode=0, stdout=b"30000\n"))
L.shutil = types.SimpleNamespace(which=lambda x: x, copyfile=shutil.copyfile)
L.CAND, L.RUN = os.path.join(lh, "cand.py"), os.path.join(lh, "run")
L.ps = lambda c, timeout=120: (0, "0" if "Win32_Process" in c else "Running")
seen = {"n": 0}


def listening():
    seen["n"] += 1
    return seen["n"] == 1


L.listening, L.servers = listening, (lambda: 0)
L.stop_server, L.start_server = (lambda: None), (lambda: False)
old_argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(lh, "rev.json")]
with contextlib.redirect_stdout(io.StringIO()):
    rc = L.main()
sys.argv = old_argv
R["R10_religar_falha_e_sai_zero"] = rc == 0
R["R10_vigilante_nao_e_aguardado"] = ".join(" not in lsrc.rsplit("finally:", 1)[-1].split("return rec.get", 1)[0].replace("os.path.join(", "")
R["sandbox"] = T
dump(os.path.join(HERE, "REPRODUCAO_REV1.json"), R)
print(json.dumps(R, indent=1))
