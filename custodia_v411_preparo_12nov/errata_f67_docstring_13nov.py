# -*- coding: utf-8 -*-
"""Conserta a nota AO LADO que a errata F67 (errata_f67_paridade_13nov.py) pôs no DOCSTRING de h0dn.py: lá o texto tinha uma barra
invertida antes do cifrão numa string não crua (SyntaxWarning). Troca só essa frase do docstring; o gatilho não muda. Backup de bytes."""
import hashlib, os, subprocess, sys, time
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\h0dn.py")
VELHO = "com o `\\$?` do Z), só a parte da F67:"
NOVO = "com o cifrão opcional depois do Z), só a parte da F67:"
b = ALVO.read_bytes(); t = b.decode("utf-8")
if NOVO in t and VELHO not in t:
    print("já consertado")
else:
    assert t.count(VELHO) == 1, "frase não achada exatamente uma vez - PARAR"
    bak = ALVO.with_name(ALVO.name + ".bak_%s_f67_docstring" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b); assert bak.read_bytes() == b
    n = t.replace(VELHO, NOVO, 1).encode("utf-8")
    tmp = ALVO.with_name(ALVO.name + ".tmp_f67d"); tmp.write_bytes(n); assert tmp.read_bytes() == n
    os.replace(tmp, ALVO); assert ALVO.read_bytes() == n
    print("consertado | backup", bak.name)
r = subprocess.run([sys.executable, "-W", "error", "-X", "utf8", "-c", "import ast,sys; ast.parse(open(sys.argv[1],encoding='utf-8').read())", str(ALVO)],
                   capture_output=True, text=True)
assert r.returncode == 0, "ainda há aviso de sintaxe: " + r.stderr[-400:]
print("ok: h0dn.py compila sem aviso (-W error) | sha16", hashlib.sha256(ALVO.read_bytes()).hexdigest()[:16])
