# -*- coding: utf-8 -*-
"""Retrato CONGELADO da vitrine pública como está no ar em 13/11/2026 (antes do registro do DOI da v411 e de qualquer mudança de texto), para a
auditoria de postura pedida pelo operador (verbatim sha16 334a33537f6fc30e). Só leitura nas fontes; grava as cópias numa pasta do scratchpad
(fora de work\\, para não duplicar arquivos grandes no público) e o MANIFESTO (caminho, origem, bytes, sha256) em work\\vitrine_postura_13nov\\.
  - espelho: os bytes do commit publicado (git show <commit>:<arquivo>), não os do disco;
  - site: os bytes do disco v3.0 (o ar tem o conteúdo do disco pela última subida verificada);
  - Central pública: os README dos três repositórios (HEAD);
  - os textos ratificados do handoff (marcadores README_*, ESTATUTO_*, X_TEXTO, PARAGRAFO_H0DN) num arquivo só;
  - o registro selado h0dn_bg1_v411 do core (JSON inteiro).
Uso: python -X utf8 <este> <PASTA_DE_SAIDA>"""
import hashlib, json, re, subprocess, sys, time
from pathlib import Path

OUT = Path(sys.argv[1])
TB = Path(r"C:\IALD\Artigo\the_boundary")
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
PUB = Path(r"C:\IALD\Central_publica")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
MAN = Path(r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\MANIFESTO_RETRATO_VITRINE_13nov.json")
assert not OUT.exists() or not any(OUT.iterdir()), "a pasta de saída precisa ser nova ou vazia - PARAR"
itens = []


def grava(rel, b, origem):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    itens.append({"retrato": rel, "origem": origem, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})


def git(repo, *a):
    r = subprocess.run(["git", "-C", str(repo), *a], capture_output=True)
    assert r.returncode == 0, (a, r.stderr[-300:])
    return r.stdout


head = git(TB, "rev-parse", "--short=8", "HEAD").decode().strip()
assert head == git(TB, "rev-parse", "--short=8", "origin/main").decode().strip(), "o espelho local não é o publicado - PARAR"
ESP = ["README.md", "ESTADO_ATUAL.md", "llms.txt", "read-brief.md", "CITATION.cff", "ABSTRACT.md", "REGISTRO_FASE9_V2.md", "CITING.md", "PORTA.md"]
ESP += [x for x in git(TB, "ls-files", "secoes").decode().splitlines() if x.endswith(".md")]
for rel in ESP:
    grava("espelho/" + rel, git(TB, "show", "HEAD:" + rel), "the_boundary @ %s : %s" % (head, rel))
SIT = ["index.html", "index.md", "llms.txt", "llms-full.txt", "read-brief.md", "estado.json", "estado.txt", "i18n.js", "linhas-de-pesquisa.html"]
SIT += ["secoes/" + p.name for p in sorted((SITE / "secoes").glob("*.md"))]
for rel in SIT:
    grava("site/" + rel, (SITE / rel).read_bytes(), "site v3.0 (disco = ar pela última subida verificada) : %s" % rel)
for r in ("central-publica", "central-publica-work", "central-publica-bancada"):
    h = git(PUB / r, "rev-parse", "--short=8", "HEAD").decode().strip()
    grava("central_publica/%s_README.md" % r, git(PUB / r, "show", "HEAD:README.md"), "%s @ %s : README.md" % (r, h))
ho = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
blocos = re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho, flags=re.S)
txt = "# Os textos ratificados do handoff da v411, por marcador (extraídos por script de HANDOFF_v411_CUSTODIA.md, sha16 %s)\n\n" % hashlib.sha256(
    (NOS / "HANDOFF_v411_CUSTODIA.md").read_bytes()).hexdigest()[:16]
for nome, corpo in blocos:
    txt += "## %s  (%d bytes)\n\n%s\n\n" % (nome, len(corpo.encode("utf-8")), corpo)
grava("handoff/MARCADORES_v411.md", txt.encode("utf-8"), "Nós : HANDOFF_v411_CUSTODIA.md (%d marcadores)" % len(blocos))
core = json.loads((NOS / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
grava("selado/h0dn_bg1_v411_registro.json", (json.dumps(core["h0dn_bg1_v411"], ensure_ascii=False, indent=1) + "\n").encode("utf-8"),
      "Nós : um_absoluto.json, core.h0dn_bg1_v411 (o registro selado do teste)")
grava("selado/ledger_das_cobrancas.json", (json.dumps({k: core[k] for k in core if "ledger" in k.lower() or "charges" in k.lower()}, ensure_ascii=False, indent=1)[:400000] + "\n").encode("utf-8"),
      "Nós : um_absoluto.json, chaves do core com «ledger»/«charges» (o livro de cobranças)")
man = {"schema": "iald.vitrine.retrato/v1", "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-site-custodia",
       "pasta": str(OUT), "espelho_commit": head, "n": len(itens), "itens": itens}
MAN.write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("retrato: %d arquivos em %s | espelho @ %s | manifesto %s (sha16 %s)" % (len(itens), OUT, head, MAN.name, hashlib.sha256(MAN.read_bytes()).hexdigest()[:16]))
for i in itens:
    print("  %8d  %s" % (i["bytes"], i["retrato"]))
