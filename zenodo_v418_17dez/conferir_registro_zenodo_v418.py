# -*- coding: utf-8 -*-
r"""Só leitura (17/12/2026, claude-site-custodia; molde: work\zenodo_v417_01dez\conferir_registro_zenodo_v417.py): lê o registro público do
depósito da v418 no Zenodo (10.5281/zenodo.25323286, avisado pelo operador em 17/12/2026 na sessão da custódia; a fala por bytes em
work\cunhagens_13out\OPERADOR_17dez_pode_seguir_ate_o_fim_zenodo_publicado_v418_doi_25323286_verbatim.txt) pela API e compara cada checksum
md5 com o arquivo local: os do Nós (selados) e as portas da pasta «Um (absoluto) — Grande Atrator» do espelho (por commit e no disco).
Grava a resposta da API como veio (bytes) e um resumo, nesta pasta. Nada é escrito no espelho nem no Nós. Guarda também os bytes das
portas depositadas, baixados do próprio registro e conferidos pelo md5 dele (portas_depositadas\)."""
import hashlib, json, subprocess, sys, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REC = "25323286"
DOI = "10.5281/zenodo.25323286"
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(__file__).resolve().parent
PASTA_UM = "Um (absoluto) \u2014 Grande Atrator"
UA = {"User-Agent": "curl/8.9.1"}   # o Zenodo devolve 403 a «Mozilla/5.0» vindo de script e 200 a clientes de linha de comando (medido em 01/12/2026)


def md5(b):
    return hashlib.md5(b).hexdigest()


def md5_arquivo(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


raw = urllib.request.urlopen(urllib.request.Request("https://zenodo.org/api/records/" + REC, headers=UA), timeout=60).read()
(W / ("API_RECORD_%s.json" % REC)).write_bytes(raw)
rec = json.loads(raw.decode("utf-8"))
md = rec["metadata"]
print("doi:", rec.get("doi"), "| conceptdoi:", rec.get("conceptdoi"))
print("title:", md.get("title"), "| version:", repr(md.get("version")), "| publication_date:", md.get("publication_date"))
print("access_right:", md.get("access_right"), "| resource_type:", (md.get("resource_type") or {}).get("type"), "| criadores:", len(md.get("creators", [])))
print("created:", rec.get("created"), "| modified:", rec.get("modified"), "| revision:", rec.get("revision"))
zen = {f["key"]: (f["checksum"].split(":", 1)[1], f["size"]) for f in rec["files"]}
links = {f["key"]: (f.get("links") or {}).get("self") for f in rec["files"]}
print("arquivos no registro:", len(zen))
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
print("selo do Nós:", selo["um_version"], "| um.py sha256", selo["sha256"]["um.py"][:16])
res, incons = {}, []
for nome, (h, tam) in sorted(zen.items()):
    if nome.startswith("PORTA"):
        continue
    p = NOS / nome
    ok = p.is_file() and md5_arquivo(p) == h
    res[nome] = {"onde": "Nós", "bytes_zenodo": tam, "bytes_local": p.stat().st_size if p.is_file() else None, "bate": ok}
    if not ok:
        incons.append(nome)
(W / "portas_depositadas").mkdir(exist_ok=True)
for nome in [k for k in zen if k.startswith("PORTA")]:
    rel = PASTA_UM + "/" + nome
    out = subprocess.run(["git", "--no-optional-locks", "-C", str(TB), "log", "--format=%h", "--abbrev=8", "--", rel], capture_output=True).stdout.decode().split()
    achado = None
    for c in out:                                # do mais novo ao mais antigo: o commit mais recente com os bytes depositados
        r2 = subprocess.run(["git", "--no-optional-locks", "-C", str(TB), "show", "%s:%s" % (c, rel)], capture_output=True)
        if r2.returncode == 0 and md5(r2.stdout) == zen[nome][0]:
            achado = c
            break
    disco = (TB / PASTA_UM / nome)
    res[nome] = {"onde": "espelho, pasta do Um", "bytes_zenodo": zen[nome][1], "commit_que_bate": achado,
                 "bate_no_disco_hoje": disco.is_file() and md5(disco.read_bytes()) == zen[nome][0]}
    # os bytes depositados, do próprio registro (conferidos pelo md5 do registro)
    guard = W / "portas_depositadas" / nome
    if not guard.is_file() and links.get(nome):
        b = urllib.request.urlopen(urllib.request.Request(links[nome], headers=UA), timeout=120).read()
        if md5(b) == zen[nome][0]:
            guard.write_bytes(b)
    res[nome]["copia_guardada_bate"] = guard.is_file() and md5(guard.read_bytes()) == zen[nome][0]
    if not achado and not res[nome]["bate_no_disco_hoje"] and not res[nome]["copia_guardada_bate"]:
        incons.append(nome)
for k, v in res.items():
    print("  %-34s %s" % (k, json.dumps(v, ensure_ascii=False)))
um = NOS / "um.py"
print("um.py local: md5", md5_arquivo(um), "| sha256", hashlib.sha256(um.read_bytes()).hexdigest()[:16], "| no registro md5", zen.get("um.py", ("?",))[0])
resumo = {"doi": rec.get("doi"), "conceptdoi": rec.get("conceptdoi"), "version": md.get("version"), "publication_date": md.get("publication_date"),
          "n_arquivos": len(zen), "arquivos": res, "inconsistentes": incons, "sha256_da_resposta_da_api": hashlib.sha256(raw).hexdigest()}
(W / "CONFERENCIA_REGISTRO_ZENODO_v418.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("RESULTADO:", "TODOS os %d arquivos batem por md5" % len(zen) if not incons else "DIVERGEM: %s" % incons)
sys.exit(1 if incons else 0)
