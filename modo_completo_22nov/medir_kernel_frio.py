# -*- coding: utf-8 -*-
"""Gerencia c1, 22/11/2026: quanto leva o `lake build` da v413 do zero, como na rodada pela interface (que nasce sem .lake/build).
Decide so' se cabe no prazo fixo do motor (3600 s no build, 1800 s no Audit). Nao lanca o um.py, nao usa a placa, so' le o Nos.
Saida planejada: apagar C:\\t\\um_ensaio_kernel_22nov, por este caminho exato, depois do recibo."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
BASE = "C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um"
FONTE = BASE + "\\Nós\\tgl_kernel"
PACOTES = BASE + "\\tgl_kernel\\.lake\\packages"
D = r"C:\t\um_ensaio_kernel_22nov"
LAKE = os.path.join(os.path.expanduser("~"), ".elan", "bin", "lake.exe")
PRAZO_BUILD, PRAZO_AUDIT, TETO = 3600, 1800, 4 * 3600

assert not os.path.exists(D), "destino ja' existe: nao sobrescrevo"
assert shutil.disk_usage("C:\\").free > 500 * 2**30, "disco sem folga"
r = subprocess.run(["robocopy", FONTE, D, "/E", "/XJ", "/XD", FONTE + r"\.lake", "/COPY:DAT", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"], capture_output=True)
assert r.returncode < 8, "copia das fontes: rc %d" % r.returncode
r = subprocess.run(["robocopy", PACOTES, D + r"\.lake\packages", "/E", "/XJ", "/COPY:DAT", "/DCOPY:T", "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"], capture_output=True)
assert r.returncode < 8, "copia dos pacotes: rc %d" % r.returncode
assert not os.path.exists(D + r"\.lake\build"), "o ensaio nao e' a frio"

MANTER = {"PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "USERPROFILE", "LOCALAPPDATA", "APPDATA", "TEMP", "TMP", "ELAN_HOME", "RUSTUP_HOME"}
env = {k: v for k, v in os.environ.items() if k.upper() in MANTER}


def passo(nome, args, prazo):
    log = AQUI / ("ensaio_kernel_frio_%s.log" % nome)
    ini = time.strftime("%Y-%m-%d %H:%M:%S")
    t0 = time.time()
    print("inicio", nome, ini, flush=True)
    with open(log, "wb") as f:
        try:
            rc = subprocess.run([LAKE] + args, cwd=D, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=TETO).returncode
        except subprocess.TimeoutExpired:
            rc = None
    s = round(time.time() - t0, 1)
    out = {"inicio": ini, "segundos": s, "rc": rc, "prazo_do_motor_s": prazo, "cabe": rc == 0 and s < prazo,
           "log": str(log), "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest()}
    print("fim", nome, out, flush=True)
    return out


res = {"o_que": "compilacao do kernel v413 a frio, isolada", "fonte": FONTE, "destino": D, "cpus": os.cpu_count(),
       "ressalva": "maquina em uso normal; na rodada B o trabalhador do pilar corre ao lado em prioridade baixa"}
res["build"] = passo("build", ["build"], PRAZO_BUILD)
if res["build"]["rc"] == 0:
    res["audit"] = passo("audit", ["env", "lean", "TGL/Audit.lean"], PRAZO_AUDIT)
res["veredito"] = ("CABE_NO_PRAZO_DO_MOTOR" if res["build"]["cabe"] and res.get("audit", {}).get("cabe")
                   else "NAO_CABE__PAREDE_DO_PRAZO_INTERNO" if res["build"]["rc"] in (0, None) and res.get("audit", {"rc": 0})["rc"] in (0, None)
                   else "NAO_MEDIDO__FALHA_DE_COMPILACAO_OU_AMBIENTE")
p = AQUI / "ENSAIO_KERNEL_FRIO.json"
p.write_bytes(json.dumps(res, ensure_ascii=False, indent=1).encode("utf-8"))
print("VEREDITO", res["veredito"], hashlib.sha256(p.read_bytes()).hexdigest()[:16], flush=True)
