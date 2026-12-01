# -*- coding: utf-8 -*-
"""c1: launcher tests of round R13 from R12 -- the program's exit observed apart from EOF (Z22, code 23), the limit as a
failure, the log line confirmed before the record (Z23), the run-folder lock (Z24), the atomic marker (Z25), the pinned TeX
and the frozen page (Z26). Prints the sha256 of the launcher it tests."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "testes_R13.py")
t = open(os.path.join(HERE, "testes_R12.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R12 (job object, guarded closing, run id; from R11)',
     '"""c1: launcher tests of round R13 (exit apart from EOF, confirmed log line, lock, atomic marker, pinned TeX; from R12)')
once('''SRC = open(os.path.join(V, "rodada_v414.py"), encoding="utf-8").read()''',
     '''SRC = open(os.path.join(V, "rodada_v414.py"), encoding="utf-8").read()
print("fonte testada:", os.path.join(V, "rodada_v414.py"), "sha256", hashlib.sha256(open(os.path.join(V, "rodada_v414.py"), "rb").read()).hexdigest())''')
# the Proc double: a program that exits (poll 0) while a holder keeps its output open, until the job ends the holder
once('''    def __init__(self, block):
        self.pid, self.block, self.killed, self.ended, self.sent = 4242, block, threading.Event(), False, False''',
     '''    def __init__(self, block, held=False):
        self.pid, self.block, self.killed, self.ended, self.sent, self.held = 4242, block, threading.Event(), False, False, held''')
once('''    def poll(self):
        return 1 if self.killed.is_set() else (0 if self.ended else None)''',
     '''    def poll(self):
        if self.held and self.sent:
            return 0          # the program itself already exited with 0; a holder keeps the output open
        return 1 if self.killed.is_set() else (0 if self.ended else None)''')
once('''        s["linger"] = False
        if s["proc"] is not None and s["proc"].poll() is None:
            s["proc"].killed.set()
        return True''', '''        s["linger"] = False
        if s["proc"] is not None and (s["proc"].poll() is None or s["proc"].held):   # the job ends every process in it, holders included
            s["proc"].killed.set()
        return True''')
once("""          record_fails=False, trailer_fails=False):""",
     """          record_fails=False, trailer_fails=False, held=False, grace_now=False, stdout_vanishes=False, lock_taken=False,
          marker_fails=False, page_frozen_wrong=False):""")
once('''    json.dump({"candidato_sha256": sh(b"x"), "arquivos": {n: shf(os.path.join(d, n)) for n in L.CHAIN}}, open(mrev, "w"))''',
     '''    pages = {"o_que_fica_claro_v414\\\\O_QUE_FICA_CLARO_v414_R10.md": sh(b"pt" if not page_frozen_wrong else b"outra"),
             "o_que_fica_claro_v414\\\\O_QUE_FICA_CLARO_v414_R10_en.md": sh(b"en")}
    json.dump({"candidato_sha256": sh(b"x"), "arquivos": dict({n: shf(os.path.join(d, n)) for n in L.CHAIN}, **pages)}, open(mrev, "w"))''')
once('''        s["proc"] = Proc(block=watch != "none" or stall)''', '''        s["proc"] = Proc(block=watch != "none" or stall or held, held=held)''')
once('''    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0
        if s["linger"]:
            return 1''', '''    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0
        if s["linger"]:
            return 1
        if pr.held:
            return 0 if pr.killed.is_set() else 1''')
once('''    if record_fails or trailer_fails:
        real_w = L.write_json_atomic

        def w2(p, obj):
            if record_fails:
                raise OSError("simulado")
            if trailer_fails and os.path.exists(sp_):
                os.chmod(sp_, 0o444)
            real_w(p, obj)
        L.write_json_atomic = w2''', '''    real_w = L.write_json_atomic

    def w2(p, obj):
        if marker_fails and p == L.MARK:
            raise OSError("simulado")
        if record_fails and os.path.basename(p).startswith("RODADA_v414_"):
            raise OSError("simulado")
        real_w(p, obj)
    L.write_json_atomic = w2
    if trailer_fails or stdout_vanishes:
        real_log2 = L.log

        def log3(msg):
            if msg.startswith("closing run") and os.path.exists(sp_):
                if trailer_fails:
                    os.chmod(sp_, 0o444)
                else:
                    os.remove(sp_)
            real_log2(msg)
        L.log = log3
    if grace_now:
        L.PARENT_GRACE_S = -1
    if lock_taken:
        L.take_lock = lambda: False''')
