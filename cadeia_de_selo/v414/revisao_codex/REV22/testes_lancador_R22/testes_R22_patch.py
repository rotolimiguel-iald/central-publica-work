# -*- coding: utf-8 -*-
"""c1: launcher tests of round R22, applied to testes_R21.py, written to testes_R22.py. The run double now writes into a pipe
double (a feeder thread fills a buffer; peek reports bytes and closed without blocking), as the real pipe the controller polls.
New: lines and a flood from outside the job after its end are held output, 19, with the last line and the record written
(Z68); a restop admission paused under the short lock while the closing begins: the closing waits and no stop is admitted after
its mark (Z69). Changed expectations, each for a stated reason, are marked below."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R21.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R21 (the end-of-output stamp against the ceiling decision, the ceiling at the admission of a restop, junctions; from R20)',
     '"""c1: launcher tests of round R22 (one controller polls the pipe and decides; held output observed on the pipe; the closing mark and the restop admission under one short lock; from R21)')
once('''SRCP = os.environ.get("TESTES_R21_SRC")''', '''SRCP = os.environ.get("TESTES_R22_SRC")''')
# the pipe double
once('''class Proc:''', '''class PipeDouble:
    """The program's pipe: a feeder thread runs the writer (the old readline double) into a buffer; peek never blocks."""

    def __init__(self, readline):
        self.readline, self.buf, self.closed_w, self.lock, self.started = readline, b"", False, threading.Lock(), False

    def _feed(self):
        while True:
            b = self.readline()
            with self.lock:
                if not b:
                    self.closed_w = True
                    return
                self.buf += b

    def peek(self):
        if not self.started:
            self.started = True
            threading.Thread(target=self._feed, daemon=True).start()
        with self.lock:
            return len(self.buf), (self.closed_w and not self.buf)

    def read(self, n):
        with self.lock:
            d, self.buf = self.buf[:n], self.buf[n:]
            return d


class Proc:''')
once('''        self.stdout = types.SimpleNamespace(readline=self.readline)''', '''        self.stdout = PipeDouble(self.readline)''')
once('''    L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time, monotonic=time.monotonic)
    L.threading''', '''    L.time = types.SimpleNamespace(sleep=lambda x: REAL_SLEEP(x) if x <= 0.1 else None, time=time.time, monotonic=time.monotonic)
    L.pipe_handle, L.pipe_peek, L.pipe_read = (lambda s_: s_), (lambda hp_: hp_.peek()), (lambda s_, n_: s_.read(n_))
    L.END_RETRY_S = 0
    L.threading''')
once('''        L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time, monotonic=fake_monotonic)''',
     '''        L.time = types.SimpleNamespace(sleep=lambda x: REAL_SLEEP(x) if x <= 0.1 else None, time=time.time, monotonic=fake_monotonic)''')
# the race double: the end only after what was written was drained
once('''        if getattr(self, "race_eof", False) and self.sent:
            RACE["eof"], RACE["t"] = True, RACE["ceil"] + 10''', '''        if getattr(self, "race_eof", False) and self.sent:
            while self.stdout.buf:
                REAL_SLEEP(0.005)
            RACE["eof"], RACE["t"] = True, RACE["ceil"] + 10''')
# the held-output interval is now one: the parameter that set the after-end interval sets it
once('''        L.HELD_AFTER_END_S = after_end_s''', '''        L.HELD_OUTSIDE_QUIET_S = after_end_s''')
# new parameters: a flood from outside after the end; a pause in the restop admission
once("""          slow_release=False, race_eof=False, slow_listen=0):""",
     """          slow_release=False, race_eof=False, slow_listen=0, flood_after_end=False, held_bytes=None, pause_admission=0):""")
once('''        if getattr(self, "lines_after_end", False) and self.sent:''', '''        if getattr(self, "flood", False) and self.sent:
            if self.killed.is_set():
                self.n_after = getattr(self, "n_after", 0) + 1
                if self.n_after <= 2000:
                    REAL_SLEEP(0.002)
                    return b"x" * 1999 + b"\\n"
                self.ended = True
                return b""
            REAL_SLEEP(0.05)
            return b"linha\\n"
        if getattr(self, "lines_after_end", False) and self.sent:''')
