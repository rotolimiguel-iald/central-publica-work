# -*- coding: utf-8 -*-
"""O vigia da release v413 do app (claude-site-custodia, 21/11/2026). A custódia da v413 está publicada; a medida final (C19) para só nas
pernas do app, que são do Codex do app e do operador (o pedido foi ao quadro pelo A1). Só LÊ enquanto espera; não chama modelo.
A cada --intervalo segundos confere as MESMAS marcas da G1: C20 (ACTIVE.json da memória canônica e DELIVERY_R1 da fila científica na v413),
C21 (iald_nucleo_fixo.json: a release instalada e o release_source_sha256 = o pino do selo) e o contrato jev_control_v413.json da Torre.
Quando as três fecham, retoma a esteira (g1.py executar --publicar, que entra em C19, C20, C21 e C17C) e sai com o código dela.
Sai sem retomar em --prazo (código 5) ou em falha de leitura (9). Batimento em VIGIA_APP_v413.json, nesta pasta (escrita por temporário)."""
import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
AQUI = Path(__file__).resolve().parent
REL = Path(r"C:\IALD\projetos_pyhton\IALD\canonical_releases")
sys.path.insert(0, str(CEN / "tools"))


def gravar(p, d):
    tmp = p.with_suffix(p.suffix + ".tmp")
    b = json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        raise OSError("batimento truncado")
    os.replace(tmp, p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versao", default="v413")
    ap.add_argument("--intervalo", type=int, default=900)
    ap.add_argument("--prazo", default="2026-11-23T07:00:00")
    ap.add_argument("--g1", required=True, help="o executor g1.py da sessão de custódia")
    a = ap.parse_args()
    from custodia_g1 import motor, quadro
    from custodia_g1.caminhos import Caminhos
    tz = datetime.now().astimezone().tzinfo
    prazo = datetime.fromisoformat(a.prazo).replace(tzinfo=tz)
    bat_p = AQUI / ("VIGIA_APP_%s.json" % a.versao)
    bat = {"esquema": "vigia_app/1", "versao": a.versao, "pid": os.getpid(), "armado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
           "intervalo_s": a.intervalo, "prazo": prazo.isoformat(), "conferencias": 0}
    while True:
        t = datetime.now().astimezone()
        try:
            ctx = motor.Ctx(c=Caminhos(), versao=a.versao, sessao="site", ator="claude-site-custodia")
            c20, c21 = quadro._ja_c20(ctx), quadro._ja_c21(ctx)
            jev = sorted(str(p) for p in REL.glob("%s_*/jev_control_%s.json" % (a.versao, a.versao)))
        except Exception:  # noqa: BLE001
            gravar(bat_p, dict(bat, estado="ERRO", hora=t.isoformat(timespec="seconds"), erro=traceback.format_exc()[-2000:]))
            print("ERRO na conferência; ver %s" % bat_p)
            return 9
        bat["conferencias"] += 1
        pronto = c20.estado == "APLICADO" and c21.estado in ("APLICADO", "SUPERADO") and bool(jev)
        reg = dict(bat, hora=t.isoformat(timespec="seconds"), c20=[c20.estado, c20.detalhe[:300]], c21=[c21.estado, c21.detalhe[:300]], jev=jev[:2])
        if pronto:
            gravar(bat_p, dict(reg, estado="APP_PRONTO_RETOMANDO"))
            print("APP_PRONTO %s | C20 %s | C21 %s | jev %s" % (a.versao, c20.estado, c21.estado, jev[0]))
            r = subprocess.run([sys.executable, "-B", "-X", "utf8", a.g1, "executar", "--tail=40", "--publicar"], capture_output=True, timeout=4 * 3600)
            out = r.stdout.decode("utf-8", "replace")
            print(out)
            gravar(bat_p, dict(reg, estado="RETOMADO", saida=out[-1500:]))
            return 0
        if t >= prazo:
            gravar(bat_p, dict(reg, estado="PRAZO"))
            print("PRAZO %s | C20 %s | C21 %s | jev %s" % (a.versao, c20.estado, c21.estado, bool(jev)))
            return 5
        gravar(bat_p, dict(reg, estado="ESPERANDO", proxima=datetime.fromtimestamp(t.timestamp() + a.intervalo, tz).isoformat(timespec="seconds")))
        time.sleep(a.intervalo)


if __name__ == "__main__":
    sys.exit(main())
