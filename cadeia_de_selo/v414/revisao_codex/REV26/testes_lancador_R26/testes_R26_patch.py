# -*- coding: utf-8 -*-
"""c1: launcher tests of round R26, applied to testes_R25.py, written to testes_R26.py: the caller that relaunches itself waits
once, within one bound, even with the log's open stuck, and the exit's own wait shares that bound (Z82); once the detached
launcher exists, a failure to log the dispatch does not change the caller's 30 (Z83); the record keeps the detail of a log
failure (Z86)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R25.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R25 (the log written by its own thread from a queue; a stuck open of the log file; from R24)',
     '"""c1: launcher tests of round R26 (one bound for the waits on the way out; the caller\'s 30 after the dispatch; the detail of log failures; from R25)')
once('''SRCP = os.environ.get("TESTES_R25_SRC")''', '''SRCP = os.environ.get("TESTES_R26_SRC")''')
once('''        L.LOG_FLUSH_S = L.LOG_RELAUNCH_FLUSH_S = log_flush_s''', '''        L.LOG_FLUSH_S = L.LOG_RELAUNCH_FLUSH_S = L.LOG_EXIT_FLUSH_S = log_flush_s''')
once('''        ok = el_case < 15 and "log lines not written" in str(extra[1])''',
     '''        ok = el_case < 15 and "log lines not written" in str(extra[1]) and "not written within" in str(extra[1])   # the detail kept (Z86)''')
once('''unit("Z55_powershell_por_caminho_absoluto_do_sistema",''', '''def _caller_module(name_, stuck_s, bound_s):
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
unit("Z55_powershell_por_caminho_absoluto_do_sistema",''')
open(os.path.join(HERE, "testes_R26.py"), "w", encoding="utf-8").write(t)
print("testes R26 prontos")
