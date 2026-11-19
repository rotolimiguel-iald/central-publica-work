# -*- coding: utf-8 -*-
"""Só leitura: confere NO AR a rodada A (13/11/2026). Espelho: o raw do GitHub no commit e no main; site: as superfícies regeradas.
Compara cada corpo servido com o arquivo local por sha256 e procura as frases da rodada. Uso: python -X utf8 <este> [--site]"""
import hashlib, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

TB = Path(r"C:\IALD\Artigo\the_boundary")
V = Path(r"C:\IALD\Site\tgl\v3.0")
SITE = "https://teoriadagravitacaoluminodinamica.com/"
RAW = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/"
head = subprocess.run(["git", "-C", str(TB), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
falhas = []


def pegar(url):
    """curl, como nas conferências anteriores desta custódia: o servidor do site devolve 403 a um User-Agent desconhecido do urllib
    (medido em 13/11/2026). Até 3 tentativas quando não há resposta HTTP (código 000); qualquer outro código é devolvido como veio."""
    import os, tempfile
    for _ in range(3):
        fd, tmp = tempfile.mkstemp(suffix=".bin")
        os.close(fd)
        try:
            r = subprocess.run(["curl", "-s", "-o", tmp, "-w", "%{http_code}", "-H", "Cache-Control: no-cache", "--max-time", "90", url],
                               capture_output=True, text=True, timeout=120)
            cod = (r.stdout or "").strip()
            corpo = Path(tmp).read_bytes()
        finally:
            try:
                os.remove(tmp)
            except OSError:
                pass
        if cod and cod != "000":
            return int(cod), corpo
    raise OSError("sem resposta HTTP em 3 tentativas")


def conferir(rotulo, url, local, frases=(), ausentes=()):
    try:
        st, corpo = pegar(url)
    except Exception as e:   # falha de leitura é falha visível
        falhas.append("%s: %s" % (rotulo, e))
        print("%-44s FALHA DE LEITURA %s" % (rotulo, e))
        return
    lb = Path(local).read_bytes()
    igual = hashlib.sha256(corpo).hexdigest() == hashlib.sha256(lb).hexdigest()
    t = corpo.decode("utf-8", errors="replace")
    falta = [f for f in frases if f not in t]
    sobra = [f for f in ausentes if f in t]
    ok = st == 200 and igual and not falta and not sobra
    print("%-44s %s | HTTP %s | %d B | igual ao local: %s%s%s" % (rotulo, "ok" if ok else "FALHA", st, len(corpo), "sim" if igual else "NAO",
                                                                  (" | falta: %s" % falta) if falta else "", (" | sobra: %s" % sobra) if sobra else ""))
    if not ok:
        falhas.append(rotulo)


A = "With them a pocket calculator gives 5.8σ from ratio 1 and −0.9σ from the law"
B = "> ⚠ **Beside (13/11/2026):** the row and the status note above keep the wording of 12/11/2026; the status now is at the top of this page."
VELHA = "gives 5.76σ from ratio 1"
print("espelho: HEAD local", head[:8])
for ref, nome in ((head, "commit"), ("main", "main")):
    conferir("raw %s ESTADO_ATUAL.md" % nome, RAW + ref + "/ESTADO_ATUAL.md", TB / "ESTADO_ATUAL.md", (A, B), (VELHA,))
    conferir("raw %s README.md" % nome, RAW + ref + "/README.md", TB / "README.md")
    conferir("raw %s read-brief.md" % nome, RAW + ref + "/read-brief.md", TB / "read-brief.md")
    conferir("raw %s secoes/06" % nome, RAW + ref + "/secoes/" + urllib.parse.quote("06-o-estatuto-da-gravidade-quantica.md"), TB / "secoes" / "06-o-estatuto-da-gravidade-quantica.md")
    conferir("raw %s tools/estatuto_h0dn.json" % nome, RAW + ref + "/tools/estatuto_h0dn.json", TB / "tools" / "estatuto_h0dn.json", ("5.8σ from ratio 1",), (VELHA,))
    conferir("raw %s PRIMORDIAL.json" % nome, RAW + ref + "/PRIMORDIAL.json", TB / "PRIMORDIAL.json")
if "--site" in sys.argv:
    print("site:")
    for nome in ("read-brief.md", "read-brief.txt", "llms-full.txt", "llms.txt", "index.md", "estado.json", "estado.txt", "index.html", "i18n.js",
                 "secoes/01-o-um-absoluto.md", "secoes/06-o-estatuto-da-gravidade-quantica.md", "secoes/07-o-programa-um-py.md", "secoes/08-os-artigos-e-os-instrumentos.md"):
        p = V / nome
        if p.is_file():
            conferir("site " + nome, SITE + nome, p)
        else:
            print("%-44s (não existe no disco)" % ("site " + nome))
print("FALHAS: %d %s" % (len(falhas), falhas if falhas else ""))
sys.exit(1 if falhas else 0)
