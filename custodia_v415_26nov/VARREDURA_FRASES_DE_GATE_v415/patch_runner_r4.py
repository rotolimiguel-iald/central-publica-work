# -*- coding: utf-8 -*-
"""runner v78 r4 e pedra genérica (26/11/2026 ~17h30), pela varredura dirigida da custódia v415 e pela ratificação da gerência c1 (R4-1 a R4-8,
o R4-3 com a marca de validade, e o item (a) do nó internal_closure). Cada troca é ao lado: a linha anterior fica como comentário; as frases
gerais sobre o gate levam a condição do r3 (_gate_do_cofre(CUSTODY_DIR)["aceito"]; no render do qg_gate, _final), e o texto antigo fica para os
cofres em que o gate não se moveu. A frase ratificada (FR) vem de tools\\custodia_g1\\gate_movido.py, em ASCII, e é conferida contra a da pedra.
Backup de bytes; CRLF preservado; ast.parse antes de gravar; as duas cópias da pedra ficam idênticas. Só grava com --aplicar."""
import ast
import hashlib
import os
import sys
import time

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import gate_movido, util  # noqa: E402

APLICAR = "--aplicar" in sys.argv
RUN = r"C:\IALD\Central de Patentes\fronteira_tgl\runner\one_fronteira.py"
GEN_T = r"C:\IALD\Central de Patentes\tools\custodia_g1\generico\custodia_generica.py"
GEN_R = r"C:\IALD\Central de Patentes\fronteira_tgl\runner\custodia_generica.py"
NL = "\r\n"
FR = util.ascii_sem_acento(gate_movido.FRASES["pt"][1])
assert FR.startswith("o gate alcancou o degrau da prova final pelos dois caminhos") and FR.endswith("e validade, nao creditacao"), FR
TS = time.strftime("%Y%m%d_%H%M%S")
COM = "# AO LADO (26/11/2026, runner v78 r4; varredura dirigida da custodia v415, redacao ratificada pela gerencia c1): "


def troca(s, velha, nova, rotulo):
    n = s.count(velha)
    assert n == 1, "%s: âncora achada %d vezes" % (rotulo, n)
    return s.replace(velha, nova, 1)


# ============================================================ o runner
b = open(RUN, "rb").read()
s = b.decode("utf-8")
assert b.count(b"\n") == b.count(b"\r\n")

# a constante FR, logo depois do _gate_do_cofre
anc = ('                "autorizado_nesta_custodia": False, "igual_ao_do_cofre_anterior": False, "erro": repr(e)}' + NL + NL + NL +
       "def _medir_v368_arco_v358_v368():")
s = troca(s, anc, anc.split(NL + NL + NL)[0] + NL + NL + NL +
          COM + "a frase do gate, em ASCII, palavra por palavra (tools\\custodia_g1\\gate_movido.py, FRASES['pt'][1])" + NL +
          'FR_GATE_PROVA_FINAL_ASCII = "' + FR + '"' + NL + NL + NL + "def _medir_v368_arco_v358_v368():", "FR")

# R4-1: a leitura do D1 CAMB v366 no arco (sem condição)
I33 = " " * 33
v1 = I33 + '"leitura": "TENSAO no limiar, nao falsificacao; cosmologia jamais vira prova matematica; o gate nao se move"},' + NL
s = troca(s, v1, I33 + COM + "R4-1; a frase geral envelheceu, a do rito vale em qualquer versao. Era:" + NL +
          I33 + '#     "leitura": "TENSAO no limiar, nao falsificacao; cosmologia jamais vira prova matematica; o gate nao se move"},' + NL +
          I33 + '"leitura": "TENSAO no limiar, nao falsificacao; cosmologia jamais vira prova matematica; este rito nao move o gate"},' + NL, "R4-1")

# R4-2: o esperado da revisão geral v357 (sem condição)
v2a = '        "registro_de_vereditos_no_artigo": {"pt": n_pt, "en": n_en, "esperado": ">= 242 (v357); os 242 nomes intactos conferidos pela pedra arco_v358_v368", "ok": registro_ok,' + NL
s = troca(s, v2a, "        " + COM + "R4-2; «intactos» dizia mais do que a pedra confere. Era:" + NL +
          '        #     "registro_de_vereditos_no_artigo": {"pt": n_pt, "en": n_en, "esperado": ">= 242 (v357); os 242 nomes intactos conferidos pela pedra arco_v358_v368", "ok": registro_ok,' + NL +
          '        "registro_de_vereditos_no_artigo": {"pt": n_pt, "en": n_en, "esperado": ">= 242 (v357); os 242 nomes da v357 presentes no registro, conferidos pela pedra arco_v358_v368 (os que mudaram de valor ficam em mudados_desde_v357, no arco)", "ok": registro_ok,' + NL, "R4-2")

