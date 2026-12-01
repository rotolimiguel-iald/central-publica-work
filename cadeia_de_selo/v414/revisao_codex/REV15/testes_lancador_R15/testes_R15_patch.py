# -*- coding: utf-8 -*-
"""c1: launcher tests of round R15, applied to testes_R14.py (after the R13, R13b and R14 patches), written to testes_R15.py:
run_in_job and the stop script return (rc, ended) (Z36); a program code outside 0..255 becomes 26 (Z37); the output still held
outside after a confirmed end is terminal (Z38); a partial last line is closed before the launcher's line (Z40); the stop budget
refuses before the script when its time is short (Z41)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R14.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R14 (server control, watch retry, recount, nvidia-smi, parecer order, pinned seal; from R13)',
     '"""c1: launcher tests of round R15 (helper end confirmed, code range, held after end, whole last line, stop budget; from R14)')
# the doubles: (rc, ended)
once('''    L.run_in_job = lambda cmd, cwd, timeout: 0''', '''    L.run_in_job = lambda cmd, cwd, timeout: (0, True)''')
once('''    def stop_script():
        s["script"] += 1''', '''    def stop_script():
        r = stop_script_rc()
        return (None, False) if stop_unconfirmed else ((None, True) if r is None else (r, True))

    def stop_script_rc():
        s["script"] += 1''')
once("""          same_mtime=False, no_seal_pin=False, host_reads=0):""",
     """          same_mtime=False, no_seal_pin=False, host_reads=0, stop_unconfirmed=False, prog_code=0, external_holder=False,
          raise_count_once=False):""")
# the program's own code
once('''    def wait(self):
        while self.poll() is None:
            REAL_SLEEP(0.01)
        return self.poll()''', '''    CODE = 0

    def wait(self):
        while self.poll() is None:
            REAL_SLEEP(0.01)
        r = self.poll()
        return Proc.CODE if (r == 0 and not self.killed.is_set()) else r''')
once('''    Proc.NO_NL = no_newline''', '''    Proc.NO_NL = no_newline
    Proc.CODE = prog_code''')
# an external holder: the output stays held for 3 s whatever the job does
once('''    def readline(self):
        if getattr(self, "release", None) is not None and self.sent:''', '''    def readline(self):
        if getattr(self, "external", False) and self.sent:
            REAL_SLEEP(3)
            self.ended = True
            return b""
        if getattr(self, "release", None) is not None and self.sent:''')
once('''        if slow_restop:
            p.release, p.block = threading.Event(), False
        return p''', '''        if slow_restop:
            p.release, p.block = threading.Event(), False
        if external_holder:
            p.external = True
        return p''')
once('''        s["proc"] = Proc(block=watch != "none" or stall or held, held=held)''',
     '''        s["proc"] = Proc(block=watch != "none" or stall or held or external_holder, held=held or external_holder)''')
# the count raises once right after the program ends (an exception before RITO_RC)
once('''    s["host_reads"] = host_reads
''', '''    s["host_reads"] = host_reads
    s["raise_once"] = raise_count_once
''')
once('''        if s["host_reads"] > 0 and pr.poll() is not None and not pr.held:''', '''        if s["raise_once"] and pr.poll() is not None and not pr.held:
            s["raise_once"] = False
            raise RuntimeError("simulado antes do RITO_RC")
        if s["host_reads"] > 0 and pr.poll() is not None and not pr.held:''')
once('''    if grace_now:
        L.PARENT_GRACE_S = -1''', '''    if grace_now:
        L.PARENT_GRACE_S = -1
        L.HELD_AFTER_END_S = -1''')
once('''    LAST.update({"d": d, "run": run, "rec": rr, "events": s["events"]})''',
     '''    LAST.update({"d": d, "run": run, "rec": rr, "events": s["events"], "mark": os.path.exists(L.MARK)})''')
once('''    ("F2b_hospedeiro_de_console_no_job_logo_depois_do_fim_nao_e_forcado", dict(host_reads=2), (0, 1, OK0, 0, True)),''',
     '''    ("F2b_hospedeiro_de_console_no_job_logo_depois_do_fim_nao_e_forcado", dict(host_reads=2), (0, 1, OK0, 0, True)),
    ("Z36_auxiliar_da_parada_sem_fim_confirmado_nao_religa", dict(stop_unconfirmed=True), (19, 1, None, 19, None)),
    ("Z37_codigo_do_windows_fora_da_faixa_vira_26", dict(prog_code=3221225477), (26, 1, ["RITO_RC=3221225477", "LANCADOR_RC=26"], 26, True)),
    ("Z38_saida_presa_por_fora_depois_do_fim_confirmado", dict(external_holder=True, grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z40_linha_parcial_fechada_antes_da_linha_do_lancador", dict(no_newline=True, raise_count_once=True), (21, 1, ["ok", "LANCADOR_RC=21"], 21, True)),''')
once('''    if ok and name.startswith("F2b_"):''', '''    if ok and name.startswith("Z36_"):
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"])
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2]
    if ok and name.startswith("Z37_"):
        extra = LAST["rec"].get("rc")
        ok = extra == 3221225477
    if ok and name.startswith("F2b_"):''')
once('''# F9: a null job handle is refused before any call (it would read the caller's own job)''',
     '''# Z41: the stop budget refuses before the house script when its time is short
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
# F9: a null job handle is refused before any call (it would read the caller's own job)''')
once('''    L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time)''',
     '''    L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time, monotonic=time.monotonic)''')
open(os.path.join(HERE, "testes_R15.py"), "w", encoding="utf-8").write(t)
print("testes R15 prontos")