# expectations that change in R13
once('''    ("Z15_estagnacao_encerra_com_codigo_do_filho", dict(stall=True), (1, 1, ["RITO_RC=1", "LANCADOR_RC=1"], 1, True)),''',
     '''    ("Z15_estagnacao_e_falha_terminal", dict(stall=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),''')
once('''    ("Z17_neto_sobra_depois_do_programa_e_e_encerrado", dict(linger_after_end=True), (0, 1, OK0, 0, True)),''',
     '''    ("Z17_neto_sobra_depois_do_programa_e_falha_23", dict(linger_after_end=True), (23, 1, ["RITO_RC=0", "LANCADOR_RC=23"], 23, True)),''')
once('''    ("Z18_registro_nao_grava", dict(record_fails=True), (22, 1, ["RITO_RC=0", "LANCADOR_RC=22"], None, False)),
    ("Z18_linha_do_lancador_nao_grava", dict(trailer_fails=True), (22, 1, ["ok", "RITO_RC=0"], 22, None)),''',
     '''    ("Z23_registro_nao_grava_ultima_linha_corrige_para_22", dict(record_fails=True), (22, 1, ["LANCADOR_RC=0", "LANCADOR_RC=22"], None, False)),
    ("Z23_linha_do_lancador_nao_grava", dict(trailer_fails=True), (22, 1, ["ok", "RITO_RC=0"], 22, None)),
    ("Z23_log_some_antes_do_fim", dict(stdout_vanishes=True), (22, 1, None, 22, None)),
    ("Z22_pai_sai_e_neto_segura_a_saida", dict(held=True, grace_now=True), (23, 1, ["RITO_RC=0", "LANCADOR_RC=23"], 23, True)),
    ("Z22_pai_sai_neto_segura_e_job_nao_encerra", dict(held=True, grace_now=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z24_pasta_da_rodada_travada_por_outro_lancador", dict(lock_taken=True), (24, 0, None, None, None)),
    ("Z25_marcador_nao_grava_nada_e_tocado", dict(marker_fails=True), (25, 0, None, None, None)),
    ("Z26_pagina_diferente_da_congelada_na_revisao", dict(page_frozen_wrong=True), (6, 0, None, None, None)),''')
once('''# Z21 and Z20 directly''', '''# Z26: the TeX probe takes only bytes the v413 seal pins
import tempfile as _tf
L = mod("z26")
dz = _tf.mkdtemp(prefix="z26_", dir=HERE)
json.dump({"sha256": {"um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
open(os.path.join(dz, "um_absoluto_pt.tex"), "wb").write(b"B")
L.TEX = os.path.join(dz, "um_absoluto_pt.tex")
unit("Z26_tex_diferente_do_pino_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None and L.tex_works() is False and L.article_compiles() is False)
open(os.path.join(dz, "um_absoluto_pt.tex"), "wb").write(b"A")
unit("Z26_tex_igual_ao_pino_aceito", L.pinned_bytes("um_absoluto_pt.tex") == b"A")
unit("Z26_figura_nao_pinada_recusa_o_artigo", L.article_compiles() is False)
# Z24 for real: a helper process of this test holds the lock; this process is refused, then accepted after the helper ends
import subprocess as _sp
dl = _tf.mkdtemp(prefix="z24_", dir=HERE)
runp = os.path.join(dl, "rodada")
hp = os.path.join(dl, "segura_trava.py")
open(hp, "w", encoding="utf-8").write("import msvcrt, sys, time\\nfh = open(sys.argv[1] + '.lancador_v414.lock', 'a+b')\\nfh.seek(0)\\n"
                                       "msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)\\nprint('travado', flush=True)\\ntime.sleep(60)\\n")
hold = _sp.Popen([sys.executable, hp, runp], stdout=_sp.PIPE)
first = hold.stdout.readline()
L = mod("z24a")
L.RUN = runp
unit("Z24_segundo_lancador_recusado_enquanto_o_primeiro_segura", first.strip() == b"travado" and L.take_lock() is False)
hold.kill()
hold.wait()
L = mod("z24b")
L.RUN = runp
unit("Z24_trava_liberada_quando_o_primeiro_sai", L.take_lock() is True)
# Z21 and Z20 directly''')
open(P, "w", encoding="utf-8").write(t)
print("testes R13 prontos")
