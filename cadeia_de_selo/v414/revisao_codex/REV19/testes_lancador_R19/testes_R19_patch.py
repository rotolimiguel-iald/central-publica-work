# -*- coding: utf-8 -*-
"""c1: launcher tests of round R19, applied to testes_R18.py, written to testes_R19.py: the ceiling at the closing with no cycle
of the watch, and after a confirmed end while lines keep coming from outside (Z56); the program's own pdflatex lookup (Z57);
relative paths in the request and in the receipt (Z58); no absolute SystemRoot (Z59)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R18.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R18 (reader busy writing the log, ceiling during a drain, no console, absolute PowerShell; from R17)',
     '"""c1: launcher tests of round R19 (the ceiling in every state and at the closing, the program\'s own pdflatex lookup, absolute request paths, SystemRoot; from R18)')
# the run double: lines from outside after the job was ended
once('''        if mode == "slowlog" and self.sent:''', '''        if getattr(self, "lines_after_end", False) and self.sent:
            if self.killed.is_set():
                self.n_after = getattr(self, "n_after", 0) + 1
                if self.n_after <= 25:
                    REAL_SLEEP(0.2)
                    return b"linha de fora\\n"
                self.ended = True
                return b""
            REAL_SLEEP(0.05)
            return b"linha\\n"
        if mode == "slowlog" and self.sent:''')
once("""          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None, ceiling_s=None, homonym=False):""",
     """          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None, ceiling_s=None, homonym=False,
          lines_after_end=False, after_end_s=None, no_watch=False, rel_field=None, rel_fala=False, cand_tex="same"):""")
# Z58: a relative path in the receipt, or in the request
once('''               "fala": os.path.join(d, "fala.txt"), "fala_sha256": sh(fala)}, open(os.path.join(d, "recibo.json"), "w"))''',
     '''               "fala": "fala.txt" if rel_fala else os.path.join(d, "fala.txt"), "fala_sha256": sh(fala)}, open(os.path.join(d, "recibo.json"), "w"))''')
once('''    if rev_manifest == "absent":
        rev.pop("manifesto_rev")''', '''    if rev_manifest == "absent":
        rev.pop("manifesto_rev")
    if rel_field == "recibo":
        rev["palavra_do_autor"]["recibo"] = "recibo.json"
    elif rel_field:
        rev[rel_field] = os.path.basename(rev[rel_field])''')
# Z57: the double answers the program's own lookup: the same executable as the launcher's, another one, or none
# (the real lookup is tested for real below, with the PATH of the reviewer's case)
once('''        if isinstance(cmd, list) and cmd and os.path.basename(str(cmd[0])).lower() == "nvidia-smi.exe":''',
     '''        if isinstance(cmd, list) and "-I" in cmd and any("shutil.which" in str(x) for x in cmd):
            got_ = {"same": (L.trusted_exe("pdflatex") or "")[:-4] + ".EXE", "none": "",     # shutil.which spells the extension as PATHEXT does
                    "other": os.path.join(L.RUN, "rel", "pdflatex.EXE")}[cand_tex]
            return types.SimpleNamespace(returncode=0, stdout=got_.encode())
        if isinstance(cmd, list) and cmd and os.path.basename(str(cmd[0])).lower() == "nvidia-smi.exe":''')
once('''        if mode:
            p.mode, p.held, p.block = mode, True, False''', '''        if mode:
            p.mode, p.held, p.block = mode, True, False
        if lines_after_end:
            p.lines_after_end, p.held, p.block = True, True, False''')
once('''    if homonym:
        open(os.path.join(run, "pdflatex.exe"), "wb").write(b"MZ")''', '''    if homonym:
        open(os.path.join(run, "pdflatex.exe"), "wb").write(b"MZ")
    if after_end_s is not None:
        L.HELD_AFTER_END_S = after_end_s
    if no_watch:                         # the watch never runs a cycle: only the closing can see the ceiling
        class _Idle:
            def start(self):
                pass

            def join(self, t_=None):
                pass

            def is_alive(self):
                return False
        L.threading.Thread = lambda target=None, daemon=None, **k_: (_Idle() if getattr(target, "__name__", "") == "watch"
                                                                     else threading.Thread(target=target, daemon=daemon, **k_))''')