once('''        if lines_after_end:
            p.lines_after_end, p.held, p.block = True, True, False''', '''        if lines_after_end:
            p.lines_after_end, p.held, p.block = True, True, False
        if flood_after_end:
            p.flood, p.held, p.block = True, True, False''')
once('''            if watch == "came_back":
                if slow_listen:
                    REAL_SLEEP(slow_listen)
                return not s["respawn_stopped"]''', '''            if watch == "came_back":
                if slow_listen:
                    REAL_SLEEP(slow_listen)
                s["came_back_true"] = s.get("came_back_true") or not s["respawn_stopped"]
                return not s["respawn_stopped"]''')
once('''    if race_eof:                         # the reader's first clock reading after the end: before the ceiling, then a 0.5 s pause''',
     '''    if held_bytes is not None:
        L.HELD_OUTSIDE_BYTES = held_bytes
    if pause_admission:                  # the watch's first clock reading after the server came back: inside the admission
        def admission_monotonic():
            if "(watch)" in threading.current_thread().name and s.get("came_back_true") and not s.get("paused"):
                s["paused"] = True
                REAL_SLEEP(pause_admission)
            return time.monotonic()
        L.time = types.SimpleNamespace(sleep=lambda x: REAL_SLEEP(x) if x <= 0.1 else None, time=time.time, monotonic=admission_monotonic)
    if race_eof:                         # the reader's first clock reading after the end: before the ceiling, then a 0.5 s pause''')
# changed expectation, with its reason: lines that keep arriving after the job is empty come from outside the job
once('''    ("Z50_leitor_ainda_drenando_depois_do_programa_nao_e_saida_presa", dict(mode="drain", grace_now=True), (0, 1, OK0, 0, True)),''',
     '''    ("Z68_linhas_que_chegam_com_o_job_vazio_vem_de_fora_19", dict(mode="drain", grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z68_linhas_de_fora_depois_do_fim_e_19_sem_esperar_o_teto", dict(lines_after_end=True, grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z68_jorro_de_fora_depois_do_fim_conta_bytes", dict(flood_after_end=True, grace_now=True, after_end_s=600, held_bytes=100000),
     (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento", dict(watch="came_back", slow_listen=2.95, pause_admission=1.0), (0, 2, OK0, 0, True)),''')
# the program's own code may be 0 or 1 when the ceiling's end reaches it before or after it finished (stated, not hidden)
once('''for name, kw, want in CASES:
    got = lcase(**kw)''', '''FLEX_RITO = ("Z56a_", "Z60_relogio")    # the end asked by the ceiling may reach the program before or after it finished
for name, kw, want in CASES:
    got = lcase(**kw)
    if name.startswith(FLEX_RITO) and got[2]:
        got = got[:2] + ([("RITO_RC=0" if x_ == "RITO_RC=1" else x_) for x_ in got[2]],) + got[3:]''')
once('''    if ok and name.startswith("Z65_"):''', '''    if ok and name.startswith("Z68_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "held outside its job" in str(extra)
    if ok and name.startswith("Z69_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read().splitlines()
        i_stop = [k_ for k_, x_ in enumerate(lg) if "stopping it again" in x_]
        i_close = [k_ for k_, x_ in enumerate(lg) if "closing: from here no stop" in x_]
        extra = (i_stop, i_close)
        ok = len(i_stop) == 1 and len(i_close) == 1 and i_stop[0] < i_close[0]
    if ok and name.startswith("Z65_"):''')
# R22c: the launcher's log written by many threads at once (a torn line was seen in Z69 before the log lock)
once('''unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",''', '''z_log = tempfile.mkdtemp(prefix="zlog_", dir=HERE)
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
got_log = open(L_log.LOG, encoding="utf-8").read().splitlines()
pat_log = re.compile(r"^\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d:\\d\\d linha \\d+-\\d+ y{200}$")
unit("R22c_log_escrito_por_oito_threads_ao_mesmo_tempo_tem_toda_linha_inteira",
     len(got_log) == 1600 and all(pat_log.match(x_) for x_ in got_log) and not L_log.LOG_FAILED,
     (len(got_log), sum(1 for x_ in got_log if not pat_log.match(x_)), L_log.LOG_FAILED[:2]))
unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",''')
open(os.path.join(HERE, "testes_R22.py"), "w", encoding="utf-8").write(t)
print("testes R22 prontos")
