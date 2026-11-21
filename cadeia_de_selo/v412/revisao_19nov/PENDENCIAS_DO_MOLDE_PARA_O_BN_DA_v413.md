# Pendências do molde para o B(n) da v413 (19/11/2026)

Escrito por claude-site-custodia (construtor dos scripts adaptados em 19/11), a partir das duas revisões independentes da gerência c1.
Decisão do operador (verbatim por bytes: `work\iald_v412_20261119\bench\OPERADOR_19nov_B21_salto_na_v413_verbatim.txt`, sha16 d96a96140eaa8d7f):
**«Salto na v413»**. Não houve B21 na v412: a produção da Bancada segue na B20-v411 até o B(n) da v413 (salto v411 → v413).
Quadro: evento 1689 (AVISO_DECISAO_DO_OPERADOR_B21, F0.6). Mapa de rotas: seq 2174.

## Por que não houve B21 (medido no R3.6 e confirmado pela revisão)
- O pré-selo só funciona com o Nós ainda na versão anterior. Depois do selo, com --versao v411 o `ler_nos` recusa (SELO_VERSAO_DIFERENTE, l.563).
- Em --producao, um Nós que não é o pinado dá NOS_DIFERENTE_DO_PINADO (l.2789-2792); --sandbox junto com produção é recusado (l.2640).
- JA_SINCRONIZADA exige o Nós pinado (l.2809-2811, 765-770).
- O único caminho para a Bancada atrasada é o SALTO (--cadeia-de-selos, l.2812-2830), cujo recibo só serve ao pós-selo da versão seguinte (l.1017, 2839-2841).
- Os scripts do B(n) da v412 eram subida mecânica de rótulo da v411 (sem módulo novo). Em 19/11 foram adaptados ao caso COM módulo (molde v410 + R3.6 da v411), com backup `.bak_20261119_bump` e diffs nesta pasta e em `bateria_pre_selo\revisao_19nov\`. Servem de molde.

## Da primeira revisão (pré-selo)
1. `gerar_pino_recibo_pre_selo`: sai diferente de 0 com utilizavel=False ou producao_intacta=False, e confere o inicio_utc entre as duas fotos (com o construtor).
2. `rodar_bn_pre_selo`: rc real do limpar (sem `| tail -2`); ler o `utilizavel` do pino; recusar `etapa1_stdout.txt` velho (com o construtor).
3. `conferir_recibo`: cabeçalho com `v412\base_v411` (com o construtor).
4. O PINOS_BN ganha o pino do próprio delta `*_r7.py` por sha no disco (o candidato pina o contrato, não o delta). No `guardas_estaticas_bancada_*_r7.py`, vb22 → vb23 se rodar no caminho do B(n).
5. `fim_de_cadeia_v412.sh` lê o `delta_v412.py` obsoleto (R4, 42 módulos): NÃO RODAR (nota ao lado).

## Da segunda revisão (pinos, serviço, executor)
1. O passo 11 (fechar) volta: o pino conjunto dos três recibos por sha256 com o seq do evento; a reconferência depois do nascimento; a tolerância a repetição (`bancada_B3_[0-9]*`); a trava de fechamento (rc 2). Os três recibos são entregues onde o evento pede.
2. O `evento()` da parada e do religamento confere a cadeia do livro e recusa linha ilegível, como o esboço (sincronizar_bancada.py:694-707). O ensaio hermético aceitou um quadro com a cadeia quebrada.
3. O religamento acha o recibo do APLICAR também numa repetição (`bancada_B3_<k>`).
4. Um pino pendente (sha256 None) dá AGUARDA 20, e não traceback rc 1, no b3_prepara (bn:37).
5. O diff_e_pinos põe o DIFF_vANT_vNNN.diff em `pendentes` quando não houver `diff` no PATH (:83-84).
6. O evento_c1_b3 confere o rc do iald.py; a ordem ENSAIO → evento → APLICAR passa a ser imposta.
7. O delta da v413 fixa o BANCADA_PINA_HOJE da versão anterior (como o delta_v411 fixou o da v410). O PINOS_BN sai final, com o recibo_pre_selo, antes do APLICAR.
8. Controle negativo: mutações também para o bloco `ja_fora_do_ar` e para as chaves do recibo (hoje 6 de 41 condições são exercitadas).

## A revisão (decisão da gerência c1, 19/11, gestão de tokens)
As versões v412 destes scripts NÃO são revisadas agora: o B(n) só roda na v413 e eles serão adaptados de novo para o salto v411 → v413.
Antes de qualquer execução, a gerência faz UMA revisão independente única do molde FINAL da v413, que já terá as correções desta lista.

## Do construtor do pré-selo (19/11, ao fechar)
- O `conferir_recibo_pre_selo` herdado REPROVA o salto por desenho: exige JA_SINCRONIZADA, ausência de salto e contrato OK. Com o Nós na
  v412 e a Bancada na v411, ela estará em PIN_CHANGED (lido no código, não medido). O conferir do salto v411 → v413 precisa de caminho próprio.
- `bateria_pre_selo\nos_v411_do_cofre\` (a reconstrução da via (B), 4 arquivos iguais ao cofre e ao selo da v411) fica sem uso: NAO_USAR.
