# -*- coding: utf-8 -*-
"""c1: launcher tests of round R23, applied to testes_R22.py, written to testes_R23.py: no admission after the end of the output
was published (Z70); a port failure that comes after the end of the output is not counted (Z71); a slow log of the admission
does not hold the closing mark (Z72); the reviewer's interleaving of Z73 (a writer that delivers and closes right after a probe
found the pipe drained and open) ends in 0; an unconfirmed program code is written as absent (Z75). Z69 now checks the order
recorded under the short lock (the logs are written after it)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R22.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R22 (one controller polls the pipe and decides; held output observed on the pipe; the closing mark and the restop admission under one short lock; from R21)',
     '"""c1: launcher tests of round R23 (the end published under the short lock; late port failures; no writing under the lock; the held-output probe; an absent code; from R22)')
once('''SRCP = os.environ.get("TESTES_R22_SRC")''', '''SRCP = os.environ.get("TESTES_R23_SRC")''')
# the pipe double: the Z73 interleaving (after the first drained-and-open probe, the writer delivers "x\\n" and closes)
once('''    def peek(self):
        if not self.started:
            self.started = True
            threading.Thread(target=self._feed, daemon=True).start()
        with self.lock:
            return len(self.buf), (self.closed_w and not self.buf)''', '''    def peek(self):
        if not self.started:
            self.started = True
            threading.Thread(target=self._feed, daemon=True).start()
        with self.lock:
            r = len(self.buf), (self.closed_w and not self.buf)
            if getattr(self, "z73", False) and self.fed and r == (0, False) and not getattr(self, "z73_done", False):
                self.z73_done = True
                self.buf, self.closed_w = b"x\\n", True     # delivered and closed right after this probe
            return r''')
once('''            with self.lock:
                if not b:
                    self.closed_w = True
                    return
                self.buf += b''', '''            with self.lock:
                if not b:
                    self.closed_w = True
                    return
                self.buf += b
                self.fed = True''')
once('''        self.readline, self.buf, self.closed_w, self.lock, self.started = readline, b"", False, threading.Lock(), False''',
     '''        self.readline, self.buf, self.closed_w, self.lock, self.started, self.fed = readline, b"", False, threading.Lock(), False, False''')
# the run double: the end of the output, then the program lives on (Z70, Z71); the Z73 writer; a kill that does nothing (Z75)
once('''        if getattr(self, "flood", False) and self.sent:''', '''        if getattr(self, "eof_then_live", None) is not None and self.sent:
            REAL_SLEEP(self.eof_then_live[0])
            self.exit_at = time.monotonic() + self.eof_then_live[1]
            return b""                                   # the output ends; the program itself lives on
        if getattr(self, "z73_mode", False) and self.sent:
            threading.Event().wait(30)                   # writes nothing more (the pipe double delivers and closes)
            return b""
        if getattr(self, "flood", False) and self.sent:''')
once('''    def poll(self):
        if self.held and self.sent:''', '''    def poll(self):
        if getattr(self, "eof_then_live", None) is not None and self.sent:
            ex_ = getattr(self, "exit_at", None)
            if self.killed.is_set() or (ex_ is not None and time.monotonic() >= ex_):
                self.ended = True
                return 1 if self.killed.is_set() else 0
            return None
        if self.held and self.sent:''')
once("""          slow_release=False, race_eof=False, slow_listen=0, flood_after_end=False, held_bytes=None, pause_admission=0):""",
     """          slow_release=False, race_eof=False, slow_listen=0, flood_after_end=False, held_bytes=None, pause_admission=0,
          eof_then_live=None, slow_inconclusive=0, slow_admission_log=0, z73=False, peek_none=False, kill_ignored=False):""")
once('''        if flood_after_end:
            p.flood, p.held, p.block = True, True, False''', '''        if flood_after_end:
            p.flood, p.held, p.block = True, True, False
        if eof_then_live is not None:
            p.eof_then_live, p.block = eof_then_live, False
        if z73:
            p.z73_mode, p.held, p.block, p.mode = True, True, False, "z73"
            p.stdout.z73 = True
        if kill_ignored:
            p.kill = lambda: None''')
once('''            if watch == "inconclusive":
                return None''', '''            if watch == "inconclusive":
                if slow_inconclusive:
                    REAL_SLEEP(slow_inconclusive)
                return None''')
once('''    if held_bytes is not None:
        L.HELD_OUTSIDE_BYTES = held_bytes''', '''    if held_bytes is not None:
        L.HELD_OUTSIDE_BYTES = held_bytes
    if peek_none:
        L.pipe_peek = lambda hp_: None
    if kill_ignored:                     # neither the job nor the program's own handle ends it
        L.job_terminate = lambda job_: False
    if slow_admission_log:               # the log of the admission takes long: the closing mark must not wait for it
        real_log_ = L.log
        def slow_log_(msg, console=True):
            if msg.startswith("the server came back"):
                REAL_SLEEP(slow_admission_log)
            real_log_(msg, console)
        L.log = slow_log_''')
# Z69: the recorded order, not the order of the log lines
once('''    if ok and name.startswith("Z69_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read().splitlines()
        i_stop = [k_ for k_, x_ in enumerate(lg) if "stopping it again" in x_]
        i_close = [k_ for k_, x_ in enumerate(lg) if "closing: from here no stop" in x_]
        extra = (i_stop, i_close)
        ok = len(i_stop) == 1 and len(i_close) == 1 and i_stop[0] < i_close[0]''', '''    if ok and name.startswith("Z69_"):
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
        ok = extra[0] is None and "its code is absent" in str(extra[1])''')
once('''    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''', '''    ("Z70_fim_publicado_antes_de_o_servidor_voltar_nao_admite_parada", dict(watch="came_back", slow_listen=1.0, eof_then_live=(0.2, 2.5)),
     (0, 1, OK0, 0, True)),
    ("Z71_falha_da_porta_depois_do_fim_da_saida_nao_conta", dict(watch="inconclusive", slow_inconclusive=1.0, eof_then_live=(0.3, 3.5)),
     (0, 1, OK0, 0, True)),
    ("Z72_log_lento_da_admissao_nao_segura_a_marca_do_fechamento", dict(watch="came_back", slow_listen=2.95, slow_admission_log=2.0),
     (0, 2, OK0, 0, True)),
    ("Z73_entrega_e_fecha_logo_depois_da_sonda_nao_e_saida_presa", dict(z73=True, grace_now=True, after_end_s=0.01), (0, 1, OK0, 0, True)),
    ("Z75_codigo_do_programa_nao_confirmado_fica_ausente", dict(peek_none=True, kill_ignored=True, watch="came_back", slow_listen=30),
     (19, 1, ["RITO_RC=AUSENTE", "LANCADOR_RC=19"], 19, True)),
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''')
open(os.path.join(HERE, "testes_R23.py"), "w", encoding="utf-8").write(t)
print("testes R23 prontos")
