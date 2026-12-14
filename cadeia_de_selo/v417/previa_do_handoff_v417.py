# -*- coding: utf-8 -*-
"""previa_do_handoff_v417.py -- runs the handoff composer in its conference mode (no --executar: it writes nothing) and saves beside
this file, in previa_handoff\\, the three texts it composed (the handoff, the lineage block and the design addendum), so that the
manager reads them BEFORE the composer writes them in Nos. Nothing is written in Nos.
usage: python -B -X utf8 previa_do_handoff_v417.py --bn-dispensado <fala>"""
import hashlib
import runpy
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
assert "--executar" not in sys.argv and "--ensaio" not in sys.argv
comp = HERE / "montar_handoff_e_linhagem_v417.py"
sys.argv = [str(comp)] + sys.argv[1:]
g = {}
try:
    g = runpy.run_path(str(comp), run_name="__main__")
    rc = 0
except SystemExit as e:
    rc = e.code
    import __main__  # noqa: F401
    # run_path returns nothing when the script exits by sys.exit: the globals are read from the frame of the exception
    tb = e.__traceback__
    while tb.tb_next is not None:
        tb = tb.tb_next
    g = tb.tb_frame.f_globals
print("composer exit code:", rc)
E = HERE / "previa_handoff"
E.mkdir(exist_ok=True)
for nome, chave in (("HANDOFF_v417_CUSTODIA_PREVIA.md", "handoff"), ("LINHAGEM_v417_PREVIA.md", "linhagem"), ("ADENDO_DESENHO_v417_PREVIA.md", "adendo")):
    b = g[chave].encode("utf-8")
    tmp = E / (nome + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    tmp.replace(E / nome)
    print(nome, len(b), hashlib.sha256(b).hexdigest()[:16])
