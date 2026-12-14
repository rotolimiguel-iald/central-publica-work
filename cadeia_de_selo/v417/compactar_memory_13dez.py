# -*- coding: utf-8 -*-
"""compactar_memory_13dez.py -- (gerencia c1) brings MEMORY.md back under its ceiling (24 000 bytes) by the rule of the two files: each
line that is shortened is first copied VERBATIM to MEMORY_2.md (a dated block), then replaced in the index by its shorter form. Exact
replacements (the old text must occur exactly once); backup of BYTES of both files in the same folder; writing by temporary; the sizes
checked; then the pin is renewed by the queue's own tool (memoria.py pinar). Nothing is cut: what leaves the index is in MEMORY_2.md.
usage: python -B -X utf8 compactar_memory_13dez.py [--seco]"""
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
M1, M2 = MEM / "MEMORY.md", MEM / "MEMORY_2.md"
TETO = 24000
TROCAS = [
    ("— primário 6,11σ contra o nulo e −0,61 contra K; Cefeidas livres 4,38 ao lado; validade, não creditação · íntegra no MEMORY_2.md (movidas 14 e 21/11)",
     "— 6,11σ contra o nulo; validade, não creditação · íntegra no MEMORY_2.md (movidas 14 e 21/11, 13/12)"),
    ("— **v415 PUBLICADA 26/11** ([preparo](v415-preparacao-23nov.md)) · **v416 SELADA 01/12** ([preparo](v416-preparacao-30nov.md)) · **v417 em montagem** ([preparo](v417-preparacao-01dez.md)) · íntegra no MEMORY_2.md (movida 24/11)",
     "— **v416 SELADA 01/12** · **v417: 161 pedras, ensaio aprovado 13/12; a curta e depois a completa** ([preparo](v417-preparacao-01dez.md)) · íntegra no MEMORY_2.md (movidas 24/11, 13/12)"),
    (" · `087b2b3881d097a2` · [v415](handoff-v415-custodia.md) PUBLICADA 26/11 · íntegra no MEMORY_2.md (movida 01/12)",
     " · `087b2b3881d097a2` · íntegra no MEMORY_2.md (movidas 01 e 13/12)"),
    ("— **feedback**: leitura da gerência é da gerência; abrir a fala antes de escrever “ele já disse”",
     "— **feedback**: abrir a fala antes de escrever “ele já disse”"),
    ("— do PowerShell, `--%` e aspas escapadas no /TR; conferir com `/Run` + arquivo regravado (0x80070002 = ação truncada)",
     "— do PowerShell, `--%` e aspas escapadas no /TR"),
    ("— só pelo PID que o agente criou; taskkill /IM python.exe derrubou web e MCPs",
     "— só pelo PID que o agente criou"),
    ("— **feedback do operador**: depois do selo vem só o transporte; adiantar tudo enquanto a rodada corre; não empilhar conferências",
     "— **feedback do operador**: depois do selo só o transporte; não empilhar conferências"),
    ("- [Pergunta nas quatro línguas](pergunta-nas-quatro-linguas.md) — TGL · teológica · linguística · jurídica",
     "- [Pergunta nas quatro línguas](pergunta-nas-quatro-linguas.md) — TGL · teológica · linguística · jurídica; **13/12: ir além não é erro: testar e perguntar**"),
    ("— **correção do operador**: «sem leitor» nunca nomeia entidade; o aberto é a fronteira clássica",
     "— **correção do operador**: «sem leitor» nunca nomeia entidade; **13/12: máquina lê o próprio código; o não é o relógio**"),
]
r1, r2 = M1.read_bytes(), M2.read_bytes()
t = r1.decode("utf-8")
nl = "\r\n" if r1.count(b"\r\n") > r1.count(b"\n") // 2 else "\n"
linhas_velhas, faltam = [], []
novo = t
for velho, curto in TROCAS:
    if novo.count(velho) != 1:
        faltam.append((novo.count(velho), velho[:70]))
        continue
    ln = next(x for x in novo.split(nl) if velho in x)
    linhas_velhas.append(ln)
    novo = novo.replace(velho, curto)
print("trocas: %d de %d | faltam: %s" % (len(linhas_velhas), len(TROCAS), faltam or "-"))
b1 = novo.encode("utf-8")
print("MEMORY.md: %d -> %d B (teto %d) | linhas %d" % (len(r1), len(b1), TETO, novo.count(nl)))
if faltam or len(b1) > TETO or "--seco" in sys.argv:
    raise SystemExit(0 if "--seco" in sys.argv and not faltam and len(b1) <= TETO else 3)
nl2 = "\r\n" if r2.count(b"\r\n") > r2.count(b"\n") // 2 else "\n"
bloco = ("## 13/12/2026 — linhas movidas do MEMORY.md (regra dos dois arquivos; íntegras, como estavam)" + nl2 + nl2
         + nl2.join(linhas_velhas) + nl2)
b2 = r2.rstrip(b"\r\n") + (nl2 * 2).encode() + bloco.encode("utf-8")
stamp = time.strftime("%Y%m%d_%H%M%S")
for p, raw, b in ((M2, r2, b2), (M1, r1, b1)):
    p.with_name(p.name + ".bak_" + stamp + "_c1").write_bytes(raw)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    tmp.replace(p)
assert len(M2.read_bytes()) > len(r2) and len(M1.read_bytes()) <= TETO
print("MEMORY_2.md: %d -> %d B" % (len(r2), len(b2)))
env = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo",
                    "13/12: indice de volta ao teto pela regra dos dois arquivos (nove ganchos encurtados; as linhas integras no MEMORY_2.md); v417 e as regras de 13/12 nos ganchos"],
                   capture_output=True, env=env)
print("pinar rc %d | %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").strip()[:300]))
