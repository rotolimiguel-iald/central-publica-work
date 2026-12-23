# -*- coding: utf-8 -*-
"""Espera as quatro marcas da v419 no Nós (só leitura; nada é executado nem publicado).

Marcas: o selo do Nós em v419; o bloco «v419 SELADA» em MEMORIA_DA_LINHAGEM.md; HANDOFF_v419_CUSTODIA.md; rodada_v419_stdout.txt.
Confere a cada 120 s. Quando as quatro aparecem, espera 90 s (a gerência pode estar terminando de escrever), confere de novo,
roda o vigia do G1 (`custodiar.py vigiar --json`, só leitura) e sai com 0. Sai com 3 depois de 14 h sem as quatro.
Cada mudança de estado vai para a saída (uma linha), para o registro."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
CEN = Path(r"C:\IALD\Central de Patentes")
V = "v419"
PASSO = 120
TETO = 14 * 3600


def marcas():
    m = {}
    try:
        s = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
        m["selo"] = s.get("um_version") == V
    except Exception as e:  # noqa: BLE001 - leitura no meio de uma gravação: tenta de novo no próximo passo
        m["selo"] = "ilegivel:%s" % type(e).__name__
    try:
        m["linhagem"] = ("%s SELADA" % V) in (NOS / "MEMORIA_DA_LINHAGEM.md").read_text(encoding="utf-8", errors="replace")
    except Exception as e:  # noqa: BLE001
        m["linhagem"] = "ilegivel:%s" % type(e).__name__
    m["handoff"] = (NOS / ("HANDOFF_%s_CUSTODIA.md" % V)).is_file()
    m["stdout"] = (NOS / ("rodada_%s_stdout.txt" % V)).is_file()
    return m


def todas(m):
    return all(x is True for x in m.values())


def main():
    t0 = time.time()
    antes = None
    while True:
        m = marcas()
        if m != antes:
            print("%s marcas %s" % (time.strftime("%d/%m %H:%M:%S"), json.dumps(m, ensure_ascii=False)), flush=True)
            antes = m
        if todas(m):
            time.sleep(90)
            m2 = marcas()
            if todas(m2):
                r = subprocess.run([r"C:\Python314\python.exe", "-X", "utf8", str(CEN / "tools" / "custodiar.py"), "vigiar", "--versao", V,
                                    "--sessao", "site da Central", "--ator", "claude-site-custodia", "--json"],
                                   cwd=str(CEN), capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=1800)
                try:
                    d = json.loads(r.stdout)
                    print("%s AS QUATRO MARCAS: vigia rc %d, estado %s, pendentes %s" % (
                        time.strftime("%d/%m %H:%M:%S"), r.returncode, d.get("estado"), (d.get("plano") or {}).get("pendentes")), flush=True)
                except Exception:  # noqa: BLE001
                    print("%s AS QUATRO MARCAS: vigia rc %d (saída não é JSON): %s %s" % (
                        time.strftime("%d/%m %H:%M:%S"), r.returncode, r.stdout[-400:], r.stderr[-400:]), flush=True)
                return 0
        if time.time() - t0 > TETO:
            print("%s TETO de 14 h sem as quatro marcas: %s" % (time.strftime("%d/%m %H:%M:%S"), json.dumps(m, ensure_ascii=False)), flush=True)
            return 3
        time.sleep(PASSO)


if __name__ == "__main__":
    sys.exit(main())