once('''    ("Z55_homonimo_do_pdflatex_na_pasta_da_rodada_recusa_11", dict(homonym=True), (11, 0, None, None, None)),''',
     '''    ("Z57_busca_do_programa_acha_outro_pdflatex_recusa_11", dict(cand_tex="other"), (11, 0, None, None, None)),
    ("Z57_busca_do_programa_nao_acha_pdflatex_recusa_11", dict(cand_tex="none"), (11, 0, None, None, None)),
    ("Z56a_teto_conferido_no_fechamento_sem_ciclo_da_vigilancia", dict(no_watch=True, ceiling_s=-1), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z56b_teto_depois_do_fim_confirmado_com_linhas_de_fora", dict(lines_after_end=True, grace_now=True, after_end_s=600, ceiling_s=1),
     (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z56c_controle_sem_teto_o_mesmo_caso_e_23", dict(lines_after_end=True, grace_now=True, after_end_s=600), (23, 1, ["RITO_RC=0", "LANCADOR_RC=23"], 23, True)),
    ("Z58_manifesto_relativo_no_pedido_recusa_6", dict(rel_field="manifesto_rev"), (6, 0, None, None, None)),
    ("Z58_parecer_relativo_no_pedido_recusa_6", dict(rel_field="parecer"), (6, 0, None, None, None)),
    ("Z58_recibo_relativo_no_pedido_recusa_6", dict(rel_field="recibo"), (6, 0, None, None, None)),
    ("Z58_fala_relativa_no_recibo_recusa_6", dict(rel_fala=True), (6, 0, None, None, None)),''')
# extra checks on the new cases: the ceiling is the reason; the refusal names the relative path
once('''    if ok and name == "caminho_bom":''', '''    if ok and name.startswith("Z56a_") or ok and name.startswith("Z56b_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "ceiling was reached" in str(extra)
    if ok and name.startswith("Z56c_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "ceiling" not in str(extra)
    if ok and name.startswith("Z58_"):
        lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
        extra = [x for x in lg.splitlines() if "is not absolute" in x][-1:]
        ok = bool(extra)
    if ok and name == "caminho_bom":''')
# Z57 for real: the program's own lookup (a real Python, in the run folder) against the launcher's absolute resolution,
# with the reviewer's case (a relative PATH entry, present inside the run folder, before the absolute one) and the plain case
once('''unit("Z55_homonimo_na_pasta_da_rodada_e_apontado", L55.helper_homonyms() == [os.path.join(z55, "run", "pdflatex.exe")], L55.helper_homonyms())''',
     '''z57 = tempfile.mkdtemp(prefix="z57_", dir=HERE)
for sub_ in (os.path.join("run", "rel"), "boa"):
    os.makedirs(os.path.join(z57, sub_))
    open(os.path.join(z57, sub_, "pdflatex.exe"), "wb").write(b"MZ")
L57 = types.ModuleType("z57")
L57.__file__ = os.path.join(z57, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L57.__dict__)
L57.RUN = os.path.join(z57, "run")
path0 = os.environ.get("PATH", "")
res57 = {}
try:
    for case_, pth_ in (("relativa_antes", ["rel", os.path.join(z57, "boa")]), ("so_absoluta", [os.path.join(z57, "boa")])):
        os.environ["PATH"] = os.pathsep.join(pth_)
        res57[case_] = (L57.trusted_exe("pdflatex"), L57.candidate_tex_exe())
finally:
    os.environ["PATH"] = path0
nc = lambda p_: os.path.normcase(p_) if p_ else p_
unit("Z57_busca_real_do_programa_com_entrada_relativa_acha_outro_e_o_portao_recusaria",
     nc(res57["relativa_antes"][0]) == nc(os.path.join(z57, "boa", "pdflatex.exe"))
     and nc(res57["relativa_antes"][1]) == nc(os.path.join(z57, "run", "rel", "pdflatex.exe")), res57["relativa_antes"])
unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",
     res57["so_absoluta"][1] is not None and nc(res57["so_absoluta"][0]) == nc(res57["so_absoluta"][1]), res57["so_absoluta"])
# Z59: no absolute SystemRoot, no PowerShell: every reading fails, the stop script is not started
sr0 = os.environ.get("SystemRoot")
os.environ["SystemRoot"] = "Windows"
try:
    L59 = types.ModuleType("z59")
    L59.__file__ = os.path.join(z55, "here", "rodada_v414.py")
    exec(compile(SRC, "lancador", "exec"), L59.__dict__)
finally:
    if sr0 is None:
        os.environ.pop("SystemRoot", None)
    else:
        os.environ["SystemRoot"] = sr0
unit("Z59_systemroot_relativo_sem_powershell_leitura_falha_e_script_nao_roda",
     L59.POWERSHELL is None and L59.ps("Get-Date") == (1, "ERRO") and L59.run_stop_script() == (None, True),
     (L59.POWERSHELL,))''')
open(os.path.join(HERE, "testes_R19.py"), "w", encoding="utf-8").write(t)
print("testes R19 prontos")
