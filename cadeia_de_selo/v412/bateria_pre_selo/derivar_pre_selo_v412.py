# -*- coding: utf-8 -*-
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a serviço da gerência c1] o derivador segue RECUSANDO de proposito (molde v411; nada aqui depende de modulo); corrigido o texto da subida: a base do controle "selo anterior errado"
#   na v412 e' v411\base_v410 (a subida deixara v411\base_v409, que nao existe) e a historia volta a dizer quem adaptou e quando (a subida reescrevera as datas e os construtores das notas herdadas).
# [ADAPTADO v411, 12/11/2026, claude-construtor-v411 (retomada, fork B)] o derivador segue RECUSANDO de proposito (os cinco scripts da v411 nasceram da subida e foram adaptados a mao pelo fork B do construtor da v411); so' o texto da base do controle mudou (v410\base_v409)
# [ADAPTADO v410, 06/11/2026, claude-construtor-v410] o derivador segue RECUSANDO de proposito (os cinco scripts da v410 nasceram da subida e foram adaptados); so' a base do controle mudou no texto (v409\base_v408); conferido e adaptado em 06/11/2026 pelo fork B do claude-construtor-v410 (_adapt_forkB_*_v410.py)
# (nota herdada da adaptacao da v408 [fork C, 04/11/2026], reconferida em 05/11/2026 pelo fork B do claude-construtor-v410 e em 06/11/2026 pelo fork B do claude-construtor-v410, com os rotulos subidos; na v411, adaptado em 12/11/2026 pelo fork B do claude-construtor-v411, retomada) ESTE DERIVADOR NAO SE APLICA A v411 e RECUSA (fail-closed) de proposito; conferido em 04/11/2026: os cinco scripts de servico da v411 ja existem e foram adaptados a mao; ver abaixo.
"""derivar_pre_selo_v412.py -- NAO RODA. Ate a v409 este arquivo era o derivador que gerava os cinco scripts do B(n) pre-selo a partir dos da v405 por substituicao de versoes; desde a v410 e' esta recusa.
Na v412 os cinco scripts (gerar_pino_recibo_pre_selo, conferir_recibo_pre_selo, snap_producao, rodar_ensaio_1_pre_selo, limpar_sandbox_vb23) e o rodar_bn_pre_selo NASCERAM da subida mecanica de rotulo
de _bump_copia_v412.py (diffs em v412\\bump\\) e foram ADAPTADOS A MAO em 19/11/2026 (claude-site-custodia, construtor) pelos moldes v410 (a versao COM modulo novo) e v411 (o corpo e as melhorias gerais);
os diffs contra o molde da v410 e contra a subida ficam em revisao_19nov\\. Rodar um derivador por troca de rotulos nao reproduz isso, e foi MEDIDO na v409 (texto da v410): o mapa de versoes herdado
reprovaria na primeira assercao e, pior, deixaria a base errada do controle negativo "selo anterior errado", que usa o selo da versao ANTES da anterior: para a v412, a v410, guardada em v411\\base_v410
(a subida mecanica da v412 deixara v411\\base_v409, que nao existe).
Por isso o corpo antigo foi retirado, nao subido de rotulo: um derivador que falha por assercao, ou pior, que passa gerando arquivos errados, e' pior que nenhum. rodar_bn_pre_selo_v412.sh nao o chama; se faltar algum dos cinco scripts, ele PARA e manda refazer pela subida (_bump_copia_v412.py) e adaptar.
Esta recusa nao grava nada em lugar nenhum.
uso: python -I -B -X utf8 derivar_pre_selo_v412.py   (sai com codigo 2 e a explicacao)"""
import sys

sys.dont_write_bytecode = True
sys.stderr.write("derivar_pre_selo_v412.py: NAO SE APLICA (os cinco scripts da v412 nasceram de _bump_copia_v412.py e foram adaptados a mao; ver a docstring). Nada foi feito.\n")
sys.exit(2)
