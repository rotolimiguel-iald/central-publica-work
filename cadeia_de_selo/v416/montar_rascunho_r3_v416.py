# -*- coding: utf-8 -*-
"""montar_rascunho_r3_v416.py -- the third draft of the v416 page, spliced from the second draft and the new parts.

For each language: sections 2, 3 and 4 of the second draft are kept; section 1, the open items and the last section are replaced by
the new parts; the new sections 5 to 8 are inserted; the old sections 5, 6 and 7 become 9, 10 and 11; in the readings (section 10)
the item of the theorem of the reader is replaced and the new readings are appended. Every replacement is counted.
usage: python -X utf8 montar_rascunho_r3_v416.py"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "o_que_fica_claro_v416")
LANGS = {
    "pt": ("RASCUNHO_O_QUE_FICA_CLARO_v416_R2.md", "R3_partes_pt.md", "RASCUNHO_O_QUE_FICA_CLARO_v416_R3.md", "(seção 8)", "(seção 12)",
           "- **O teorema do leitor:**"),
    "en": ("RASCUNHO_O_QUE_FICA_CLARO_v416_R2_en.md", "R3_partes_en.md", "RASCUNHO_O_QUE_FICA_CLARO_v416_R3_en.md", "(section 8)", "(section 12)",
           "- **The theorem of the reader:**"),
}
for lang, (r2, partes, r3, ref_velha, ref_nova, leitor) in LANGS.items():
    t = open(os.path.join(D, r2), encoding="utf-8").read().replace("\r\n", "\n")
    p = {}
    for bloco in re.split(r"(?m)^@@@ ", open(os.path.join(D, partes), encoding="utf-8").read().replace("\r\n", "\n"))[1:]:
        k, corpo = bloco.split("\n", 1)
        p[k.strip()] = corpo.strip("\n")
    assert set(p) == {"S1", "NOVAS", "LEITOR", "LEITURAS_NOVAS", "S12", "S13"}, sorted(p)
    s = re.split(r"(?m)^## ", t)
    assert len(s) == 10 and all(s[i].startswith("%d. " % i) for i in range(1, 10)), [x[:12] for x in s]

    def renum(sec, velho, novo):
        assert sec.startswith("%d. " % velho)
        return "%d. " % novo + sec[len("%d. " % velho):]

    assert s[4].count(ref_velha) == 1
    s4 = s[4].replace(ref_velha, ref_nova)
    leit = renum(s[6], 6, 10).rstrip("\n").split("\n")
    idx = [i for i, ln in enumerate(leit) if ln.startswith(leitor)]
    assert len(idx) == 1, (lang, len(idx))
    leit[idx[0]] = p["LEITOR"]
    leit = "\n".join(leit) + "\n" + p["LEITURAS_NOVAS"] + "\n\n"
    out = (s[0] + p["S1"] + "\n\n" + "## " + s[2] + "## " + s[3] + "## " + s4 + p["NOVAS"] + "\n\n" + "## " + renum(s[5], 5, 9) + "## " + leit +
           "## " + renum(s[7], 7, 11) + p["S12"] + "\n\n" + p["S13"] + "\n")
    heads = re.findall(r"(?m)^## (\d+)\. ", out)
    assert heads == [str(i) for i in range(1, 14)], heads
    for k in ("{N_MODULOS}", "{E0}", "{E1}"):
        assert out.count(k) == 1, (lang, k, out.count(k))
    b = out.encode("utf-8")
    dst = os.path.join(D, r3)
    with open(dst + ".tmp", "wb") as f:
        f.write(b)
    assert os.path.getsize(dst + ".tmp") == len(b)
    os.replace(dst + ".tmp", dst)
    print(lang, r3, len(b), "B", hashlib.sha256(b).hexdigest()[:16], "| itens:", len(re.findall(r"(?m)^- ", out)), "| leituras em linha:",
          len(re.findall(r"(?m)^(?:Leitura|Reading) \[INPUT/ONTO\]: ", out)), "| marcadores de modulos:", re.findall(r"\{MODS:[a-z_0-9]+\}", out))
