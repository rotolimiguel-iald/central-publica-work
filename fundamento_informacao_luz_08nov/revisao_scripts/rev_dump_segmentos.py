# -*- coding: utf-8 -*-
"""Revisor distinto: imprime o registro inserido, o verbete inteiro e o cabecalho do Atlas (somente leitura)."""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()
ATL = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
REC = json.loads(Path(r"C:\IALD\Central de Patentes\work\fundamento_informacao_luz_08nov\RECIBO_ATLAS_DEFINICAO_20261113_210653.json").read_text(encoding="utf-8"))
REG13 = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_13out_registro_verbatim.txt")
new = ATL.read_bytes()
print("REG13 existe:", REG13.is_file(), "sha16:", sha(REG13.read_bytes())[:16] if REG13.is_file() else None)
pos = REC["insercao_no_verbete"]["offset"]; n1 = REC["insercao_no_verbete"]["bytes"]; n2 = REC["acrescimo_no_fim"]["bytes"]
seg2 = new[len(new) - n2:].decode("utf-8").replace("\r\n", "\n")
print("=== REGISTRO DO FIM ===")
print(seg2)
print("=== VERBETE (do titulo ao ponteiro e ao verbete seguinte) ===")
tit = "**Memória = separar o registro da inscrição**".encode("utf-8")
i0 = [m.start() for m in re.finditer(re.escape(tit), new)]
print("ocorrencias do titulo:", len(i0), [(o, new[:o].count(b"\n") + 1) for o in i0][:12])
sec2 = new.index("## II. DICIONÁRIO A–Z".encode("utf-8")); sec3 = new.index("## III. AS PEDRAS".encode("utf-8"))
dentro = [o for o in i0 if sec2 < o < sec3]
o = dentro[0]
print("linha do verbete:", new[:o].count(b"\n") + 1, "| linha do ponteiro:", new[:pos + 4].count(b"\n") + 1)
print(new[o:pos + n1 + 400].decode("utf-8").replace("\r\n", "\n"))
print("=== CABECALHO (primeiras 25 linhas) ===")
print(new[:3500].decode("utf-8", "replace").replace("\r\n", "\n"))
