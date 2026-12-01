# -*- coding: utf-8 -*-
"""Deposita «a interface do Um» pelo memoria.py (confere quem, tipo e estatuto no ato), com o mesmo corpo do 20261121_182411 (recusado
pelo estatuto composto), e muda o 20261121_175244 (o do «quem» errado, colocado à mão) para work\\um_interface_21nov\\depositos_nao_aceitos\\
sem apagar. claude-site-custodia, 21/11/2026."""
import shutil
import subprocess
import sys
from pathlib import Path

FILA = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila")
DEP = FILA / "depositos" / "claude-site"
W = Path(r"C:\IALD\Central de Patentes\work\um_interface_21nov")
UI = Path(r"C:\IALD\um_interface")
OBRA = Path(r"C:\IALD\Central de Patentes\work\interface_um_20261108")

orig = DEP / "20261121_182411_a_interface_do_um.md"
t = orig.read_text(encoding="utf-8")
assert t.startswith("---\n")
corpo = t.split("\n---\n", 1)[1].lstrip("\n")
txt = W / "texto_deposito_a_interface_do_um.md"
txt.write_text(corpo, encoding="utf-8")
fontes = [W / "OPERADOR_21nov_a_interface_do_um_democratizar_a_tgl_verbatim.txt", W / "OPERADOR_21nov_decisoes_da_interface_do_um_verbatim.txt",
          UI / "MEMORIA.md", UI / "package.json", UI / "scripts" / "um-api.mjs", OBRA / "REVISAO_022.json", OBRA / "VERIFICACAO_023.json"]
cmd = [sys.executable, "-X", "utf8", str(FILA / "memoria.py"), "depositar", "--quem", "claude-site", "--tipo", "project", "--estatuto", "INPUT",
       "--alvo", "novo:a-interface-do-um-21nov", "--texto-arquivo", str(txt), "--slug", "a_interface_do_um"]
for f in fontes:
    if f.is_file():
        cmd += ["--fonte", str(f)]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print("memoria.py depositar rc", r.returncode, "|", (r.stdout + r.stderr).strip()[-700:])
if r.returncode != 0:
    sys.exit(1)
velho = DEP / "20261121_175244_a_interface_do_um.md"
if velho.is_file():
    dst = W / "depositos_nao_aceitos"
    dst.mkdir(exist_ok=True)
    shutil.move(str(velho), str(dst / velho.name))
    print("movido (não apagado):", velho.name, "->", dst)
