# -*- coding: utf-8 -*-
"""c1: launcher tests of round R12 from R11 -- the job object replaces taskkill (doubles here; the real test is
teste_job_real.py), the closing is guarded (Z17, Z18), the trailer carries the run id bound to the record (Z19), Z21."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "testes_R12.py")
t = open(P, encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R11', '"""c1: launcher tests of round R12 (job object, guarded closing, run id; from R11)')
once("""          stall=False, script_timeout=False, win32_fails=False):""",
     """          stall=False, script_timeout=False, win32_fails=False, task_unknown=False, job_create_fails=False, job_assign_fails=False,
          terminate_fails=False, terminate_raises=False, linger_after_end=False, restore_raises=False, raise_after_rc=False,
          record_fails=False, trailer_fails=False):""")
once("""            if s["task_stopped"]:
                if task_unreadable:
                    return 1, "ERRO"
                return 0, "#Running" if task_stuck else "#Ready\"""",
     """            if s["task_stopped"]:
                if task_unreadable:
                    return 1, "ERRO"
                if task_unknown:
                    return 0, "#Unknown"
                return 0, "#Running" if task_stuck else "#Ready\"""")
once("""        if isinstance(cmd, list) and cmd and cmd[0] == "taskkill":
            s["taskkill"] += 1
            if kill_fails:
                return types.SimpleNamespace(returncode=1, stdout=b"")
            s["proc"].killed.set()
""", "")
once('''    L.threading = types.SimpleNamespace(Event=Ev, Thread=threading.Thread)''',
     '''    L.threading = types.SimpleNamespace(Event=Ev, Thread=threading.Thread)
    s["linger"] = False

    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0
        if s["linger"]:
            return 1
        return 0 if pr.poll() is not None else 1

    def j_terminate(job):
        if terminate_raises:
            raise OSError("simulado")
        if terminate_fails:
            s["linger"] = True
            return False
        s["linger"] = False
        if s["proc"] is not None and s["proc"].poll() is None:
            s["proc"].killed.set()
        return True

    def wait_then_linger():
        r = Proc.wait(s["proc"])
        if linger_after_end and not s.get("lingered"):
            s["lingered"], s["linger"] = True, True
        return r

    def popen2(*a, **k):
        p = popen(*a, **k)
        p.wait = wait_then_linger
        return p

    L.subprocess.Popen = popen2
    L.job_create = lambda: None if job_create_fails else "JOB"
    L.job_assign = lambda job, proc: not job_assign_fails
    L.job_active, L.job_terminate, L.job_close = j_active, j_terminate, (lambda job: True)
    if restore_raises:
        def boom():
            raise OSError("simulado")
        L.start_server = boom
    if raise_after_rc:
        real_log = L.log

        def log2(msg):
            if msg.startswith("run ended"):
                raise RuntimeError("simulado depois do rc")
            real_log(msg)
        L.log = log2
    sp_ = os.path.join(run, "rodada_v414_stdout.txt")
    if record_fails or trailer_fails:
        real_w = L.write_json_atomic

        def w2(p, obj):
            if record_fails:
                raise OSError("simulado")
            if trailer_fails and os.path.exists(sp_):
                os.chmod(sp_, 0o444)
            real_w(p, obj)
        L.write_json_atomic = w2''')
once('''    sp = os.path.join(run, "rodada_v414_stdout.txt")
    tail = open(sp, encoding="utf-8").read().rstrip("\\n").splitlines()[-2:] if os.path.exists(sp) else None
    recs = sorted(n for n in os.listdir(d) if n.startswith("RODADA_v414_"))
    rcf = json.load(open(os.path.join(d, recs[-1]), encoding="utf-8")).get("rc_final_do_lancador") if recs else None
    return rc, s["script"], tail, rcf''',
     '''    sp = os.path.join(run, "rodada_v414_stdout.txt")
    recs = sorted(n for n in os.listdir(d) if n.startswith("RODADA_v414_") and n.endswith(".json"))
    rr = json.load(open(os.path.join(d, recs[-1]), encoding="utf-8")) if recs else {}
    rcf = rr.get("rc_final_do_lancador") if recs else None
    tail, bound = None, None
    if os.path.exists(sp):
        os.chmod(sp, 0o666)
        b = open(sp, "rb").read()
        lines = b.decode("utf-8").rstrip("\\n").splitlines()
        tail = [re.sub(r" RODADA_ID=[0-9a-f]{32}$", "", x) for x in lines[-2:]]
        m = re.search(r"LANCADOR_RC=\\d+ RODADA_ID=([0-9a-f]{32})\\n$", b.decode("utf-8"))
        if m:
            body = b[:b.rstrip(b"\\n").rfind(b"\\n") + 1]
            bound = (rr.get("rodada_id") == m.group(1) and recs[-1] == "RODADA_v414_%s.json" % m.group(1)
                     and rr.get("stdout_sha256_sem_linha_do_lancador") == sh(body))
    return rc, s["script"], tail, rcf, bound''')
