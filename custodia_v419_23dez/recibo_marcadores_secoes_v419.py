# -*- coding: utf-8 -*-
r"""Recibo do ajuste dos dois marcadores de tools\secoes_fatias.json (bancada do site, fora do git), aplicado em 23/12/2026 às 14:59 por
ajustar_marcadores_secoes_v419.py (claude-site-custodia). Só lê e confere: o arquivo de hoje contra o backup de bytes, por parse, tem de
diferir exatamente nos dois campos (02-beta-custo-geometrico trecho 4 «inicio»; 04-o-gerador-e-o-piso-do-espectro trecho 3 «fim»); os dois
trechos novos têm início único no artigo PT selado da v419 e cabem no teto de 4000 B. Com --gravar escreve RECIBO_MARCADORES_SECOES_v419.json
ao lado (temporário -> conferir -> substituir; nunca sobrescreve)."""
import hashlib
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CFG = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\secoes_fatias.json")
BAK = CFG.with_name("secoes_fatias.json.bak_20261223_145953_marcadores_v419")
ARTIGO = Path(r"C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator\um_absoluto_pt.txt")
SCRIPT = Path(__file__).with_name("ajustar_marcadores_secoes_v419.py")
SAIDA = Path(__file__).with_name("RECIBO_MARCADORES_SECOES_v419.json")
TETO_TRECHO = 4000
ESPERADO = [("02-beta-custo-geometrico", 4, "inicio"), ("04-o-gerador-e-o-piso-do-espectro", 3, "fim")]
REVISOR = ("gerência c1 (sessão “Programa terminal da TGL um.py continuação”), mensagem de 23/12/2026, perto das 15h10; distinta do "
           "script e da sessão que fizeram o ajuste")


def ficha(p):
    b = Path(p).read_bytes()
    return {"arquivo": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "crlf": b"\r\n" in b}


def main():
    gravar = "--gravar" in sys.argv
    antes = json.loads(BAK.read_bytes().decode("utf-8"))
    depois = json.loads(CFG.read_bytes().decode("utf-8"))
    assert len(antes) == len(depois)
    dif = []
    for fa, fd in zip(antes, depois):
        assert fa["slug"] == fd["slug"]
        for k in set(fa) | set(fd):
            if k != "trechos" and fa.get(k) != fd.get(k):
                dif.append({"slug": fa["slug"], "campo": k})
        assert len(fa["trechos"]) == len(fd["trechos"])
        for n, (ta, td) in enumerate(zip(fa["trechos"], fd["trechos"]), 1):
            for k in set(ta) | set(td):
                if ta.get(k) != td.get(k):
                    dif.append({"slug": fa["slug"], "trecho": n, "campo": k, "antes": ta.get(k), "depois": td.get(k)})
    assert [(d.get("slug"), d.get("trecho"), d.get("campo")) for d in dif] == ESPERADO, dif
    art = ARTIGO.read_bytes()
    trechos = []
    for slug, n, _ in ESPERADO:
        t = next(f for f in depois if f["slug"] == slug)["trechos"][n - 1]
        ini, fim = t["inicio"].encode("utf-8"), t["fim"].encode("utf-8")
        assert art.count(ini) == 1, (slug, n, art.count(ini))
        s0 = art.find(ini)
        e0 = art.find(fim, s0 + len(ini))
        assert e0 >= 0, (slug, n)
        tam = e0 + len(fim) - s0
        assert tam <= TETO_TRECHO, (slug, n, tam)
        trechos.append({"slug": slug, "trecho": n, "bytes_do_trecho_no_artigo": tam, "posicao": [s0, e0 + len(fim)]})
    rec = {
        "schema": "iald.custodia.recibo_ajuste_fora_do_git/v1",
        "versao": "v419",
        "quem": "claude-site-custodia",
        "quando_aplicado": "2026-12-23 14:59:53 (carimbo do backup)",
        "motivo": ("o E08 parou em gerar_secoes.py (run v419_20261223_145702): «02-beta-custo-geometrico: marcador de início achado 0 vezes» "
                   "no um_absoluto_pt.txt da v419; o artigo selado mudou só a forma (o extrator tirou o «\\;» e pôs parênteses nas raízes; o "
                   "estatuto passou a vir entre colchetes); a síntese, o estatuto e o motivo de cada trecho não mudam"),
        "script": ficha(SCRIPT),
        "config_antes_backup": ficha(BAK),
        "config_depois": ficha(CFG),
        "artigo_pt_v419": ficha(ARTIGO),
        "diferencas": dif,
        "trechos_novos": trechos,
        "teto_do_trecho_bytes": TETO_TRECHO,
        "rerun_g1": "run v419_20261223_150000: E08 ok (106,4 s), E08B NA, E09 ok, código 5",
        "revisor": REVISOR,
        "nota_do_revisor": ("os bytes_medidos (618/1335) do arquivo já estavam defasados na v418 e o gerador não os lê; fora deste push"),
        "git": "fora do git (bancada do site); este recibo é o registro",
    }
    txt = json.dumps(rec, ensure_ascii=False, indent=1)
    print(txt)
    if not gravar:
        print("SECO: nada gravado (use --gravar)")
        return
    if SAIDA.exists():
        sys.exit("já existe, não sobrescrevo: %s" % SAIDA)
    tmp = SAIDA.with_name(SAIDA.name + ".tmp")
    tmp.write_bytes(txt.encode("utf-8"))
    assert tmp.stat().st_size == len(txt.encode("utf-8"))
    os.replace(tmp, SAIDA)
    print("gravado:", SAIDA, SAIDA.stat().st_size, "B, sha256", hashlib.sha256(SAIDA.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
