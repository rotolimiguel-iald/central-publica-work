# -*- coding: utf-8 -*-
# 25/11/2026: superseded. rodada_v415.py is edited directly since the review of that day (LAKE_MANIFEST points at the v415 sandbox);
# regenerating it from the v414 launcher would undo that, so this generator refuses to run.
raise SystemExit("gerar_lancador_v415.py esta' superado: o rodada_v415.py e' editado diretamente desde 25/11 (nao regenerar)")
"""gerar_lancador_v415.py -- derives the v415 launcher (rodada_v415.py) from the v414 launcher R29, the one that ran the
v414 rounds and closed them cleanly. Every change is an anchored replacement whose count is asserted; nothing else moves.

What changes, and only this:
  1. the names: v414 -> v415 (chain folder, run folder C:\\t\\k415\\rodada, candidate C:\\t\\k415\\candidato\\um.py, marker,
     log, record, page, launch chain, lock, console, temp prefixes);
  2. the page: two fixed names (O_QUE_FICA_CLARO_v415.md and _en.md), and the author's word in the fixed form «1: concordo»
     (question 1 of RESPONDER_AQUI_um_py_v415.md);
  3. LEAN_NUM_THREADS = 16 in the program's environment, recorded (measured 23/11: 48 compilers at once exhausted the
     machine's virtual memory in the first v414 run);
  4. a gate: the virtual memory free after the native server is stopped must be at least 16 x 9 GiB + 32 GiB (each Lean
     compiler commits up to 8.97 GiB, measured), recorded (code 16, the resources class, with its own message);
  5. a gate: a marker left by a v414 run (the v414 chain folder) refuses the launch (code 14, the marker class), so that a
     server stopped by an unfinished v414 run is never left behind.
usage: python -X utf8 gerar_lancador_v415.py"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\rodada_v414.py"
SRC_SHA = "ad847081bad5c111bb46af776e8aa944f7f2718fc3ec8bb5413dfc5ccbe7dab7"   # R29, the launcher of the v414 rounds
OUT = os.path.join(HERE, "rodada_v415.py")
raw = open(SRC, "rb").read()
assert hashlib.sha256(raw).hexdigest() == SRC_SHA, "the v414 launcher is not the R29 bytes"
t = raw.decode("utf-8")
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace(nl, "\n")


def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (old[:80], c, n)
    t = t.replace(old, new)


# 1. names
rep('"""rodada_v414.py -- the single complete run of v414 (contract R1, section 4.2).',
    '"""rodada_v415.py -- the single complete run of v415 (derived from the v414 launcher R29 by gerar_lancador_v415.py).')
rep("usage: python -X utf8 rodada_v414.py --revisao REVISAO_APROVADA_v414.json",
    "usage: python -X utf8 rodada_v415.py --revisao REVISAO_APROVADA_v415.json")
rep("(RODADA_v414_<id>.json)", "(RODADA_v415_<id>.json)")
rep('RUN = r"C:\\t\\k414c\\rodada"', 'RUN = r"C:\\t\\k415\\rodada"')
rep('CAND = r"C:\\t\\k414c\\candidato_r10\\um.py"      # R11 changed only the launch chain; the program is the R10 bytes',
    'CAND = r"C:\\t\\k415\\candidato\\um.py"')
rep('MARK = os.path.join(HERE, "SERVIDOR_PARADO_PELA_RODADA_v414.json")',
    'MARK = os.path.join(HERE, "SERVIDOR_PARADO_PELA_RODADA_v415.json")\n'
    'MARK_V414 = r"C:\\IALD\\Central de Patentes\\work\\cadeia_de_selo\\v414\\SERVIDOR_PARADO_PELA_RODADA_v414.json"   # a v414 run\'s marker')
rep('LOG = os.path.join(HERE, "rodada_v414_lancador.log")', 'LOG = os.path.join(HERE, "rodada_v415_lancador.log")')
rep('PAGE = [os.path.join(HERE, "o_que_fica_claro_v414", n) for n in ("O_QUE_FICA_CLARO_v414_R10.md", "O_QUE_FICA_CLARO_v414_R10_en.md")]',
    'PAGE = [os.path.join(HERE, "o_que_fica_claro_v415", n) for n in ("O_QUE_FICA_CLARO_v415.md", "O_QUE_FICA_CLARO_v415_en.md")]')
rep('CHAIN = ["CANDIDATO_v414.json", "MANIFESTO_DADO_DA_RODADA_v414.json", "rodada_v414.py", "conferir_pos_rodada_v414.py"]',
    'CHAIN = ["CANDIDATO_v415.json", "MANIFESTO_DADO_DA_RODADA_v415.json", "rodada_v415.py", "conferir_pos_rodada_v415.py"]')
rep('RUN + ".lancador_v414.lock"', 'RUN + ".lancador_v415.lock"')
rep('prefix="emjob_v414_"', 'prefix="emjob_v415_"')
rep('prefix="tex_artigo_v414_"', 'prefix="tex_artigo_v415_"')
rep('prefix="tex_v414_"', 'prefix="tex_v415_"')
rep('"rodada_v414_lancador_console_%s.txt"', '"rodada_v415_lancador_console_%s.txt"')
rep('prefix="sonda_v414_"', 'prefix="sonda_v415_"')
rep('load_json(os.path.join(HERE, "CANDIDATO_v414.json"))', 'load_json(os.path.join(HERE, "CANDIDATO_v415.json"))')
rep('load_json(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v414.json"))', 'load_json(os.path.join(HERE, "MANIFESTO_DADO_DA_RODADA_v415.json"))')
rep('now = {"CANDIDATO_v414.json": man_sha, "MANIFESTO_DADO_DA_RODADA_v414.json": data_sha,',
    'now = {"CANDIDATO_v415.json": man_sha, "MANIFESTO_DADO_DA_RODADA_v415.json": data_sha,')
