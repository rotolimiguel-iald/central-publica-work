# -*- coding: utf-8 -*-
"""c1: launcher tests of round R18, applied to testes_R17.py, written to testes_R18.py: a reader busy writing the log is not
held output (Z50); the ceiling holds during a drain (Z53); importing and relaunching with no console at all (Z54); PowerShell by
its absolute path and the detached launcher in its own folder (Z55)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R17.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R17 (draining reader, held outside, relaunch directory and console; from R16)',
     '"""c1: launcher tests of round R18 (reader busy writing the log, ceiling during a drain, no console, absolute PowerShell; from R17)')
# the slow-log mode: the program gone, the job empty; the reader gets lines at once, but writing one to the log takes 3 s
once('''        if mode == "outside" and self.sent:''', '''        if mode == "slowlog" and self.sent:
            self.drained = getattr(self, "drained", 0) + 1
            if self.drained == 1:
                return b"linha lenta\\n"
            self.ended = True
            return b""
        if mode == "outside" and self.sent:''')
once("""          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None):""",
     """          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None, ceiling_s=None):""")
once('''    if grace_now:
        L.PARENT_GRACE_S = -1
        L.HELD_AFTER_END_S = -1
        L.HELD_OUTSIDE_QUIET_S = 1''', '''    if grace_now:
        L.PARENT_GRACE_S = -1
        L.HELD_AFTER_END_S = -1
        L.HELD_OUTSIDE_QUIET_S = 1
    if ceiling_s is not None:
        L.CEILING_S = ceiling_s
    if mode == "slowlog":              # writing the slow line to the run's stdout takes 3 s (the reader is not on the pipe)
        real_open = open
        class _SlowOut:
            def __init__(self, f):
                self.f = f
            def write(self, b):
                if b == b"linha lenta\\n":
                    REAL_SLEEP(3)
                return self.f.write(b)
            def __getattr__(self, k):
                return getattr(self.f, k)
        def open2(p, *a, **k):
            f = real_open(p, *a, **k)
            return _SlowOut(f) if str(p).endswith("rodada_v414_stdout.txt") and (a[:1] == ("wb",) or k.get("mode") == "wb") else f
        L.open = open2''')
once('''    ("Z50_saida_presa_fora_do_job_e_19_depois_do_intervalo_quieto", dict(mode="outside", grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),''',
     '''    ("Z50_saida_presa_fora_do_job_e_19_depois_do_intervalo_quieto", dict(mode="outside", grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z50b_leitor_gravando_o_log_nao_e_saida_presa", dict(mode="slowlog", grace_now=True), (0, 1, OK0, 0, True)),
    ("Z53_teto_vale_durante_a_drenagem", dict(mode="drain", grace_now=True, ceiling_s=1), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),''')
# Z47 now: the absolute request path; the detached launcher runs in its own folder (Z55)
once('''unit("Z47_relancamento_mantem_a_pasta_do_chamador_e_o_pedido_absoluto",
     seen.get("cwd") == os.getcwd() and req[-2:] == ["--revisao", os.path.abspath("pedido_relativo.json")], (seen.get("cwd"), req[-2:]))''',
     '''unit("Z47_Z55_relancamento_com_o_pedido_absoluto_e_na_pasta_do_proprio_lancador",
     seen.get("cwd") == L.HERE and req[-2:] == ["--revisao", os.path.abspath("pedido_relativo.json")], (seen.get("cwd"), req[-2:]))
unit("Z55_powershell_por_caminho_absoluto_do_sistema", os.path.isabs(L.POWERSHELL) and os.path.isfile(L.POWERSHELL)
     and L.POWERSHELL.lower().endswith(r"system32\\windowspowershell\\v1.0\\powershell.exe"), L.POWERSHELL)
# Z54: importing the launcher and relaunching it with no console at all
out_s = sys.stdout
sys.stdout = None
try:
    try:
        L54 = types.ModuleType("z54")
        L54.__file__ = os.path.join(HERE, "z54.py")
        exec(compile(SRC, "lancador", "exec"), L54.__dict__)
        L54.subprocess = types.SimpleNamespace(Popen=lambda args, **k: types.SimpleNamespace(pid=998), DEVNULL=None, STDOUT=None)
        argv1 = sys.argv
        sys.argv = ["rodada_v414.py", "--revisao", "p.json"]
        env0 = os.environ.pop("RODADA_V414_DESPRENDIDA", None)
        try:
            r54 = L54.main()
        finally:
            sys.argv = argv1
            if env0 is not None:
                os.environ["RODADA_V414_DESPRENDIDA"] = env0
        ok54 = r54 == 30
    except Exception as e54:
        ok54 = repr(e54)
finally:
    sys.stdout = out_s
unit("Z54_importar_e_relancar_sem_console_nenhum", ok54 is True, ok54)''')
# R18b: nvidia-smi is called by its absolute path; a homonym of a helper in the run folder is refused with 11
once('''        if isinstance(cmd, list) and cmd and cmd[0] == "nvidia-smi":''',
     '''        if isinstance(cmd, list) and cmd and os.path.basename(str(cmd[0])).lower() == "nvidia-smi.exe":''')
once("""          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None, ceiling_s=None):""",
     """          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None, ceiling_s=None, homonym=False):""")
once('''    if ceiling_s is not None:
        L.CEILING_S = ceiling_s''', '''    if ceiling_s is not None:
        L.CEILING_S = ceiling_s
    if homonym:
        open(os.path.join(run, "pdflatex.exe"), "wb").write(b"MZ")''')
once('''    ("Z53_teto_vale_durante_a_drenagem",''', '''    ("Z55_homonimo_do_pdflatex_na_pasta_da_rodada_recusa_11", dict(homonym=True), (11, 0, None, None, None)),
    ("Z53_teto_vale_durante_a_drenagem",''')
once('''unit("Z54_importar_e_relancar_sem_console_nenhum", ok54 is True, ok54)''', '''unit("Z54_importar_e_relancar_sem_console_nenhum", ok54 is True, ok54)
# Z55: the helpers come only from absolute PATH directories, never the current, the launcher's or the run folder
z55 = tempfile.mkdtemp(prefix="z55_", dir=HERE)
for sub_ in ("cwd", "here", "run", "boa"):
    os.makedirs(os.path.join(z55, sub_))
    open(os.path.join(z55, sub_, "pdflatex.exe"), "wb").write(b"MZ")
L55 = types.ModuleType("z55")
L55.__file__ = os.path.join(z55, "here", "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L55.__dict__)
L55.RUN = os.path.join(z55, "run")
path0, cwd0 = os.environ.get("PATH", ""), os.getcwd()
os.environ["PATH"] = os.pathsep.join(["cwd", os.path.join(z55, "cwd"), os.path.join(z55, "here"), os.path.join(z55, "run"), "",
                                      os.path.join(z55, "boa")])
os.chdir(os.path.join(z55, "cwd"))
try:
    got55 = L55.trusted_exe("pdflatex")
    none55 = L55.trusted_exe("nao_existe_no_path")
finally:
    os.chdir(cwd0)
    os.environ["PATH"] = path0
unit("Z55_auxiliar_so_de_diretorio_absoluto_do_PATH", got55 == os.path.join(z55, "boa", "pdflatex.exe") and none55 is None, (got55, none55))
unit("Z55_homonimo_na_pasta_da_rodada_e_apontado", L55.helper_homonyms() == [os.path.join(z55, "run", "pdflatex.exe")], L55.helper_homonyms())''')
open(os.path.join(HERE, "testes_R18.py"), "w", encoding="utf-8").write(t)
print("testes R18 prontos")
