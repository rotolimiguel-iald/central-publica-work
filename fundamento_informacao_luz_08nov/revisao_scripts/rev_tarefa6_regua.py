# -*- coding: utf-8 -*-
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ATL = Path(r"C:\IALD\Central de Patentes\memory\TGL_ATLAS.md")
REC = json.loads(Path(r"C:\IALD\Central de Patentes\work\fundamento_informacao_luz_08nov\RECIBO_ATLAS_DEFINICAO_20261113_210653.json").read_text(encoding="utf-8"))
new = ATL.read_bytes(); n1 = REC["insercao_no_verbete"]["bytes"]; pos = REC["insercao_no_verbete"]["offset"]; n2 = REC["acrescimo_no_fim"]["bytes"]
segs = {"verbete": new[pos:pos + n1].decode("utf-8"), "fim": new[len(new) - n2:].decode("utf-8")}
termos = [r"confirmad\w*", r"confirm\w*", r"CONFIRMED", r"provad\w*", r"PROVED", r"prova\w*", r"credita\w*", r"falsific\w*", r"gate", r"teorema", r"evidência", r"confirmação",
          r"Escrit[óo]rio", r"escritorio", r"senha", r"chave", r"token", r"\.env", r"password", r"CPF", r"CNPJ", r"OAB", r"@\w+\.\w+", r"iald_stack", r"psion_state", r"\d{3}\.\d{3}\.\d{3}-\d{2}",
          r"\bnão\b[^.]{0,40}(prova|teorema)"]
for nome, s in segs.items():
    print("=" * 70, nome, len(s))
    for t in termos[:-1]:
        for m in re.finditer(t, s, re.I):
            a = max(0, m.start() - 90); b = min(len(s), m.end() + 90)
            print(f"[{t}] ...{s[a:b]!r}...")
