"""Errata AO LADO dos textos do Zenodo da v418 (17/12/2026, claude-site-custodia), numa rodada só, pela leitura da gerência c1
(work\\cadeia_de_selo\\v418\\REVISAO_DA_GERENCIA_REMENDOS_E_ZENODO_v418_17dez.md, §2 e §4.2). Nenhum erro de fato; uma imprecisão BAIXA:
o LEDGER e o commit 5654db42 dizem que o PDF do artigo EN, selado no Nós, não está no depósito; o CITATION.cff e a nota do ESTADO não diziam,
e o message do CITATION.cff («byte-identical to the v418 seal») fazia supor que o depósito traz tudo o que foi selado.

1. CITATION.cff: a description do DOI 25323286 ganha a ressalva; o message passa a dizer «each deposited file byte-identical to its sealed
   counterpart» (o arquivo é a citação viva: troca no lugar, e a errata fica dita no LEDGER e no commit).
2. tools/gerar_estado_atual.py: a nota ao lado do ESTADO ganha a mesma ressalva (o registro NOTA_AO_LADO_ESTADO_v418.json fica intocado; a
   errata grava ERRATA_NOTA_AO_LADO_ESTADO_v418.json ao lado dele).
3. LEDGER.md (só acréscimo): a entrada da errata, com a resposta à pergunta da gerência sobre as fontes pinadas (631 de 632 no mapa): a que
   fica de fora é `kh_n1_v392` de `_V392_FONTES`, de propósito, lida do MAPA_FONTES_PINADAS.json.
Trocas exatas e contadas; backup de bytes; temporário -> tamanho -> substituir. Sem --aplicar, só mostra."""
import hashlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
TB = Path(r"C:\IALD\Artigo\the_boundary")
PASTA_UM = "Um (absoluto) \u2014 Grande Atrator"
DEC = Path(r"C:\IALD\Central de Patentes\work\custodia_G1\decisoes")
REV = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v418\REVISAO_DA_GERENCIA_REMENDOS_E_ZENODO_v418_17dez.md")
RESS = "the EN article as text; its PDF, sealed in the Nós, is not in this deposit"

CFF = TB / "CITATION.cff"
GER = TB / "tools" / "gerar_estado_atual.py"
LED = TB / "LEDGER.md"
MAPA = TB / PASTA_UM / "fontes_pinadas" / "MAPA_FONTES_PINADAS.json"

T_CFF = [
    ("The DOI below resolves to the deposited v418, byte-identical to the v418 seal;",
     "The DOI below resolves to the deposited v418, each deposited file byte-identical to its sealed counterpart;"),
    ("read from the public record: 13 to the Nós and 2 doors",
     "read from the public record: 13 to the Nós (%s) and 2 doors" % RESS),
]
T_GER = [
    ("byte-identical: the record\u2019s md5 of `um.py` equals the sealed file\u2019s); the previous deposit holds v417 (10.5281/zenodo.25188940).')",
     "byte-identical: the record\u2019s md5 of `um.py` equals the sealed file\u2019s; %s); the previous deposit holds v417 (10.5281/zenodo.25188940).')" % RESS),
]


def trocar(p, trocas):
    b = p.read_bytes()
    t = b.decode("utf-8")
    for a, d in trocas:
        n = t.count(a)
        if n != 1:
            sys.exit("RECUSA: %s: %d ocorrências de %r" % (p.name, n, a[:70]))
        t = t.replace(a, d)
    return b, t.encode("utf-8")


def gravar(p, b0, b1, rot):
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    bak = p.with_name(p.name + ".bak_%s_%s" % (stamp, rot))
    bak.write_bytes(b0)
    assert bak.read_bytes() == b0
    tmp = p.with_name(p.name + ".tmp_errata_v418")
    tmp.write_bytes(b1)
    assert tmp.stat().st_size == len(b1) > len(b0)
    os.replace(tmp, p)
    print("gravado %s %d -> %d | backup %s" % (p.name, len(b0), len(b1), bak.name))


