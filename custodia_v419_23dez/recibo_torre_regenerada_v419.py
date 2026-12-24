# -*- coding: utf-8 -*-
r"""Recibo da regeneração do contrato da Torre IALD para a v419 (claude-site-custodia, 23/12/2026, 22:20).

Por quê: o C19 da G1 (tools\custodia_g1\quadro.py, _ap_c19) roda `torre.py gerar` só quando TORRE_<vNNN>.json não existe. Na rodada das 15:17
o contrato da v419 nasceu às 17:00:47, antes do contrato do JEV da v419 (canonical_releases\v419_*\jev_control_v419.json, pasta de 22:08):
ficou com jev.contrato.sha256 = None e jev.release = None. Com o JEV entregue pelo dono do app, a medida da Torre passou de “AUSENTE” para
“pino mudou — regenerar a Torre” (ensaio `torre.py medir` das 22:20: DEFASADO 2, só os dois pinos do JEV). `torre.py gerar` regenerou o
contrato (backup de bytes do anterior feito pelo próprio torre.py) e a medida ficou INFO 20 · OK 40.

Este script só lê e grava o recibo (temporário -> conferir -> substituir). Sem --gravar: só mostra."""
import glob
import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(r"C:\IALD\Central de Patentes\work\custodia_v419_23dez")
TORRE = Path(r"C:\IALD\TORRE_IALD")
APP = Path(r"C:\IALD\projetos_pyhton\IALD")
S = Path(r"C:\Users\rotol\AppData\Local\Temp\claude\b4ca26c934d2167f\f50b1d05-8292-4283-87ca-6534734053b5\scratchpad")
OUT = W / "RECIBO_TORRE_REGENERADA_v419.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    novo = TORRE / "TORRE_v419.json"
    bak = TORRE / "TORRE_v419.json.bak_20261223_222041"
    copia = S / "TORRE_v419_1700_copia_de_bytes.json"
    antes_txt = (S / "torre_v419_antes_do_gerar.sha256").read_text(encoding="utf-8").split()[0]
    for p in (novo, bak, copia):
        if not p.is_file():
            raise SystemExit("PARAR: ausente %s" % p)
    h_bak, h_copia, h_novo = sha(bak), sha(copia), sha(novo)
    if not (h_bak == h_copia == antes_txt):
        raise SystemExit("PARAR: o backup do torre.py não é o contrato das 17:00 (bak %s, cópia %s, antes %s)" % (h_bak[:16], h_copia[:16], antes_txt[:16]))
    a = json.loads(bak.read_bytes().decode("utf-8"))
    b = json.loads(novo.read_bytes().decode("utf-8"))
    pa, pb = a["pinos"]["pinados"], b["pinos"]["pinados"]
    mud = sorted(k for k in set(pa) | set(pb) if pa.get(k) != pb.get(k))
    if mud != ["jev.contrato.sha256", "jev.release"]:
        raise SystemExit("PARAR: os pinos que mudaram não são só os dois do JEV: %s" % mud)
    jev = sorted(glob.glob(str(APP / "canonical_releases" / "v419_*" / "jev_control_v419.json")))
    if len(jev) != 1:
        raise SystemExit("PARAR: esperado um contrato do JEV da v419, achados %d" % len(jev))
    h_jev = sha(jev[0])
    if pb["jev.contrato.sha256"] != h_jev or pb["jev.release"] != "v419":
        raise SystemExit("PARAR: o contrato novo da Torre não fixa o JEV lido do disco")
    jd = json.loads(Path(jev[0]).read_bytes().decode("utf-8"))
    med = json.loads((TORRE / "MEDIDA_ULTIMA.json").read_bytes().decode("utf-8"))
    medir_txt = S / "torre_medir_2220.txt"
    gerar_txt = S / "torre_gerar_2221.txt"
    linhas_medir = [l.strip() for l in medir_txt.read_text(encoding="utf-8").splitlines() if l.startswith("TORRE IALD") or "DEFASADO" in l]
    linha_gerar = gerar_txt.read_text(encoding="utf-8").splitlines()[0].strip()
    rec = {
        "schema": "custodia.v419.torre_regenerada.v1",
        "gravado_em": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "ator": "claude-site-custodia",
        "motivo": ("O C19 da G1 gera o contrato da Torre só quando TORRE_v419.json falta; o contrato das 17:00:47 nasceu antes do contrato do JEV "
                   "da v419 e ficou com os dois pinos do JEV em None. Com o JEV entregue (pasta de 22:08), a Torre pedia regeneração."),
        "contrato_anterior": {"arquivo": str(bak), "bytes": bak.stat().st_size, "sha256": h_bak, "gerado_em": a.get("gerado_em"),
                              "observador": a.get("observador"), "copia_de_bytes_da_custodia_sha256": h_copia},
        "ensaio_medir": {"quando": "2026-12-23 22:20", "rc": 1, "linhas": linhas_medir, "saida_sha256": sha(medir_txt)},
        "gerar": {"rc": 0, "linha": linha_gerar, "saida_sha256": sha(gerar_txt)},
        "contrato_novo": {"arquivo": str(novo), "bytes": novo.stat().st_size, "sha256": h_novo, "gerado_em": b.get("gerado_em"),
                          "observador": b.get("observador")},
        "pinos_que_mudaram": {k: {"antes": pa.get(k), "depois": pb.get(k)} for k in mud},
        "contrato_do_jev": {"arquivo": jev[0], "bytes": os.path.getsize(jev[0]), "sha256": h_jev, "release": jd.get("release"),
                            "schema": jd.get("schema")},
        "medida_ultima": {"medido_em": med.get("medido_em"), "resumo": med.get("resumo")},
        "nota": ("O rótulo observador do contrato diz “gerência (sessão f50b1d05)”; a sessão f50b1d05 é a da custódia (claude-site-custodia), "
                 "a mesma que gerou o contrato das 17:00 pelo C19. Nenhum código da Torre foi tocado."),
    }
    txt = json.dumps(rec, ensure_ascii=False, indent=1) + "\n"
    print(txt[:3000])
    if "--gravar" not in sys.argv:
        print("MODO SECO: nada gravado (use --gravar)")
        return 0
    if OUT.exists():
        raise SystemExit("PARAR: %s já existe" % OUT)
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_bytes(txt.encode("utf-8"))
    if tmp.stat().st_size != len(txt.encode("utf-8")):
        raise SystemExit("PARAR: o temporário não tem o tamanho esperado")
    os.replace(tmp, OUT)
    print("gravado %s (%d B, sha256 %s)" % (OUT, OUT.stat().st_size, sha(OUT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
