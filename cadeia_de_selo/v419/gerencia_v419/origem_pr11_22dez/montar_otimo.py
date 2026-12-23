# -*- coding: utf-8 -*-
"""montar_otimo.py -- composes the form of OOtimoEOPerfeito.lean that enters the kernel of the v419: the bytes of the commit with ONE
line inserted before the last theorem (`set_option maxRecDepth 8000 in`). In the sandbox of the v419 the simp of that theorem, which
unfolds the two samples of 1000 formulas, stops at the default recursion depth; with the option it closes. Nothing else changes.
Writes the composed module and the account.
usage: python -I -B -X utf8 montar_otimo.py <original OOtimoEOPerfeito.lean> <saida.lean> <saida CONTA.json>"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
orig_p, out_p, conta_p = sys.argv[1:4]
ob = open(orig_p, "rb").read()
assert b"\r" not in ob
txt = ob.decode("utf-8")
NL = chr(10)
ALVO = "/-- Parede: **O ACERTO MÉDIO DEPENDE DA AMOSTRA.** A máquina constante `true` acerta 988 das 1000" + NL
LINHA = "set_option maxRecDepth 8000 in"
assert txt.count(ALVO) == 1 and LINHA not in txt
i = txt.index(ALVO)
assert txt[i - 2:i] == NL + NL
out = txt[:i] + LINHA + NL + txt[i:]
assert out.replace(LINHA + NL, "", 1) == txt
rx_t = r"(?m)^(?:theorem|lemma)\s+(\S+)"
rx_d = r"(?m)^(?:noncomputable\s+)?def\s+(\S+)"
thm_o, def_o = re.findall(rx_t, txt), re.findall(rx_d, txt)
thm_n, def_n = re.findall(rx_t, out), re.findall(rx_d, out)
assert thm_o == thm_n and def_o == def_n
assert not os.path.exists(out_p), out_p
assert not os.path.exists(conta_p), conta_p
tmp = out_p + ".tmp"
open(tmp, "wb").write(out.encode("utf-8"))
assert open(tmp, "rb").read().decode("utf-8") == out
os.replace(tmp, out_p)
conta = {"original": {"sha256": hashlib.sha256(ob).hexdigest(), "bytes": len(ob), "teoremas": thm_o, "definicoes": def_o},
         "composto": {"sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(), "bytes": len(out.encode("utf-8")), "teoremas": thm_n,
                      "definicoes": def_n},
         "teoremas_que_ficam_com_o_nome_do_original": sorted(set(thm_o) & set(thm_n)),
         "teoremas_do_original_que_saem_porque_estao_na_pedra": sorted(set(thm_o) - set(thm_n)),
         "definicoes_do_original_que_saem_porque_estao_na_pedra": sorted(set(def_o) - set(def_n)),
         "teoremas_novos": sorted(set(thm_n) - set(thm_o)),
         "linha_inserida": {"linha": LINHA, "antes_do_teorema": "o_acerto_medio_depende_da_amostra",
                            "numero_da_linha_no_composto": out[:i].count(NL) + 1,
                            "porque": "na caixa da v419 o simp desse teorema, que desdobra as duas amostras de 1000 formulas, "
                                      "para no limite padrao de recursao; com a opcao ele fecha; nenhuma outra linha muda"}}
open(conta_p, "wb").write((json.dumps(conta, ensure_ascii=False, indent=1) + NL).encode("utf-8"))
print("composto %d B sha16 %s | teoremas %d (original %d) | definicoes %d (original %d) | linha inserida na %d" % (
    conta["composto"]["bytes"], conta["composto"]["sha256"][:16], len(thm_n), len(thm_o), len(def_n), len(def_o),
    conta["linha_inserida"]["numero_da_linha_no_composto"]))
