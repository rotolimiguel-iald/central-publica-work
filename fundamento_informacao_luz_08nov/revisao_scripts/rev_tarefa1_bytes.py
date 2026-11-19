# -*- coding: utf-8 -*-
"""Revisor distinto, 13/11/2026: tarefa 1 (bytes). Somente leitura."""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()
M = Path(r"C:\IALD\Central de Patentes\memory")
ATL = M / "TGL_ATLAS.md"; BAK = M / "TGL_ATLAS.md.bak_20261113_210653"
REC = json.loads(Path(r"C:\IALD\Central de Patentes\work\fundamento_informacao_luz_08nov\RECIBO_ATLAS_DEFINICAO_20261113_210653.json").read_text(encoding="utf-8"))
new = ATL.read_bytes(); old = BAK.read_bytes()
print("novo", len(new), sha(new)); print("bak ", len(old), sha(old))
print("recibo antes", REC["antes"]); print("recibo depois", REC["depois"])
print("antes bate:", len(old) == REC["antes"]["bytes"] and sha(old) == REC["antes"]["sha256"])
print("depois bate:", len(new) == REC["depois"]["bytes"] and sha(new) == REC["depois"]["sha256"])
pos = REC["insercao_no_verbete"]["offset"]; n1 = REC["insercao_no_verbete"]["bytes"]; n2 = REC["acrescimo_no_fim"]["bytes"]
print("tamanhos:", len(new) - len(old), n1 + n2, len(new) - len(old) == n1 + n2)
seg1 = new[pos:pos + n1]
seg2 = new[len(new) - n2:]
print("seg1 sha bate:", sha(seg1) == REC["insercao_no_verbete"]["sha256"], sha(seg1))
print("seg2 sha bate:", sha(seg2) == REC["acrescimo_no_fim"]["sha256"], sha(seg2))
rest = new[:pos] + new[pos + n1:len(new) - n2]
print("remanescente == backup:", rest == old, sha(rest) == sha(old))
# alternativa: verificacao por prefixo/sufixo
print("prefixo identico:", new[:pos] == old[:pos], "| meio identico:", new[pos + n1:len(new) - n2] == old[pos:])
# fins de linha
print("seg1 repr:", repr(seg1.decode("utf-8")))
print("seg1 comeca com", repr(seg1[:4]), "CRLF count", seg1.count(b"\r\n"), "LF count", seg1.count(b"\n"))
ctx_before = old[max(0, pos - 300):pos]; ctx_after = old[pos:pos + 300]
print("antes do ponto (300 B) CRLF/LF:", ctx_before.count(b"\r\n"), ctx_before.count(b"\n"))
print("depois do ponto (300 B) CRLF/LF:", ctx_after.count(b"\r\n"), ctx_after.count(b"\n"))
print("contexto antes:", repr(ctx_before[-200:].decode("utf-8", "replace")))
print("contexto depois:", repr(ctx_after[:120].decode("utf-8", "replace")))
print("seg2 CRLF:", seg2.count(b"\r\n"), "LF solto:", seg2.count(b"\n") - seg2.count(b"\r\n"), "CR solto:", seg2.count(b"\r") - seg2.count(b"\r\n"))
print("cauda do backup (600 B) CRLF/LF:", old[-600:].count(b"\r\n"), old[-600:].count(b"\n"))
print("cauda backup repr:", repr(old[-300:].decode("utf-8", "replace")))
print("backup termina em:", repr(old[-4:]), "| seg2 comeca com:", repr(seg2[:6]), "| seg2 termina em:", repr(seg2[-6:]))
print("new termina em:", repr(new[-6:]))
# sentinela
S = "<!-- definicao:fonte_informacao_luz_psi:ratificada_13nov -->".encode("utf-8")
print("sentinela no novo:", new.count(S), "no backup:", old.count(S), "| posicao relativa ao fim:", len(new) - new.rindex(S))
print("seg1 contem a sentinela:", S in seg1)
# o seg2 e' valido utf-8?
seg2.decode("utf-8"); seg1.decode("utf-8"); print("utf-8 ok nos dois segmentos")
# BOM
print("BOM no novo?", new[:3] == b"\xef\xbb\xbf", "| backup:", old[:3] == b"\xef\xbb\xbf")
# 'linha vizinha' da linha ponteiro: ver os EOL da linha anterior e da seguinte
