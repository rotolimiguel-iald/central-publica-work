# -*- coding: utf-8 -*-
"""c1: launcher tests of round R29, applied to testes_R28.py, written to testes_R29.py. From REV28: an interruption between the
wait for the log queue and the decision still leaves the pair, and one right before the last message leaves the exit code as
emitted (Z98); an error of the watch's own wait is accounted, and a watch that dies with no account is terminal (Z99); an
interruption before the restoration says so in the record (Z100); a name with another kind of blank before um.py is not taken
(Z101); every log line carries its process (Z102); a writer born in an interrupted start is the only writer (Z103). And the
SWEEPS: one interruption raised right before each line the launcher runs, one line per run, in the main thread (the good path,
through the exit path), in the watch thread (five scenarios) and in the caller that relaunches itself."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R28.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R28 (a log that never raises; the guarded closing; late errors of the watch; an unreadable read; um.py after a tab; from R27)',
     '"""c1: launcher tests of round R29 (the closing entered again after an error; the fixed exit code; the watch\'s account; the sweeps; from R28)')
once('''SRCP = os.environ.get("TESTES_R28_SRC")''', '''SRCP = os.environ.get("TESTES_R29_SRC")''')
once('''          flush_raises=None, writer_cannot_start=False, final_log_interrupt=False):''',
     '''          flush_raises=None, writer_cannot_start=False, final_log_interrupt=False, inject=None, via_exit=False,
          watch_wait_raises=None, ordem="none", watch_join_s=None):''')
# G: the manager's own review, accepted only with the author's order by bytes
once('''    par_p = os.path.join(d, "PARECER_CODEX_REVX.md" if parecer != "wrong_name" else "PARECER_CODEX_OUTRA.md")
    first = {"ok": "VEREDITO: APROVADO", "ressalvas": "VEREDITO: APROVADO_COM_RESSALVAS", "reprovado": "VEREDITO: REPROVADO"}.get(parecer, "VEREDITO: APROVADO")''',
     '''    MV_ = getattr(L, "MANAGER_VERDICT", "VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR")
    par_p = os.path.join(d, {"wrong_name": "PARECER_CODEX_OUTRA.md", "gerencia": "REVISAO_DA_GERENCIA_REVX.md",
                             "terceiro_no_nome_da_gerencia": "REVISAO_DA_GERENCIA_REVX.md"}.get(parecer, "PARECER_CODEX_REVX.md"))
    first = {"ok": "VEREDITO: APROVADO", "ressalvas": "VEREDITO: APROVADO_COM_RESSALVAS", "reprovado": "VEREDITO: REPROVADO",
             "gerencia": MV_, "gerencia_no_nome_do_terceiro": MV_}.get(parecer, "VEREDITO: APROVADO")''')
once('''    if rev_manifest == "absent":
        rev.pop("manifesto_rev")''', '''    if ordem != "none":                  # the author's order by bytes (a double of the pinned bytes), next to the request
        L.AUTHOR_ORDER_SHA256 = sh(b"ordem do autor (dublada no teste)")
        open(os.path.join(d, "ordem.txt"), "wb").write(b"outra fala" if ordem == "other" else b"ordem do autor (dublada no teste)")
        if ordem != "absent":
            rev["ordem_do_autor"] = "ordem.txt" if ordem == "relative" else os.path.join(d, "ordem.txt")
    if rev_manifest == "absent":
        rev.pop("manifesto_rev")''')
# the watch that never runs a cycle: its wait only returns at the closing (a thread that never ran is not a faithful double)
once('''        class _Idle:
            def start(self):
                pass

            def join(self, t_=None):
                pass

            def is_alive(self):
                return False
        L.threading.Thread = lambda target=None, daemon=None, **k_: (_Idle() if getattr(target, "__name__", "") == "watch"
                                                                     else threading.Thread(target=target, daemon=daemon, **k_))
''', '''        class _EvIdle(Ev):
            def wait(self, t=None):
                while not self.flag:
                    REAL_SLEEP(0.01)
                return True
        L.threading.Event = _EvIdle
''')
once('''    if log_failures:                     # failures of the log already counted before the decision''',
     '''    if watch_join_s is not None:         # the sweeps: a watch that is not told of the closing shows in seconds, not in 15 min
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
    if log_failures:                     # failures of the log already counted before the decision''')
once('''    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = L.main()
    except SystemExit as e:''', '''    argv, sys.argv = sys.argv, ["x", "--revisao", os.path.join(d, "rev.json")]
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
    except SystemExit as e:''')
once('''    LAST.update({"d": d, "run": run, "rec": rr, "events": s["events"], "mark": os.path.exists(L.MARK)})''',
     '''    line_code = None
    if os.path.exists(sp):
        m_ = re.search(r"(?:^|\\n)LANCADOR_RC=(\\d+) RODADA_ID=[0-9a-f]{32}\\n$", open(sp, "rb").read().decode("utf-8", "replace"))
        line_code = int(m_.group(1)) if m_ else None
    LAST.update({"d": d, "run": run, "rec": rr, "events": s["events"], "mark": os.path.exists(L.MARK), "started": s["proc"] is not None,
                 "line_code": line_code, "has_rec": bool(recs), "script": s["script"]})''')
once('''OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]''', '''INJ = {"fired": None, "lines": []}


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
    hits = [n_ + 1 for n_, x_ in enumerate(SRC.split("\\n")) if x_.strip() == text]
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


OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]''')
# the cases
once('''    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''', '''    ("Z99_erro_da_espera_da_vigilancia_e_contado_19_e_encerra", dict(watch="came_back", watch_wait_raises="now"),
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
    ("Z69_admissao_pausada_segura_a_marca_do_fechamento",''')
once('''    if ok and name.startswith("Z90_"):''', '''    if ok and name.startswith("G_revisao_da_gerencia_com_a_ordem"):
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
    if ok and name.startswith("Z90_"):''')
once('''    if ok and name == "caminho_bom":
        lg0 = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read().splitlines()[:1]
        extra = lg0
        ok = (LAST["rec"].get("encerramentos_forcados") == [] and LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa") == 0
              and bool(lg0) and "launcher started: pid" in lg0[0])       # Z97''',
     '''    if ok and name == "caminho_bom":
        lg0 = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read().splitlines()[:1]
        extra = (lg0, LAST["rec"].get("fim_da_vigilancia"), LAST["rec"].get("restauracao"), LAST["rec"].get("fechamento_completo"),
                 LAST["rec"].get("revisao_por"), LAST["rec"].get("ordem_do_autor_sha256"))
        ok = (LAST["rec"].get("encerramentos_forcados") == [] and LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa") == 0
              and bool(lg0) and "launcher started: pid" in lg0[0]       # Z97
              and extra[1:] == ("normal", "feita", True, "terceiro", None))   # R29: the watch's account, the restoration, the whole closing, who reviewed''')
# R22c: a line of the log now carries the PID of the process that wrote it (an earlier launcher has none)
once('''pat_log = re.compile(r"^\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d:\\d\\d linha \\d+-\\d+ y{200}$")''',
     '''pat_log = re.compile(r"^\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d:\\d\\d (\\[\\d+\\] )?linha \\d+-\\d+ y{200}$")''')
# the units and the sweeps, before the probe of the real machine
once('''# the read-only probe of the real machine
L = mod("probe11")''', r'''# --- R29 ---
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
L = mod("probe11")''')
open(os.path.join(HERE, "testes_R29.py"), "w", encoding="utf-8").write(t)
print("testes R29 prontos")
