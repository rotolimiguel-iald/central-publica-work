# -*- coding: utf-8 -*-
"""Só leitura (26/11/2026, claude-site-custodia; molde: work\\zenodo_v413_21nov\\conferir_registro_zenodo_v413.py): lê o registro público do
depósito da v415 no Zenodo (10.5281/zenodo.24559707, avisado pelo operador em 26/11/2026 por meio da gerência c1; a fala por bytes em
work\\cunhagens_13out\\OPERADOR_26nov_ratifico_tudo_ja_depositei_no_zenodo_avise_a_irma_doi_24559707_verbatim.txt) pela API e compara cada
checksum md5 com o arquivo local: os do Nós (selados) e as portas da pasta «Um (absoluto) — Grande Atrator» do espelho (por commit e no disco).
Grava a resposta da API como veio (bytes) e um resumo, na pasta de trabalho. Nada é escrito no espelho nem no Nós."""
import hashlib, json, subprocess, sys, urllib.request
from pathlib import Path

REC = "24559707"
DOI = "10.5281/zenodo.24559707"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v415_26nov")
PASTA_UM = "Um (absoluto) — Grande Atrator"


def md5(b):
    return hashlib.md5(b).hexdigest()


req = urllib.request.Request("https://zenodo.org/api/records/" + REC, headers={"User-Agent": "iald-custodia/1.0"})
raw = urllib.request.urlopen(req, timeout=60).read()
(W / ("API_RECORD_%s.json" % REC)).write_bytes(raw)
rec = json.loads(raw.decode("utf-8"))
md = rec["metadata"]
print("doi:", rec.get("doi"), "| conceptdoi:", rec.get("conceptdoi"))
print("title:", md.get("title"), "| version:", repr(md.get("version")), "| publication_date:", md.get("publication_date"))
print("access_right:", md.get("access_right"), "| resource_type:", (md.get("resource_type") or {}).get("type"), "| creators:", [c.get("name") for c in md.get("creators", [])])
print("created:", rec.get("created"), "| modified:", rec.get("modified"), "| revision:", rec.get("revision"))
zen = {f["key"]: (f["checksum"].split(":", 1)[1], f["size"]) for f in rec["files"]}
print("arquivos no registro:", len(zen))
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
print("selo do Nós:", selo["um_version"], "| um.py sha256", selo["sha256"]["um.py"][:16])
res, incons = {}, []
for nome, (h, tam) in sorted(zen.items()):
    if nome.startswith("PORTA"):
        continue
    p = NOS / nome
    ok = p.is_file() and md5(p.read_bytes()) == h
    res[nome] = {"onde": "Nós", "bytes_zenodo": tam, "bytes_local": p.stat().st_size if p.is_file() else None, "bate": ok}
    if not ok:
        incons.append(nome)
for nome in [k for k in zen if k.startswith("PORTA")]:
    rel = PASTA_UM + "/" + nome
    out = subprocess.run(["git", "-C", str(TB), "log", "--format=%h", "--abbrev=8", "--", rel], capture_output=True).stdout.decode().split()
    achado = None
    for c in reversed(out):                      # do mais antigo ao mais novo: o primeiro commit com os bytes depositados
        r2 = subprocess.run(["git", "-C", str(TB), "show", "%s:%s" % (c, rel)], capture_output=True)
        if r2.returncode == 0 and md5(r2.stdout) == zen[nome][0]:
            achado = c
            break
    disco = (TB / PASTA_UM / nome)
    res[nome] = {"onde": "espelho, pasta do Um", "bytes_zenodo": zen[nome][1], "commit_que_bate": achado,
                 "bate_no_disco_hoje": disco.is_file() and md5(disco.read_bytes()) == zen[nome][0]}
    if not achado and not res[nome]["bate_no_disco_hoje"]:
        incons.append(nome)
for k, v in res.items():
    print("  %-34s %s" % (k, json.dumps(v, ensure_ascii=False)))
um = NOS / "um.py"
print("um.py local: md5", md5(um.read_bytes()), "| sha256", hashlib.sha256(um.read_bytes()).hexdigest()[:16], "| no registro md5", zen.get("um.py", ("?",))[0])
resumo = {"doi": rec.get("doi"), "conceptdoi": rec.get("conceptdoi"), "version": md.get("version"), "publication_date": md.get("publication_date"),
          "n_arquivos": len(zen), "arquivos": res, "inconsistentes": incons, "sha256_da_resposta_da_api": hashlib.sha256(raw).hexdigest()}
(W / ("CONFERENCIA_REGISTRO_ZENODO_v415.json")).write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("RESULTADO:", "TODOS os %d arquivos batem por md5" % len(zen) if not incons else "DIVERGEM: %s" % incons)
sys.exit(1 if incons else 0)
