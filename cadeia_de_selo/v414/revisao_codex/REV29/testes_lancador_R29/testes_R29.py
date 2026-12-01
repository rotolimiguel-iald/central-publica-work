# -*- coding: utf-8 -*-
"""c1: launcher tests of round R29 (the closing entered again after an error; the fixed exit code; the watch's account; the sweeps; from R28) -- the marker only restores (Z14), the watch is terminal on failure (Z15), the effective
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
SRCP = os.environ.get("TESTES_R29_SRC") or os.path.join(V, "rodada_v414.py")   # another file only for a counter-proof
SRC = open(SRCP, encoding="utf-8").read()
print("fonte testada:", SRCP, "sha256", hashlib.sha256(open(SRCP, "rb").read()).hexdigest())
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


class PipeDouble:
    """The program's pipe: a feeder thread runs the writer (the old readline double) into a buffer; peek never blocks."""

    def __init__(self, readline):
        self.readline, self.buf, self.closed_w, self.lock, self.started, self.fed = readline, b"", False, threading.Lock(), False, False

    def _feed(self):
        while True:
            b = self.readline()
            with self.lock:
                if not b:
                    self.closed_w = True
                    return
                self.buf += b
                self.fed = True

    def peek(self):
        if not self.started:
            self.started = True
            threading.Thread(target=self._feed, daemon=True).start()
        with self.lock:
            r = len(self.buf), (self.closed_w and not self.buf)
            if getattr(self, "z73", False) and self.fed and r == (0, False) and not getattr(self, "z73_done", False):
                self.z73_done = True
                self.buf, self.closed_w = b"x\n", True     # delivered and closed right after this probe
            return r

    def read(self, n):
        with self.lock:
            d, self.buf = self.buf[:n], self.buf[n:]
            return d


class Proc:
    """The run double: one line, then (block=True) it waits up to 3 s for a kill; killed -> code 1, else 0."""
    NO_NL = False

    def __init__(self, block, held=False):
        self.pid, self.block, self.killed, self.ended, self.sent, self.held = 4242, block, threading.Event(), False, False, held
        self.stdin = types.SimpleNamespace(write=lambda b: None, close=lambda: None)
        self.stdout = PipeDouble(self.readline)

    def readline(self):
        mode = getattr(self, "mode", None)
        if mode == "drain" and self.sent:
            self.drained = getattr(self, "drained", 0) + 1
            if self.drained <= 10:
                REAL_SLEEP(0.3)
                return b"linha\n"
            self.ended = True
            return b""
        if getattr(self, "race_eof", False) and self.sent:
            while self.stdout.buf:
                REAL_SLEEP(0.005)
            RACE["eof"], RACE["t"] = True, RACE["ceil"] + 10    # the end of the output is returned; the watch's clock is past the ceiling
            self.ended = True
            return b""
        if getattr(self, "eof_then_live", None) is not None and self.sent:
            REAL_SLEEP(self.eof_then_live[0])
            self.exit_at = time.monotonic() + self.eof_then_live[1]
            return b""                                   # the output ends; the program itself lives on
        if getattr(self, "z73_mode", False) and self.sent:
            threading.Event().wait(30)                   # writes nothing more (the pipe double delivers and closes)
            return b""
        if getattr(self, "flood", False) and self.sent:
            if self.killed.is_set():
                self.n_after = getattr(self, "n_after", 0) + 1
                if self.n_after <= 2000:
                    REAL_SLEEP(0.002)
                    return b"x" * 1999 + b"\n"
                self.ended = True
                return b""
            REAL_SLEEP(0.05)
            return b"linha\n"
        if getattr(self, "lines_after_end", False) and self.sent:
            if self.killed.is_set():
                self.n_after = getattr(self, "n_after", 0) + 1
                if self.n_after <= 25:
                    REAL_SLEEP(0.2)
                    return b"linha de fora\n"
                self.ended = True
                return b""
            REAL_SLEEP(0.05)
            return b"linha\n"
        if mode == "slowlog" and self.sent:
            self.drained = getattr(self, "drained", 0) + 1
            if self.drained == 1:
                return b"linha lenta\n"
            self.ended = True
            return b""
        if mode == "outside" and self.sent:
            REAL_SLEEP(3)
            self.ended = True
            return b""
        if getattr(self, "external", False) and self.sent:
            REAL_SLEEP(3)
            self.ended = True
            return b""
        if getattr(self, "release", None) is not None and self.sent:
            self.release.wait(10)
            self.ended = True
            return b""
        if not self.sent:
            self.sent = True
            return b"ok" if Proc.NO_NL else b"ok\n"
        if self.block:
            self.killed.wait(3)
        self.ended = True
        return b""

    def poll(self):
        if getattr(self, "eof_then_live", None) is not None and self.sent:
            ex_ = getattr(self, "exit_at", None)
            if self.killed.is_set() or (ex_ is not None and time.monotonic() >= ex_):
                self.ended = True
                return 1 if self.killed.is_set() else 0
            return None
        if self.held and self.sent:
            return 0          # the program itself already exited with 0; a holder keeps the output open
        return 1 if self.killed.is_set() else (0 if self.ended else None)

    CODE = 0

    def wait(self):
        while self.poll() is None:
            REAL_SLEEP(0.01)
        r = self.poll()
        return Proc.CODE if (r == 0 and not self.killed.is_set()) else r

    def kill(self):
        self.killed.set()


