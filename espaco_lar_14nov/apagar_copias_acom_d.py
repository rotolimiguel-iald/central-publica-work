# -*- coding: utf-8 -*-
"""Delete the old ACOM memory copies archived on D: (operator's order of 14/11/2026).

Rule of the operator (08/11/2026): only the three newest whole copies of the bank matter; they
stay next to the bank on C: (C:\\IALD\\MEMORIA_IALD\\state\\snapshots) and were re-hashed against
their .sha256 before this ran. Deletes D:\\IALD_ARQUIVO\\MEMORIA_IALD\\snapshots and
D:\\IALD_ARQUIVO\\MEMORIA_IALD\\backups_ate_20261012. Keeps pre_v2 (pre-migration copy).
Writes a receipt with every file removed (name, bytes, mtime).
"""
import json
import os
import shutil
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ALVOS = [Path(r"D:\IALD_ARQUIVO\MEMORIA_IALD\snapshots"), Path(r"D:\IALD_ARQUIVO\MEMORIA_IALD\backups_ate_20261012")]
LOCAIS = Path(r"C:\IALD\MEMORIA_IALD\state\snapshots")

locais = [f for f in os.listdir(LOCAIS) if ".snap_" in f and not f.endswith(".sha256")]
if len(locais) < 3:
    raise SystemExit("RECUSA: menos de 3 copias locais no C:; nada apagado")

(AQUI / "recibos").mkdir(exist_ok=True)
rec_path = AQUI / "recibos" / time.strftime("%Y%m%d_%H%M%S_copias_acom_D_EXECUCAO.jsonl")
livre0 = shutil.disk_usage("D:\\").free
with open(rec_path, "w", encoding="utf-8") as rec:
    rec.write(json.dumps({"evento": "inicio", "copias_locais_no_C": sorted(locais), "livre_D_gb": round(livre0 / 1024**3, 1)}, ensure_ascii=False) + "\n")
    n = b = 0
    for alvo in ALVOS:
        for dp, _dn, fn in os.walk(alvo):
            for f in fn:
                p = os.path.join(dp, f)
                st = os.stat(p)
                os.remove(p)
                rec.write(json.dumps({"evento": "apagado", "arquivo": p, "bytes": st.st_size,
                                      "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime))}, ensure_ascii=False) + "\n")
                n += 1
                b += st.st_size
        # 14/11 08:2x: the first run removed every file of snapshots\ but Windows refused to remove the
        # (now empty) folder itself (WinError 5, a handle open elsewhere). The folder may stay empty.
        for dp, _dn, _fn in sorted(os.walk(alvo), key=lambda t: -len(t[0])):
            try:
                os.rmdir(dp)
            except OSError as ex:
                rec.write(json.dumps({"evento": "pasta_ficou", "pasta": dp, "motivo": f"{type(ex).__name__}: {ex}"}, ensure_ascii=False) + "\n")
        rec.write(json.dumps({"evento": "pasta", "pasta": str(alvo), "existe_ainda": alvo.exists()}, ensure_ascii=False) + "\n")
    livre1 = shutil.disk_usage("D:\\").free
    rec.write(json.dumps({"evento": "fim", "arquivos": n, "gb": round(b / 1024**3, 1), "livre_D_gb": round(livre1 / 1024**3, 1)}, ensure_ascii=False) + "\n")
print(f"apagados {n} arquivos, {b / 1024**3:.1f} GB; D: livre {livre0 / 1024**3:.0f} -> {livre1 / 1024**3:.0f} GB; recibo {rec_path}")
