# -*- coding: utf-8 -*-
"""Vigia da custódia da v412 (claude-site-custodia, 18/11/2026). Só lê: a cada 15 min roda `custodiar.py vigiar --json` e sai com
código 0 quando o selo do Nós for v412 e as três marcas estiverem PRONTA (selo com um.py batendo; «v412 SELADA» no diário da linhagem;
HANDOFF_v412_CUSTODIA.md). Sai com 3 depois de 96 h sem as marcas. Não executa nem publica nada: a execução é da sessão que o lançou."""
import json, subprocess, sys, time
from datetime import datetime

CEN = r"C:\IALD\Central de Patentes"
ALVO = sys.argv[1] if len(sys.argv) > 1 else "v412"
LOG = CEN + r"\work\custodia_G1\esperar_%s.log" % ALVO
fim = time.time() + 96 * 3600


def log(m):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write("%s %s\n" % (datetime.now().isoformat(timespec="seconds"), m))


log("vigia iniciado para %s" % ALVO)
while time.time() < fim:
    try:
        r = subprocess.run([r"C:\Python314\python.exe", "-X", "utf8", CEN + r"\tools\custodiar.py", "vigiar", "--json"],
                           cwd=CEN, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        d = json.loads(r.stdout)
        estado = "selo=%s marcas=%s em_obra=%s" % (d.get("selo"), d.get("marcas"), d.get("em_obra"))
        if d.get("selo") == ALVO and d.get("versao") == ALVO and d.get("marcas") == "PRONTA":
            log("DISPAROU: " + estado)
            print("PRONTA", ALVO, estado, d.get("hora"))
            sys.exit(0)
        log(estado)
    except Exception as e:  # noqa: BLE001
        log("falha de leitura (segue vigiando): %r" % (e,))
    time.sleep(900)
log("96 h sem as três marcas de %s" % ALVO)
print("TEMPO ESGOTADO", ALVO)
sys.exit(3)
