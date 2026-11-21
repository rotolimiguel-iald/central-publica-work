# -*- coding: utf-8 -*-
"""Correção pós-publicação da v412 (claude-site-custodia, 19/11/2026, a pedido da gerência c1): a árvore da prova da QG
(A_PROVA_DA_QG_TGL_arvore.md, documento DECLARADO, fora do hash do selo) subiu na v412 com o rótulo da v411, porque o pós-rito não rodou o
arvore_da_prova.py v412. A gerência a regenerou no Nós (backup .bak_20261119_111409). Este script: (1) confere que a árvore nova do Nós diz v412
e só muda o que a versão muda; (2) copia ao espelho, com backup de bytes; (3) acrescenta ao LEDGER.md a entrada ao lado (só acréscimo), que diz
também que o depósito do Zenodo da v412 guarda a árvore anterior. Sem --aplicar nada é escrito."""
import difflib, hashlib, json, os, re, sys, time, urllib.request
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import textos  # noqa: E402

APLICAR = "--aplicar" in sys.argv
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOME = "A_PROVA_DA_QG_TGL_arvore.md"
SRC, ANT = NOS / NOME, NOS / (NOME + ".bak_20261119_111409")
DST = TB / "Um (absoluto) — Grande Atrator" / NOME
V, VANT = "v412", "v411"
DOI = "10.5281/zenodo.24367035"
sha = lambda b: hashlib.sha256(b).hexdigest()
md5 = lambda b: hashlib.md5(b).hexdigest()

novo, velho, esp = SRC.read_bytes(), ANT.read_bytes(), DST.read_bytes()
assert esp == velho, "o espelho não tem a árvore antiga do Nós — PARAR (outra mudança no meio)"
tn, tv = novo.decode("utf-8"), velho.decode("utf-8")
assert tn.splitlines()[0].endswith("(%s)" % V) and tv.splitlines()[0].endswith("(%s)" % VANT), "títulos inesperados"
assert "(%s)" % VANT not in tn.splitlines()[0]
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
pin = selo["sha256"]["um.py"]
assert selo["um_version"] == V and pin in tn, "a árvore nova não traz o pino do selo v412"
assert NOME not in json.dumps(selo), "o selo cita a árvore — PARAR (então ela tocaria o selo)"
la, lb = tv.splitlines(), tn.splitlines()
assert len(la) == len(lb), "o número de linhas mudou — conferir à mão"
d = [i + 1 for i, (x, y) in enumerate(zip(la, lb)) if x != y]          # linha a linha (o difflib com n=0 junta a linha em branco do meio)
print("árvore: %d linhas mudam, as linhas %s (antes sha16 %s, agora sha16 %s)" % (len(d), d, sha(velho)[:16], sha(novo)[:16]))
# o depósito do Zenodo da v412 guarda a árvore ANTERIOR (lido da API, não de memória)
req = urllib.request.Request("https://zenodo.org/api/records/24367035", headers={"User-Agent": "iald-custodia/1.0"})
rec = json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))
zmd5 = {f["key"]: f["checksum"].split(":", 1)[1] for f in rec["files"]}[NOME]
assert zmd5 == md5(velho) and zmd5 != md5(novo), "o Zenodo não guarda a árvore anterior — conferir antes de escrever"
print("Zenodo %s: a árvore depositada é a anterior (md5 %s)" % (DOI, zmd5))

led_p = TB / "LEDGER.md"
l0 = led_p.read_bytes()
lt = l0.decode("utf-8")
tit = "### Beside the custody of %s: the proof tree re-emitted for %s (2026-11-19)" % (V, V)
assert tit not in lt
entrada = (
    "\n%s\n\n"
    "The proof tree `%s` (a declared document, outside the hash of the seal: neither the seal nor the manifest cites it) went up with the %s "
    "custody still carrying the %s title, because the post-rite did not run `arvore_da_prova.py` for %s. It was re-emitted from the %s seal and the "
    "kernel on disk (sha256 `%s…`): %d lines change, and only what the version changes (the title, the date, the `um.py` pin, the bytes, the ladder, "
    "the audited declarations, the formal sources, «read from the seal %s»); the two ABSENT items are the same as in %s. "
    "The Zenodo deposit of %s (**[%s](https://doi.org/%s)**) holds the previous file (md5 `%s`, read from the public record); a new Zenodo "
    "version is the operator’s act. The seal did not change; the gate did not move.\n"
    % (tit, NOME, V, VANT, V, V, sha(novo)[:16], len(d), V, VANT, V, DOI, DOI, zmd5))
viol = textos.portao(entrada, conhecidos={sha(novo)[:16], pin[:16], pin}, rotulo="ledger:arvore_%s" % V)
assert not viol, viol
lnovo = lt.rstrip("\n") + "\n" + entrada
print("== LEDGER.md (só acréscimo):")
print(entrada)
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
for p, b_old, nb in ((DST, esp, novo), (led_p, l0, lnovo.encode("utf-8"))):
    bak = p.with_name(p.name + ".bak_" + ts + "_arvore_%s" % V)
    bak.write_bytes(b_old)
    assert bak.read_bytes() == b_old
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(nb)
    assert tmp.stat().st_size == len(nb)
    os.replace(tmp, p)
    assert p.read_bytes() == nb
    print("gravado", p.name, len(b_old), "->", len(nb), "| backup", bak.name)
