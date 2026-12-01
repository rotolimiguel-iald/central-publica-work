# -*- coding: utf-8 -*-
"""c1: launcher tests of round R16, applied to testes_R15.py, written to testes_R16.py: the doubles switch the detached relaunch
off (F1 is tested for real elsewhere); the PID after the house script is read with its name and executable, and a reused PID
counts as gone (F2); the atomic write retries a passing sharing violation (F3)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R15.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R15 (helper end confirmed, code range, held after end, whole last line, stop budget; from R14)',
     '"""c1: launcher tests of round R16 (no relaunch in the doubles, PID with name and executable, atomic write retry; from R15)')
once('''    L = types.ModuleType("lanc11")
    L.__file__ = os.path.join(d, "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)''', '''    L = types.ModuleType("lanc11")
    L.__file__ = os.path.join(d, "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L.__dict__)
    L.DETACH = False                  # the detached relaunch is tested for real, not in the doubles''')
once("""          raise_count_once=False):""", """          raise_count_once=False, pid_reused=False):""")
once('''        if "$_.Id -eq" in c:
            if pid_unreadable:
                return 1, "ERRO"
            return 0, "#1" if (pid_alive and s["phase"] != "run") else "#0"''', '''        if "$_.Id -eq" in c:
            if pid_unreadable:
                return 1, "ERRO"
            if pid_reused and s["phase"] == "after":
                return 0, "#lean*C:\\\\x\\\\lean.exe"     # the PID now belongs to another program: the server is gone
            return 0, ("#llama-server*" + EXE) if (pid_alive and s["phase"] != "run") else "#"''')
once('''    ("Z36_auxiliar_da_parada_sem_fim_confirmado_nao_religa", dict(stop_unconfirmed=True), (19, 1, None, 19, None)),''',
     '''    ("Z36_auxiliar_da_parada_sem_fim_confirmado_nao_religa", dict(stop_unconfirmed=True), (19, 1, None, 19, None)),
    ("F2_pid_reaproveitado_por_outro_programa_conta_como_saido", dict(pid_reused=True), (0, 1, OK0, 0, True)),''')
once('''for out, want in (((1, "ERRO"), None), ((0, "#0"), False), ((0, "#1"), True), ((0, "saiu"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_pid_alive %r" % (out,), L.pid_alive(5) is want, L.pid_alive(5))''',
     '''for out, want in (((1, "ERRO"), None), ((0, "#"), False), ((0, "#llama-server*C:\\\\x\\\\llama-server.exe"), True), ((0, "saiu"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    unit("Z07_pid_alive %r" % (out,), L.pid_alive(5) is want, L.pid_alive(5))
for out, want in (((0, "#llama-server*C:\\\\x\\\\llama-server.exe"), True), ((0, "#llama-server*"), True), ((0, "#lean*C:\\\\x\\\\lean.exe"), False),
                  ((0, "#llama-server*C:\\\\z\\\\llama-server.exe"), False), ((0, "#"), False), ((1, "ERRO"), None)):
    L.ps = lambda c, timeout=120, out=out: out
    got = L.pid_alive(5, 120, "llama-server", "C:\\\\x\\\\llama-server.exe")
    unit("F2_pid_alive_com_nome_e_executavel %r" % (out,), got is want, got)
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
unit("F3_violacao_que_persiste_ainda_falha", ok3)''')
# Z43: the stop script interrupted after its release: the stop stays pending and nothing is restored
once("""          raise_count_once=False, pid_reused=False):""", """          raise_count_once=False, pid_reused=False, stop_raises=False):""")
once('''    def stop_script():
        r = stop_script_rc()''', '''    def stop_script():
        if stop_raises:
            s["script"] += 1
            raise KeyboardInterrupt("simulado depois da liberacao")
        r = stop_script_rc()''')
once('''    ("F2_pid_reaproveitado_por_outro_programa_conta_como_saido", dict(pid_reused=True), (0, 1, OK0, 0, True)),''',
     '''    ("F2_pid_reaproveitado_por_outro_programa_conta_como_saido", dict(pid_reused=True), (0, 1, OK0, 0, True)),
    ("Z43_script_de_parada_interrompido_fica_pendente_e_nao_religa", dict(stop_raises=True), (19, 1, None, 19, None)),''')
once('''    if ok and name.startswith("Z36_"):''', '''    if ok and name.startswith("Z43_"):
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"], LAST["rec"].get("falha_terminal"))
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2]
    if ok and name.startswith("Z36_"):''')
# Z45: the free port read after the budget is a refusal
once('''# F3: a passing sharing violation on the final rename is retried; a lasting one still fails''',
     '''L = mod("z45")
L.ps = lambda c, timeout=120: (0, "#Ready") if "Get-ScheduledTask" in c else (0, "")
def late_free(*a, **k):
    REAL_SLEEP(2.5)
    return []
L.owners = late_free
L.EXPECTED.update({"path": EXE, "pid": "100"})
with contextlib.redirect_stdout(io.StringIO()):
    r = L.stop_server(require_pid=True, budget=2)
unit("Z45_porta_livre_lida_depois_do_orcamento_e_recusa", r is False, r)
# F3: a passing sharing violation on the final rename is retried; a lasting one still fails''')
open(os.path.join(HERE, "testes_R16.py"), "w", encoding="utf-8").write(t)
print("testes R16 prontos")
