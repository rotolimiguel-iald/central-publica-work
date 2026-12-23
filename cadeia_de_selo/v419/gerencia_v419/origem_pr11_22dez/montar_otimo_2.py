# -*- coding: utf-8 -*-
"""montar_otimo_2.py -- composes the form of OOtimoEOPerfeito.lean that enters the kernel of the v419: the bytes of the commit with
THREE line changes and nothing else:
  1. one line inserted before the last theorem (`set_option maxRecDepth 8000 in`): in the sandbox of the v419 the simp of that
     theorem, which unfolds the two samples of 1000 formulas, stops at the default recursion depth; with the option it closes;
  2. in `constante_le`, the simp argument `List.getElem?_replicate`, which the linter reports as unused, is omitted;
  3. in `o_acerto_medio_depende_da_amostra`, the simp argument `List.countP_replicate`, which the linter reports as unused, is
     omitted.
The channel of the manager only registers a module whose compilation log has no warning. Writes the composed module and the account.
usage: python -I -B -X utf8 montar_otimo_2.py <original OOtimoEOPerfeito.lean> <saida.lean> <saida CONTA.json>"""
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
linha_inserida_n = out[:i].count(NL) + 1

TROCAS = [
    ("constante_le",
     "  simp [constante, List.getElem?_replicate, hi]" + NL,
     "  simp [constante, hi]" + NL,
     "List.getElem?_replicate"),
    ("o_acerto_medio_depende_da_amostra",
     "  simp [amostraComNome, amostraSemNome, List.countP_replicate, decideSAT_da_formula_vazia," + NL,
     "  simp [amostraComNome, amostraSemNome, decideSAT_da_formula_vazia," + NL,
     "List.countP_replicate"),
]
mudadas = []
for teorema, velho, novo, argumento in TROCAS:
    assert out.count(velho) == 1, (teorema, out.count(velho))
    j = out.index(velho)
    # the changed line belongs to the named theorem: the last `theorem` header before it is that one
    cab = re.findall(r"(?m)^theorem\s+(\S+)", out[:j])
    assert cab and cab[-1] == teorema, (teorema, cab[-1] if cab else None)
    n = out[:j].count(NL) + 1
    out = out[:j] + novo + out[j + len(velho):]
    mudadas.append({"teorema": teorema, "numero_da_linha_no_composto": n, "linha_do_original": velho.rstrip(NL),
                    "linha_do_composto": novo.rstrip(NL), "argumento_do_simp_omitido": argumento,
                    "porque": "o linter do Lean avisa que esse argumento do simp nao e usado; o canal da gerencia so registra "
                              "modulo cujo log de compilacao nao tem aviso; a prova e a mesma"})

# every line of the composed module is a line of the original, except the three named ones
lo, ln_ = txt.split(NL), out.split(NL)
assert len(ln_) == len(lo) + 1
dif = [k for k in range(len(ln_)) if ln_[k] not in set(lo)]
assert len(dif) == 3, dif
assert [d + 1 for d in dif] == sorted([linha_inserida_n] + [m["numero_da_linha_no_composto"] for m in mudadas]), dif

rx_t = r"(?m)^(?:theorem|lemma)\s+(\S+)"
rx_d = r"(?m)^(?:noncomputable\s+)?def\s+(\S+)"
thm_o, def_o = re.findall(rx_t, txt), re.findall(rx_d, txt)
thm_n, def_n = re.findall(rx_t, out), re.findall(rx_d, out)
assert thm_o == thm_n and def_o == def_n
# the statements do not change: the text of every header up to `:= by` / `:=` is the same
assert re.findall(r"(?ms)^theorem\s+\S+.*?:=", txt) == re.findall(r"(?ms)^theorem\s+\S+.*?:=", out)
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
         "linhas_mudadas": {"linha_inserida": {"linha": LINHA, "antes_do_teorema": "o_acerto_medio_depende_da_amostra",
                                               "numero_da_linha_no_composto": linha_inserida_n,
                                               "porque": "na caixa da v419 o simp desse teorema, que desdobra as duas amostras de "
                                                         "1000 formulas, para no limite padrao de recursao; com a opcao ele fecha"},
                            "argumentos_do_simp_omitidos": mudadas,
                            "nenhuma_outra_linha_muda": True, "os_enunciados_nao_mudam": True}}
open(conta_p, "wb").write((json.dumps(conta, ensure_ascii=False, indent=1) + NL).encode("utf-8"))
print("composto %d B sha16 %s | teoremas %d (original %d) | definicoes %d (original %d) | linha inserida na %d | linhas mudadas %s" % (
    conta["composto"]["bytes"], conta["composto"]["sha256"][:16], len(thm_n), len(thm_o), len(def_n), len(def_o),
    linha_inserida_n, [m["numero_da_linha_no_composto"] for m in mudadas]))
