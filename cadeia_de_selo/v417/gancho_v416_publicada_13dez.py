# -*- coding: utf-8 -*-
"""gancho_v416_publicada_13dez.py -- (gerencia c1) the hook of the HANDOFF v416 in MEMORY.md says what the custody did on 13/12/2026: the
v416 is PUBLISHED. One exact replacement (the old text must occur exactly once); the old line goes VERBATIM to MEMORY_2.md first (the rule
of the two files); a dated note beside in the topic file; backup of BYTES of the three files in the same folder; writing by temporary; the
index must stay under its ceiling; then the pin is renewed by the queue's own tool.
usage: python -B -X utf8 gancho_v416_publicada_13dez.py [--seco]"""
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
M1, M2, TOP = MEM / "MEMORY.md", MEM / "MEMORY_2.md", MEM / "handoff-v416-custodia.md"
TETO = 24000
VELHO = "**01/12: SELADA**, handoff no Nós, custódia ativada"
NOVO = "**01/12: SELADA · 13/12: PUBLICADA** (custódia)"
NOTA = ("## 13/12/2026 — a v416 está PUBLICADA (nota da gerência c1)\n\n"
        "[DECLARADO pela custódia, em mensagem à gerência de 13/12/2026] A v416 foi publicada em 13/12/2026: o espelho `the_boundary` "
        "(commit `5498c338` e seguintes), o site (E18, «SUBIDA VERIFICADA» às 18:49), a Central pública (`f486bdbd`, `6d20df62`, `28c0d48a`; "
        "`/central/` «SUBIDA VERIFICADA» às 19:03) e o README como índice singular (`f472f3e7`). As lições da custódia estão na fila da "
        "memória (`claude-site`, depósitos `20261213_140258` e `20261213_190853`), ainda por triar.\n\n"
        "[REAL, conferido pela c1 em 13/12 nos objetos do git] O `main` do `the_boundary` traz a v416 (`um.py` sha16 `087b2b3881d097a2`).\n")
r1, r2, r3 = M1.read_bytes(), M2.read_bytes(), TOP.read_bytes()
t = r1.decode("utf-8")
assert t.count(VELHO) == 1, ("the old hook does not occur exactly once", t.count(VELHO))
nl = "\r\n" if r1.count(b"\r\n") > r1.count(b"\n") // 2 else "\n"
linha = next(x for x in t.split(nl) if VELHO in x)
assert "HANDOFF v416" in linha
b1 = t.replace(VELHO, NOVO).encode("utf-8")
print("MEMORY.md: %d -> %d B (teto %d)" % (len(r1), len(b1), TETO))
print("linha nova:", linha.replace(VELHO, NOVO)[:200])
if len(b1) > TETO or "--seco" in sys.argv:
    raise SystemExit(0 if len(b1) <= TETO else 3)
nl2 = "\r\n" if r2.count(b"\r\n") > r2.count(b"\n") // 2 else "\n"
b2 = r2.rstrip(b"\r\n") + (nl2 * 2 + "## 13/12/2026 (noite) — linha movida do MEMORY.md (regra dos dois arquivos; íntegra, como estava)"
                           + nl2 * 2 + linha + nl2).encode("utf-8")
nl3 = "\r\n" if r3.count(b"\r\n") > r3.count(b"\n") // 2 else "\n"
b3 = r3.rstrip(b"\r\n") + (nl3 * 2 + NOTA.replace("\n", nl3)).encode("utf-8")
stamp = time.strftime("%Y%m%d_%H%M%S")
for p, raw, b in ((M2, r2, b2), (TOP, r3, b3), (M1, r1, b1)):
    p.with_name(p.name + ".bak_" + stamp + "_c1").write_bytes(raw)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    tmp.replace(p)
assert len(M2.read_bytes()) > len(r2) and len(TOP.read_bytes()) > len(r3) and len(M1.read_bytes()) <= TETO
print("MEMORY_2.md: %d -> %d B | topico: %d -> %d B" % (len(r2), len(b2), len(r3), len(b3)))
env = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo",
                    "13/12 noite: o gancho do HANDOFF v416 diz PUBLICADA (a custodia publicou em 13/12); a linha integra no MEMORY_2.md"],
                   capture_output=True, env=env)
print("pinar rc %d | %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").strip()[:300]))
