# -*- coding: utf-8 -*-
"""Conferência independente da 4ª subida (v412): (1) o manifesto de subida não leva .bak_*; (2) amostra de arquivos do ar = disco, por sha256."""
import hashlib, json, re, urllib.error, urllib.request
from pathlib import Path

SITE = Path(r"C:\IALD\Site\tgl\v3.0")
MAN = Path(r"C:\IALD\Site\tgl\v3.0_bancada\revisoes\manifesto_v412.json")
RAIZ = "https://teoriadagravitacaoluminodinamica.com/"
UA = {"User-Agent": "tgl-site-v3-llms", "Cache-Control": "no-cache"}

m = json.loads(MAN.read_text(encoding="utf-8"))
arq = m["arquivos"]
print("tipo de 'arquivos':", type(arq).__name__, "| n declarado:", m.get("n"), "| excluídos:", len(m.get("excluidos") or []),
      "| regras:", m.get("regras_exclusao"))
if isinstance(arq, dict):
    paths = list(arq)
else:
    exemplo = arq[0]
    print("exemplo de entrada:", {k: (v if not isinstance(v, str) or len(v) < 70 else v[:70]) for k, v in exemplo.items()} if isinstance(exemplo, dict) else exemplo)
    chave = next(k for k in ("caminho", "path", "rel", "arquivo", "nome") if isinstance(exemplo, dict) and k in exemplo) if isinstance(exemplo, dict) else None
    paths = [e[chave] for e in arq] if chave else list(arq)
bak = [p for p in paths if re.search(r"\.bak_|\.tmp$|\.PARCIAL", p)]
print("arquivos que sobem:", len(paths), "| com .bak_/.tmp/.PARCIAL:", len(bak), bak[:5])

amostra = ["llms.txt", "llms-full.txt", "read-brief.md", "index.html", "secoes/06-o-estatuto-da-gravidade-quantica.md"]
for rel in amostra:
    disco = (SITE / rel).read_bytes()
    try:
        ar = urllib.request.urlopen(urllib.request.Request(RAIZ + rel, headers=UA), timeout=60).read()
    except urllib.error.HTTPError as e:
        print("%-50s HTTP %s" % (rel, e.code))
        continue
    print("%-50s disco %s | ar %s | %s" % (rel, hashlib.sha256(disco).hexdigest()[:16], hashlib.sha256(ar).hexdigest()[:16],
                                            "IGUAL" if disco == ar else "DIFERENTE (%d vs %d bytes)" % (len(disco), len(ar))))
for rel in ["llms-full.txt.bak_20261119_111751", "read-brief.md.bak_20261119_111742"]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(RAIZ + rel, headers=UA), timeout=60)
        print("ATENÇÃO: no ar", rel, r.status)
    except urllib.error.HTTPError as e:
        print("fora do ar:", rel, e.code)
for ln in (SITE / "llms-full.txt").read_text(encoding="utf-8").splitlines():
    if "A_PROVA_DA_QG_TGL_arvore" in ln:
        print("llms-full.txt cita a árvore:", ln.strip()[:240])
        break
