# -*- coding: utf-8 -*-
"""O PORTÃO DO README (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 7 da gerência c1): os três README dos preparos citam o
um.acom DESTA rodada. Na cadeia, roda logo depois do readmes, que agora vem depois do acom e do conferir_acom. Confere três igualdades, só
lendo, sem gravar nada:
  1. o sha256 do um.acom citado nos TRÊS README (central-publica, central-publica-work, central-publica-bancada) é o mesmo nos três;
  2. é o do um.acom de estágio (C:\\IALD\\Site\\tgl\\v3.0_bancada\\central_publica\\acom\\um.acom), medido agora nos bytes;
  3. é o alvo_sha256 do relatório APROVADO (modo um.acom, aprovado true, exit 0) do conferidor por dentro sobre esse arquivo
     (varredura_conferencia_por_dentro_um.acom_<pasta do um.acom>.json, nesta pasta; o da cadeia é ..._um.acom_acom.json).
O README cita o sha256 abreviado: os 16 primeiros dígitos hexadecimais, na linha do um.acom da tabela dos vínculos, que o
gerar_readmes_publicos.py escreve a partir do um_acom_info.json. A igualdade 1 é entre as três citações; a 2 compara a citação com o começo
do sha256 medido; a 3 compara o sha256 medido, inteiro, com o do relatório.
Exits: 0, aprovado; 1, reprovado (citação ausente, repetida ou divergente, sha diferente, relatório não aprovado ou de outro um.acom);
3, falha de leitura (README, um.acom ou relatório ausente ou que não abre; qualquer exceção não prevista, com o nome do tipo).
Uso: conferir_readme_acom.py <raiz_dos_preparos> [--acom <um.acom de estágio>] [--relatorio <relatório do conferidor por dentro>]"""
import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(__file__).resolve().parent
REPOS = ("central-publica", "central-publica-work", "central-publica-bancada")
ACOM_ESTAGIO = Path(r"C:\IALD\Site\tgl\v3.0_bancada\central_publica\acom\um.acom")
APROVADO, REPROVADO, FALHA = 0, 1, 3
# a citação na linha do um.acom da tabela dos vínculos: "... (N arquivos; sha256 `<hex>`); chave universal pública ..."
LINHA_DO_ACOM = "/central/um.acom"
CITACAO = re.compile(r"sha256 `([0-9a-f]{16,64})`")
USO = "uso: conferir_readme_acom.py <raiz_dos_preparos> [--acom <um.acom de estágio>] [--relatorio <relatório do conferidor por dentro>]"


class FalhaLeitura(Exception):
    """O portão não consegue ler o que precisa: exit 3."""


def citacoes(readme):
    """As citações do sha256 do um.acom num README, nas linhas que levam ao um.acom do site."""
    try:
        txt = readme.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as ex:
        raise FalhaLeitura("o README %s não abre (%s)" % (readme, type(ex).__name__))
    return [m.group(1) for ln in txt.splitlines() if LINHA_DO_ACOM in ln for m in CITACAO.finditer(ln)]


def nome_do_relatorio(acom):
    """O nome que o conferidor por dentro dá ao relatório do modo um.acom: a pasta do um.acom, no alfabeto seguro."""
    return "varredura_conferencia_por_dentro_um.acom_%s.json" % re.sub(r"[^A-Za-z0-9._-]", "_", acom.parent.name or "alvo")


def conferir(raiz, acom, relatorio):
    """As três igualdades. Devolve (rc, falhas, resumo); FalhaLeitura sobe."""
    falhas, cits = [], {}
    for r in REPOS:
        p = raiz / r / "README.md"
        if not p.is_file():
            raise FalhaLeitura("README ausente: %s" % p)
        cits[r] = citacoes(p)
        if len(cits[r]) != 1:
            falhas.append("%s: o README traz %d citação(ões) do sha256 do um.acom (esperada 1)" % (r, len(cits[r])))
    try:
        sha_acom = hashlib.sha256(acom.read_bytes()).hexdigest()
    except OSError as ex:
        raise FalhaLeitura("o um.acom de estágio %s não abre (%s)" % (acom, type(ex).__name__))
    try:
        rj = json.loads(relatorio.read_text(encoding="utf-8"))
    except (OSError, ValueError) as ex:
        raise FalhaLeitura("o relatório %s está ausente ou não abre (%s)" % (relatorio.name, type(ex).__name__))
    if not isinstance(rj, dict):
        raise FalhaLeitura("o relatório %s não é um objeto JSON" % relatorio.name)
    unicas = sorted({c for cs in cits.values() for c in cs})
    # 1. as três citações são a mesma
    if len(unicas) > 1:
        falhas.append("os três README não citam o mesmo sha256 do um.acom (%d valores distintos: %s)" % (len(unicas), ", ".join(unicas)))
    # 2. a citação é o um.acom de estágio
    for c in unicas:
        if not sha_acom.startswith(c):
            falhas.append("um README cita o um.acom %s, e o um.acom de estágio é %s" % (c, sha_acom[:16]))
    # 3. o relatório aprovado do conferidor por dentro é desse um.acom
    if rj.get("modo") != "um.acom" or rj.get("aprovado") is not True or type(rj.get("exit")) is not int or rj.get("exit") != 0:
        falhas.append("o relatório %s não é do modo um.acom aprovado com exit 0 (modo %r, aprovado %r, exit %r)" % (
            relatorio.name, rj.get("modo"), rj.get("aprovado"), rj.get("exit")))
    if rj.get("alvo_sha256") != sha_acom:
        falhas.append("o alvo_sha256 do relatório %s (%s) não é o sha256 do um.acom de estágio (%s)" % (
            relatorio.name, str(rj.get("alvo_sha256"))[:16], sha_acom[:16]))
    resumo = "citação %s nos 3 README | um.acom de estágio %s | relatório %s: aprovado %r, exit %r, alvo %s" % (
        "/".join(unicas) or "nenhuma", sha_acom[:16], relatorio.name, rj.get("aprovado"), rj.get("exit"), str(rj.get("alvo_sha256"))[:16])
    return (REPROVADO if falhas else APROVADO), falhas, resumo


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    opts, pos, i = {}, [], 0
    while i < len(argv):
        if argv[i] in ("--acom", "--relatorio"):
            if i + 1 >= len(argv):
                print(USO)
                return FALHA
            opts[argv[i][2:]] = argv[i + 1]
            i += 2
            continue
        pos.append(argv[i])
        i += 1
    if len(pos) != 1:
        print(USO)
        return FALHA
    acom = Path(opts.get("acom") or ACOM_ESTAGIO).resolve()
    relatorio = Path(opts["relatorio"]).resolve() if opts.get("relatorio") else W / nome_do_relatorio(acom)
    try:
        rc, falhas, resumo = conferir(Path(pos[0]).resolve(), acom, relatorio)
    except FalhaLeitura as ex:
        print("portão do README: FALHA DE LEITURA — %s (exit 3)" % ex)
        return FALHA
    except Exception as ex:  # noqa: BLE001
        print("portão do README: falha inesperada (%s) (exit 3)" % type(ex).__name__)
        return FALHA
    for f in falhas:
        print("  REPROVA: %s" % f)
    print("portão do README: %s | %s" % (resumo, "APROVADO" if rc == APROVADO else "REPROVADO (exit %d)" % rc))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
