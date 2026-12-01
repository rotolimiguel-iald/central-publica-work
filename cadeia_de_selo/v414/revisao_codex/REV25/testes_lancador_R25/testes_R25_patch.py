# -*- coding: utf-8 -*-
"""c1: launcher tests of round R25, applied to testes_R24.py, written to testes_R25.py: the log's own file open held for 20 s
(inside the writer, after it took the line) holds neither the controller nor the closing: the run closes in bounded time with 21
and its pair, the unwritten lines counted (Z79). The Z77 case of R24 held a log lock that no longer exists (one writer thread
now) and is replaced by this one. The eight-thread log test now waits for the queue before reading the file."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R24.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R24 (a late query exception; a held log lock; an unconfirmed tree at the closing; from R23)',
     '"""c1: launcher tests of round R25 (the log written by its own thread from a queue; a stuck open of the log file; from R24)')
once('''SRCP = os.environ.get("TESTES_R24_SRC")''', '''SRCP = os.environ.get("TESTES_R25_SRC")''')
once("""          slow_exception=0, hold_log_lock=0, log_lock_s=None):""",
     """          slow_exception=0, hold_log_lock=0, log_lock_s=None, stuck_log_open=0, log_flush_s=None):""")
once('''    if log_lock_s is not None:
        L.LOG_LOCK_S = log_lock_s''', '''    if log_lock_s is not None:
        L.LOG_LOCK_S = log_lock_s
    if log_flush_s is not None:
        L.LOG_FLUSH_S = L.LOG_RELAUNCH_FLUSH_S = log_flush_s
    if stuck_log_open:                   # the writer's open of the launcher's log file is held (a stuck disk)
        real_open_ = open
        stuck_ = {"done": False}
        def open_log_(p_, *a_, **k_):
            if str(p_) == str(L.LOG) and not stuck_["done"]:
                stuck_["done"] = True
                REAL_SLEEP(stuck_log_open)
            return real_open_(p_, *a_, **k_)
        L.open = open_log_''')
once('''    ("Z77_trava_do_log_presa_nao_segura_a_rodada_nem_o_fechamento", dict(hold_log_lock=20, log_lock_s=0.3),
     (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),''',
     '''    ("Z79_abertura_do_log_presa_nao_segura_o_controle_nem_o_fechamento", dict(stuck_log_open=20, log_flush_s=0.5),
     (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),''')
once('''    if ok and name.startswith("Z77_"):
        extra = (round(el_case, 1), LAST["rec"].get("falha_interna"))
        ok = el_case < 15 and "log lines not written" in str(extra[1])''', '''    if ok and name.startswith("Z79_"):
        extra = (round(el_case, 1), LAST["rec"].get("falha_interna"))
        ok = el_case < 15 and "log lines not written" in str(extra[1])''')
once('''for th_ in ths_:
    th_.join()
got_log = open(L_log.LOG, encoding="utf-8").read().splitlines()''', '''for th_ in ths_:
    th_.join()
flushed_log = L_log.log_flush(30) if hasattr(L_log, "log_flush") else True     # an earlier launcher (counter-proof) writes synchronously
got_log = open(L_log.LOG, encoding="utf-8").read().splitlines()''')
once('''     len(got_log) == 1600 and all(pat_log.match(x_) for x_ in got_log) and not L_log.LOG_FAILED,''',
     '''     flushed_log and len(got_log) == 1600 and all(pat_log.match(x_) for x_ in got_log) and not L_log.LOG_FAILED,''')
# the log doubles take whatever the launcher's log takes (R25 adds to_file= for the console-only last line)
once('''        def log2(msg):''', '''        def log2(msg, *a_, **k_):''')
once('''            real_log(msg)''', '''            real_log(msg, *a_, **k_)''')
once('''        def log3(msg):''', '''        def log3(msg, *a_, **k_):''')
once('''            real_log2(msg)''', '''            real_log2(msg, *a_, **k_)''')
once('''        def slow_log_(msg, console=True):''', '''        def slow_log_(msg, *a_, **k_):''')
once('''            real_log_(msg, console)''', '''            real_log_(msg, *a_, **k_)''')
open(os.path.join(HERE, "testes_R25.py"), "w", encoding="utf-8").write(t)
print("testes R25 prontos")
