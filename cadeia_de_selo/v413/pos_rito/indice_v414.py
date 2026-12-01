# -*- coding: utf-8 -*-
"""gerencia c1, 21/11/2026: aponta a v414 no indice (a linha da Missao ganha o link do topico v414-preparacao-21nov.md) e, para caber, encurta a
linha da Missao e a do HANDOFF v412; as antigas VERBATIM ao MEMORY_2.md. Exige a pausa da gerencia; <= 24.000 B; backup de bytes; pino fora."""
import json, re, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
M = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
assert "claude-c1" in json.loads((M / "fila" / "PAUSA_VIGIA.json").read_text(encoding="utf-8")).get("quem", "")
assert (M / "v414-preparacao-21nov.md").is_file()
idx, idx2 = M / "MEMORY.md", M / "MEMORY_2.md"
raw = idx.read_bytes(); nl = "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"; L = raw.decode("utf-8").split(nl)
TROCAS = [
    ("- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md)",
     "- [Missão: mover a última flag do um.py](missao-ultima-flag-um-py.md) — **v413 PUBLICADA 21/11 `c2e67bf2657a063e` 18498/18498** · [v413](v413-preparacao-19nov.md) · **[v414: execução por etapa](v414-preparacao-21nov.md)** · íntegras no MEMORY_2.md"),
    ("- [HANDOFF v412 — P = nP nas classes do dicionário da TGL](handoff-v412-custodia.md)",
     "- [HANDOFF v412 — P = nP nas classes do dicionário da TGL](handoff-v412-custodia.md) — **19/11: PUBLICADA** · íntegra no MEMORY_2.md"),
]
movidas = []
for pre, nova in TROCAS:
    ii = [k for k, x in enumerate(L) if x.startswith(pre)]
    assert len(ii) == 1, (pre[:40], len(ii))
    antiga = L[ii[0]]
    for a in re.findall(r"\]\(([^)]+\.md)\)", antiga):
        assert a in nova, ("perderia link", a)
    movidas.append(antiga); L[ii[0]] = nova
novo = nl.join(L).encode("utf-8")
print("MEMORY.md %d -> %d B" % (len(raw), len(novo)))
if len(novo) > 24000:
    raise SystemExit("RECUSO: passaria do teto; nada escrito")
raw2 = idx2.read_bytes(); nl2 = "\r\n" if raw2.count(b"\r\n") > raw2.count(b"\n") // 2 else "\n"
bloco = ("<!-- indice_21nov_movidas_para_a_v414 -->" + nl2 + "- (21/11, gerência c1, regra dos dois arquivos: estas linhas saíram VERBATIM do MEMORY.md quando a v414 entrou no índice)" + nl2 + nl2.join(movidas))
novo2 = raw2.rstrip(b"\r\n") + (nl2 * 2).encode() + bloco.encode("utf-8") + nl2.encode()
st = time.strftime("%Y%m%d_%H%M%S")
for p, b_, a_ in ((idx2, novo2, raw2), (idx, novo, raw)):
    p.with_name(p.name + ".bak_" + st + "_c1v414").write_bytes(a_)
    tmp = p.with_name(p.name + ".tmp_c1v414"); tmp.write_bytes(b_); assert tmp.read_bytes() == b_; tmp.replace(p)
print("escrito (backups .bak_%s_c1v414)" % st)
