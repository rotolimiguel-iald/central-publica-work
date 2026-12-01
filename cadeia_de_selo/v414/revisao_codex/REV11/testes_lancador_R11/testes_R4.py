# -*- coding: utf-8 -*-
"""c1: rehearsal block R4 (all contract artifacts, stale artifact) and the launcher/checker tests on the new receipt (byte backups)."""
import contextlib
import datetime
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
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def once(t, a, b):
    assert t.count(a) == 1, (a[:90], t.count(a))
    return t.replace(a, b)


# ---------------- rehearsal: the double writes every artifact of the contract
P = os.path.join(V, "ensaio_a_seco_v414.py")
old = rd(P)
t = old.decode("utf-8").replace("\r\n", "\n")
if "artefato_antigo_nao_sela" not in t:
    t = once(t, '''def fake_main(missing=False, write=True):
    def main():
        if not write:
            return
        doc = os.path.join(M.OUT, "um_absoluto.json")
        _put(doc, {"core": _core, "result_hash_before_external_comparison": _rh, "verdict": {"result_hash": _rh}})
        open(os.path.join(M.OUT, "um_absoluto_pt.pdf"), "wb").write(b"%PDF")
        sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        pins = {"um.py": sh(M.__file__), "um_absoluto.json": sh(doc),
                "um_absoluto_pt.pdf": "MISSING_THIS_RUN" if missing else sh(os.path.join(M.OUT, "um_absoluto_pt.pdf"))}
''', '''def fake_main(missing=False, write=True, stale=False):
    def main():
        if not write:
            return
        doc = os.path.join(M.OUT, "um_absoluto.json")
        _put(doc, {"core": _core, "result_hash_before_external_comparison": _rh, "verdict": {"result_hash": _rh}})
        for n in M._V414_SEAL_REQUIRED:
            if n not in ("um.py", "um_absoluto.json"):
                open(os.path.join(M.OUT, n), "wb").write(n.encode())
        if stale:
            old_t = M._V414_T0 - 3600
            os.utime(os.path.join(M.OUT, "fig_banda_beta.pdf"), (old_t, old_t))
        sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        pins = {n: (M.__file__ and sh(M.__file__)) if n == "um.py" else sh(os.path.join(M.OUT, n)) for n in M._V414_SEAL_REQUIRED}
        if missing:
            pins["um_absoluto_pt.pdf"] = "MISSING_THIS_RUN"
''')
    t = once(t, '''        ("artefato_ausente_nao_sela", "FAIL_CLOSED_SELFTEST_PASSED", {"missing": True}, 5, False),
''', '''        ("artefato_ausente_nao_sela", "FAIL_CLOSED_SELFTEST_PASSED", {"missing": True}, 5, False),
        ("artefato_antigo_nao_sela", "FAIL_CLOSED_SELFTEST_PASSED", {"stale": True}, 5, False),
''')
    t = once(t, '''    M.OUT, M.main, M.selftest_fail_closed = d_, fake_main(**kw), (lambda st=st: st)
    if kw.get("write") is False:
        M._v414_clear_provisional()      # what main() does first; the double does nothing else
''', '''    M.OUT, M.main, M.selftest_fail_closed = d_, fake_main(**kw), (lambda st=st: st)
    M._v414_clear_provisional()      # what main() does first, right after the One
''')
    compile(t, P, "exec")
    with open(f"{P}.bak_{STAMP}", "wb") as f:
        f.write(old)
    with open(P + ".tmp", "wb") as f:
        f.write(t.replace("\n", "\r\n" if b"\r\n" in old else "\n").encode("utf-8"))
    os.replace(P + ".tmp", P)
    print("ensaio: artefatos do contrato e artefato antigo")

# ---------------- launcher tests
SRC = rd(os.path.join(V, "rodada_v414.py")).decode("utf-8")
EXE = r"C:\x\llama-server.exe"


class Proc:
    pid = -1
    stdin = types.SimpleNamespace(write=lambda b: None, close=lambda: None)

    def __init__(self):
        self.stdout = io.BytesIO(b"ok\n")

    def wait(self):
        return 0

    def poll(self):
        return 0