def main():
    assert REV.is_file()
    c0, c1 = trocar(CFF, T_CFF)
    g0, g1 = trocar(GER, T_GER)
    compile(g1, str(GER), "exec")
    # a fonte pinada de fora, lida do mapa publicado
    mapa = json.loads(MAPA.read_text(encoding="utf-8"))
    fora = [e for e in mapa["fontes"] if not e.get("publicado")]
    assert len(fora) == 1 and mapa["n_fontes"] - mapa["n_publicadas"] == 1, (len(fora), mapa["n_fontes"], mapa["n_publicadas"])
    e = fora[0]
    reg = [x for x in mapa["fontes"] if x.get("chave") == e["chave"] and x.get("publicado")]
    assert e["chave"] == "kh_n1_v392" and e["dicionario"] == "_V392_FONTES" and reg, (e, reg)
    r = reg[0]
    l0 = LED.read_bytes()
    lt = l0.decode("utf-8")
    assert "### Beside the Zenodo deposit of v418 (errata" not in lt
    entrada = (
        "\n### Beside the Zenodo deposit of v418 (errata, 2026-12-17)\n\n"
        "Errata beside, by the custody session of the Central, after the reading of the managing session (no error of fact; one imprecision). "
        "The entry above and the commit `5654db42` say that the deposit holds 13 files of the Nós and that the PDF of the EN article, sealed in the Nós, "
        "is not in it; `CITATION.cff` and the note beside the status in `ESTADO_ATUAL.md` did not say it, and the message of `CITATION.cff` "
        "(«byte-identical to the v418 seal») could be read as if the deposit held everything that was sealed. They now say it: the description of the "
        "DOI 10.5281/zenodo.25323286 and the note carry «%s», and the message says «each deposited file byte-identical to its sealed counterpart». "
        "And the pinned sources of v418 (%d of %d in the map): the one left out is `%s` of `%s`, on purpose and since earlier custodies: the um.py pins "
        "bytes (sha256 `%s…`) that the house file no longer has, and publishing other bytes in their place would be false; the rewritten file "
        "enters by `%s` (sha256 `%s…`) and is published (`fontes_pinadas/MAPA_FONTES_PINADAS.json`, field `motivo`). "
        "A deposit is an archive, not accreditation.\n"
        % (RESS, mapa["n_publicadas"], mapa["n_fontes"], e["chave"], e["dicionario"], e["sha256"][:16], r["dicionario"], r["sha256"][:16]))
    sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
    from custodia_g1 import textos  # noqa: E402
    v = textos.portao(entrada, conhecidos={e["sha256"][:16], r["sha256"][:16]}, rotulo="ledger:errata_zenodo_v418")
    assert not v, v
    l1 = (lt.rstrip("\n") + "\n" + entrada).encode("utf-8")
    print(entrada)
    for a, d in T_CFF + T_GER:
        print("-", a[:150])
        print("+", d[:190])
    if not APLICAR:
        print("MODO SECO: nada foi escrito (use --aplicar)")
        return 0
    gravar(CFF, c0, c1, "errata_zenodo_v418")
    gravar(GER, g0, g1, "errata_zenodo_v418")
    gravar(LED, l0, l1, "errata_zenodo_v418")
    reg_p = DEC / "ERRATA_NOTA_AO_LADO_ESTADO_v418.json"
    assert not reg_p.exists()
    reg_p.write_text(json.dumps({
        "versao": "v418", "quando": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"), "quem": "claude-site-custodia",
        "ao_lado_de": "NOTA_AO_LADO_ESTADO_v418.json (intocado)", "acrescimo_na_nota": RESS,
        "leitura_da_gerencia": str(REV), "leitura_sha256": hashlib.sha256(REV.read_bytes()).hexdigest()}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print("gravado", reg_p.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
