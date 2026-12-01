# -*- coding: utf-8 -*-
"""gerar_testes_v415.py -- derives the launcher test battery of v415 (testes_lancador_v415\\testes_v415.py) from the R29 battery.

The battery is the R29 one with: the v415 names (chain folder, run files, record, marker, log, page with fixed names, the author's
word «1: concordo», question 1); the PowerShell double answering the free-virtual-memory query; the v414 marker isolated in the
test folder (the real one may exist while a v414 run is going); and five new cases: virtual memory too low, virtual memory
unreadable, a v414 marker present (refused before anything is touched), LEAN_NUM_THREADS in the program's environment, and the
two new record fields on the good path."""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\testes_lancador_R29\testes_R29.py"
OUTD = os.path.join(HERE, "testes_lancador_v415")
OUT = os.path.join(OUTD, "testes_v415.py")
t = open(SRC, "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")
counts = {}


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert (c == n) if n else (c >= 1), (old[:90], c, n)
    counts[old[:60]] = c
    t = t.replace(old, new)


rep('V = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v414"', 'V = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v415"')
rep('"o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R10.md"', '"o_que_fica_claro_v415/O_QUE_FICA_CLARO_v415.md"', 0)
rep('"o_que_fica_claro_v414/O_QUE_FICA_CLARO_v414_R10_en.md"', '"o_que_fica_claro_v415/O_QUE_FICA_CLARO_v415_en.md"', 0)
rep('"o_que_fica_claro_v414\\\\O_QUE_FICA_CLARO_v414_R10.md"', '"o_que_fica_claro_v415\\\\O_QUE_FICA_CLARO_v415.md"', 0)
rep('"o_que_fica_claro_v414\\\\O_QUE_FICA_CLARO_v414_R10_en.md"', '"o_que_fica_claro_v415\\\\O_QUE_FICA_CLARO_v415_en.md"', 0)
rep('"o_que_fica_claro_v414"', '"o_que_fica_claro_v415"', 0)
for old in ("rodada_v414.py", "conferir_pos_rodada_v414.py", "CANDIDATO_v414.json", "MANIFESTO_DADO_DA_RODADA_v414.json",
            "rodada_v414_stdout.txt", "rodada_v414_stdout_tempos", "RODADA_v414_", "rodada_v414_lancador.log",
            "rodada_v414_lancador_console_"):
    if old in t:
        rep(old, old.replace("v414", "v415"), 0)
if "SERVIDOR_PARADO_PELA_RODADA_v414.json" in t:
    rep("SERVIDOR_PARADO_PELA_RODADA_v414.json", "SERVIDOR_PARADO_PELA_RODADA_v415.json", 0)
rep(".lancador_v414.lock", ".lancador_v415.lock", 0)
rep("10: concordo", "1: concordo", 0)
rep("10: não concordo", "1: não concordo", 0)
# v415 (24/11): the author's word with or without the space after «1:» (his bytes as typed); two spaces stay refused
rep('    ("forma_exata_com_quebra_de_linha", dict(fala=b"1: concordo\\r\\n"), (0, 1, OK0, 0, True)),\n',
    '    ("forma_exata_com_quebra_de_linha", dict(fala=b"1: concordo\\r\\n"), (0, 1, OK0, 0, True)),\n'
    '    ("forma_sem_o_espaco_depois_dos_dois_pontos", dict(fala=b"1:concordo"), (0, 1, OK0, 0, True)),\n'
    '    ("forma_com_dois_espacos", dict(fala=b"1:  concordo"), (6, 0, None, None, None)),\n')
rep('"pergunta": 10,', '"pergunta": 1,', 0)

# the PowerShell double answers the free-virtual-memory query; the case parameters
rep('        if "Win32_Process" in c:\n            return (1, "ERRO") if win32_fails else (0, "#0/1" if cmdline_null else "#0/0")\n',
    '        if "FreeVirtualMemory" in c:   # v415: the free virtual memory, in KiB, as the OS reports it\n'
    '            return (1, "ERRO") if free_commit_raw == "ERRO" else (0, "#%d" % (free_commit_mib * 1024))\n'
    '        if "Win32_Process" in c:\n            return (1, "ERRO") if win32_fails else (0, "#0/1" if cmdline_null else "#0/0")\n')
rep('          watch_wait_raises=None, ordem="none", watch_join_s=None):',
    '          watch_wait_raises=None, ordem="none", watch_join_s=None, free_commit_mib=260000, free_commit_raw=None, marker_v414=False):')
# the v414 marker lives in the test folder (never the real one); a case creates it
rep('    exec(compile(SRC, "lancador", "exec"), L.__dict__)\n    L.DETACH = False',
    '    exec(compile(SRC, "lancador", "exec"), L.__dict__)\n'
    '    if hasattr(L, "MARK_V414"):\n'
    '        L.MARK_V414 = os.path.join(d, "SERVIDOR_PARADO_PELA_RODADA_v414.json")\n'
    '        if marker_v414:\n'
    '            open(L.MARK_V414, "w").write("{}")\n'
    '    L.DETACH = False')
# the new cases
rep('CASES = [\n    ("caminho_bom", dict(), (0, 1, OK0, 0, True)),\n',
    'CASES = [\n    ("caminho_bom", dict(), (0, 1, OK0, 0, True)),\n'
    '    ("V15_memoria_virtual_insuficiente", dict(free_commit_mib=100000), (16, 1, None, 16, None)),\n'
    '    ("V15_memoria_virtual_ilegivel", dict(free_commit_raw="ERRO"), (16, 1, None, 16, None)),\n'
    '    ("V15_marcador_da_v414_recusa_antes_de_tocar", dict(marker_v414=True), (14, 0, None, None, None)),\n')
rep('    ok = got == want\n    extra = ""\n',
    '    ok = got == want\n    extra = ""\n'
    '    if ok and name == "caminho_bom":   # v415: the two new record fields\n'
    '        extra = (LAST["rec"].get("compiladores_lean_em_paralelo"), LAST["rec"].get("memoria_virtual_livre_mib"))\n'
    '        ok = extra == (16, 260000)\n')
t += ('\n\n# v415: the program\'s environment carries the Lean compiler limit\n'
      '_Lv = types.ModuleType("lanc_env_v415")\n_Lv.__file__ = os.path.join(tempfile.mkdtemp(prefix="v415env_", dir=HERE), "rodada_v415.py")\n'
      'exec(compile(SRC, "lancador", "exec"), _Lv.__dict__)\n'
      '_e = _Lv.run_env()\n'
      'print("OK  " if _e.get("LEAN_NUM_THREADS") == "16" and _Lv.LEAN_JOBS == 16 and _Lv.MIN_FREE_COMMIT_MIB == 16 * 9216 + 32768 else "FALHA",\n'
      '      "lancador V15_lean_num_threads_no_ambiente_do_programa", _e.get("LEAN_NUM_THREADS"))\n')
os.makedirs(OUTD, exist_ok=True)
out = t.replace("\n", nl).encode("utf-8")
open(OUT + ".tmp", "wb").write(out)
os.replace(OUT + ".tmp", OUT)
print("testes_v415.py", len(out), hashlib.sha256(out).hexdigest())
for k, v in counts.items():
    print("  %3d x %s" % (v, k))
