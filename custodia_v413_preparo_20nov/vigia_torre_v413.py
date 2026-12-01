# -*- coding: utf-8 -*-
"""O vigia da medida da Torre IALD para fechar a custódia da v413 (claude-site-custodia, 21/11/2026). Só LÊ C:\\IALD\\TORRE_IALD\\MEDIDA_ULTIMA.json
(nunca roda torre.py) a cada --intervalo segundos; quando ela é posterior a --depois e não traz DEFASADO nem FALHA, retoma a esteira
(g1.py executar --publicar: C19, C20, C21, C17C) e sai com o código dela. Sai sem retomar em --prazo (5) ou em falha de leitura (9)."""
import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

MED = Path(r"C:\IALD\TORRE_IALD\MEDIDA_ULTIMA.json")
ap = argparse.ArgumentParser()
ap.add_argument("--intervalo", type=int, default=900)
ap.add_argument("--depois", default="2026-11-21 09:43:23")
ap.add_argument("--prazo", default="2026-11-23T07:00:00")
ap.add_argument("--g1", required=True)
a = ap.parse_args()
prazo = datetime.fromisoformat(a.prazo)
while True:
    try:
        d = json.loads(MED.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print("ERRO de leitura da medida da Torre: %r" % (e,))
        sys.exit(9)
    res = d.get("resumo") or {}
    nova = str(d.get("medido_em", "")) > a.depois
    if nova and not res.get("DEFASADO") and not res.get("FALHA"):
        print("TORRE_LIMPA | medida %s | %s" % (d.get("medido_em"), res))
        r = subprocess.run([sys.executable, "-B", "-X", "utf8", a.g1, "executar", "--tail=40", "--publicar"], capture_output=True, timeout=4 * 3600)
        print(r.stdout.decode("utf-8", "replace"))
        sys.exit(0)
    if datetime.now() >= prazo:
        print("PRAZO | última medida %s | %s" % (d.get("medido_em"), res))
        sys.exit(5)
    time.sleep(a.intervalo)
