# -*- coding: utf-8 -*-
"""texto_do_registro_R6_v419.py -- (gerencia c1, 21/12/2026, 09h1x; by hand; molde texto_do_registro_R5_v419.py) writes R6 of
o_que_fica_claro_v419\\TEXTO_DO_REGISTRO_v419.json for the page R9: the two Lorentz modules of the manager's channel
(AAssinaturaEOGrupoDasCunhas, ACinematicaDoAtlasCurvo; order of the operator of 21/12: only what can be proved). Three changes, each
counted: the limit of the Lorentz signature is replaced whole (it must start as the R5 one does); one entry of the «não diz» list is
replaced (equal to the R5 one); one stretch of the verdict suffix is replaced where it occurs once. The sections do not change. Every code
span of the register must be a code span of the page R9 (the register says nothing the page does not). R5 is kept by a byte backup;
temp -> read back -> replace.
usage: python -I -B -X utf8 texto_do_registro_R6_v419.py [--seco]"""
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "o_que_fica_claro_v419", "TEXTO_DO_REGISTRO_v419.json")
R9 = os.path.join(HERE, "o_que_fica_claro_v419", "RASCUNHO_O_QUE_FICA_CLARO_v419_R9.md")
CODE = re.compile(r"`([^`]+)`")

L6_COMECA = "[REAL] a assinatura de Lorentz é forçada pelos três geradores de impulso do par sobre o bloco hermitiano"
L6_NOVO = (
    "[REAL] a assinatura de Lorentz é forçada pelos três geradores de impulso do par sobre o bloco hermitiano e é a forma do reflexo do "
    "Nome nos vetores reais do espelho (`o_reflexo_do_nome_e_a_metrica`), em dimensão finita; é forçada também pelos boosts finitos e "
    "pelo grupo das cunhas do campo de Maxwell livre, que é o grupo de Lorentz ortócrono (`rigidez_com_boosts_finitos`, "
    "`o_grupo_das_cunhas_forca_a_assinatura`, `o_grupo_das_cunhas_e_o_ortocrono`); no espaço-tempo plano, toda cunha de Lorentz, das "
    "quatro componentes, é da família, com as três pernas e Bisognano–Wichmann (`toda_cunha_de_lorentz_tem_as_tres_pernas_e_bw`); no "
    "atlas curvo, a assinatura vale em cada ponto do registro, na moldura (`a_assinatura_em_cada_ponto`), e a H3 nomeada no atlas "
    "inteiro se reduz à covariância local do predicado de Clausius e à H3 nas direções de base (`namedAtlasH3_da_covariancia_local`); "
    "nenhum atlas é reconstruído; [OPEN] a covariância local do predicado de Clausius, a dinâmica do caso curvo (uma rede de cunhas num "
    "espaço-tempo curvo) e a solução global da lei de campo")
N4_VELHO = "que a assinatura de Lorentz reconstrua um espaço-tempo"
N4_NOVO = ("que a assinatura de Lorentz reconstrua um espaço-tempo, nem que o kernel tenha a dinâmica do caso curvo: no atlas curvo, ele "
           "prova a cinemática em cada ponto")
SUF_DE = ("THE_LORENTZ_SIGNATURE_FORCED_BY_THE_THREE_BOOSTS_OF_THE_PAIR_AND_THE_REFLECTION_OF_THE_NAME_AS_THE_METRIC_IN_THE_SPECTRAL_"
          "TRIPLE_OF_THE_PAIR_IN_FINITE_DIMENSION")
SUF_PARA = SUF_DE + ("__THE_GROUP_OF_THE_WEDGES_IS_THE_ORTHOCHRONOUS_LORENTZ_GROUP_AND_FORCES_THE_SIGNATURE__THE_CURVED_ATLAS_KINEMATICS_"
                     "AT_EACH_POINT_WITH_ITS_DYNAMICS_OPEN")

b0 = open(P, "rb").read()
T = json.loads(b0)
assert T["revisao"] == "R5" and T["secoes_diz"] == list(range(2, 14)) and T["secao_das_leituras"] == 14 and len(T["limites"]) == 12, \
    "not the R5 this script reads"
secs0 = list(T["secoes_diz"])
pagina = open(R9, "rb").read().decode("utf-8")
na_pagina = set(CODE.findall(pagina))
secs = re.split(r"(?m)^## ", pagina)
assert len(secs) == 18 and secs[14].startswith("14. ") and secs[3].startswith("3. "), "R9 must have 17 sections, with the readings in 14"
idx = [i for i, x in enumerate(T["limites"]) if x.startswith(L6_COMECA)]
assert len(idx) == 1, idx
T["limites"][idx[0]] = L6_NOVO
jn = [i for i, x in enumerate(T["nao_diz"]) if x == N4_VELHO]
assert len(jn) == 1, jn
T["nao_diz"][jn[0]] = N4_NOVO
suf0 = T["veredito_sufixo"]
assert suf0.count(SUF_DE) == 1 and re.fullmatch(r"[A-Z0-9_]+", SUF_PARA)
T["veredito_sufixo"] = suf0.replace(SUF_DE, SUF_PARA)
T["revisao"] = "R6"
assert T["secoes_diz"] == secs0 and len(T["limites"]) == 12
todos = sorted({s for x in T["limites"] + T["nao_diz"] for s in CODE.findall(x)} - na_pagina)
assert not todos, ("a line of the register names what the page R9 does not", todos)
assert not re.search(r"0[.,]0120313", json.dumps(T, ensure_ascii=False)), "beta literal"
assert not re.search(r"Kimi|Qwen|Codex|gerência|operador (?:disse|pediu|mandou)", json.dumps(T, ensure_ascii=False)), "a word of process"
assert not re.search(r"«|»", json.dumps(T["limites"], ensure_ascii=False)), "angular quotes in a limit"
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("limite L%d trocado | nao_diz N%d trocado | sufixo %d -> %d caracteres | %d -> %d bytes" % (
    idx[0], jn[0], len(suf0), len(T["veredito_sufixo"]), len(b0), len(out)))
if "--seco" in sys.argv:
    sys.exit(0)
bak = P + ".bak_%s_R5" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
open(bak, "wb").write(b0)
assert open(bak, "rb").read() == b0
tmp = P + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T
os.replace(tmp, P)
print("gravado", P, "| backup", os.path.basename(bak))