rep('"rodada_v414.py": sha(os.path.join(HERE, "rodada_v414.py")),', '"rodada_v415.py": sha(os.path.join(HERE, "rodada_v415.py")),')
rep('"conferir_pos_rodada_v414.py": sha(os.path.join(HERE, "conferir_pos_rodada_v414.py"))}',
    '"conferir_pos_rodada_v415.py": sha(os.path.join(HERE, "conferir_pos_rodada_v415.py"))}')
rep('pinned.get("o_que_fica_claro_v414\\\\" + os.path.basename(p))', 'pinned.get("o_que_fica_claro_v415\\\\" + os.path.basename(p))')
rep('"RODADA_v414_%s.json"', '"RODADA_v415_%s.json"')
rep('"rodada_v414_stdout.txt"', '"rodada_v415_stdout.txt"')
rep('"rodada_v414_stdout_tempos.jsonl"', '"rodada_v415_stdout_tempos.jsonl"')

# 2. the author's word on the v415 page: question 1, fixed form «1: concordo»
rep("# the author's word: his own bytes in the fixed form «10: concordo», and a receipt that says so, pinned by hash",
    "# the author's word: his own bytes in the fixed form «1: concordo», and a receipt that says so, pinned by hash")
rep('fixed_form = fala.strip(b"\\r\\n") == "10: concordo".encode("utf-8")', 'fixed_form = re.fullmatch(rb"1: ?concordo", fala.strip(b"\\r\\n")) is not None')
rep("   # the exact bytes; only line ends around it are admitted",
    "   # the author's bytes as typed; only line ends around them are admitted, and the space after «1:» is optional")
rep('receipt.get("pergunta") == 10 and', 'receipt.get("pergunta") == 1 and')
rep("the author's answer to question 10 is not exactly «10: concordo»", "the author's answer to question 1 is not «1: concordo» (with or without the space after «1:»)")

# 3. LEAN_NUM_THREADS in the program's environment
rep('    env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})\n    return env',
    '    env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})\n'
    '    env["LEAN_NUM_THREADS"] = str(LEAN_JOBS)   # v415: at most this many Lean compilers at once (the first v414 run ran out of virtual memory with 48)\n'
    '    return env')
rep("MIN_FREE_VRAM_MIB = 27000",
    "MIN_FREE_VRAM_MIB = 27000\n"
    "LEAN_JOBS = 16                 # v415: Lean compilers at once in the program's lake builds\n"
    "MIN_FREE_COMMIT_MIB = LEAN_JOBS * 9216 + 32768   # each compiler commits up to 8.97 GiB (measured 23/11), plus a margin")

# 4. the virtual memory gate, right after the VRAM gate (the native server is already stopped there)
rep('        rec["vram_livre_mib"] = free\n        if free < MIN_FREE_VRAM_MIB:\n            refuse(16, "only %d MiB of VRAM free" % free)\n',
    '        rec["vram_livre_mib"] = free\n        if free < MIN_FREE_VRAM_MIB:\n            refuse(16, "only %d MiB of VRAM free" % free)\n'
    '        rc_m, out_m = ps("$ErrorActionPreference = \'Stop\'; try { \'#\' + [string][int64](Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory } catch { \'ERRO\'; exit 1 }")\n'
    '        if rc_m != 0 or not out_m.startswith("#") or not out_m[1:].isdigit():\n'
    '            refuse(16, "the free virtual memory could not be read (%r)" % (out_m,))\n'
    '        free_commit = int(out_m[1:]) // 1024\n'
    '        rec["memoria_virtual_livre_mib"] = free_commit\n'
    '        rec["compiladores_lean_em_paralelo"] = LEAN_JOBS\n'
    '        if free_commit < MIN_FREE_COMMIT_MIB:\n'
    '            refuse(16, "only %d MiB of virtual memory free; %d Lean compilers at once need %d MiB" % (free_commit, LEAN_JOBS, MIN_FREE_COMMIT_MIB))\n')

# 5. a marker left by a v414 run refuses the launch before anything is touched (the marker class, code 14)
rep("    if os.path.exists(MARK):\n        try:\n            MARKED.update(load_json(MARK)[1])\n",
    "    if os.path.exists(MARK_V414):\n"
    "        refuse(14, \"a marker left by a v414 run exists (%s): the native server state it records is handled first; nothing was touched\" % MARK_V414)\n"
    "    if os.path.exists(MARK):\n        try:\n            MARKED.update(load_json(MARK)[1])\n")

out = t.replace("\n", nl).encode("utf-8")
left = [ln for ln in t.splitlines() if "v414" in ln]
allowed = ("derived from the v414 launcher R29", "MARK_V414 = ", "the first v414 run ran out", "um_sonda_v414", "M._v414_inputs_before()",
           "a marker left by a v414 run")
assert len(left) == 7 and all(any(a in ln for a in allowed) for ln in left), left   # only the intended v414 mentions remain
open(OUT + ".tmp", "wb").write(out)
assert os.path.getsize(OUT + ".tmp") == len(out)
os.replace(OUT + ".tmp", OUT)
print("rodada_v415.py", len(out), hashlib.sha256(out).hexdigest())
