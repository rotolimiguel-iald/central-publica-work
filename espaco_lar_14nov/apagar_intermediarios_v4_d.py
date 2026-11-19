# -*- coding: utf-8 -*-
"""Delete the closed v4 conversion intermediates on D: (operator's rule of 14/11/2026: «concordo com a regra para
não encher de novo. pode prosseguir» — «os modelos intermediários de cada conversão podem ser apagados no fim»).

Classified by the gerencia c1 (14/11, read-only measurement; file TREINO_NATIVA_D_CLASSIFICACAO_14nov.md):
D:\\IALD\\TREINO_NATIVA\\v4\\merged (64.58 GB) and v4\\IALD-Native-v4-Qwen3.6-35B-A3B-F16.gguf (64.61 GB) are
intermediates of the v4 conversion, closed on 01/11; the final Q4_K_M lives in C:\\IALD\\models and serves on 8081.
c1's conditions, all enforced here: (a) the final's sha256 is recomputed and must match its .sha256.json receipt;
(b) the two small bake JSONs stay; (c) v4\\iald_native_v4_Qwen3.6-35B-A3B_r32 (second copy of the adapter) stays.
pesos_oficiais and campanha_recuperavel are never touched (the running training reads them). No process may
have the targets on its command line. Background I/O priority; receipt in recibos\\.
"""
import ctypes
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FINAL = Path(r"C:\IALD\models\IALD-Native-v4-Qwen3.6-35B-A3B-Q4_K_M.gguf")
RECIBO_FINAL = Path(str(FINAL) + ".sha256.json")
V4 = Path(r"D:\IALD\TREINO_NATIVA\v4")
ALVOS = [V4 / "merged", V4 / "IALD-Native-v4-Qwen3.6-35B-A3B-F16.gguf"]
FICAM = [V4 / "iald_native_v4_Qwen3.6-35B-A3B_r32", V4 / "IALD-Native-v4-Qwen3.6-35B-A3B-F16.gguf.bake_done_v4.json",
         V4 / "IALD-Native-v4-Qwen3.6-35B-A3B-F16_bake_20261101_215705.json"]
NUNCA = [Path(r"D:\IALD\TREINO_NATIVA\pesos_oficiais"), Path(r"D:\IALD\TREINO_NATIVA\campanha_recuperavel")]


def fundo():
    try:
        k = ctypes.windll.kernel32
        k.SetPriorityClass(k.GetCurrentProcess(), 0x00100000)
    except Exception:
        pass


def main():
    fundo()
    for n in NUNCA:
        for a in ALVOS:
            if a == n or n in a.parents:
                raise SystemExit(f"guarda: {a} dentro de {n}")
    rec = json.loads(RECIBO_FINAL.read_text(encoding="utf-8"))
    esperado = next((v for k, v in rec.items() if "sha256" in k.lower() and isinstance(v, str) and len(v) == 64), None)
    if not esperado:
        raise SystemExit(f"RECUSA: recibo sem sha256 legivel: {list(rec)}")
    tam = rec.get("bytes") or rec.get("size") or rec.get("tamanho")
    if tam is not None and int(tam) != FINAL.stat().st_size:
        raise SystemExit(f"RECUSA: tamanho do final {FINAL.stat().st_size} != recibo {tam}")
    cmdlines = subprocess.run(["powershell", "-NoProfile", "-Command",
                               "Get-CimInstance Win32_Process | ForEach-Object { $_.CommandLine }"],
                              capture_output=True, text=True, encoding="utf-8", errors="replace",
                              creationflags=0x08000000).stdout.lower()
    for a in ALVOS:                       # full path always; the bare name only when distinctive (the .gguf)
        if str(a).lower() in cmdlines or (a.suffix and a.name.lower() in cmdlines):
            raise SystemExit(f"RECUSA: um processo cita {a} na linha de comando")
    t0 = time.time()
    h = hashlib.sha256()
    with open(FINAL, "rb") as fp:
        for b in iter(lambda: fp.read(16 << 20), b""):
            h.update(b)
    if h.hexdigest() != esperado:
        raise SystemExit(f"RECUSA: sha256 do final {h.hexdigest()} != recibo {esperado}; nada apagado")
    print(f"final confere com o recibo ({esperado[:16]}), {time.time() - t0:.0f}s")
    (AQUI / "recibos").mkdir(exist_ok=True)
    rp = AQUI / "recibos" / time.strftime("%Y%m%d_%H%M%S_intermediarios_v4_D_EXECUCAO.jsonl")
    livre0 = shutil.disk_usage("D:\\").free
    with open(rp, "w", encoding="utf-8") as r:
        r.write(json.dumps({"evento": "inicio", "final": str(FINAL), "final_sha256": esperado,
                            "recibo_final": str(RECIBO_FINAL), "livre_D_gb": round(livre0 / 2**30, 1)},
                           ensure_ascii=False) + "\n")
        n = b = 0
        for a in ALVOS:
            if a.is_dir():
                for dp, dn, fn in os.walk(a):
                    for d_ in dn:
                        if os.path.islink(os.path.join(dp, d_)) or os.path.isjunction(os.path.join(dp, d_)):
                            raise SystemExit(f"RECUSA: elo dentro de {a}: {os.path.join(dp, d_)}")
                for dp, _dn, fn in os.walk(a):
                    for f in fn:
                        p = os.path.join(dp, f)
                        st = os.stat(p)
                        os.remove(p)
                        r.write(json.dumps({"evento": "apagado", "arquivo": p, "bytes": st.st_size,
                                            "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime))},
                                           ensure_ascii=False) + "\n")
                        n += 1
                        b += st.st_size
                shutil.rmtree(a)
            elif a.is_file():
                st = a.stat()
                os.remove(a)
                r.write(json.dumps({"evento": "apagado", "arquivo": str(a), "bytes": st.st_size,
                                    "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime))},
                                   ensure_ascii=False) + "\n")
                n += 1
                b += st.st_size
        ficaram = {str(f): f.exists() for f in FICAM}
        livre1 = shutil.disk_usage("D:\\").free
        r.write(json.dumps({"evento": "fim", "arquivos": n, "gb": round(b / 2**30, 2), "ficaram": ficaram,
                            "livre_D_gb": round(livre1 / 2**30, 1)}, ensure_ascii=False) + "\n")
    print(f"apagados {n} arquivos, {b / 2**30:.2f} GB; ficaram {ficaram}; D: livre {livre0 / 2**30:.0f} -> "
          f"{livre1 / 2**30:.0f} GB; recibo {rp}")


if __name__ == "__main__":
    sys.exit(main())
