# -*- coding: utf-8 -*-
"""c1: launcher tests of round R20, applied to testes_R19.py, written to testes_R20.py: the clock before a slow release of the
One (Z60); no restop after the ceiling (Z61); the program's own lookup through a non-ASCII folder (Z62); the compared path all
the way through the TeX preflight (Z63); no abbreviated argument, and the relaunch rebuilt from what was parsed (Z64)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R19.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R19 (the ceiling in every state and at the closing, the program\'s own pdflatex lookup, absolute request paths, SystemRoot; from R18)',
     '"""c1: launcher tests of round R20 (the clock before the One, no restop after the ceiling, UTF-8 probe, the compared TeX path, no abbreviated argument; from R19)')
# the TeX helpers now take the compared path
once('''    L.tex_works, L.article_compiles = (lambda: True), (lambda: True)''', '''    L.tex_works, L.article_compiles = (lambda *a: True), (lambda *a: True)''')
once('''unit("Z26_tex_diferente_do_pino_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None and L.tex_works() is False and L.article_compiles() is False)''',
     '''unit("Z26_tex_diferente_do_pino_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None and L.tex_works("x") is False and L.article_compiles("x") is False)''')
once('''unit("Z26_figura_nao_pinada_recusa_o_artigo", L.article_compiles() is False)''', '''unit("Z26_figura_nao_pinada_recusa_o_artigo", L.article_compiles("x") is False)''')
once('''"| opcoes do TeX:", L.tex_options())''', '''"| opcoes do TeX:", L.tex_options(L.trusted_exe("pdflatex")))''')
# Z60: a slow release of the One counts toward the ceiling
once("""          lines_after_end=False, after_end_s=None, no_watch=False, rel_field=None, rel_fala=False, cand_tex="same"):""",
     """          lines_after_end=False, after_end_s=None, no_watch=False, rel_field=None, rel_fala=False, cand_tex="same",
          slow_release=False):""")
once('''        if lines_after_end:
            p.lines_after_end, p.held, p.block = True, True, False''', '''        if lines_after_end:
            p.lines_after_end, p.held, p.block = True, True, False
        if slow_release:                 # delivering the One takes 1.5 s
            p.stdin = types.SimpleNamespace(write=lambda b: REAL_SLEEP(1.5), close=lambda: None)''')
once('''    ("Z58_manifesto_relativo_no_pedido_recusa_6",''', '''    ("Z60_relogio_antes_da_liberacao_do_um", dict(no_watch=True, slow_release=True, ceiling_s=1), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),
    ("Z60_controle_sem_liberacao_lenta_nao_marca_o_teto", dict(no_watch=True, ceiling_s=1), (0, 1, OK0, 0, True)),
    ("Z61_teto_encerra_o_job_sem_nova_parada_do_servidor", dict(watch="came_back", ceiling_s=0), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z58_manifesto_relativo_no_pedido_recusa_6",''')
once('''    if ok and name.startswith("Z56a_") or ok and name.startswith("Z56b_"):''',
     '''    if ok and name.startswith("Z60_relogio") or ok and name.startswith("Z61_"):
        extra = LAST["rec"].get("falha_terminal")
        ok = "ceiling was reached" in str(extra) and "restart" in LAST["events"]
        if name.startswith("Z61_"):
            lg = open(os.path.join(LAST["d"], "rodada_v414_lancador.log"), encoding="utf-8").read()
            ok = ok and "stopping it again" not in lg
    if ok and name.startswith("Z56a_") or ok and name.startswith("Z56b_"):''')
# Z64: an abbreviated argument starts nothing; --revisao=<relative> is rebuilt absolute
once('''unit("Z55_powershell_por_caminho_absoluto_do_sistema",''', '''res64 = {}
for case_, argv_ in (("abreviado", ["rodada_v414.py", "--rev", "pedido.json"]), ("com_igual", ["rodada_v414.py", "--revisao=pedido.json"]),
                     ("sem_argumento", ["rodada_v414.py"]), ("ajuda", ["rodada_v414.py", "-h"])):
    seen.clear()
    sys.argv, sys.stdout = argv_, _NoWrite()
    _NoWrite.wrote = []
    try:
        res64[case_] = (L.relaunch_detached(), list(seen.get("args", []))[-2:], list(_NoWrite.wrote))
    finally:
        sys.argv, sys.stdout = argv0, out0
unit("Z64_argumento_abreviado_nao_inicia_nada_27", res64["abreviado"][:2] == (27, []) and res64["abreviado"][2] == [], res64["abreviado"])
unit("Z64_revisao_com_igual_vira_absoluto", res64["com_igual"][:2] == (30, ["--revisao", os.path.abspath("pedido.json")]), res64["com_igual"])
unit("Z64_sem_argumento_e_ajuda_nao_iniciam_nem_imprimem", all(res64[k_][:2] == (27, []) and res64[k_][2] == [] for k_ in ("sem_argumento", "ajuda")),
     (res64["sem_argumento"], res64["ajuda"]))
unit("Z55_powershell_por_caminho_absoluto_do_sistema",''')
# Z62 for real: a non-ASCII folder on the PATH; Z63: the compared path in the identification and in the command
once('''unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",''', '''z62 = tempfile.mkdtemp(prefix="z62_", dir=HERE)
d62 = os.path.join(z62, "Café ação")
os.makedirs(d62)
os.makedirs(os.path.join(z62, "run"))
open(os.path.join(d62, "pdflatex.exe"), "wb").write(b"MZ")
L62 = types.ModuleType("z62")
L62.__file__ = os.path.join(z62, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L62.__dict__)
L62.RUN = os.path.join(z62, "run")
path0 = os.environ.get("PATH", "")
try:
    os.environ["PATH"] = d62
    res62 = (L62.trusted_exe("pdflatex"), L62.candidate_tex_exe())
finally:
    os.environ["PATH"] = path0
unit("Z62_busca_real_por_pasta_com_acento_chega_inteira_em_utf8", res62[1] is not None and nc(res62[0]) == nc(res62[1]) and "Café ação" in res62[1], res62)
L63 = types.ModuleType("z63")
L63.__file__ = os.path.join(z62, "rodada_v414.py")
exec(compile(SRC, "lancador", "exec"), L63.__dict__)
seen63, alt63 = [], iter([r"C:\\B\\pdflatex.exe"] * 10)
L63.trusted_exe = lambda n: next(alt63)          # a resolver whose answer changes: never consulted by the preflight helpers
L63.subprocess = types.SimpleNamespace(run=lambda cmd, **k: (seen63.append(cmd[0]), types.SimpleNamespace(returncode=0, stdout=b"MiKTeX-pdfTeX", stderr=b""))[1],
                                       TimeoutExpired=subprocess.TimeoutExpired)
cmd63 = L63.tex_cmd("t.tex", r"C:\\A\\pdflatex.exe")
unit("Z63_identificacao_e_passe_usam_o_caminho_comparado", cmd63[0] == r"C:\\A\\pdflatex.exe" and seen63 == [r"C:\\A\\pdflatex.exe"], (cmd63, seen63))
unit("Z57_busca_real_do_programa_so_com_entrada_absoluta_acha_o_mesmo",''')
open(os.path.join(HERE, "testes_R20.py"), "w", encoding="utf-8").write(t)
print("testes R20 prontos")
