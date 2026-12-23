# -*- coding: utf-8 -*-
"""Takes TEXTO_DO_REGISTRO_v419.json from R16 to R17: the short phrasing of the wall of whoever stores gains the quantifier the
kernel theorem has (for each inhabitant, SOME number of pigeons), in the item of what the register does not say and in the token
of the verdict suffix. Byte backup of R16; temporary file; same file form (indent 1, accents not escaped).

usage: python -I -B -X utf8 fazer_registro_R17.py
"""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\o_que_fica_claro_v419\TEXTO_DO_REGISTRO_v419.json"
b = open(P, "rb").read()
r = json.loads(b.decode("utf-8"))
if r["revisao"] != "R16":
    print("RECUSA: esperava R16, achei", r["revisao"])
    sys.exit(1)
assert (json.dumps(r, ensure_ascii=False, indent=1)).encode("utf-8") == b.rstrip(b"\n"), "a forma do arquivo nao e' indent 1"
termina_com_nl = b.endswith(b"\n")
assert len(r["limites"]) == 15 and len(r["nao_diz"]) == 24


def troca(texto, velho, novo, onde):
    n = texto.count(velho)
    if n != 1:
        print("RECUSA em", onde, ": esperava 1 ocorrencia, achei", n)
        sys.exit(1)
    return texto.replace(velho, novo)


VELHO = "ela só diz que quem habita a fronteira não tem essa lista escrita por inteiro na fita"
ks = [k for k, x in enumerate(r["nao_diz"]) if VELHO in x]
assert len(ks) == 1, ks
r["nao_diz"][ks[0]] = troca(r["nao_diz"][ks[0]], VELHO,
                            "ela só diz que quem habita a fronteira não tem, em algum número de pombos, essa lista escrita por "
                            "inteiro na fita", "o item do que nao diz")
s = troca(r["veredito_sufixo"], "__WHOEVER_INHABITS_THE_FRONTIER_DOES_NOT_STORE_THAT_SHADOW_ON_THE_TAPE__",
          "__FOR_EVERY_INHABITANT_OF_THE_FRONTIER_SOME_PIGEONHOLE_WHOSE_SHADOW_IT_NEVER_STORES_ON_THE_TAPE__", "o sufixo")
assert all(ch.isupper() or ch.isdigit() or ch == "_" for ch in s), "o sufixo so' tem maiusculas, digitos e sublinhado"
r["veredito_sufixo"] = s
r["revisao"] = "R17"
assert len(r["limites"]) == 15 and len(r["nao_diz"]) == 24

novo = json.dumps(r, ensure_ascii=False, indent=1).encode("utf-8") + (b"\n" if termina_com_nl else b"")
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
with open(P + ".bak_" + ts + "_R16", "wb") as f:
    f.write(b)
assert os.path.getsize(P + ".bak_" + ts + "_R16") == len(b)
tmp = P + ".tmp"
with open(tmp, "wb") as f:
    f.write(novo)
assert os.path.getsize(tmp) == len(novo)
os.replace(tmp, P)
print("registro R16 -> R17 |", len(b), "->", len(novo), "bytes | limites", len(r["limites"]), "| nao_diz", len(r["nao_diz"]),
      "| sufixo", len(r["veredito_sufixo"]), "caracteres | backup", ts)
