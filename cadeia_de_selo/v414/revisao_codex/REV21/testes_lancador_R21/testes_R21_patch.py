# -*- coding: utf-8 -*-
"""c1: launcher tests of round R21, applied to testes_R20.py, written to testes_R21.py: the stamp of the end of the output and the
ceiling decision never cross (Z65, with a clock that pauses right after the stamp is taken); a port query that crosses the
ceiling admits no stop of the server (Z66); a junction to the run folder is excluded by its resolved path (Z67)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.environ.get("TESTES_R21_SRC")      # only for the counter-proof against an earlier launcher
t = open(os.path.join(HERE, "testes_R20.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R20 (the clock before the One, no restop after the ceiling, UTF-8 probe, the compared TeX path, no abbreviated argument; from R19)',
     '"""c1: launcher tests of round R21 (the end-of-output stamp against the ceiling decision, the ceiling at the admission of a restop, junctions; from R20)')
once('''SRC = open(os.path.join(V, "rodada_v414.py"), encoding="utf-8").read()''',
     '''SRCP = os.environ.get("TESTES_R21_SRC") or os.path.join(V, "rodada_v414.py")   # another file only for a counter-proof
SRC = open(SRCP, encoding="utf-8").read()''')
once('''print("fonte testada:", os.path.join(V, "rodada_v414.py"), "sha256", hashlib.sha256(open(os.path.join(V, "rodada_v414.py"), "rb").read()).hexdigest())''',
     '''print("fonte testada:", SRCP, "sha256", hashlib.sha256(open(SRCP, "rb").read()).hexdigest())''')
once("""          slow_release=False):""", """          slow_release=False, race_eof=False, slow_listen=0):""")
# Z66: a slow port query in the run
once('''            if watch == "came_back":
                return not s["respawn_stopped"]''', '''            if watch == "came_back":
                if slow_listen:
                    REAL_SLEEP(slow_listen)
                return not s["respawn_stopped"]''')
# Z65: a clock that pauses right after the reader's stamp of the end of the output is taken
once('''        if slow_release:                 # delivering the One takes 1.5 s''', '''        if race_eof:
            p.race_eof, p.block = True, False
        if slow_release:                 # delivering the One takes 1.5 s''')
once('''        if getattr(self, "lines_after_end", False) and self.sent:''', '''        if getattr(self, "race_eof", False) and self.sent:
            RACE["eof"], RACE["t"] = True, RACE["ceil"] + 10    # the end of the output is returned; the watch's clock is past the ceiling
            self.ended = True
            return b""
        if getattr(self, "lines_after_end", False) and self.sent:''')
once('''    if no_watch:                         # the watch never runs a cycle: only the closing can see the ceiling''',
     '''    if race_eof:                         # the reader's first clock reading after the end: before the ceiling, then a 0.5 s pause
        RACE.update({"eof": False, "stamped": False, "t": 0.0, "ceil": 100.0})
        L.CEILING_S = RACE["ceil"]
        main_ = threading.main_thread()
        def fake_monotonic():
            if threading.current_thread() is main_ and RACE["eof"] and not RACE["stamped"]:
                RACE["stamped"] = True
                REAL_SLEEP(0.5)
                return RACE["ceil"] - 0.5
            return RACE["t"]
        L.time = types.SimpleNamespace(sleep=lambda x: None, time=time.time, monotonic=fake_monotonic)
    if no_watch:                         # the watch never runs a cycle: only the closing can see the ceiling''')
once('''OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]''', '''OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]
RACE = {}''')
once('''    ("Z58_manifesto_relativo_no_pedido_recusa_6",''', '''    ("Z65_fim_lido_antes_do_teto_nao_cruza_a_decisao", dict(race_eof=True), (0, 1, OK0, 0, True)),
    ("Z66_consulta_da_porta_que_cruza_o_teto_nao_admite_parada", dict(watch="came_back", slow_listen=1.5, ceiling_s=1),
     (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z58_manifesto_relativo_no_pedido_recusa_6",''')
once('''    if ok and name.startswith("Z60_relogio") or ok and name.startswith("Z61_"):''', '''    if ok and name.startswith("Z65_"):
        extra = (LAST["rec"].get("falha_terminal"), RACE.get("stamped"))
        ok = "ceiling" not in str(extra[0]) and extra[1] is True
    if ok and name.startswith("Z66_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = (LAST["rec"].get("falha_terminal"), "stopping it again" in lg)
        ok = "ceiling was reached" in str(extra[0]) and extra[1] is False
    if ok and name.startswith("Z60_relogio") or ok and name.startswith("Z61_"):''')
# Z67: a real junction to the run folder
once('''unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",''', '''import _winapi
z67 = tempfile.mkdtemp(prefix="z67_", dir=HERE)
for sub_ in ("run", "boa"):
    os.makedirs(os.path.join(z67, sub_))
    open(os.path.join(z67, sub_, "pdflatex.exe"), "wb").write(b"MZ")
_winapi.CreateJunction(os.path.join(z67, "run"), os.path.join(z67, "atalho"))
L67 = types.ModuleType("z67")
L67.__file__ = os.path.join(z67, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L67.__dict__)
L67.RUN = os.path.join(z67, "run")
path0 = os.environ.get("PATH", "")
try:
    os.environ["PATH"] = os.pathsep.join([os.path.join(z67, "atalho"), os.path.join(z67, "boa")])
    got67 = L67.trusted_exe("pdflatex")
finally:
    os.environ["PATH"] = path0
unit("Z67_juncao_para_a_pasta_da_rodada_fica_de_fora", os.path.isfile(os.path.join(z67, "atalho", "pdflatex.exe"))
     and got67 == os.path.join(z67, "boa", "pdflatex.exe"), got67)
unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",''')
open(os.path.join(HERE, "testes_R21.py"), "w", encoding="utf-8").write(t)
print("testes R21 prontos")
