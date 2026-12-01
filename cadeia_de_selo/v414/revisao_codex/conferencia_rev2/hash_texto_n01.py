# -*- coding: utf-8 -*-
"""c1, read-only: the program's text hash (universal newlines) of the echo input, against the sealed record."""
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
E = r"C:\IALD\projetos_pyhton\IALD\result_gwtc_echo_v2.json"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
with open(E, "r", encoding="utf-8") as f:
    now = hashlib.sha256(f.read().encode("utf-8")).hexdigest()[:16]
with open(os.path.join(NOS, "um_absoluto.json"), encoding="utf-8") as f:
    was = json.load(f)["core"]["gw_echo_rite"]["may_record"]["sha16"]
with open(E, "rb") as f:
    b = f.read()
print("hash de texto hoje", now, "| gravado na v413", was, "| igual:", now == was)
print("CRLF", b.count(b"\r\n"), "| mtime", datetime.datetime.fromtimestamp(os.path.getmtime(E)).isoformat(timespec="seconds"))
for p in (r"C:\IALD\Artigo\errata - friedmann\errata_cosmologica_TGL.tex", r"C:\IALD\Artigo\BANCADA_TOE\juiz_lA\JUIZ_LA_V1_RESULT.json"):
    print("existe" if os.path.isfile(p) else "AUSENTE", os.path.basename(p))
