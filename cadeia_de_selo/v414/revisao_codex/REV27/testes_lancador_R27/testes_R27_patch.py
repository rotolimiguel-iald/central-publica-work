# -*- coding: utf-8 -*-
"""c1: launcher tests of round R27, applied to testes_R26.py, written to testes_R27.py: the caller's 30 survives a failing close of
the redirection and an interruption while logging (Z87); the exit wait cannot replace the decided code (Z88); eleven log failures
are all kept (Z90); an acquisition of the server control that raises is terminal and the server is not restarted (Z91); an
interruption-type error of a late port query is revalidated like any failed attempt (Z92)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R26.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R26 (one bound for the waits on the way out; the caller\'s 30 after the dispatch; the detail of log failures; from R25)',
     '"""c1: launcher tests of round R27 (the caller\'s 30 after Popen; the decided code kept; all log failures; the control that raises; late query errors; from R26)')
once('''SRCP = os.environ.get("TESTES_R26_SRC")''', '''SRCP = os.environ.get("TESTES_R27_SRC")''')
once("""          slow_exception=0, hold_log_lock=0, log_lock_s=None, stuck_log_open=0, log_flush_s=None):""",
     """          slow_exception=0, hold_log_lock=0, log_lock_s=None, stuck_log_open=0, log_flush_s=None,
          kbd_exception=False, log_failures=0, ctl_raises=False):""")
once('''            if watch == "exception":
                if slow_exception:
                    REAL_SLEEP(slow_exception)
                raise RuntimeError("simulado")''', '''            if watch == "exception":
                if slow_exception:
                    REAL_SLEEP(slow_exception)
                if kbd_exception:
                    raise KeyboardInterrupt("simulado")
                raise RuntimeError("simulado")''')
once('''    if log_flush_s is not None:''', '''    if log_failures:                     # failures of the log already counted before the decision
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
    if log_flush_s is not None:''')
once('''    if ok and name.startswith("Z69_"):''', '''    if ok and name.startswith("Z90_"):
        extra = (len(LAST["rec"].get("falhas_do_log") or []), LAST["rec"].get("falha_interna"))
        ok = extra[0] >= 11 and "complete list in falhas_do_log" in str(extra[1])
    if ok and name.startswith("Z91_"):
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"], LAST["rec"].get("falha_terminal"))
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2] and "could not be acquired" in str(extra[3])
    if ok and name.startswith("Z92_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = extra == []
    if ok and name.startswith("Z69_"):''')
once('''    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''', '''    ("Z90_onze_falhas_do_log_ficam_todas_no_registro", dict(log_failures=11), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z91_controle_do_servidor_que_lanca_e_19_e_nao_religa", dict(ctl_raises=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z92_erro_de_interrupcao_da_consulta_depois_do_fim_nao_conta", dict(watch="exception", slow_exception=1.0, kbd_exception=True,
                                                                         eof_then_live=(0.3, 3.5)), (0, 1, OK0, 0, True)),
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''')
# Z87 and Z88: units on the caller and on main
once('''unit("Z55_powershell_por_caminho_absoluto_do_sistema",''', '''L87a = _caller_module("z87a", 0, None)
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
unit("Z55_powershell_por_caminho_absoluto_do_sistema",''')
open(os.path.join(HERE, "testes_R27.py"), "w", encoding="utf-8").write(t)
print("testes R27 prontos")