# R4-7: o render, nó qg_gate (só quando _final)
v7 = '                      "desc": ((f"{_verd}: o gate tem QUATRO selos legitimos e a maquina os escala SOZINHA, fail-closed. "' + NL
s = troca(s, v7, "                      " + COM + "R4-7; com _final, a frase do gate e os quatro degraus ao lado. Era:" + NL +
          '                      #     "desc": ((f"{_verd}: o gate tem QUATRO selos legitimos e a maquina os escala SOZINHA, fail-closed. "' + NL +
          '                      "desc": ((f"{_verd}: " + ((FR_GATE_PROVA_FINAL_ASCII + ". Ao lado, sem mudanca, os QUATRO degraus legitimos, que a maquina escala SOZINHA, fail-closed: ")' + NL +
          '                                               if _final else "o gate tem QUATRO selos legitimos e a maquina os escala SOZINHA, fail-closed. ") +' + NL, "R4-7")

# (a): o render, nó internal_closure (com a condição do r3)
I31 = " " * 31
va = (I31 + '"descricao PROVADA da natureza. O GATE NAO MUDA (segue FORMALLY_CLOSED__NATURE_TEST_"' + NL +
      I31 + '"COMPLETED; teste unilateral, nao-falsificado != confirmado). FICA FORA, nomeado: "' + NL)
s = troca(s, va, I31 + COM + "item (a); a frase geral do gate pede condicao. Eram:" + NL +
          I31 + '#     "descricao PROVADA da natureza. O GATE NAO MUDA (segue FORMALLY_CLOSED__NATURE_TEST_"' + NL +
          I31 + '#     "COMPLETED; teste unilateral, nao-falsificado != confirmado). FICA FORA, nomeado: "' + NL +
          I31 + '"descricao PROVADA da natureza. " +' + NL +
          I31 + '("OS QUATRO DEGRAUS NAO MUDAM (seguem FORMALLY_CLOSED__NATURE_TEST_COMPLETED; teste unilateral, nao-falsificado != confirmado); "' + NL +
          I31 + ' "o gate do selo esta no degrau da prova final, ao lado; validade, nao creditacao. " if _gate_do_cofre(CUSTODY_DIR)["aceito"] else' + NL +
          I31 + ' "O GATE NAO MUDA (segue FORMALLY_CLOSED__NATURE_TEST_COMPLETED; teste unilateral, nao-falsificado != confirmado). ") +' + NL +
          I31 + '"FICA FORA, nomeado: "' + NL, "(a)")

# o stdout: a condição calculada uma vez, antes da linha da estação
L70_ini = "    print(f\"[fronteira v28] (e) SELO VIVO (v198) conferido TIPADO pela sombra da ESTACAO (fail-closed): "
assert s.count(L70_ini) == 1
s = s.replace(L70_ini, "    " + COM + "R4-3 a R4-6; a condicao do r3, uma vez, para as linhas do stdout da estacao e do defeito de covariancia" + NL +
              '    _r4_aceito = _gate_do_cofre(CUSTODY_DIR)["aceito"]' + NL + L70_ini, 1)

# R4-3: stdout L70 (o rótulo da autocomparação, com a marca de validade)
v3 = " gate INALTERADO={station['selo_conferido_ao_vivo_v198']['gate_inalterado']}; CRUZADO com o CUSTODY_MANIFEST="
s = troca(s, v3, " {'gate lido = pino do mesmo selo (autocomparacao)' if _r4_aceito else 'gate INALTERADO'}={station['selo_conferido_ao_vivo_v198']['gate_inalterado']}"
          "{'; esta pedra nao move o gate: o gate do selo esta no degrau da prova final, com os quatro degraus ao lado; validade, nao creditacao' if _r4_aceito else ''}"
          "; CRUZADO com o CUSTODY_MANIFEST=", "R4-3")

# R4-4: stdout L71 (o espelho do nao_se_afirma[3] da estação)
#     (a mesma cauda está na régua da v169, da pedra i_am, herdada e fora do escopo: a âncora leva o trecho que só a linha da estação tem)
v4 = ("e NAO MOVE NENHUMA FLAG. CONFIRMED/PROVED afirmativos PROIBIDOS (pedra 112: confirmar e do observador humano); "
      "NOT_FALSIFIED != CONFIRMED; does_not_gate_core; gate INALTERADO (SEAL_UNMOVED); NAO e QG confirmada.\")" + NL)
s = troca(s, v4, ("e NAO MOVE NENHUMA FLAG. CONFIRMED/PROVED afirmativos PROIBIDOS (pedra 112: confirmar e do observador humano); "
                  "NOT_FALSIFIED != CONFIRMED; does_not_gate_core; {'esta pedra nao move o gate: o gate do selo esta no degrau da prova final, com os quatro degraus ao lado' if _r4_aceito else 'gate INALTERADO'} (SEAL_UNMOVED); NAO e QG confirmada.\")" + NL), "R4-4")

