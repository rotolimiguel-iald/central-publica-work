# -*- coding: utf-8 -*-
"""c1: launcher tests of round R12 (job object, guarded closing, run id; from R11) -- the marker only restores (Z14), the watch is terminal on failure (Z15), the effective
code is the last stdout line (Z16), conclusive queries (Z07), the frozen review manifest (Z09); plus every case kept from
earlier rounds. Every process call is a double, the watcher thread is real; one read-only probe of the real machine at the end."""
import contextlib
import hashlib
import io
import json
import re
import os
import subprocess
import sys
import tempfile
import threading
import time
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
SRC = open(os.path.join(V, "rodada_v414.py"), encoding="utf-8").read()
EXE = r"C:\x\llama-server.exe"
OTHER = r"C:\z\llama-server.exe"
REVS = {p["name"]: p["rev"] for p in json.load(open(r"C:\t\k414c\final\lake-manifest.json", encoding="utf-8"))["packages"]}
MANIFEST_SHA = hashlib.sha256(open(r"C:\t\k414c\final\lake-manifest.json", "rb").read()).hexdigest()
REAL_SLEEP = time.sleep
sh = lambda b: hashlib.sha256(b).hexdigest()
shf = lambda p: sh(open(p, "rb").read())


class Ev:
    """threading.Event double: each wait is one watcher cycle (10 ms), so the watch runs many cycles during a case."""
    def __init__(self):
        self.flag = False

    def set(self):
        self.flag = True

    def is_set(self):
        return self.flag

    def wait(self, t=None):
        if not self.flag:
            REAL_SLEEP(0.01)
        return self.flag


class Proc:
    """The run double: one line, then (block=True) it waits up to 3 s for a kill; killed -> code 1, else 0."""
    def __init__(self, block):
        self.pid, self.block, self.killed, self.ended, self.sent = 4242, block, threading.Event(), False, False
        self.stdin = types.SimpleNamespace(write=lambda b: None, close=lambda: None)
        self.stdout = types.SimpleNamespace(readline=self.readline)

    def readline(self):
        if not self.sent:
            self.sent = True
            return b"ok\n"
        if self.block:
            self.killed.wait(3)
        self.ended = True
        return b""

    def poll(self):
        return 1 if self.killed.is_set() else (0 if self.ended else None)

    def wait(self):
        while self.poll() is None:
            REAL_SLEEP(0.01)
        return self.poll()

    def kill(self):
        self.killed.set()


