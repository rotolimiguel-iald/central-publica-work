# -*- coding: utf-8 -*-
"""O vigia da entrega da v413 à custódia (claude-site-custodia, 20/11/2026), pela ordem do operador:
«com certeza a versão não ficará pronta antes da meia noite e vc pode colocar o contador de 15 em 15 minutos só depois desse horário».

Só LÊ. Não chama modelo, não executa a custódia, não publica. Dorme até --inicio; depois, a cada --intervalo segundos, confere:
  (a) as três marcas da versão no Nós (selo com um_version novo e o um.py batendo; bloco «vNNN SELADA» no diário; HANDOFF + stdout),
      pela mesma função da G1 (custodia_g1.nos.marcas);
  (b) a entrega da gerência, escrita POR ÚLTIMO: cadeia_de_selo\\vNNN\\ENTREGA_A_CUSTODIA_vNNN.json, com custodia_pode_comecar = true e os
      sha256 do um.py, do selo e do handoff iguais aos do disco (lidos agora, por script).
Sai (e com isso acorda a sessão da custódia) só quando há o que fazer:
  0  ENTREGA_PRONTA        as três marcas e a entrega conferem: a custódia começa.
  3  MARCAS_SEM_ENTREGA    as três marcas estão lá há --carencia segundos sem a entrega: vale a regra de 23/10 («custodiar sempre que o
                           handoff aparecer»), com os padrões do handoff da custódia.
  4  ENTREGA_INCONSISTENTE a entrega existe mas não confere com o disco em três conferências seguidas.
  5  PRAZO                 passou de --prazo sem entrega.
  9  ERRO                  falha de leitura inesperada (o traceback vai no batimento).
O batimento de cada conferência vai para VIGIA_ENTREGA_<versao>.json, nesta pasta (escrita por temporário)."""
import argparse
import hashlib
import json
import os
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(CEN / "tools"))


def agora():
    return datetime.now().astimezone()


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def gravar(p, d):
    tmp = p.with_suffix(p.suffix + ".tmp")
    b = json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        raise OSError("batimento truncado")
    os.replace(tmp, p)


