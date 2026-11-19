# -*- coding: utf-8 -*-
"""Revisor distinto, 13/11/2026: tarefas 2 e 3 (verbatim, hashes e fatos). Somente leitura."""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()
M = Path(r"C:\IALD\Central de Patentes\memory")
ATL = M / "TGL_ATLAS.md"
REC = json.loads(Path(r"C:\IALD\Central de Patentes\work\fundamento_informacao_luz_08nov\RECIBO_ATLAS_DEFINICAO_20261113_210653.json").read_text(encoding="utf-8"))
NOTA = Path(r"C:\IALD\TUNEL_CLAUDE_APP\H5_fundamento_informacao_luz\DEFINICAO_FONTE_INFORMACAO_LUZ_PSI_08nov.md")
COPIA = Path(r"C:\IALD\Central de Patentes\work\fundamento_informacao_luz_08nov\DEFINICAO_FONTE_INFORMACAO_LUZ_PSI_08nov.md")
O10 = Path(r"C:\IALD\TUNEL_CLAUDE_APP\ORDEM_010_incorporar_fonte_informacao_luz_ao_atlas.md")
RAT = Path(REC["ratificacao"]["path"])
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
new = ATL.read_bytes(); n2 = REC["acrescimo_no_fim"]["bytes"]
seg2 = new[len(new) - n2:].decode("utf-8")
seg2n = seg2.replace("\r\n", "\n")
nb = NOTA.read_bytes()
print("nota bytes:", len(nb), "CRLF:", nb.count(b"\r\n"), "LF:", nb.count(b"\n"))
nl = nb.decode("utf-8").replace("\r\n", "\n").split("\n")
print("linhas da nota:", len(nl))
print("--- TAREFA 2: verbatim")
trechos = [(13, 27), (31, 32), (99, 107), (109, 109), (113, 118), (120, 120), (124, 124), (128, 128), (132, 137), (141, 141)]
pos_ant = -1
for a, b in trechos:
    blk = "\n".join(nl[a - 1:b])
    ok_exact = blk in seg2n
    # linha a linha
    linhas_ok = [(nl[i] in seg2n.split("\n")) for i in range(a - 1, b)]
    idx = seg2n.find(blk)
    # as linhas aparecem em ordem e consecutivas no registro?
    seg_lines = seg2n.split("\n")
    consec = False
    for s in range(len(seg_lines)):
        if seg_lines[s:s + (b - a + 1)] == nl[a - 1:b]:
            consec = True; break
    # tolerando espacos finais
    blk_r = "\n".join(l.rstrip() for l in nl[a - 1:b])
    seg_r = "\n".join(l.rstrip() for l in seg_lines)
    print(f"linhas {a}-{b}: bloco exato no registro={ok_exact}; linha a linha todas presentes={all(linhas_ok)}; consecutivas={consec}; ignorando espaco final={blk_r in seg_r}; ordem crescente={idx > pos_ant}")
    if idx >= 0: pos_ant = idx
    if not ok_exact:
        for i in range(a - 1, b):
            if nl[i] not in seg_lines:
                print("   FALTA linha", i + 1, repr(nl[i]))
# Alguma linha das faixas indicadas e' vazia? (linhas vazias entre blocos)
print("--- trechos verbatim: ha trecho do registro citado como verbatim fora das faixas?")
# extrai os rotulos "(verbatim da nota, linhas ...)"
for m in re.finditer(r"\(verbatim da nota, linhas ([^)]*)\)", seg2n):
    print("  rotulo:", m.group(0))

print("--- TAREFA 3: hashes e fatos")
print("nota sha256:", sha(nb), "== recibo:", sha(nb) == REC["nota"]["sha256"])
print("citada no registro?", REC["nota"]["sha256"] in seg2, "| bytes citados:", re.findall(r"\((\d+) bytes, sha256", seg2), "| reais:", len(nb))
print("copia de trabalho sha:", sha(COPIA.read_bytes()), "== nota:", sha(COPIA.read_bytes()) == sha(nb))
rb = RAT.read_bytes()
print("ratificacao sha256:", sha(rb), "== recibo:", sha(rb) == REC["ratificacao"]["sha256"], "| citada no registro:", sha(rb) in seg2)
print("nome do arquivo da fala citado no registro:", RAT.name in seg2)
frase = "Sim ratifico a fala como minha"
print("frase em « »:", re.findall(r"«([^»]*)»", seg2))
for f in re.findall(r"«([^»]*)»", seg2):
    print("   «%s» no arquivo da fala:" % f, f.encode("utf-8") in rb, "| 'definição do operador, recebida e condensada nesta nota' na nota:", f.encode("utf-8") in nb)
o10 = O10.read_text(encoding="utf-8")
m = re.search(r"\*\*SHA-256:\*\* `([0-9a-f]{64})`", o10)
print("ORDEM 010 declara:", m.group(1), "== nota:", m.group(1) == sha(nb))
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
ver = selo.get("um_version"); pin = selo["sha256"]["um.py"][:16]
print("selo: um_version", ver, "| pino16", pin, "| recibo:", REC["selo"])
print("registro cita v411:", "v411" in seg2, "| pino no registro:", pin in seg2, "| ocorrencias do pino:", seg2.count(pin))
um = NOS / "um.py"; print("um.py sha16 == pino:", sha(um.read_bytes())[:16] == pin)
# todos os hashes (hex 16+) citados no registro e se batem com algum arquivo conhecido
hexes = set(re.findall(r"\b[0-9a-f]{16,64}\b", seg2))
print("hashes hex no registro:", sorted(hexes))
# rotulo de hora e data
print("primeira linha util:", seg2n.strip().split("\n")[0][:260])
