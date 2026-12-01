# -*- coding: utf-8 -*-
"""c1: tests of round R5 -- rehearsal stale figure, launcher identity and word, checker verdict types (byte backup of the rehearsal)."""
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


P = os.path.join(V, "ensaio_a_seco_v414.py")
old = rd(P)
t = old.decode("utf-8").replace("\r\n", "\n")
if "figura_velha_posta_de_lado" not in t:
    t = once(t, '''        for n in M._V414_SEAL_REQUIRED:
            if n not in ("um.py", "um_absoluto.json"):
                open(os.path.join(M.OUT, n), "wb").write(n.encode())
        if stale:
            old_t = M._V414_T0 - 3600
            os.utime(os.path.join(M.OUT, "fig_banda_beta.pdf"), (old_t, old_t))
        sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        pins = {n: (M.__file__ and sh(M.__file__)) if n == "um.py" else sh(os.path.join(M.OUT, n)) for n in M._V414_SEAL_REQUIRED}
''', '''        for n in M._V414_SEAL_REQUIRED:
            if n not in ("um.py", "um_absoluto.json") and not (stale and n == "fig_banda_beta.pdf"):
                open(os.path.join(M.OUT, n), "wb").write(n.encode())
        sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        here = lambda n: os.path.exists(os.path.join(M.OUT, n))
        pins = {n: sh(M.__file__) if n == "um.py" else sh(os.path.join(M.OUT, n)) if here(n) else "MISSING_THIS_RUN" for n in M._V414_SEAL_REQUIRED}
''')
    t = once(t, '''    open(os.path.join(d_, "um_absoluto_selo.json"), "wb").write(b"OLD")
''', '''    open(os.path.join(d_, "um_absoluto_selo.json"), "wb").write(b"OLD")
    open(os.path.join(d_, "fig_banda_beta.pdf"), "wb").write(b"FIGURA_VELHA")
''')
    t = once(t, '''    old_kept_aside = any(f.startswith("um_absoluto_selo.anterior_") for f in os.listdir(d_)) or label != "sem_selo_provisorio_nao_termina_zero"
''', '''    old_kept_aside = (any(f.startswith("um_absoluto_selo.anterior_") for f in os.listdir(d_))
                      and any(f.startswith("fig_banda_beta.anterior_") for f in os.listdir(d_)))   # figura_velha_posta_de_lado
''')
    compile(t, P, "exec")
    with open(f"{P}.bak_{STAMP}", "wb") as f:
        f.write(old)
    with open(P + ".tmp", "wb") as f:
        f.write(t.replace("\n", "\r\n" if b"\r\n" in old else "\n").encode("utf-8"))
    os.replace(P + ".tmp", P)
    print("ensaio: figura velha posta de lado e nao selada")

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


def lcase(fala=b"8: concordo com tudo", pid_after_check=None, back_path=EXE, rows=None):
    d = tempfile.mkdtemp(prefix="lanc5_", dir=HERE)
    run = os.path.join(d, "run")
    os.makedirs(os.path.join(run, "cache"))
    os.makedirs(os.path.join(d, "o_que_fica_claro_v414"))
    L = types.ModuleType("lanc5")
    L.__file__ = os.path.join(d, "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)
    sh = lambda b: hashlib.sha256(b).hexdigest()
    for name, b in (("c", b"x"), ("run/side", b"x"), ("fala.txt", fala), ("o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R6.md", b"pt"),
                    ("o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R6_en.md", b"en")):
        with open(os.path.join(d, *name.split("/")), "wb") as f:
            f.write(b)
    with open(os.path.join(d, "resp.md"), "w", encoding="utf-8") as f:
        f.write("RESPOSTA 10: %s\n" % sh(fala)[:16])
    json.dump({"sha256": sh(b"x")}, open(os.path.join(d, "CANDIDATO_v414.json"), "w"))
    json.dump({"pronto": True, "arquivos": [], "ao_lado": [{"rel": "side", "bytes": 1, "sha256": sh(b"x")}]},
              open(os.path.join(d, "MANIFESTO_DADO_DA_RODADA_v414.json"), "w"))
    json.dump({"aprovado": True, "candidato_sha256": sh(b"x"), "palavra_do_autor": {
        "pergunta": 10, "decisao": "concordo", "candidato_sha256": sh(b"x"), "pagina_sha256": [sh(b"pt"), sh(b"en")],
        "fala": os.path.join(d, "fala.txt"), "fala_sha256": sh(fala), "arquivo": os.path.join(d, "resp.md")}},
        open(os.path.join(d, "rev.json"), "w"))
    s = {"on": True, "after": False, "calls": 0}
    L.CAND, L.RUN = os.path.join(d, "c"), run
    L.ps = lambda c, timeout=120: (0, "0" if "Win32_Process" in c else "Running")
    L.listening = lambda: s["on"]
    L.servers = lambda: 1 if s["on"] else 0

    def owners():
        s["calls"] += 1
        if not s["on"]:
            return []
        if rows is not None:
            return rows
        if s["after"]:
            return [("200", "llama-server", back_path)]
        return [(pid_after_check if (pid_after_check and s["calls"] > 2) else "100", "llama-server", EXE)]

    L.owners = owners
    L.port_owners = lambda: ["llama-server"] if s["on"] else []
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


for name, got, want in (("caminho_bom", lcase(), 0), ("fala_discorda", lcase(fala="9: não concordo".encode()), 6),
                        ("dono_presente_sem_caminho", lcase(rows=[("100", "llama-server", "")]), 13),
                        ("pid_trocou_antes_da_parada", lcase(pid_after_check="777"), 15),
                        ("religou_outro_executavel", lcase(back_path=r"C:\z\llama-server.exe"), 18)):
    print("OK   " if got == want else "FALHA", "lancador", name, got)
L = types.ModuleType("probe5")
L.__file__ = os.path.join(HERE, "probe5.py")
exec(compile(SRC, "lancador", "exec"), L.__dict__)
o = L.owners()
print("leitura real (so leitura): donos", [(n, bool(p)) for _, n, p in (o or [])], "| saudavel:", L.healthy(), "| opcoes do TeX:", L.tex_options())

CK = rd(os.path.join(V, "conferir_pos_rodada_v414.py")).decode("utf-8").replace("\r\n", "\n")
a = CK.index("    def norm(k, v):")
b = CK.index('    check("all_verified igual ao da base')
head = "\n".join(ln for ln in CK.split("\n") if ln.startswith(("FREE = ", "PREFIX_ONLY = ", "LADDER_KEYS = ", "SCAN_KEYS = ", "PROGRAM_HASH_KEYS = ")))
body = "\n".join(ln[4:] for ln in CK[a:b].split("\n"))
for name, base_v, run_v in (("veredito_nulo_vira_numero", None, 123), ("veredito_texto_vira_numero", "123", 123)):
    ns = {"re": __import__("re"), "man": {"sha256": "a" * 64}, "S0": {"sha256": {"um.py": "b" * 64}},
          "core0": {"k": {"verdict": base_v, "all_verified": True}}, "core": {"k": {"verdict": run_v, "all_verified": True}}}
    exec(head + "\n" + body, ns)
    print("OK   " if ns["moved_v"] == ["k"] else "FALHA", "conferidor", name)
