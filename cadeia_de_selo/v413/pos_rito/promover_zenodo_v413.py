# -*- coding: utf-8 -*-
"""promover_zenodo_v413.py -- gerencia c1, 21/11/2026: promove os dois depositos da custodia sobre o DOI da v413: o «registrado» ao topico
handoff-v413-custodia.md; o «indice» ao MEMORY_2.md (verbatim, ANTIGA e NOVA) e, com a fila\\PAUSA_VIGIA.json desta gerencia, a troca EXATA da
linha ANTIGA pela NOVA no MEMORY.md (conferida uma vez so', <= 24.000 B); backup de bytes; o pino e' gravado fora (memoria.py pinar)."""
import json, os, re, subprocess, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
M = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
ENV = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
REG, IDX = "claude-site/20261121_090715_zenodo_v413_registrado", "claude-site/20261121_090715_zenodo_v413_indice"


def mem(*a):
    r = subprocess.run([r"C:\Python314\python.exe", "-B", "-X", "utf8", str(M / "fila" / "memoria.py")] + list(a), capture_output=True, stdin=subprocess.DEVNULL, env=ENV, timeout=300)
    j = json.loads(r.stdout.decode("utf-8", "replace"))
    assert j.get("ok") is True, (a[:2], j)


dep = (M / "fila" / "depositos" / (IDX + ".md")).read_text(encoding="utf-8")
antiga = re.search(r"ANTIGA:\s*\n(- \[HANDOFF v413 [^\n]+)", dep).group(1).rstrip()
nova = re.search(r"NOVA:\s*\n(- \[HANDOFF v413 [^\n]+)", dep).group(1).rstrip()
pausa = M / "fila" / "PAUSA_VIGIA.json"
assert pausa.is_file() and "claude-c1" in json.loads(pausa.read_text(encoding="utf-8")).get("quem", ""), "sem a pausa da gerencia"
idx = M / "MEMORY.md"
raw = idx.read_bytes(); t = raw.decode("utf-8")
assert t.count(antiga) == 1, "a linha ANTIGA do deposito nao esta' uma vez so' no MEMORY.md"
mem("promover", REG, "--para", "handoff-v413-custodia.md"); print("promovido", REG.split("/")[1], "-> handoff-v413-custodia.md")
mem("promover", IDX, "--para", "MEMORY_2.md"); print("promovido", IDX.split("/")[1], "-> MEMORY_2.md")
raw = idx.read_bytes(); t = raw.decode("utf-8")
novo = t.replace(antiga, nova).encode("utf-8")
assert len(novo) <= 24000, ("passaria do teto", len(novo))
idx.with_name("MEMORY.md.bak_" + time.strftime("%Y%m%d_%H%M%S") + "_c1zen").write_bytes(raw)
tmp = idx.with_name("MEMORY.md.tmp_c1zen"); tmp.write_bytes(novo); assert tmp.read_bytes() == novo; tmp.replace(idx)
print("MEMORY.md: %d -> %d B (a linha do HANDOFF v413 com o DOI)" % (len(raw), len(novo)))