def lcase(word_ok=True, back=(EXE,), page_moved=False):
    d = tempfile.mkdtemp(prefix="lanc4_", dir=HERE)
    run = os.path.join(d, "run")
    os.makedirs(os.path.join(run, "cache"))
    os.makedirs(os.path.join(d, "o_que_fica_claro_v414"))
    L = types.ModuleType("lanc4")
    L.__file__ = os.path.join(d, "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)
    sh = lambda b: hashlib.sha256(b).hexdigest()
    for name, b in (("c", b"x"), ("run/side", b"x"), ("fala.txt", b"concordo"), ("o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R5.md", b"pt"),
                    ("o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R5_en.md", b"en")):
        with open(os.path.join(d, *name.split("/")), "wb") as f:
            f.write(b)
    f16 = sh(b"concordo")[:16]
    with open(os.path.join(d, "resp.md"), "w", encoding="utf-8") as f:
        f.write("RESPOSTA 10: %s\n" % f16 if word_ok else "RESPOSTA 10:\n")
    json.dump({"sha256": sh(b"x")}, open(os.path.join(d, "CANDIDATO_v414.json"), "w"))
    json.dump({"pronto": True, "arquivos": [], "ao_lado": [{"rel": "side", "bytes": 1, "sha256": sh(b"x")}]},
              open(os.path.join(d, "MANIFESTO_DADO_DA_RODADA_v414.json"), "w"))
    json.dump({"aprovado": True, "candidato_sha256": sh(b"x"), "palavra_do_autor": {
        "pergunta": 10, "decisao": "concordo", "candidato_sha256": sh(b"x"), "pagina_sha256": [sh(b"pt"), sh(b"en" if not page_moved else b"zz")],
        "fala": os.path.join(d, "fala.txt"), "fala_sha256": sh(b"concordo"), "arquivo": os.path.join(d, "resp.md")}},
        open(os.path.join(d, "rev.json"), "w"))
    s = {"on": True, "after": False}
    L.CAND, L.RUN = os.path.join(d, "c"), run
    L.ps = lambda c, timeout=120: (0, "0" if "Win32_Process" in c else "Running")
    L.listening = lambda: s["on"]
    L.servers = lambda: 1 if s["on"] else 0
    L.port_owners = lambda: ["llama-server"] if s["on"] else []
    L.owner_paths = lambda: (list(back) if s["after"] else [EXE]) if s["on"] else []
    L.healthy = lambda: True

    def stop():
        if L.native_or_free():
            s["on"] = False

    def start():
        s["on"], s["after"] = True, True
        return L.port_owners() == [L.NATIVE] and L.owner_paths() == [L.EXPECTED.get("path")] and L.healthy()

    L.stop_server, L.start_server, L.tex_works, L.article_compiles = stop, start, (lambda: True), (lambda: True)
    L.subprocess = types.SimpleNamespace(PIPE=None, STDOUT=None, Popen=lambda *a, **k: Proc(),
                                         run=lambda *a, **k: types.SimpleNamespace(returncode=0, stdout=b"30000\n"))
    L.shutil = types.SimpleNamespace(which=lambda x: x, copyfile=shutil.copyfile)
    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = L.main()
    except SystemExit as e:
        rc = e.code
    finally:
        sys.argv = argv
    return rc


for name, got, want in (("caminho_bom", lcase(), 0), ("sem_resposta_10", lcase(word_ok=False), 6),
                        ("pagina_mudou_depois_da_palavra", lcase(page_moved=True), 6), ("religou_outro_executavel", lcase(back=(r"C:\z\llama-server.exe",)), 18)):
    print("OK   " if got == want else "FALHA", "lancador", name, got)

# ---------------- checker tests
CK = rd(os.path.join(V, "conferir_pos_rodada_v414.py")).decode("utf-8").replace("\r\n", "\n")
PF = "TGL_QUANTUM_PILLAR_V1__FIVE_JUMP_GKLS__"


def ck(core_run, core_base, verify_ok=True):
    w = tempfile.mkdtemp(prefix="conf4_", dir=HERE)
    run, nos = os.path.join(w, "run"), os.path.join(w, "nos")
    os.makedirs(run)
    os.makedirs(nos)
    sh = lambda b: hashlib.sha256(b).hexdigest()
    me = ("_V414_SEAL_OBJECTS = ('um_absoluto_selo.json', 'um_absoluto.json')\n_EMBEDDED_KERNEL_FILES = {}\nverificar = None\nUM_VERSION = 'v414'\n"
          "def _v414_verify_local(me, objs, folder, emb, ver, version, t0=None):\n"
          "    return [] if (%r and objs['um_absoluto.json'].endswith(b'}')) else ['X']\n" % verify_ok).encode()
    open(os.path.join(run, "um.py"), "wb").write(me)
    open(os.path.join(nos, "um.py"), "wb").write(b"base")
    open(os.path.join(run, "rodada_v414_stdout.txt"), "w").write("RITO_RC=0")
    json.dump({"sha256": sh(me), "hash_formal_previsto": "f", "escada": [18498, 18742], "entradas_do_hash": 0, "registros": [],
               "base_sha256": sh(b"base")}, open(os.path.join(w, "CANDIDATO_v414.json"), "w"))
    json.dump({"arquivos": [], "ao_lado": []}, open(os.path.join(w, "MANIFESTO_DADO_DA_RODADA_v414.json"), "w"))
    base_core = json.dumps({"core": core_base}).encode()
    open(os.path.join(nos, "um_absoluto.json"), "wb").write(base_core)
    json.dump({"um_version": "v413", "sha256": {"um.py": sh(b"base"), "um_absoluto.json": sh(base_core)}},
              open(os.path.join(nos, "um_absoluto_selo.json"), "w"))
    run_core = json.dumps({"core": core_run}).replace("@ME@", sh(me)[:16]).replace("@BASE@", sh(b"base")[:16])
    open(os.path.join(run, "um_absoluto.json"), "w").write(run_core)
    json.dump({"sha256": {"um.py": sh(me), "um_absoluto.json": "x"}, "external_inputs_v414": {"before": {"all_same": True, "rows": []}, "cache": []}},
              open(os.path.join(run, "um_absoluto_selo.json"), "w"))
    lines = CK.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("RUN = "):
            lines[i] = "RUN = %r" % run
        elif ln.startswith("NOS = "):
            lines[i] = "NOS = %r" % nos
    open(os.path.join(w, "chk.py"), "w", encoding="utf-8").write("\n".join(lines))
    subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(w, "chk.py")], capture_output=True, timeout=60)
    rep = [f for f in os.listdir(w) if f.startswith("CONFERENCIA")][0]
    return {c["checagem"]: c["ok"] for c in json.load(open(os.path.join(w, rep), encoding="utf-8"))["checagens"]}


