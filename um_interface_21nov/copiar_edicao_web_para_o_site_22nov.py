# -*- coding: utf-8 -*-
r"""Copia a edicao web conferida (HEAD 182fbc4, 22 arquivos) para o site\um. claude-site-custodia, 22/11/2026.
Antes: a guarda privada sobre a edicao; backup de bytes de site\um FORA do site. Nada se apaga. Depois: igualdade byte a byte e guarda de novo."""
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import motor, site  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

UI = Path(r"C:\IALD\um_interface")
SRC = UI / "dist-web"
DST = Path(r"C:\IALD\Site\tgl\v3.0\um")
W = Path(r"C:\IALD\Central de Patentes\work\um_interface_21nov")
ESPERADO = "182fbc46adfa76c422d0518533b10f861136fb8d"

git = lambda *a: subprocess.run(["git", "-C", str(UI), *a], capture_output=True, text=True, check=True).stdout.strip()
assert git("rev-parse", "HEAD") == ESPERADO, "o HEAD nao e o conferido"
assert not git("status", "--porcelain"), "arvore da interface suja"
ler = lambda raiz: {p.relative_to(raiz).as_posix(): p.read_bytes() for p in sorted(raiz.rglob("*")) if p.is_file()}
novo, velho = ler(SRC), ler(DST)
assert len(novo) == 22 and not set(velho) - set(novo), "conjunto inesperado"
ctx = motor.Ctx(c=Caminhos(), versao="v413", sessao="site", ator="claude-site-custodia")
site._guarda_da_interface_web(ctx, SRC)

bk = W / ("site_um_antes_%s" % time.strftime("%Y%m%d_%H%M%S"))
for rel, b in velho.items():
    q = bk / rel
    q.parent.mkdir(parents=True, exist_ok=True)
    q.write_bytes(b)
assert ler(bk) == velho, "backup nao confere"
n = 0
for rel, b in novo.items():
    if velho.get(rel) == b:
        continue
    q = DST / rel
    q.parent.mkdir(parents=True, exist_ok=True)
    tmp = q.with_name(q.name + ".tmp_custodia")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, q)
    n += 1
assert ler(DST) == novo, "site/um != dist-web"
site._guarda_da_interface_web(ctx)
print("copiados %d | site/um == dist-web (%d arquivos, %d B) | guarda 0 | backup %s" % (n, len(novo), sum(map(len, novo.values())), bk.name))
