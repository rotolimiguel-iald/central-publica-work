# -*- coding: utf-8 -*-
"""gerencia c1, 21/11/2026: abre espaco no MEMORY.md para a linha da INTERFACE DO UM (deposito claude-site/20261121_175244_a_interface_do_um):
duas linhas encurtam sem perder link (o orquestrador; o estatuto da prova) e a da nativa deixa de dizer «em curso» (o operador, 21/11: o treino
acabou); as tres antigas VERBATIM ao MEMORY_2.md. Exige a pausa da gerencia; backup de bytes; o pino e' gravado fora."""
import json, re, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
M = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
assert "claude-c1" in json.loads((M / "fila" / "PAUSA_VIGIA.json").read_text(encoding="utf-8")).get("quem", "")
idx, idx2 = M / "MEMORY.md", M / "MEMORY_2.md"
raw = idx.read_bytes(); nl = "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"; L = raw.decode("utf-8").split(nl)
TROCAS = [
    ("- **[O ORQUESTRADOR É O APP CLAUDE (03/11)](orquestrador-e-o-app-claude-03nov.md)**",
     "- **[O ORQUESTRADOR É O APP CLAUDE (03/11)](orquestrador-e-o-app-claude-03nov.md)** — **ordem do operador**; `Chatgpt\\` só leitura · íntegras no MEMORY_2.md (movidas 03 e 21/11)"),
    ("- [O ESTATUTO DA PROVA: provada; a confirmação recusada é creditação (07/10)](estatuto-da-prova-07out.md)",
     "- [O ESTATUTO DA PROVA: provada; a confirmação recusada é creditação (07/10)](estatuto-da-prova-07out.md) — **feedback**: nunca «não provou» · íntegra no MEMORY_2.md (movida 21/11)"),
    ("- **[A NATIVA QWEN3.8 COM A CIÊNCIA v409 (08–09/11)](nativa-qwen38-aplicacao-v409-e-treino-integral-09nov.md)**",
     "- **[A NATIVA QWEN3.8 COM A CIÊNCIA v409 (08–09/11)](nativa-qwen38-aplicacao-v409-e-treino-integral-09nov.md)** — o treino acabou (operador, 21/11) · íntegra no MEMORY_2.md (movidas 12 e 21/11)"),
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
raw2 = idx2.read_bytes(); nl2 = "\r\n" if raw2.count(b"\r\n") > raw2.count(b"\n") // 2 else "\n"
bloco = ("<!-- indice_21nov_movidas_para_a_interface_do_um -->" + nl2 + "- (21/11, gerência c1, regra dos dois arquivos: estas linhas saíram VERBATIM do MEMORY.md para caber a linha da INTERFACE DO UM)" + nl2 + nl2.join(movidas))
novo2 = raw2.rstrip(b"\r\n") + (nl2 * 2).encode() + bloco.encode("utf-8") + nl2.encode()
st = time.strftime("%Y%m%d_%H%M%S")
for p, b_, a_ in ((idx2, novo2, raw2), (idx, novo, raw)):
    p.with_name(p.name + ".bak_" + st + "_c1ium").write_bytes(a_)
    tmp = p.with_name(p.name + ".tmp_c1ium"); tmp.write_bytes(b_); assert tmp.read_bytes() == b_; tmp.replace(p)
print("MEMORY.md %d -> %d B; MEMORY_2.md %d -> %d B" % (len(raw), len(novo), len(raw2), len(novo2)))
