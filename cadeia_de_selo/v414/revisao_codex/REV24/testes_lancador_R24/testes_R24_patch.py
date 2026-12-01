# -*- coding: utf-8 -*-
"""c1: launcher tests of round R24, applied to testes_R23.py, written to testes_R24.py: a port query that raises after the end of
the output is not counted (Z76); the log lock held by another thread from the start does not hold the run or its closing: every
log line waits at most the bound, the run closes in bounded time with 21 and its pair (Z77); a tree not confirmed ended at the
closing: 19, the native server is not restarted and the marker stays (Z78, on the existing case of the grandchild left)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R23.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R23 (the end published under the short lock; late port failures; no writing under the lock; the held-output probe; an absent code; from R22)',
     '"""c1: launcher tests of round R24 (a late query exception; a held log lock; an unconfirmed tree at the closing; from R23)')
once('''SRCP = os.environ.get("TESTES_R23_SRC")''', '''SRCP = os.environ.get("TESTES_R24_SRC")''')
once("""          eof_then_live=None, slow_inconclusive=0, slow_admission_log=0, z73=False, peek_none=False, kill_ignored=False):""",
     """          eof_then_live=None, slow_inconclusive=0, slow_admission_log=0, z73=False, peek_none=False, kill_ignored=False,
          slow_exception=0, hold_log_lock=0, log_lock_s=None):""")
once('''            if watch == "exception":
                raise RuntimeError("simulado")''', '''            if watch == "exception":
                if slow_exception:
                    REAL_SLEEP(slow_exception)
                raise RuntimeError("simulado")''')
once('''    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = L.main()''', '''    if log_lock_s is not None:
        L.LOG_LOCK_S = log_lock_s
    if hold_log_lock:                    # another thread holds the log lock (a stuck write) from before the run
        held_ = threading.Event()
        def hold_():
            with L.LOG_LOCK:
                held_.set()
                REAL_SLEEP(hold_log_lock)
        threading.Thread(target=hold_, daemon=True).start()
        held_.wait(5)
    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = L.main()''')
once('''    got = lcase(**kw)''', '''    t_case = time.monotonic()
    got = lcase(**kw)
    el_case = time.monotonic() - t_case''')
once('''    if ok and name.startswith("Z69_"):''', '''    if ok and name.startswith("Z76_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = LAST["rec"].get("falha_terminal")
        ok = extra == [] and "raised RuntimeError" in lg and "port 8081 unreadable three times" not in lg
    if ok and name.startswith("Z77_"):
        extra = (round(el_case, 1), LAST["rec"].get("falha_interna"))
        ok = el_case < 15 and "log lines not written" in str(extra[1])
    if ok and name == "Z17_neto_sobra_e_nao_se_confirma":
        extra = (LAST["rec"].get("servidor_religado"), LAST["mark"], LAST["events"], LAST["rec"].get("arvore_confirmada_no_fechamento"))
        ok = extra[0] is False and extra[1] is True and "restart" not in extra[2] and extra[3] is False
    if ok and name.startswith("Z69_"):''')
once('''    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''', '''    ("Z76_excecao_da_consulta_depois_do_fim_da_saida_nao_conta", dict(watch="exception", slow_exception=1.0, eof_then_live=(0.3, 3.5)),
     (0, 1, OK0, 0, True)),
    ("Z77_trava_do_log_presa_nao_segura_a_rodada_nem_o_fechamento", dict(hold_log_lock=20, log_lock_s=0.3),
     (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''')
open(os.path.join(HERE, "testes_R24.py"), "w", encoding="utf-8").write(t)
print("testes R24 prontos")
