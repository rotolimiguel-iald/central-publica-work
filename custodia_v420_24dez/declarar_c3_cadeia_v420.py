# -*- coding: utf-8 -*-
"""A declaração do C3 da v420 (work\\custodia_G1\\decisoes\\CADEIA_DE_SELO_FORA_DA_FAIXA_v420.json), no molde da v419.

Tudo o que a declaração cita é lido aqui, por script: o candidato do C3, o exame, os hashes, as contagens e as datas.
Uso: declarar_c3_cadeia_v420.py           (ensaio: imprime a declaração, não grava)
     declarar_c3_cadeia_v420.py --gravar  (grava por temporário; recusa se o arquivo já existir)
"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v420_24dez"
CAD = CEN / "work" / "cadeia_de_selo" / "v420"
CAND = W / "C3_CADEIA_FORA_DA_FAIXA_v420_candidato.json"
EXAME = W / "exame_c3_cadeia_v420.json"
DEC_V419 = CEN / "work" / "custodia_G1" / "decisoes" / "CADEIA_DE_SELO_FORA_DA_FAIXA_v419.json"
DST = CEN / "work" / "custodia_G1" / "decisoes" / "CADEIA_DE_SELO_FORA_DA_FAIXA_v420.json"
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v420_CUSTODIA.md")
OC = CEN / "vault" / "originals_copy"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def n_br(x):
    return "{:,}".format(x).replace(",", ".")


def main():
    cand = json.loads(CAND.read_text(encoding="utf-8"))
    ex = json.loads(EXAME.read_text(encoding="utf-8"))
    lst = sorted(cand["lista"])
    h = hashlib.sha256("\n".join(lst).encode("utf-8")).hexdigest()
    assert h == cand["lista_sha256"] == ex["lista_sha256"], "lista_sha256 diverge"
    assert len(lst) == cand["arquivos_no_cofre"] == ex["arquivos_no_cofre"], "contagem diverge"
    assert not ex["faltam_no_disco"], "há arquivo da lista fora do disco"
    hand = HANDOFF.read_text(encoding="utf-8")
    assert sha(HANDOFF)[:16] == ex["handoff_sha16"], "o handoff mudou desde o exame"
    v419 = json.loads(DEC_V419.read_text(encoding="utf-8"))
    pp = ex["por_pasta"]

    # 172 = 169 medidos pelo handoff + os escritos depois do recibo do handoff (data de criação no disco)
    no_disco = [p for p in CAD.rglob("*") if p.is_file()]
    rec = CAD / "RECIBO_HANDOFF_v420.json"
    t_rec = rec.stat().st_birthtime
    depois = sorted((p for p in no_disco if p.stat().st_birthtime >= t_rec), key=lambda p: p.stat().st_birthtime)
    # regravado por temporário depois do recibo (nasce de novo no disco), mas que já existia: o .bak_ do mesmo segundo é o estado anterior dele
    reescritos = [p for p in depois if any(abs(b.stat().st_birthtime - p.stat().st_birthtime) < 5
                                           for b in p.parent.glob(p.name + ".bak_*") if b.is_file())]
    novos = [p for p in depois if p not in reescritos]
    assert len(no_disco) == ex["na_pasta_da_cadeia"]
    assert "tem 169 arquivos" in hand, "o handoff não diz 169"
    reconc = len(no_disco) - len(novos) == 169

    # o nome ensaio_arvore nos cofres anteriores
    hist = {}
    for v in ("v413", "v415", "v416", "v417", "v418", "v419"):
        d = OC / ("um_unificado_" + v) / ("cadeia_de_selo_" + v)
        if d.is_dir():
            hist[v] = sum(1 for p in d.rglob("*") if p.is_file() and "ensaio_arvore" in p.relative_to(d).parts)
    com_ensaio = [v for v, n in hist.items() if n]

    mods = sorted(x[len("integradas/"):] for x in lst if x.startswith("integradas/"))
    limpas = sorted(x[len("limpas/"):] for x in lst if x.startswith("limpas/"))
    assert mods == limpas and len(mods) == 3
    fora = ex["fora_da_copia"]["por"]
    baks = [k[len("(primeiro nivel) "):] for k in fora if k.startswith("(primeiro nivel) ") and ".bak_" in k]
    k_ = fora["kernel"]
    va = ex["instantaneo_vazio"]
    assert va["manifesto_sha16"] == va["handoff_cita"]
    ea = pp["ensaio_arvore"]
    assert "`ensaio_arvore` (%d arq., %s B)" % (ea["arquivos"], n_br(ea["bytes"])) in hand, "o handoff não cita o ensaio_arvore com a mesma contagem"

    import datetime as _dt
    hm = lambda p: _dt.datetime.fromtimestamp(p.stat().st_birthtime).strftime("%H:%M:%S")
    if reconc:
        frase_169 = ("A pasta da cadeia tem hoje %d arquivos: os 169 que o handoff mediu “antes de gravar o handoff e o recibo desta ferramenta” "
                     "(HANDOFF_v420_CUSTODIA.md, sha16 %s, parágrafo do tamanho da pasta) e %d escritos depois, em 24/12/2026: %s; %s foi regravado "
                     "por temporário às %s e já existia (o .bak_ do mesmo segundo é o estado anterior dele). ") % (
            len(no_disco), ex["handoff_sha16"], len(novos), "; ".join("%s (%s)" % (p.relative_to(CAD).as_posix(), hm(p)) for p in novos),
            ", ".join(p.relative_to(CAD).as_posix() for p in reescritos), ", ".join(hm(p) for p in reescritos))
    else:
        frase_169 = ("A pasta da cadeia tem hoje %d arquivos; o handoff mediu 169 antes de gravar a si e ao recibo; a diferença não se reconcilia "
                     "pela data de criação (%d escritos depois do recibo, %d deles regravados). ") % (len(no_disco), len(depois), len(reescritos))

    exame = [
        "A pergunta da guarda: diretório de ensaio novo entrando calado? Resposta do exame: não. A lista tem %d arquivos (%s bytes; o maior, %s, tem %s bytes), "
        "todos no disco; o candidato do C3 (C3_CADEIA_FORA_DA_FAIXA_v420_candidato.json, sha16 %s) e o exame (exame_c3_cadeia_v420.json, sha16 %s, do script "
        "exame_c3_cadeia_v420.py, na pasta de trabalho da custódia da v420) conferem a contagem e o sha256 da lista." % (
            len(lst), n_br(ex["bytes"]), ex["maior"]["rel"], n_br(ex["maior"]["bytes"]), sha(CAND)[:16], sha(EXAME)[:16]),
        "A razão (%.3f) cai pelo lado contrário ao da v419. A v419 trouxe três instantâneos congelados das PRs (5.873 arquivos) e 310 módulos integrados e "
        "310 limpos (CADEIA_DE_SELO_FORA_DA_FAIXA_v419.json, sha16 %s). A v420 traz %d módulos novos no kernel, os mesmos em integradas e em limpas (%s), e o "
        "instantâneo das PRs vem vazio: %s (%d arquivos; MANIFESTO_PRS.json sha16 %s, o mesmo que o handoff cita)." % (
            cand["razao"], sha(DEC_V419)[:16], len(mods), ", ".join(mods), "congelado_prs_20261223_vazio",
            pp["congelado_prs_20261223_vazio"]["arquivos"], va["manifesto_sha16"]),
        frase_169 + "Ficam fora da cópia, pela regra do C3, sem mudança: a pasta kernel da cadeia (%d arquivos, %s bytes; o kernel vai inteiro em tgl_kernel_v420) e "
        "%d arquivos .bak_ de primeiro nível (estados superados: %s)." % (k_["arquivos"], n_br(k_["bytes"]), len(baks), ", ".join(baks)),
        "As pastas e onde cada uma está citada. ensaio_arvore (%d arquivos, %s bytes): o ensaio a seco da árvore da prova da v420 (arvore_da_prova_v420_ENSAIO.py, "
        "arvore_dry.md, ENSAIO_ARVORE_v420.json) com os candidatos e as listas de módulos novos das versões anteriores; o handoff a nomeia entre as cinco maiores "
        "entradas de primeiro nível, com a mesma contagem e os mesmos bytes; não é árvore simulada (a guarda FORA_RE tira arvore_simulada); a mesma pasta entrou nos "
        "cofres da %s. gerencia_v420 (%d), o_que_fica_claro_v420 (%d), selo_base_v419 (%d) e revisao (%d): citadas no handoff. revisao_gerencia (%d): "
        "CADEIA_v420_DIFERENCAS.json e REVISAO_APROVADA_v420.json. ensaio_handoff (%d): NOTAS_DA_MONTAGEM_v420.md e CADEIA_v420_DIFERENCAS.json, como na v419. "
        "integradas e limpas (%d e %d): montar_prs_v420.py; limpas também em NOTAS_DA_MONTAGEM_v420.md, na proposta R1 do README e em CADEIA_v420_DIFERENCAS.json. "
        "E %d arquivos no primeiro nível (recibos, conferências e rodadas da cadeia; %d citados pelo nome no handoff)." % (
            ea["arquivos"], n_br(ea["bytes"]), ", ".join(com_ensaio),
            pp["gerencia_v420"]["arquivos"], pp["o_que_fica_claro_v420"]["arquivos"], pp["selo_base_v419"]["arquivos"], pp["revisao"]["arquivos"],
            pp["revisao_gerencia"]["arquivos"], pp["ensaio_handoff"]["arquivos"], pp["integradas"]["arquivos"], pp["limpas"]["arquivos"],
            ex["primeiro_nivel"]["arquivos"], ex["primeiro_nivel"]["citados_no_handoff"]),
        "A guarda não afrouxa: esta declaração vale só para a v420 e só para esta lista exata; um arquivo a mais ou a menos faz o C3 parar de novo.",
    ]
    dec = {"versao": "v420", "arquivos_no_cofre": len(lst), "lista_sha256": h,
           "anterior": {"versao": cand["anterior"], "arquivos_no_cofre": cand["arquivos_no_cofre_anterior"], "razao": cand["razao"]},
           "por": "claude-site-custodia (a custódia), 24/12/2026, depois de o C3 parar com a lista exata no candidato "
                  "(C3_CADEIA_FORA_DA_FAIXA_v420_candidato.json, sha16 %s)" % sha(CAND)[:16],
           "exame": exame}
    txt = json.dumps(dec, ensure_ascii=False, indent=1) + "\n"
    print(txt)
    print("reconciliação 169:", reconc, "| depois do recibo:", len(depois), "| regravados:", len(reescritos), "| novos:", len(novos),
          "| ensaio_arvore nos cofres:", hist)
    assert "«" not in txt and "»" not in txt, "« » só para fala do operador conferida por bytes"
    if "--gravar" in sys.argv:
        if DST.exists():
            print("RECUSA: já existe", DST)
            return 2
        tmp = DST.with_name(DST.name + ".tmp")
        tmp.write_bytes(txt.encode("utf-8"))
        assert tmp.stat().st_size == len(txt.encode("utf-8"))
        tmp.replace(DST)
        print("gravado:", DST, DST.stat().st_size, "B, sha16", sha(DST)[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