once("import json\n", "import json\nimport re\n")
# expectations: append the binding flag (True when a launcher line exists, else None)
import re as _re
lines = t.split("\n")
for i, ln in enumerate(lines):
    m = _re.match(r'^(    \(".*", dict\(.*\), \((\d+), (\d+), (.+), (None|\d+))\)\),$', ln)
    if m:
        tail = m.group(4)
        lines[i] = m.group(1) + (", True" if ("LANCADOR_RC" in tail or tail == "OK0") else ", None") + ")),"
t = "\n".join(lines)
once('''     (19, 0, ["RITO_RC=1", "LANCADOR_RC=19"], 19)),''', '''     (19, 0, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),''')
once('''    ("Z15_estagnacao_com_taskkill_falho_e_terminal", dict(stall=True, kill_fails=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),''',
     '''    ("Z17_estagnacao_com_terminate_falho_e_terminal", dict(stall=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_terminate_falho_na_vigilancia", dict(watch="inconclusive", terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_excecao_no_terminate", dict(watch="came_back", respawn_path=OTHER, terminate_raises=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z17_neto_sobra_depois_do_programa_e_e_encerrado", dict(linger_after_end=True), (0, 1, OK0, 0, True)),
    ("Z17_neto_sobra_e_nao_se_confirma", dict(linger_after_end=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z18_restauracao_lanca_excecao", dict(restore_raises=True), (18, 1, ["RITO_RC=0", "LANCADOR_RC=18"], 18, True)),
    ("Z18_excecao_depois_do_rc_zero", dict(raise_after_rc=True), (21, 1, ["RITO_RC=0", "LANCADOR_RC=21"], 21, True)),
    ("Z18_registro_nao_grava", dict(record_fails=True), (22, 1, ["RITO_RC=0", "LANCADOR_RC=22"], None, False)),
    ("Z18_linha_do_lancador_nao_grava", dict(trailer_fails=True), (22, 1, ["ok", "RITO_RC=0"], 22, None)),
    ("Z21_estado_unknown_da_tarefa_recusa", dict(task_unknown=True), (15, 0, None, 15, None)),
    ("job_nao_criado_recusa_antes_do_programa", dict(job_create_fails=True), (20, 1, None, 20, None)),
    ("programa_fora_do_job_e_encerrado_antes_do_um", dict(job_assign_fails=True), (20, 1, ["LANCADOR_RC=20"], 20, True)),''')
once('''# Z07: every query reads a failure as None, and an empty answer is not a failure''',
     '''# Z21 and Z20 directly
L = mod("z21")
L.ps = lambda c, timeout=120: (0, "#Unknown")
unit("Z21_task_state_unknown_e_None", L.task_state() is None, L.task_state())
SRC_MAIN = SRC[SRC.index("def main():"):]
unit("Z20_main_sem_json_load_de_arquivo_aberto", "json.load(open(" not in SRC_MAIN, SRC_MAIN.count("json.load(open("))
unit("Z17_sem_taskkill_no_lancador", "taskkill" not in SRC.replace("no taskkill", ""), SRC.count("taskkill"))
# Z07: every query reads a failure as None, and an empty answer is not a failure''')
once('''for out, want in (((1, "ERRO"), None), ((0, "#Ready"), "Ready"), ((0, "#ABSENT"), "ABSENT"), ((0, "Running"), None)):''',
     '''for out, want in (((1, "ERRO"), None), ((0, "#Ready"), "Ready"), ((0, "#ABSENT"), "ABSENT"), ((0, "Running"), None), ((0, "#Unknown"), None)):''')
open(P, "w", encoding="utf-8").write(t)
print("testes R12 prontos")
