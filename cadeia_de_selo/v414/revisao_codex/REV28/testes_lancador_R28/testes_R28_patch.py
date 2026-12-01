# -*- coding: utf-8 -*-
"""c1: launcher tests of round R28, applied to testes_R27.py, written to testes_R28.py. From REV27: an interruption while
queueing the last message, after the pair, leaves the exit code as decided (Z94); an interruption in the wait for the log queue
before the decision still leaves the pair (Z94); um.py after a tab is found, with the gate's own expression (Z96); the launcher
logs its start as its first line (Z97). From the manager's own reading: a log writer that cannot start does not break the run
or its pair, and a dead writer is started again (R28A); a late error of the watch outside the query is not counted (R28B); bytes
a poll showed that cannot be read are an unreadable pipe, 19 with the pair (R28C)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R27.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R27 (the caller\'s 30 after Popen; the decided code kept; all log failures; the control that raises; late query errors; from R26)',
     '"""c1: launcher tests of round R28 (a log that never raises; the guarded closing; late errors of the watch; an unreadable read; um.py after a tab; from R27)')
once('''SRCP = os.environ.get("TESTES_R27_SRC")''', '''SRCP = os.environ.get("TESTES_R28_SRC")''')
once("""          kbd_exception=False, log_failures=0, ctl_raises=False):""",
     """          kbd_exception=False, log_failures=0, ctl_raises=False, watch_sleep_raises=False, read_fails=False,
          flush_raises=None, writer_cannot_start=False, final_log_interrupt=False):""")
once('''    if log_failures:                     # failures of the log already counted before the decision''',
     '''    if watch_sleep_raises:               # an error of the watch outside its query: its 5 s pause between attempts raises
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
    if log_failures:                     # failures of the log already counted before the decision''')
once('''    except SystemExit as e:
        rc = e.code
    finally:
        sys.argv = argv''', '''    except SystemExit as e:
        rc = e.code
    except BaseException as e_main:     # an earlier launcher (counter-proof) could let an error out of main
        rc = "erro para fora de main: %r" % (e_main,)
    finally:
        sys.argv = argv''')
once('''FLEX_RITO = ("Z56a_", "Z60_relogio")''', '''FLEX_RITO = ("Z56a_", "Z60_relogio", "R28C_")''')
once('''    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''', '''    ("Z94_interrupcao_na_mensagem_final_depois_do_par_conserva_o_codigo", dict(final_log_interrupt=True), (0, 1, OK0, 0, True)),
    ("Z94_interrupcao_na_espera_da_fila_antes_da_decisao_ainda_grava_o_par", dict(flush_raises="interrupt"),
     (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("R28D_espera_da_fila_que_lanca_no_fechamento_ainda_grava_o_par", dict(flush_raises="runtime"), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("R28A_escritor_do_log_nao_nasce_e_a_rodada_fecha_com_21_e_o_par", dict(writer_cannot_start=True), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("R28B_erro_tardio_da_vigilancia_fora_da_consulta_nao_conta", dict(watch="inconclusive", slow_inconclusive=1.0, eof_then_live=(0.3, 3.5),
                                                                       watch_sleep_raises=True), (0, 1, OK0, 0, True)),
    ("R28C_leitura_do_pipe_falha_e_19_com_o_par", dict(read_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''')
once('''    if ok and name.startswith("Z90_"):''', '''    if ok and name.startswith("R28A_"):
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
    if ok and name.startswith("Z90_"):''')
# Z97: the launcher's first line of the log is its own start
once('''    if ok and name == "caminho_bom":
        ok = LAST["rec"].get("encerramentos_forcados") == [] and LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa") == 0''',
     '''    if ok and name == "caminho_bom":
        lg0 = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read().splitlines()[:1]
        extra = lg0
        ok = (LAST["rec"].get("encerramentos_forcados") == [] and LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa") == 0
              and bool(lg0) and "launcher started: pid" in lg0[0])       # Z97''')
# units: log never raises; a dead writer is started again; the gate's expression for another run (Z96)
once('''unit("Z55_powershell_por_caminho_absoluto_do_sistema",''', '''La = types.ModuleType("r28a")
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
casos96 = [("python.exe um.py", True), ("python.exe\\tum.py", True), ('python.exe "C:\\\\x\\\\um.py" --a', True), ("python.exe C:/x/um.py", True),
           ("python.exe um.py\\targ", True), ("python.exe forum.py", False), ("python.exe um.pyc", False), ("python.exe C:\\\\x\\\\sum.py", False)]
got96 = None if rx96 is None else [bool(re.search(rx96, s_)) for s_, _ in casos96]
unit("Z96_um_py_depois_de_tabulacao_e_achado_e_nomes_parecidos_nao", got96 == [w_ for _, w_ in casos96], (rx96, got96))
unit("Z55_powershell_por_caminho_absoluto_do_sistema",''')
open(os.path.join(HERE, "testes_R28.py"), "w", encoding="utf-8").write(t)
print("testes R28 prontos")
