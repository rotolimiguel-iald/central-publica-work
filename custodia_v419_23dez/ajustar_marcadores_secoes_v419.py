# -*- coding: utf-8 -*-
r"""Ajusta DOIS marcadores literais de tools\secoes_fatias.json (bancada do site), que o artigo selado da v419 escreve com outra forma
(claude-site-custodia, 23/12/2026; o E08 parou em gerar_secoes.py: «02-beta-custo-geometrico: marcador de início achado 0 vezes»).

O que mudou no um_absoluto_pt.txt da v419 (o mesmo parágrafo, outra forma; conferido por script contra o HEAD v418 do espelho):
  02/4  início  v418: «\;α_abs^2=q^2+α_obs^2=1\;»  →  v419: o extrator tirou o «\;» e pôs parênteses nas raízes; o prefixo único é
        «α_abs^2=q^2+α_obs^2=1 ,» (1 ocorrência no arquivo); o fim «corrente luminosa $α$.» não muda.
  04/3  fim     v418: «segue OPEN.»  →  v419: «segue [OPEN].» (o artigo passou a escrever o estatuto entre colchetes); o início não muda.
A síntese, o estatuto e o motivo de cada trecho não mudam. Troca por bytes, só nas duas entradas; CRLF preservado; backup de bytes ao lado;
escrita por temporário; confere que o resto do JSON é idêntico e que os dois trechos novos são únicos e cabem no teto (4000 B).
Uso: python ajustar_marcadores_secoes_v419.py [--aplicar]"""
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CFG = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\secoes_fatias.json")
ARTIGO = Path(r"C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator\um_absoluto_pt.txt")
TETO_TRECHO = 4000


def enc(s):
    return json.dumps(s, ensure_ascii=False).encode("utf-8")


def main():
    aplicar = "--aplicar" in sys.argv
    b = CFG.read_bytes()
    print("config: %d B, sha16 %s, CRLF %s" % (len(b), hashlib.sha256(b).hexdigest()[:16], b"\r\n" in b))
    antes = json.loads(b.decode("utf-8"))
    art = ARTIGO.read_bytes()

    # 02/4: o início
    velho_ini = b'"inicio": ' + enc("\\;α_abs^2=q^2+α_obs^2=1\\;")
    novo_ini = b'"inicio": ' + enc("α_abs^2=q^2+α_obs^2=1 ,")
    assert b.count(velho_ini) == 1, "início 02/4 achado %d vezes no JSON" % b.count(velho_ini)
    nb = b.replace(velho_ini, novo_ini)

    # 04/3: o fim, só na entrada cujo início é o do LocalBreuerGap
    chave = b'"inicio": ' + enc("LocalBreuerGap (v64): a parede corrigida")
    assert nb.count(chave) == 1, "entrada 04/3 achada %d vezes" % nb.count(chave)
    i = nb.find(chave)
    velho_fim = b'"fim": ' + enc("segue OPEN.")
    j = nb.find(velho_fim, i)
    prox = nb.find(b'"inicio": ', i + len(chave))
    assert j > i and (prox < 0 or j < prox), "o fim «segue OPEN.» não está na entrada 04/3"
    novo_fim = b'"fim": ' + enc("segue [OPEN].")
    nb = nb[:j] + novo_fim + nb[j + len(velho_fim):]

    depois = json.loads(nb.decode("utf-8"))
    # o resto é idêntico: só os dois campos mudaram
    dif = []
    for fa, fd in zip(antes, depois):
        for k in fa:
            if k != "trechos" and fa[k] != fd[k]:
                dif.append((fa["slug"], k))
        for n, (ta, td) in enumerate(zip(fa["trechos"], fd["trechos"]), 1):
            for k in ta:
                if ta[k] != td[k]:
                    dif.append((fa["slug"], n, k, ta[k], td[k]))
    assert len(antes) == len(depois)
    for d in dif:
        print("mudou:", d)
    assert [d[:3] for d in dif] == [("02-beta-custo-geometrico", 4, "inicio"), ("04-o-gerador-e-o-piso-do-espectro", 3, "fim")], dif

    # os dois trechos novos no artigo da v419: início único, fim depois dele, dentro do teto
    for slug, n in (("02-beta-custo-geometrico", 4), ("04-o-gerador-e-o-piso-do-espectro", 3)):
        t = next(f for f in depois if f["slug"] == slug)["trechos"][n - 1]
        ini, fim = t["inicio"].encode("utf-8"), t["fim"].encode("utf-8")
        assert art.count(ini) == 1, "%s/%d: início %d vezes no artigo" % (slug, n, art.count(ini))
        s0 = art.find(ini)
        e0 = art.find(fim, s0 + len(ini))
        assert e0 >= 0, "%s/%d: fim ausente" % (slug, n)
        tam = e0 + len(fim) - s0
        assert tam <= TETO_TRECHO, "%s/%d: %d B" % (slug, n, tam)
        print("%s/%d: trecho de %d B nos bytes %d-%d do artigo v419" % (slug, n, tam, s0, e0 + len(fim)))

    print("novo config: %d B, sha16 %s" % (len(nb), hashlib.sha256(nb).hexdigest()[:16]))
    if not aplicar:
        print("SECO: nada gravado (use --aplicar)")
        return
    bak = CFG.with_name(CFG.name + ".bak_%s_marcadores_v419" % time.strftime("%Y%m%d_%H%M%S"))
    shutil.copy2(CFG, bak)
    assert bak.read_bytes() == b
    tmp = CFG.with_name(CFG.name + ".tmp")
    tmp.write_bytes(nb)
    assert tmp.stat().st_size == len(nb)
    os.replace(tmp, CFG)
    assert CFG.read_bytes() == nb
    print("backup:", bak.name, "| gravado:", CFG, len(nb), "B")


if __name__ == "__main__":
    main()