est0 = "E__KERNEL_18498_OF_18498_FLAGS_44676_OF_44676_DECLARATIONS__SELF_HASH_c__"
base = {"quantum_pillar_v384": {"verdict": PF + "A", "all_verified": True}, "external_ladder": {}, "kernel_formalization": {},
        "estatuto_da_prova_v391": {"verdict": est0.replace("SELF_HASH_c", "SELF_HASH_@BASE@"), "all_verified": True}, "n": 3}
good = dict(base, quantum_pillar_v384={"verdict": PF + "A", "all_verified": True, "mode": "COMPUTE"},
            estatuto_da_prova_v391={"verdict": "E__KERNEL_18742_OF_18742_FLAGS_45015_OF_45015_DECLARATIONS__SELF_HASH_@ME@__", "all_verified": True})
# the base core is written as is: replace its placeholder with the base hash
sh = lambda b: hashlib.sha256(b).hexdigest()
base["estatuto_da_prova_v391"]["verdict"] = base["estatuto_da_prova_v391"]["verdict"].replace("@BASE@", sh(b"base")[:16])
V_OK = "nenhum veredito fora das diferencas congeladas"
AV = "all_verified igual ao da base, presenca e valor, nos dois sentidos"
r = ck(good, base)
print("OK   " if r[V_OK] and r["conferencia local dos tres objetos emitidos"] and r["conferencia local: adulteracao recusada"] else "FALHA",
      "conferidor caminho bom, estatuto normalizado, conferencia local")
r = ck(dict(good, quantum_pillar_v384={"verdict": PF + "A", "all_verified": 1, "mode": "COMPUTE"}), base)
print("OK   " if not r[AV] else "FALHA", "conferidor True para 1 recusado")
r = ck(dict(good, n=[3]), base)
print("OK   " if not r["nenhuma chave da base mudou de tipo"] else "FALHA", "conferidor inteiro para lista recusado")
r = ck(dict(good, external_ladder={"verdict": "novo"}), base)
print("OK   " if not r[AV] else "FALHA", "conferidor veredito novo num registro existente recusado")
r = ck(good, base, verify_ok=False)
print("OK   " if not r["conferencia local dos tres objetos emitidos"] else "FALHA", "conferidor objetos que nao conferem")