def conferir_entrega(versao):
    """(estado, detalhe): AUSENTE | ILEGIVEL | NAO_LIBERADA | DIVERGE | OK."""
    p = CEN / "work" / "cadeia_de_selo" / versao / ("ENTREGA_A_CUSTODIA_%s.json" % versao)
    if not p.is_file():
        return "AUSENTE", str(p)
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return "ILEGIVEL", "%s: %r" % (p.name, e)
    if d.get("versao") != versao or d.get("custodia_pode_comecar") is not True:
        return "NAO_LIBERADA", "versao=%r custodia_pode_comecar=%r" % (d.get("versao"), d.get("custodia_pode_comecar"))
    n = d.get("nos") or {}
    selo_p = NOS / "um_absoluto_selo.json"
    selo = json.loads(selo_p.read_text(encoding="utf-8"))
    medidos = {"um_py_sha256": sha(NOS / "um.py"), "selo_sha256": sha(selo_p)}
    hp = NOS / ("HANDOFF_%s_CUSTODIA.md" % versao)
    medidos["handoff_sha256"] = sha(hp) if hp.is_file() else None
    dif = ["%s: entrega %s, disco %s" % (k, str(n.get(k))[:16], str(x)[:16]) for k, x in medidos.items() if n.get(k) != x]
    if selo.get("um_version") != versao:
        dif.append("o selo do Nós diz %s" % selo.get("um_version"))
    if (selo.get("sha256") or {}).get("um.py") != medidos["um_py_sha256"]:
        dif.append("o um.py do disco não é o pino do selo")
    if dif:
        return "DIVERGE", "; ".join(dif)
    return "OK", "entrega de %s (%s) confere com o disco: um.py %s, selo %s, handoff %s" % (
        d.get("quem"), d.get("quando"), medidos["um_py_sha256"][:16], medidos["selo_sha256"][:16], (medidos["handoff_sha256"] or "-")[:16])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versao", default="v413")
    ap.add_argument("--inicio", default="2026-11-21T00:00:00", help="hora local da primeira conferência (ISO)")
    ap.add_argument("--intervalo", type=int, default=900)
    ap.add_argument("--carencia", type=int, default=1800, help="segundos com as três marcas e sem a entrega antes de acordar a custódia")
    ap.add_argument("--prazo", default="2026-11-23T00:00:00")
    a = ap.parse_args()
    from custodia_g1 import nos
    from custodia_g1.caminhos import Caminhos
    c = Caminhos()
    tz = agora().tzinfo
    inicio = datetime.fromisoformat(a.inicio).replace(tzinfo=tz)
    prazo = datetime.fromisoformat(a.prazo).replace(tzinfo=tz)
    bat_p = AQUI / ("VIGIA_ENTREGA_%s.json" % a.versao)
    bat = {"esquema": "vigia_entrega/1", "versao": a.versao, "pid": os.getpid(), "armado_em": agora().isoformat(timespec="seconds"),
           "inicio": inicio.isoformat(), "intervalo_s": a.intervalo, "carencia_s": a.carencia, "prazo": prazo.isoformat(), "conferencias": 0}
    gravar(bat_p, dict(bat, estado="DORMINDO_ATE_O_INICIO"))
    espera = (inicio - agora()).total_seconds()
    if espera > 0:
        time.sleep(espera)
    marcas_desde, diverge_seguidas = None, 0
    while True:
        t = agora()
        try:
            m = nos.marcas(c, a.versao)
            e_est, e_det = conferir_entrega(a.versao)
        except Exception:  # noqa: BLE001
            gravar(bat_p, dict(bat, estado="ERRO", hora=t.isoformat(timespec="seconds"), erro=traceback.format_exc()[-2000:]))
            print("ERRO na conferência; ver %s" % bat_p)
            return 9
        bat["conferencias"] += 1
        if m.estado == "PRONTA" and marcas_desde is None:
            marcas_desde = t
        reg = dict(bat, hora=t.isoformat(timespec="seconds"), marcas=m.estado, faltam=list(m.faltam)[:8], em_obra=list(m.em_obra_versoes or []),
                   entrega=e_est, entrega_detalhe=e_det[:600], marcas_desde=marcas_desde.isoformat(timespec="seconds") if marcas_desde else None)
        diverge_seguidas = diverge_seguidas + 1 if e_est in ("DIVERGE", "ILEGIVEL") else 0
        if m.estado == "PRONTA" and e_est == "OK":
            gravar(bat_p, dict(reg, estado="ENTREGA_PRONTA"))
            print("ENTREGA_PRONTA %s | %s" % (a.versao, e_det))
            return 0
        if diverge_seguidas >= 3:
            gravar(bat_p, dict(reg, estado="ENTREGA_INCONSISTENTE"))
            print("ENTREGA_INCONSISTENTE %s | %s" % (a.versao, e_det))
            return 4
        if m.estado == "PRONTA" and e_est == "AUSENTE" and (t - marcas_desde).total_seconds() >= a.carencia:
            gravar(bat_p, dict(reg, estado="MARCAS_SEM_ENTREGA"))
            print("MARCAS_SEM_ENTREGA %s | as três marcas desde %s, sem ENTREGA_A_CUSTODIA" % (a.versao, marcas_desde.isoformat(timespec="seconds")))
            return 3
        if t >= prazo:
            gravar(bat_p, dict(reg, estado="PRAZO"))
            print("PRAZO %s | marcas %s, entrega %s" % (a.versao, m.estado, e_est))
            return 5
        gravar(bat_p, dict(reg, estado="ESPERANDO", proxima=datetime.fromtimestamp(t.timestamp() + a.intervalo, tz).isoformat(timespec="seconds")))
        time.sleep(a.intervalo)


if __name__ == "__main__":
    sys.exit(main())
