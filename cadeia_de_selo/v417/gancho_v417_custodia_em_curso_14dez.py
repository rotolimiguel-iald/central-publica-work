# -*- coding: utf-8 -*-
"""gancho_v417_custodia_em_curso_14dez.py -- (gerencia c1) the hook of the HANDOFF v417 in MEMORY.md stops saying that the custody waits
for the B(n): the operator answered on 14/12/2026 (his words by bytes, read here) and the custody recorded the decision and started.
One exact replacement; the old line goes VERBATIM to MEMORY_2.md first (the rule of the two files); a dated note beside in the topic
file; backup of BYTES of the three files in the same folder; writing by temporary; the index stays under its ceiling; the pin is renewed.
usage: python -B -X utf8 gancho_v417_custodia_em_curso_14dez.py [--seco]"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
W = Path(r"C:\IALD\Central de Patentes\work")
M1, M2, TOP = MEM / "MEMORY.md", MEM / "MEMORY_2.md", MEM / "handoff-v417-custodia.md"
FALA = W / "cunhagens_13out" / "OPERADOR_14dez_confirmo_tudo_pode_fazer_tudo_a_bancada_fica_pra_quando_o_codex_terminar_verbatim.txt"
DEC = W / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v417.json"
TETO = 24000
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
fala = FALA.read_bytes().decode("utf-8").strip()
dec = json.loads(DEC.read_text(encoding="utf-8"))
assert dec["versao"] == "v417" and dec["ordem_sha256"] == sha(FALA), "the decision does not pin these bytes"
VELHO = "**14/12: SELADA**; a custódia espera o B(n)"
NOVO = "**14/12: SELADA**; custódia em curso (B(n) dispensado por ele)"
NOTA = ("## 14/12/2026 — o operador respondeu sobre o B(n); a custódia começou (nota da gerência c1)\n\n"
        "[REAL, lido por bytes pela c1] A fala do operador de 14/12/2026 (`work\\cunhagens_13out\\%s`, %d B, sha16 `%s`): «%s». "
        "A custódia gravou a decisão com a palavra dele: `work\\custodia_G1\\decisoes\\BN_DISPENSADO_v417.json` (sha16 `%s`; alcance só a v417; "
        "nenhum recibo fabricado; a passagem da Bancada para a v417 é do executor, depois da publicação).\n\n"
        "[DECLARADO pela custódia, mensagem de 14/12] A esteira da v417 começou (primeira chamada local, sem publicar); ela avisa quando o "
        "espelho estiver empurrado e no fim. A linha deste tópico que diz que a custódia «NÃO começou» fica como registro da madrugada.\n"
        % (FALA.name, FALA.stat().st_size, sha(FALA)[:16], fala, sha(DEC)[:16]))
r1, r2, r3 = M1.read_bytes(), M2.read_bytes(), TOP.read_bytes()
t = r1.decode("utf-8")
assert t.count(VELHO) == 1, ("the old hook does not occur exactly once", t.count(VELHO))
nl = "\r\n" if r1.count(b"\r\n") > r1.count(b"\n") // 2 else "\n"
linha = next(x for x in t.split(nl) if VELHO in x)
assert "HANDOFF v417" in linha
b1 = t.replace(VELHO, NOVO).encode("utf-8")
print("MEMORY.md: %d -> %d B (teto %d)" % (len(r1), len(b1), TETO))
print("linha nova:", linha.replace(VELHO, NOVO)[:260])
if len(b1) > TETO or "--seco" in sys.argv:
    raise SystemExit(0 if len(b1) <= TETO else 3)
nl2 = "\r\n" if r2.count(b"\r\n") > r2.count(b"\n") // 2 else "\n"
b2 = r2.rstrip(b"\r\n") + (nl2 * 2 + "## 14/12/2026 (manhã) — linha movida do MEMORY.md (regra dos dois arquivos; íntegra, como estava)"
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
                    "14/12 manha: o gancho do HANDOFF v417 diz custodia em curso (o operador respondeu sobre o B(n), por bytes); a linha integra no MEMORY_2.md"],
                   capture_output=True, env=env)
print("pinar rc %d | %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").strip()[-160:]))