def lcase(fala=b"10: concordo", decisao="CONCORDA", packages=True, stop_read="same", pid_alive=False, pid_unreadable=False,
          back_path=EXE, task_fails=False, task_stuck=False, task_unreadable=False, manifest_ok=True, rev_manifest="ok",
          on_at_start=True, pre_rows="default", marker_path=None, watch="none", respawn_path=EXE, kill_fails=False,
          stall=False, script_timeout=False, win32_fails=False, task_unknown=False, job_create_fails=False, job_assign_fails=False,
          terminate_fails=False, terminate_raises=False, linger_after_end=False, restore_raises=False, raise_after_rc=False,
          record_fails=False, trailer_fails=False, held=False, grace_now=False, stdout_vanishes=False, lock_taken=False,
          marker_fails=False, page_frozen_wrong=False, parecer="ok", probe="ok", cmdline_null=False, listen_fail_once=False,
          terminate_fail_count=0, old_stdout=False, no_newline=False, slow_restop=False, count_none_once=False, nvsmi_rc=0,
          same_mtime=False, no_seal_pin=False, host_reads=0, stop_unconfirmed=False, prog_code=0, external_holder=False,
          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None, ceiling_s=None, homonym=False,
          lines_after_end=False, after_end_s=None, no_watch=False, rel_field=None, rel_fala=False, cand_tex="same",
          slow_release=False, race_eof=False, slow_listen=0, flood_after_end=False, held_bytes=None, pause_admission=0,
          eof_then_live=None, slow_inconclusive=0, slow_admission_log=0, z73=False, peek_none=False, kill_ignored=False,
          slow_exception=0, hold_log_lock=0, log_lock_s=None, stuck_log_open=0, log_flush_s=None,
          kbd_exception=False, log_failures=0, ctl_raises=False, watch_sleep_raises=False, read_fails=False,
          flush_raises=None, writer_cannot_start=False, final_log_interrupt=False, inject=None, via_exit=False,
          watch_wait_raises=None, ordem="none", watch_join_s=None):
    d = tempfile.mkdtemp(prefix="lanc11_", dir=HERE)
    run = os.path.join(d, "run")
    os.makedirs(os.path.join(run, "cache"))
    os.makedirs(os.path.join(d, "o_que_fica_claro_v414"))
    L = types.ModuleType("lanc11")
    L.__file__ = os.path.join(d, "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)
    L.DETACH = False                  # the detached relaunch is tested for real, not in the doubles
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
    json.dump({"sha256": sh(b"x"), "base_sha256": "b" * 64, "lake_manifest_sha256": MANIFEST_SHA if manifest_ok else "0" * 64},
              open(os.path.join(d, "CANDIDATO_v414.json"), "w"))
    json.dump({"pronto": True, "arquivos": [], "ao_lado": [{"rel": "side", "bytes": 1, "sha256": sh(b"x")}]},
              open(os.path.join(d, "MANIFESTO_DADO_DA_RODADA_v414.json"), "w"))
    json.dump({"pergunta": 10, "decisao": decisao, "candidato_sha256": sh(b"x"), "pagina_sha256": [sh(b"pt"), sh(b"en")],
               "fala": "fala.txt" if rel_fala else os.path.join(d, "fala.txt"), "fala_sha256": sh(fala)}, open(os.path.join(d, "recibo.json"), "w"))
    os.makedirs(os.path.join(d, "REVX"))
    mrev = os.path.join(d, "REVX", "MANIFESTO_REVX.json")
    pages = {"o_que_fica_claro_v414\\O_QUE_FICA_CLARO_v414_R10.md": sh(b"pt" if not page_frozen_wrong else b"outra"),
             "o_que_fica_claro_v414\\O_QUE_FICA_CLARO_v414_R10_en.md": sh(b"en")}
    json.dump(dict({"candidato_sha256": sh(b"x"), "arquivos": dict({n: shf(os.path.join(d, n)) for n in L.CHAIN}, **pages)},
                   **({} if no_seal_pin else {"selo_v413_sha256": "a" * 64})), open(mrev, "w"))
    if rev_manifest == "chain_changed":
        open(os.path.join(d, "conferir_pos_rodada_v414.py"), "ab").write(b"# depois da revisao\n")
    MV_ = getattr(L, "MANAGER_VERDICT", "VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR")
    par_p = os.path.join(d, {"wrong_name": "PARECER_CODEX_OUTRA.md", "gerencia": "REVISAO_DA_GERENCIA_REVX.md",
                             "terceiro_no_nome_da_gerencia": "REVISAO_DA_GERENCIA_REVX.md"}.get(parecer, "PARECER_CODEX_REVX.md"))
    first = {"ok": "VEREDITO: APROVADO", "ressalvas": "VEREDITO: APROVADO_COM_RESSALVAS", "reprovado": "VEREDITO: REPROVADO",
             "gerencia": MV_, "gerencia_no_nome_do_terceiro": MV_}.get(parecer, "VEREDITO: APROVADO")
    cand_line = "CANDIDATO: %s" % (sh(b"x") if parecer != "other_candidate" else "0" * 64)
    if parecer != "absent":
        open(par_p, "w", encoding="utf-8").write(first + "  \n" + cand_line + "\n\ntexto\n")
        mt = os.path.getmtime(mrev)
        os.utime(par_p, (mt if same_mtime else mt + 1, mt if same_mtime else mt + 1))
    rev = {"aprovado": True, "candidato_sha256": sh(b"x"), "manifesto_rev": mrev, "manifesto_rev_sha256": shf(mrev),
           "parecer": par_p, "parecer_sha256": shf(par_p) if os.path.exists(par_p) else None,
           "palavra_do_autor": {"recibo": os.path.join(d, "recibo.json"), "recibo_sha256": shf(os.path.join(d, "recibo.json"))}}
    if ordem != "none":                  # the author's order by bytes (a double of the pinned bytes), next to the request
        L.AUTHOR_ORDER_SHA256 = sh(b"ordem do autor (dublada no teste)")
        open(os.path.join(d, "ordem.txt"), "wb").write(b"outra fala" if ordem == "other" else b"ordem do autor (dublada no teste)")
        if ordem != "absent":
            rev["ordem_do_autor"] = "ordem.txt" if ordem == "relative" else os.path.join(d, "ordem.txt")
    if rev_manifest == "absent":
        rev.pop("manifesto_rev")
    if rel_field == "recibo":
        rev["palavra_do_autor"]["recibo"] = "recibo.json"
    elif rel_field:
        rev[rel_field] = os.path.basename(rev[rel_field])
    json.dump(rev, open(os.path.join(d, "rev.json"), "w"))
    if marker_path:
        json.dump({"restaurar": True, "executavel": marker_path}, open(L.MARK, "w"))
    s = {"on": on_at_start, "phase": "pre", "script": 0, "taskkill": 0, "task_stopped": False, "respawn_stopped": False, "proc": None}
    pre = ([("100", "llama-server", EXE)] if on_at_start else []) if pre_rows == "default" else pre_rows

    def owners(*a, **k):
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

    def listening(*a, **k):
        ph = s["phase"]
        if ph == "run":
            if watch == "inconclusive":
                if slow_inconclusive:
                    REAL_SLEEP(slow_inconclusive)
                return None
            if watch == "exception":
                if slow_exception:
                    REAL_SLEEP(slow_exception)
                if kbd_exception:
                    raise KeyboardInterrupt("simulado")
                raise RuntimeError("simulado")
            if watch == "came_back":
                if slow_listen:
                    REAL_SLEEP(slow_listen)
                s["came_back_true"] = s.get("came_back_true") or not s["respawn_stopped"]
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
            if pid_reused and s["phase"] == "after":
                return 0, "#lean*C:\\x\\lean.exe"     # the PID now belongs to another program: the server is gone
            return 0, ("#llama-server*" + EXE) if (pid_alive and s["phase"] != "run") else "#"
        if "Start-ScheduledTask" in c:
            s["phase"] = "start"
            s["events"].append("restart")
            return 0, ""
        if "Win32_Process" in c:
            return (1, "ERRO") if win32_fails else (0, "#0/1" if cmdline_null else "#0/0")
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
        if isinstance(cmd, list) and "-I" in cmd and any("shutil.which" in str(x) for x in cmd):
            got_ = {"same": (L.trusted_exe("pdflatex") or "")[:-4] + ".EXE", "none": "",     # shutil.which spells the extension as PATHEXT does
                    "other": os.path.join(L.RUN, "rel", "pdflatex.EXE")}[cand_tex]
            return types.SimpleNamespace(returncode=0, stdout=got_.encode())
        if isinstance(cmd, list) and cmd and os.path.basename(str(cmd[0])).lower() == "nvidia-smi.exe":
            return types.SimpleNamespace(returncode=nvsmi_rc, stdout=b"30000\n")
        return types.SimpleNamespace(returncode=0, stdout=b"30000\n")

    def popen(*a, **k):
        s["phase"] = "run"
        s["proc"] = Proc(block=watch != "none" or stall or held or external_holder, held=held or external_holder)
        return s["proc"]

    s["events"] = []

    def stop_script():
        if stop_raises:
            s["script"] += 1
            raise KeyboardInterrupt("simulado depois da liberacao")
        r = stop_script_rc()
        return (None, False) if stop_unconfirmed else ((None, True) if r is None else (r, True))

    def stop_script_rc():
        s["script"] += 1
        if slow_restop and s["phase"] == "run":
            s["events"].append("restop_started")
            s["proc"].release.set()       # the program ends while the restop is in progress
            REAL_SLEEP(2)
            s["events"].append("restop_ended")
        if script_timeout:
            return None
        if s["phase"] == "run":
            s["respawn_stopped"] = True
        elif not pid_alive:
            s["on"] = False
        return 0

    s["listen_failed"] = False

    def listening2(*a, **k):
        if listen_fail_once and s["phase"] == "run" and not s["listen_failed"]:
            s["listen_failed"] = True
            return None
        return listening()

    L.run_stop_script = stop_script
    L.run_in_job = lambda cmd, cwd, timeout: (0, True)
    L.inputs_probe = lambda: {"ok": (941, []), "differs": (941, ["casa:x"]), "none": None, "few": (0, [])}[probe]
    Proc.NO_NL = no_newline
    Proc.CODE = prog_code
    if old_stdout:
        open(os.path.join(run, "rodada_v414_stdout.txt"), "wb").write(b"antigo\n")
    L.owners, L.ps, L.healthy, L.listening = owners, ps, (lambda: True), listening2
    L.servers = lambda *a, **k: 1 if (s["on"] and s["phase"] in ("pre", "start")) else 0
    L.CAND, L.RUN = os.path.join(d, "c"), run
    L.tex_works, L.article_compiles = (lambda *a: True), (lambda *a: True)
    L.subprocess = types.SimpleNamespace(PIPE=None, STDOUT=None, Popen=popen, run=run_, TimeoutExpired=subprocess.TimeoutExpired)
    L.shutil = types.SimpleNamespace(which=lambda x: x, copyfile=__import__("shutil").copyfile)
    L.time = types.SimpleNamespace(sleep=lambda x: REAL_SLEEP(x) if x <= 0.1 else None, time=time.time, monotonic=time.monotonic)
    L.pipe_handle, L.pipe_peek, L.pipe_read = (lambda s_: s_), (lambda hp_: hp_.peek()), (lambda s_, n_: s_.read(n_))
    L.END_RETRY_S = 0
    L.threading = types.SimpleNamespace(Event=Ev, Thread=threading.Thread, Lock=threading.Lock)
    s["linger"] = False

    s["none_once"] = count_none_once
    s["host_reads"] = host_reads
    s["raise_once"] = raise_count_once

    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0
        if s["none_once"] and pr.poll() is not None:
            s["none_once"] = False
            return None
        if s["raise_once"] and pr.poll() is not None and not pr.held:
            s["raise_once"] = False
            raise RuntimeError("simulado antes do RITO_RC")
        if s["host_reads"] > 0 and pr.poll() is not None and not pr.held:
            s["host_reads"] -= 1
            return 1
        if s["linger"]:
            return 1
        if getattr(pr, "mode", None):
            return 0                     # nothing of the job is alive
        if pr.held:
            return 0 if pr.killed.is_set() else 1
        return 0 if pr.poll() is not None else 1

    s["term_fails_left"] = terminate_fail_count

    def j_terminate(job):
        if terminate_raises:
            raise OSError("simulado")
        if s["term_fails_left"] > 0:
            s["term_fails_left"] -= 1
            s["linger"] = True
            return False
        if terminate_fails:
            s["linger"] = True
            return False
        s["linger"] = False
        if s["proc"] is not None and (s["proc"].poll() is None or s["proc"].held):   # the job ends every process in it, holders included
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
        if slow_restop:
            p.release, p.block = threading.Event(), False
        if external_holder:
            p.external = True
        if mode:
            p.mode, p.held, p.block = mode, True, False
        if lines_after_end:
            p.lines_after_end, p.held, p.block = True, True, False
        if flood_after_end:
            p.flood, p.held, p.block = True, True, False
        if eof_then_live is not None:
            p.eof_then_live, p.block = eof_then_live, False
        if z73:
            p.z73_mode, p.held, p.block, p.mode = True, True, False, "z73"
            p.stdout.z73 = True
        if kill_ignored:
            p.kill = lambda: None
        if race_eof:
            p.race_eof, p.block = True, False
        if slow_release:                 # delivering the One takes 1.5 s
            p.stdin = types.SimpleNamespace(write=lambda b: REAL_SLEEP(1.5), close=lambda: None)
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

        def log2(msg, *a_, **k_):
            if msg.startswith("run ended"):
                raise RuntimeError("simulado depois do rc")
            real_log(msg, *a_, **k_)
        L.log = log2
    sp_ = os.path.join(run, "rodada_v414_stdout.txt")
    real_w = L.write_json_atomic

    def w2(p, obj):
        if marker_fails and p == L.MARK:
            raise OSError("simulado")
        if record_fails and os.path.basename(p).startswith("RODADA_v414_"):
            raise OSError("simulado")
        real_w(p, obj)
    L.write_json_atomic = w2
    if trailer_fails or stdout_vanishes:
        real_log2 = L.log

        def log3(msg, *a_, **k_):
            if msg.startswith("closing run") and os.path.exists(sp_):
                if trailer_fails:
                    os.chmod(sp_, 0o444)
                else:
                    os.remove(sp_)
            real_log2(msg, *a_, **k_)
        L.log = log3
    if grace_now:
        L.PARENT_GRACE_S = -1
        L.HELD_AFTER_END_S = -1
        L.HELD_OUTSIDE_QUIET_S = 1
    if ceiling_s is not None:
        L.CEILING_S = ceiling_s
    if homonym:
        open(os.path.join(run, "pdflatex.exe"), "wb").write(b"MZ")
    if after_end_s is not None:
        L.HELD_OUTSIDE_QUIET_S = after_end_s
    if held_bytes is not None:
        L.HELD_OUTSIDE_BYTES = held_bytes
    if peek_none:
        L.pipe_peek = lambda hp_: None
    if kill_ignored:                     # neither the job nor the program's own handle ends it
        L.job_terminate = lambda job_: False
    if slow_admission_log:               # the log of the admission takes long: the closing mark must not wait for it
        real_log_ = L.log
        def slow_log_(msg, *a_, **k_):
            if msg.startswith("the server came back"):
                REAL_SLEEP(slow_admission_log)
            real_log_(msg, *a_, **k_)
        L.log = slow_log_
    if pause_admission:                  # the watch's first clock reading after the server came back: inside the admission
        def admission_monotonic():
            if "(watch)" in threading.current_thread().name and s.get("came_back_true") and not s.get("paused"):
                s["paused"] = True
                REAL_SLEEP(pause_admission)
            return time.monotonic()
        L.time = types.SimpleNamespace(sleep=lambda x: REAL_SLEEP(x) if x <= 0.1 else None, time=time.time, monotonic=admission_monotonic)
    if race_eof:                         # the reader's first clock reading after the end: before the ceiling, then a 0.5 s pause
        RACE.update({"eof": False, "stamped": False, "t": 0.0, "ceil": 100.0})
        L.CEILING_S = RACE["ceil"]
        main_ = threading.main_thread()
        def fake_monotonic():
            if threading.current_thread() is main_ and RACE["eof"] and not RACE["stamped"]:
                RACE["stamped"] = True
                REAL_SLEEP(0.5)
                return RACE["ceil"] - 0.5
            return RACE["t"]
        L.time = types.SimpleNamespace(sleep=lambda x: REAL_SLEEP(x) if x <= 0.1 else None, time=time.time, monotonic=fake_monotonic)
    if no_watch:                         # the watch never runs a cycle: only the closing can see the ceiling
        class _EvIdle(Ev):
            def wait(self, t=None):
                while not self.flag:
                    REAL_SLEEP(0.01)
                return True
        L.threading.Event = _EvIdle
    if mode == "slowlog":              # writing the slow line to the run's stdout takes 3 s (the reader is not on the pipe)
        real_open = open
        class _SlowOut:
            def __init__(self, f):
                self.f = f
            def write(self, b):
                if b == b"linha lenta\n":
                    REAL_SLEEP(3)
                return self.f.write(b)
            def __getattr__(self, k):
                return getattr(self.f, k)
        def open2(p, *a, **k):
            f = real_open(p, *a, **k)
            return _SlowOut(f) if str(p).endswith("rodada_v414_stdout.txt") and (a[:1] == ("wb",) or k.get("mode") == "wb") else f
        L.open = open2
    if lock_taken:
        L.take_lock = lambda: False
    if stall:
        L.STALL_S = -1
    if log_lock_s is not None:
        L.LOG_LOCK_S = log_lock_s
    if watch_sleep_raises:               # an error of the watch outside its query: its 5 s pause between attempts raises
        base_time_ = L.time
        def sleep_w_(x_):
            if x_ == 5 and "(watch)" in threading.current_thread().name:
                raise RuntimeError("simulado: erro tardio da vigilancia fora da consulta")
            return base_time_.sleep(x_)
        L.time = types.SimpleNamespace(sleep=sleep_w_, time=base_time_.time, monotonic=base_time_.monotonic)
    if read_fails:                       # the bytes a poll showed cannot be read
        def read_fails_(s_, n_):
            raise OSError("simulado: leitura do pipe")
        L.pipe_read = read_fails_
    if flush_raises:                     # the wait for the log queue raises (in the closing, before the decision, and on the way out)
        def flush_raises_(*a_, **k_):
            raise (KeyboardInterrupt if flush_raises == "interrupt" else RuntimeError)("simulado: a espera da fila do log")
        L.log_flush = flush_raises_
    if final_log_interrupt:              # an interruption while queueing the last message, after the pair
        real_log_f_ = L.log
        def log_f_(msg, *a_, **k_):
            if msg.startswith("launcher exit code"):
                raise KeyboardInterrupt("simulado: interrupcao ao enfileirar a mensagem final")
            return real_log_f_(msg, *a_, **k_)
        L.log = log_f_
    if writer_cannot_start:              # the log's writer thread cannot start
        class _NoStart:
            def start(self):
                raise RuntimeError("can't start new thread (simulado)")
            def is_alive(self):
                return False
        thread0_ = L.threading.Thread
        L.threading = types.SimpleNamespace(Event=L.threading.Event, Lock=L.threading.Lock,
                                            Thread=lambda target=None, daemon=None, **k_: (_NoStart() if getattr(target, "__name__", "") == "_log_writer"
                                                                                         else thread0_(target=target, daemon=daemon, **k_)))
    if watch_join_s is not None:         # the sweeps: a watch that is not told of the closing shows in seconds, not in 15 min
        L.WATCH_JOIN_S = watch_join_s
    if watch_wait_raises:                # the watch's own 60 s wait raises: at once, or only after the output ended ("late")
        class _Unprintable(RuntimeError):
            def __repr__(self):
                raise RuntimeError("simulado: o erro nem se deixa escrever")
        class _EvRaises(Ev):
            def wait(self, t=None):
                if "(watch)" in threading.current_thread().name and not self.flag:
                    if watch_wait_raises == "late":
                        while not (s["proc"] is not None and s["proc"].stdout.closed_w):
                            REAL_SLEEP(0.01)
                        REAL_SLEEP(0.3)
                    if watch_wait_raises == "unprintable":
                        raise _Unprintable("simulado")
                    raise RuntimeError("simulado: a espera da vigilancia")
                return Ev.wait(self, t)
        L.threading.Event = _EvRaises
    if log_failures:                     # failures of the log already counted before the decision
        L.LOG_FAILED.extend("falha simulada %d" % k_ for k_ in range(log_failures))
    if ctl_raises:                       # the closing's acquisition of the server control (the one with a 1200 s bound) raises
        class _CtlLock:
            def __init__(self):
                self._l = threading.Lock()
            def acquire(self, blocking=True, timeout=-1):
                if timeout == 1200:
                    raise RuntimeError("simulado: o controle do servidor")
                return self._l.acquire(blocking, timeout)
            def release(self):
                return self._l.release()
            def __enter__(self):
                self._l.acquire()
                return self
            def __exit__(self, *a_):
                self._l.release()
        L.threading = types.SimpleNamespace(Event=L.threading.Event, Thread=L.threading.Thread, Lock=_CtlLock)
    if log_flush_s is not None:
        L.LOG_FLUSH_S = L.LOG_RELAUNCH_FLUSH_S = L.LOG_EXIT_FLUSH_S = log_flush_s
    if stuck_log_open:                   # the writer's open of the launcher's log file is held (a stuck disk)
        real_open_ = open
        stuck_ = {"done": False}
        def open_log_(p_, *a_, **k_):
            if str(p_) == str(L.LOG) and not stuck_["done"]:
                stuck_["done"] = True
                REAL_SLEEP(stuck_log_open)
            return real_open_(p_, *a_, **k_)
        L.open = open_log_
    if hold_log_lock:                    # another thread holds the log lock (a stuck write) from before the run
        held_ = threading.Event()
        def hold_():
            with L.LOG_LOCK:
                held_.set()
                REAL_SLEEP(hold_log_lock)
        threading.Thread(target=hold_, daemon=True).start()
        held_.wait(5)
    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
    INJ.update({"fired": None, "lines": []})
    tr_ = make_tracer(inject, L) if inject else None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            if tr_ and inject["thread"] == "watch":
                threading.settrace(tr_)
            if tr_ and inject["thread"] == "main":
                sys.settrace(tr_)
            try:
                rc = run_exit(L) if via_exit else L.main()
            finally:
                sys.settrace(None)
                threading.settrace(None)
    except SystemExit as e:
        rc = e.code
    except BaseException as e_main:     # an earlier launcher (counter-proof) could let an error out of main
        rc = "erro para fora de main: %r" % (e_main,)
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
    line_code = None
    if os.path.exists(sp):
        m_ = re.search(r"(?:^|\n)LANCADOR_RC=(\d+) RODADA_ID=[0-9a-f]{32}\n$", open(sp, "rb").read().decode("utf-8", "replace"))
        line_code = int(m_.group(1)) if m_ else None
    LAST.update({"d": d, "run": run, "rec": rr, "events": s["events"], "mark": os.path.exists(L.MARK), "started": s["proc"] is not None,
                 "line_code": line_code, "has_rec": bool(recs), "script": s["script"]})
    return rc, s["script"], tail, rcf, bound


INJ = {"fired": None, "lines": []}


def make_tracer(inject, L):
    """inject = {"mode": "record" | "fire", "thread": "main" | "watch", "target": (qualname, line)}. record: the launcher's lines
    in the order they first run; fire: ONE interruption raised right before the target line runs for the first time (Python then
    switches the tracing off by itself)."""
    seen_ = set()

    def local(frame, event, arg):
        if event == "line":
            key = (frame.f_code.co_qualname, frame.f_lineno)
            if inject["mode"] == "record":
                if key not in seen_:
                    seen_.add(key)
                    INJ["lines"].append(key)
            elif key == tuple(inject["target"]) and INJ["fired"] is None:
                fin_ = getattr(L, "_FINISH", None)
                fix_ = getattr(L, "_FIXED", None)
                INJ["fired"] = {"registered": (fin_[0] is not None) if fin_ is not None else os.path.exists(L.MARK),
                                "fixed": fix_["rc"] if fix_ is not None else None, "marker": os.path.exists(L.MARK)}
                raise (KeyboardInterrupt if inject["thread"] == "main" else RuntimeError)("varredura: antes da linha %d" % frame.f_lineno)
        return local

    def glob(frame, event, arg):
        co = frame.f_code
        if co.co_filename != "lancador":
            return None
        if inject["thread"] == "watch":
            return local if co.co_qualname.startswith("_main.<locals>.watch") else None
        return local if threading.current_thread() is threading.main_thread() else None
    return glob


def run_exit(L):
    """The module's last lines, with os._exit doubled: the first code it is called with is the process's exit code. An earlier
    launcher (counter-proof) has no process_exit: its own last lines are done here as they were written."""
    codes = []
    real_os = L.os

    class _Os:
        def __getattr__(self, k_):
            return getattr(real_os, k_)

        def _exit(self, c_):
            codes.append(c_)
    L.os = _Os()
    try:
        if hasattr(L, "process_exit"):
            try:
                L.process_exit()
            except BaseException:
                pass
            L.os._exit(L.exit_code())
        else:
            try:
                c0_ = L.main()
            except SystemExit as e_:
                c0_ = e_.code
            except BaseException:
                c0_ = 21
            try:
                L.exit_flush(L.LOG_EXIT_FLUSH_S)
            except BaseException:
                pass
            L.os._exit(c0_ if type(c0_) is int and 0 <= c0_ <= 255 else 21)
    finally:
        L.os = real_os
    return codes[0]


def src_line(text, nth=0):
    """The number of the nth source line whose stripped text is `text` (None when absent): targets named by what they say."""
    hits = [n_ + 1 for n_, x_ in enumerate(SRC.split("\n")) if x_.strip() == text]
    return hits[nth] if len(hits) > nth else None


def qual_at(line):
    """The qualified name of the function whose code holds that line (the innermost one)."""
    best = None
    def walk(co, depth):
        nonlocal best
        if any(l_ == line for _, _, l_ in co.co_lines()):
            if best is None or depth >= best[1]:
                best = (co.co_qualname, depth)
        for c_ in co.co_consts:
            if hasattr(c_, "co_lines"):
                walk(c_, depth + 1)
    walk(compile(SRC, "lancador", "exec"), 0)
    return best[0] if best else None


def pair_ok(c):
    """The pair says c: the last line of the run's stdout (when the program was created) and the record; only a nonzero code
    may be without its record."""
    if LAST["started"] and LAST["line_code"] != c:
        return False
    rcf_ = LAST["rec"].get("rc_final_do_lancador") if LAST["has_rec"] else None
    return rcf_ == c or (not LAST["has_rec"] and c != 0 and LAST["started"])


OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]
RACE = {}
LAST = {}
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
    ("Z15_estagnacao_e_falha_terminal", dict(stall=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z17_estagnacao_com_terminate_falho_e_terminal", dict(stall=True, terminate_fails=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z17_terminate_falho_na_vigilancia", dict(watch="inconclusive", terminate_fails=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z17_excecao_no_terminate", dict(watch="came_back", respawn_path=OTHER, terminate_raises=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_neto_sobra_depois_do_programa_e_falha_23", dict(linger_after_end=True), (23, 1, ["RITO_RC=0", "LANCADOR_RC=23"], 23, True)),
    ("Z17_neto_sobra_e_nao_se_confirma", dict(linger_after_end=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z18_restauracao_lanca_excecao", dict(restore_raises=True), (18, 1, ["RITO_RC=0", "LANCADOR_RC=18"], 18, True)),
    ("Z18_excecao_depois_do_rc_zero", dict(raise_after_rc=True), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z23_registro_nao_grava_ultima_linha_corrige_para_22", dict(record_fails=True), (22, 1, ["LANCADOR_RC=0", "LANCADOR_RC=22"], None, False)),
    ("Z23_linha_do_lancador_nao_grava", dict(trailer_fails=True), (22, 1, ["ok", "RITO_RC=0"], 22, None)),
    ("Z23_log_some_antes_do_fim", dict(stdout_vanishes=True), (22, 1, None, 22, None)),
    ("Z22_pai_sai_e_neto_segura_a_saida", dict(held=True, grace_now=True), (23, 1, ["RITO_RC=0", "LANCADOR_RC=23"], 23, True)),
    ("Z22_pai_sai_neto_segura_e_job_nao_encerra", dict(held=True, grace_now=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z24_pasta_da_rodada_travada_por_outro_lancador", dict(lock_taken=True), (24, 0, None, None, None)),
    ("Z25_marcador_nao_grava_nada_e_tocado", dict(marker_fails=True), (25, 0, None, None, None)),
    ("Z26_pagina_diferente_da_congelada_na_revisao", dict(page_frozen_wrong=True), (6, 0, None, None, None)),
    ("F13_parecer_ausente", dict(parecer="absent"), (6, 0, None, None, None)),
    ("F13_parecer_reprovado", dict(parecer="reprovado"), (6, 0, None, None, None)),
    ("F13_parecer_de_outro_candidato", dict(parecer="other_candidate"), (6, 0, None, None, None)),
    ("F13_parecer_de_outra_revisao", dict(parecer="wrong_name"), (6, 0, None, None, None)),
    ("F13_parecer_aprovado_com_ressalvas_aceito", dict(parecer="ressalvas"), (0, 1, OK0, 0, True)),
    ("F5_sonda_das_entradas_acusa_diferenca", dict(probe="differs"), (9, 0, None, None, None)),
    ("F5_sonda_das_entradas_ilegivel", dict(probe="none"), (9, 0, None, None, None)),
    ("F5_sonda_conta_menos_que_o_manifesto", dict(probe="few"), (9, 0, None, None, None)),
    ("F10_linha_de_comando_de_python_ilegivel", dict(cmdline_null=True), (10, 0, None, None, None)),
    ("F2_uma_leitura_falha_na_vigilancia_e_lida_de_novo", dict(listen_fail_once=True, watch="none"), (0, 1, OK0, 0, True)),
    ("F3_fim_confirmado_na_segunda_tentativa", dict(watch="inconclusive", terminate_fail_count=1), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("F3_fim_confirmado_so_no_ciclo_seguinte_da_vigilancia", dict(watch="inconclusive", terminate_fail_count=2), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("F8_saida_anterior_posta_de_lado", dict(old_stdout=True), (0, 1, OK0, 0, True)),
    ("F11_ultima_saida_sem_quebra_de_linha", dict(no_newline=True), (0, 1, OK0, 0, True)),
    ("Z27_fechamento_espera_a_vigilancia_antes_de_religar", dict(watch="came_back", slow_restop=True), (0, 2, OK0, 0, True)),
    ("Z29_excecao_na_vigilancia_tenta_de_novo_ate_confirmar", dict(watch="exception", terminate_fail_count=2), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z32_contagem_ilegivel_uma_vez_e_relida", dict(count_none_once=True), (0, 1, OK0, 0, True)),
    ("Z33_nvidia_smi_com_retorno_de_erro", dict(nvsmi_rc=1), (16, 1, None, 16, None)),
    ("Z31_parecer_com_a_mesma_hora_do_manifesto", dict(same_mtime=True), (6, 0, None, None, None)),
    ("Z34_manifesto_sem_o_selo_v413", dict(no_seal_pin=True), (6, 0, None, None, None)),
    ("F2b_hospedeiro_de_console_no_job_logo_depois_do_fim_nao_e_forcado", dict(host_reads=2), (0, 1, OK0, 0, True)),
    ("Z36_auxiliar_da_parada_sem_fim_confirmado_nao_religa", dict(stop_unconfirmed=True), (19, 1, None, 19, None)),
    ("F2_pid_reaproveitado_por_outro_programa_conta_como_saido", dict(pid_reused=True), (0, 1, OK0, 0, True)),
    ("Z43_script_de_parada_interrompido_fica_pendente_e_nao_religa", dict(stop_raises=True), (19, 1, None, 19, None)),
    ("Z68_linhas_que_chegam_com_o_job_vazio_vem_de_fora_19", dict(mode="drain", grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z68_linhas_de_fora_depois_do_fim_e_19_sem_esperar_o_teto", dict(lines_after_end=True, grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z68_jorro_de_fora_depois_do_fim_conta_bytes", dict(flood_after_end=True, grace_now=True, after_end_s=600, held_bytes=100000),
     (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z70_fim_publicado_antes_de_o_servidor_voltar_nao_admite_parada", dict(watch="came_back", slow_listen=1.0, eof_then_live=(0.2, 2.5)),
     (0, 1, OK0, 0, True)),
    ("Z71_falha_da_porta_depois_do_fim_da_saida_nao_conta", dict(watch="inconclusive", slow_inconclusive=1.0, eof_then_live=(0.3, 3.5)),
     (0, 1, OK0, 0, True)),
    ("Z72_log_lento_da_admissao_nao_segura_a_marca_do_fechamento", dict(watch="came_back", slow_listen=2.95, slow_admission_log=2.0),
     (0, 2, OK0, 0, True)),
    ("Z73_entrega_e_fecha_logo_depois_da_sonda_nao_e_saida_presa", dict(z73=True, grace_now=True, after_end_s=0.01), (0, 1, OK0, 0, True)),
    ("Z75_codigo_do_programa_nao_confirmado_fica_ausente", dict(peek_none=True, kill_ignored=True, watch="came_back", slow_listen=30),
     (19, 1, ["RITO_RC=AUSENTE", "LANCADOR_RC=19"], 19, True)),
    ("Z76_excecao_da_consulta_depois_do_fim_da_saida_nao_conta", dict(watch="exception", slow_exception=1.0, eof_then_live=(0.3, 3.5)),
     (0, 1, OK0, 0, True)),
    ("Z79_abertura_do_log_presa_nao_segura_o_controle_nem_o_fechamento", dict(stuck_log_open=20, log_flush_s=0.5),
     (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z90_onze_falhas_do_log_ficam_todas_no_registro", dict(log_failures=11), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z91_controle_do_servidor_que_lanca_e_19_e_nao_religa", dict(ctl_raises=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z92_erro_de_interrupcao_da_consulta_depois_do_fim_nao_conta", dict(watch="exception", slow_exception=1.0, kbd_exception=True,
                                                                         eof_then_live=(0.3, 3.5)), (0, 1, OK0, 0, True)),
    ("Z94_interrupcao_na_mensagem_final_depois_do_par_conserva_o_codigo", dict(final_log_interrupt=True), (0, 1, OK0, 0, True)),
    ("Z94_interrupcao_na_espera_da_fila_antes_da_decisao_ainda_grava_o_par", dict(flush_raises="interrupt"),
     (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("R28D_espera_da_fila_que_lanca_no_fechamento_ainda_grava_o_par", dict(flush_raises="runtime"), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("R28A_escritor_do_log_nao_nasce_e_a_rodada_fecha_com_21_e_o_par", dict(writer_cannot_start=True), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("R28B_erro_tardio_da_vigilancia_fora_da_consulta_nao_conta", dict(watch="inconclusive", slow_inconclusive=1.0, eof_then_live=(0.3, 3.5),
                                                                       watch_sleep_raises=True), (0, 1, OK0, 0, True)),
    ("R28C_leitura_do_pipe_falha_e_19_com_o_par", dict(read_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z99_erro_da_espera_da_vigilancia_e_contado_19_e_encerra", dict(watch="came_back", watch_wait_raises="now"),
     (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z99_erro_tardio_da_espera_da_vigilancia_nao_conta_e_fica_dito", dict(watch_wait_raises="late", eof_then_live=(0.2, 1.5)), (0, 1, OK0, 0, True)),
    ("Z99_vigilancia_que_morre_sem_prestar_contas_e_19", dict(watch="came_back", watch_wait_raises="unprintable"),
     (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("G_revisao_da_gerencia_com_a_ordem_do_autor_por_bytes_e_aceita", dict(parecer="gerencia", ordem="ok"), (0, 1, OK0, 0, True)),
    ("G_revisao_da_gerencia_sem_a_ordem_do_autor_recusa_6", dict(parecer="gerencia", ordem="absent"), (6, 0, None, None, None)),
    ("G_revisao_da_gerencia_com_outra_fala_recusa_6", dict(parecer="gerencia", ordem="other"), (6, 0, None, None, None)),
    ("G_ordem_do_autor_por_caminho_relativo_recusa_6", dict(parecer="gerencia", ordem="relative"), (6, 0, None, None, None)),
    ("G_veredito_da_gerencia_em_arquivo_com_nome_de_parecer_do_terceiro_recusa_6", dict(parecer="gerencia_no_nome_do_terceiro", ordem="ok"),
     (6, 0, None, None, None)),
    ("G_parecer_aprovado_em_arquivo_com_nome_de_revisao_da_gerencia_recusa_6", dict(parecer="terceiro_no_nome_da_gerencia", ordem="ok"),
     (6, 0, None, None, None)),
    ("G_parecer_reprovado_do_terceiro_com_a_ordem_do_autor_recusa_6", dict(parecer="reprovado", ordem="ok"), (6, 0, None, None, None)),
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento", dict(watch="came_back", slow_listen=2.95, pause_admission=1.0), (0, 2, OK0, 0, True)),
    ("Z50_saida_presa_fora_do_job_e_19_depois_do_intervalo_quieto", dict(mode="outside", grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z50b_leitor_gravando_o_log_nao_e_saida_presa", dict(mode="slowlog", grace_now=True), (0, 1, OK0, 0, True)),
    ("Z57_busca_do_programa_acha_outro_pdflatex_recusa_11", dict(cand_tex="other"), (11, 0, None, None, None)),
    ("Z57_busca_do_programa_nao_acha_pdflatex_recusa_11", dict(cand_tex="none"), (11, 0, None, None, None)),
    ("Z56a_teto_conferido_no_fechamento_sem_ciclo_da_vigilancia", dict(no_watch=True, ceiling_s=-1), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z56b_teto_depois_do_fim_confirmado_com_linhas_de_fora", dict(lines_after_end=True, grace_now=True, after_end_s=600, ceiling_s=1),
     (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z56c_controle_sem_teto_o_mesmo_caso_e_23", dict(lines_after_end=True, grace_now=True, after_end_s=600), (23, 1, ["RITO_RC=0", "LANCADOR_RC=23"], 23, True)),
    ("Z60_relogio_antes_da_liberacao_do_um", dict(no_watch=True, slow_release=True, ceiling_s=1), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z60_controle_sem_liberacao_lenta_nao_marca_o_teto", dict(no_watch=True, ceiling_s=1), (0, 1, OK0, 0, True)),
    ("Z61_teto_encerra_o_job_sem_nova_parada_do_servidor", dict(watch="came_back", ceiling_s=0), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z65_fim_lido_antes_do_teto_nao_cruza_a_decisao", dict(race_eof=True), (0, 1, OK0, 0, True)),
    ("Z66_consulta_da_porta_que_cruza_o_teto_nao_admite_parada", dict(watch="came_back", slow_listen=1.5, ceiling_s=1),
     (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z58_manifesto_relativo_no_pedido_recusa_6", dict(rel_field="manifesto_rev"), (6, 0, None, None, None)),
    ("Z58_parecer_relativo_no_pedido_recusa_6", dict(rel_field="parecer"), (6, 0, None, None, None)),
    ("Z58_recibo_relativo_no_pedido_recusa_6", dict(rel_field="recibo"), (6, 0, None, None, None)),
    ("Z58_fala_relativa_no_recibo_recusa_6", dict(rel_fala=True), (6, 0, None, None, None)),
    ("Z53_teto_vale_durante_a_drenagem", dict(mode="drain", grace_now=True, ceiling_s=1), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z37_codigo_do_windows_fora_da_faixa_vira_26", dict(prog_code=3221225477), (26, 1, ["RITO_RC=3221225477", "LANCADOR_RC=26"], 26, True)),
    ("Z38_saida_presa_por_fora_depois_do_fim_confirmado", dict(external_holder=True, grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z40_linha_parcial_fechada_antes_da_linha_do_lancador", dict(no_newline=True, raise_count_once=True), (21, 1, ["ok", "LANCADOR_RC=21"], 21, True)),
    ("Z21_estado_unknown_da_tarefa_recusa", dict(task_unknown=True), (15, 0, None, 15, None)),
    ("job_nao_criado_recusa_antes_do_programa", dict(job_create_fails=True), (20, 1, None, 20, None)),
    ("programa_fora_do_job_e_encerrado_antes_do_um", dict(job_assign_fails=True), (20, 1, ["LANCADOR_RC=20"], 20, True)),
]
bad = 0
FLEX_RITO = ("Z56a_", "Z60_relogio", "R28C_")    # the end asked by the ceiling may reach the program before or after it finished
for name, kw, want in CASES:
    t_case = time.monotonic()
    got = lcase(**kw)
    el_case = time.monotonic() - t_case
    if name.startswith(FLEX_RITO) and got[2]:
        got = got[:2] + ([("RITO_RC=0" if x_ == "RITO_RC=1" else x_) for x_ in got[2]],) + got[3:]
    ok = got == want
    extra = ""
    if ok and name == "F8_saida_anterior_posta_de_lado":
        aside = [f for f in os.listdir(LAST["run"]) if f.startswith("rodada_v414_stdout.txt.anterior_")]
        ok = len(aside) == 1 and open(os.path.join(LAST["run"], aside[0]), "rb").read() == b"antigo\n"
        extra = aside
    if ok and name == "F11_ultima_saida_sem_quebra_de_linha":
        b = open(os.path.join(LAST["run"], "rodada_v414_stdout.txt"), "rb").read()
        ok = b.startswith(b"ok\nRITO_RC=0\n")
        extra = b[:20]
    if ok and name.startswith("Z27_"):
        ev = LAST["events"]
        ok = "restop_ended" in ev and "restart" in ev and ev.index("restop_ended") < ev.index("restart")
        extra = ev
    if ok and name.startswith("Z29_"):
        extra = LAST["rec"].get("encerramentos_forcados")
        ok = len(extra) >= 2 and extra[0].get("confirmado") is False and extra[-1].get("confirmado") is True
    if ok and name.startswith("Z43_"):
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"], LAST["rec"].get("falha_terminal"))
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2]
    if ok and name.startswith("Z36_"):
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"])
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2]
    if ok and name.startswith("Z37_"):
        extra = LAST["rec"].get("rc")
        ok = extra == 3221225477
    if ok and name.startswith("F2b_"):
        extra = (LAST["rec"].get("encerramentos_forcados"), LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa"))
        ok = extra == ([], 0)
    if ok and name.startswith("Z32_"):
        extra = (LAST["rec"].get("encerramentos_forcados"), LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa"))
        ok = extra == ([], 0)
    if ok and name.startswith("F3_"):
        extra = LAST["rec"].get("encerramentos_forcados")
        ok = bool(extra) and extra[-1].get("confirmado") is True
    if ok and name.startswith("Z68_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "held outside its job" in str(extra)
    if ok and name.startswith("Z76_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = LAST["rec"].get("falha_terminal")
        ok = extra == [] and "raised RuntimeError" in lg and "port 8081 unreadable three times" not in lg
    if ok and name.startswith("Z79_"):
        extra = (round(el_case, 1), LAST["rec"].get("falha_interna"))
        ok = el_case < 15 and "log lines not written" in str(extra[1]) and "not written within" in str(extra[1])   # the detail kept (Z86)
    if ok and name == "Z17_neto_sobra_e_nao_se_confirma":
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"], LAST["rec"].get("arvore_confirmada_no_fechamento"))
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2] and extra[3] is False
    if ok and name.startswith("R28A_"):
        extra = LAST["rec"].get("falhas_do_log") or []
        ok = len(extra) >= 3 and all("could not be queued" in x_ for x_ in extra)
    if ok and name.startswith("R28B_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = extra == []
    if ok and name.startswith("R28C_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "output pipe could not be read" in str(extra)
    if ok and (name.startswith("R28D_") or name.startswith("Z94_interrupcao_na_espera")):
        extra = LAST["rec"].get("falha_interna")
        ok = "the wait for the log queue failed" in str(extra)
    if ok and name.startswith("Z94_interrupcao_na_mensagem_final"):
        extra = (LAST["rec"].get("rc_final_do_lancador"), LAST["rec"].get("falha_interna"))
        ok = extra == (0, [])
    if ok and name.startswith("G_revisao_da_gerencia_com_a_ordem"):
        extra = (LAST["rec"].get("revisao_por"), LAST["rec"].get("ordem_do_autor_sha256"))
        ok = str(extra[0]).startswith("gerencia, por ordem do autor") and extra[1] == sh(b"ordem do autor (dublada no teste)")
    if ok and name.startswith("Z99_erro_da_espera"):
        extra = (LAST["rec"].get("fim_da_vigilancia"), LAST["rec"].get("falha_terminal"))
        ok = extra[0] == "erro contado" and "watch failed" in str(extra[1])
    if ok and name.startswith("Z99_erro_tardio"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = (LAST["rec"].get("fim_da_vigilancia"), LAST["rec"].get("falha_terminal"), "not counted" in lg)
        ok = extra == ("erro tardio, nao contado", [], True)
    if ok and name.startswith("Z99_vigilancia_que_morre"):
        extra = (LAST["rec"].get("fim_da_vigilancia"), LAST["rec"].get("falha_terminal"))
        ok = "without an account of its end" in str(extra[1])
    if ok and name.startswith("Z90_"):
        extra = (len(LAST["rec"].get("falhas_do_log") or []), LAST["rec"].get("falha_interna"))
        ok = extra[0] >= 11 and "complete list in falhas_do_log" in str(extra[1])
    if ok and name.startswith("Z91_"):
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"], LAST["rec"].get("falha_terminal"))
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2] and "could not be acquired" in str(extra[3])
    if ok and name.startswith("Z92_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = extra == []
    if ok and name.startswith("Z69_"):
        extra = (LAST["rec"].get("ordem_sob_a_trava_curta") or [])
        ok = [x_[0] for x_ in extra] == ["parada admitida", "fechamento marcado"]
    if ok and name.startswith("Z70_"):
        extra = ((LAST["rec"].get("ordem_sob_a_trava_curta") or []), LAST["events"])   # the query began before the end; the admission came after it
        ok = [x_[0] for x_ in extra[0]] == ["parada nao admitida", "fechamento marcado"]
    if ok and name.startswith("Z71_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = LAST["rec"].get("falha_terminal")
        ok = extra == [] and "port 8081 unreadable" not in lg
    if ok and name.startswith("Z72_"):
        extra = (LAST["rec"].get("ordem_sob_a_trava_curta") or [])
        ok = [x_[0] for x_ in extra] == ["parada admitida", "fechamento marcado"] and len(extra) == 2 and extra[1][1] - extra[0][1] < 1.5
    if ok and name.startswith("Z75_"):
        extra = (LAST["rec"].get("rc"), LAST["rec"].get("falha_terminal"))
        ok = extra[0] is None and "its code is absent" in str(extra[1])
    if ok and name.startswith("Z65_"):
        extra = (LAST["rec"].get("falha_terminal"), RACE.get("stamped"))
        ok = "ceiling" not in str(extra[0]) and extra[1] is True
    if ok and name.startswith("Z66_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = (LAST["rec"].get("falha_terminal"), "stopping it again" in lg)
        ok = "ceiling was reached" in str(extra[0]) and extra[1] is False
    if ok and name.startswith("Z60_relogio") or ok and name.startswith("Z61_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "ceiling was reached" in str(extra) and "restart" in LAST["events"]
        if name.startswith("Z61_"):
            lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
            ok = ok and "stopping it again" not in lg
    if ok and name.startswith("Z56a_") or ok and name.startswith("Z56b_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "ceiling was reached" in str(extra)
    if ok and name.startswith("Z56c_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "ceiling" not in str(extra)
    if ok and name.startswith("Z58_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = [x for x in lg.splitlines() if "is not absolute" in x][-1:]
        ok = bool(extra)
    if ok and name == "caminho_bom":
        lg0 = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read().splitlines()[:1]
        extra = (lg0, LAST["rec"].get("fim_da_vigilancia"), LAST["rec"].get("restauracao"), LAST["rec"].get("fechamento_completo"),
                 LAST["rec"].get("revisao_por"), LAST["rec"].get("ordem_do_autor_sha256"))
        ok = (LAST["rec"].get("encerramentos_forcados") == [] and LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa") == 0
              and bool(lg0) and "launcher started: pid" in lg0[0]       # Z97
              and extra[1:] == ("normal", "feita", True, "terceiro", None))   # R29: the watch's account, the restoration, the whole closing, who reviewed
    bad += not ok
    print("OK   " if ok else "FALHA", "lancador", name, (got, extra) if ok else (got, "esperado", want, extra))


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
# Z26: the TeX probe takes only bytes the v413 seal pins
import tempfile as _tf
L = mod("z26")
dz = _tf.mkdtemp(prefix="z26_", dir=HERE)
json.dump({"um_version": "v413", "sha256": {"um.py": "b" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL.update({"sha256": shf(os.path.join(dz, "um_absoluto_selo.json")), "base": "b" * 64})
open(os.path.join(dz, "um_absoluto_pt.tex"), "wb").write(b"B")
L.TEX = os.path.join(dz, "um_absoluto_pt.tex")
unit("Z26_tex_diferente_do_pino_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None and L.tex_works("x") is False and L.article_compiles("x") is False)
open(os.path.join(dz, "um_absoluto_pt.tex"), "wb").write(b"A")
unit("Z26_tex_igual_ao_pino_aceito", L.pinned_bytes("um_absoluto_pt.tex") == b"A")
L.SEAL["sha256"] = "0" * 64
unit("Z34_selo_diferente_do_pinado_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None)
json.dump({"um_version": "v412", "sha256": {"um.py": "b" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL["sha256"] = shf(os.path.join(dz, "um_absoluto_selo.json"))
unit("Z34_selo_de_outra_versao_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None)
json.dump({"um_version": "v413", "sha256": {"um.py": "c" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL["sha256"] = shf(os.path.join(dz, "um_absoluto_selo.json"))
unit("Z34_selo_de_outra_base_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None)
json.dump({"um_version": "v413", "sha256": {"um.py": "b" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL["sha256"] = shf(os.path.join(dz, "um_absoluto_selo.json"))
unit("Z26_figura_nao_pinada_recusa_o_artigo", L.article_compiles("x") is False)
# Z24 for real: a helper process of this test holds the lock; this process is refused, then accepted after the helper ends
import subprocess as _sp
dl = _tf.mkdtemp(prefix="z24_", dir=HERE)
runp = os.path.join(dl, "rodada")
hp = os.path.join(dl, "segura_trava.py")
open(hp, "w", encoding="utf-8").write("import msvcrt, sys, time\nfh = open(sys.argv[1] + '.lancador_v414.lock', 'a+b')\nfh.seek(0)\n"
                                       "msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)\nprint('travado', flush=True)\ntime.sleep(60)\n")
hold = _sp.Popen([sys.executable, hp, runp], stdout=_sp.PIPE)
first = hold.stdout.readline()
L = mod("z24a")
L.RUN = runp
unit("Z24_segundo_lancador_recusado_enquanto_o_primeiro_segura", first.strip() == b"travado" and L.take_lock() is False)
hold.kill()
hold.wait()
L = mod("z24b")
L.RUN = runp
unit("Z24_trava_liberada_quando_o_primeiro_sai", L.take_lock() is True)
# Z41: the stop budget refuses before the house script when its time is short
L = mod("z41")
called = []
L.ps = lambda c, timeout=120: (0, "#Ready") if "Get-ScheduledTask" in c else (0, "")
L.owners = lambda *a, **k: [("100", "llama-server", EXE)]
L.run_stop_script = lambda: called.append(1) or (0, True)
L.EXPECTED.update({"path": EXE, "pid": "100"})
with contextlib.redirect_stdout(io.StringIO()):
    r = L.stop_server(require_pid=True, budget=100)
unit("Z41_orcamento_curto_recusa_antes_do_script", r is False and not called, (r, len(called)))
with contextlib.redirect_stdout(io.StringIO()):
    r = L.stop_server(require_pid=True, budget=900)
unit("Z41_orcamento_suficiente_roda_o_script", len(called) == 1, (r, len(called)))
# F9: a null job handle is refused before any call (it would read the caller's own job)
L = mod("f9")
unit("F9_job_nulo_le_None", L.job_active(None) is None and L.job_active(0) is None and L.job_terminate(0) is False and L.job_close(None) is False)
# F2: ps() turns a timeout or an OS error into a failed reading
L = mod("f2")
def _raise_timeout(*a, **k):
    raise __import__("subprocess").TimeoutExpired("powershell", 120)
L.subprocess = types.SimpleNamespace(run=_raise_timeout, TimeoutExpired=__import__("subprocess").TimeoutExpired)
unit("F2_ps_com_prazo_estourado_e_leitura_falha", L.ps("x") == (1, "ERRO") and L.listening() is None and L.owners() is None)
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
for out, want in (((1, "ERRO"), None), ((0, "#"), False), ((0, "#llama-server*C:\\x\\llama-server.exe"), True), ((0, "saiu"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_pid_alive %r" % (out,), L.pid_alive(5) is want, L.pid_alive(5))
for out, want in (((0, "#llama-server*C:\\x\\llama-server.exe"), True), ((0, "#llama-server*"), True), ((0, "#lean*C:\\x\\lean.exe"), False),
                  ((0, "#llama-server*C:\\z\\llama-server.exe"), False), ((0, "#"), False), ((1, "ERRO"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    got = L.pid_alive(5, 120, "llama-server", "C:\\x\\llama-server.exe")
    unit("F2_pid_alive_com_nome_e_executavel %r" % (out,), got is want, got)
L = mod("z45")
L.ps = lambda c, timeout=120: (0, "#Ready") if "Get-ScheduledTask" in c else (0, "")
def late_free(*a, **k):
    REAL_SLEEP(2.5)
    return []
L.owners = late_free
L.EXPECTED.update({"path": EXE, "pid": "100"})
with contextlib.redirect_stdout(io.StringIO()):
    r = L.stop_server(require_pid=True, budget=2)
unit("Z45_porta_livre_lida_depois_do_orcamento_e_recusa", r is False, r)
# Z47 + Z48: the relaunch, with a double for Popen: the caller's directory, an absolute request path, and no console write
L = mod("z47")
seen = {}
L.subprocess = types.SimpleNamespace(Popen=lambda args, **k: seen.update(args=args, cwd=k.get("cwd")) or types.SimpleNamespace(pid=999),
                                     DEVNULL=None, STDOUT=None)
class _NoWrite:
    wrote = []
    def write(self, s):
        _NoWrite.wrote.append(s)
        raise OSError("console bloqueado (simulado)")
    def flush(self):
        _NoWrite.wrote.append("flush")
        raise OSError("console bloqueado (simulado)")
argv0, out0 = sys.argv, sys.stdout
sys.argv, sys.stdout = ["rodada_v414.py", "--revisao", "pedido_relativo.json"], _NoWrite()
try:
    r = L.relaunch_detached()
finally:
    sys.argv, sys.stdout = argv0, out0
req = seen.get("args", [])
unit("Z47_Z55_relancamento_com_o_pedido_absoluto_e_na_pasta_do_proprio_lancador",
     seen.get("cwd") == L.HERE and req[-2:] == ["--revisao", os.path.abspath("pedido_relativo.json")], (seen.get("cwd"), req[-2:]))
res64 = {}
for case_, argv_ in (("abreviado", ["rodada_v414.py", "--rev", "pedido.json"]), ("com_igual", ["rodada_v414.py", "--revisao=pedido.json"]),
                     ("sem_argumento", ["rodada_v414.py"]), ("ajuda", ["rodada_v414.py", "-h"])):
    seen.clear()
    sys.argv, sys.stdout = argv_, _NoWrite()
    _NoWrite.wrote = []
    try:
        res64[case_] = (L.relaunch_detached(), list(seen.get("args", []))[-2:], list(_NoWrite.wrote))
    finally:
        sys.argv, sys.stdout = argv0, out0
unit("Z64_argumento_abreviado_nao_inicia_nada_27", res64["abreviado"][:2] == (27, []) and res64["abreviado"][2] == [], res64["abreviado"])
unit("Z64_revisao_com_igual_vira_absoluto", res64["com_igual"][:2] == (30, ["--revisao", os.path.abspath("pedido.json")]), res64["com_igual"])
unit("Z64_sem_argumento_e_ajuda_nao_iniciam_nem_imprimem", all(res64[k_][:2] == (27, []) and res64[k_][2] == [] for k_ in ("sem_argumento", "ajuda")),
     (res64["sem_argumento"], res64["ajuda"]))
def _caller_module(name_, stuck_s, bound_s):
    Lc = types.ModuleType(name_)
    Lc.__file__ = os.path.join(HERE, name_ + ".py")
    exec(compile(SRC, "lancador", "exec"), Lc.__dict__)
    Lc.subprocess = types.SimpleNamespace(Popen=lambda args, **k: types.SimpleNamespace(pid=997), DEVNULL=None, STDOUT=None)
    if bound_s is not None:
        Lc.LOG_RELAUNCH_FLUSH_S = Lc.LOG_EXIT_FLUSH_S = bound_s
    if stuck_s:
        real_open_c = open
        st_c = {"done": False}
        def open_c(p_, *a_, **k_):
            if str(p_) == str(Lc.LOG) and not st_c["done"]:
                st_c["done"] = True
                REAL_SLEEP(stuck_s)
            return real_open_c(p_, *a_, **k_)
        Lc.open = open_c
    return Lc
def _run_caller(Lc):
    argv_c, out_c = sys.argv, sys.stdout
    env_c = os.environ.pop("RODADA_V414_DESPRENDIDA", None)
    sys.argv, sys.stdout = ["rodada_v414.py", "--revisao", "p.json"], _NoWrite()
    try:
        t_c = time.monotonic()
        try:
            r_c = Lc.main()
        except Exception as e_c:          # an earlier launcher (counter-proof) let the exception out of main: the process gives 21
            r_c = "excecao para fora de main: %r" % (e_c,)
        if hasattr(Lc, "exit_flush"):
            Lc.exit_flush(Lc.LOG_EXIT_FLUSH_S)       # the module's last wait, as __main__ does
        else:
            Lc.log_flush(Lc.LOG_RELAUNCH_FLUSH_S)
        return r_c, time.monotonic() - t_c
    finally:
        sys.argv, sys.stdout = argv_c, out_c
        if env_c is not None:
            os.environ["RODADA_V414_DESPRENDIDA"] = env_c
r82, el82 = _run_caller(_caller_module("z82", 3, 0.3))
unit("Z82_chamador_com_log_preso_espera_uma_vez_so_dentro_do_prazo", r82 == 30 and el82 < 0.5, (r82, round(el82, 2)))
L83 = _caller_module("z83", 0, None)
def _log_raises(*a_, **k_):
    raise RuntimeError("simulado: o registro da linha falhou")
L83.log = _log_raises
r83, el83 = _run_caller(L83)
unit("Z83_despacho_feito_e_30_mesmo_com_o_registro_da_linha_falhando", r83 == 30, (r83, round(el83, 2)))
L87a = _caller_module("z87a", 0, None)
real_open_87 = open
class _CloseFails:
    def __init__(self, f_):
        self.f_ = f_
    def close(self):
        self.f_.close()
        raise OSError("simulado: fechar o redirecionamento")
    def __getattr__(self, k_):
        return getattr(self.f_, k_)
L87a.open = lambda p_, *a_, **k_: (_CloseFails(real_open_87(p_, *a_, **k_)) if "rodada_v414_lancador_console_" in str(p_)
                                   else real_open_87(p_, *a_, **k_))
r87a, _ = _run_caller(L87a)
unit("Z87_fechar_o_redirecionamento_falhando_depois_do_popen_ainda_e_30", r87a == 30, r87a)
L87b = _caller_module("z87b", 0, None)
def _log_interrupt(*a_, **k_):
    raise KeyboardInterrupt("simulado: interrupcao ao registrar")
L87b.log = _log_interrupt
try:
    r87b, _ = _run_caller(L87b)
except KeyboardInterrupt as e87:
    r87b = "interrupcao saiu do chamador: %r" % (e87,)
unit("Z87_interrupcao_ao_registrar_o_despacho_depois_do_popen_ainda_e_30", r87b == 30, r87b)
L88 = types.ModuleType("z88")
L88.__file__ = os.path.join(HERE, "z88.py")
exec(compile(SRC, "lancador", "exec"), L88.__dict__)
L88._main = lambda: 0
def _flush_raises(*a_, **k_):
    raise RuntimeError("simulado: a espera de saida")
L88.exit_flush = _flush_raises
L88.log_flush = _flush_raises
env88 = os.environ.get("RODADA_V414_DESPRENDIDA")
os.environ["RODADA_V414_DESPRENDIDA"] = "1"
try:
    try:
        r88 = L88.main()
    except BaseException as e88:
        r88 = "excecao para fora de main: %r" % (e88,)
finally:
    if env88 is None:
        os.environ.pop("RODADA_V414_DESPRENDIDA", None)
    else:
        os.environ["RODADA_V414_DESPRENDIDA"] = env88
unit("Z88_espera_de_saida_que_lanca_nao_troca_o_codigo_decidido", r88 == 0, r88)
La = types.ModuleType("r28a")
La.__file__ = os.path.join(tempfile.mkdtemp(prefix="r28a_", dir=HERE), "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), La.__dict__)
class _NoStartU:
    def start(self):
        raise RuntimeError("can't start new thread (simulado)")
    def is_alive(self):
        return False
real_threading_a = La.threading
La.threading = types.SimpleNamespace(Thread=lambda target=None, daemon=None, **k_: _NoStartU(), Lock=threading.Lock, Event=threading.Event,
                                     Condition=threading.Condition)
try:
    La.log("linha que nao entra na fila", console=False)
    r28a = "nao lancou"
except BaseException as e_a:
    r28a = "lancou: %r" % (e_a,)
unit("R28A_log_nunca_lanca_e_conta_a_linha_que_nao_entrou_na_fila", r28a == "nao lancou" and any("could not be queued" in x_ for x_ in getattr(La, "LOG_FAILED", [])),
     (r28a, getattr(La, "LOG_FAILED", [])[:2]))
La.threading = real_threading_a
dead_ = threading.Thread(target=lambda: None)
dead_.start()
dead_.join()
La._LOGQ["thread"] = dead_                # a writer that died
try:
    La.log("linha depois de o escritor morrer", console=False)
    flushed_a = La.log_flush(10)
    got_a = open(La.LOG, encoding="utf-8").read() if os.path.exists(La.LOG) else ""
except BaseException as e_a:
    flushed_a, got_a = False, repr(e_a)
unit("R28A_escritor_morto_e_iniciado_de_novo", flushed_a is True and "linha depois de o escritor morrer" in got_a, (flushed_a, got_a[-80:]))
rx96 = getattr(La, "OTHER_UM_RX", None)
casos96 = [("python.exe um.py", True), ("python.exe\tum.py", True), ('python.exe "C:\\x\\um.py" --a', True), ("python.exe C:/x/um.py", True),
           ("python.exe um.py\targ", True), ("python.exe forum.py", False), ("python.exe um.pyc", False), ("python.exe C:\\x\\sum.py", False)]
got96 = None if rx96 is None else [bool(re.search(rx96, s_)) for s_, _ in casos96]
unit("Z96_um_py_depois_de_tabulacao_e_achado_e_nomes_parecidos_nao", got96 == [w_ for _, w_ in casos96], (rx96, got96))
unit("Z55_powershell_por_caminho_absoluto_do_sistema", os.path.isabs(L.POWERSHELL) and os.path.isfile(L.POWERSHELL)
     and L.POWERSHELL.lower().endswith(r"system32\windowspowershell\v1.0\powershell.exe"), L.POWERSHELL)
# Z54: importing the launcher and relaunching it with no console at all
out_s = sys.stdout
sys.stdout = None
try:
    try:
        L54 = types.ModuleType("z54")
        L54.__file__ = os.path.join(HERE, "z54.py")
        exec(compile(SRC, "lancador", "exec"), L54.__dict__)
        L54.subprocess = types.SimpleNamespace(Popen=lambda args, **k: types.SimpleNamespace(pid=998), DEVNULL=None, STDOUT=None)
        argv1 = sys.argv
        sys.argv = ["rodada_v414.py", "--revisao", "p.json"]
        env0 = os.environ.pop("RODADA_V414_DESPRENDIDA", None)
        try:
            r54 = L54.main()
        finally:
            sys.argv = argv1
            if env0 is not None:
                os.environ["RODADA_V414_DESPRENDIDA"] = env0
        ok54 = r54 == 30
    except Exception as e54:
        ok54 = repr(e54)
finally:
    sys.stdout = out_s
unit("Z54_importar_e_relancar_sem_console_nenhum", ok54 is True, ok54)
# Z55: the helpers come only from absolute PATH directories, never the current, the launcher's or the run folder
z55 = tempfile.mkdtemp(prefix="z55_", dir=HERE)
for sub_ in ("cwd", "here", "run", "boa"):
    os.makedirs(os.path.join(z55, sub_))
    open(os.path.join(z55, sub_, "pdflatex.exe"), "wb").write(b"MZ")
L55 = types.ModuleType("z55")
L55.__file__ = os.path.join(z55, "here", "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L55.__dict__)
L55.RUN = os.path.join(z55, "run")
path0, cwd0 = os.environ.get("PATH", ""), os.getcwd()
os.environ["PATH"] = os.pathsep.join(["cwd", os.path.join(z55, "cwd"), os.path.join(z55, "here"), os.path.join(z55, "run"), "",
                                      os.path.join(z55, "boa")])
os.chdir(os.path.join(z55, "cwd"))
try:
    got55 = L55.trusted_exe("pdflatex")
    none55 = L55.trusted_exe("nao_existe_no_path")
finally:
    os.chdir(cwd0)
    os.environ["PATH"] = path0
unit("Z55_auxiliar_so_de_diretorio_absoluto_do_PATH", got55 == os.path.join(z55, "boa", "pdflatex.exe") and none55 is None, (got55, none55))
z57 = tempfile.mkdtemp(prefix="z57_", dir=HERE)
for sub_ in (os.path.join("run", "rel"), "boa"):
    os.makedirs(os.path.join(z57, sub_))
    open(os.path.join(z57, sub_, "pdflatex.exe"), "wb").write(b"MZ")
L57 = types.ModuleType("z57")
L57.__file__ = os.path.join(z57, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L57.__dict__)
L57.RUN = os.path.join(z57, "run")
path0 = os.environ.get("PATH", "")
res57 = {}
try:
    for case_, pth_ in (("relativa_antes", ["rel", os.path.join(z57, "boa")]), ("so_absoluta", [os.path.join(z57, "boa")])):
        os.environ["PATH"] = os.pathsep.join(pth_)
        res57[case_] = (L57.trusted_exe("pdflatex"), L57.candidate_tex_exe())
finally:
    os.environ["PATH"] = path0
nc = lambda p_: os.path.normcase(p_) if p_ else p_
unit("Z57_busca_real_do_programa_com_entrada_relativa_acha_outro_e_o_portao_recusaria",
     nc(res57["relativa_antes"][0]) == nc(os.path.join(z57, "boa", "pdflatex.exe"))
     and nc(res57["relativa_antes"][1]) == nc(os.path.join(z57, "run", "rel", "pdflatex.exe")), res57["relativa_antes"])
z62 = tempfile.mkdtemp(prefix="z62_", dir=HERE)
d62 = os.path.join(z62, "Café ação")
os.makedirs(d62)
os.makedirs(os.path.join(z62, "run"))
open(os.path.join(d62, "pdflatex.exe"), "wb").write(b"MZ")
L62 = types.ModuleType("z62")
L62.__file__ = os.path.join(z62, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L62.__dict__)
L62.RUN = os.path.join(z62, "run")
path0 = os.environ.get("PATH", "")
try:
    os.environ["PATH"] = d62
    res62 = (L62.trusted_exe("pdflatex"), L62.candidate_tex_exe())
finally:
    os.environ["PATH"] = path0
unit("Z62_busca_real_por_pasta_com_acento_chega_inteira_em_utf8", res62[1] is not None and nc(res62[0]) == nc(res62[1]) and "Café ação" in res62[1], res62)
L63 = types.ModuleType("z63")
L63.__file__ = os.path.join(z62, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L63.__dict__)
seen63, alt63 = [], iter([r"C:\B\pdflatex.exe"] * 10)
L63.trusted_exe = lambda n: next(alt63)          # a resolver whose answer changes: never consulted by the preflight helpers
L63.subprocess = types.SimpleNamespace(run=lambda cmd, **k: (seen63.append(cmd[0]), types.SimpleNamespace(returncode=0, stdout=b"MiKTeX-pdfTeX", stderr=b""))[1],
                                       TimeoutExpired=subprocess.TimeoutExpired)
cmd63 = L63.tex_cmd("t.tex", r"C:\A\pdflatex.exe")
unit("Z63_identificacao_e_passe_usam_o_caminho_comparado", cmd63[0] == r"C:\A\pdflatex.exe" and seen63 == [r"C:\A\pdflatex.exe"], (cmd63, seen63))
import _winapi
z67 = tempfile.mkdtemp(prefix="z67_", dir=HERE)
for sub_ in ("run", "boa"):
    os.makedirs(os.path.join(z67, sub_))
    open(os.path.join(z67, sub_, "pdflatex.exe"), "wb").write(b"MZ")
_winapi.CreateJunction(os.path.join(z67, "run"), os.path.join(z67, "atalho"))
L67 = types.ModuleType("z67")
L67.__file__ = os.path.join(z67, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L67.__dict__)
L67.RUN = os.path.join(z67, "run")
path0 = os.environ.get("PATH", "")
try:
    os.environ["PATH"] = os.pathsep.join([os.path.join(z67, "atalho"), os.path.join(z67, "boa")])
    got67 = L67.trusted_exe("pdflatex")
finally:
    os.environ["PATH"] = path0
unit("Z67_juncao_para_a_pasta_da_rodada_fica_de_fora", os.path.isfile(os.path.join(z67, "atalho", "pdflatex.exe"))
     and got67 == os.path.join(z67, "boa", "pdflatex.exe"), got67)
z_log = tempfile.mkdtemp(prefix="zlog_", dir=HERE)
L_log = types.ModuleType("zlog")
L_log.__file__ = os.path.join(z_log, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L_log.__dict__)
def _escreve_log(k_):
    for j_ in range(200):
        L_log.log("linha %d-%d %s" % (k_, j_, "y" * 200), console=False)
ths_ = [threading.Thread(target=_escreve_log, args=(k_,)) for k_ in range(8)]
for th_ in ths_:
    th_.start()
for th_ in ths_:
    th_.join()
flushed_log = L_log.log_flush(30) if hasattr(L_log, "log_flush") else True     # an earlier launcher (counter-proof) writes synchronously
got_log = open(L_log.LOG, encoding="utf-8").read().splitlines()
pat_log = re.compile(r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d (\[\d+\] )?linha \d+-\d+ y{200}$")
unit("R22c_log_escrito_por_oito_threads_ao_mesmo_tempo_tem_toda_linha_inteira",
     flushed_log and len(got_log) == 1600 and all(pat_log.match(x_) for x_ in got_log) and not L_log.LOG_FAILED,
     (len(got_log), sum(1 for x_ in got_log if not pat_log.match(x_)), L_log.LOG_FAILED[:2]))
unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",
     res57["so_absoluta"][1] is not None and nc(res57["so_absoluta"][0]) == nc(res57["so_absoluta"][1]), res57["so_absoluta"])
# Z59: no absolute SystemRoot, no PowerShell: every reading fails, the stop script is not started
sr0 = os.environ.get("SystemRoot")
os.environ["SystemRoot"] = "Windows"
try:
    L59 = types.ModuleType("z59")
    L59.__file__ = os.path.join(z55, "here", "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L59.__dict__)
finally:
    if sr0 is None:
        os.environ.pop("SystemRoot", None)
    else:
        os.environ["SystemRoot"] = sr0
unit("Z59_systemroot_relativo_sem_powershell_leitura_falha_e_script_nao_roda",
     L59.POWERSHELL is None and L59.ps("Get-Date") == (1, "ERRO") and L59.run_stop_script() == (None, True),
     (L59.POWERSHELL,))
unit("Z48_o_chamador_nao_escreve_no_console_herdado", r == 30 and _NoWrite.wrote == [], (r, _NoWrite.wrote))
# F3: a passing sharing violation on the final rename is retried; a lasting one still fails
import tempfile as _tf3
L = mod("f3")
d3 = _tf3.mkdtemp(prefix="f3_", dir=HERE)
real_replace, calls = os.replace, []
def flaky(a, b):
    calls.append(1)
    if len(calls) <= 3:
        raise PermissionError(32, "simulado")
    return real_replace(a, b)
L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time, monotonic=time.monotonic)
os.replace = flaky
try:
    L.write_json_atomic(os.path.join(d3, "r.json"), {"a": 1})
    ok3 = json.load(open(os.path.join(d3, "r.json"))) == {"a": 1} and len(calls) == 4
finally:
    os.replace = real_replace
unit("F3_violacao_de_compartilhamento_passageira_e_repetida", ok3, len(calls))
def always(a, b):
    raise PermissionError(32, "simulado")
os.replace = always
try:
    try:
        L.write_json_atomic(os.path.join(d3, "s.json"), {"a": 1})
        ok3 = False
    except PermissionError:
        ok3 = True
finally:
    os.replace = real_replace
unit("F3_violacao_que_persiste_ainda_falha", ok3)
for out, want in (((1, "ERRO"), None), ((0, "#Ready"), "Ready"), ((0, "#ABSENT"), "ABSENT"), ((0, "Running"), None), ((0, "#Unknown"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_task_state %r" % (out,), L.task_state() == want, L.task_state())
for out, want in (((1, "ERRO"), None), ((0, "#"), []), ((0, ""), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_owners %r" % (out,), L.owners() == want, L.owners())
# --- R29 ---
# Z98, named by what the lines say (so the same two probes run on an earlier launcher too)
ln_a = src_line("log_failed = list(LOG_FAILED)      # one copy: the summary below and the list in the record have the same cut") or src_line("if LOG_FAILED:")
got = lcase(inject={"mode": "fire", "thread": "main", "target": (qual_at(ln_a), ln_a)}, via_exit=True)
unit("Z98_interrupcao_entre_a_espera_da_fila_e_a_decisao_ainda_grava_o_par_21",
     INJ["fired"] is not None and got[0] == 21 and got[2] == ["RITO_RC=0", "LANCADOR_RC=21"] and got[3] == 21 and got[4] is True, (ln_a, got))
ln_b = src_line('log_safe("launcher exit code %d (run %s)" % (final, run_id), to_file=False)   # console only, through the queue')
got = lcase(inject={"mode": "fire", "thread": "main", "target": (qual_at(ln_b), ln_b)}, via_exit=True)
unit("Z98_interrupcao_antes_da_mensagem_final_sai_com_o_codigo_emitido_0",
     INJ["fired"] is not None and got[0] == 0 and got[2] == OK0 and got[3] == 0 and got[4] is True, (ln_b, got))
# Z100: an interruption before the restoration: 18 (it precedes 21), and the record says the restoration was not concluded
ln_c = src_line("if UNCONFIRMED_HELPERS:")
got = lcase(inject={"mode": "fire", "thread": "main", "target": (qual_at(ln_c), ln_c)}, via_exit=True)
x100 = (LAST["rec"].get("restauracao"), LAST["rec"].get("fechamento_completo"), LAST["rec"].get("servidor_religado"), LAST["mark"],
        "restart" in LAST["events"], "the closing did not reach its end" in str(LAST["rec"].get("falha_interna")))
unit("Z100_interrupcao_antes_da_restauracao_e_18_e_o_registro_diz_nao_concluida",
     INJ["fired"] is not None and got[0] == 18 and got[2] == ["RITO_RC=0", "LANCADOR_RC=18"] and got[3] == 18
     and x100 == ("nao concluida", False, False, True, False, True), (ln_c, got, x100))
# G: the sha256 pinned in the launcher is the one of the author's own bytes, as the house keeps them (read only)
Lg = mod("r29g")
ORDER_FILE = (r"C:\IALD\Central de Patentes\work\cunhagens_13out"
              r"\OPERADOR_23nov_nao_quero_mais_o_codex_revisando_nada_vc_faz_todas_as_revisoes_ate_ficar_certo_verbatim.txt")
unit("G_o_sha256_pinado_no_lancador_e_o_dos_bytes_guardados_da_ordem_do_autor",
     getattr(Lg, "AUTHOR_ORDER_SHA256", None) == shf(ORDER_FILE), (getattr(Lg, "AUTHOR_ORDER_SHA256", None), shf(ORDER_FILE)[:16]))
# Z101: only a space or a tab separates arguments; a name with another blank before um.py is another file
Lb = mod("r29b")
rx101 = getattr(Lb, "OTHER_UM_RX", None)
casos101 = [("python.exe um.py", True), ("python.exe\tum.py", True), ('python.exe "C:\\x\\um.py" --a', True), ("python.exe C:/x/um.py", True),
            ("python.exe um.py\targ", True), ("python.exe forum.py", False), ("python.exe um.pyc", False), ("python.exe C:\\x\\sum.py", False),
            ('python.exe "C:\\x\\foo\u00a0um.py"', False), ("python.exe foo\u2003um.py", False), ("python.exe tarefa.py\tum.py", True)]
got101 = None if rx101 is None else [bool(re.search(rx101, s_)) for s_, _ in casos101]
unit("Z101_nome_com_outro_branco_antes_de_um_py_nao_e_tomado_e_argumento_um_py_e", got101 == [w_ for _, w_ in casos101], (rx101, got101))
# Z102: every line of the log carries the PID of the process that wrote it
Lb.LOG = os.path.join(tempfile.mkdtemp(prefix="r29b_", dir=HERE), "l.log")
Lb.log("linha com o processo", console=False)
Lb.log_flush(10)
got102 = open(Lb.LOG, encoding="utf-8").read().splitlines() if os.path.exists(Lb.LOG) else []
unit("Z102_toda_linha_do_log_leva_o_pid_de_quem_a_escreveu",
     len(got102) == 1 and re.match(r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d \[%d\] linha com o processo$" % os.getpid(), got102[0]) is not None, got102)
# Z103: a writer born in an interrupted start is the only writer
Lc3 = mod("r29c")
Lc3.LOG = os.path.join(tempfile.mkdtemp(prefix="r29c_", dir=HERE), "l.log")
state103 = {"n": 0}
class _BornThenInterrupted(threading.Thread):
    def start(self):
        threading.Thread.start(self)
        state103["n"] += 1
        if state103["n"] == 1:
            raise KeyboardInterrupt("simulado: interrupcao depois de o escritor nascer")
real_thr3 = Lc3.threading
Lc3.threading = types.SimpleNamespace(Thread=_BornThenInterrupted, Lock=threading.Lock, Event=threading.Event, Condition=threading.Condition)
Lc3.log("A", console=False)                 # its queueing is interrupted, after the writer was born
for k_ in range(50):
    Lc3.log("linha %02d" % k_, console=False)
fl103 = Lc3.log_flush(10)
REAL_SLEEP(0.3)
writers103 = [th_ for th_ in threading.enumerate() if getattr(th_, "_target", None) is Lc3._log_writer]
got103 = [x_.split("] ", 1)[-1] if "] " in x_ else x_[20:] for x_ in open(Lc3.LOG, encoding="utf-8").read().splitlines()]
unit("Z103_escritor_nascido_numa_partida_interrompida_e_o_unico_e_a_ordem_fica",
     fl103 is True and len(writers103) == 1 and [x_ for x_ in got103 if x_ != "A"] == ["linha %02d" % k_ for k_ in range(50)],
     (fl103, len(writers103), state103["n"], got103[:3]))
Lc3.threading = real_thr3
# a writer that was replaced steps aside: the registered writer reads as not alive once, a second one is registered
Ld3 = mod("r29d")
Ld3.LOG = os.path.join(tempfile.mkdtemp(prefix="r29d_", dir=HERE), "l.log")
class _NotAliveOnce(threading.Thread):
    seen = 0
    def is_alive(self):
        _NotAliveOnce.seen += 1
        return False if _NotAliveOnce.seen == 2 else threading.Thread.is_alive(self)
Ld3.threading = types.SimpleNamespace(Thread=_NotAliveOnce, Lock=threading.Lock, Event=threading.Event, Condition=threading.Condition)
for k_ in range(300):
    Ld3.log("linha %03d %s" % (k_, "y" * 100), console=False)
fl103d = Ld3.log_flush(20) if hasattr(Ld3, "log_flush") else True
REAL_SLEEP(0.5)
writers103d = [th_ for th_ in threading.enumerate() if getattr(th_, "_target", None) is Ld3._log_writer]
got103d = [x_.split("] ", 1)[-1][:9] if "] " in x_ else x_[20:29] for x_ in open(Ld3.LOG, encoding="utf-8").read().splitlines()]
unit("Z103_escritor_substituido_sai_de_lado_e_as_linhas_ficam_na_ordem",
     fl103d is True and len(writers103d) == 1 and got103d == ["linha %03d" % k_ for k_ in range(300)],
     (fl103d, len(writers103d), len(got103d), [x_ for x_, y_ in zip(got103d, ["linha %03d" % k_ for k_ in range(300)]) if x_ != y_][:3]))

# --- the sweeps: ONE interruption right before each line the launcher runs, one line per run ---
import shutil as _sh
SWEEP_OUT = os.path.join(HERE, "VARREDURA_R29.txt") if not os.environ.get("TESTES_R29_SRC") else os.path.join(HERE, "VARREDURA_R29_contraprova.txt")
SRC_LINES = SRC.split("\n")
sweep_log = ["varredura: uma interrupcao levantada logo antes de cada linha que o lancador executa, uma linha por rodada",
             "fonte: %s sha256 %s" % (SRCP, hashlib.sha256(open(SRCP, "rb").read()).hexdigest()), ""]


def judge_main(got, fired):
    """A: before the closing is registered -> 21, no record, nothing touched (or the run goes on and ends nonzero with its pair,
    when the interruption fell inside the log, which counts it). B: registered, no code fixed yet -> the pair exists, says the
    exit code, and it is not 0. C: a code already fixed -> the exit code is that code, and the pair says it."""
    rc = got[0]
    if fired is None:
        return "-", True, "nao disparou"
    if not fired["registered"]:
        ok = ((rc == 21 and not LAST["has_rec"] and LAST["script"] == 0 and "restart" not in LAST["events"])
              or (rc != 0 and pair_ok(rc) and (LAST["has_rec"] or LAST["started"])))
        return "A", ok, ""
    if fired["fixed"] is None:
        return "B", (rc != 0 and pair_ok(rc)), ""
    return "C", (rc == fired["fixed"] and pair_ok(rc)), ""


def judge_watch(got, fired):
    """The pair says the exit code, and the watch's end is accounted: counted (19, 'watch failed'), late and said not counted,
    absorbed as a failed attempt of the query, or seen dead with no account (19)."""
    rc = got[0]
    if fired is None:
        return "-", True, "nao disparou"
    end = LAST["rec"].get("fim_da_vigilancia")
    term = str(LAST["rec"].get("falha_terminal"))
    lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
    if end == "erro contado":
        return "contado", pair_ok(rc) and rc == 19 and "watch failed" in term, end
    if end == "erro tardio, nao contado":
        return "tardio", pair_ok(rc) and "not counted" in lg, end
    if end == "normal":
        return "consulta", pair_ok(rc) and "a reading of port 8081 raised" in lg, end
    return "sem conta", pair_ok(rc) and rc == 19 and "without an account" in term, repr(end)


SWEPT = {"main": set(), "watch": set()}


def sweep(label, kw, thread, judge, least=0):
    """Every line this scenario runs that no earlier scenario of the list ran (in that thread) is interrupted once."""
    base = lcase(**dict(kw, inject={"mode": "record", "thread": thread}, via_exit=True, log_flush_s=1.0, watch_join_s=5))
    ran = list(INJ["lines"])
    lines = [k_ for k_ in ran if k_ not in SWEPT[thread]]
    SWEPT[thread].update(lines)
    _sh.rmtree(LAST["d"], ignore_errors=True)
    out_of, by_class, not_fired = [], {}, 0
    sweep_log.append("== %s (thread %s): sem interrupcao %r ; %d linhas executadas, %d ainda nao varridas ==" % (
        label, thread, base[:1] + base[3:4], len(ran), len(lines)))
    for key in lines:
        t_run = time.monotonic()
        got = lcase(**dict(kw, inject={"mode": "fire", "thread": thread, "target": key}, via_exit=True, log_flush_s=1.0, watch_join_s=5))
        el_run = time.monotonic() - t_run
        cls, ok, note = judge(got, INJ["fired"])
        if "the watch did not end within" in str(LAST["rec"].get("falha_terminal")):     # a watch left untold of the closing
            ok, note = False, note + " (a vigilancia nao terminou)"
        if el_run > 30:                      # a run that hangs is out, whatever it says in the end
            ok, note = False, note + " (demorou %d s)" % el_run
        by_class[cls] = by_class.get(cls, 0) + 1
        not_fired += INJ["fired"] is None
        row = "%-5s %-9s %-44s %5d  saida=%-4r linha=%-4r registro=%-4r %s | %s" % (
            "ok" if ok else "FORA", cls, key[0][-44:], key[1], got[0], LAST["line_code"],
            LAST["rec"].get("rc_final_do_lancador") if LAST["has_rec"] else None, note, SRC_LINES[key[1] - 1].strip()[:70])
        sweep_log.append(row)
        if not ok:
            out_of.append(row)
        _sh.rmtree(LAST["d"], ignore_errors=True)
    sweep_log.append("")
    unit("VARREDURA_%s_%d_linhas_nenhuma_fora_do_invariante" % (label, len(lines)), len(lines) >= least and not out_of,
         (by_class, "nao dispararam: %d" % not_fired, out_of[:6]))
    return lines, out_of


if os.environ.get("TESTES_R29_SEM_VARREDURA") != "1":
    sweep("principal_caminho_bom", dict(), "main", judge_main, least=200)
    sweep("principal_revisao_da_gerencia", dict(parecer="gerencia", ordem="ok"), "main", judge_main)
    sweep("principal_recusa_depois_do_marcador_vram", dict(nvsmi_rc=1), "main", judge_main)
    sweep("principal_parada_inicial_recusada", dict(stop_read="other_pid"), "main", judge_main)
    sweep("principal_servidor_desligado_no_inicio", dict(on_at_start=False), "main", judge_main)
    sweep("principal_fim_pedido_pela_vigilancia", dict(watch="inconclusive"), "main", judge_main)
    sweep("principal_fim_pedido_e_nao_confirmado", dict(watch="inconclusive", terminate_fails=True), "main", judge_main)
    sweep("principal_saida_presa_dentro_do_job", dict(held=True, grace_now=True), "main", judge_main)
    sweep("principal_neto_sobra_depois_do_programa", dict(linger_after_end=True), "main", judge_main)
    sweep("principal_estagnacao", dict(stall=True), "main", judge_main)
    sweep("principal_pipe_ilegivel", dict(peek_none=True), "main", judge_main)
    sweep("principal_leitura_do_pipe_falha", dict(read_fails=True), "main", judge_main)
    sweep("principal_programa_fora_do_job", dict(job_assign_fails=True), "main", judge_main)
    sweep("principal_job_nao_criado", dict(job_create_fails=True), "main", judge_main)
    sweep("principal_restauracao_falha", dict(restore_raises=True), "main", judge_main)
    sweep("principal_registro_nao_grava", dict(record_fails=True), "main", judge_main)
    sweep("principal_ultima_saida_sem_quebra_de_linha", dict(no_newline=True), "main", judge_main)
    sweep("vigilancia_quieta", dict(eof_then_live=(0.4, 0.6)), "watch", judge_watch, least=15)
    sweep("vigilancia_servidor_voltou", dict(watch="came_back"), "watch", judge_watch)
    sweep("vigilancia_voltou_outro_executavel", dict(watch="came_back", respawn_path=OTHER), "watch", judge_watch)
    sweep("vigilancia_porta_ilegivel", dict(watch="inconclusive"), "watch", judge_watch)
    sweep("vigilancia_consulta_lanca", dict(watch="exception"), "watch", judge_watch)

    # the caller that relaunches itself: once Popen returned the process the exit code is 30; before it, nothing was started
    def caller_run(inject):
        Lc = _caller_module("r29s", 0, 0.3)
        called = []
        Lc.subprocess = types.SimpleNamespace(Popen=lambda args, **k: called.append(1) or types.SimpleNamespace(pid=996), DEVNULL=None, STDOUT=None)
        argv_c, out_c = sys.argv, sys.stdout
        env_c = os.environ.pop("RODADA_V414_DESPRENDIDA", None)
        sys.argv, sys.stdout = ["rodada_v414.py", "--revisao", "p.json"], _NoWrite()
        INJ.update({"fired": None, "lines": []})
        tr_ = make_tracer(inject, Lc)
        try:
            sys.settrace(tr_)
            try:
                code = run_exit(Lc)
            finally:
                sys.settrace(None)
        finally:
            sys.argv, sys.stdout = argv_c, out_c
            if env_c is not None:
                os.environ["RODADA_V414_DESPRENDIDA"] = env_c
        return code, bool(called)
    base_c = caller_run({"mode": "record", "thread": "main"})
    lines_c, out_c2 = list(INJ["lines"]), []
    sweep_log.append("== chamador_que_se_relanca: sem interrupcao %r ; %d linhas ==" % (base_c, len(lines_c)))
    for key in lines_c:
        code, started_ = caller_run({"mode": "fire", "thread": "main", "target": key})
        ok = (code == 30) if started_ else (code in (21, 27))
        row = "%-5s %-44s %5d  saida=%-4r processo_criado=%-5s | %s" % ("ok" if ok else "FORA", key[0][-44:], key[1], code, started_,
                                                                    SRC_LINES[key[1] - 1].strip()[:70])
        sweep_log.append(row)
        if not ok:
            out_c2.append(row)
    unit("VARREDURA_chamador_%d_linhas_30_sempre_que_o_processo_foi_criado" % len(lines_c), base_c == (30, True) and len(lines_c) > 20 and not out_c2,
         (base_c, out_c2[:6]))
    open(SWEEP_OUT, "w", encoding="utf-8").write("\n".join(sweep_log) + "\n")
    print("varredura gravada em", SWEEP_OUT)

# the read-only probe of the real machine
L = mod("probe11")
o = L.owners()
print("leitura real (so leitura): dono valido =", L.native_identity(o), "| porta ouvindo:", L.listening(), "| processos nativos:", L.servers(),
      "| tarefa:", L.task_state(), "| saudavel:", L.healthy(), "| opcoes do TeX:", L.tex_options(L.trusted_exe("pdflatex")))
print("falhas:", bad)