def lcase(fala=b"10: concordo", decisao="CONCORDA", packages=True, stop_read="same", pid_alive=False, pid_unreadable=False,
          back_path=EXE, task_fails=False, task_stuck=False, task_unreadable=False, manifest_ok=True, rev_manifest="ok",
          on_at_start=True, pre_rows="default", marker_path=None, watch="none", respawn_path=EXE, kill_fails=False,
          stall=False, script_timeout=False, win32_fails=False, task_unknown=False, job_create_fails=False, job_assign_fails=False,
          terminate_fails=False, terminate_raises=False, linger_after_end=False, restore_raises=False, raise_after_rc=False,
          record_fails=False, trailer_fails=False):
    d = tempfile.mkdtemp(prefix="lanc11_", dir=HERE)
    run = os.path.join(d, "run")
    os.makedirs(os.path.join(run, "cache"))
    os.makedirs(os.path.join(d, "o_que_fica_claro_v414"))
    L = types.ModuleType("lanc11")
    L.__file__ = os.path.join(d, "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)
    if packages:
        for n, rev in REVS.items():
            g = os.path.join(run, "tgl_kernel", ".lake", "packages", n, ".git")
            os.makedirs(g)
            open(os.path.join(g, "HEAD"), "w").write(rev if packages != "wrong" else "0" * 40)
        lib = os.path.join(run, "tgl_kernel", ".lake", "packages", "mathlib", ".lake", "build", "lib", "lean")
        os.makedirs(os.path.join(lib, "Mathlib"))
        open(os.path.join(lib, "Mathlib.olean"), "wb").write(b"x" * (70 * 1024))
        for i in range(1000 if packages != "few_oleans" else 10):
            open(os.path.join(lib, "Mathlib", "m%d.olean" % i), "wb").write(b"o")
    for name, b in (("c", b"x"), ("run/side", b"x"), ("fala.txt", fala), ("o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R10.md", b"pt"),
                    ("o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R10_en.md", b"en"), ("rodada_v414.py", SRC.encode("utf-8")),
                    ("conferir_pos_rodada_v414.py", b"# conferidor\n")):
        with open(os.path.join(d, *name.split("/")), "wb") as f:
            f.write(b)
    json.dump({"sha256": sh(b"x"), "lake_manifest_sha256": MANIFEST_SHA if manifest_ok else "0" * 64}, open(os.path.join(d, "CANDIDATO_v414.json"), "w"))
    json.dump({"pronto": True, "arquivos": [], "ao_lado": [{"rel": "side", "bytes": 1, "sha256": sh(b"x")}]},
              open(os.path.join(d, "MANIFESTO_DADO_DA_RODADA_v414.json"), "w"))
    json.dump({"pergunta": 10, "decisao": decisao, "candidato_sha256": sh(b"x"), "pagina_sha256": [sh(b"pt"), sh(b"en")],
               "fala": os.path.join(d, "fala.txt"), "fala_sha256": sh(fala)}, open(os.path.join(d, "recibo.json"), "w"))
    mrev = os.path.join(d, "MANIFESTO_REV.json")
    json.dump({"candidato_sha256": sh(b"x"), "arquivos": {n: shf(os.path.join(d, n)) for n in L.CHAIN}}, open(mrev, "w"))
    if rev_manifest == "chain_changed":
        open(os.path.join(d, "conferir_pos_rodada_v414.py"), "ab").write(b"# depois da revisao\n")
    rev = {"aprovado": True, "candidato_sha256": sh(b"x"), "manifesto_rev": mrev, "manifesto_rev_sha256": shf(mrev),
           "palavra_do_autor": {"recibo": os.path.join(d, "recibo.json"), "recibo_sha256": shf(os.path.join(d, "recibo.json"))}}
    if rev_manifest == "absent":
        rev.pop("manifesto_rev")
    json.dump(rev, open(os.path.join(d, "rev.json"), "w"))
    if marker_path:
        json.dump({"restaurar": True, "executavel": marker_path}, open(L.MARK, "w"))
    s = {"on": on_at_start, "phase": "pre", "script": 0, "taskkill": 0, "task_stopped": False, "respawn_stopped": False, "proc": None}
    pre = ([("100", "llama-server", EXE)] if on_at_start else []) if pre_rows == "default" else pre_rows

    def owners():
        ph = s["phase"]
        if ph == "pre":
            return pre
        if ph == "stop":
            s["phase"] = "after"
            return {"same": [("100", "llama-server", EXE)], "other_pid": [("777", "llama-server", EXE)], "none": None, "free": []}[stop_read]
        if ph == "after":
            return [] if not pid_alive else [("100", "llama-server", EXE)]
        if ph == "run":
            return [] if s["respawn_stopped"] else [("300", "llama-server", respawn_path)]
        return [("200", "llama-server", back_path)]

    def listening():
        ph = s["phase"]
        if ph == "run":
            if watch == "inconclusive":
                return None
            if watch == "exception":
                raise RuntimeError("simulado")
            if watch == "came_back":
                return not s["respawn_stopped"]
            return False
        return s["on"] and ph in ("pre", "start")

    def ps(c, timeout=120):
        if "Stop-ScheduledTask" in c:
            if task_fails:
                return 1, ""
            if s["phase"] != "run":
                s["phase"] = "stop"
            s["task_stopped"] = True
            return 0, ""
        if "Get-ScheduledTask" in c:
            if s["task_stopped"]:
                if task_unreadable:
                    return 1, "ERRO"
                if task_unknown:
                    return 0, "#Unknown"
                return 0, "#Running" if task_stuck else "#Ready"
            return 0, "#Running" if on_at_start else "#Ready"
        if "$_.Id -eq" in c:
            if pid_unreadable:
                return 1, "ERRO"
            return 0, "#1" if (pid_alive and s["phase"] != "run") else "#0"
        if "Start-ScheduledTask" in c:
            s["phase"] = "start"
            return 0, ""
        if "Win32_Process" in c:
            return (1, "ERRO") if win32_fails else (0, "#0")
        return 1, "ERRO"

    def run_(cmd, **k):
        if isinstance(cmd, list) and any(str(x).endswith("stop_iald_llama.ps1") for x in cmd):
            s["script"] += 1
            if script_timeout:
                raise subprocess.TimeoutExpired(cmd, 180)
            if s["phase"] == "run":
                s["respawn_stopped"] = True
            elif not pid_alive:
                s["on"] = False
        return types.SimpleNamespace(returncode=0, stdout=b"30000\n")

    def popen(*a, **k):
        s["phase"] = "run"
        s["proc"] = Proc(block=watch != "none" or stall)
        return s["proc"]

    L.owners, L.ps, L.healthy, L.listening = owners, ps, (lambda: True), listening
    L.servers = lambda: 1 if (s["on"] and s["phase"] in ("pre", "start")) else 0
    L.CAND, L.RUN = os.path.join(d, "c"), run
    L.tex_works, L.article_compiles = (lambda: True), (lambda: True)
    L.subprocess = types.SimpleNamespace(PIPE=None, STDOUT=None, Popen=popen, run=run_, TimeoutExpired=subprocess.TimeoutExpired)
    L.shutil = types.SimpleNamespace(which=lambda x: x, copyfile=__import__("shutil").copyfile)
    L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time)
    L.threading = types.SimpleNamespace(Event=Ev, Thread=threading.Thread)
    s["linger"] = False

    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0
        if s["linger"]:
            return 1
        return 0 if pr.poll() is not None else 1

    def j_terminate(job):
        if terminate_raises:
            raise OSError("simulado")
        if terminate_fails:
            s["linger"] = True
            return False
        s["linger"] = False
        if s["proc"] is not None and s["proc"].poll() is None:
            s["proc"].killed.set()
        return True

    def wait_then_linger():
        r = Proc.wait(s["proc"])
        if linger_after_end and not s.get("lingered"):
            s["lingered"], s["linger"] = True, True
        return r

    def popen2(*a, **k):
        p = popen(*a, **k)
        p.wait = wait_then_linger
        return p

    L.subprocess.Popen = popen2
    L.job_create = lambda: None if job_create_fails else "JOB"
    L.job_assign = lambda job, proc: not job_assign_fails
    L.job_active, L.job_terminate, L.job_close = j_active, j_terminate, (lambda job: True)
    if restore_raises:
        def boom():
            raise OSError("simulado")
        L.start_server = boom
    if raise_after_rc:
        real_log = L.log

        def log2(msg):
            if msg.startswith("run ended"):
                raise RuntimeError("simulado depois do rc")
            real_log(msg)
        L.log = log2
    sp_ = os.path.join(run, "rodada_v414_stdout.txt")
    if record_fails or trailer_fails:
        real_w = L.write_json_atomic

        def w2(p, obj):
            if record_fails:
                raise OSError("simulado")
            if trailer_fails and os.path.exists(sp_):
                os.chmod(sp_, 0o444)
            real_w(p, obj)
        L.write_json_atomic = w2
    if stall:
        L.STALL_S = -1
    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = L.main()
    except SystemExit as e:
        rc = e.code
    finally:
        sys.argv = argv
    sp = os.path.join(run, "rodada_v414_stdout.txt")
    recs = sorted(n for n in os.listdir(d) if n.startswith("RODADA_v414_") and n.endswith(".json"))
    rr = json.load(open(os.path.join(d, recs[-1]), encoding="utf-8")) if recs else {}
    rcf = rr.get("rc_final_do_lancador") if recs else None
    tail, bound = None, None
    if os.path.exists(sp):
        os.chmod(sp, 0o666)
        b = open(sp, "rb").read()
        lines = b.decode("utf-8").rstrip("\n").splitlines()
        tail = [re.sub(r" RODADA_ID=[0-9a-f]{32}$", "", x) for x in lines[-2:]]
        m = re.search(r"LANCADOR_RC=\d+ RODADA_ID=([0-9a-f]{32})\n$", b.decode("utf-8"))
        if m:
            body = b[:b.rstrip(b"\n").rfind(b"\n") + 1]
            bound = (rr.get("rodada_id") == m.group(1) and recs[-1] == "RODADA_v414_%s.json" % m.group(1)
                     and rr.get("stdout_sha256_sem_linha_do_lancador") == sh(body))
    return rc, s["script"], tail, rcf, bound


OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]
CASES = [
    ("caminho_bom", dict(), (0, 1, OK0, 0, True)),
    ("pid_trocou_na_observacao_da_parada", dict(stop_read="other_pid"), (15, 0, None, 15, None)),
    ("leitura_inconclusiva_na_parada", dict(stop_read="none"), (15, 0, None, 15, None)),
    ("porta_ja_livre_dispensa_o_script", dict(stop_read="free"), (0, 0, OK0, 0, True)),
    ("pid_sobrevive_a_parada", dict(pid_alive=True), (15, 1, None, 15, None)),
    ("pid_ilegivel_depois_do_script_nao_conta_como_saiu", dict(pid_unreadable=True), (15, 1, None, 15, None)),
    ("script_de_parada_excede_o_prazo", dict(script_timeout=True), (15, 1, None, 15, None)),
    ("religou_outro_executavel", dict(back_path=OTHER), (18, 1, ["RITO_RC=0", "LANCADOR_RC=18"], 18, True)),
    ("fala_discorda", dict(fala="10: não concordo".encode()), (6, 0, None, None, None)),
    ("concorda_com_o_titulo_rejeita_a_pagina", dict(fala="10: concordo com o título, rejeito esta página".encode()), (6, 0, None, None, None)),
    ("forma_com_tabulacao", dict(fala=b" \t10: concordo\t\n"), (6, 0, None, None, None)),
    ("forma_exata_com_quebra_de_linha", dict(fala=b"10: concordo\r\n"), (0, 1, OK0, 0, True)),
    ("recibo_diz_discorda", dict(decisao="DISCORDA"), (6, 0, None, None, None)),
    ("pacotes_ausentes", dict(packages=False), (7, 0, None, None, None)),
    ("pacotes_em_outra_revisao", dict(packages="wrong"), (7, 0, None, None, None)),
    ("mathlib_incompleta", dict(packages="few_oleans"), (7, 0, None, None, None)),
    ("manifesto_lean_trocado", dict(manifest_ok=False), (7, 0, None, None, None)),
    ("consulta_de_outra_rodada_falha_nao_e_zero", dict(win32_fails=True), (10, 0, None, None, None)),
    ("tarefa_nao_para", dict(task_fails=True), (15, 0, None, 15, None)),
    ("tarefa_segue_running", dict(task_stuck=True), (15, 0, None, 15, None)),
    ("estado_da_tarefa_ilegivel", dict(task_unreadable=True), (15, 0, None, 15, None)),
    ("Z09_manifesto_da_revisao_ausente", dict(rev_manifest="absent"), (6, 0, None, None, None)),
    ("Z09_cadeia_mudou_depois_da_revisao", dict(rev_manifest="chain_changed"), (6, 0, None, None, None)),
    ("Z14_marcador_nao_autoriza_parada_na_vigilancia", dict(on_at_start=False, marker_path=EXE, watch="came_back"),
     (19, 0, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z14_servidor_ligado_sem_identidade_observada", dict(pre_rows=[], marker_path=EXE), (14, 0, None, None, None)),
    ("Z14_marcador_so_religa", dict(on_at_start=False, marker_path=EXE), (0, 0, OK0, 0, True)),
    ("vigilancia_religou_mesmo_executavel", dict(watch="came_back"), (0, 2, OK0, 0, True)),
    ("vigilancia_religou_outro_executavel", dict(watch="came_back", respawn_path=OTHER), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z15_vigilancia_leitura_inconclusiva", dict(watch="inconclusive"), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z15_vigilancia_excecao", dict(watch="exception"), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z15_estagnacao_encerra_com_codigo_do_filho", dict(stall=True), (1, 1, ["RITO_RC=1", "LANCADOR_RC=1"], 1, True)),
    ("Z17_estagnacao_com_terminate_falho_e_terminal", dict(stall=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_terminate_falho_na_vigilancia", dict(watch="inconclusive", terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_excecao_no_terminate", dict(watch="came_back", respawn_path=OTHER, terminate_raises=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_neto_sobra_depois_do_programa_e_e_encerrado", dict(linger_after_end=True), (0, 1, OK0, 0, True)),
    ("Z17_neto_sobra_e_nao_se_confirma", dict(linger_after_end=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z18_restauracao_lanca_excecao", dict(restore_raises=True), (18, 1, ["RITO_RC=0", "LANCADOR_RC=18"], 18, True)),
    ("Z18_excecao_depois_do_rc_zero", dict(raise_after_rc=True), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z18_registro_nao_grava", dict(record_fails=True), (22, 1, ["RITO_RC=0", "LANCADOR_RC=22"], None, False)),
    ("Z18_linha_do_lancador_nao_grava", dict(trailer_fails=True), (22, 1, ["ok", "RITO_RC=0"], 22, None)),
    ("Z21_estado_unknown_da_tarefa_recusa", dict(task_unknown=True), (15, 0, None, 15, None)),
    ("job_nao_criado_recusa_antes_do_programa", dict(job_create_fails=True), (20, 1, None, 20, None)),
    ("programa_fora_do_job_e_encerrado_antes_do_um", dict(job_assign_fails=True), (20, 1, ["LANCADOR_RC=20"], 20, True)),
]
bad = 0
for name, kw, want in CASES:
    got = lcase(**kw)
    ok = got == want
    bad += not ok
    print("OK   " if ok else "FALHA", "lancador", name, got if ok else (got, "esperado", want))


def mod(name):
    L = types.ModuleType(name)
    L.__file__ = os.path.join(HERE, name + ".py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)
    return L


def unit(name, ok, detail=""):
    global bad
    bad += not ok
    print("OK   " if ok else "FALHA", "lancador", name, detail)


# Z14 directly: neither a marker path nor an identity without its PID authorizes a stop
L = mod("z14a")
called = []
L.ps = lambda c, timeout=120: called.append(c) or (0, "#Ready")
L.owners = lambda: [("300", "llama-server", EXE)]
L.subprocess = types.SimpleNamespace(run=lambda *a, **k: called.append(a) or types.SimpleNamespace(returncode=0), TimeoutExpired=subprocess.TimeoutExpired)
L.RESTORE["path"] = EXE
with contextlib.redirect_stdout(io.StringIO()):
    r = L.stop_server(require_pid=False)
unit("Z14_caminho_do_marcador_nao_para", r is False and not called, (r, len(called)))
L = mod("z14b")
called = []
L.ps, L.owners = (lambda c, timeout=120: called.append(c) or (0, "#Ready")), (lambda: [("100", "llama-server", EXE)])
L.subprocess = types.SimpleNamespace(run=lambda *a, **k: called.append(a) or types.SimpleNamespace(returncode=0), TimeoutExpired=subprocess.TimeoutExpired)
L.EXPECTED["path"] = EXE
with contextlib.redirect_stdout(io.StringIO()):
    r = L.stop_server(require_pid=True)
unit("Z14_parada_inicial_sem_pid_observado", r is False and not called, (r, len(called)))
# Z21 and Z20 directly
L = mod("z21")
L.ps = lambda c, timeout=120: (0, "#Unknown")
unit("Z21_task_state_unknown_e_None", L.task_state() is None, L.task_state())
SRC_MAIN = SRC[SRC.index("def main():"):]
unit("Z20_main_sem_json_load_de_arquivo_aberto", "json.load(open(" not in SRC_MAIN, SRC_MAIN.count("json.load(open("))
unit("Z17_sem_taskkill_no_lancador", "taskkill" not in SRC.replace("no taskkill", ""), SRC.count("taskkill"))
# Z07: every query reads a failure as None, and an empty answer is not a failure
L = mod("z07")
for out, want in (((1, "ERRO"), None), ((0, ""), None), ((0, "#0"), False), ((0, "#2"), True)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_listening %r" % (out,), L.listening() is want, L.listening())
for out, want in (((1, "ERRO"), None), ((0, "#0"), 0), ((0, "#1"), 1), ((0, "1"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_servers %r" % (out,), L.servers() == want if want is not None else L.servers() is None, L.servers())
for out, want in (((1, "ERRO"), None), ((0, "#0"), False), ((0, "#1"), True), ((0, "saiu"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_pid_alive %r" % (out,), L.pid_alive(5) is want, L.pid_alive(5))
for out, want in (((1, "ERRO"), None), ((0, "#Ready"), "Ready"), ((0, "#ABSENT"), "ABSENT"), ((0, "Running"), None), ((0, "#Unknown"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_task_state %r" % (out,), L.task_state() == want, L.task_state())
for out, want in (((1, "ERRO"), None), ((0, "#"), []), ((0, ""), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_owners %r" % (out,), L.owners() == want, L.owners())
# the read-only probe of the real machine
L = mod("probe11")
o = L.owners()
print("leitura real (so leitura): dono valido =", L.native_identity(o), "| porta ouvindo:", L.listening(), "| processos nativos:", L.servers(),
      "| tarefa:", L.task_state(), "| saudavel:", L.healthy(), "| opcoes do TeX:", L.tex_options())
print("falhas:", bad)