# R4-5: stdout L72 (o defeito de covariância; os dois valores das chaves RC-06)
v5 = ("GATE: o texto MUDOU e o gate NAO se moveu -- a raiz v134 segue prefixo EXATO (={covdef['selo_v198_conferido']['gate_raiz_v134_preservada_como_prefixo']}) "
      "e a redacao nova apenas DECLARA O ALCANCE (WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY / MORE_SENSITIVE_DATA_COULD_REVISE).\")" + NL)
s = troca(s, v5, ("GATE: {('o texto MUDOU e ' + FR_GATE_PROVA_FINAL_ASCII + ' (a raiz v134 e prefixo EXATO dos quatro degraus ao lado =' + str(covdef['selo_v198_conferido'].get('gate_raiz_v134_preservada_nos_quatro_degraus_ao_lado')) + '; do gate lido =' + str(covdef['selo_v198_conferido']['gate_raiz_v134_preservada_como_prefixo']) + ').') if _r4_aceito else "
                  "('o texto MUDOU e o gate NAO se moveu -- a raiz v134 segue prefixo EXATO (=' + str(covdef['selo_v198_conferido']['gate_raiz_v134_preservada_como_prefixo']) + ') e a redacao nova apenas DECLARA O ALCANCE (WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY / MORE_SENSITIVE_DATA_COULD_REVISE).')}\")" + NL), "R4-5")

# R4-6: stdout L80 (a régua da v198: a história e o presente)
v6 = "    print(f\"[fronteira v30] REGUA (v198): o gate NAO se moveu -- ele passou a DECLARAR O PROPRIO ALCANCE (o teste da natureza foi completado DENTRO do bulk local, NA SENSIBILIDADE DISPONIVEL; dado mais sensivel PODE REVISAR). NOT_FALSIFIED"
s = troca(s, v6, "    print(f\"[fronteira v30] REGUA (v198): {('na v198 o gate nao se moveu, passou a DECLARAR O PROPRIO ALCANCE (o teste da natureza foi completado DENTRO do bulk local, NA SENSIBILIDADE DISPONIVEL; dado mais sensivel PODE REVISAR); hoje ' + FR_GATE_PROVA_FINAL_ASCII) if _r4_aceito else "
          "'o gate NAO se moveu -- ele passou a DECLARAR O PROPRIO ALCANCE (o teste da natureza foi completado DENTRO do bulk local, NA SENSIBILIDADE DISPONIVEL; dado mais sensivel PODE REVISAR)'}. NOT_FALSIFIED", "R4-6")

ast.parse(s)
nb = s.encode("utf-8")
assert nb.count(b"\n") == nb.count(b"\r\n")

# ============================================================ a pedra genérica (R4-8), nas duas cópias
g = open(GEN_T, "rb").read()
assert g == open(GEN_R, "rb").read(), "as duas cópias da pedra já divergem"
gs = g.decode("utf-8")
NLg = "\r\n" if b"\r\n" in g else "\n"
v8 = '                          ("qualquer veredito fisico (physical_verdict_allowed=False); ' + FR + '" if _mov else' + NLg
gs = troca(gs, v8, '                          ' + COM + "R4-8; na lista do que nao se afirma, a forma das outras quatro pedras. Era:" + NLg +
           '                          #     ("qualquer veredito fisico (physical_verdict_allowed=False); ' + FR + '" if _mov else' + NLg +
           '                          ("qualquer veredito fisico (physical_verdict_allowed=False); esta pedra nao move o gate: ' + FR + '" if _mov else' + NLg, "R4-8")
ast.parse(gs)
ng = gs.encode("utf-8")
if NLg == "\r\n":
    assert ng.count(b"\n") == ng.count(b"\r\n")

print("runner:", len(b), "->", len(nb), "B | sha16", hashlib.sha256(b).hexdigest()[:16], "->", hashlib.sha256(nb).hexdigest()[:16])
print("pedra :", len(g), "->", len(ng), "B | sha16", hashlib.sha256(g).hexdigest()[:16], "->", hashlib.sha256(ng).hexdigest()[:16], "| EOL", repr(NLg))
print("FR    :", FR)
if not APLICAR:
    print("MODO SECO: nada gravado")
    sys.exit(0)
for p, dados_velhos, dados_novos in ((RUN, b, nb), (GEN_T, g, ng), (GEN_R, g, ng)):
    bk = p + ".bak_r4_antes_da_varredura_dirigida_" + TS
    assert not os.path.exists(bk)
    open(bk, "wb").write(dados_velhos)
    open(p + ".tmp", "wb").write(dados_novos)
    assert open(p + ".tmp", "rb").read() == dados_novos
    os.replace(p + ".tmp", p)
    print("gravado", p, "| backup", os.path.basename(bk))
assert open(GEN_T, "rb").read() == open(GEN_R, "rb").read()
