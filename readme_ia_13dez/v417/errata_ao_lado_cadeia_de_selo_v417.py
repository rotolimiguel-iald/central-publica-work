# -*- coding: utf-8 -*-
r"""Custódia v417 (14/12/2026, claude-site-custodia): ERRATA AO LADO, em nome próprio, de uma frase do exame que eu gravei em
work\custodia_G1\decisoes\CADEIA_DE_SELO_FORA_DA_FAIXA_v417.json (sha16 be21fb1ea5353974; o C3 copiou o exame para o manifesto da cadeia no
cofre, e nenhum dos dois se reescreve). A frase dizia, dos 604 arquivos da biblioteca de terceiros que ficam fora da cópia pelo limite de 250
caracteres do caminho: «as fontes dela vão inteiras no tgl_kernel_v417 (689 arquivos)». Achado da gerência c1 na revisão (mensagem de
14/12/2026): isso não vale para os congelados, que são os ORIGINAIS; a forma do kernel é a integrada. Os números abaixo são medidos aqui.
Sem --gravar, só mostra."""
import hashlib
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
OC = CEN / "vault" / "originals_copy"
CAD = CEN / "work" / "cadeia_de_selo" / "v417"
DECL = CEN / "work" / "custodia_G1" / "decisoes" / "CADEIA_DE_SELO_FORA_DA_FAIXA_v417.json"
DEST = CEN / "work" / "custodia_G1" / "decisoes" / "ERRATA_AO_LADO_CADEIA_DE_SELO_v417.json"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def mapa(r):
    return {p.relative_to(r).as_posix(): sha(p) for p in r.rglob("*.lean")}


cong = mapa(CAD / "congelado_20261213_141733" / "biblioteca" / "CLRSLean")
limp = mapa(CAD / "limpas" / "TGLExt" / "CLRSLean")
kern = mapa(OC / "tgl_kernel_v417" / "TGLExt" / "CLRSLean")
mf_work, mf_cofre = CAD / "MANIFESTO_FONTES_v417.json", OC / "um_unificado_v417" / "cadeia_de_selo_v417" / "v417" / "MANIFESTO_FONTES_v417.json"
bib = json.load(open(mf_work, encoding="utf-8"))["biblioteca"]
mods = bib["modulos"]
orig = {m["caminho_no_repositorio"].split("CLRSLean/", 1)[1]: m["sha256"] for m in mods}
medido = {
    "originais_congelados_na_pasta_de_trabalho": len(cong), "forma_integrada_em_limpas": len(limp), "biblioteca_no_kernel_do_cofre": len(kern),
    "congelado_igual_a_limpas": sum(1 for k in set(cong) & set(limp) if cong[k] == limp[k]),
    "limpas_igual_ao_kernel_do_cofre": sum(1 for k in set(limp) & set(kern) if limp[k] == kern[k]),
    "congelado_igual_ao_sha256_do_original_no_manifesto_de_fontes": sum(1 for k in cong if orig.get(k) == cong[k]),
    "entradas_da_biblioteca_no_manifesto_de_fontes": len(mods),
    "entradas_com_sha256_e_git_blob": sum(1 for m in mods if m.get("sha256") and m.get("git_blob")),
    "manifesto_de_fontes_no_cofre_igual_ao_da_pasta_de_trabalho": mf_cofre.is_file() and sha(mf_cofre) == sha(mf_work),
    "repositorio": bib.get("repositorio"), "commit": bib.get("commit"),
}
assert medido["limpas_igual_ao_kernel_do_cofre"] == len(kern) == len(limp), medido
assert medido["entradas_com_sha256_e_git_blob"] == len(mods) == len(cong), medido
d = {
    "schema": "iald.custodia.errata_ao_lado/v1", "versao": "v417", "quando": "2026-12-14",
    "por": "claude-site-custodia (a custódia), em nome próprio: a frase errada é minha",
    "achado_por": "gerência c1 (central-de-patentes-2e), na revisão de 14/12/2026",
    "o_que_corrige": {"arquivo": str(DECL.relative_to(CEN)), "sha256": sha(DECL),
                      "tambem_em": "o manifesto da cadeia no cofre (um_unificado_v417\\cadeia_de_selo_v417\\MANIFESTO_CADEIA_DE_SELO_v417.json, campo fora_da_faixa_declarado), "
                                   "que copiou o exame; nenhum dos dois se reescreve",
                      "frase": "as fontes dela vão inteiras no tgl_kernel_v417 (689 arquivos) e seguem inteiras em work\\cadeia_de_selo\\v417"},
    "leitura_vigente": [
        "Os congelados guardam os ORIGINAIS da biblioteca de terceiros; o kernel e a pasta limpas guardam a forma INTEGRADA (com os imports trocados e o "
        "cabeçalho da referência à origem). Medido: nenhum dos %d originais congelados é igual, byte a byte, ao arquivo de mesmo caminho em limpas; os %d "
        "de limpas são iguais, byte a byte, aos do tgl_kernel_v417 do cofre." % (len(cong), medido["limpas_igual_ao_kernel_do_cofre"]),
        "Logo, o que vai inteiro no tgl_kernel_v417 é a forma integrada. Os originais que ficam fora da cópia do cofre pelo limite de 250 caracteres do "
        "caminho (263 em cada congelado) não se perdem: o manifesto de fontes (MANIFESTO_FONTES_v417.json), que está no cofre, traz de cada um dos %d "
        "arquivos o sha256 e o id do blob git do original, e os bytes estão no commit público citado (%s, commit %s); seguem também inteiros em "
        "work\\cadeia_de_selo\\v417, fora do git." % (len(mods), bib.get("repositorio"), bib.get("commit")),
        "O resto do exame não muda: nenhum diretório de ensaio entrou calado; a contagem e o sha256 da lista são os declarados.",
    ],
    "medido": medido,
    "medido_em": "work\\cadeia_de_selo\\v417 e o cofre da v417, por script (errata_ao_lado_cadeia_de_selo_v417.py)",
}
txt = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
print(txt)
if "--gravar" not in sys.argv:
    print("MODO SECO: nada foi gravado (use --gravar)")
    sys.exit(0)
if DEST.exists():
    raise SystemExit("PARAR: %s já existe; não se sobrescreve" % DEST)
tmp = DEST.with_name(DEST.name + ".tmp")
tmp.write_bytes(txt.encode("utf-8"))
assert tmp.stat().st_size == len(txt.encode("utf-8"))
os.replace(tmp, DEST)
print("GRAVADO: %s (sha16 %s)" % (DEST, sha(DEST)[:16]))
