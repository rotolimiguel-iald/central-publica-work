# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/gravar_pino_bateria_v413.py (sem `python -c` no executor): grava, ao lado da bateria da v415, o pino que o bn_v415.sh confere (bateria e PINO_UM_PY, por sha256).
"""uso: python -I -B -X utf8 gravar_pino_bateria_v415.py <BATERIA_VINCULO_v415.json> <PINO_UM_PY_v415.json> <PINOS_BATERIA_v415.json>   (o terceiro e' NOVO: nao sobrescreve)"""
import hashlib
import json
import sys

sys.dont_write_bytecode = True
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
if len(sys.argv) != 4:
    raise SystemExit(__doc__)
b, p, o = sys.argv[1:4]
with open(o, "x", encoding="utf-8") as f:
    f.write(json.dumps({"bateria": {"path": b, "sha256": h(b)}, "pino_um_py": {"path": p, "sha256": h(p)},
                        "nota": "pino ao lado da bateria da v415, gravado quando o bn_v415.sh a gerou (gerador pinado em PINOS_BN: gerar_bateria_r3_4.py; esboco R3.6)"}, indent=1))
print("pino gravado:", o)
